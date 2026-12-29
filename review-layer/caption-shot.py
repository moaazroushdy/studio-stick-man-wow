#!/usr/bin/env python3
"""Caption-to-shot check: does the shot under each caption show the moment the caption describes?

The fault this exists for (26 Dec, d1y2SbpQIvw): the caption «ومياه في يوم برد» sat on a sunlit
shot of people, and the shot that belonged to it started 1.2 s later. Third time this class has
been caught after publication, so attention is not the fix.

What this measures, and what it does not:
  MEASURED  for every cue, whether a shot boundary falls inside the cue's opening window
            (default 1.5 s). A caption that arrives before its shot shows up as a cut right
            after the cue starts. Frame-to-frame difference on downscaled greyscale, the same
            kind of measurement the gate already trusts for cuts.
  NOT MEASURED  whether the words actually describe the picture. No metric here reads meaning:
            a winter caption over a sunny shot with no cut in its window passes this check.
            The words are printed beside the frame strip so a person compares them in one look
            instead of hunting through the film, and that eye check stays a real check.

Exit: 0 no cue opens across a cut, 1 a cue opens across a cut (needs a look, not a refusal on
its own), 2 could not run.

Usage:
  caption-shot.py --video film.mp4 --cues cues.json [--window 1.5] [--sheets DIR]
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

try:
    import numpy as np
    from PIL import Image
except Exception as e:  # noqa: BLE001
    print(f"could not run: {e}")
    sys.exit(2)

CUT_DIFF = 12.0     # mean abs difference (0-255) on a 96x170 greyscale that reads as a cut


def frame_at(video, t, outdir, tag):
    p = os.path.join(outdir, f"{tag}.png")
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", video,
                        "-frames:v", "1", "-y", p], capture_output=True, text=True)
    return p if r.returncode == 0 and os.path.exists(p) else None


def sig(path, size=(96, 170)):
    im = Image.open(path).convert("L").resize(size)
    return np.asarray(im, dtype=float)


def diff(a, b):
    return float(np.abs(a - b).mean())


def load_cues(path):
    raw = json.load(open(path, encoding="utf-8"))
    if isinstance(raw, dict) and raw.get("problem"):
        print(f"could not run: the cues file reports a problem: {raw['problem']}")
        sys.exit(2)
    cues = raw.get("cues") if isinstance(raw, dict) else raw
    if not cues:
        print("could not run: no cues in the file")
        sys.exit(2)
    out = []
    for c in cues:
        s = c.get("start", c.get("t0"))
        e = c.get("end", c.get("t1"))
        if s is None or e is None:
            continue
        out.append({"start": float(s), "end": float(e), "text": str(c.get("text", ""))})
    if not out:
        print("could not run: no cue carried both a start and an end")
        sys.exit(2)
    return sorted(out, key=lambda c: c["start"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--cues", required=True)
    ap.add_argument("--window", type=float, default=1.5,
                    help="seconds from a cue's start in which a cut means the caption arrived before its shot")
    ap.add_argument("--sheets", help="directory to write a frame strip per cue")
    a = ap.parse_args()

    if not os.path.exists(a.video):
        print(f"could not run: no such video: {a.video}")
        return 2
    cues = load_cues(a.cues)
    tmp = tempfile.mkdtemp(prefix="capshot-")
    if a.sheets:
        os.makedirs(a.sheets, exist_ok=True)

    flags = []
    rows = []
    for i, c in enumerate(cues, 1):
        span = max(0.0, c["end"] - c["start"])
        # sample the opening window densely enough to catch a cut, and the rest of the span
        step = 0.2
        times = []
        t = c["start"] + 0.02
        while t < min(c["end"], c["start"] + a.window):
            times.append(round(t, 3))
            t += step
        times += [round(c["start"] + span * f, 3) for f in (0.5, 0.98)]
        times = sorted(set(times))
        paths = []
        for j, t in enumerate(times):
            p = frame_at(a.video, t, tmp, f"c{i}_{j}")
            if p:
                paths.append((t, p))
        if len(paths) < 2:
            print(f"could not run: fewer than two frames could be read for cue {i} ({c['text'][:40]!r})")
            return 2
        sigs = [(t, sig(p)) for t, p in paths]
        worst = (0.0, None)
        for k in range(len(sigs) - 1):
            d = diff(sigs[k][1], sigs[k + 1][1])
            if d > worst[0]:
                worst = (d, (sigs[k][0], sigs[k + 1][0]))
        opens_across_cut = worst[0] >= CUT_DIFF and worst[1] is not None and worst[1][1] <= c["start"] + a.window + 0.001
        rows.append({"cue": i, "text": c["text"], "start": c["start"], "end": c["end"],
                     "max_frame_diff": round(worst[0], 1),
                     "cut_between": worst[1],
                     "opens_across_cut": opens_across_cut})
        if opens_across_cut:
            flags.append(f"cue {i} {c['text'][:48]!r}: a shot change at {worst[1][1]:.2f}s, "
                         f"{worst[1][1] - c['start']:.2f}s after the cue starts - the caption may arrive before its shot")
        if a.sheets:
            W, H = 200, 355
            sheet = Image.new("RGB", (W * len(paths), H), "white")
            for k, (t, p) in enumerate(paths):
                sheet.paste(Image.open(p).convert("RGB").resize((W, H)), (k * W, 0))
            sheet.save(os.path.join(a.sheets, f"cue{i:02d}.jpg"), quality=85)

    print(json.dumps({"video": os.path.basename(a.video), "window_s": a.window,
                      "cut_threshold": CUT_DIFF, "cues": rows,
                      "flags": flags}, ensure_ascii=False, indent=1))
    print()
    print("Measured: whether a cut falls inside each cue's opening window.")
    print("NOT measured: whether the words describe the picture. Read the text against the frame")
    print("strip (--sheets) for every cue; a winter caption over a sunny shot with no cut passes here.")
    if flags:
        print()
        for f in flags:
            print("LOOK " + f)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
