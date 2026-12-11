"""camera.py - one camera model, shared by the renderer and the check.

A shot is declared in the plan (`camera.shots[]`). This module turns that block into the numbers
the renderer draws from - where the bar sits, where the wall base sits, how tall the cast is, how
much a figure at a given depth is scaled - and measures the same cues back out of a finished
frame, so "the camera obeys the plan" is a measurement and not a hope.

Every share below is measured on the source, not chosen. MBghiGJ6Gso, read on 11 Dec 2026 by
drawing the video element's own pixels to a canvas (360x640) at 8.0, 20.0 and 43.0 s and taking
the bright-pixel row profile:

    highest figure (hands on the bar)   0.406 of frame height
    bar row                             0.425
    wall base (the line the floor starts) 0.716
    lowest figure (the one who sits)    0.825
    cast block, bar to lowest figure    0.420
    one hanging figure                  0.28-0.30 at 43 s, 0.13-0.29 at 8 s (two depths)

The plan carried 0.52-0.59 for the cast before this: it was read off a page screenshot cropped to
336x506 out of a 640-row frame, which inflates every vertical share by 640/506 = 1.265, and it
compared that cast block against our single hanging figure. Re-measured from the frame's own
pixels, the source's cast block is 0.42 and its single figure is 0.28 - and ours was already 0.28.
What was wrong was not the figure's size but where the bar sat and that our cast stopped at the
ground line instead of reaching into the foreground.
"""
import numpy as np

FRAME_W, FRAME_H = 1080, 1920

# 35 mm-equivalent focal lengths. A long lens compresses: a figure 220 px nearer the camera grows
# by 9% at 85 mm and by 44% at 24 mm, which is the whole visible difference between the two.
LENS_MM = {"wide": 24.0, "normal": 50.0, "long": 85.0}
# camera distance expressed in millimetres per millimetre of focal length: 85 mm -> 2550 mm out,
# which is a portrait working distance, and it keeps the compression a long lens is chosen for.
DISTANCE_PER_MM = 30.0

# what the plan's framing block may say, and what to do when it is silent
DEFAULT_FRAMING = {
    "bar_row_of_frame": 0.425,
    "ground_row_of_frame": 0.716,
    "cast_bottom_row_of_frame": 0.825,
    "figure_height_of_frame": 0.280,
    "cast_height_of_frame": 0.420,
}


class Shot:
    """One shot of the plan's camera block, as numbers in frame pixels."""

    def __init__(self, block, frame_h=FRAME_H, frame_w=FRAME_W):
        b = dict(block or {})
        self.raw = b
        self.frame_h, self.frame_w = frame_h, frame_w
        self.t = float(b.get("t", 0.0))
        self.t_end = float(b.get("t_end", self.t))
        self.azimuth = str(b.get("azimuth", "behind")).lower()
        self.elevation = str(b.get("elevation", "eye")).lower()
        self.lens = str(b.get("lens", "long")).lower()
        self.camera_height = str(b.get("camera_height", "hip height, static")).lower()
        fr = dict(DEFAULT_FRAMING)
        fr.update({k: v for k, v in (b.get("framing") or {}).items()
                   if isinstance(v, (int, float)) and k in DEFAULT_FRAMING})
        self.framing = fr

    # ---- rows the renderer places things on -------------------------------------------------
    @property
    def bar_y(self):
        return self.framing["bar_row_of_frame"] * self.frame_h

    @property
    def ground_y(self):
        return self.framing["ground_row_of_frame"] * self.frame_h

    @property
    def cast_bottom_y(self):
        return self.framing["cast_bottom_row_of_frame"] * self.frame_h

    @property
    def figure_h(self):
        return self.framing["figure_height_of_frame"] * self.frame_h

    @property
    def cast_height(self):
        return (self.cast_bottom_y - self.bar_y) / self.frame_h

    @property
    def horizon_y(self):
        """A level camera at hip height puts the horizon on the figure's hip row."""
        return self.bar_y + 0.30 * self.figure_h

    # ---- the lens --------------------------------------------------------------------------
    @property
    def focal_mm(self):
        return LENS_MM.get(self.lens, LENS_MM["long"])

    def depth_scale(self, z_px):
        """Size multiplier for a figure `z_px` nearer the camera than the subject plane."""
        d = self.focal_mm * DISTANCE_PER_MM
        d = max(d, abs(z_px) + 1.0)
        return d / (d - z_px)

    # ---- what the check compares against ----------------------------------------------------
    def expected(self):
        return dict(bar_row=round(self.framing["bar_row_of_frame"], 4),
                    ground_row=round(self.framing["ground_row_of_frame"], 4),
                    cast_bottom_row=round(self.framing["cast_bottom_row_of_frame"], 4),
                    figure_height=round(self.framing["figure_height_of_frame"], 4),
                    cast_height=round(self.cast_height, 4),
                    azimuth=self.azimuth, elevation=self.elevation, lens=self.lens,
                    camera_height=self.camera_height)

    def report(self):
        r = self.expected()
        r.update(bar_y=round(self.bar_y, 1), ground_y=round(self.ground_y, 1),
                 cast_bottom_y=round(self.cast_bottom_y, 1), figure_h=round(self.figure_h, 1),
                 horizon_y=round(self.horizon_y, 1), focal_mm=self.focal_mm)
        return r


