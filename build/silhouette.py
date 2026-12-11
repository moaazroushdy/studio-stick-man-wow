"""silhouette.py - the source's own body shape as the target.

For each beat: take the source figure's silhouette from its panel and the replica's at the same time,
normalise both to the same height with the feet on the same origin, and compute the overlap (IoU).
This is the target the pose is fitted to; joint angles and hand-picked metrics are only guards.
"""
import numpy as np
from PIL import Image


def _mask(a, thr=105):
    return (a > thr).astype(np.uint8)


def _drop_prop(m, run_frac=0.34):
    """Remove the prop. The prop is a solid mass, so its columns carry a long unbroken vertical run;
    a figure's limbs are thin and never do. Every column whose longest run exceeds run_frac of the
    panel height is cut, together with everything to its right."""
    h = m.shape[0]
    cut = None
    for x in range(m.shape[1]):
        col = m[:, x]
        best = cur = 0
        for v in col:
            cur = cur + 1 if v else 0
            best = max(best, cur)
        if best > run_frac * h:
            cut = x
            break
    if cut is None:
        return m
    out = m.copy()
    out[:, max(0, cut - 2):] = 0
    return out


def normalised(m, h=128):
    """Crop to the figure, scale to height h, put the feet on the bottom row and the feet centroid at
    the horizontal centre, so two silhouettes can be compared directly."""
    ys, xs = np.nonzero(m)
    if len(xs) < 40:
        return None
    sub = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    hh, ww = sub.shape
    scale = h / float(hh)
    w2 = max(1, int(round(ww * scale)))
    im = Image.fromarray((sub * 255).astype(np.uint8)).resize((w2, h), Image.BILINEAR)
    a = np.asarray(im) > 127
    # anchor: centroid of the lowest 8% of rows
    feet = a[int(h * 0.92):, :]
    fy, fx = np.nonzero(feet)
    cx = int(round(fx.mean())) if len(fx) else w2 // 2
    out = np.zeros((h, h), dtype=bool)
    x0 = h // 2 - cx
    for y in range(h):
        row = a[y]
        xs_row = np.nonzero(row)[0]
        for x in xs_row:
            xx = x + x0
            if 0 <= xx < h:
                out[y, xx] = True
    return out


def figure_from(a, x_from=0, x_to=None, thr=105):
    """Take the figure from a panel using a declared region that ends at the prop's left edge.
    Column-run heuristics fail once the figure itself is thick, which is how the first version of
    this harness ended up comparing a figure against a figure-plus-stone."""
    if x_to is None:
        x_to = a.shape[1]
    sub = a[:, int(x_from):int(x_to)]
    return _mask(sub, thr)


def iou(m_src, m_rep):
    a = normalised(_drop_prop(_mask(m_src)))
    b = normalised(_drop_prop(_mask(m_rep)))
    if a is None or b is None:
        return None
    inter = np.logical_and(a, b).sum()
    union = np.logical_or(a, b).sum()
    return round(float(inter) / float(union), 3)
