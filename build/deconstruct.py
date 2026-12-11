#!/usr/bin/env python3
"""deconstruct.py - source video reverse-engineering & calibration tool.
Turns any reference .mp4 or teardown/mindframe data.json into:
  1. A calibrated profile (profiles/<id>.json) containing measured motion baselines
     (deduplicated frame diffs, normalized energy, per-second motion, first 3s motion,
     verdict-window motion, per-panel motion, palette, contrast, and layout geometry).
  2. An optional starter build/specs/<film>.spec.json scaffold pre-locked to the source's
     timings, cut count, panel layout, and payoff % so the next film gets it right first try.
"""
import argparse
import json
import os
import statistics
import subprocess
import sys
from pathlib import Path
import numpy as np

BUILD_DIR = Path(__file__).resolve().parent
STUDIO_DIR = BUILD_DIR.parent
sys.path.insert(0, str(STUDIO_DIR))
sys.path.insert(0, str(BUILD_DIR))
import measure  # noqa: E402


def _detect_panels_from_mp4(mp4, dur):
    """Detect whether a vertical video uses 2 stacked panels (dark horizontal seam near middle)."""
    w, h = 180, 320
    seam_hits = []
    for t in (dur * 0.15, dur * 0.45, dur * 0.75):
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", mp4, "-frames:v", "1",
             "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
            capture_output=True,
        ).stdout
        if len(raw) < w * h:
            continue
        im = np.frombuffer(raw[: w * h], dtype=np.uint8).reshape(h, w)
        row_mean = im.mean(axis=1)
        mid = np.where((np.arange(h) >= int(h * 0.38)) & (np.arange(h) <= int(h * 0.58)) & (row_mean < 28))[0]
        if len(mid) >= 8:
            seam_hits.append((int(mid.min() * 1920 / h), int(mid.max() * 1920 / h)))
    if len(seam_hits) >= 2:
        y0 = int(round(statistics.median([s[0] for s in seam_hits])))
        y1 = int(round(statistics.median([s[1] for s in seam_hits])))
        return {"count": 2, "layout": "stacked", "same_stage": True, "seam_y_1080": [y0, y1]}
    return {"count": 1, "layout": "single scene", "same_stage": True}


def calibrate_from_data(data_json_path):
    """Extract deduplicated calibrated_motion from cap2.js data.json (handles 60Hz repeat zeros)."""
    d = json.loads(Path(data_json_path).read_text(encoding="utf-8"))
    dur = float(d.get("dur", 0.0))
    diff = d.get("diff") or []
    valid = [(float(t), float(s)) for t, s in diff if float(s) >= 0]
    if not valid:
        return {}
    raw_mean = round(sum(s for _, s in valid) / len(valid), 3)
    nz = [s for _, s in valid if s > 0.001]
    nz_mean = round(sum(nz) / len(nz), 3) if nz else 0.0

    n_sec = max(1, int(math.ceil(dur)) if "math" in globals() else int(dur + 0.999))
    per_sec = []
    for sec in range(n_sec):
        vals = [s for t, s in valid if sec <= t < sec + 1]
        per_sec.append(round(sum(vals) / len(vals), 3) if vals else 0.0)

    # Longest still run ignoring single duplicate 60Hz ticks (<0.15s)
    longest_still, run_start = 0.0, None
    for t, s in valid:
        if s < 0.20 and run_start is None:
            run_start = t
        elif s >= 0.20 and run_start is not None:
            longest_still = max(longest_still, t - run_start)
            run_start = None
    if run_start is not None:
        longest_still = max(longest_still, valid[-1][0] - run_start)

    first_3s = [s for t, s in valid if t < 3.0]
    verdict_s = [s for t, s in valid if 0.80 * dur <= t < 0.96 * dur]
    return {
        "id": d.get("id"),
        "title": d.get("title"),
        "length_s": dur,
        "native": f"{d.get('w')}x{d.get('h')}",
        "hard_cuts": int(d.get("n_cuts", 0)),
        "calibrated_motion": {
            "calibrated_from": str(data_json_path),
            "scale_and_filter": "60Hz browser tap + deduplicated frame-step calibration",
            "motion_energy": raw_mean,
            "true_frame_diff_mean": nz_mean,
            "min_sec_motion": round(min(per_sec), 3) if per_sec else 0.0,
            "longest_still_s": round(max(0.20, longest_still), 2),
            "first_3s_motion": round(sum(first_3s) / len(first_3s), 3) if first_3s else raw_mean,
            "verdict_window_motion": round(sum(verdict_s) / len(verdict_s), 3) if verdict_s else raw_mean,
            "per_sec_motion": per_sec,
        },
    }


