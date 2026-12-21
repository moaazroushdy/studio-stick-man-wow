#!/usr/bin/env python3
"""check_pipeline.py - validates the pipeline definition and the artifacts the roles hand over.

The pipeline is a set of claims: this stage is owned by this role, this gate measures this, this
artifact exists before that one starts. This script turns those claims into checks, so a pipeline
document that has drifted from the repository fails instead of being admired.

Modes:
  (default)                      validate workflows/studio-pipeline/pipeline.json against the repo
  --plan FILE                    a film plan cites a measured source and carries the details law
  --slate FILE [--require-approved] [--capacity]
                                 every slot in a day is complete or recorded as refused
  --treatment FILE --spec FILE   every claim labelled, every verified claim carries a URL, length matches
  --packaging FILE               title scored, description asks a question, tags in both languages
  --audio-licences FILE --audio-dir DIR
                                 every audio file used resolves to a licence line
  --take-log FILE                every recorded take has a hash, a sample rate and a take number
  --v0 FILE                      the signed V0 artifact: twelve fields, none empty, score in a band

Exit: 0 pass, 1 fail, 2 cannot check.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PIPE = ROOT / "workflows" / "studio-pipeline" / "pipeline.json"
FAILS, NOTES = [], []


def fail(m):
    FAILS.append(m)


def ok(m):
    NOTES.append(m)


def cmd_paths(command):
    """Every repo file a gate command names, so the gate cannot cite a script that is not there."""
    out = set()
    for tok in re.split(r"[\s]+", command):
        tok = tok.strip("`'\"")
        if tok.endswith(".py") and not tok.startswith("-"):
            out.add(tok)
    return out


def validate(d, label):
    """The rules every pipeline in this repo keeps, whichever channel it runs.

    Split out of check_pipeline() on 2026-12-21, when the dawah channel got its own line: the
    Closa-specific asserts below belong to that pipeline alone, and a second pipeline validated
    against them would fail for the wrong reason. Nothing here is new law, it is the same checks
    applied to every workflows/*/pipeline.json the repo carries.
    """
    stages, gates = d.get("stages", []), {g["id"]: g for g in d.get("gates", [])}
    if not stages:
        fail(f"{label}: no stages")
    if not gates:
        fail(f"{label}: no gates")

    for s in stages:
        owner = s.get("owner")
        if not (ROOT / "agents" / str(owner) / "PROMPT.md").exists():
            fail(f"{label} {s['id']}: owner '{owner}' has no agents/{owner}/PROMPT.md")
        if not (ROOT / "agents" / str(owner) / "SKILL.md").exists():
            fail(f"{label} {s['id']}: owner '{owner}' has a prompt and no skill")
        if s.get("gate") not in gates:
            fail(f"{label} {s['id']}: gate {s.get('gate')} is not defined")
        if not s.get("artifacts"):
            fail(f"{label} {s['id']}: writes no artifact, so the stage did not happen")

    for g in gates.values():
        for p in cmd_paths(g.get("command", "")):
            if not (ROOT / p).exists() and not p.startswith("build/<film>"):
                fail(f"{label} {g['id']}: cites {p}, which is not in the repo")
        if not g.get("measure"):
            fail(f"{label} {g['id']}: has no measure - a gate that asserts is not a gate")
        if not g.get("command"):
            fail(f"{label} {g['id']}: has no command - a gate that cannot run is not a gate")

    ok(f"{label}: {len(stages)} stages, {len(gates)} gates")
    return stages, gates


def check_pipeline(path=PIPE, closa=True):
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    label = Path(path).parent.name
    stages, gates = validate(d, label)

    if not closa:
        return

    if len(d.get("cadence", {}).get("slots", [])) != d.get("cadence", {}).get("films_per_day"):
        fail("cadence: films_per_day does not match the number of slots")
    if d.get("delivery", {}).get("audio_lufs") != -14.0:
        fail("delivery: audio_lufs must be -14.0")
    if d.get("delivery", {}).get("true_peak_dbtp") != -1.0:
        fail("delivery: true_peak_dbtp must be -1.0")

    order = [s["id"] for s in stages]
    if "G5" not in gates:
        fail("no density gate: the 2026-12-11 finding would pass again")
    else:
        density_stage = next((s for s in stages if s.get("gate") == "G5"), None)
        post_stage = next((s for s in stages if s.get("id") == "S14"), None)
        if density_stage and post_stage and order.index(density_stage["id"]) > order.index(post_stage["id"]):
            fail("the density gate runs after posting")

    roles = [p.name for p in (ROOT / "agents").iterdir() if p.is_dir()]
    ok(f"{len(roles)} role prompts")
    for r in roles:
        if not (ROOT / "agents" / r / "SKILL.md").exists():
            fail(f"role {r} has a prompt and no skill")


def check_every_pipeline():
    """Every pipeline file in the repo, not just the one this script was written for."""
    check_pipeline()
    for path in sorted((ROOT / "workflows").glob("*/pipeline.json")):
        if path.resolve() == PIPE.resolve():
            continue
        check_pipeline(path, closa=False)


