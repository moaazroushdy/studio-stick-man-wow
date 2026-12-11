#!/usr/bin/env python3
"""evaluate.py - the film measures itself against its own source, every time, and every miss
becomes a named rule or an accepted deviation with a reason.

Why this exists. On 11 Dec 2026 three character films passed the gate 31/31 while their frames
were plainly worse than the sources they copied. The gate measured structure; nothing measured
the film against the film it was copying, and nothing forced a miss to be written down. A miss
that is not written down is a miss that ships twice. So this pass runs after the encode and
compares the film to its own source on the same axes the gap study uses, with the same code:

  figure_weight  longest continuous bright run through a figure / frame height
  set_density    edge density (share of pixels with a strong gradient)
  palette        occupied 4x4x4-bit colour bins
  type_scale     label height / frame height, from the draw log
  cut_rhythm     measured change points against the plan's declared hard cuts
  motion_energy  mean frame-to-frame change against the source's measured motion curve

A miss is never a pass and never a verdict word. Each axis is either inside its threshold, or it
carries an accepted deviation in the film's deviations file with a reason and a rule id. A miss
with no deviation entry makes this script exit 1, so a pipeline that runs it cannot call the film
finished.

Usage:
  python3 build/evaluate.py --film out/film10.mp4 --source MBghiGJ6Gso \
      [--log out/film10.labels.json] [--plan build/plans/film10.plan.json] \
      [--record out/records/film10.json] [--deviations out/records/film10.deviations.json] \
      [--baseline workflows/studio-pipeline/source-measures.json] [--json]

Exit: 0 every axis passes or is an accepted deviation, 1 a miss has no deviation, 2 cannot measure.
"""
import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
import density_check as D  # noqa: E402
import camera as CAM  # noqa: E402
import frame_layout as FL  # noqa: E402

BASELINE = ROOT / "workflows" / "studio-pipeline" / "source-measures.json"
PROFILES = ROOT / "profiles"

# thresholds: how far under the source a film may sit before it is a miss
TOL = {"figure_weight": 0.90, "set_density": 0.85, "palette": 0.85}
# type floors as a share of frame height (gap study, 11 Dec)
# The label floor is the source's own measured label height (0.014 of frame height, measured on
# MBghiGJ6Gso at 20.0 s), rounded up to 1/70. The 1/48 that stood here was read off a screenshot
# cropped to 336x506 of a 640-row frame, which inflates every vertical share by 1.265, and it
# cannot coexist with the source's own three-column layout at a 1080 px width.
TYPE_FLOORS = {"numeral": 1 / 26, "label": 1 / 70, "verdict": 1 / 20}
# motion: ours against the source's own measured mean change
MOTION_BAND = (0.50, 2.00)
# how far a rendered camera may sit from the plan's camera before the shot is refused
CAM_TOL = {"cast_top": 0.060, "cast_bottom": 0.045, "figure_h": 0.060}
# a back view is symmetric about its own axis; a three-quarter view is not
SYMMETRY_FLOOR = 0.60
# the body's width at 0.55 of the figure's height, over the figure's height: the source measures
# 0.115 at the hip and 0.150 at the shoulder, and the fat version of these films measured 0.26+
PROPORTION_BAND = (0.09, 0.22)
# first frame against last frame: a film that closes on its opening frame sits far below this
LOOP_TOL = 0.020
RUN_W, RUN_H = 540, 960


