#!/usr/bin/env python3
"""check.py - the rhythm and hook gate, measured instead of eyeballed.

    python3 check.py film.mp4 --first-caption 0.35 --caption-count 7 --emphasis-count 6

Prints the numbers the standard asks for and exits non-zero if the film fails one.
Needs only ffmpeg and numpy. No GPU.
"""
import argparse, subprocess, sys
import numpy as np

def frame_energy(mp4, w=64, h=114):
    raw = subprocess.run(["ffmpeg","-v","error","-i",mp4,"-vf",f"scale={w}:{h},format=gray","-f","rawvideo","-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.uint8)
    n = len(a)//(w*h)
    a = a[:n*w*h].reshape(n,h,w).astype(np.int16)
    return np.abs(np.diff(a,axis=0)).mean(axis=(1,2))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mp4")
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--first-caption", type=float, default=None)
    ap.add_argument("--caption-count", type=int, default=None)
    ap.add_argument("--emphasis-count", type=int, default=None)
    a = ap.parse_args()
    d = frame_energy(a.mp4)
    dur = len(d)/a.fps
    thr = max(3.0, float(np.percentile(d, 92)))
    merged = []
    for t in [i/a.fps for i in np.where(d > thr)[0]]:
        if not merged or t - merged[-1] > 0.4: merged.append(t)
    gaps = [x - b for b, x in zip([0.0]+merged, merged+[dur])]
    gaps = [max(0.0, g) for g in gaps]
    longest = max(gaps); at = merged[int(np.argmax(gaps))] if merged else 0.0
    first_motion = float(np.argmax(d > 1.0))/a.fps if (d > 1.0).any() else dur
    rate = len(merged)/dur
    fails = []
    print(f"duration            {dur:6.2f}s")
    print(f"first motion        {first_motion:6.2f}s   (gate <= 0.50s)")
    if first_motion > 0.5: fails.append("picture is still in the first half second")
    if a.first_caption is not None:
        print(f"first caption       {a.first_caption:6.2f}s   (gate <= 0.50s)")
        if a.first_caption > 0.5: fails.append("first caption arrives late")
    print(f"picture changes     {len(merged):6d}    ({rate:.2f}/s, gate >= 0.33/s)")
    if rate < 1/3.0: fails.append(f"only {rate:.2f} picture changes per second")
    print(f"longest still       {longest:6.2f}s at {at:.1f}s   (gate <= 3.00s)")
    if longest > 3.0: fails.append(f"unchanged picture held {longest:.1f}s at {at:.1f}s")
    if a.caption_count and a.emphasis_count is not None:
        print(f"captions emphasised {a.emphasis_count}/{a.caption_count}")
        if a.emphasis_count < a.caption_count: fails.append("a caption carries no emphasised word")
    if fails:
        print("\nFAIL")
        for f in fails: print("  -", f)
        sys.exit(1)
    print("\nPASS")

if __name__ == "__main__":
    main()