def shot_for(plan, t=None):
    """The shot the plan declares for time `t` (the first shot when the plan has one shot)."""
    cam = (plan or {}).get("camera") or {}
    shots = cam.get("shots") or []
    if not shots:
        return Shot({})
    if t is None:
        return Shot(shots[0])
    for s in shots:
        if float(s.get("t", 0.0)) <= t <= float(s.get("t_end", 1e9)):
            return Shot(s)
    return Shot(shots[-1])


# ---------------------------------------------------------------- measuring a frame back out
def grey(path, w=270, h=480):
    """One frame as a small grey array, the size the checks measure at."""
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-frames:v", "1",
                          "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw[: w * h], dtype=np.uint8)
    if a.size != w * h:
        raise SystemExit(f"camera: could not decode a frame from {path}")
    return a.reshape(h, w)


def cues_from_grey(a, thr=150, window=None):
    """Measured camera cues out of one grey frame.

    cast_top    topmost bright row of a figure - the hands on the bar, so the bar row
    cast_bottom bottommost bright row - the lowest figure
    cast_height the cast block, as a share of frame height
    figure_h    the tallest single figure's height, as a share of frame height
    symmetry    mirror overlap of that figure about its own vertical axis: a back view is
                symmetric (0.85 and up), a three-quarter view is not (0.6 and under)

    Lines that run the width of the frame - the bar, a ground line - are blanked before the
    figures are separated, or the bar joins three bodies into one component. The HUD band is
    excluded by `window`, which the caller takes from the plan.
    """
    h, w = a.shape
    m = a >= thr
    y0, y1 = (int(window[0] * h), int(window[1] * h)) if window else (0, h)
    win = np.zeros_like(m)
    win[y0:y1] = m[y0:y1]
    wide = np.where(win.sum(axis=1) >= 0.55 * w)[0]
    if wide.size:
        win[wide, :] = False
    cols = win.any(axis=0)
    runs, start = [], None
    for x in range(w):
        if cols[x] and start is None:
            start = x
        elif not cols[x] and start is not None:
            runs.append((start, x - 1))
            start = None
    if start is not None:
        runs.append((start, w - 1))
    figs = []
    for c0, c1 in runs:
        if (c1 - c0) < 0.02 * w:
            continue
        band = win[:, c0:c1 + 1]
        rows_on = band.any(axis=1)
        # a figure can sit directly above another one in the same columns (the one still hanging
        # and the one who quit, both on the left); split them on a real gap in the rows
        sub_runs, r0 = [], None
        for y in range(y0, y1):
            if rows_on[y] and r0 is None:
                r0 = y
            elif not rows_on[y] and r0 is not None:
                sub_runs.append((r0, y - 1))
                r0 = None
        if r0 is not None:
            sub_runs.append((r0, y1 - 1))
        for t, b in sub_runs:
            if (b - t) < 0.06 * h:
                continue
            sub = band[t:b + 1]
            cs = np.where(sub.any(axis=0))[0]
            if cs.size == 0:
                continue
            block = sub[:, cs[0]:cs[-1] + 1]
            mirror = block[:, ::-1]
            inter = float((block & mirror).sum())
            union = float((block | mirror).sum()) or 1.0
            figs.append(dict(top=round(t / h, 4), bottom=round(b / h, 4),
                             height=round((b - t + 1) / h, 4),
                             x0=round((c0 + int(cs[0])) / w, 4),
                             x1=round((c0 + int(cs[-1])) / w, 4),
                             symmetry=round(inter / union, 3)))
    if not figs:
        return dict(cast_top=None, cast_bottom=None, cast_height=None, figure_h=None,
                    symmetry=None, figures=[])
    figs.sort(key=lambda f: -f["height"])
    tallest = figs[0]
    return dict(cast_top=min(f["top"] for f in figs),
                cast_bottom=max(f["bottom"] for f in figs),
                cast_height=round(max(f["bottom"] for f in figs) - min(f["top"] for f in figs), 4),
                figure_h=tallest["height"], symmetry=tallest["symmetry"], figures=figs)


