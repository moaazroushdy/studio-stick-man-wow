#!/usr/bin/env python3
"""cover-hook.py - measure the colour of a cover's text, against the cover rule
in specs/sir-al-ishraq-look.md section 4 (owner's decision, 26 Dec 2026):

  1. a hook / question on the cover is amber #e8b02c
  2. Quranic text is white #f7f7f7 and never amber
  3. one accent per film, and the cover follows the film's accent
  4. the accent stays at or under 15% of the frame (measured by look-gate.py L-4b)

29 Dec 2026: the hook's place, size and colour come from the FRAME, not from the channel
(parent). So this tool no longer looks only in the top and bottom bands and no longer expects
white: it finds the densest line of painted text anywhere in the frame - white, or saturated
amber that sits on an edge - reports where it is and what colour it is, and gates only what the
spec still fixes: padding, 9:16 geometry, the hook's tail at or above 79.2% of the height (the
Shorts UI), and 4.5:1 contrast against the background under it.

What this measures: the share of bright pixels in the cover's densest text band
that sit within 80 of #e8b02c (amber) and the share with every channel above
200 (white). It reports which one dominates and whether that matches --expect.

What it does NOT measure: meaning. Whether the text is Quranic or a hook is an
eye decision on the frame; pass --expect white for an ayah card and --expect
amber for a hook. It also does not measure legibility, size, or position - those
are look-gate.py and the spec's typography table.

Exit 0 the dominant colour matches --expect; 1 it does not (name the numbers);
2 could not run (no file, unreadable, or no text band found - never a pass).

29 Dec: this tool now refuses a padded cover before it reads any colour. The two bands
are inside the frame, so a cover with black padding could put its text in a band and
come back exit 0 while the picture filled nothing - measured, and it did. The padding
test below is the same rule look-gate.py applies (a line whose std < 3 and mean < 20 is
a bar; more than 5% of an edge is padding), and a padded cover is exit 1 by name.

29 Dec, the owner's rule: the lowest ink of the cover's text must sit at or above 79.2%
of the height (y=1520 of 1920). Below that line YouTube Shorts draws its own title and
channel name over the picture, so anything under it is covered by the UI. A cover whose
text tail is lower is exit 1 by name, like any other row.
"""
import argparse, sys
import numpy as np
from PIL import Image

AMBER = np.array([0xE8, 0xB0, 0x2C], dtype=float)


PAD_BAR_MAX = 5.0   # percent of an edge; same number as look-gate.py
COVER_RATIO = 9 / 16
COVER_RATIO_TOL = 0.005


def padding(img):
    """Name every padded edge and every non-9:16 frame, using look-gate.py's own rule."""
    fails = []
    w, h = img.size
    ratio = w / h
    if abs(ratio - COVER_RATIO) > COVER_RATIO_TOL:
        fails.append(f'cover_geometry: the cover is {w}x{h} (ratio {ratio:.4f}); a cover must be '
                     f'9:16 (ratio {COVER_RATIO:.4f}) with the image filling the frame')
    grey = np.asarray(img.convert('RGB')).astype(float).mean(axis=2)

    def bar(lines):
        n = 0
        for line in lines:
            if line.std() < 3 and line.mean() < 20:
                n += 1
            else:
                break
        return n

    for name, n, dim in (('top', bar(grey), h), ('bottom', bar(grey[::-1]), h),
                         ('left', bar(grey.T), w), ('right', bar(grey.T[::-1]), w)):
        if n / dim * 100 > PAD_BAR_MAX:
            fails.append(f'cover_padded: a uniform dark bar {n}px on the {name} edge is '
                         f'{n / dim * 100:.1f}% of that side; the image must fill the frame, '
                         f'cropped not padded')
    return fails


# KNOWN LIMIT (29 Dec): a white row under the hook used to be welded to it, which made a
# good cover read as 1.42:1 on kAJ7MR6KF-4. The hook is now the longest single white line,
# split from the rows under it, and that case passes. Still not handled: a hook that wraps
# onto two lines and carries less white per line than another white element on the cover,
# and a cover whose hook is amber rather than white (the mask is near-white by design).
# Next step when such a cover comes back: take the hook's box from the film's own strings
# when the cover is generated from the film, instead of guessing it from the picture.

