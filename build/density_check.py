#!/usr/bin/env python3
"""density_check.py - the density gate. Measures how much is on the frame, not whether the plan said so.

Why this exists: on 2026-12-11 three character films passed 31/31 gate checks while their frames were
visibly emptier than the source they copied. The gate measured structure (length, motion, stills,
contrast, loudness, kinematics) and had no number for density, so "the structure is right and the
density is not" could only be seen by a human looking at a comparison frame. This gate puts a number
on it and refuses the film on that number.

What it measures, on the encoded file:
  edge_density  mean share of pixels with a strong gradient - set dressing, texture, atmosphere
  palette_bins  mean count of occupied 4x4x4-bit colour bins - how rich the frame is
  char_scale    tallest figure silhouette height / frame height - do the characters fill the frame
  label_scale   median label height / frame height, from the draw log (build/layout_log.py dump)
  text_rate     caption characters per second, from the same log

Every metric is compared to a baseline measured the same way from the source. A metric with no
baseline, or with no measurement, is REFUSED, never passed: a check that cannot run must not report a
pass.

Usage:
  python3 build/density_check.py --film out/film10.mp4 --source fCuHLv8N8LM \
      [--log out/film10_labels.json] [--baseline workflows/studio-pipeline/density-baseline.json] [--json]
  python3 build/density_check.py --write-baseline ref/fCuHLv8N8LM-t28.9.png --source fCuHLv8N8LM \
      [--note "frame at 28.9s"]
Exit: 0 pass, 1 refused on a measured number, 2 cannot measure.
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

STUDIO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(STUDIO / "build"))
DEFAULT_BASELINE = STUDIO / "workflows" / "studio-pipeline" / "density-baseline.json"

# tolerance: the film may sit this fraction below the source before it is refused
TOL = {"edge_density": 0.85, "palette_bins": 0.85, "char_scale": 0.90, "label_scale": 0.90, "text_rate": 0.85}
# The contract is the three metrics a still frame can baseline. label_scale and text_rate need a draw
# log on both sides, so they are enforced only when the baseline carries them, and reported otherwise.
BRIGHT_FLOOR = 0.24   # the figure floor: bright_run_panel. Sources measure 0.24-0.40 of panel height.
CONTRACT = ("edge_density", "palette_bins", "char_scale")
W, H = 270, 480


def frames_from_video(path, fps=2.0):
    cmd = ["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"fps={fps},scale={W}:{H}",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    n = len(raw) // (W * H * 3)
    if n == 0:
        raise SystemExit(f"density_check: no frames decoded from {path}")
    return np.frombuffer(raw[: n * W * H * 3], dtype=np.uint8).reshape(n, H, W, 3)


def frames_from_image(path):
    from PIL import Image
    im = Image.open(path).convert("RGB").resize((W, H))
    return np.asarray(im, dtype=np.uint8)[None, ...]


def edge_density(a):
    g = a.astype(np.float32).mean(axis=2)
    gx = np.abs(np.diff(g, axis=1))[:-1, :]
    gy = np.abs(np.diff(g, axis=0))[:, :-1]
    mag = gx + gy
    return float((mag > 18.0).mean())


def palette_bins(a):
    q = (a.astype(np.uint16) >> 4)
    flat = (q[..., 0] << 8) | (q[..., 1] << 4) | q[..., 2]
    return int(np.unique(flat).size)


def bright_run(a, thr=140):
    """The figure measure: the longest continuous bright run down any column, as a share of the
    height it is measured in. A stack of capsules reads short however thick the capsules are; a
    filled body reads long. Measured per panel, because a two-panel film draws its cast at half the
    frame height, and on the whole frame as well so the number is comparable to the source sheet."""
    g = a.astype(np.float32).mean(axis=2)
    h = g.shape[0]

    def longest(block):
        best = 0
        for col in range(block.shape[1]):
            lit = block[:, col] > thr
            if not lit.any():
                continue
            run = cur = 0
            for v in lit:
                cur = cur + 1 if v else 0
                run = max(run, cur)
            best = max(best, run)
        return best

    full = longest(g) / float(h)
    half = h // 2
    panels = [longest(g[:half]) / float(half), longest(g[half:]) / float(h - half)]
    return round(float(full), 4), round(float(max(panels)), 4)


def char_scale(a):
    """Tallest figure silhouette as a share of frame height, via the studio's own silhouette code."""
    try:
        import silhouette
    except Exception:
        return None
    best = 0.0
    for x0, x1 in ((0, W // 2), (W // 2, W)):
        m = silhouette.figure_from(a, x_from=x0, x_to=x1)
        if m is None:
            continue
        rows = np.where(m.any(axis=1))[0]
        if rows.size:
            best = max(best, float(rows[-1] - rows[0] + 1) / H)
    return round(best, 4) if best else None


def text_metrics(log_path, duration_s):
    """Label scale and caption rate from the draw log written by build/layout_log.dump()."""
    if not log_path or not Path(log_path).exists():
        return None, None
    data = json.loads(Path(log_path).read_text(encoding="utf-8"))
    if isinstance(data, dict):
        frames = data.get("frames") or []
    else:
        frames = data if isinstance(data, list) else []
    # The draw log build/layout_log.py writes is a list of frames, each with "items": every text
    # item carries its box in pixels and its string. The old code read a "labels" key with an "h"
    # field that this log never had, so label_scale was always None and the metric never ran.
    heights, chars = [], 0
    for fr in frames:
        items = fr.get("labels") or fr.get("items") or []
        for lab in items:
            box = lab.get("box")
            if lab.get("kind") and lab.get("kind") != "text":
                continue
            h = lab.get("h") or lab.get("height")
            if not h and box and len(box) == 4:
                h = float(box[3]) - float(box[1])
            if h:
                heights.append(float(h))
            txt = lab.get("text") or ""
            chars += len(txt)
    label_scale = round(float(np.median(heights)) / 1920.0, 4) if heights else None
    text_rate = round(chars / duration_s, 2) if duration_s else None
    return label_scale, text_rate


def measure(path, log_path=None, duration_s=None):
    p = Path(path)
    fr = frames_from_image(p) if p.suffix.lower() in (".png", ".jpg", ".jpeg") else frames_from_video(p)
    m = {
        "frames": int(fr.shape[0]),
        "edge_density": round(float(np.mean([edge_density(f) for f in fr])), 4),
        "palette_bins": int(round(float(np.mean([palette_bins(f) for f in fr])))),
        "char_scale": None,
    }
    br = [bright_run(f) for f in fr]
    m["bright_run"] = round(float(np.mean([b[0] for b in br])), 4)
    m["bright_run_panel"] = round(float(np.mean([b[1] for b in br])), 4)
    cs = [c for c in (char_scale(f) for f in fr) if c]
    m["char_scale"] = round(float(np.max(cs)), 4) if cs else None
    ls, tr = text_metrics(log_path, duration_s)
    m["label_scale"], m["text_rate"] = ls, tr
    return m


def load_baseline(path):
    p = Path(path)
    if not p.exists():
        return {"sources": {}}
    return json.loads(p.read_text(encoding="utf-8"))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--film")
    ap.add_argument("--source")
    ap.add_argument("--log")
    ap.add_argument("--duration", type=float)
    ap.add_argument("--baseline", default=str(DEFAULT_BASELINE))
    ap.add_argument("--write-baseline")
    ap.add_argument("--note", default="")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    if a.write_baseline:
        if not a.source:
            raise SystemExit("density_check: --write-baseline needs --source <id>")
        m = measure(a.write_baseline)
        base = load_baseline(a.baseline)
        base.setdefault("sources", {})[a.source] = {
            "measured_from": a.write_baseline,
            "measured_at": __import__("datetime").date.today().isoformat(),
            "note": a.note or "single source frame; replace with a 6-frame baseline when the video is available",
            "metrics": {k: m[k] for k in ("edge_density", "palette_bins", "char_scale")},
        }
        Path(a.baseline).parent.mkdir(parents=True, exist_ok=True)
        Path(a.baseline).write_text(json.dumps(base, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"baseline written: {a.source} -> {a.baseline}")
        print(json.dumps(base["sources"][a.source]["metrics"], indent=2))
        return 0

    if not a.film or not a.source:
        ap.error("--film and --source are required (or use --write-baseline)")

    base = load_baseline(a.baseline).get("sources", {}).get(a.source)
    # the draw log sits beside the render: a stranger should not have to know its name to get
    # label_scale and text_rate measured instead of reported as None
    log = a.log
    if not log:
        guess = str(Path(a.film).with_suffix("")) + ".labels.json"
        log = guess if Path(guess).exists() else None
    film = measure(a.film, log, a.duration)
    out = {"film": a.film, "source": a.source, "measured": film, "baseline": None, "checks": [], "verdict": ""}

    if not base:
        out["verdict"] = "REFUSED"
        out["reason"] = (f"no density baseline for source {a.source}: measure one from a source frame with "
                         f"--write-baseline <frame.png> --source {a.source}")
        print(json.dumps(out, indent=2) if a.json else out["reason"])
        return 2

    out["baseline"] = base["metrics"]
    refused = []
    for k in CONTRACT + ("label_scale", "text_rate"):
        b, f = base["metrics"].get(k), film.get(k)
        row = {"metric": k, "baseline": b, "film": f, "tolerance": TOL[k]}
        if b is None or f is None:
            if k in CONTRACT:
                row["status"] = "UNMEASURED"
                row["why"] = "no baseline" if b is None else "not measurable from this file"
            else:
                row["status"] = "REPORTED"
                row["why"] = "not baselined for this source (needs a draw log on both sides); measured and shown, not enforced"
        else:
            row["floor"] = round(b * TOL[k], 4)
            row["status"] = "PASS" if f >= b * TOL[k] else "FAIL"
            if row["status"] == "FAIL":
                refused.append(f"{k} {f} < floor {row['floor']} (source {b})")
        out["checks"].append(row)

    # the figure floor: a drawn body must read as one continuous bright run, at 0.24 of the panel
    # height it stands in. This is the rule the 11 Dec gap study produced and the one that fails
    # loudly when a film falls back to a capsule stack.
    brp = film.get("bright_run_panel")
    fig = {"metric": "bright_run_panel", "baseline": BRIGHT_FLOOR, "film": brp,
           "tolerance": "floor", "floor": BRIGHT_FLOOR}
    if brp is None:
        fig["status"] = "UNMEASURED"
    else:
        fig["status"] = "PASS" if brp >= BRIGHT_FLOOR else "FAIL"
        if fig["status"] == "FAIL":
            refused.append(f"bright_run_panel {brp} < floor {BRIGHT_FLOOR}: the figure does not read as a filled body")
    out["checks"].append(fig)

    hard_fail = [c for c in out["checks"] if c["status"] == "FAIL"]
    unmeasured = [c for c in out["checks"] if c["status"] == "UNMEASURED"]
    if hard_fail:
        out["verdict"] = "REFUSED"
        # A refusal is one of two things and a newcomer has to be told which: the film rendered
        # correctly and the art is not there yet, or something is actually broken.
        out["kind"] = "ART NOT THERE YET"
        out["reason"] = ("ART NOT THERE YET - the film rendered; the picture is below its source, so "
                         "do not go looking for a crash: " + "; ".join(refused))
        code = 1
    elif unmeasured:
        out["verdict"] = "REFUSED"
        out["kind"] = "BROKEN"
        out["reason"] = ("BROKEN, not art - a check could not run at all: "
                         + ", ".join(c["metric"] for c in unmeasured)
                         + ". A check that cannot run is not a pass; fix the measurement first.")
        code = 2
    else:
        out["verdict"] = "PASS"
        out["kind"] = "PASS"
        out["reason"] = "all contract density metrics at or above the source floor"
        code = 0

    if a.json:
        print(json.dumps(out, indent=2))
    else:
        print(f"density {out['verdict']}  {out.get('kind', '')}  {a.film}  vs {a.source}")
        for c in out["checks"]:
            print(f"  {c['status']:10s} {c['metric']:13s} film={c['film']}  source={c['baseline']}  floor={c.get('floor')}")
        if out["verdict"] != "PASS":
            print(f"  reason: {out['reason']}")
    return code


if __name__ == "__main__":
    sys.exit(main())