def calibrate_from_mp4(mp4_path, vid):
    r = measure.analyse(mp4_path)
    p, v, clean = r["probe"], r["visual"], r["visual"]["clean"]
    dur = float(v["duration_s"])
    d = np.array(clean["per_sec_motion"], dtype=float)
    panels = _detect_panels_from_mp4(mp4_path, dur)
    cuts = [round(i / 30.0, 2) for i in range(len(v.get("change_times", [])))]
    hard_cuts = 0
    if v["change_events"]:
        # Count high-jump hard cuts (> 12 gray)
        # FIX (11 Dec): measure.frames() returns a single (n, H, W) array, not (frames, fps),
        # so the shipped line raised "too many values to unpack" the first time it ran.
        fr = measure.frames(mp4_path) if hasattr(measure, "frames") else None
        fps = float(getattr(measure, "FPS", 30.0))
        if fr is not None:
            df = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
            hc = [round(i / fps, 2) for i, val in enumerate(df) if val > 12.0]
            merged = []
            for c in hc:
                if not merged or c - merged[-1] > 0.25:
                    merged.append(c)
            hard_cuts = len(merged)

    return {
        "id": vid,
        "title": Path(mp4_path).stem,
        "length_s": round(dur, 1),
        "native": f"{p['width']}x{p['height']}",
        "hard_cuts": hard_cuts,
        "panels": panels,
        "calibrated_motion": {
            "calibrated_from": str(mp4_path),
            "scale_and_filter": "270x480 area+boxblur=1:1 @ 10fps",
            "motion_energy": clean["motion_energy"],
            "min_sec_motion": round(float(d.min()), 3) if len(d) else 0.0,
            "longest_still_s": clean["longest_still_s"],
            "first_3s_motion": clean["first_3s_motion"],
            "verdict_window_motion": clean["verdict_window_motion"],
            "per_sec_motion": clean["per_sec_motion"],
            "panels": clean["panels"],
            "moving_share": clean.get("moving_share"),
            "excess_energy": clean.get("excess_energy"),
            "moving_share_panels": clean.get("moving_share_panels"),
            "moving_share_per_sec": clean.get("moving_share_per_sec"),
            "grain_sigma": clean.get("grain_sigma"),
            "grain_thr": clean.get("grain_thr"),
        },
    }