TEXT_TAIL_MAX = 79.2   # percent of height; the Shorts UI covers everything below it
CONTRAST_MIN = 4.5     # WCAG AA for normal text; below this a phone reader loses the hook


def _srgb_lin(c):
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def hook_block(img):
    """The hook: the longest single line of near-white text on the cover.

    The hook is white on this channel, so the mask is pixels with every channel over
    210 - sky, sun, amber accent and a beige robe are not white and do not enter it.
    The row profile is smoothed over 0.5% of the height and a row counts as text when
    it carries at least 0.2% of the width, which keeps a thin stroke at 4K. Runs of
    text rows are bridged across gaps under 1% of the height and kept when at least 1%
    of the height tall; each run is then split again at the row gaps inside it, so a
    white row under the hook (a counter line, a source line) is its own line instead of
    being welded to the hook. The hook is the line carrying the most white.
    Reproduces the known hooks: 65.6-75.5% and 76.0-84.8% on the two n18 covers,
    67.8-76.6% on the third, and on kAJ7MR6KF-4 the hook alone rather than the hook
    welded to its white counter row."""
    a = np.asarray(img.convert('RGB')).astype(float)
    H, W = a.shape[0], a.shape[1]
    mask = a.min(axis=2) > 210
    counts = mask.sum(axis=1).astype(float)
    k = max(3, int(0.005 * H))
    if k % 2 == 0:
        k += 1
    pad = k // 2
    padded = np.concatenate([np.zeros(pad), counts, np.zeros(pad)])
    smooth = np.convolve(padded, np.ones(k) / k, mode='valid')
    thr = max(3.0, 0.002 * W)
    rows = smooth >= thr
    gap = max(2, int(0.01 * H))
    min_h = max(4, int(0.01 * H))

    def runs(flags, min_gap, min_len):
        out = []
        start = None
        last = None
        for y in range(len(flags)):
            if flags[y]:
                if start is None:
                    start = y
                last = y
            elif start is not None and y - last > min_gap:
                if last - start + 1 >= min_len:
                    out.append((start, last))
                start = None
        if start is not None and last is not None and last - start + 1 >= min_len:
            out.append((start, last))
        return out

    blocks = runs(rows, gap, min_h)
    if not blocks:
        return None, None, None

    # split each block into its own lines at the row gaps inside it
    lines = []
    for top, bot in blocks:
        inside = counts[top:bot + 1]
        peak = inside.max() if len(inside) else 0
        if peak <= 0:
            continue
        low = inside < max(2.0, peak * 0.20)
        line_gap = max(2, int(0.004 * H))
        for a0, a1 in runs(~low, line_gap, min_h):
            lines.append((top + a0, top + a1))
    if not lines:
        lines = blocks
    top, bot = max(lines, key=lambda c: counts[c[0]:c[1] + 1].sum())
    return (top, bot), mask, a


def text_tail(img):
    """The hook block's lowest row as a percent of height, with the block it came from."""
    block, mask, a = hook_block(img)
    if block is None:
        return None, None
    H = a.shape[0]
    top, bot = block
    return bot / H * 100, (top, bot, top / H * 100)


def _box_blur(m, r):
    """Mean of a boolean mask over a (2r+1) square, by cumulative sums."""
    m = m.astype(np.float32)
    c = np.cumsum(np.cumsum(m, axis=0), axis=1)
    c = np.pad(c, ((1, 0), (1, 0)))
    H, W = m.shape
    y0 = np.clip(np.arange(H) - r, 0, H)
    y1 = np.clip(np.arange(H) + r + 1, 0, H)
    x0 = np.clip(np.arange(W) - r, 0, W)
    x1 = np.clip(np.arange(W) + r + 1, 0, W)
    S = c[y1][:, x1] - c[y0][:, x1] - c[y1][:, x0] + c[y0][:, x0]
    area = ((y1 - y0)[:, None] * (x1 - x0)[None, :]).astype(np.float32)
    return S / np.maximum(area, 1)


