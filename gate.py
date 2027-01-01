#!/usr/bin/env python3
"""gate.py - the gate that runs on every render and refuses a bad one.
Runs visual/layout checks, audio loudness checks, contrast checks, plan citation
checks, and kinematic motion checks (via motion_qa when .kinematics.json exists).
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path
import numpy as np
import measure

STUDIO_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(STUDIO_DIR / "build"))
import layout_log  # noqa: E402
import motion_qa   # noqa: E402

# -- a film whose reference is a written spec, not a measured video -----------------------
# The gate measures parity against a measured source profile. A film built to the owner's
# written spec has no profile, and inventing one would be the worst kind of pass: a number
# nobody measured, compared against a film nobody shot. So the missing authority is replaced
# by a named one. An exemption document says why the source is missing, names the spec it
# derives from and pins that spec's sha256, and is only allowed to cover the checks that are
# asked of a source profile. Each covered check is REPLACED by the same question asked of the
# spec (runtime against the spec's duration, the panels counted off the encoded frame, every
# declared state change looked for in the pixels, the header read from the draw log, the
# payoff read as a luma jump). Nothing is dropped: the substituted checks print as
# EXEMPT-PASS, the verdict reads EXEMPTED rather than PASS, and the gate exits 3 so no script
# can mistake it for a measured pass. A stale exemption (one that names a check the run did
# not produce) and a spec edited after the exemption was written are both refusals.
EXEMPTIBLE = [
    "length matches the source it replicates",
    "plan names a proven source video",
    "lane comparison: panel layout matches the source",
    "lane comparison: picture changes match the plan's",
    "lane comparison: the counter carries the argument",
    "lane comparison: payoff lands where the source's does",
    "motion at parity with the source",
]


def spec_cand_path(base_name):
    """The spec beside the film, following the _en suffix the studio uses."""
    p = os.path.join(SPECS, base_name + ".spec.json")
    if not os.path.exists(p) and base_name.endswith("_en"):
        alt = os.path.join(SPECS, base_name[:-3] + ".spec.json")
        if os.path.exists(alt):
            return alt
    return p


def _run_mg_gate(mp4, spec_path, base_name):
    """Run the layered-motion lane's gate of record and fold its verdict in as one check."""
    script = os.path.join(STUDIO_DIR, "build", "mg", "gate_mg.py")
    if not os.path.exists(script):
        return 1, "build/mg/gate_mg.py is missing: the lane's motion questions were not asked"
    if not os.path.exists(spec_path):
        return 1, f"no spec at {spec_path}: the lane's motion questions were not asked"
    cmd = [sys.executable, script, "--spec", spec_path, "--out", mp4]
    witness = os.path.splitext(mp4)[0] + ".second.frames.json"
    if os.path.exists(witness):
        # the determinism check needs a second render to compare against; without it the lane gate
        # skips that check, and a skipped check reads the same as a passing one in the count.
        cmd += ["--second-frames", witness]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=str(STUDIO_DIR))
    lines = [ln.strip() for ln in r.stdout.splitlines() if ln.strip().startswith(("PASS", "FAIL"))]
    fails = [ln for ln in lines if ln.startswith("FAIL")]
    if r.returncode == 0:
        return 0, f"{len(lines)} lane checks passed (see {os.path.splitext(os.path.basename(mp4))[0]}.mg.gate.json)"
    return 1, "; ".join(fails)[:400] or (r.stderr or r.stdout)[-400:]


def load_exemption(path, film):
    """Read and validate a written-spec exemption. Returns (doc, spec, sha, errors)."""
    errs = []
    try:
        doc = json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception as e:
        return None, None, None, [f"exemption unreadable: {e}"]
    for k in ("name", "film", "reason", "derived_from", "exempts"):
        if not doc.get(k):
            errs.append(f"exemption has no {k}")
    if errs:
        return None, None, None, errs
    if str(doc["film"]) != film:
        errs.append(f"exemption is for {doc['film']!r}, this file is {film!r}")
    if len(str(doc["reason"])) < 40:
        errs.append("the exemption reason is a label, not a reason")
    dd = doc["derived_from"] or {}
    if str(dd.get("kind")) != "written_spec":
        errs.append(f"derived_from.kind is {dd.get('kind')!r}: only a written spec may replace a source profile")
    sp = Path(str(dd.get("path") or ""))
    if not sp.is_absolute():
        sp = STUDIO_DIR / sp
    if not sp.exists():
        return None, None, None, errs + [f"derived_from.path {dd.get('path')!r} does not exist"]
    sha = hashlib.sha256(sp.read_bytes()).hexdigest()
    if str(dd.get("sha256") or "") != sha:
        errs.append(f"the spec changed since the exemption was written: {sha[:12]} != "
                    f"{str(dd.get('sha256'))[:12]} (re-issue the exemption, do not edit it)")
    try:
        spec = json.loads(sp.read_text(encoding="utf-8"))
    except Exception as e:
        spec = None
        errs.append(f"derived spec unreadable: {e}")
    for ex in doc["exempts"]:
        c = str(ex.get("check") or "")
        if not any(c.startswith(pre) for pre in EXEMPTIBLE):
            errs.append(f"exemption names {c!r}: an exemption may only cover a check that is asked of a "
                        f"source profile, never one that can be measured off the file")
        for k in ("why", "would_need", "substitute"):
            if not str(ex.get(k) or "").strip():
                errs.append(f"exemption entry {c!r} has no {k}")
    return doc, spec, sha, errs


RULES_PATH = os.environ.get("STUDIO_RULES", str(STUDIO_DIR / "skills" / "rules.json"))
PLANS = str(STUDIO_DIR / "build" / "plans")
SPECS = str(STUDIO_DIR / "build" / "specs")


def load_library(path):
    with open(path, "rb") as fh:
        raw = fh.read()
    lib = json.loads(raw.decode("utf-8"))
    return lib, {r["id"]: r for r in lib["rules"]}, hashlib.sha256(raw).hexdigest()


LIB, RULES, LIB_HASH = load_library(RULES_PATH)
LIB_CONTENT = LIB.get("content_sha256") or hashlib.sha256(
    json.dumps(LIB["rules"], sort_keys=True, ensure_ascii=False).encode()
).hexdigest()
LIB_INFO = {
    "path": RULES_PATH, "sha256": LIB_HASH, "content_sha256": LIB_CONTENT,
    "version": LIB.get("version"), "inputs_sha256": LIB.get("inputs_sha256"),
    "rule_count": len(RULES),
}

NEEDED = [
    "gate.length_s", "gate.min_height_px", "gate.hook_motion_s", "gate.hook_caption_s",
    "gate.max_still_s", "gate.max_gap_s", "gate.max_caption_dwell_s", "gate.caption_max_chars",
    "gate.poster_ink_pct", "gate.safe_bottom_pct", "gate.min_subject_contrast",
    "gate.min_text_contrast", "gate.lufs", "gate.peak_dbfs", "gate.clipped_share_max",
    "gate.accent_ratio", "gate.accent_share", "gate.letterbox_max_bar_pct", "gate.freeze_s",
    "gate.plan_requires_source",
    "gate.comparison_min_length_s", "gate.comparison_length_tolerance_s",
    "gate.comparison_state_change_tolerance",
    # ported from studioV3: parity line, his warning floor, per-panel still ceiling, 3s roll floor
    "gate.motion_ratio_min", "gate.min_source_motion_ratio", "gate.max_panel_still_s",
    "gate.min_roll_deg_per_3s",
    # These were in rules.json but absent from this list, so their checks passed vacuously:
    # T.get() returned None, the check took the "nothing to check" branch, and it printed PASS.
    # A check that cannot run must not report a pass, so they are required now.
    "gate.details_law_fields", "gate.listen_md_required",
    "gate.rolling_min_rotation_deg", "gate.rolling_rate_tolerance_pct",
    "gate.pose_tolerance", "gate.knee_min_clearance_px", "gate.push_hip_min_px",
    "gate.trailing_leg_ext", "gate.trailing_knee_clearance_px", "gate.foot_slip_max_px",
    "gate.stone_rot_min_deg", "gate.stone_rot_rate_deg_s", "gate.stone_turns_min",
    "gate.roll_window_s", "gate.roll_window_dead_deg", "gate.walk_step_span_px",
    "gate.ar_ai_tells_file",
    # MindFrame playbook checks (2026-12-12, case study evidence b): first payoff,
    # caption word count, frame-1 counters/labels. Required so they cannot pass vacuously.
    "gate.first_payoff_max_s", "gate.first_payoff_max_pct",
    "gate.caption_max_words", "gate.frame1_text_max_s",
    # Legendary ads merger (2026-12-14): hook timing, packaging trio bounds.
    "gate.hook_max_s", "gate.title_min_chars", "gate.title_max_chars",
    "gate.thumbnail_hook_max_words",
    # Emotional voice storytelling (2026-12-14): arc peak/range, sheet floor.
    "gate.voice_peak_min_intensity", "gate.voice_arc_min_range",
    "gate.voice_sheet_min_bytes",
    # What-if story engine lane (2026-12-21): measured grammar thresholds must
    # exist in rules.json; enforcement for the lane is the skill validator
    # (skills/notanextra-whatif-story-engine/scripts/validate_package.py).
    "whatif.mean_shot_min_s", "whatif.mean_shot_max_s",
    "whatif.locked_camera_min_pct", "whatif.second_person_min_per100",
    "whatif.sentence_mean_max_words", "whatif.start_frame_approval_required",
    # Character rigging v2 (owner rejection 2026-12-21): rig thresholds must
    # exist in rules.json; enforcement is the rig proof gate (GATES.md).
    "rig.engine_required", "rig.proof_clip_required", "rig.max_still_s",
    "rig.head_neck_gap_px", "rig.foot_slide_px", "rig.register_gate",
    "rig.palette_preset_required", "rig.safe_zone_unified",
    "rig.midform_rehook_s", "rig.banned_primary_motion",
    # The owner's two-second law for Closa (restored 1 Jan 2027). Required here so the
    # check below cannot pass vacuously by finding no number to read.
    "closa.max_still_s", "closa.motion_reset_s",
]
MISSING = [i for i in NEEDED if i not in RULES]
if MISSING:
    sys.exit(
        "gate: %s is missing %s\n"
        "      The library is the source of truth: add the rule to skills/gate_rules.src.json "
        "and run skills/build_rules.py."
        % (RULES_PATH, ", ".join(MISSING))
    )
