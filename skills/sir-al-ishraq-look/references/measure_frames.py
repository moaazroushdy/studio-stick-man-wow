#!/usr/bin/env python3
"""measure_frames.py - the numbers behind skills/sir-al-ishraq-look/SKILL.md §4 and §5.

    python3 skills/sir-al-ishraq-look/references/measure_frames.py <cover.jpg> [<cover2.jpg> ...]

Each input is a cover thumbnail (i.ytimg.com/vi/<id>/maxresdefault.jpg). The measurement is taken on
the vertical frame in the middle of the 16:9 thumbnail, because that is the frame the channel's film
actually is: the blurred side panels are YouTube's fill, not the film.

Reports, per cover:
  mean_luma   mean of 0.2126R+0.7152G+0.0722B over the vertical frame, as a percent of 255
  p10, p90    10th and 90th percentile luma, so a dark field with one lit subject is visible
  black       share of pixels under 10% luma (26/255): the dark field the channel lives in
  sat         mean max(RGB)-min(RGB): how saturated the frame is
  title       bounding box of the yellow/white type, as a percent of frame height, with its colour

The numbers recorded in frame-measurements.json were produced by this file on 2026-12-25 from the
public cover thumbnails. Re-run it when a new film is added; do not copy a number forward.
"""
import json
import sys

import numpy as np
from PIL import Image


def measure(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    vw = int(round(h * 9 / 16))
    x0 = (w - vw) // 2
    c = np.asarray(im.crop((x0, 0, x0 + vw, h))).astype(np.int16)
    r, g, b = c[:, :, 0], c[:, :, 1], c[:, :, 2]
    mx, mn = c.max(2), c.min(2)
    luma = 0.2126 * r + 0.7152 * g + 0.0722 * b
    yellow = (r > 170) & (g > 120) & (b < 110) & (r - b > 90)
    white = (mn > 195) & ((mx - mn) < 40)
    text = yellow | white
    rows = np.where(text.sum(1) > 8)[0]
    title = None
    if len(rows):
        # the biggest vertical run of text rows is the title block
        runs, start, prev = [], rows[0], rows[0]
        for y in rows[1:]:
            if y - prev > 12:
                runs.append((start, prev))
                start = y
            prev = y
        runs.append((start, prev))
        a, b_ = max(runs, key=lambda t: t[1] - t[0])
        mask = yellow[a:b_ + 1].sum() >= white[a:b_ + 1].sum()
        col = c[a:b_ + 1][yellow[a:b_ + 1] if mask else white[a:b_ + 1]]
        title = {
            "top_pct": round(a / h * 100, 1),
            "bottom_pct": round(b_ / h * 100, 1),
            "height_pct_of_frame": round((b_ - a + 1) / h * 100, 1),
            "colour": "#%02x%02x%02x" % tuple(int(v) for v in col.mean(0)) if len(col) else None,
        }
    return {
        "mean_luma_pct": round(float(luma.mean()) / 255 * 100, 1),
        "p10_pct": round(float(np.percentile(luma, 10)) / 255 * 100, 1),
        "p90_pct": round(float(np.percentile(luma, 90)) / 255 * 100, 1),
        "black_pct": round(float((luma < 26).mean()) * 100, 1),
        "sat_pct": round(float((mx - mn).mean()) / 255 * 100, 1),
        "title": title,
    }


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    out = {p: measure(p) for p in argv}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