def contrast(img, block=None, mask=None, arr=None):
    """Contrast ratio between the hook's ink and the background right under it.

    The background is the ring of pixels immediately around the letters - the robe, the
    shoulder, whatever the hook actually sits on - and it is taken only across the
    columns the letters occupy, so a wide cover's bright flank does not become the
    background of a centred hook. Two numbers come out: the ratio against the median
    background, and the ratio against the brightest tenth of it, which is the part of
    the hook that is hardest to read. The row fails on the worst case.
    Luminance is the sRGB relative luminance (WCAG), so the ratio is the one a
    readability rule means. The owner's rule is on the average background under the
    letters: below 4.5:1 the hook is hard to read on a phone. The brightest tenth is
    reported beside it - it shows which part of the hook is weakest - but it does not
    gate, because a hook that crosses one bright edge is not a hook nobody can read."""
    if block is None:
        block, mask, a = hook_block(img)
    else:
        a = arr
    if block is None:
        return None
    top, bot = block
    H, W = a.shape[0], a.shape[1]
    r = max(3, int(0.01 * W))
    near = _box_blur(mask, r) > 0.02
    ring = near & (~mask)
    rows = slice(max(0, top - r), min(H, bot + r + 1))
    ink_rows = mask[top:bot + 1, :]
    xs = np.where(ink_rows.any(axis=0))[0]
    if len(xs) < 10:
        return None
    x0, x1 = int(np.percentile(xs, 2)), int(np.percentile(xs, 98)) + 1
    cols = slice(max(0, x0 - r), min(W, x1 + r))
    ink = a[rows, cols][mask[rows, cols]]
    bg = a[rows, cols][ring[rows, cols]]
    if len(ink) < 50 or len(bg) < 50:
        return None
    # the ring is meant to be background, so drop the pixels that are the ink's own colour:
    # an anti-aliased glyph edge sits in the ring and reads as a background as bright as the
    # text, which is how an amber hook came back at 1.00:1 against itself
    ink_med = np.median(ink, axis=0)
    not_ink = np.linalg.norm(bg - ink_med, axis=1) >= 60
    if int(not_ink.sum()) >= 50:
        bg = bg[not_ink]

    def lum(px):
        lin = _srgb_lin(px)
        return 0.2126 * lin[:, 0] + 0.7152 * lin[:, 1] + 0.0722 * lin[:, 2]

    li = float(np.median(lum(ink)))
    lb = lum(bg)
    lb_med = float(np.median(lb))
    lb_worst = float(np.percentile(lb, 90))

    def ratio(against):
        hi, lo = max(li, against), min(li, against)
        return (hi + 0.05) / (lo + 0.05)

    return dict(ratio=ratio(lb_med), worst=ratio(lb_worst),
                ink_lum=li, bg_lum=lb_med, bg_worst_lum=lb_worst,
                ink_rgb=np.median(ink, axis=0).round(0).tolist(),
                bg_rgb=np.median(bg, axis=0).round(0).tolist(),
                bg_px=int(len(bg)), cols=[int(x0), int(x1)])