def grey_frames(path, fps, w, h):
    cmd = ["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"fps={fps},scale={w}:{h}",
           "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    n = len(raw) // (w * h)
    if n == 0:
        raise SystemExit(f"evaluate: no frames decoded from {path}")
    return np.frombuffer(raw[: n * w * h], dtype=np.uint8).reshape(n, h, w)


def bright_run(a, thr=128):
    """Longest continuous run of bright pixels in any single column, as a share of frame height.

    Vectorised: a run is the cumulative count since the last dark pixel, so the answer is the
    maximum of (cumsum - cumsum at the last reset). Same number as the loop the gap study used.
    """
    h = a.shape[0]
    b = a >= thr
    c = np.cumsum(b, axis=0, dtype=np.int32)
    acc = np.maximum.accumulate(np.where(b, -1, c), axis=0)
    return float((c - acc).max()) / h


def film_measures(path, log=None, duration_s=None):
    frames = grey_frames(path, 2.0, RUN_W, RUN_H)
    bright = max(bright_run(f) for f in frames)
    dens = D.measure(path, log_path=log, duration_s=duration_s)
    return dict(figure_weight=round(bright, 4),
                set_density=dens["edge_density"],
                palette=dens["palette_bins"],
                char_scale=dens["char_scale"],
                label_scale=dens["label_scale"],
                text_rate=dens["text_rate"],
                frames_measured=int(frames.shape[0]))


def cut_points(path, fps=10.0):
    """Change points: frame-to-frame change far above this film's own median change."""
    frames = grey_frames(path, fps, 180, 320).astype(np.int16)
    d = np.abs(np.diff(frames, axis=0)).mean(axis=(1, 2))
    med = float(np.median(d)) or 1e-6
    thresh = max(12.0, 6.0 * med)
    idx = np.where(d > thresh)[0]
    # a change point is a local maximum of the above-threshold stretch, not every frame of it
    groups = []
    for i in idx:
        if groups and i - groups[-1][-1] <= 2:
            groups[-1].append(i)
        else:
            groups.append([i])
    return [round(float((max(g) + 1) / fps), 2) for g in groups], d, med


def motion_profile(path, interval=2.0, w=90, h=160):
    """Mean absolute difference between frames one sample apart, exactly as the source was read.

    The source curve in profiles/<id>.json is a 90x160 grey image sampled every 2 s, with the
    mean absolute grey difference to the sample before it. Comparing that to a per-frame diff at
    10 fps measures the sampling rate, not the motion, so ours is read the same way.
    """
    frames = grey_frames(path, 1.0 / interval, w, h).astype(np.int16)
    return [float(v) for v in np.abs(np.diff(frames, axis=0)).mean(axis=(1, 2))]


def source_measures(source_id, baseline_path):
    base = json.loads(Path(baseline_path).read_text(encoding="utf-8"))
    if source_id not in base["sources"]:
        raise SystemExit(f"evaluate: no measured baseline for source {source_id} in {baseline_path}. "
                         f"A film with no baseline cannot be evaluated, and must not be called finished.")
    entry = dict(base["sources"][source_id])
    prof = PROFILES / f"{source_id}.json"
    if prof.exists():
        p = json.loads(prof.read_text(encoding="utf-8"))
        mc = (p.get("measured_capture") or {}).get("motion_curve")
        if mc:
            entry["motion_curve"] = mc
    return entry


def axis(name, ours, source, rule, passed, note=""):
    return dict(axis=name, ours=ours, source=source, rule=rule,
                status="pass" if passed else "miss", note=note)


def evaluate(film, source_id, log=None, plan=None, baseline=BASELINE):
    src = source_measures(source_id, baseline)
    dur = None
    if log:
        try:
            dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                        "-of", "default=nw=1:nk=1", str(film)],
                                       capture_output=True, text=True, check=True).stdout.strip())
        except Exception:
            dur = None
    m = film_measures(film, log=log, duration_s=dur)
    axes = []

    # 1. figure weight. The floor is STYLE-DEPENDENT: a solid silhouette and a thin line figure
    # are not the same drawing, and the source's bright run was measured on solid ones. When the
    # plan declares a style baseline, the film is held to 90% of its own style's measured value,
    # so a number can never inflate the cast again. Without a declared style, the source stands.
    s_lo = src["figure_weight"][0]
    style = {}
    if plan and Path(plan).exists():
        style = json.loads(Path(plan).read_text(encoding="utf-8")).get("style") or {}
    base = float(style.get("figure_weight_baseline") or 0.0)
    ref = base if base > 0 else s_lo
    axes.append(axis("figure_weight", m["figure_weight"],
                     round(ref, 4) if base > 0 else src["figure_weight"],
                     "drawing-and-colour: the bright run holds the film's own style - "
                     f"{style.get('figure') or 'the source'}; at or above {TOL['figure_weight']:.2f} of "
                     "that style's measured value, never raised by making the figure heavier",
                     m["figure_weight"] >= TOL["figure_weight"] * ref,
                     "longest bright column run / frame height, at 128/255"
                     + (f"; style baseline {base}" if base > 0 else "")))

    # 2. set density
    axes.append(axis("set_density", m["set_density"], src["edge_density"],
                     "production-design: three planes before a figure is placed",
                     m["set_density"] >= TOL["set_density"] * src["edge_density"][0],
                     "edge density from build/density_check.py"))

    # 3. palette
    axes.append(axis("palette", m["palette"], src["palette_bins"],
                     "colour-and-grade: a warm key and a cool fill, not one lamp per panel",
                     m["palette"] >= TOL["palette"] * src["palette_bins"][0],
                     "occupied 4x4x4-bit colour bins"))

    # 4. type scale
    ls = m["label_scale"]
    if ls is None:
        axes.append(axis("type_scale", None, [round(TYPE_FLOORS["label"], 4)],
                         "typography: labels at the source's own 1/70 of frame height or larger, numerals fitted to their column",
                         False, "no draw log: label_scale could not be measured, and an unmeasured "
                                "axis is a miss, never a pass"))
    else:
        axes.append(axis("type_scale", ls, round(TYPE_FLOORS["label"], 4),
                         "typography: labels at the source's own 1/70 of frame height or larger, numerals fitted to their column",
                         ls >= TYPE_FLOORS["label"] * 0.999, "median label height / frame height"))

    # 5. cut rhythm
    cuts, diffs, med = cut_points(film)
    declared = None
    if plan and Path(plan).exists():
        p = json.loads(Path(plan).read_text(encoding="utf-8"))
        declared = p.get("hard_cuts")
    axes.append(axis("cut_rhythm", len(cuts), declared,
                     "edit-and-rhythm: the number of change points equals the plan's declared cuts",
                     declared is not None and len(cuts) == int(declared),
                     f"change points at {cuts} s" if cuts else "no change point above threshold"))

    # 6. motion energy against the source's own measured curve
    ours_m = motion_profile(film)
    src_mc = src.get("motion_curve") or {}
    src_vals = src_mc.get("mean_abs_diff")
    if src_vals:
        # the source was sampled every 2 s; ours is in 2 s windows, so compare means
        ratio = float(np.mean(ours_m) / (np.mean(src_vals) or 1e-6))
        ok = MOTION_BAND[0] <= ratio <= MOTION_BAND[1]
        axes.append(axis("motion_energy", round(ratio, 3), list(MOTION_BAND),
                         "movement-and-animation: the film's motion sits within half to twice the "
                         "source's measured mean change, per 2 s window",
                         ok, f"ours {np.mean(ours_m):.2f} vs source {np.mean(src_vals):.2f} mean abs diff"))
    else:
        axes.append(axis("motion_energy", None, None,
                         "movement-and-animation: motion measured against the source's curve",
                         False, "the source profile has no measured motion curve: unmeasured is a miss"))

    # 7. camera: the shot the plan declares, measured back out of the frames
    shot = CAM.shot_for(json.loads(Path(plan).read_text(encoding="utf-8"))) if (plan and Path(plan).exists()) else CAM.Shot({})
    at = 0.60 * float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                      "-of", "default=nw=1:nk=1", str(film)], capture_output=True,
                                     text=True).stdout.strip() or 50.0)
    cues = CAM.cues_at(film, at, window=(0.38, 0.92))
    exp = shot.expected()
    sym_floor = float(style.get("symmetry_floor") or SYMMETRY_FLOOR)
    cam_ok = (cues["cast_top"] is not None
              and abs(cues["cast_top"] - exp["bar_row"]) <= CAM_TOL["cast_top"]
              and abs(cues["cast_bottom"] - exp["cast_bottom_row"]) <= CAM_TOL["cast_bottom"]
              and abs(cues["figure_h"] - exp["figure_height"]) <= CAM_TOL["figure_h"]
              and (exp["azimuth"] != "behind" or (cues["symmetry"] or 0) >= sym_floor))
    axes.append(axis("camera_angle", dict(cast_top=cues["cast_top"], cast_bottom=cues["cast_bottom"],
                                          figure_h=cues["figure_h"], symmetry=cues["symmetry"]),
                     dict(cast_top=exp["bar_row"], cast_bottom=exp["cast_bottom_row"],
                          figure_h=exp["figure_height"], symmetry=f">={sym_floor}"),
                     "camera-angles: the rendered shot is the shot the plan declares - bar row, cast "
                     "bottom, figure height and a back view's symmetry, all measured on the frame",
                     cam_ok, f"measured at {at:.1f} s"))

    # 8. proportions: the body's width against its own height, so a number cannot push the look
    figs = cues.get("figures") or []
    if figs:
        f0 = figs[0]
        bw = CAM.body_width_at(film, at, f0)
        band = tuple(style.get("proportions_band") or PROPORTION_BAND)
        ok = bw is not None and band[0] <= bw <= band[1]
        axes.append(axis("proportions", bw, list(band),
                         "drawing-and-colour: limb and torso widths are measured off the source "
                         "(0.115 h at the hip, 0.150 h at the shoulder), so a bulk number cannot "
                         "push the look heavier or thinner than the film it copies",
                         ok, "silhouette width at 0.55 of the figure's height, over its height"))
    else:
        axes.append(axis("proportions", None, list(PROPORTION_BAND),
                         "drawing-and-colour: measured body width against the source's", False,
                         "no figure found in the frame: unmeasured is a miss"))

    # 9. loop closure: the last frame against the first
    loop = CAM.loop_closure(film)
    axes.append(axis("loop_closure", loop["last_vs_first"], round(LOOP_TOL, 4),
                     "story-and-hook: the film closes on its opening frame so a replay is "
                     "continuous; measured as the mean absolute difference between the first and "
                     "last frame, and between the first and last half second",
                     loop["last_vs_first"] is not None and loop["last_vs_first"] <= LOOP_TOL,
                     f"last vs first {loop['last_vs_first']}, last 0.5 s vs first 0.5 s {loop['window']}"))

    # 10. layout: no two text boxes on one band may touch
    if log and Path(log).exists():
        raw = json.loads(Path(log).read_text(encoding="utf-8"))
        frames = raw.get("frames", []) if isinstance(raw, dict) else raw
        worst, nbox, where = 0, 0, None
        for fr in frames:
            boxes = [it["box"] for it in fr.get("items", []) if it.get("kind") == "text"]
            nbox = max(nbox, len(boxes))
            hits = FL.overlaps(boxes) if boxes else []
            if len(hits) > worst:
                worst, where = len(hits), fr.get("t")
        axes.append(axis("layout_collision", worst, 0,
                         "frame-layout: no two text boxes on the same band overlap or come closer "
                         "than the gutter, measured on the draw log frame by frame",
                         worst == 0, f"up to {nbox} text boxes a frame, worst frame {where} s"))
    else:
        axes.append(axis("layout_collision", None, 0,
                         "frame-layout: text boxes measured from the draw log", False,
                         "no draw log: the layout cannot be measured, and unmeasured is a miss"))

    return m, axes


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--film", required=True)
    ap.add_argument("--source", required=True)
    ap.add_argument("--log")
    ap.add_argument("--plan")
    ap.add_argument("--record")
    ap.add_argument("--deviations")
    ap.add_argument("--baseline", default=str(BASELINE))
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    film = Path(a.film)
    if not film.exists():
        print(f"evaluate: no film at {film}", file=sys.stderr)
        return 2
    measures, axes = evaluate(film, a.source, a.log, a.plan, a.baseline)

    deviations = {}
    if a.deviations and Path(a.deviations).exists():
        deviations = json.loads(Path(a.deviations).read_text(encoding="utf-8")).get("deviations", {})
    for ax in axes:
        if ax["status"] == "miss":
            dev = deviations.get(ax["axis"])
            if dev and dev.get("reason") and dev.get("rule"):
                ax["status"] = "accepted"
                ax["deviation"] = dev
            else:
                ax["status"] = "UNRESOLVED"

    misses = [a_["axis"] for a_ in axes if a_["status"] != "pass"]
    unresolved = [a_["axis"] for a_ in axes if a_["status"] == "UNRESOLVED"]
    accepted = [a_["axis"] for a_ in axes if a_["status"] == "accepted"]
    verdict = ("clean" if not misses else
               "misses-accepted" if not unresolved else "UNRESOLVED")

    rec = dict(
        film=film.name, source=a.source,
        measured_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        film_sha256=hashlib.sha256(film.read_bytes()).hexdigest()[:16],
        measures=measures, axes=axes, misses=misses,
        accepted=accepted, unresolved=unresolved, verdict=verdict,
    )
    if a.record:
        p = Path(a.record)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    if a.json:
        print(json.dumps(rec, indent=1, ensure_ascii=False))
    else:
        print(f"{film.name} against {a.source}  (sha {rec['film_sha256']})")
        for ax in axes:
            src = ax["source"]
            if isinstance(src, list) and len(src) == 2:
                src = f"{src[0]}-{src[1]}"
            print(f"  {ax['status']:<11} {ax['axis']:<14} ours {str(ax['ours']):<9} source {str(src):<9} {ax['rule'].split(':')[0]}")
        print(f"verdict: {verdict}")
        for name in unresolved:
            print(f"  UNRESOLVED {name}: write a deviation with a reason and a rule id in {a.deviations}, "
                  f"or fix the film")
    return 0 if not unresolved else 1


if __name__ == "__main__":
    sys.exit(main())