def check_plan(path):
    p = json.loads(Path(path).read_text(encoding="utf-8"))
    src = p.get("source_video") or {}
    for k in ("id", "views"):
        if not src.get(k):
            fail(f"plan: source_video.{k} is missing")
    # the read date is evidence, not a field the plan invents: it lives on the profile the plan cites
    prof = ROOT / "profiles" / f"{src.get('id')}.json"
    if not prof.exists():
        fail(f"plan: cites source {src.get('id')} with no profiles/{src.get('id')}.json")
    else:
        pj = json.loads(prof.read_text(encoding="utf-8"))
        if not pj.get("views_measured"):
            fail(f"plan: profiles/{src.get('id')}.json has no views_measured (no read date on the view count)")
        if str(pj.get("views")) != str(src.get("views")):
            fail(f"plan: views {src.get('views')} disagree with the profile's {pj.get('views')}")
    dl = p.get("details") or p.get("details_law") or {}
    for k in ("environmental_pressure", "motif", "final_image"):
        if not dl.get(k):
            fail(f"plan: details.{k} is empty")
    if not (dl.get("micro_action") or dl.get("micro_actions")):
        fail("plan: details.micro_action is empty")
    if not p.get("cited"):
        fail("plan: cited is empty - the plan does not cite the library")
    if not FAILS:
        ok(f"plan cites {src.get('id')} at {src.get('views')} views, measured in profiles/, with {len(p.get('cited'))} rules")


def check_slate(path, require_approved, capacity):
    s = json.loads(Path(path).read_text(encoding="utf-8"))
    slots = s.get("slots", [])
    if len(slots) != 3:
        fail(f"slate: {len(slots)} slots for a three-film day")
    total = 0.0
    for slot in slots:
        name = slot.get("slot", "?")
        film = slot.get("film")
        verdicts = slot.get("verdicts", {})
        refused = slot.get("refused")
        if refused:
            if not refused.get("gate") or not refused.get("number"):
                fail(f"slot {name}: refused with no gate and no number")
            continue
        if not film:
            fail(f"slot {name}: no film and no recorded refusal")
            continue
        for g in ("plan", "spec", "render", "density", "gate"):
            v = verdicts.get(g)
            if not v:
                fail(f"slot {name} ({film}): no {g} verdict")
            elif str(v).upper().startswith("FAIL") or str(v).upper().startswith("REFUS"):
                fail(f"slot {name} ({film}): {g} verdict is {v}")
        if require_approved and not slot.get("approved_by"):
            fail(f"slot {name} ({film}): no producer approval recorded")
        if capacity:
            t = slot.get("wall_time_s")
            if not isinstance(t, (int, float)):
                fail(f"slot {name} ({film}): no wall_time_s, so capacity is a claim")
            else:
                total += t
                window = slot.get("window_s", 7200)
                if t > window:
                    fail(f"slot {name} ({film}): {t}s exceeds its {window}s window")
    if capacity and slots:
        ok(f"capacity: {len(slots)} films, mean {total/max(len(slots),1):.0f}s per film")
    if not FAILS:
        ok(f"slate {Path(path).name}: every slot complete or recorded as refused")


