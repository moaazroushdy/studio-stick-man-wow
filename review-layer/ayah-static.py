#!/usr/bin/env python3
"""Is the ayah text itself still? Parent, 29 Dec 2026 10:51: motion for a held card goes in the
BACKGROUND - a slow zoom, a pan, or a cut between two versions. The Quranic text does not move,
does not scale and does not get cropped.

This measures the text, not the picture: inside the declared ayah window it finds the bright ink,
takes the box the text occupies in the first frame of the window, and then checks in every sampled
frame that the same ink is still there, in the same place, at the same size.

  exit 0  the text holds: centroid drift and size change within 2 px, ink count within 5%
  exit 1  the text moved, scaled, or left the frame - with the number that says which
  exit 2  could not run (no window, no ink, unreadable video)

Usage:
  ayah-static.py --video film.mp4 --cues cues.json          (window from cues.ayah.window)
  ayah-static.py --video film.mp4 --start 25.9 --end 41.4
"""
import argparse, json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image

def frames(path, t0, t1, step, w=540, h=960):
    td = tempfile.mkdtemp(prefix="ayahstatic-")
    subprocess.run(["ffmpeg","-hide_banner","-v","error","-ss",f"{t0:.3f}","-to",f"{t1:.3f}",
                    "-i",path,"-vf",f"fps=1/{step},scale={w}:{h}","-y",os.path.join(td,"f%05d.png")],
                   check=True)
    out = []
    for n in sorted(os.listdir(td)):
        out.append((t0 + len(out)*step, np.asarray(Image.open(os.path.join(td,n)).convert("L"), dtype=float)))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--cues")
    ap.add_argument("--start", type=float)
    ap.add_argument("--end", type=float)
    ap.add_argument("--step", type=float, default=0.5)
    ap.add_argument("--ink", type=float, default=200.0, help="brightness a text pixel must reach; white text survives a -0.3 EV grade (224) but a dark card (30) does not reach it")
    ap.add_argument("--tol", type=float, default=2.0, help="px the text may drift or scale")
    a = ap.parse_args()

    t0, t1 = a.start, a.end
    if a.cues:
        try:
            c = json.load(open(a.cues, encoding="utf-8"))
            w = (c.get("ayah") or {}).get("window")
            if w:
                t0, t1 = float(w[0]), float(w[1])
        except Exception as e:
            print(f"could not run: cues unreadable: {e}"); return 2
    if t0 is None or t1 is None or t1 <= t0:
        print("could not run: no ayah window (pass --start/--end or a cues file with ayah.window)"); return 2

    try:
        fs = frames(a.video, t0, t1, a.step)
    except Exception as e:
        print(f"could not run: {e}"); return 2
    if len(fs) < 2:
        print("could not run: fewer than two frames in the window"); return 2

    masks = [(t, g > a.ink) for t, g in fs]
    # the reference is the frame carrying the most ink, so a card that fades in does not set the box
    first_t, first = max(masks, key=lambda v: int(v[1].sum()))
    ys, xs = np.nonzero(first)
    if len(ys) < 200:
        print(f"could not run: only {len(ys)} bright pixels in the fullest frame at t={first_t:g}s; "
              "the text may be dimmer than the threshold, or the window is wrong"); return 2
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    pad = 12
    Y0, Y1 = max(0, y0-pad), min(first.shape[0], y1+pad)
    X0, X1 = max(0, x0-pad), min(first.shape[1], x1+pad)
    c0 = (ys.mean(), xs.mean()); n0 = len(ys)
    w0, h0 = x1-x0+1, y1-y0+1

    worst_drift = 0.0; worst_t = first_t; worst_size = 0.0; worst_n = 0.0
    for t, m in masks[1:]:
        box = m[Y0:Y1, X0:X1]
        yy, xx = np.nonzero(box)
        if len(yy) < 0.3*n0:
            if t < first_t:
                continue  # a fade-in before the reference frame is not a move
            print(f"FAIL: the text is no longer in the frame at t={t:g}s - {len(yy)} bright pixels where "
                  f"t={first_t:g}s had {n0}. Text that leaves its box is text that was moved.")
            return 1
        cy, cx = yy.mean()+Y0, xx.mean()+X0
        d = float(np.hypot(cy-c0[0], cx-c0[1]))
        if d > worst_drift: worst_drift, worst_t = d, t
        bw, bh = xx.max()-xx.min()+1, yy.max()-yy.min()+1
        worst_size = max(worst_size, abs(bw-w0), abs(bh-h0))
        worst_n = max(worst_n, abs(len(yy)-n0)/n0*100.0)

    ok = worst_drift <= a.tol and worst_size <= a.tol and worst_n <= 5.0
    print(json.dumps({
        "window": [t0, t1], "frames": len(masks),
        "text_box_px": {"w": int(w0), "h": int(h0), "x": int(x0), "y": int(y0), "ink_px": int(n0)},
        "max_centroid_drift_px": round(float(worst_drift), 2), "at_s": round(float(worst_t), 2),
        "max_size_change_px": round(float(worst_size), 2),
        "max_ink_count_change_pct": round(float(worst_n), 1),
        "tolerance_px": a.tol, "verdict": "PASS" if ok else "FAIL"}, ensure_ascii=False, indent=1))
    print(("PASS: the ayah text holds in place and size for the whole window"
           if ok else
           f"FAIL: the text moved {worst_drift:.1f} px (t={worst_t:g}s) / changed size {worst_size:.0f} px / "
           f"changed ink {worst_n:.1f}%; motion belongs in the background, not in the text"))
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