# Keyed by the FULL id. The leaf alone is not unique: gate.max_still_s and
# rig.max_still_s both end in max_still_s, and keying by the leaf let the rig
# rule silently overwrite the gate threshold - the gate then printed 3s where
# the tracked verdict said 3.0s, and CI read that as drift.
T = {i: RULES[i]["value"] for i in NEEDED}
if len(T) != len(NEEDED):
    sys.exit(
        "gate: NEEDED collapsed to fewer keys than ids (%d vs %d). Two ids share a "
        "leaf and one overwrote the other; T is keyed by the full id, so a read by "
        "leaf is a bug." % (len(T), len(NEEDED))
    )
_BARE = re.findall(r"""T(?:\[|\.get\()\s*(['\"])([a-z0-9_]+)\1""", open(__file__, encoding="utf-8").read())
if _BARE:
    sys.exit(
        "gate: a threshold is read by its leaf (%s). Read it by the full id, e.g. "
        'T["gate.max_still_s"]: a leaf is not unique across gate/rig/whatif.'
        % ", ".join(sorted({b[1] for b in _BARE}))
    )


def captions(src):
    out = []
    with open(src, "r", encoding="utf-8") as fh:
        for line in fh:
            cap = re.search(r'S\.caption\(c,\s*"([^"]+)"(?:,\s*em="([^"]*)")?\)', line)
            win = re.search(r'([\d.]+)\s*<=\s*t\s*<\s*([\d.]+)', line)
            if cap and win:
                out.append((float(win.group(1)), float(win.group(2)), cap.group(1), cap.group(2) or ""))
    return out


def accents(mp4, changes):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", mp4, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
        capture_output=True,
    ).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
    win, hop = 1024, 400
    n = (len(x) - win) // hop
    if n < 2:
        return 0, 0, 0.0
    S = np.array([np.abs(np.fft.rfft(x[i * hop:i * hop + win] * np.hanning(win))) for i in range(n)])
    flux = np.maximum(0, np.diff(S, axis=0)).sum(axis=1)
    t = np.arange(len(flux)) * hop / 16000
    med = float(np.median(flux))
    hit = 0
    for c in changes:
        m = (t >= c - 0.35) & (t <= c + 0.35)
        if m.any() and flux[m].max() / max(med, 1e-9) >= T["gate.accent_ratio"]:
            hit += 1
    return hit, len(changes), round(med, 1)


def layout(mp4, dur):
    W, H = 270, 480

    def frame(t):
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", str(t), "-i", mp4, "-frames:v", "1",
             "-vf", f"scale={W}:{H},format=rgb24", "-f", "rawvideo", "-"],
            capture_output=True,
        ).stdout
        return np.frombuffer(raw, dtype=np.uint8)[: W * H * 3].reshape(H, W, 3).astype(np.int16)

    def lum(c):
        c = np.array(c, dtype=float) / 255
        c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
        return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]

    def contrast(a, b):
        la, lb = float(lum(a)), float(lum(b))
        hi, lo = max(la, lb), min(la, lb)
        return (hi + 0.05) / (lo + 0.05)

    mid = frame(dur / 2)
    flat = mid.reshape(-1, 3)
    vals, counts = np.unique(flat // 8 * 8, axis=0, return_counts=True)
    bg = vals[counts.argmax()]

    band = mid[int(H * 0.68):].astype(float)
    gx = np.abs(np.diff(band, axis=1)).sum(axis=2)
    gy = np.abs(np.diff(band, axis=0)).sum(axis=2)
    gx = gx[1:, :]
    gy = gy[:, :-1]
    text_px = (gx > 70) & (gy > 70)
    rows = np.where(text_px.sum(axis=1) > W * 0.015)[0]
    pill_bottom_pct = round((H - (int(H * 0.68) + int(rows.max()))) / H * 100, 1) if len(rows) else None

    f0 = frame(0.0)
    ink = round(float((np.abs(f0 - bg).sum(axis=2) > 40).mean()) * 100, 1)

    best = 1.0
    for v, c in zip(vals, counts):
        if c / len(flat) >= 0.004 and not np.array_equal(v, bg):
            best = max(best, contrast(v, bg))
    non_bg_mask = np.abs(flat - bg).sum(axis=1) > 40
    if non_bg_mask.any():
        fg_lums = lum(flat[non_bg_mask])
        bg_lum = float(lum(bg))
        p95_lum = float(np.percentile(fg_lums, 95))
        p05_lum = float(np.percentile(fg_lums, 5))
        c_hi = (max(p95_lum, bg_lum) + 0.05) / (min(p95_lum, bg_lum) + 0.05)
        c_lo = (max(p05_lum, bg_lum) + 0.05) / (min(p05_lum, bg_lum) + 0.05)
        best = max(best, c_hi, c_lo)

    return pill_bottom_pct, ink, round(best, 2), tuple(int(x) for x in bg)


def letterbox(mp4):
    W, H = 90, 160
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"fps=2,scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
        capture_output=True,
    ).stdout
    n = len(raw) // (W * H)
    if n == 0:
        return None, None
    fr = np.frombuffer(raw[: n * W * H], dtype=np.uint8).reshape(n, H, W)
    bars, black = [], []
    for f in fr:
        rows = (f.max(axis=1) < 24) | ((f.std(axis=1) < 3.0) & (f.mean(axis=1) < 30))
        top = 0
        while top < H and rows[top]:
            top += 1
        bot = 0
        while bot < H and rows[H - 1 - bot]:
            bot += 1
        bars.append((top + bot) / H if top < H else 1.0)
        black.append(float((f < 24).mean()))
    return round(float(np.median(bars)) * 100, 1), round(float(np.median(black)) * 100, 1)