def check_treatment(tpath, spath):
    text = Path(tpath).read_text(encoding="utf-8")
    claims = [ln for ln in text.splitlines() if ln.strip().startswith("- ") and len(ln) > 40]
    if not claims:
        fail("treatment: no claim lines found (expected '- ' lines)")
    for ln in claims:
        if not re.search(r"\[(verified|assumed|hypothesis)\]", ln, re.I):
            fail(f"treatment: unlabelled claim: {ln.strip()[:70]}")
        elif re.search(r"\[verified\]", ln, re.I):
            # a verified claim cites something a reader can open: a URL, or a path that exists in the repo
            has_url = "http" in ln
            has_path = any((ROOT / tok.strip("`.,;:()")).exists()
                           for tok in ln.split()
                           if not tok.startswith("http") and ("/" in tok or "." in tok))
            if not (has_url or has_path):
                fail(f"treatment: verified claim with no URL and no repo path: {ln.strip()[:70]}")
    if spath:
        spec = json.loads(Path(spath).read_text(encoding="utf-8"))
        m = re.search(r"(\d+(?:\.\d+)?)\s*(?:s|ث|ثانية)", text)
        if not m:
            fail("treatment: no stated length found")
        elif abs(float(m.group(1)) - float(spec.get("duration_s", 0))) > 2.0:
            fail(f"treatment: states {m.group(1)}s, spec is {spec.get('duration_s')}s")
    if not FAILS:
        ok(f"treatment: {len(claims)} claims, all labelled")


def check_packaging(path):
    p = json.loads(Path(path).read_text(encoding="utf-8"))
    if not p.get("title"):
        fail("packaging: no title")
    score = p.get("title_score")
    if not isinstance(score, (int, float)) or score < 7:
        fail(f"packaging: title_score {score} is under 7/9")
    if p.get("titles_scored", 0) < 25:
        fail(f"packaging: {p.get('titles_scored')} titles scored, the rule is 25")
    if not re.search(r"[?\u061F]", p.get("description") or ""):
        fail("packaging: the description asks no question, so it earns no comment")
    for k in ("tags_ar", "tags_en"):
        if not p.get(k):
            fail(f"packaging: {k} is empty")
    if not p.get("category"):
        fail("packaging: no category")
    if not p.get("poster_frame_s"):
        fail("packaging: no poster frame timestamp")
    if not FAILS:
        ok(f"packaging: title scored {score}/9 from {p.get('titles_scored')} candidates")


def check_audio(lic_path, audio_dir):
    text = Path(lic_path).read_text(encoding="utf-8")
    files = [p for p in Path(audio_dir).rglob("*") if p.suffix.lower() in (".wav", ".mp3", ".ogg", ".m4a", ".flac")]
    cc0_dir = "audio-library" in str(audio_dir) and "CC0" in text
    for f in files:
        if f.name in text or str(f).split("shorts-studio/")[-1] in text:
            continue
        if cc0_dir:
            continue
        fail(f"audio: {f.name} has no licence line in {Path(lic_path).name}")
    if not files:
        fail("audio: no audio files found, so this check proved nothing")
    if not FAILS:
        ok(f"audio: {len(files)} files, every one covered")


def check_take_log(path):
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    takes = d.get("takes", [])
    if not takes:
        fail("take log: no takes")
    for t in takes:
        for k in ("file", "sha256", "sample_rate", "take"):
            if not t.get(k):
                fail(f"take log: take {t.get('take','?')} has no {k}")
    if not FAILS:
        ok(f"take log: {len(takes)} takes, all hashed")


V0_FIELDS = [
    "seed_viewer", "demand_evidence", "one_promise", "packaging_candidates",
    "opening", "hook", "retention_architecture", "share_save_comment",
    "emotion_arc", "score", "tournament_log", "hard_gate_verdicts",
]


