"""fidelity.py - measurements a viewer would make with their eye, made with numbers instead.

Two checks that the element-by-element scorecard could not see, both added after the user rejected a
film the gate had called CLEAN:

  pose_metrics(frame_gray)   what the body is doing: spread, centroid height, torso tilt
  rolling_rotation(...)      whether a rolling surface turns about its own axis, and at the rate its
                             travel implies (rolling without slipping)

Nothing here reports a pass on its own; gate.py owns the thresholds and reads them from rules.json.
"""
import math

import numpy as np


def _erode(m, k=5):
    e = m.copy()
    r = k // 2
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            e &= np.roll(np.roll(m, dy, axis=0), dx, axis=1)
    return e


def figure_mask(a, thr=105, ground_y=None):
    """Bright figure on a dark stage, with the prop and the light pool removed: the prop is the
    largest filled blob, and the pool lives on the floor line, so rows below the ground are cut."""
    m = a > thr
    if ground_y is not None:
        m[int(ground_y) - 4:, :] = False
    big = _erode(m, 5)
    if big.sum() < 30:
        return m
    ys, xs = np.nonzero(big)
    mid = float(np.median(xs))
    right = xs > mid
    if right.sum() < 10:
        return m
    x0, x1 = int(xs[right].min()), int(xs[right].max())
    y0, y1 = int(ys[right].min()), int(ys[right].max())
    keep = m.copy()
    keep[max(0, y0 - 2):y1 + 3, max(0, x0 - 2):x1 + 3] = False
    return keep


def pose_metrics_v2(a, thr=105):
    """Pose metrics that can tell a crouch from a drive, measured on the silhouette only.

    The old metric was the tilt of the upper 45% of the mask, which includes the arms, so a pitched
    torso and extended arms produced the same number and a crouch passed. This one measures:
      head_frac      head centre height as a fraction of figure height (proportions: bigger head,
                     shorter legs puts this lower)
      centroid_up    centroid height as a fraction of figure height (where the mass sits)
      spread         figure width / height
      leg_split_frac the share of the figure's rows in which two separate legs are visible - a
                     kneeling figure folds its legs together and scores low, a braced figure with the
                     rear leg driven out scores high
    """
    m = a > thr
    ys, xs = np.nonzero(m)
    if len(xs) < 60:
        return None
    y_top, y_bot = int(ys.min()), int(ys.max())
    h = y_bot - y_top + 1
    w = int(xs.max() - xs.min()) + 1

    def n_runs(row, min_w=2):
        xr = np.nonzero(m[row])[0]
        if len(xr) == 0:
            return 0
        runs, start, prev = 0, xr[0], xr[0]
        for x in xr[1:]:
            if x - prev > 2:
                if prev - start + 1 >= min_w:
                    runs += 1
                start = x
            prev = x
        if prev - start + 1 >= min_w:
            runs += 1
        return runs

    two = sum(1 for row in range(y_top, y_bot + 1) if n_runs(row) == 2)
    top_rows = ys < y_top + 0.12 * h
    head_y = float(ys[top_rows].mean())
    return {
        "head_frac": round(float((y_bot - head_y) / h), 3),
        "centroid_up": round(float((y_bot - ys.mean()) / h), 3),
        "spread": round(w / h, 3),
        "leg_split_frac": round(two / float(h), 3),
    }


def hand_contacts(a, thr=105, gap=7):
    """How many separate places the figure touches the prop along the prop's left edge.

    Two hands on the stone = two contact clusters. A walking figure beside a stone = zero or one.
    The prop is the largest bright blob; its left edge is scanned row by row and a row counts as
    contact when figure pixels sit within `gap` px to the left of that edge.
    """
    m = a > thr
    big = _erode(m, 5)
    if big.sum() < 30:
        return None
    ys, xs = np.nonzero(big)
    mid = float(np.median(xs))
    right = xs > mid
    if right.sum() < 10:
        return None
    sx0 = int(xs[right].min()); sy0 = int(ys[right].min()); sy1 = int(ys[right].max())
    rows = []
    for y in range(sy0, sy1 + 1):
        band = m[y, max(0, sx0 - gap):sx0]
        if band.any():
            rows.append(y)
    clusters = 0
    prev = None
    for y in rows:
        if prev is None or y - prev > 4:
            clusters += 1
        prev = y
    return clusters


def head_lead(a, thr=105):
    """How far the head sits ahead of the feet, as a fraction of figure height: a pitched, driving
    figure leads with the head, an upright or walking one does not."""
    m = a > thr
    ys, xs = np.nonzero(m)
    if len(xs) < 60:
        return None
    y_top, y_bot = int(ys.min()), int(ys.max())
    h = y_bot - y_top + 1
    top = ys < y_top + 0.12 * h
    low = ys > y_bot - 0.08 * h
    if top.sum() < 5 or low.sum() < 5:
        return None
    return round(float((xs[top].mean() - xs[low].mean()) / h), 3)


def pose_metrics(a, thr=105, ground_y=None):
    """spread = width/height of the figure; centroid_up = centroid height as a fraction of the
    figure's height; torso_deg = tilt of the upper 45% of the figure from vertical (0 = upright)."""
    m = figure_mask(a, thr, ground_y)
    ys, xs = np.nonzero(m)
    if len(xs) < 40:
        return None
    gy = int(ys.max())
    h = int(ys.max() - ys.min()) + 1
    w = int(xs.max() - xs.min()) + 1
    top = ys < ys.min() + 0.45 * h
    torso = float("nan")
    if top.sum() > 20:
        slope = np.polyfit(ys[top].astype(float), xs[top].astype(float), 1)[0]
        torso = float(np.degrees(np.arctan(slope)))
    return {"spread": round(w / h, 3), "centroid_up": round(float((gy - ys.mean()) / h), 3),
            "torso_deg": round(torso, 1)}


def _angular_profile(a, cx, cy, r0, r1, n=360):
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    prof = np.zeros(n)
    rs = np.linspace(r0, r1, 24)
    for r in rs:
        prof += a[(cy + r * np.sin(th)).astype(int), (cx + r * np.cos(th)).astype(int)]
    prof /= len(rs)
    return prof - prof.mean()


def measured_rotation(deg_a, deg_b, cx, cy, radius_px):
    """Angular displacement of the surface texture about the object's own centre, in degrees.
    Positive = clockwise on screen. Returns (degrees, correlation peak)."""
    r0, r1 = max(4.0, radius_px * 0.38), max(6.0, radius_px * 0.90)
    pa = _angular_profile(deg_a, cx, cy, r0, r1)
    pb = _angular_profile(deg_b, cx, cy, r0, r1)
    if pa.std() < 1e-6 or pb.std() < 1e-6:
        return 0.0, 0.0
    xc = np.fft.irfft(np.fft.rfft(pb) * np.conj(np.fft.rfft(pa)))
    shift = int(np.argmax(xc))
    if shift > 180:
        shift -= 360
    peak = float(xc.max() / (pa.std() * pb.std() * len(pa)))
    return float(shift), peak


def expected_rotation(travel_px, radius_px):
    """Rolling without slipping: one full turn per circumference of travel."""
    return math.degrees(travel_px / max(1.0, radius_px))