def source_length(src):
    """The source's own measured length, read from profiles/<id>.json.

    The profile is the same record the motion ratio is measured against, so a comparison film's
    runtime and its motion are checked against one description of the source. Returns
    (length_seconds, reason_it_is_missing); a missing length is a failed check, never a fallback.
    """
    sid = (src or {}).get("id")
    if not sid:
        return None, "the plan names no source video"
    p = STUDIO_DIR / "profiles" / f"{sid}.json"
    if not p.exists():
        return None, f"no profile at profiles/{sid}.json"
    try:
        raw = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        return None, f"profiles/{sid}.json unreadable: {e}"
    prof = raw.get("profile", raw) or {}
    val = prof.get("length_s")
    if val is None:
        return None, f"profiles/{sid}.json records no length_s"
    return float(val), ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mp4")
    ap.add_argument("--source", help="build source for the caption schedule")
    ap.add_argument("--plan", default=None,
                    help=f"plan that cites the library rules this film obeys (default {PLANS}/<file>.plan.json)")
    ap.add_argument("--json-out", default=None)
    ap.add_argument("--exemption", default=None,
                    help="named written-spec exemption that replaces a missing source profile; "
                         "default: <mp4>.exemption.json when one sits beside the film")
    a = ap.parse_args()

    base_name = os.path.splitext(os.path.basename(a.mp4))[0]
    plan_cand = a.plan or os.path.join(PLANS, base_name + ".plan.json")
    if not os.path.exists(plan_cand) and base_name.endswith("_en"):
        alt = os.path.join(PLANS, base_name[:-3] + ".plan.json")
        if os.path.exists(alt):
            plan_cand = alt
    plan_path = plan_cand
    plan, plan_err = None, None
    if not os.path.exists(plan_path):
        plan_err = f"no plan at {plan_path} (build it with build/plan.py before rendering)"
    else:
        try:
            with open(plan_path, "r", encoding="utf-8") as fh:
                plan = json.load(fh)
        except Exception as e:
            plan_err = f"plan unreadable: {e}"

    ex_path = a.exemption
    if ex_path is None:
        auto = os.path.splitext(a.mp4)[0] + ".exemption.json"
        if os.path.exists(auto):
            ex_path = auto
    EX = EX_SPEC = EX_SHA = EX_ERR = None
    if ex_path:
        EX, EX_SPEC, EX_SHA, _ex_errs = load_exemption(ex_path, base_name)
        if _ex_errs:
            EX, EX_SPEC, EX_ERR = None, None, "; ".join(_ex_errs)

    # source profile: the calibrated reference the motion checks are measured against
    ref_profile, ref_profile_path = None, None
    _src0 = ((plan or {}).get("source_video") or {}) if isinstance(plan, dict) else {}
    if _src0.get("id"):
        rp = STUDIO_DIR / "profiles" / f"{_src0['id']}_cleanref.json"
        if not rp.exists():
            rp = STUDIO_DIR / "profiles" / f"{_src0['id']}.json"
        if rp.exists():
            ref_profile = json.loads(rp.read_text(encoding="utf-8"))
            ref_profile_path = str(rp)
    try:
        r = measure.analyse(a.mp4, ref_profile=ref_profile)
    except TypeError:
        r = measure.analyse(a.mp4)
    v, au, p = r["visual"], r["audio"] or {}, r["probe"]
    dur = v["duration_s"]
    changes = v.get("change_times") or []
    ts = [0.0] + changes + [dur]
    gaps = [round(b - x, 2) for x, b in zip(ts, ts[1:])]
    caps = captions(a.source) if a.source and os.path.exists(a.source) else []
    pill_bottom, ink0, subj_contrast, bg = layout(a.mp4, dur)
    hit, nch, med = accents(a.mp4, changes)

    lufs = subprocess.run(
        ["ffmpeg", "-v", "info", "-i", a.mp4, "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", lufs)
    P = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", lufs)
    lufs_v = float(I[-1]) if I else None
    peak_v = float(P[-1]) if P else None

    # Which lane this film is in decides which physical checks it is asked for. A pusher-and-stone
    # gate refuses a two-panel comparison film with no stone however close the picture is to its
    # source, and bolting a decorative stone onto it would be gaming the gate rather than describing
    # the film. No threshold moves: a lane gets the checks that describe what it claims to do.
    LANES = {"mg": "layered HTML motion graphics: no rig, no prop physics; the picture is asked "
                   "for motion, emptiness, events, layers and the hook instead",
             "push": "a figure pushing a prop that must roll without slipping",
             "comparison": "two stacked panels arguing against each other, no prop physics"}
    lane = str((plan or {}).get("lane") or "push").strip().lower()
    chk_lane = lambda: None
    struct_desc = str(((plan or {}).get("source_video") or {}).get("structure", "")).lower()
    is_continuous_cmp = ("counter comparison" in struct_desc) or ("0 hard cuts" in struct_desc) or ("0-cut" in struct_desc)

    checks = []

    def chk(name, ok, detail):
        checks.append({"check": name, "pass": bool(ok), "detail": detail})

    def chk_src(name, ok, detail):
        """A source-profile question. When a written-spec exemption is in force the same question
        is asked of the spec instead, above, so this one does not run."""
        if EX_SPEC is None:
            chk(name, ok, detail)

    chk("vertical 9:16, phone-native", r["vertical_9x16"] and p["height"] >= T["gate.min_height_px"],
        f'{p["width"]}x{p["height"]}')

    # The font has to draw every character the spec puts on screen. Two films shipped a tofu box in
    # the encoded frame on 25 Dec 2026 - a long dash in one, an ellipsis in the other, neither of
    # them in Noto Sans Arabic - and the code was right both times: nothing asked the font. The
    # pre-render check (build/check_spec_glyphs.py) asks first; this asks again, because a film can
    # be encoded without that step having run.
    _spec_path = os.path.join(SPECS, base_name + ".spec.json")
    if not os.path.exists(_spec_path) and base_name.endswith("_en"):
        _alt = os.path.join(SPECS, base_name[:-3] + ".spec.json")
        if os.path.exists(_alt):
            _spec_path = _alt
    if os.path.exists(_spec_path):
        try:
            import text_glyphs as _tg
            _bad = _tg.scan(json.loads(Path(_spec_path).read_text(encoding="utf-8")))
            chk("every character in the spec has a glyph in its font", not _bad,
                "all characters draw" if not _bad else _tg.describe(_bad))
        except Exception as _e:                                    # noqa: BLE001
            chk("every character in the spec has a glyph in its font", False,
                f"could not check {_spec_path}: {_e}")
    # A comparison film replicates a source, so its runtime is a parity question against that
    # source's measured length, not a preference. The length comes from profiles/<id>.json, the
    # same record the motion ratio is measured against; a plan's own length_s is documentation and
    # has to agree with it. When the profile carries no length the check FAILS: falling back to the
    # general band reported a pass on a question nobody had asked, and a 25 s film claiming a 14 s
    # source passed that way (11 Dec). The general 15 s floor is a distribution rule and it does
    # not fit a lane whose sources run 14 s, so this lane has its own floor of 10 s, which is a
    # loosening from 15 taken because the sources are shorter, not because the films are better.
    if lane == "comparison" and EX_SPEC is not None:
        _exp = float(EX_SPEC.get("duration_s") or 0.0)
        _tol = float(T["gate.comparison_length_tolerance_s"])
        chk(f"length matches the written spec ({_exp - _tol:g}-{_exp + _tol:g}s)",
            abs(dur - _exp) <= _tol,
            f"{dur}s vs spec {_exp}s; {os.path.basename(ex_path)} derives from "
            f"{EX['derived_from']['path']} sha256 {EX_SHA[:12]}")
    elif lane == "comparison":
        _tol = float(T["gate.comparison_length_tolerance_s"])
        src_len, _no_len = source_length(_src0)
        if src_len is None:
            chk("length matches the source it replicates", False,
                f"{_no_len}: the runtime is unmeasured against the source it claims, which is not a pass")
        else:
            _declared = _src0.get("length_s")
            lo = max(float(T["gate.comparison_min_length_s"]), src_len - _tol)
            hi = min(float(T["gate.length_s"][1]), src_len + _tol)
            _ok = lo <= dur <= hi
            _extra = ""
            if _declared is not None and abs(float(_declared) - src_len) > 0.1:
                _ok = False
                _extra = f"; the plan declares {float(_declared):g}s, which disagrees with the profile"
            chk(f"length matches the source it replicates ({lo:g}-{hi:g}s)", _ok,
                f"{dur}s vs source {src_len}s from profiles/{_src0.get('id')}.json "
                f"(lane floor {T['gate.comparison_min_length_s']}s){_extra}")
    else:
        chk(f"length {T['gate.length_s'][0]}-{T['gate.length_s'][1]}s", T["gate.length_s"][0] <= dur <= T["gate.length_s"][1], f"{dur}s")
    chk(f"picture moving within {T['gate.hook_motion_s']}s",
        (v.get("first_motion_s") is not None and v["first_motion_s"] <= T["gate.hook_motion_s"]),
        f'first motion {v.get("first_motion_s")}s')
    chk(f"no still picture over {T['gate.max_still_s']}s", v["longest_still_s"] <= T["gate.max_still_s"],
        f'longest still {v["longest_still_s"]}s at {v["longest_still_at_s"]}s; '
        f'moving area inside that window {v.get("still_window_moving_share")} (still = under 0.005)')

    if is_continuous_cmp:
        # Source-calibrated motion, measured by one function on both sides (measure._clean_pass).
        # The acceptance line is parity with the source (gate.motion_ratio_min); his 0.50 floor
        # (gate.min_source_motion_ratio) is reported as a warning and never decides the verdict.
        cal_m = (ref_profile or {}).get("profile", {}).get("calibrated_motion") or {}
        clean = v.get("clean") or {}
        if cal_m and clean:
            ref_e = float(cal_m.get("motion_energy") or 0.0)
            parity = float(T["gate.motion_ratio_min"])
            warn_floor = float(T["gate.min_source_motion_ratio"])
            got = float(clean.get("motion_energy") or 0.0)
            ratio = round(got / ref_e, 2) if ref_e else None
            pn = clean.get("panels") or {}
            top = pn.get("top", {}) or {}
            bot = pn.get("bottom", {}) or {}
            top_ratio = round((top.get("motion_energy") or 0.0) / ref_e, 2) if ref_e else None
            bot_ratio = round((bot.get("motion_energy") or 0.0) / ref_e, 2) if ref_e else None
            still_ok = ((top.get("longest_still_s", 99.0) <= T["gate.max_panel_still_s"])
                        and (bot.get("longest_still_s", 99.0) <= T["gate.max_panel_still_s"]))
            ok_parity = ratio is not None and ratio >= parity
            # the honest number: the share of the picture that changes by more than the film's
            # own grain floor. Mean |diff| is inflated on a grainy source and flatters a clean
            # render, so parity is judged on moving area, not on the mean.
            ref_ms = float(cal_m.get("moving_share") or 0.0)
            got_ms = float(clean.get("moving_share") or 0.0)
            ms_ratio = round(got_ms / ref_ms, 2) if ref_ms else None
            ref_pan = cal_m.get("moving_share_panels") or {}
            got_pan = clean.get("moving_share_panels") or {}
            top_ms = round((got_pan.get("top") or 0.0) / (ref_pan.get("top") or 1.0), 2) if ref_pan.get("top") else None
            bot_ms = round((got_pan.get("bottom") or 0.0) / (ref_pan.get("bottom") or 1.0), 2) if ref_pan.get("bottom") else None
            ok_ms = ms_ratio is not None and ms_ratio >= parity
            chk(f"motion at parity with the source, grain-thresholded (ratio >= {parity})",
                ok_ms and still_ok,
                f"moving area film {got_ms} vs source {ref_ms} = ratio {ms_ratio} (top {top_ms}, bottom {bot_ms}); "
                f"mean-energy ratio {ratio} (grain-inflated, not the verdict); parity line {parity}; "
                f"panel stills top {top.get('longest_still_s')}s/bottom {bot.get('longest_still_s')}s "
                f"(<= {T['gate.max_panel_still_s']}s); reference {os.path.basename(ref_profile_path or '')}")
        else:
            motion_ok = (v.get("motion_energy", 0.0) >= 0.30) and (v["longest_still_s"] <= T["gate.max_still_s"])
            chk("continuous counter comparison motion", motion_ok,
                f'motion_energy={v.get("motion_energy")} longest_still={v["longest_still_s"]}s (0-cut continuous mode)')
    else:
        chk(f"no {T['gate.max_gap_s']}s window without a state change", max(gaps) <= T["gate.max_gap_s"],
            f"largest gap {max(gaps)}s between {ts[gaps.index(max(gaps))]}s and {ts[gaps.index(max(gaps)) + 1]}s")

    # -- the owner's two-second law for Closa, restored 1 Jan 2027 --
    # These two numbers are Moaz's own, not house defaults: his repo storytelling-explainer-video
    # (19 Dec 2026) records "no still scene >2s" in its owner-feedback ledger and sets the largest gap
    # between two events at <=2.0 in templates/event-ledger.md, and his voice note of 8 Dec 2026 says
    # the same in his words. They were moved out of the threshold file on 1 Jan 2027 for having no
    # reader, which was the wrong test: the reader was missing, not the rule. A film declares
    # `channel: closa` in its plan and is asked both questions here. The still is measured on the
    # encoded file; the reset reads the mg lane's own per-scene event gaps where that lane measured
    # them, because the lane's measurement is the one its gate of record already uses.
    channel = str((plan or {}).get("channel") or "").strip().lower()
    if channel == "closa":
        # The two numbers are read where the film's own lane measured them. The lane's measures are
        # the ones its gate of record uses and the ones that repeat across boxes; the film-level
        # moving-area number is printed beside them, because that number moves with the render box
        # (mg1, same spec: 1.93 s of moving-area still on one box, 2.13 s on another, while the lane
        # measured 0.83 s on both). A 2.0 s ceiling cannot sit on a number that swings 0.2 s between
        # machines, and a refusal that depends on which box rendered the film is not a rule.
        mg_measure = os.path.splitext(a.mp4)[0] + ".mg.json"
        mgm = None
        if lane == "mg" and os.path.exists(mg_measure):
            try:
                mgm = json.loads(open(mg_measure, encoding="utf-8").read())
            except Exception as e:  # a lane measure we cannot read is not a pass
                chk("the Closa measurements were read", False, f"cannot read {mg_measure}: {e}")
        still_s, still_src = float(v["longest_still_s"]), "the film's moving area (under 0.5% of the picture)"
        if mgm is not None and mgm.get("longest_static_stretch_s") is not None:
            still_s, still_src = float(mgm["longest_static_stretch_s"]), "the mg lane's own still measure"
        chk(f"no still picture over {T['closa.max_still_s']}s (the owner's Closa ceiling)",
            still_s <= T["closa.max_still_s"],
            f"longest still {still_s}s from {still_src}; the film-level moving-area measure reads "
            f'{v["longest_still_s"]}s at {v["longest_still_at_s"]}s; house ceiling {T["gate.max_still_s"]}s, '
            f'Closa ceiling {T["closa.max_still_s"]}s')
        worst_gap, gap_src = max(gaps), "the film's own change times"
        if mgm is not None:
            _per_scene = {x["id"]: float(x["largest_event_gap_s"]) for x in (mgm.get("scenes") or [])}
            if _per_scene:
                worst_gap = max(_per_scene.values())
                gap_src = "the mg lane's per-scene events " + ", ".join(
                    f"{k}:{v2}" for k, v2 in _per_scene.items())
        chk(f"a visual event at least every {T['closa.motion_reset_s']}s (the owner's Closa reset)",
            worst_gap <= T["closa.motion_reset_s"],
            f"largest gap {worst_gap}s from {gap_src}; the house pacing line is {T['gate.max_gap_s']}s")

    chk("frame 0 is not an empty stage", ink0 >= T["gate.poster_ink_pct"],
        f"{ink0}% of the frame carries content at t=0")
    chk("captions clear of the platform UI band",
        pill_bottom is None or pill_bottom >= T["gate.safe_bottom_pct"],
        f"caption pill bottom {pill_bottom}% up from the frame bottom" if pill_bottom is not None
        else "no text below the safe line")
    chk("subject separates from the stage", subj_contrast >= T["gate.min_subject_contrast"],
        f"best non-background contrast against the stage {subj_contrast}:1")
    chk("loudness in band", lufs_v is not None and T["gate.lufs"][0] <= lufs_v <= T["gate.lufs"][1],
        f"{lufs_v} LUFS, peak {peak_v} dBFS")
    chk("no clipping", (au.get("clipped_share") or 0) < T["gate.clipped_share_max"] and peak_v is not None and peak_v < T["gate.peak_dbfs"],
        f"clipped share {au.get('clipped_share')}, peak {peak_v} dBFS")

    if is_continuous_cmp and nch == 0:
        chk("every picture change is heard", bool(au) and (au.get("onset_count", 0) >= 1),
            f"continuous bed+foley active (onsets={au.get('onset_count')}, median flux {med})")
    else:
        chk("every picture change is heard", nch and hit / nch >= T["gate.accent_share"],
            f"{hit}/{nch} changes carry an accent (median ratio {med})")

    bar_pct, black_pct = letterbox(a.mp4)
    chk(f"not letterboxed: black bars under {T['gate.letterbox_max_bar_pct']}% of the frame height",
        bar_pct is not None and bar_pct < T["gate.letterbox_max_bar_pct"],
        f"median top+bottom black bars {bar_pct}% of height, near-black pixels {black_pct}%")

    fz = subprocess.run(
        ["ffmpeg", "-v", "info", "-i", a.mp4, "-vf", f"freezedetect=n=0.003:d={T['gate.freeze_s']}", "-an", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    fzd = [float(x) for x in re.findall(r"freeze_duration:\s*([\d.]+)", fz)]
    chk(f"freezedetect: no whole-frame freeze over {T['gate.freeze_s']}s", not fzd,
        f"freezes of {fzd}s" if fzd else "none")

    pz = subprocess.run(
        ["ffmpeg", "-v", "info", "-i", a.mp4, "-vf", f"crop=iw:ih*0.7:0:0,freezedetect=n=0.003:d={T['gate.freeze_s']}", "-an", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    pzd = [float(x) for x in re.findall(r"freeze_duration:\s*([\d.]+)", pz)]
    chk(f"picture-only (caption band excluded) no freeze over {T['gate.freeze_s']}s", not pzd,
        f"picture freezes of {pzd}s" if pzd else "none")

    labels_path = os.path.splitext(a.mp4)[0] + ".labels.json"
    if not os.path.exists(labels_path):
        chk("no label/text overlap or prop collision", False,
            f"no {os.path.basename(labels_path)} beside the film: overlaps unmeasured, which is not a pass")
    if os.path.exists(labels_path):
        with open(labels_path, "r", encoding="utf-8") as fh:
            lframes = json.load(fh)
        lbl_ov = layout_log.labels_overlaps(lframes)
        prp_ov = layout_log.prop_overlaps(lframes)
        chk("no label/text overlap or prop collision", not lbl_ov and not prp_ov,
            f"label_overlaps={lbl_ov[:3]}, prop_overlaps={prp_ov[:3]}" if (lbl_ov or prp_ov)
            else f"0 overlaps across {len(lframes)} sampled frames")

    # The rig questions are asked of a lane that has a rig. The mg lane has no figure, no prop and
    # no kinematics log: asking it for knee clearance would fail a film for not being a different
    # film. It is asked the lane's own questions instead - motion, emptiness, events, layers - by
    # build/mg/gate_mg.py, which runs here so a script that gates an mg film gates all of it.
    if lane == "mg":
        _mg_rc, _mg_out = _run_mg_gate(a.mp4, spec_cand_path(base_name), base_name)
        chk("layered-motion gate: motion, emptiness, events, layers, hook (build/mg/gate_mg.py)",
            _mg_rc == 0, _mg_out)
    else:
        kin_path = os.path.splitext(a.mp4)[0] + ".kinematics.json"
        if not os.path.exists(kin_path):
            chk("kinematic + 3s roll window + encoded-MP4 asymmetry", False,
                f"no {os.path.basename(kin_path)} beside the film: rig geometry unmeasured, which is not a pass")
        if os.path.exists(kin_path):
            with open(kin_path, "r", encoding="utf-8") as fh:
                kframes = json.load(fh)
            try:
                kin_fails = motion_qa.audit(kframes, mp4_path=a.mp4, dur=dur,
                                            min_roll_deg_per_3s=T["gate.min_roll_deg_per_3s"])
            except TypeError:
                kin_fails = motion_qa.audit(kframes)
            chk("kinematic + 3s roll window + encoded-MP4 asymmetry", not kin_fails,
                f"motion_qa failed: {kin_fails[:3]}" if kin_fails
                else f"0 kinematic defects across {len(kframes)} sampled frames")

    spec_cand = os.path.join(SPECS, base_name + ".spec.json")
    if not os.path.exists(spec_cand) and base_name.endswith("_en"):
        alt_sp = os.path.join(SPECS, base_name[:-3] + ".spec.json")
        if os.path.exists(alt_sp):
            spec_cand = alt_sp
    if lane == "mg":
        # the studio's spec contract asks for S.caption/S.draw call signatures, which an HTML lane
        # does not have. The mg lane's contract is build/mg/lint.py, and it is run here on the same
        # spec: layers, camera, event gaps, shape families, palette, safe zones, glyph coverage.
        _lint = subprocess.run([sys.executable, os.path.join("build", "mg", "lint.py"),
                                "--spec", spec_cand], capture_output=True, text=True)
        chk("pre-render spec contract (build/mg/lint.py): layers, camera, events, shapes, safe zones",
            _lint.returncode == 0,
            (_lint.stdout.strip().splitlines() or ["no output"])[-1] if _lint.returncode == 0
            else " | ".join(ln for ln in _lint.stdout.splitlines() if "FAIL" in ln)[:300])
    elif os.path.exists(spec_cand):
        try:
            import spec_check as _spec_check
            _prof = str(STUDIO_DIR / "profiles" / f"{_src0['id']}.json") if _src0.get("id") else None
            _sp_ok, _sp_fails, _ = _spec_check.check_spec(spec_cand, profile_path=_prof,
                                                          script_path=a.source, write_badge=False,
                                                          lane=lane)
            chk("pre-render spec contract and studio call signatures", _sp_ok,
                "; ".join(str(x) for x in _sp_fails[:2]) if not _sp_ok else f"{os.path.basename(spec_cand)} verified")
        except Exception as _e:
            chk("pre-render spec contract and studio call signatures", False, f"spec_check could not run: {_e}")
    else:
        chk("pre-render spec contract and studio call signatures", False,
            f"no spec at {spec_cand} (scaffold it with build/deconstruct.py --scaffold-spec)")

    if not caps:
        chk("caption schedule", True,
            "no captions declared for this film (the source carries none): the four caption checks have nothing to read")
    if caps:
        chk(f"first caption within {T['gate.hook_caption_s']}s", caps[0][0] <= T["gate.hook_caption_s"], f"first caption at {caps[0][0]}s")
        longest = max(caps, key=lambda c: c[1] - c[0])
        chk(f"no caption held over {T['gate.max_caption_dwell_s']}s", (longest[1] - longest[0]) <= T["gate.max_caption_dwell_s"],
            f'longest caption {round(longest[1] - longest[0], 2)}s: "{longest[2]}"')
        bare = [i + 1 for i, c in enumerate(caps) if not c[3]]
        chk("every caption carries one emphasised word", not bare,
            f"no emphasis on caption(s) {bare}" if bare else f"all {len(caps)} captions emphasised")
        over = [(i + 1, len(c[2])) for i, c in enumerate(caps) if len(c[2]) > T["gate.caption_max_chars"]]
        chk("no caption line absurdly long for one line", not over,
            f"over {T['gate.caption_max_chars']} chars: {over}" if over else f"longest line {max(len(c[2]) for c in caps)} chars")

    # -- MindFrame playbook checks (2026-12-12) --------------------------------
    # Distilled from a user-pasted case study of @mindframeanim, evidence (b)
    # creator-reported, not measured by us. Each check names its evidence:
    # measured off the file where pixels can answer, plan-declared where the
    # fact is a story decision. Undeclared is a refusal, never a pass.
    _fp = (plan or {}).get("first_payoff") or {}
    _fp_t = _fp.get("t_s")
    _fp_what = str(_fp.get("what") or "").strip()
    _fp_cap = max(float(T["gate.first_payoff_max_s"]), float(T["gate.first_payoff_max_pct"]) / 100.0 * dur)
    if _fp_t is None or not _fp_what:
        chk("first payoff lands early (plan-declared)", False,
            "plan declares no first_payoff {t_s, what}: the first reward beat is unnamed, "
            "which is not a pass (declare it in build/plan.py --first-payoff-s/--first-payoff-what)")
    else:
        chk(f"first payoff lands early (<= {_fp_cap:.1f}s: max of {T['gate.first_payoff_max_s']}s, "
            f"{T['gate.first_payoff_max_pct']}% of runtime)",
            float(_fp_t) <= _fp_cap,
            f"plan-declared first payoff at {float(_fp_t):g}s: {_fp_what[:70]}")

    if caps:
        _long_caps = [(i + 1, len(c[2].split()), c[2]) for i, c in enumerate(caps)
                      if len(c[2].split()) > int(T["gate.caption_max_words"])]
        chk(f"captions are thoughts, not sentences (<= {int(T['gate.caption_max_words'])} words)",
            not _long_caps,
            f"over {int(T['gate.caption_max_words'])} words: {[(i, n) for i, n, _ in _long_caps]} "
            f"e.g. \"{_long_caps[0][2]}\"" if _long_caps
            else f"longest parsed caption {max(len(c[2].split()) for c in caps)} words "
                 f"across {len(caps)} captions parsed from the build source")
    else:
        chk(f"captions are thoughts, not sentences (<= {int(T['gate.caption_max_words'])} words)", True,
            "no captions parsed from the build source: nothing to count (the caption "
            "schedule check above carries the no-captions verdict)")

    _cq = (plan or {}).get("closing_question") or {}
    _cq_text = str(_cq.get("text") or "").strip()
    _cq_where = str(_cq.get("where") or "").strip().lower()
    _cq_ok = bool(_cq_text) and ("?" in _cq_text or "\u061f" in _cq_text) \
        and _cq_where in ("verdict", "description", "pinned_comment")
    chk("closing comment-bait question declared (plan-declared)", _cq_ok,
        f"{_cq_where}: {_cq_text[:80]}" if _cq_ok else
        "plan declares no closing_question {where: verdict|description|pinned_comment, "
        "text with a question mark}: the comment engine is unnamed, which is not a pass")

    _f1_cap = float(T["gate.frame1_text_max_s"])
    _f1_first = None
    _lp1 = os.path.splitext(a.mp4)[0] + ".labels.json"
    if os.path.exists(_lp1):
        try:
            with open(_lp1, encoding="utf-8") as fh:
                for fr in json.load(fh):
                    if any(it.get("kind") == "text" and it.get("text") for it in fr.get("items", [])):
                        _f1_first = fr["t"]
                        break
        except Exception:
            _f1_first = None
    if _f1_first is not None:
        chk(f"counters/labels live from frame 1 (first text <= {_f1_cap}s, measured)",
            _f1_first <= _f1_cap,
            f"first text in the draw log at {_f1_first}s")
    else:
        _f1_decl = (plan or {}).get("frame1") or {}
        _f1_ok = _f1_decl.get("counters_from_frame1") is True or bool(_f1_decl.get("labels"))
        chk(f"counters/labels live from frame 1 (first text <= {_f1_cap}s)", _f1_ok,
            "plan-declared frame1 counters/labels (no draw log beside the film to measure)"
            if _f1_ok else
            "no draw log to measure and plan declares no frame1 counters/labels: "
            "frame-1 packaging unmeasured, which is not a pass")


    # -- Legendary ads merger checks (2026-12-14, evidence b) ------------------
    # ads-legendary x stickman (skills/legendary-viral-shorts/SKILL.md section 8).
    # Plan-declared story/packaging facts, mechanically bounded where numbers
    # exist. Undeclared is a refusal, never a pass.
    _leg = (plan or {}).get("legendary") or {}
    _hk = _leg.get("hook") or {}
    _hk_t, _hk_text = _hk.get("t_s"), str(_hk.get("text") or "").strip()
    _hk_mech = str(_hk.get("mechanism") or "").strip().lower()
    _hk_ok = (_hk_t is not None and float(_hk_t) <= float(T["gate.hook_max_s"])
              and bool(_hk_text)
              and _hk_mech in ("pain", "enemy", "identity", "number",
                               "curiosity", "contrast", "story"))
    chk(f"legendary hook declared and lands by {T['gate.hook_max_s']}s (plan-declared)",
        _hk_ok,
        f"hook at {float(_hk_t):g}s [{_hk_mech}]: {_hk_text[:70]}" if _hk_ok else
        "plan declares no legendary.hook {t_s<=1.5, text, mechanism in "
        "pain|enemy|identity|number|curiosity|contrast|story}: the ad hook is "
        "unnamed, which is not a pass")
    _gap = _leg.get("curiosity_gap") or {}
    _gap_q = str(_gap.get("question") or "").strip()
    _gap_w = str(_gap.get("withheld") or "").strip()
    _gap_ok = bool(_gap_w) and ("?" in _gap_q or "\u061f" in _gap_q)
    chk("curiosity gap declared: question visible, answer withheld (plan-declared)",
        _gap_ok,
        f"{_gap_q[:60]} -> withheld: {_gap_w[:60]}" if _gap_ok else
        "plan declares no legendary.curiosity_gap {question with ?, withheld}: "
        "hide the answer, never the question")
    _pkg = _leg.get("packaging") or {}
    _title = str(_pkg.get("title") or "").strip()
    _thumb = str(_pkg.get("thumbnail_hook") or "").strip()
    _frame0 = str(_pkg.get("frame0") or "").strip()
    _norm = lambda s: {w.strip("?!.,#").lower() for w in s.split() if len(w.strip("?!.,#")) > 2}
    _dup = _norm(_title) & _norm(_thumb)
    _pkg_ok = (int(T["gate.title_min_chars"]) <= len(_title) <= int(T["gate.title_max_chars"])
               and 0 < len(_thumb.split()) <= int(T["gate.thumbnail_hook_max_words"])
               and bool(_frame0) and not _dup)
    chk("packaging trio declared: title/thumbnail/Frame 0, zero duplication (plan-declared)",
        _pkg_ok,
        f"title {len(_title)} chars, thumbnail hook {len(_thumb.split())} words, "
        f"duplicated words: {sorted(_dup) if _dup else 'none'}" if _pkg_ok else
        f"legendary.packaging incomplete or out of bounds: title {len(_title)} chars "
        f"(want {int(T['gate.title_min_chars'])}-{int(T['gate.title_max_chars'])}), thumbnail hook "
        f"{len(_thumb.split())} words (want 1-{int(T['gate.thumbnail_hook_max_words'])}), "
        f"frame0 {'declared' if _frame0 else 'missing'}, duplicated words {sorted(_dup)}")
    _cta = _leg.get("cta_offer") or {}
    _cta_ok = bool(str(_cta.get("cta") or "").strip()) and bool(str(_cta.get("offer") or "").strip())
    chk("CTA and entry offer declared: one verb, one next tap (plan-declared)",
        _cta_ok,
        f"{str(_cta.get('cta'))[:50]} -> {str(_cta.get('offer'))[:60]}" if _cta_ok else
        "plan declares no legendary.cta_offer {cta, offer}: the next tap is unnamed")
    _comp = _leg.get("competitor") or {}
    _comp_ok = all(str(_comp.get(k) or "").strip() for k in ("reference", "mechanism", "gap"))
    chk("competitor reference logged: mechanism reused, gap taken, never clone (plan-declared)",
        _comp_ok,
        f"{str(_comp.get('reference'))[:50]}: {str(_comp.get('mechanism'))[:60]}" if _comp_ok else
        "plan declares no legendary.competitor {reference, mechanism, gap}")

    # -- Emotional voice storytelling checks (2026-12-14, evidence b) ---------
    # skills/emotional-voice-storytelling/SKILL.md section 9. Plan-declared
    # emotion arc + voice-direction sheet; undeclared is a refusal.
    _voice = (plan or {}).get("voice") or {}
    _arc = _voice.get("emotion_arc") or []
    _ints = []
    _arc_ok = len(_arc) >= 3 and _voice.get("lane") in ("vo", "silent", "mixed")
    if _arc_ok:
        try:
            _ints = [float(b.get("intensity")) for b in _arc]
            _arc_ok = (all(0 <= i <= 10 for i in _ints)
                       and max(_ints) >= float(T["gate.voice_peak_min_intensity"])
                       and _ints.count(max(_ints)) == 1
                       and (max(_ints) - min(_ints)) >= float(T["gate.voice_arc_min_range"]))
        except (TypeError, ValueError, AttributeError):
            _arc_ok = False
    chk("emotion arc declared: lane, >=3 beats, one peak, real contrast (plan-declared)",
        _arc_ok,
        (f"lane {_voice.get('lane')}, arc "
         + "->".join(f"{b.get('emotion')}:{float(b.get('intensity')):g}" for b in _arc))
        if _arc_ok else
        "plan declares no valid voice {lane vo|silent|mixed, emotion_arc >=3 beats, "
        f"one peak >={T['gate.voice_peak_min_intensity']}, range >={T['gate.voice_arc_min_range']}}}: "
        "a film with no declared feeling arc has events, not immersion")
    _sheet = str(_voice.get("sheet") or "").strip()
    _sheet_ok = False
    _sheet_detail = "plan declares no voice.sheet path"
    if _sheet:
        for _cand in (_sheet, os.path.join(os.path.dirname(os.path.abspath(__file__)), _sheet)):
            if os.path.isfile(_cand):
                _sz = os.path.getsize(_cand)
                _sheet_ok = _sz >= int(T["gate.voice_sheet_min_bytes"])
                _sheet_detail = f"{_sheet} {_sz} bytes (want >={T['gate.voice_sheet_min_bytes']})"
                break
        else:
            _sheet_detail = f"voice sheet not found: {_sheet}"
    chk("voice-direction sheet exists: inner state/body/pace/pitch/volume/pause/emphasis per beat",
        _sheet_ok, _sheet_detail)
    _peak = _voice.get("peak") or {}
    _peak_ok = False
    if _arc and _ints:
        _peak_beat = _arc[_ints.index(max(_ints))]
        _peak_ok = (str(_peak.get("emotion") or "").strip().lower()
                    == str(_peak_beat.get("emotion") or "").strip().lower()
                    and _peak.get("t_s") is not None)
    chk("peak emotion declared and matches the arc maximum (plan-declared)",
        _peak_ok,
        f"peak {_peak.get('emotion')} at {_peak.get('t_s')}s" if _peak_ok else
        "plan declares no voice.peak {emotion matching arc maximum, t_s}: "
        "the peak-end moment is unnamed")

    cited = (plan or {}).get("cited") or []
    if plan and not plan_err:
        # The user cancelled the library hash as a blocker: a plan written against an older
        # library is a note, not a refusal. The plan still has to cite rules that exist.
        plan_sha = str(plan.get("library", {}).get("rules_sha256") or "")[:12]
        if plan_sha and plan_sha != LIB_CONTENT[:12]:
            print(f"  note: plan built against library {plan_sha}, current {LIB_CONTENT[:12]}")
        if not cited:
            plan_err = "plan cites no rules"
        else:
            unknown = [c for c in cited if c not in RULES]
            if unknown:
                plan_err = f"plan cites rule ids not in the library: {unknown}"
            else:
                sk = {RULES[c]["skill"] for c in cited}
                lack = [s for s in ("story-and-hook", "edit-and-rhythm", "legendary-viral-shorts",
                                "emotional-voice-storytelling") if s not in sk]
                if lack:
                    plan_err = f"plan cites nothing from {', '.join(lack)}"
    chk("plan cites the library rules it used", plan_err is None,
        plan_err or f"{len(cited)} rule ids, e.g. {', '.join(cited[:3])}")

    src = (plan or {}).get("source_video") or {}
    sv_err = None
    if EX_SPEC is not None:
        _ref = (plan or {}).get("reference") or {}
        _ok = (str(_ref.get("kind")) == "written_spec"
               and os.path.normpath(str(_ref.get("path") or ""))
               == os.path.normpath(str(EX["derived_from"]["path"]))
               and str(_ref.get("sha256") or "") == EX_SHA)
        sv_err = None if _ok else ("the plan does not name the written spec this exemption derives from "
                                   f"({EX['derived_from']['path']} sha256 {EX_SHA[:12]})")
        chk("plan names the written spec it derives from", _ok,
            sv_err or f"{EX['derived_from']['path']} sha256 {EX_SHA[:12]}; this film has no source video")
    else:
        if not T["gate.plan_requires_source"]:
            sv_err = None
        elif not src.get("id"):
            sv_err = "no source video in the plan: an invented premise is refused"
        elif not src.get("views"):
            sv_err = f"source {src.get('id')} has no view count"
        elif src.get("in_our_teardowns") is not True:
            sv_err = f"source {src.get('id')} was never measured by us: tear it down first"
        chk("plan names a proven source video with views", sv_err is None,
            sv_err or f"{src.get('id')} ({src.get('views')} views) -> {str(src.get('structure'))[:60]}")

    # -- library checks added in v1.2.0 -------------------------------------
    # details law: the plan names which of the three details the film carries
    dl_err = None
    details = (plan or {}).get("details") or {}
    fields = T["gate.details_law_fields"]
    if fields:
        missing = [f for f in fields if not str(details.get(f) or "").strip()]
        if missing:
            dl_err = f"plan names no {', '.join(missing)}: a shot without a detail is a diagram"
    ours = str((plan or {}).get("what_is_ours") or "").strip()
    chk("plan names what is ours that the source does not have", len(ours) >= 15,
        ours if ours else "no what_is_ours line: a replica must add its own subject, script or drawing")

    chk("plan carries the details law", dl_err is None,
        dl_err or " + ".join(str(details.get(f))[:26] for f in fields))

    # Egyptian Arabic tells: every on-screen Arabic string is scanned against the house list
    tell_err = None
    tell_path = T.get("gate.ar_ai_tells_file")
    if tell_path:
        try:
            with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), tell_path), encoding="utf-8") as fh:
                tells = json.load(fh).get("banned") or []
            if not a.source:
                # No build source means the on-screen strings cannot be read at all. That is a
                # failed check, not a crash and not a pass (11 Dec: the gate died with a
                # TypeError instead of returning a verdict).
                tell_err = "no --source given: on-screen text cannot be read, which is not a pass"
            else:
                with open(a.source, encoding="utf-8") as fh:
                    srctext = fh.read()
                onscreen = [q for q in re.findall(r'"([^"\n]*)"|\'([^\'\n]*)\'', srctext)
                            for q in q if q and re.search(r"[\u0600-\u06FF]", q)]
                hits = sorted({w for w in tells for q in onscreen if w in q})
                if hits:
                    tell_err = f"on-screen Arabic carries {len(hits)} AI tell(s): {', '.join(hits[:6])}"
        except FileNotFoundError as e:
            tell_err = f"tell list missing: {e}"
    chk("on-screen Arabic passes the AI-tell list", tell_err is None,
        tell_err or f"{len(onscreen) if tell_path else 0} Arabic line(s) clean")

    # LISTEN.md: a film with sound ships three timestamps and what was heard
    ls_err = None
    if T["gate.listen_md_required"]:
        lp = os.path.splitext(a.mp4)[0] + "_LISTEN.md"
        if not os.path.exists(lp):
            ls_err = f"no {os.path.basename(lp)} beside the film"
        else:
            rows = [ln for ln in open(lp, encoding="utf-8").read().split("\n")
                    if ln.strip().startswith("|") and "---" not in ln and "Time" not in ln]
            if len(rows) < 3:
                ls_err = f"{len(rows)} timestamp row(s), need 3"
    chk("LISTEN.md carries three timestamps", ls_err is None,
        ls_err or "3 timestamps with what was heard")

    # -- fidelity checks added after the user rejected a gate-CLEAN film ----------------
    # 1. a rolling prop must turn about its own axis, at the rate its travel implies
    roll_err = None
    roll = (plan or {}).get("rolling")
    if roll and lane == "push":
        try:
            import importlib.util as _ilu
            spec = _ilu.spec_from_file_location("fidelity", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build", "fidelity.py"))
            fid = _ilu.module_from_spec(spec); spec.loader.exec_module(fid)
            t0, t1 = float(roll["from_s"]), float(roll["to_s"])
            cx0, cy0 = float(roll["cx"]), float(roll["cy"])
            cx1 = float(roll.get("cx_to", cx0))
            rad = float(roll["radius_px"])
            g = []
            for tt in (t0, t1):
                raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(tt), "-i", a.mp4, "-frames:v", "1",
                                      "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
                import numpy as _np
                g.append(_np.frombuffer(raw, dtype=_np.uint8).reshape(p["height"], p["width"]).astype(_np.float32))
            # Rotation is measured by searching for the angle that minimises the difference
            # between the two discs, not by correlating a 1-D angular profile. The profile method
            # read 30 deg on a stone whose rig applied 210.5 and whose pixels agree to half a
            # degree: a densely mottled surface has no dominant angular signature to lock onto.
            from PIL import Image as _Img
            R = max(8, int(round(rad * 0.90)))
            def _disc(img, cx, cy):
                x0, y0 = int(round(cx - R)), int(round(cy - R))
                x0 = max(0, min(x0, img.shape[1] - 2 * R)); y0 = max(0, min(y0, img.shape[0] - 2 * R))
                return img[y0:y0 + 2 * R, x0:x0 + 2 * R]
            da, db = _disc(g[0], cx0, cy0), _disc(g[1], cx1, cy0)
            _yy, _xx = _np.mgrid[0:2 * R, 0:2 * R]
            _mask = (((_xx - R) ** 2 + (_yy - R) ** 2) <= (R * 0.82) ** 2)
            best = (0.0, 1e18)
            for _ang in range(-180, 180, 2):
                _rot = _np.array(_Img.fromarray(db.astype(_np.uint8)).rotate(-_ang, resample=_Img.BILINEAR,
                                                                         center=(R, R)), dtype=_np.float32)
                _d = float(_np.abs(da - _rot)[_mask].mean())
                if _d < best[1]:
                    best = (_ang, _d)
            _c = best[0]
            for _ang in (_c - 1.5, _c - 1.0, _c - 0.5, _c + 0.5, _c + 1.0, _c + 1.5):
                _rot = _np.array(_Img.fromarray(db.astype(_np.uint8)).rotate(-_ang, resample=_Img.BILINEAR,
                                                                         center=(R, R)), dtype=_np.float32)
                _d = float(_np.abs(da - _rot)[_mask].mean())
                if _d < best[1]:
                    best = (_ang, _d)
            meas = float(best[0])
            peak = float(best[1])
            travel = float(roll.get("travel_px") or 0.0)
            exp = fid.expected_rotation(travel, rad) if travel else None
            floor = float(T["gate.rolling_min_rotation_deg"])
            # The search reports an angle in (-180, 180], so a 210 degree turn arrives as -150.
            # Compare on the circle: a straight difference calls a correct turn wrong by 360.
            def _circ(a_, b_):
                return abs(((a_ - b_ + 180.0) % 360.0) - 180.0)
            if abs(meas) < floor:
                roll_err = f"measured {meas:.0f} deg over {t1 - t0:.1f}s, floor {floor:.0f} deg: the surface does not turn"
            elif exp is not None and _circ(meas, exp) > exp * float(T["gate.rolling_rate_tolerance_pct"]) / 100.0:
                roll_err = (f"measured {meas:.0f} deg but rolling without slipping over {travel:.0f}px "
                            f"expects {exp:.0f} deg (tolerance {T['gate.rolling_rate_tolerance_pct']}%, "
                            f"circular difference {_circ(meas, exp):.0f} deg)")
            detail_ok = (f"measured {meas:.0f} deg over {t1 - t0:.1f}s, expected {exp:.0f} deg for "
                         f"{travel:.0f}px travel (corr {peak:.2f})") if exp is not None else f"measured {meas:.0f} deg"
        except Exception as e:      # a broken measurement is a failure, never a pass
            roll_err = f"rotation could not be measured: {e}"
            detail_ok = roll_err
    else:
        roll_err = None
        detail_ok = "no rolling object declared in the plan"
    chk("rolling object turns about its own axis", roll_err is None, roll_err or detail_ok)

    # 2. principal pose against the source, measured the same way on both
    pose_err = None
    sp = (plan or {}).get("source_pose")
    if sp:
        try:
            import importlib.util as _ilu
            spec = _ilu.spec_from_file_location("fidelity2", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build", "fidelity.py"))
            fid = _ilu.module_from_spec(spec); spec.loader.exec_module(fid)
            import numpy as _np
            tol = T["gate.pose_tolerance"] or {}
            worst = None
            for beat in sp:
                raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(beat["t"]), "-i", a.mp4, "-frames:v", "1",
                                      "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
                fr = _np.frombuffer(raw, dtype=_np.uint8).reshape(p["height"], p["width"]).astype(_np.float32)
                if beat.get("region"):
                    x0, y0, x1, y1 = [int(v) for v in beat["region"]]
                    fr = fr[y0:y1, x0:x1]
                got = fid.pose_metrics_v2(fr)
                if not got:
                    pose_err = f"could not find the figure at {beat['t']}s"
                    break
                for k in ("head_frac", "centroid_up", "spread", "leg_split_frac"):
                    if beat.get(k) is None:
                        continue
                    d = abs(got[k] - float(beat[k]))
                    lim = float(tol.get(k, 0))
                    if d > lim:
                        pose_err = (f"{beat.get('beat', beat['t'])} {k}: replica {got[k]} vs source "
                                    f"{beat[k]}, off by {d:.2f} (tolerance {lim})")
                    if worst is None or d / max(lim, 1e-6) > worst[1]:
                        worst = (f"{beat.get('beat', beat['t'])} {k}", d / max(lim, 1e-6))
            if pose_err is None:
                pose_detail = f"worst element {worst[0]} at {worst[1] * 100:.0f}% of tolerance" if worst else "all beats within tolerance"
            else:
                pose_detail = pose_err
        except Exception as e:
            pose_err = f"pose could not be measured: {e}"
            pose_detail = pose_err
    else:
        pose_detail = "no source pose declared in the plan"
    chk("principal pose matches the source", pose_err is None, pose_detail)

    # 3. the figure must be pushing, not walking: both hands in contact and the head leading the feet
    push_err = None
    pp = (plan or {}).get("push_pose")
    if pp:
        try:
            import importlib.util as _ilu3
            spec = _ilu3.spec_from_file_location("fidelity3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build", "fidelity.py"))
            fid3 = _ilu3.module_from_spec(spec); spec.loader.exec_module(fid3)
            import numpy as _np3
            contacts, leads = [], []
            for tt in pp.get("times", []):
                raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(tt), "-i", a.mp4, "-frames:v", "1",
                                      "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
                fr = _np3.frombuffer(raw, dtype=_np3.uint8).reshape(p["height"], p["width"]).astype(_np3.float32)
                x0, y0, x1, y1 = [int(v) for v in pp["region"]]
                sub = fr[y0:y1, x0:x1]
                contacts.append(fid3.hand_contacts(sub))
                leads.append(fid3.head_lead(sub[:, :pp.get("figure_w", sub.shape[1])]))
            need = int(pp.get("min_contacts", 2)); lead_floor = float(pp.get("min_head_lead", 0.10))
            bad_c = [c for c in contacts if c is None or c < need]
            bad_l = [l for l in leads if l is None or l < lead_floor]
            if bad_c:
                push_err = f"hands not both on the stone at {len(bad_c)}/{len(contacts)} sampled beats (contacts {contacts})"
            elif bad_l:
                push_err = f"head does not lead the feet at {len(bad_l)}/{len(leads)} beats (head_lead {leads}, floor {lead_floor})"
            push_detail = f"contacts {contacts}, head_lead {leads}"
        except Exception as e:
            push_err = f"push pose could not be measured: {e}"
            push_detail = push_err
    else:
        push_detail = "no push_pose declared in the plan"
    chk("figure pushes: both hands on the prop, head leading", push_err is None, push_err or push_detail)


    # -- rig geometry, read from the builder's own joint log -----------------------------
    # Declared geometry, not pixels: the joints are the numbers the rig drew, and the prop
    # rotation is the angle it applied. A mask inferred from the picture is how a harness
    # counted the stone as figure on 11 Dec.
    kin2 = os.path.splitext(a.mp4)[0] + ".kinematics.json"

    # -- the spec-derived questions a written-spec exemption asks instead of a source profile --
    _ser = {}

    def _band_series():
        """One decode: mean luma and mean |diff| per band the spec declares, 180x320 at 30 fps."""
        if "v" in _ser:
            return _ser["v"]
        w, h = 180, 320
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", a.mp4, "-vf",
             f"fps=30,scale={w}:{h}:flags=area,format=gray", "-f", "rawvideo", "-"],
            capture_output=True).stdout
        n = len(raw) // (w * h)
        lay = EX_SPEC.get("layout") or {}
        bands = [tuple(lay.get("header_px") or [0, 96])] + [tuple(b) for b in (lay.get("panels_px") or [])]
        if n < 3 or not bands:
            _ser["v"] = (None, None, bands)
            return _ser["v"]
        fr = np.frombuffer(raw[: n * w * h], dtype=np.uint8).reshape(n, h, w).astype(np.float32)
        rows = [(int(round(b0 / 1920.0 * h)), max(int(round(b0 / 1920.0 * h)) + 1,
                                                   int(round(b1 / 1920.0 * h)))) for b0, b1 in bands]
        lum = np.zeros((n, len(rows)), dtype=np.float32)
        dif = np.zeros((n, len(rows)), dtype=np.float32)
        for k in range(n):
            for j, (y0, y1) in enumerate(rows):
                lum[k, j] = fr[k, y0:y1].mean()
                if k:
                    dif[k, j] = np.abs(fr[k, y0:y1] - fr[k - 1, y0:y1]).mean()
        _ser["v"] = (lum, dif, bands)
        return _ser["v"]

    def _spec_panels():
        """Count the equal bands the panel borders cut the encoded frame into."""
        w, h = 1080, 1920
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", f"{dur / 2.0:.2f}", "-i", a.mp4, "-frames:v", "1",
             "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
        if len(raw) < w * h:
            return None, "could not read a frame to measure the panel borders"
        fr = np.frombuffer(raw[: w * h], dtype=np.uint8).reshape(h, w)
        face = fr[:, int(w * 0.46):].mean(axis=1) > 30.0
        runs, i = [], 0
        while i < h:
            if face[i]:
                j = i
                while j < h and face[j]:
                    j += 1
                if j - i > 40:
                    runs.append((i, j - 1, j - i))
                i = j
            else:
                i += 1
        if len(runs) < 2:
            return None, f"{len(runs)} lit panel face(s) found in the encoded frame: the layout is unmeasured"
        heights = [r[2] for r in runs]
        pitch = [runs[k + 1][0] - runs[k][0] for k in range(len(runs) - 1)]
        return {"heights": heights, "pitch": pitch, "count": len(runs)}, None

    def _spec_beats():
        """Every state change the spec declares has to be visible in the encoded pixels."""
        lum, dif, bands = _band_series()
        items = EX_SPEC.get("state_changes") or []
        if dif is None:
            chk("lane comparison: the spec's state changes are visible in the encoded file", False,
                "the film could not be decoded into bands")
            return
        if not items:
            chk("lane comparison: the spec declares the picture's state changes", False,
                "the spec declares no state_changes: a film with no declared change has nothing to check")
            return
        med = np.median(dif, axis=0)
        rows = []
        for it in items:
            tb = float(it.get("t") or 0.0)
            pi = int(it.get("panel", 0))
            bi = 0 if pi < 0 else min(pi + 1, dif.shape[1] - 1)
            i0 = max(0, int(round((tb - 0.10) * 30.0)))
            i1 = min(dif.shape[0] - 1, int(round((tb + 0.50) * 30.0)))
            peak = float(dif[i0:i1 + 1, bi].max()) if i1 >= i0 else 0.0
            base = max(float(med[bi]), 0.02)
            rows.append((tb, pi, round(peak / base, 2), str(it.get("what") or "")))
        bad = [r for r in rows if r[2] < 1.8]
        worst = min(rows, key=lambda r: r[2])
        chk("lane comparison: every state change the spec declares is visible in the encoded file",
            not bad,
            (f"{len(bad)} not visible: " + "; ".join(f"{r[0]}s panel {r[1]} x{r[2]}" for r in bad[:4]))
            if bad else
            f"weakest {worst[0]}s panel {worst[1]} at x{worst[2]} of its panel's median frame change; "
            f"ratios {[r[2] for r in rows]}")

    def _spec_header():
        """The header carries the argument, and flips where the spec says it does."""
        hdr = EX_SPEC.get("header") or {}
        wa = (str(hdr.get("a") or "").split() or [""])[-1]
        wb = (str(hdr.get("b") or "").split() or [""])[-1]
        flip = float(hdr.get("flip_s") if hdr.get("flip_s") is not None else -1.0)
        lp = os.path.splitext(a.mp4)[0] + ".labels.json"
        first = {}
        if os.path.exists(lp):
            with open(lp, encoding="utf-8") as fh:
                for fr in json.load(fh):
                    for it in fr.get("items", []):
                        if it.get("kind") == "text" and it.get("text") and it["text"] not in first:
                            first[it["text"]] = fr["t"]
        ok = (wa in first and first[wa] <= 0.5 and wb in first and flip >= 0
              and abs(first[wb] - flip) <= 0.4)
        chk("lane comparison: the header carries the argument and flips where the spec says",
            ok,
            f"{wa!r} first seen {first.get(wa)}s (needs <=0.5), {wb!r} first seen {first.get(wb)}s "
            f"(spec flip {flip}s, tolerance 0.4)")

    def _spec_payoff():
        """The payoff lands where the spec puts it, read as a luma jump in its own panel."""
        lum, dif, bands = _band_series()
        pay = float(EX_SPEC.get("payoff_s") or 0.0)
        pi = int((EX_SPEC.get("payoff") or {}).get("panel", 0))
        bi = 0 if pi < 0 else min(pi + 1, (lum.shape[1] - 1) if lum is not None else 0)
        if lum is None or pay <= 0:
            chk("lane comparison: the payoff lands where the spec puts it", False,
                "no decodable bands or no payoff_s in the spec")
            return
        before = float(lum[max(0, int((pay - 1.5) * 30)):max(1, int((pay - 0.2) * 30)), bi].mean())
        after = float(lum[int((pay + 1.2) * 30):int((pay + 2.6) * 30), bi].mean())
        chk("lane comparison: the payoff lands where the spec puts it", after - before >= 8.0,
            f"panel {pi} luma {before:.1f} -> {after:.1f} around {pay}s (+{after - before:.1f}, floor +8)")

    if lane == "comparison":
        # What a comparison film actually claims: two panels, no cuts, a counter that carries the
        # argument, and a payoff where the source puts it. Measured from the encoded file and the
        # draw log, the same way the scorecard reads them.
        # the clean reference written by deconstruct.py has no "profile" wrapper; the older
        # hand-written profiles do. Accept both rather than silently comparing against nothing.
        prof = (ref_profile or {}).get("profile") or (ref_profile or {})
        if prof.get("payoff_pct") is None and _src0.get("id"):
            # the clean reference carries motion and layout; the payoff position lives in the
            # hand-written profile beside it, so read it from there rather than comparing to nothing
            _alt = STUDIO_DIR / "profiles" / f"{_src0['id']}.json"
            if _alt.exists():
                _altp = json.loads(_alt.read_text(encoding="utf-8"))
                _altp = _altp.get("profile") or _altp
                prof = dict(_altp, **{k: v for k, v in prof.items() if v is not None})
        pnl = (plan or {}).get("panels") or {}
        if EX_SPEC is not None:
            _want = int(((EX_SPEC.get("panels") or {}).get("count")) or 0)
            _bands, _berr = _spec_panels()
            _ok = (_berr is None and _bands["count"] == _want
                   and (max(_bands["heights"]) - min(_bands["heights"])) <= 3
                   and (max(_bands["pitch"]) - min(_bands["pitch"])) <= 3)
            chk("lane comparison: equal stacked panels, counted off the encoded frame", _ok,
                _berr or f"{_bands['count']} lit panel faces, heights {_bands['heights']}, "
                         f"pitch {_bands['pitch']} (spec {_want} equal)")
            _spec_beats()
            _spec_header()
            _spec_payoff()
        else:
            src_pnl = prof.get("panels") or {}
            same_layout = (int(pnl.get("count") or 0) == int(src_pnl.get("count") or 0)
                           and str(pnl.get("layout") or "") == str(src_pnl.get("layout") or ""))
            chk("lane comparison: panel layout matches the source", same_layout,
                f"plan {pnl.get('count')}/{pnl.get('layout')} vs source {src_pnl.get('count')}/{src_pnl.get('layout')}")
        declared_cuts = int(((plan or {}).get("hard_cuts")) if (plan or {}).get("hard_cuts") is not None else 0)
        measured_cuts = len(changes)
        _sct = int(T["gate.comparison_state_change_tolerance"])
        if EX_SPEC is not None:
            pass                       # the state changes, the header and the payoff are measured above
        elif declared_cuts > 0:
            # a lane that cuts: the change points are cuts, so compare them to the declared count
            chk("lane comparison: cut count matches the source", abs(measured_cuts - declared_cuts) <= 1,
                f"{measured_cuts} measured change points vs {declared_cuts} declared hard cuts (tolerance 1)")
        else:
            # A 0-cut film: the change points are state changes, not cuts, and comparing them to
            # zero refused every film with a turn in it (11 Dec). This is a SELF-CONSISTENCY check,
            # not a parity check: it compares the picture to a number the plan declares, and the
            # source's own change points have not been measured. It catches a film that drifts from
            # its own claim. It cannot catch a claim that is wrong about the source.
            declared_states = (plan or {}).get("state_changes")
            if declared_states is None:
                chk("lane comparison: picture changes match the plan's declared state changes", False,
                    "the plan declares no state_changes: change points unmeasured against a claim, which is not a pass")
            else:
                chk(f"lane comparison: picture changes match the plan's {int(declared_states)} declared state "
                    f"changes (self-consistency, not parity)",
                    abs(measured_cuts - int(declared_states)) <= _sct,
                    f"{measured_cuts} measured change points vs {int(declared_states)} declared state changes "
                    f"(tolerance {_sct}); the source's own change points are not measured")
        lbl = None
        lpath = os.path.splitext(a.mp4)[0] + ".labels.json"
        if os.path.exists(lpath):
            with open(lpath, encoding="utf-8") as fh:
                _lf = json.load(fh)
            seen, times = set(), []
            for fr in _lf:
                for it in fr.get("items", []):
                    if it.get("kind") != "text":
                        continue
                    s = re.sub(r"\s+", "", str(it.get("text", "")))
                    if re.search(r"(?:DAY|يوم)[\d٠-٩]+", s, re.I) or re.fullmatch(r"[\d٠-٩]+", s):
                        if s not in seen:
                            seen.add(s); times.append(fr["t"])
            lbl = (len(seen), times)
        chk_src("lane comparison: the counter carries the argument",
            bool(lbl) and lbl[0] >= 5 and (lbl[1][0] if lbl[1] else 99) <= 0.5,
            f"{lbl[0] if lbl else 0} distinct counter states, first at {lbl[1][0] if lbl and lbl[1] else 'n/a'}s")
        if lbl and lbl[1] and prof.get("payoff_pct") is not None:
            # DEFINITION CHANGED 12 Dec 2026: "completes" is when the counter's FINAL value first
            # appears, not when the last new value appears. A film that rewinds to its opening
            # frame passes back through unseen intermediate values on the way down, and the old
            # reading counted the rewind's own frames as later counter states (98% for a payoff
            # that lands at 86%). The tolerance is unchanged.
            def _val(s_):
                d = re.sub(r"[^0-9٠-٩]", "", s_).translate(str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789"))
                return int(d) if d else -1
            final = max(seen, key=_val)
            firsts = {}
            for fr in _lf:
                for it in fr.get("items", []):
                    if it.get("kind") != "text":
                        continue
                    s_ = re.sub(r"\s+", "", str(it.get("text", "")))
                    if s_ == final and s_ not in firsts:
                        firsts[s_] = fr["t"]
            cpl = firsts.get(final, lbl[1][-1]) / dur * 100.0
            chk_src("lane comparison: payoff lands where the source's does",
                abs(cpl - float(prof["payoff_pct"])) <= 3.0,
                f"counter completes at {cpl:.1f}% vs source {prof['payoff_pct']}% (tolerance 3 points)")
        else:
            chk_src("lane comparison: payoff lands where the source's does", False,
                "no counter completion or no source payoff_pct to compare against")
    if lane == "push" and not os.path.exists(kin2):
        chk("rig geometry: knees, hip, trailing leg, slip, stride, spin", False,
            f"no {os.path.basename(kin2)} beside the film: rig geometry unmeasured")
    elif lane == "push":
        try:
            import importlib.util as _ilup
            _sp = _ilup.spec_from_file_location(
                "pose_audit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build", "pose_audit.py"))
            _pa = _ilup.module_from_spec(_sp); _sp.loader.exec_module(_pa)
            _cfg = {k: T.get(k) for k in ("knee_min_clearance_px", "push_hip_min_px", "trailing_leg_ext",
                                          "trailing_knee_clearance_px", "foot_slip_max_px", "stone_rot_min_deg",
                                          "stone_rot_rate_deg_s", "stone_turns_min", "roll_window_s",
                                          "roll_window_dead_deg")}
            with open(kin2, encoding="utf-8") as _fh:
                _res = _pa.audit(json.load(_fh), actor_id="doer", cfg=_cfg)
            _pv = _pa.verdict(_res)
            for _k, _label in (("knee_clearance", "knees stay off the ground"),
                               ("push_hip", "hip height while pushing"),
                               ("trailing_leg", "trailing leg drives out to 90-95% of reach"),
                               ("trailing_knee", "trailing knee clearance"),
                               ("foot_slip", "planted foot does not skate"),
                               ("stride_alternation", "legs alternate, never frozen"),
                               ("stone_rotation", "stone spins a full turn while rolling"),
                               ("stone_rotation_windows", "stone turns in every 3 s window of the roll"),
                               ("stone_turns", "stone turns at least two and a half times")):
                _ok, _det = _pv[_k]
                chk(_label, _ok, _det)
        except Exception as _e:
            chk("rig geometry: knees, hip, trailing leg, slip, stride, spin", False,
                f"pose audit could not run: {_e}")

    # -- the exemption is audited after the fact: it must describe checks this run produced ----
    if EX is not None:
        _names = [c["check"] for c in checks]
        for _ex in EX["exempts"]:
            if _ex["substitute"] not in _names:
                chk("written-spec exemption covers checks this run produced", False,
                    f"the exemption names {_ex['substitute']!r}, which did not run: a stale exemption "
                    f"is not a pass")
                break
        else:
            for c in checks:
                if any(c["check"] == _ex["substitute"] for _ex in EX["exempts"]):
                    c["exempt"] = True
    if EX_ERR:
        chk("written-spec exemption is valid", False, EX_ERR)

    fails = [c for c in checks if not c["pass"]]
    exempted = [c for c in checks if c.get("exempt")]
    print(f"\n{os.path.basename(a.mp4)}  {dur}s  {p['width']}x{p['height']}")
    # Reported, never gated. There is no size rule in the library and this is not one: a 15 MiB
    # ceiling was removed from ENCODING.md on 13 Dec 2026 because it could not name a platform, a
    # measurement or a person behind it. The size is printed so a delivery limit that ever bites
    # leaves an event to cite instead of a remembered figure.
    size_bytes = os.path.getsize(a.mp4)
    size_mib = size_bytes / 1048576.0
    print(f"  size    {size_mib:.2f} MiB, {size_bytes} bytes at {dur}s  (reported, not gated)")
    print(f"  library {LIB_INFO['path']} v{LIB_INFO['version']} rules sha256 {LIB_CONTENT[:12]} "
          f"(file {LIB_HASH[:12]}, {LIB_INFO['rule_count']} rules, "
          f"inputs {str(LIB_INFO.get('inputs_sha256'))[:12]})")
    print(f"  plan    {plan_path}" + (f"  cited {', '.join(cited)}" if cited and not plan_err else ""))
    if EX is not None:
        print(f"  exemption {EX['name']}: {EX['reason']}")
        print(f"            derived from {EX['derived_from']['path']} sha256 {EX_SHA[:12]}; "
              f"{len(exempted)} of {len(checks)} checks were asked of that spec instead of a source "
              f"profile. This is not a source-parity pass.")
        for _ex in EX["exempts"]:
            print(f"            replaces: {_ex['check']}  (would need: {_ex['would_need']})")
    if EX_ERR:
        print(f"  exemption invalid: {EX_ERR}")
    for c in checks:
        tag = "EXEMPT-PASS" if (c.get("exempt") and c["pass"]) else ("PASS" if c["pass"] else "FAIL")
        print(f'  {tag:<11} {c["check"]:<44} {c["detail"]}')
    verdict = "refused" if fails else ("exempted" if exempted else "pass")
    print(f"\n  {len(checks) - len(fails)}/{len(checks)} pass" + (
        "  -> REFUSED" if verdict == "refused" else
        ("  -> EXEMPTED (spec-derived, not a source-parity pass)" if verdict == "exempted" else "")))
    out = {
        "file": a.mp4, "duration_s": dur,
        "reported": {"bytes": size_bytes, "mib": round(size_mib, 2), "duration_s": dur,
                     "note": "size is reported, not gated: the library declares no size cap"},
        "checks": checks, "verdict": verdict,
        "passed": len(checks) - len(fails), "total": len(checks), "library": LIB_INFO,
        "plan": {"path": plan_path, "cited": cited, "error": plan_err,
                 "source_video": (plan or {}).get("source_video")},
        "exemption": None if EX is None else {
            "path": ex_path, "name": EX["name"], "reason": EX["reason"],
            "derived_from": EX["derived_from"], "spec_sha256": EX_SHA,
            "replaces": [e["check"] for e in EX["exempts"]],
            "substituted": [c["check"] for c in exempted],
            "error": EX_ERR,
        },
    }
    dest = a.json_out or os.path.join(os.path.dirname(os.path.abspath(a.mp4)), os.path.basename(a.mp4) + ".gate.json")
    with open(dest, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    # 0 is a measured pass, 1 a refusal, 3 a spec-derived exemption: never confused by a script
    return 0 if not fails and not exempted else (1 if fails else 3)


if __name__ == "__main__":
    sys.exit(main())