def _empty(v):
    if v is None:
        return True
    if isinstance(v, str):
        return not v.strip()
    if isinstance(v, (list, dict, tuple, set)):
        return len(v) == 0
    return False


def check_v0(path):
    """G-1: the signed V0 artifact, before a script exists.

    The contract is skills/bounded-hill-climbing/SKILL.md, "Viral Front Gate artifact and
    weights": twelve fields, an empty one is a fail, and the score decides what happens next
    (>=75 publish-eligible, 60-74 fix one named variable and re-score once, <60 reject or
    redesign). GATES.md adds the one way through a low score: a logged owner override.
    """
    p = Path(path)
    if not p.exists():
        fail(f"v0 {path}: no artifact - a film with no signed V0 has not passed the front gate")
        return
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"v0 {path}: not readable JSON ({exc})")
        return
    if not isinstance(d, dict):
        fail(f"v0 {path}: the artifact is not an object")
        return

    checked = 0
    bad_fields = 0
    for field in V0_FIELDS:
        checked += 1
        if field not in d:
            bad_fields += 1
            fail(f"v0 {path}: {field} is missing - an empty field is a fail")
        elif _empty(d[field]):
            bad_fields += 1
            fail(f"v0 {path}: {field} is empty - an empty field is a fail")

    override = d.get("owner_override")
    rescore = d.get("rescore") if not _empty(d.get("rescore")) else d.get("rescore_log")
    score = d.get("score")
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        fail(f"v0 {path}: score is not a number - the front gate is a calibrated score, not a yes")
    elif score >= 75:
        if not bad_fields:
            ok(f"v0 {path}: score {score} is publish-eligible (>=75), {checked} fields checked")
    elif score >= 60:
        if _empty(rescore) and _empty(override):
            fail(f"v0 {path}: score {score} sits in 60-74 - fix one named variable and re-score once "
                 f"(rescore/rescore_log) or record owner_override; neither is recorded")
        elif not bad_fields:
            ok(f"v0 {path}: score {score} in 60-74 with the follow-up recorded, {checked} fields checked")
    else:
        if _empty(override):
            fail(f"v0 {path}: score {score} is under 60 - reject or redesign; no owner_override recorded")
        elif not bad_fields:
            ok(f"v0 {path}: score {score} under 60, produced on a recorded owner override, "
               f"{checked} fields checked")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan")
    ap.add_argument("--slate")
    ap.add_argument("--require-approved", action="store_true")
    ap.add_argument("--capacity", action="store_true")
    ap.add_argument("--treatment")
    ap.add_argument("--spec")
    ap.add_argument("--packaging")
    ap.add_argument("--audio-licences")
    ap.add_argument("--audio-dir", default=str(ROOT / "audio-library"))
    ap.add_argument("--take-log")
    ap.add_argument("--v0", help="the signed V0 artifact to check (gate G-1)")
    ap.add_argument("--pipeline", help="validate this pipeline.json (default: every pipeline in workflows/)")
    a = ap.parse_args(argv)

    if a.plan:
        check_plan(a.plan)
    elif a.slate:
        check_slate(a.slate, a.require_approved, a.capacity)
    elif a.treatment:
        check_treatment(a.treatment, a.spec)
    elif a.packaging:
        check_packaging(a.packaging)
    elif a.audio_licences:
        check_audio(a.audio_licences, a.audio_dir)
    elif a.take_log:
        check_take_log(a.take_log)
    elif a.v0:
        check_v0(a.v0)
    elif a.pipeline:
        check_pipeline(a.pipeline, closa=Path(a.pipeline).resolve() == PIPE.resolve())
    else:
        check_every_pipeline()

    for n in NOTES:
        print(f"  ok    {n}")
    for f in FAILS:
        print(f"  FAIL  {f}")
    print("VERDICT:", "PASS" if not FAILS else "FAIL")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