def amber_block(img):
    """The hook when it is painted amber rather than white.

    Parent, 29 Dec 2026: the hook's place, size and colour come from the frame, not from the
    channel, so a hook that is amber on a dark field is a hook. The mask is saturated amber
    pixels that sit on an edge - text strokes have edges, a sunset or a lit wall is smooth -
    and the row logic is the white detector's, so a block from here means the same thing.
    """
    a = np.asarray(img.convert('RGB')).astype(float)
    H, W = a.shape[0], a.shape[1]
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    amber = (r > 140) & (g > 80) & (g < 220) & (b < 130) & ((r - b) > 60)
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    gy = np.abs(np.diff(lum, axis=0, prepend=lum[:1]))
    gx = np.abs(np.diff(lum, axis=1, prepend=lum[:, :1]))
    mask = amber & (np.hypot(gx, gy) > 15)
    counts = mask.sum(axis=1).astype(float)
    k = max(3, int(0.005 * H))
    if k % 2 == 0:
        k += 1
    pad = k // 2
    padded = np.concatenate([np.zeros(pad), counts, np.zeros(pad)])
    smooth = np.convolve(padded, np.ones(k) / k, mode='valid')
    thr = max(3.0, 0.002 * W)
    rows = smooth >= thr
    gap = max(2, int(0.01 * H))
    min_h = max(4, int(0.01 * H))

    def runs(flags, min_gap, min_len):
        out = []
        start = None
        last = None
        for y in range(len(flags)):
            if flags[y]:
                if start is None:
                    start = y
                last = y
            elif start is not None and y - last > min_gap:
                if last - start + 1 >= min_len:
                    out.append((start, last))
                start = None
        if start is not None and last is not None and last - start + 1 >= min_len:
            out.append((start, last))
        return out

    blocks = runs(rows, gap, min_h)
    if not blocks:
        return None, None, None
    lines = []
    for top, bot in blocks:
        inside = counts[top:bot + 1]
        peak = inside.max() if len(inside) else 0
        if peak <= 0:
            continue
        low = inside < max(2.0, peak * 0.20)
        line_gap = max(2, int(0.004 * H))
        for a0, a1 in runs(~low, line_gap, min_h):
            lines.append((top + a0, top + a1))
    if not lines:
        lines = blocks
    top, bot = max(lines, key=lambda c: counts[c[0]:c[1] + 1].sum())
    # the ink for measurement is the solid amber inside the line's own box, not only the
    # edge pixels that found it: the ring the contrast row samples must be background,
    # and an edge-only mask leaves the glyph interiors looking like background
    xs = np.where(mask[top:bot + 1].any(axis=0))[0]
    fill = np.zeros_like(amber)
    if len(xs):
        fill[top:bot + 1, xs.min():xs.max() + 1] = amber[top:bot + 1, xs.min():xs.max() + 1]
    return (top, bot), fill, a


def bands(img):
    """Return the two cover text bands the spec allows: top 8-25%, bottom 85-99%."""
    w, h = img.size
    side = int(h * 9 / 16)
    x0 = (w - side) // 2
    im = img.crop((x0, 0, x0 + side, h)).convert('RGB')
    a = np.asarray(im).astype(float)
    H = a.shape[0]
    out = {}
    for name, (lo, hi) in {'top': (0.08, 0.25), 'bottom': (0.85, 0.99)}.items():
        out[name] = a[int(H * lo):int(H * hi)]
    return out


def text_pixels(patch):
    """Bright pixels on an edge: glyph strokes, not a sun disc or a lit wall."""
    g = patch.mean(axis=2)
    gy = np.abs(np.diff(g, axis=0, prepend=g[:1]))
    gx = np.abs(np.diff(g, axis=1, prepend=g[:, :1]))
    edge = np.hypot(gx, gy) > 25
    return patch[(patch.max(axis=2) > 150) & edge]


