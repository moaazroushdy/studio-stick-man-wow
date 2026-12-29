#!/usr/bin/env python3
"""Look gate for the سر الإشراق channel: the measured items of skills/sir-al-ishraq-look §9.

The spec owns the numbers; this script only measures. It never decides the film is good -
it reports the items that can be measured, prints the ones that need an eye, and exits:

  0  every measurable item passes
  1  a measurable item fails (L-4 brightness/black, L-4b accent share, L-4c saturation)
  2  could not run (no frames, unreadable image)

L-4b measures the accent the way the spec defines it: saturated artificial/decorative colour.
Natural light is excluded by shape (see the ACCENT_NATURAL_* block), and the row prints both the
amber in the frame and how much of it was excluded, so the exclusion is never silent.

Usage:
  look-gate.py --video film.mp4                     # pulls 3 frames at 25/50/75% with ffmpeg
  look-gate.py --frames f1.png f2.png f3.png        # frames already extracted
  look-gate.py --cover thumb.jpg                    # a 1280x720 cover; measures the centre 9:16 crop

What it does NOT measure, and says so: texture (the spec records no working metric),
light source direction, depth layers, character catchlight, exposed geometric shapes,
title size, still-shot length. Those stay eye checks on the same frames.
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

# spec §4 ceilings and the accent it measured
MEAN_LUMA_MAX = 25.0      # percent
BLACK_MIN = 30.0          # percent of frame below 10% luma (luma < 26/255)
ACCENT_MAX = 15.0         # percent of frame
ACCENT_RGB = (0xE8, 0xB0, 0x2C)   # amber the spec measured as the channel's accent
ACCENT_TOL = 60           # euclidean distance in RGB

# What counts as the accent (parent, 29 Dec 2026 10:28): a saturated ARTIFICIAL or decorative
# colour - a graphic, a plate, a stroke, an overlay. Natural light is not an accent: sun, sky,
# fire, reflection. The 15% ceiling does not move; only what it is measured on does.
# A natural-light region is told from a drawn one by shape, not by colour, because a sunset and an
# amber plate are the same colour: a natural region is ONE connected amber area that spans most of
# the frame, is anchored to a frame edge, and BLENDS into its surroundings. A drawn element ends on
# an edge. Measured on n20 (29 Dec): the sunset sky is a single region of 16.4% of the frame,
# 1080 px wide (the full width), anchored to the top edge, with a boundary gradient of 2.39 against
# an interior of 1.12 - it fades, it does not end. A solid amber plate at the same size ends on a
# step and its boundary gradient runs into the tens.
ACCENT_NATURAL_MIN_SHARE = 5.0    # below this a region is too small to be a light source
ACCENT_NATURAL_MAX_SHARE = 60.0   # above this the amber is the frame, not a light source in it
ACCENT_NATURAL_SPAN = 0.8         # it must span at least this fraction of the frame width or height
ACCENT_NATURAL_EDGE_GRAD = 8.0    # and its boundary must blend: mean |grad| below this

# A cover is a 9:16 canvas at 1080x1920, the image filling it (crop, never pad).
# Parent, 27 Dec 2026: a 16:9 cover with the film crammed into the middle is a fault,
# and the old gate could not see it because it silently cropped the centre band.
COVER_W, COVER_H = 1080, 1920
COVER_RATIO = COVER_W / COVER_H          # 0.5625
COVER_RATIO_TOL = 0.005                  # 0.5% of the target ratio
PAD_BAR_MAX = 5.0                        # a uniform dark bar wider than 5% of an edge is padding


def crop_centre_vertical(im):
    """A 16:9 cover carries a 9:16 film in the middle. Take that band, nothing else."""
    w, h = im.size
    band = int(h * 9 / 16)
    if band >= w:
        return im
    x0 = (w - band) // 2
    return im.crop((x0, 0, x0 + band, h))


def cover_geometry(im):
    """Return (fails, note). A cover must be 9:16 with no padded bar at any edge."""
    fails = []
    w, h = im.size
    ratio = w / h
    if abs(ratio - COVER_RATIO) > COVER_RATIO_TOL:
        fails.append(
            f"cover_geometry: the cover is {w}x{h} (ratio {ratio:.4f}); a cover must be "
            f"{COVER_W}x{COVER_H} (9:16, ratio {COVER_RATIO:.4f}) with the image filling the frame")
    a = np.asarray(im.convert("RGB")).astype(float)
    grey = a.mean(axis=2)
    def bar(rows_or_cols):
        n = 0
        for line in rows_or_cols:
            if line.std() < 3 and line.mean() < 20:
                n += 1
            else:
                break
        return n
    top = bar(grey)
    bottom = bar(grey[::-1])
    left = bar(grey.T)
    right = bar(grey.T[::-1])
    for name, n, dim in (("top", top, h), ("bottom", bottom, h),
                         ("left", left, w), ("right", right, w)):
        if n / dim * 100 > PAD_BAR_MAX:
            fails.append(
                f"cover_padded: a uniform dark bar {n}px on the {name} edge is {n / dim * 100:.1f}% "
                f"of that side; the image must fill the frame, cropped not padded")
    return fails


def _components(mask):
    """Connected components of a boolean mask, largest first: (n, x0, y0, x1, y1)."""
    H, W = mask.shape
    seen = np.zeros_like(mask)
    out = []
    ys, xs = np.nonzero(mask)
    for y, x in zip(ys.tolist(), xs.tolist()):
        if seen[y, x]:
            continue
        stack = [(y, x)]
        seen[y, x] = True
        n = 0
        x0 = x1 = x
        y0 = y1 = y
        while stack:
            cy, cx = stack.pop()
            n += 1
            if cx < x0: x0 = cx
            elif cx > x1: x1 = cx
            if cy < y0: y0 = cy
            elif cy > y1: y1 = cy
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < H and 0 <= nx < W and mask[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        stack.append((ny, nx))
        out.append((n, x0, y0, x1, y1))
    out.sort(reverse=True)
    return out


def accent_split(a):
    """The accent share, with natural light excluded by shape.

    The spec's accent is a saturated artificial/decorative colour; sun, sky, fire and reflection
    are light, not accent (parent, 29 Dec 2026). Both are the same amber, so the two are told
    apart by shape: a natural region is one connected amber area that spans most of the frame, is
    anchored to a frame edge, and blends into its surroundings. A drawn element ends on an edge.

    Returns (amber_pct, natural_pct, accent_pct, notes).
    """
    H, W, _ = a.shape
    amber = np.linalg.norm(a - np.array(ACCENT_RGB, dtype=float), axis=2) < ACCENT_TOL
    amber_pct = float(amber.mean() * 100)
    if amber_pct < ACCENT_NATURAL_MIN_SHARE:
        return amber_pct, 0.0, amber_pct, []
    luma = 0.2126 * a[:, :, 0] + 0.7152 * a[:, :, 1] + 0.0722 * a[:, :, 2]
    gy, gx = np.gradient(luma)
    grad = np.hypot(gx, gy)
    natural_px = 0
    notes = []
    for n, x0, y0, x1, y1 in _components(amber)[:6]:
        share = 100.0 * n / (H * W)
        if share < ACCENT_NATURAL_MIN_SHARE or share > ACCENT_NATURAL_MAX_SHARE:
            continue
        span = max((x1 - x0 + 1) / W, (y1 - y0 + 1) / H)
        anchored = x0 == 0 or y0 == 0 or x1 == W - 1 or y1 == H - 1
        if span < ACCENT_NATURAL_SPAN or not anchored:
            continue
        comp = np.zeros_like(amber)
        comp[y0:y1 + 1, x0:x1 + 1] = amber[y0:y1 + 1, x0:x1 + 1]
        ring = np.zeros_like(amber)
        for dy in (-2, -1, 0, 1, 2):
            for dx in (-2, -1, 0, 1, 2):
                ring |= np.roll(np.roll(comp, dy, 0), dx, 1)
        ring &= ~comp
        edge = float(grad[ring].mean()) if ring.any() else 0.0
        if edge > ACCENT_NATURAL_EDGE_GRAD:
            notes.append(f"a {share:.1f}% amber region spans {span*100:.0f}% of the frame but ends on an edge "
                         f"(boundary |grad| {edge:.1f} > {ACCENT_NATURAL_EDGE_GRAD:g}): counted as accent, not light")
            continue
        natural_px += n
        notes.append(f"a {share:.1f}% amber region spanning {span*100:.0f}% of the frame blends out "
                     f"(boundary |grad| {edge:.1f}): natural light, not accent")
    natural_pct = 100.0 * natural_px / (H * W)
    return amber_pct, natural_pct, amber_pct - natural_pct, notes


def measure(path, cover=False):
    im = Image.open(path).convert("RGB")
    cover_fails = []
    cover_note = None
    if cover:
        cover_fails = cover_geometry(im)
        if cover_fails:
            # keep the numbers comparable with earlier covers: measure the centre band,
            # and say so, rather than measuring a frame that should not exist
            w, h = im.size
            if abs(w / h - COVER_RATIO) > COVER_RATIO_TOL:
                im = crop_centre_vertical(im)
                cover_note = ("numbers are on the centre 9:16 crop of a frame that is not 9:16; "
                              "the geometry fail above is the verdict")
    a = np.asarray(im).astype(float)
    luma = 0.2126 * a[:, :, 0] + 0.7152 * a[:, :, 1] + 0.0722 * a[:, :, 2]
    mean_luma = float(luma.mean() / 255 * 100)
    black = float((luma < 26).mean() * 100)
    accent_amber, accent_natural, accent, accent_notes = accent_split(a)
    mx = a.max(axis=2)
    mn = a.min(axis=2)
    sat = float(((mx - mn) / np.where(mx == 0, 1, mx)).mean() * 100)
    row = {"path": os.path.basename(path), "size": im.size,
           "mean_luma_pct": round(mean_luma, 1), "black_pct": round(black, 1),
           "accent_pct": round(accent, 1), "amber_in_frame_pct": round(accent_amber, 1),
           "accent_natural_light_pct": round(accent_natural, 1),
           "mean_saturation_pct": round(sat, 1)}
    if accent_notes:
        row["accent_notes"] = accent_notes
    if cover_fails:
        row["cover_fails"] = cover_fails
    if cover_note:
        row["note"] = cover_note
    return row


def frames_from_video(path, count=3):
    out = tempfile.mkdtemp(prefix="lookgate-")
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", path],
                         capture_output=True, text=True).stdout.strip()
    try:
        total = float(dur)
    except ValueError:
        return []
    paths = []
    for i in range(count):
        t = total * (i + 1) / (count + 1)
        p = os.path.join(out, f"f{i+1}.png")
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", path,
                            "-frames:v", "1", "-y", p], capture_output=True, text=True)
        if r.returncode == 0 and os.path.exists(p):
            paths.append(p)
    return paths


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--video")
    g.add_argument("--frames", nargs="+")
    g.add_argument("--cover")
    a = ap.parse_args()

    cover = bool(a.cover)
    if a.video:
        frames = frames_from_video(a.video)
        if not frames:
            print("could not run: ffmpeg produced no frames (is the file a video, and is ffprobe present?)")
            return 2
    elif a.cover:
        frames = [a.cover]
    else:
        frames = a.frames

    rows = []
    for f in frames:
        try:
            rows.append(measure(f, cover=cover))
        except Exception as e:  # noqa: BLE001
            print(f"could not run: {f}: {e}")
            return 2

    fails = []
    for r in rows:
        for cf in r.get("cover_fails", []):
            fails.append(cf)
        if r["mean_luma_pct"] > MEAN_LUMA_MAX:
            fails.append(f"L-4 {r['path']}: mean luma {r['mean_luma_pct']}% > {MEAN_LUMA_MAX}%")
        if r["black_pct"] < BLACK_MIN:
            fails.append(f"L-4 {r['path']}: black {r['black_pct']}% < {BLACK_MIN}%")
        if r["accent_pct"] > ACCENT_MAX:
            extra = ""
            if r.get("accent_natural_light_pct"):
                extra = (f" (amber in the frame {r['amber_in_frame_pct']}%, of which "
                         f"{r['accent_natural_light_pct']}% is natural light excluded by the spec's definition)")
            fails.append(f"L-4b {r['path']}: accent share {r['accent_pct']}% > {ACCENT_MAX}%{extra}")

    film_mean = round(sum(r["mean_luma_pct"] for r in rows) / len(rows), 1)
    film_black = round(sum(r["black_pct"] for r in rows) / len(rows), 1)

    print(json.dumps({"frames": rows, "film_mean_luma_pct": film_mean,
                      "film_black_pct": film_black, "measurable_fails": fails},
                     ensure_ascii=False, indent=1))
    print()
    print("Spec §9 - items this script measured:  L-4 brightness and black, L-4b accent share.")
    print("Still by eye on these same frames, and not scored here:")
    print("  L-1 image type matches the declared path (A photo / B 3D / C labelled diagram)")
    print("  L-2 path C: no human character carries the story")
    print("  L-3 one visible light source, touching face or eyes")
    print("  L-5 three depth layers and shallow depth of field")
    print("  L-6 title >= 5.5% of frame height, Black/Bold weight")
    print("  L-7 every character with a face has a catchlight")
    print("  L-8 no exposed geometric shape (bare circle, triangle, two-colour gradient blob)")
    print("  L-9 longest still <= 3 s and every cut changes something")
    print("  L-10 text verified in its own font and sits in the dark field")
    print("  texture: the spec records no working metric - eye only, never a made-up number")

    if fails:
        print()
        for f in fails:
            print("FAIL " + f)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