def scaffold_spec(prof_full, film_name):
    prof = prof_full.get("profile", prof_full)
    dur = float(prof.get("length_s", 25.0))
    panels = prof.get("panels") if isinstance(prof.get("panels"), dict) else {"count": 1, "layout": "single"}
    regions = ["top", "bottom"] if panels.get("count") == 2 else ["main"]
    payoff_s = float(prof.get("payoff_s") or round(dur * 0.80, 1))
    end_cfg = prof.get("end_card") if isinstance(prof.get("end_card"), dict) else {}
    end_present = bool(end_cfg.get("present"))
    end_s = round(dur * (float(end_cfg.get("start_pct", 96.0)) / 100.0), 1) if end_present else dur

    carriers = []
    for reg in regions:
        carriers.append({"panel": reg, "t0": 0.0, "t1": payoff_s, "carrier": f"REPLACE: active {reg} action + live progress"})
        if end_s > payoff_s:
            carriers.append({"panel": reg, "t0": payoff_s, "t1": end_s, "carrier": f"REPLACE: {reg} post-payoff reaction / prop continuation"})
        if end_present and dur > end_s:
            carriers.append({"panel": reg, "t0": end_s, "t1": dur, "carrier": "blur fade over moving carrier + end card"})

    return {
        "film": film_name,
        "source_video": {
            "id": prof_full.get("id", ""),
            "views": prof_full.get("views", 0),
            "structure": f"counter/visual structure replicated from {prof_full.get('id', '')}",
        },
        "fps": 30,
        "duration_s": dur,
        "canvas": [1080, 1920],
        "hard_cuts": int(prof.get("hard_cuts", 0)),
        "panels": {"count": panels.get("count", 1), "layout": panels.get("layout", "single"), "regions": regions},
        "details_law": {
            "environmental_pressure": "REPLACE: concrete weight/friction/level pressure",
            "micro_actions": "REPLACE: grip shifts, steps, pen tracking, glances",
            "motif": "REPLACE: recurring physical trace (crumbs/marks/bars)",
            "final_image": "REPLACE: concrete closing physical destination frame",
        },
        "counter": prof.get("shared_counter") or {"present": False},
        "verdict": {"start_s": payoff_s, "end_s": end_s, "lamp_dimmed": panels.get("count") == 2},
        "end_card": {"present": end_present, "start_s": end_s, "blur_dim": True, "text_ar": "تابع للمزيد"},
        "rolling_props": [],
        "motion_carriers": carriers,
        "sound_cues": [
            {"t": 0.2, "kind": "opening_foley", "note": "sync with opening motion"},
            {"t": payoff_s, "kind": "payoff_hit", "note": "sync with turn/verdict"},
        ],
        "captions": [],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mp4", default=None)
    ap.add_argument("--data", default=None)
    ap.add_argument("--id", default=None)
    ap.add_argument("--profile", default=None)
    ap.add_argument("--scaffold-spec", default=None)
    ap.add_argument("--film", default="new_film")
    a = ap.parse_args()
    if not a.mp4 and not a.data:
        sys.exit("deconstruct: pass --mp4 <file.mp4> or --data <data.json>")

    cal = calibrate_from_mp4(a.mp4, a.id or Path(a.mp4).stem) if a.mp4 else calibrate_from_data(a.data)
    vid = a.id or cal.get("id") or "unknown"
    prof_path = Path(a.profile) if a.profile else (STUDIO_DIR / "profiles" / f"{vid}.json")
    if prof_path.exists():
        full = json.loads(prof_path.read_text(encoding="utf-8"))
        full.setdefault("profile", {})["calibrated_motion"] = cal["calibrated_motion"]
        if "panels" in cal and isinstance(cal["panels"], dict) and not isinstance(full["profile"].get("panels"), dict):
            full["profile"]["panels"] = cal["panels"]
    else:
        full = {
            "id": vid,
            "title": cal.get("title", vid),
            "views": 0,
            "measured_from": cal["calibrated_motion"]["calibrated_from"],
            "profile": {
                "length_s": cal["length_s"],
                "native": cal["native"],
                "hard_cuts": cal["hard_cuts"],
                "panels": cal.get("panels", {"count": 1, "layout": "single"}),
                "calibrated_motion": cal["calibrated_motion"],
            },
        }
    prof_path.parent.mkdir(parents=True, exist_ok=True)
    prof_path.write_text(json.dumps(full, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    cm = cal["calibrated_motion"]
    print(f"calibrated profile written: {prof_path}")
    print(f"  motion_energy={cm['motion_energy']}  longest_still={cm['longest_still_s']}s  "
          f"first_3s={cm['first_3s_motion']}  verdict_win={cm['verdict_window_motion']}")

    if a.scaffold_spec:
        sp = Path(a.scaffold_spec)
        sp.parent.mkdir(parents=True, exist_ok=True)
        sp.write_text(json.dumps(scaffold_spec(full, a.film), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"spec scaffold written: {sp} (fill Details Law + motion carriers, then run build/spec_check.py)")


if __name__ == "__main__":
    import math
    main()