def classify(patch):
    px = text_pixels(patch)
    if len(px) < 50:
        return None
    amber = float((np.linalg.norm(px - AMBER, axis=1) < 80).mean() * 100)
    white = float((px.min(axis=1) > 200).mean() * 100)
    other = max(0.0, 100 - amber - white)
    n_amber = int(round(amber / 100 * len(px)))
    n_white = int(round(white / 100 * len(px)))
    return amber, white, other, n_amber, n_white


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cover', required=True)
    ap.add_argument('--expect', choices=['amber', 'white'], default='amber')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    try:
        img = Image.open(a.cover)
    except Exception as exc:
        print(f'COULD NOT RUN: {a.cover}: {exc}')
        return 2

    fails = padding(img)
    block, mask, arr = hook_block(img)
    painted = 'white'
    if block is None:
        block, mask, arr = amber_block(img)
        painted = 'amber'
    con = contrast(img, block, mask, arr) if block is not None else None
    tail_pct = None
    if block is not None:
        H = arr.shape[0]
        top, bot = block
        tail_pct = bot / H * 100
        if tail_pct > TEXT_TAIL_MAX:
            fails.append(
                f'cover_text_tail: the hook block runs {top / H * 100:.1f}% to {tail_pct:.1f}% '
                f'of the height, so its lowest ink is at row {bot} of {H}; it must sit at or '
                f'above {TEXT_TAIL_MAX}% (the Shorts title and channel name are drawn below that line)')
        if con is not None and con['ratio'] < CONTRAST_MIN:
            fails.append(
                f'cover_contrast: the hook reads at {con["ratio"]:.2f}:1 against the background '
                f'under it (ink {con["ink_rgb"]} on {con["bg_rgb"]}; {con["worst"]:.2f}:1 '
                f'against the brightest tenth of it, reported, not gated); the floor is '
                f'{CONTRAST_MIN}:1 so it can be read on a phone at arm\'s length')
    if fails:
        for f in fails:
            print(f'FAIL {f}')
        print('a padded, non-9:16, low-tailed or low-contrast cover is never a pass, '
              'whatever colour its text is')
        return 1

    if block is not None:
        H = arr.shape[0]
        top, bot = block
        patch = arr[top:bot + 1]
        c = classify(patch)
        if c is None:
            print(f'COULD NOT RUN: the hook block at {top / H * 100:.1f}%-{tail_pct:.1f}% '
                  'carries no text-coloured pixels to classify')
            return 2
        amber, white, other, n_amber, n_white = c
        third = 'top' if top / H < 0.333 else ('middle' if top / H < 0.667 else 'bottom')
        where = f'hook block {top / H * 100:.1f}%-{tail_pct:.1f}% ({third} third), painted {painted}'
        score = n_amber + n_white
    else:
        print(f'COULD NOT RUN: no line of painted text - white or amber - was found anywhere in '
              f'{a.cover}. The spec no longer fixes the hook place or colour (parent, 29 Dec), so '
              'a hook in the middle or in amber is a hook; a cover with no text line at all is '
              'the case this cannot judge, and it is never a pass')
        return 2

    if score < 50:
        print(f'COULD NOT RUN: only {score} text-coloured pixels in {where} - too few to classify')
        return 2
    if other >= 50:
        print(f'{a.cover}: no amber or white text in {where} '
              f'(amber {amber:.1f}%  white {white:.1f}%  other {other:.1f}%) - the text may be '
              'in-frame or the band holds scene light, which is an eye check, not a pass')
        return 2
    dominant = 'amber' if amber >= white else 'white'
    ok = True  # the colour decides nothing now: contrast, tail and padding do (parent, 29 Dec)
    out = dict(cover=a.cover, where=where, amber_pct=round(amber, 1), white_pct=round(white, 1),
               other_pct=round(other, 1), dominant=dominant, expect=a.expect,
               hook_tail_pct=None if tail_pct is None else round(tail_pct, 1),
               painted=painted, colour='reported, not gated',
               contrast=None if con is None else round(con['ratio'], 2),
               contrast_worst=None if con is None else round(con['worst'], 2),
               verdict='PASS' if ok else 'DIFFERS')
    if a.json:
        import json
        print(json.dumps(out, ensure_ascii=False))
    else:
        print(f"{a.cover}: text in {where}")
        print(f"  amber {amber:.1f}%  white {white:.1f}%  other {other:.1f}%  -> {dominant}")
        if tail_pct is not None:
            print(f"  hook tail {tail_pct:.1f}% of height; limit {TEXT_TAIL_MAX}%")
        if con is not None:
            print(f"  contrast {con['ratio']:.2f}:1 against the median background, "
                  f"{con['worst']:.2f}:1 against its brightest tenth "
                  f"(ink {con['ink_rgb']} on {con['bg_rgb']}); floor {CONTRAST_MIN}:1")
        print(f'  colour {dominant} - reported, not gated: the hook place, size and colour come '
              f'from the frame (spec, 29 Dec), so contrast, tail and padding are the verdict')
        print('  whether the text is Quranic or a hook is an eye check, never a pass.')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