def cues(path, **k):
    """Cues from the first frame of `path`."""
    return cues_from_grey(grey(path), **k)


def grey_at(path, t, w=270, h=480):
    """One frame at time `t` as a small grey array."""
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t):.3f}", "-i", str(path),
                          "-frames:v", "1", "-vf", f"scale={w}:{h}", "-f", "rawvideo",
                          "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw[: w * h], dtype=np.uint8)
    if a.size != w * h:
        raise SystemExit(f"camera: no frame at {t} s in {path}")
    return a.reshape(h, w)


def cues_at(path, t, **k):
    return cues_from_grey(grey_at(path, t), **k)


def body_width_at(path, t, fig, thr=150):
    """The silhouette's width at 0.55 of the figure's height, over the figure's height.

    Taken from the frame, not from the draw call: the number that pushed these films too fat was
    a radius in the renderer, and a radius is not what the eye measures.
    """
    a = grey_at(path, t)
    h, w = a.shape
    y = int((fig["top"] + 0.55 * (fig["bottom"] - fig["top"])) * h)
    row = a[y] >= thr
    x0, x1 = int(fig["x0"] * w), int(fig["x1"] * w)
    xs = np.where(row[x0:x1 + 1])[0]
    if xs.size == 0:
        return None
    return round(float(xs[-1] - xs[0] + 1) / ((fig["bottom"] - fig["top"]) * h), 4)


def loop_closure(path, w=270, h=480, thr=150):
    """How far the last frame is from the first, and the last half second from the first."""
    import subprocess
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                "-of", "default=nw=1:nk=1", str(path)],
                               capture_output=True, text=True).stdout.strip() or 0.0)
    frames = []
    for t in (0.0, 0.5, max(0.0, dur - 0.55), max(0.0, dur - 0.05)):
        try:
            frames.append(grey_at(path, t, w, h).astype(np.int16))
        except SystemExit:
            return dict(last_vs_first=None, window=None)
    if len(frames) < 4:
        return dict(last_vs_first=None, window=None)
    last_first = float(np.abs(frames[3] - frames[0]).mean()) / 255.0
    window = float(np.abs(frames[2] - frames[1]).mean()) / 255.0
    return dict(last_vs_first=round(last_first, 5), window=round(window, 5))
