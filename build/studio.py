"""studio.py - deterministic frame engine for the studio films.
Preserves full compatibility with film1..6 & stick1 while providing:
  - Anatomically valid 2-bone IK (solve_knee_ik / solve_elbow_ik) preventing knee-on-floor glitches
  - 3D shaded faceless capsule mannequins with kinematic telemetry logging
  - 5-layer depth-texture-3d primitives (sky_gradient, radial_halo, horizon_haze,
    parallax_silhouette, brushed_ground, micro_gravel, long_shadow,
    foreground_vignette, faceted_rock_pile, rolling_wheel) and facing-aware
    character_25d (side, 3/4, front, back)
  - World-space-lit rotating & morphing stone (inner cracks spin while top spotlight highlight stays fixed)
  - Grounded volumetric spotlight stages & Gaussian-blurred end cards
"""
import hashlib
import math
import os
import subprocess
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, features

W, H = 1080, 1920
PAPER   = (246, 241, 231)
PAPER2  = (238, 232, 220)
INK     = (20, 22, 26)
SUPPORT = (62, 74, 90)
ACCENT  = (228, 161, 27)
ALARM   = (196, 68, 46)
GREEN   = (58, 125, 90)
MUTED   = (154, 152, 145)
CREAM   = (250, 246, 238)

STUDIO_DIR = Path(__file__).resolve().parent.parent
HAS_RAQM = bool(features.check("raqm"))
try:
    import arabic_reshaper  # type: ignore
    from bidi.algorithm import get_display  # type: ignore
    _HAS_AR_SHAPER = True
except Exception:
    _HAS_AR_SHAPER = False
_FONT_CACHE = {}


def _find_font(candidates):
    for p in candidates:
        if p and os.path.isfile(p):
            return p
    return candidates[0]


F_AR = _find_font([
    "/usr/share/fonts/truetype/noto/NotoSansArabic-Black.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf",
    str(STUDIO_DIR / "fonts" / "NotoSansArabic-Black.ttf"),
    "C:/Windows/Fonts/tahomabd.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
])
F_ARB = _find_font([
    "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansArabic-Black.ttf",
    str(STUDIO_DIR / "fonts" / "NotoSansArabic-Bold.ttf"),
    "C:/Windows/Fonts/tahomabd.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
])
F_LAT = _find_font([
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    str(STUDIO_DIR / "fonts" / "DejaVuSans-Bold.ttf"),
    "C:/Windows/Fonts/arialbd.ttf",
    "C:/Windows/Fonts/segoeuib.ttf",
])


def _font(font_path, px):
    px = max(10, int(round(px)))
    key = (font_path, px)
    f = _FONT_CACHE.get(key)
    if f is None:
        if font_path and os.path.isfile(font_path):
            f = ImageFont.truetype(font_path, px)
        else:
            f = ImageFont.load_default()
        _FONT_CACHE[key] = f
    return f


def has_arabic(s):
    return any("\u0600" <= ch <= "\u06FF" or "\u0750" <= ch <= "\u077F" for ch in s)


def resolve_out(rel_or_abs):
    p = str(rel_or_abs)
    prefix = "/downloads/studio/"
    if p.startswith(prefix) and not os.path.isdir("/downloads/studio"):
        p = str(STUDIO_DIR / p[len(prefix):])
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    return p


# ---------------------------------------------------------------- easing
def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def _shape_ar(s):
    """Fallback Arabic shaping when raqm is unavailable. Ported from his studioV3."""
    if HAS_RAQM or not has_arabic(s) or not _HAS_AR_SHAPER:
        return s
    return get_display(arabic_reshaper.reshape(s))


def lerp(a, b, u): return a + (b - a) * u
def ease_io(u):  u = clamp(u); return 4*u*u*u if u < .5 else 1-((-2*u+2)**3)/2
def ease_out(u): u = clamp(u); return 1-(1-u)**3
def ease_in(u):  u = clamp(u); return u*u*u
def smooth(u):   u = clamp(u); return u*u*u*(10 - 15*u + 6*u*u)
def ease_back(u, s=1.7):
    u = clamp(u); c = s+1; return 1 + c*(u-1)**3 + s*(u-1)**2
def seg(t, t0, t1):
    if t1 <= t0: return 1.0 if t >= t1 else 0.0
    return clamp((t-t0)/(t1-t0))
def pulse(t, t0, dur):
    u = seg(t, t0, t0+dur)
    return math.sin(math.pi*u) if 0 < u < 1 else 0.0
def h01(*args):
    s = "|".join(f"{a:.4f}" if isinstance(a, float) else str(a) for a in args)
    return int(hashlib.sha256(s.encode()).hexdigest()[:8], 16) / 0xFFFFFFFF
def hpm(*args):
    return h01(*args) * 2 - 1


# ---------------------------------------------------------------- anatomical 2-bone IK
def _ik_pair(root, target, l1, l2):
    rx, ry = root
    tx, ty = target
    dx, dy = tx - rx, ty - ry
    d = math.hypot(dx, dy)
    if d < 1e-4:
        ux, uy, d = 0.0, 1.0, 1.0
    else:
        ux, uy = dx / d, dy / d
    max_r = (l1 + l2) * 0.996
    min_r = abs(l1 - l2) + 1e-3
    d_eff = max(min_r, min(max_r, d))
    cos_a = max(-1.0, min(1.0, (l1 * l1 + d_eff * d_eff - l2 * l2) / (2.0 * l1 * d_eff)))
    a = math.acos(cos_a)
    px, py = uy, -ux
    c_a, s_a = math.cos(a), math.sin(a)
    j1 = (rx + l1 * (c_a * ux + s_a * px), ry + l1 * (c_a * uy + s_a * py))
    j2 = (rx + l1 * (c_a * ux - s_a * px), ry + l1 * (c_a * uy - s_a * py))
    end = (rx + ux * d_eff, ry + uy * d_eff) if d > max_r else (tx, ty)
    return j1, j2, end


def solve_ik(root, target, l1, l2, bend_dir=1.0):
    j1, j2, end = _ik_pair(root, target, l1, l2)
    return (j1 if bend_dir >= 0 else j2), end


def solve_knee_ik(hip, foot, l1, l2, facing=1, ground_y=None, min_clearance=26.0):
    """Pick the anatomically valid forward-bending knee; prevents knee-into-ground glitches."""
    j1, j2, end = _ik_pair(hip, foot, l1, l2)
    mid_x = 0.5 * (hip[0] + end[0])
    mid_y = 0.5 * (hip[1] + end[1])

    def score(j):
        fwd = (j[0] - mid_x) * facing
        up = (mid_y - j[1]) * 0.45
        floor_pen = -5000.0 if (ground_y is not None and j[1] > ground_y - min_clearance) else 0.0
        return fwd + up + floor_pen

    best = j1 if score(j1) >= score(j2) else j2
    if ground_y is not None and best[1] > ground_y - min_clearance:
        best = (best[0], ground_y - min_clearance)
    return best, end


def solve_elbow_ik(shoulder, hand, l1, l2, facing=1):
    """Pick the anatomically valid downward/backward-bending elbow."""
    j1, j2, end = _ik_pair(shoulder, hand, l1, l2)
    mid_x = 0.5 * (shoulder[0] + end[0])
    mid_y = 0.5 * (shoulder[1] + end[1])

    def score(j):
        down = (j[1] - mid_y)
        back = (mid_x - j[0]) * facing * 0.65
        return down + back

    return (j1 if score(j1) >= score(j2) else j2), end


# ---------------------------------------------------------------- camera
class Cam:
    def __init__(self, zoom=1.0, cx=W/2, cy=H/2):
        self.z, self.cx, self.cy = zoom, cx, cy

    @staticmethod
    def at(t, t0, t1, z0=1.0, z1=1.0, c0=(W/2, H/2), c1=None, ease=ease_io):
        u = ease(seg(t, t0, t1))
        c1 = c0 if c1 is None else c1
        return Cam(lerp(z0, z1, u), lerp(c0[0], c1[0], u), lerp(c0[1], c1[1], u))

    @staticmethod
    def beat(cam, t, beats, punch=0.075, ramp=0.16):
        k = sum(1 for b in beats if t >= b)
        z = cam.z + (punch if k % 2 == 1 else 0.0)
        for i, b in enumerate(beats):
            if b <= t < b + ramp:
                target = punch if (i + 1) % 2 == 1 else 0.0
                prev = punch if i % 2 == 1 else 0.0
                z = cam.z + lerp(prev, target, ease_out((t - b) / ramp))
                break
        return Cam(z, cam.cx, cam.cy)

    def p(self, x, y):
        return ((x - self.cx) * self.z + W / 2, (y - self.cy) * self.z + H / 2)

    def l(self, v):
        return v * self.z


# ---------------------------------------------------------------- stage & volumetric lighting
def build_lit_stage(panels, lamps, bg=(9, 8, 7), floor_col=(24, 20, 16)):
    base = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(base)
    for pan in panels:
        d.rectangle([0, pan["ground_y"], W, pan["y1"]], fill=floor_col)

    glow_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow_layer)
    for lp in lamps:
        lx, gy = lp["x"], lp["ground_y"]
        st = lp.get("strength", 1.0)
        rx, ry = lp.get("pool_rx", 250), lp.get("pool_ry", 48)
        gd.ellipse([lx - rx, gy - ry * 0.4, lx + rx, gy + ry],
                   fill=(110, 86, 52, int(95 * st)))
        gd.ellipse([lx - rx * 0.55, gy - ry * 0.2, lx + rx * 0.55, gy + ry * 0.55],
                   fill=(165, 132, 84, int(90 * st)))
    glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(34))
    base = Image.alpha_composite(base.convert("RGBA"), glow_layer)

    cone_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for lp in lamps:
        lx, ly, gy = lp["x"], lp["y"], lp["ground_y"]
        spread = lp.get("spread", 260)
        st = lp.get("strength", 1.0)
        top_w = lp.get("top_w", 18)
        single = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(single)
        bot_y = min(H - 1, int(gy + 34))
        sd.polygon([(lx - top_w, ly), (lx + top_w, ly),
                    (lx + spread, bot_y), (lx - spread, bot_y)],
                   fill=(226, 186, 122, int(115 * st)))
        single = single.filter(ImageFilter.GaussianBlur(24))
        arr = np.array(single, dtype=np.float32)
        ys = np.arange(H, dtype=np.float32)[:, None]
        span = max(1.0, float(bot_y - ly))
        vgrad = np.clip(1.0 - 0.72 * ((ys - ly) / span), 0.15, 1.0)
        vgrad[ys < ly] = 0.0
        vgrad[ys > bot_y + 20] = 0.0
        arr[:, :, 3] *= vgrad
        cone_layer = Image.alpha_composite(cone_layer, Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)))

    out = Image.alpha_composite(base, cone_layer).convert("RGB")
    od = ImageDraw.Draw(out)
    for pan in panels:
        gy = pan["ground_y"]
        od.line([(0, gy), (W, gy)], fill=(68, 58, 45), width=3)
        od.line([(0, gy + 3), (W, gy + 3)], fill=(40, 34, 28), width=2)
    for lp in lamps:
        lx, ly = lp["x"], lp["y"]
        panel_top = lp.get("panel_top", 0)
        if ly > panel_top + 6:
            od.line([(lx, panel_top), (lx, ly - 10)], fill=(48, 45, 42), width=3)
        od.ellipse([lx - 13, ly - 8, lx + 13, ly + 8], fill=(252, 232, 185))
        od.polygon([(lx - 10, ly - 12), (lx + 10, ly - 12), (lx + 22, ly + 1), (lx - 22, ly + 1)],
                   fill=(34, 32, 30), outline=(85, 78, 70))
    return out


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, cam=None, paper=True):
        self.img = Image.new("RGB", (W, H), PAPER)
        self.d = ImageDraw.Draw(self.img)
        self.cam = cam or Cam()
        self.paper = paper
        if paper:
            self._paper()

    def _paper(self):
        d = self.d
        for y in range(0, H, 64):
            for x in range(0, W, 64):
                d.rectangle([x, y, x + 63, y + 63], outline=(240, 234, 222), width=1)
        d.rectangle([0, 0, W - 1, H - 1], outline=(232, 226, 213), width=2)

    def set_base(self, rgb_img):
        self.img.paste(rgb_img, (0, 0))
        self.d = ImageDraw.Draw(self.img)

    # ------------------------------------------------------------------ 2.5D / 3D Depth & Texture Helpers
    def sky_gradient(self, top_col, bot_col, mid_col=None, y0=0, y1=H, horizon_y=None):
        """Multi-stop smooth sky gradient rendered into [y0..y1] via NumPy."""
        iy0, iy1 = max(0, int(round(y0))), min(H, int(round(y1)))
        hh = iy1 - iy0
        if hh <= 0:
            return
        t = np.linspace(0.0, 1.0, hh, dtype=np.float32)[:, None, None]
        c0 = np.array(top_col, dtype=np.float32)
        c2 = np.array(bot_col, dtype=np.float32)
        if mid_col is not None:
            c1 = np.array(mid_col, dtype=np.float32)
            split = 0.55 if horizon_y is None else clamp((horizon_y - iy0) / max(1.0, float(hh)), 0.15, 0.85)
            u_low = np.clip(t / split, 0.0, 1.0)
            u_high = np.clip((t - split) / max(1e-4, 1.0 - split), 0.0, 1.0)
            col = np.where(t <= split, c0 + (c1 - c0) * u_low, c1 + (c2 - c1) * u_high)
        else:
            col = c0 + (c2 - c0) * t
        band = np.repeat(np.clip(col, 0, 255).astype(np.uint8), W, axis=1)
        self.img.paste(Image.fromarray(band, mode="RGB"), (0, iy0))
        self.d = ImageDraw.Draw(self.img)

    def radial_halo(self, cx, cy, r=180.0, color=(255, 206, 118), core_r=38.0, core_color=(255, 244, 212),
                    intensity=0.55, y_min=0, y_max=H):
        """Soft blurred atmospheric sun or practical light halo clipped cleanly to panel [y_min..y_max]."""
        p = self.cam.p(cx, cy)
        rr = max(12, int(round(self.cam.l(r))))
        cr = max(4, int(round(self.cam.l(core_r))))
        iy0, iy1 = max(0, int(round(y_min))), min(H, int(round(y_max)))
        if iy1 <= iy0:
            return
        lay = Image.new("RGBA", (W, iy1 - iy0), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        py_loc = p[1] - iy0
        a_out = int(255 * clamp(intensity * 0.55))
        a_mid = int(255 * clamp(intensity * 0.78))
        ld.ellipse([p[0] - rr, py_loc - rr, p[0] + rr, py_loc + rr], fill=color + (a_out,))
        ld.ellipse([p[0] - rr * 0.52, py_loc - rr * 0.52, p[0] + rr * 0.52, py_loc + rr * 0.52], fill=color + (a_mid,))
        lay = lay.filter(ImageFilter.GaussianBlur(max(6, rr // 4)))
        ld2 = ImageDraw.Draw(lay)
        ld2.ellipse([p[0] - cr, py_loc - cr, p[0] + cr, py_loc + cr], fill=core_color + (255,))
        patch = Image.alpha_composite(self.img.crop((0, iy0, W, iy1)).convert("RGBA"), lay).convert("RGB")
        self.img.paste(patch, (0, iy0))
        self.d = ImageDraw.Draw(self.img)

    def horizon_haze(self, y_center, height=160.0, color=(248, 202, 138), alpha=90, y_min=0, y_max=H):
        """Atmospheric mist band separating distant silhouettes from the midground/action plane."""
        iy0, iy1 = max(0, int(round(y_min))), min(H, int(round(y_max)))
        hh = iy1 - iy0
        if hh <= 0:
            return
        cy = self.cam.p(0, y_center)[1] - iy0
        h_s = max(12.0, self.cam.l(height))
        ys = np.arange(hh, dtype=np.float32)[:, None]
        dist = np.abs(ys - cy) / (h_s * 0.5)
        a_arr = np.clip((1.0 - dist ** 1.6), 0.0, 1.0) * float(alpha)
        rgba = np.zeros((hh, W, 4), dtype=np.uint8)
        rgba[:, :, 0] = color[0]
        rgba[:, :, 1] = color[1]
        rgba[:, :, 2] = color[2]
        rgba[:, :, 3] = np.clip(a_arr, 0, 255).astype(np.uint8)
        patch = Image.alpha_composite(self.img.crop((0, iy0, W, iy1)).convert("RGBA"),
                                      Image.fromarray(rgba, mode="RGBA")).convert("RGB")
        self.img.paste(patch, (0, iy0))
        self.d = ImageDraw.Draw(self.img)

    def parallax_silhouette(self, pts, fill=(58, 34, 22), alpha=225, y_min=0, y_max=H):
        """Distant mountain/mesa/city silhouette clipped cleanly inside [y_min..y_max]."""
        iy0, iy1 = max(0, int(round(y_min))), min(H, int(round(y_max)))
        if iy1 <= iy0 or len(pts) < 3:
            return
        lay = Image.new("RGBA", (W, iy1 - iy0), (0, 0, 0, 0))
        P = [(self.cam.p(x, y)[0], self.cam.p(x, y)[1] - iy0) for (x, y) in pts]
        ImageDraw.Draw(lay).polygon(P, fill=fill + (int(clamp(alpha, 0, 255)),))
        patch = Image.alpha_composite(self.img.crop((0, iy0, W, iy1)).convert("RGBA"), lay).convert("RGB")
        self.img.paste(patch, (0, iy0))
        self.d = ImageDraw.Draw(self.img)

    def brushed_ground(self, y0, y1, top_col=(118, 68, 34), bot_col=(58, 32, 16),
                       scroll_x=0.0, seed=0, stroke_alpha=46):
        """Brushed painterly ground gradient with scrolling directional earth strokes (no giant dots)."""
        iy0, iy1 = max(0, int(round(y0))), min(H, int(round(y1)))
        hh = iy1 - iy0
        if hh <= 0:
            return
        t = np.linspace(0.0, 1.0, hh, dtype=np.float32)[:, None, None]
        c0, c1 = np.array(top_col, dtype=np.float32), np.array(bot_col, dtype=np.float32)
        band = np.repeat(np.clip(c0 + (c1 - c0) * (t ** 0.85), 0, 255).astype(np.uint8), W, axis=1)
        lay = Image.fromarray(band, mode="RGB").convert("RGBA")
        sd = ImageDraw.Draw(lay)
        for k in range(28):
            span = 1280.0
            sx = ((h01("bgx", seed, k) * span - scroll_x * lerp(0.82, 1.08, (k % 5) / 4.0)) % span) - 100.0
            sy = (0.08 + 0.84 * h01("bgy", seed, k)) * hh
            slen = 65.0 + 135.0 * h01("bgl", seed, k)
            sw = max(2, int(round(3.0 + 5.0 * h01("bgw", seed, k))))
            scol = (min(255, top_col[0] + 24), min(255, top_col[1] + 18), min(255, top_col[2] + 10), stroke_alpha)
            if k % 2 == 1:
                scol = (max(0, bot_col[0] - 10), max(0, bot_col[1] - 8), max(0, bot_col[2] - 6), stroke_alpha + 12)
            sd.line([(sx, sy), (sx + slen, sy + hpm("bgt", seed, k) * 3.0)], fill=scol, width=sw)
        sd.line([(0, 1), (W, 1)], fill=(min(255, top_col[0] + 38), min(255, top_col[1] + 28), min(255, top_col[2] + 18), 190), width=3)
        self.img.paste(lay.convert("RGB"), (0, iy0))
        self.d = ImageDraw.Draw(self.img)

    def micro_gravel(self, y0, y1, scroll_x=0.0, count=48, max_r=5.2, seed=0,
                     colors=((154, 102, 56), (92, 52, 26), (48, 28, 16)), x_span=1240.0):
        """Subtle micro-pebbles (strictly <= 12px diameter) synced to ground scroll_x."""
        span_y = max(4.0, float(y1 - y0))
        for k in range(count):
            gx = ((h01("mgx", seed, k) * x_span - scroll_x) % x_span) - 80.0
            gy = y0 + 6.0 + h01("mgy", seed, k) * (span_y - 12.0)
            gr = min(max_r, 1.6 + (max_r - 1.6) * h01("mgr", seed, k))
            col = colors[k % len(colors)]
            p = self.cam.p(gx, gy)
            rr = max(1.2, self.cam.l(gr))
            self.d.ellipse([p[0] - rr, p[1] - rr * 0.65, p[0] + rr, p[1] + rr * 0.65], fill=col)

    def long_shadow(self, cx, gy, length=130.0, height=16.0, dir_x=-1.0, alpha=120, blur=4):
        """Directional cast ground shadow angled away from the key light."""
        p0 = self.cam.p(cx, gy)
        p1 = self.cam.p(cx + dir_x * length, gy + 4.0)
        x_min = min(p0[0], p1[0]) - 18
        x_max = max(p0[0], p1[0]) + 18
        hh = max(10, int(round(self.cam.l(height))))
        ww = max(16, int(round(x_max - x_min)))
        lay = Image.new("RGBA", (ww, hh + 12), (0, 0, 0, 0))
        ImageDraw.Draw(lay).ellipse([4, 4, ww - 4, hh + 4], fill=(8, 6, 5, int(clamp(alpha, 0, 255))))
        if blur > 0:
            lay = lay.filter(ImageFilter.GaussianBlur(blur))
        self.img.paste(lay, (int(round(x_min)), int(round(p0[1] - hh * 0.35))), lay)
        self.d = ImageDraw.Draw(self.img)

    def foreground_vignette(self, y0=0, y1=H, edge_alpha=88, corner_rocks=True,
                            rock_col=(18, 12, 10), seed=0):
        """Dark foreground corner silhouettes + subtle perimeter framing vignette for 2.5D depth."""
        iy0, iy1 = max(0, int(round(y0))), min(H, int(round(y1)))
        hh = iy1 - iy0
        if hh <= 0:
            return
        lay = Image.new("RGBA", (W, hh), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        if corner_rocks:
            ld.polygon([(0, hh), (0, hh - 74), (62, hh - 56), (118, hh - 28), (168, hh)], fill=rock_col + (245,))
            ld.polygon([(W, hh), (W, hh - 82), (W - 72, hh - 62), (W - 134, hh - 24), (W - 185, hh)], fill=rock_col + (245,))
            ld.polygon([(0, hh), (38, hh - 34), (92, hh - 16), (122, hh)], fill=(rock_col[0]+14, rock_col[1]+10, rock_col[2]+8, 220))
        if edge_alpha > 0:
            ld.rectangle([0, 0, W, 18], fill=(6, 4, 4, int(edge_alpha * 0.65)))
            ld.rectangle([0, hh - 22, W, hh], fill=(6, 4, 4, int(edge_alpha * 0.85)))
            ld.rectangle([0, 0, 18, hh], fill=(6, 4, 4, int(edge_alpha * 0.70)))
            ld.rectangle([W - 18, 0, W, hh], fill=(6, 4, 4, int(edge_alpha * 0.70)))
        patch = Image.alpha_composite(self.img.crop((0, iy0, W, iy1)).convert("RGBA"), lay).convert("RGB")
        self.img.paste(patch, (0, iy0))
        self.d = ImageDraw.Draw(self.img)

    def faceted_rock_pile(self, cx, gy, width=210.0, height=112.0, base_col=(226, 178, 42),
                          t=0.0, seed=0, tag="", sparkles=True):
        """Multi-polygon faceted shaded gold/mineral mound with planar highlights & glints."""
        c_lit = (min(255, base_col[0] + 28), min(255, base_col[1] + 54), min(255, base_col[2] + 92))
        c_mid = base_col
        c_shd = (max(0, int(base_col[0] * 0.62)), max(0, int(base_col[1] * 0.56)), max(0, int(base_col[2] * 0.44)))
        c_edge = (24, 18, 14)
        base_pts = [
            (cx - width * 0.50, gy),
            (cx - width * 0.42, gy - height * 0.54),
            (cx - width * 0.16, gy - height * 0.92),
            (cx + width * 0.18, gy - height * 0.88),
            (cx + width * 0.44, gy - height * 0.48),
            (cx + width * 0.50, gy),
        ]
        self.poly(base_pts, fill=c_shd, outline=c_edge, width=4.5)
        facets = [
            ([(cx - width*0.40, gy - height*0.50), (cx - width*0.16, gy - height*0.90),
              (cx - width*0.02, gy - height*0.45), (cx - width*0.32, gy - height*0.12)], c_lit),
            ([(cx - width*0.16, gy - height*0.90), (cx + width*0.18, gy - height*0.86),
              (cx + width*0.06, gy - height*0.44), (cx - width*0.02, gy - height*0.45)], c_lit),
            ([(cx + width*0.18, gy - height*0.86), (cx + width*0.42, gy - height*0.46),
              (cx + width*0.26, gy - height*0.14), (cx + width*0.06, gy - height*0.44)], c_mid),
            ([(cx - width*0.28, gy - height*0.18), (cx - width*0.02, gy - height*0.46),
              (cx + width*0.22, gy - height*0.16), (cx, gy - 4)], c_mid),
        ]
        for pts, fcol in facets:
            self.poly(pts, fill=fcol, outline=(max(0, c_shd[0]-30), max(0, c_shd[1]-25), max(0, c_shd[2]-18)), width=2.5)
        # Individual faceted nuggets along top ridge
        for k in range(6):
            nx = cx + (-0.30 + 0.12 * k) * width + hpm("nx", seed, k) * 6.0
            ny = gy - height * (0.34 + 0.44 * math.sin((k + 0.5) / 6.0 * math.pi))
            nr = 15.0 + 6.0 * h01("nr", seed, k)
            npts = [(nx - nr, ny + nr*0.35), (nx - nr*0.35, ny - nr*0.75), (nx + nr*0.55, ny - nr*0.55),
                    (nx + nr, ny + nr*0.25), (nx + nr*0.2, ny + nr*0.7)]
            self.poly(npts, fill=c_lit if k % 2 == 0 else c_mid, outline=c_edge, width=2.5)
        if sparkles:
            for k in range(3):
                ph = (t * 2.2 + k * 0.34 + h01("sp", seed, k)) % 1.0
                if ph < 0.65:
                    gl = math.sin(ph / 0.65 * math.pi)
                    sx = cx + (-0.24 + 0.24 * k) * width
                    sy = gy - height * (0.48 + 0.30 * ((k + 1) % 2))
                    sr = 12.0 * gl
                    self.line([(sx - sr, sy), (sx + sr, sy)], w=3.2, color=(255, 252, 224), jitter=0)
                    self.line([(sx, sy - sr), (sx, sy + sr)], w=3.2, color=(255, 252, 224), jitter=0)
        if tag and hasattr(self, "log_box"):
            self.log_box("prop", tag, cx - width * 0.5, gy - height, width, height)

    def rolling_wheel(self, cx, cy, r=30.0, rot_deg=0.0, rim_col=(62, 38, 22),
                      wood_col=(146, 98, 56), tag="", motion="roll"):
        """Asymmetric wooden cart wheel (bold grain plank + off-center iron bolt + notch) so 90-deg turns read clearly."""
        rr = int(round(self.cam.l(r)))
        if rr < 8:
            return
        sz = rr * 2 + 12
        c0 = sz / 2.0
        tex = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
        td = ImageDraw.Draw(tex)
        # Outer dark tire + inner wood body
        td.ellipse([c0 - rr, c0 - rr, c0 + rr, c0 + rr], fill=rim_col, outline=(22, 16, 12), width=3)
        ir = max(4, rr - max(4, int(rr * 0.22)))
        td.ellipse([c0 - ir, c0 - ir, c0 + ir, c0 + ir], fill=wood_col)
        # Asymmetric dark wood plank wedge on ONE quadrant + bright wood streak adjacent (breaks 90/180 symmetry!)
        td.pieslice([c0 - ir, c0 - ir, c0 + ir, c0 + ir], start=200, end=310, fill=(92, 58, 30))
        td.pieslice([c0 - ir, c0 - ir, c0 + ir, c0 + ir], start=320, end=35, fill=(198, 146, 86))
        # Asymmetric spoke bars (3 spokes at uneven angles, not 4 at 90 deg!)
        for ang_d in (18, 142, 268):
            a = math.radians(ang_d)
            td.line([(c0, c0), (c0 + math.cos(a) * ir, c0 + math.sin(a) * ir)],
                    fill=(68, 42, 24), width=max(3, int(rr * 0.16)))
        # Off-center bright iron bolt + rim notch
        ba = math.radians(245)
        bx, by = c0 + math.cos(ba) * (ir * 0.62), c0 + math.sin(ba) * (ir * 0.62)
        br = max(3, int(rr * 0.16))
        td.ellipse([bx - br, by - br, bx + br, by + br], fill=(235, 224, 206), outline=(24, 18, 14), width=2)
        # Center iron hub
        hr = max(4, int(rr * 0.24))
        td.ellipse([c0 - hr, c0 - hr, c0 + hr, c0 + hr], fill=(82, 74, 68), outline=(22, 18, 14), width=2)
        if abs(rot_deg) > 0.2:
            tex = tex.rotate(-rot_deg, resample=Image.Resampling.BICUBIC)
        pc = self.cam.p(cx, cy)
        self.img.paste(tex, (int(round(pc[0] - c0)), int(round(pc[1] - c0))), tex)
        self.d = ImageDraw.Draw(self.img)
        if tag and hasattr(self, "log_prop_state"):
            self.log_prop_state(tag, {
                "cx": round(cx, 1), "cy": round(cy, 1),
                "size": round(r * 2.0, 1), "round_u": 1.0,
                "rot_deg": round(rot_deg, 1), "motion": motion,
            })


    # -- primitives (world coords in, camera applied) -------------------
    def line(self, pts, w=7, color=INK, jitter=1.1, seed=0, cap=True):
        P = [self.cam.p(*q) for q in pts]
        ww = max(1, int(round(self.cam.l(w))))
        out = []
        for i, (x, y) in enumerate(P):
            if jitter and i not in (0, len(P) - 1):
                x += hpm("jx", seed, i) * jitter
                y += hpm("jy", seed, i) * jitter
            out.append((x, y))
        if len(out) > 1:
            self.d.line(out, fill=color, width=ww, joint="curve")
        if cap and out:
            r = ww / 2
            for (x, y) in (out[0], out[-1]):
                self.d.ellipse([x - r, y - r, x + r, y + r], fill=color)
        return out

    def rect(self, x, y, w, h, fill=None, outline=INK, width=6, r=14, jitter=1.0, seed=0, role="rect", tag=""):
        p0 = self.cam.p(x, y)
        p1 = self.cam.p(x + w, y + h)
        box = [p0[0], p0[1], p1[0], p1[1]]
        rr = self.cam.l(r)
        ww = max(1, int(round(self.cam.l(width))))
        if fill:
            self.d.rounded_rectangle(box, radius=rr, fill=fill)
        if outline and ww > 0:
            self.d.rounded_rectangle(box, radius=rr, outline=outline, width=ww)
        return box

    def circle(self, x, y, r, fill=None, outline=INK, width=6):
        p = self.cam.p(x, y)
        rr = self.cam.l(r)
        ww = max(1, int(round(self.cam.l(width))))
        bb = [p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr]
        if fill:
            self.d.ellipse(bb, fill=fill)
        if outline and ww > 0:
            self.d.ellipse(bb, outline=outline, width=ww)
        return p

    def poly(self, pts, fill, outline=None, width=5):
        P = [self.cam.p(*q) for q in pts]
        self.d.polygon(P, fill=fill)
        if outline:
            self.d.line(P + [P[0]], fill=outline, width=max(1, int(self.cam.l(width))), joint="curve")

    def arrow(self, x0, y0, x1, y1, w=8, color=INK, head=26, curve=0.0, seed=3):
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        dx, dy = x1 - x0, y1 - y0
        nx, ny = -dy, dx
        L = math.hypot(dx, dy) or 1
        mx += nx / L * curve
        my += ny / L * curve
        S = []
        for i in range(13):
            u = i / 12
            bx = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * mx + u * u * x1
            by = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * my + u * u * y1
            S.append((bx, by))
        self.line(S, w=w, color=color, seed=seed)
        a = math.atan2(S[-1][1] - S[-2][1], S[-1][0] - S[-2][0])
        for s in (+1, -1):
            self.line([(x1, y1), (x1 - head * math.cos(a - 0.5 * s), y1 - head * math.sin(a - 0.5 * s))],
                      w=w, color=color, jitter=0, seed=seed + 1)

    def text(self, x, y, s, size=64, color=INK, anchor="mm", font=F_AR, maxw=None, cam=True, tag=""):
        use_rtl = HAS_RAQM and has_arabic(s)
        kw = dict(direction="rtl", language="ar") if use_rtl else {}
        if maxw:
            lim = self.cam.l(maxw) if cam else maxw
            while size > 18:
                f = _font(font, self.cam.l(size) if cam else size)
                if self.d.textlength(s, font=f, **kw) <= lim:
                    break
                size -= 2
        px = self.cam.l(size) if cam else size
        f = _font(font, px)
        p = self.cam.p(x, y) if cam else (x, y)
        self.d.text(p, _shape_ar(s), font=f, fill=color, anchor=anchor, **kw)
        return p

    def textw(self, s, size, font=F_AR):
        f = _font(font, self.cam.l(size))
        kw = dict(direction="rtl", language="ar") if (HAS_RAQM and has_arabic(s)) else {}
        return self.d.textlength(_shape_ar(s), font=f, **kw) / self.cam.z

    def plate(self, x, y, w, h, color=INK, r=26, alpha=235, tag=""):
        p0 = self.cam.p(x, y)
        p1 = self.cam.p(x + w, y + h)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle(
            [p0[0], p0[1], p1[0], p1[1]], radius=self.cam.l(r), fill=color + (alpha,)
        )
        self.img.paste(Image.alpha_composite(self.img.convert("RGBA"), lay).convert("RGB"), (0, 0))
        self.d = ImageDraw.Draw(self.img)

    # -- 3D shaded capsule primitives ---------------------------------
    def _cap_poly(self, pa, pb, rad, fill):
        dx, dy = pb[0] - pa[0], pb[1] - pa[1]
        L = math.hypot(dx, dy)
        if L > 0.5:
            nx, ny = -dy / L * rad, dx / L * rad
            self.d.polygon([(pa[0] + nx, pa[1] + ny), (pb[0] + nx, pb[1] + ny),
                            (pb[0] - nx, pb[1] - ny), (pa[0] - nx, pa[1] - ny)], fill=fill)
        self.d.ellipse([pa[0] - rad, pa[1] - rad, pa[0] + rad, pa[1] + rad], fill=fill)
        self.d.ellipse([pb[0] - rad, pb[1] - rad, pb[0] + rad, pb[1] + rad], fill=fill)

    def capsule(self, a, b, radius, tone="front", outline_w=3.2, light=(-0.25, -0.95),
                body_col=None, rim_col=None):
        pa, pb = self.cam.p(*a), self.cam.p(*b)
        r = max(2.0, self.cam.l(radius))
        ow = max(1.5, self.cam.l(outline_w))
        if body_col is not None:
            scale = 0.74 if tone == "back" else 1.0
            c_out = (14, 14, 16)
            c_base = tuple(max(12, int(v * 0.72 * scale)) for v in body_col)
            c_mid = tuple(max(18, int(v * 0.92 * scale)) for v in body_col)
            c_hi = tuple(min(252, int(v * 1.05)) for v in body_col) if tone != "back" else c_mid
        elif tone == "back":
            c_out, c_base, c_mid, c_hi = (16, 16, 18), (126, 122, 116), (170, 166, 158), (204, 200, 192)
        else:
            c_out, c_base, c_mid, c_hi = (14, 14, 16), (166, 162, 154), (218, 214, 208), (246, 243, 238)
        lx, ly = light
        self._cap_poly(pa, pb, r + ow, c_out)
        if rim_col is not None and tone == "front":
            rx, ry = lx * r * 0.25, ly * r * 0.25
            self._cap_poly((pa[0]+rx, pa[1]+ry), (pb[0]+rx, pb[1]+ry), r + ow * 0.45, rim_col)
        self._cap_poly(pa, pb, r, c_base)
        sx, sy = lx * r * 0.16, ly * r * 0.16
        self._cap_poly((pa[0]+sx, pa[1]+sy), (pb[0]+sx, pb[1]+sy), r * 0.78, c_mid)
        hx, hy = lx * r * 0.28, ly * r * 0.28
        self._cap_poly((pa[0]+hx, pa[1]+hy), (pb[0]+hx, pb[1]+hy), r * 0.38, c_hi)

    def shoe(self, ankle, facing=1, radius=13.0, length=26.0, tilt=0.0, tone="front", body_col=None):
        ax, ay = ankle
        ct, st = math.cos(tilt), math.sin(tilt)
        heel = (ax - facing * length * 0.22 * ct, ay - length * 0.22 * st - radius * 0.12)
        toe = (ax + facing * length * 0.76 * ct, ay + length * 0.76 * st - radius * 0.12)
        self.capsule(heel, toe, radius, tone=tone, outline_w=3.0, light=(0.0, -1.0), body_col=body_col)

    def shadow_oval(self, cx, gy, rx, ry=10, alpha=140):
        p = self.cam.p(cx, gy)
        rrx = max(4, int(round(self.cam.l(rx))))
        rry = max(2, int(round(self.cam.l(ry))))
        lay = Image.new("RGBA", (rrx * 2 + 8, rry * 2 + 8), (0, 0, 0, 0))
        ImageDraw.Draw(lay).ellipse([4, 4, rrx * 2 + 4, rry * 2 + 4], fill=(4, 4, 5, alpha))
        lay = lay.filter(ImageFilter.GaussianBlur(4))
        self.img.paste(lay, (int(round(p[0] - rrx - 4)), int(round(p[1] - rry - 4))), lay)

    def character_25d(self, hip, shoulder, head, footF, footB, handF, handB,
                      h=310, facing=1, facing_mode="side", ground_y=None,
                      footF_tilt=0.0, footB_tilt=0.0, body_col=(244, 240, 234),
                      accent_col=None, rim_col=None, light_dir=(-0.4, -0.9),
                      actor_id=None, mode="stand", contact_pin=None, allow_kneel=False,
                      style="stick_outlined"):
        """2.5D/3D faceless character supporting explicit facing_mode: side, 3/4, front, back."""
        THIGH, SHIN = 0.235 * h, 0.225 * h
        UPPER, FORE = 0.185 * h, 0.175 * h
        HEAD_R = 0.095 * h if style == "stick_outlined" else 0.088 * h
        if style == "stick_outlined":
            r_tor, r_th, r_sh, r_up, r_fo = 0.032*h, 0.025*h, 0.022*h, 0.022*h, 0.020*h
        else:
            r_tor, r_th, r_sh, r_up, r_fo = 0.050*h, 0.035*h, 0.029*h, 0.027*h, 0.024*h

        # Shoulder spread adapts strictly to facing_mode so side vs 3/4 vs front vs back reads cleanly
        if facing_mode in ("front", "back"):
            sh_span = HEAD_R * 1.05
            shF = (shoulder[0] + sh_span * facing, shoulder[1])
            shB = (shoulder[0] - sh_span * facing, shoulder[1])
            hipF = (hip[0] + sh_span * 0.55 * facing, hip[1])
            hipB = (hip[0] - sh_span * 0.55 * facing, hip[1])
        elif facing_mode == "3/4":
            sh_span = HEAD_R * 0.55
            shF = (shoulder[0] + sh_span * 0.4 * facing, shoulder[1])
            shB = (shoulder[0] - sh_span * 0.8 * facing, shoulder[1])
            hipF = (hip[0] + sh_span * 0.25 * facing, hip[1])
            hipB = (hip[0] - sh_span * 0.45 * facing, hip[1])
        else:
            shF, shB = shoulder, shoulder
            hipF, hipB = hip, hip

        kneeB, endFB = solve_knee_ik(hipB, footB, THIGH, SHIN, facing=facing, ground_y=ground_y)
        kneeF, endFF = solve_knee_ik(hipF, footF, THIGH, SHIN, facing=facing, ground_y=ground_y)
        elB, endHB = solve_elbow_ik(shB, handB, UPPER, FORE, facing=facing)
        elF, endHF = solve_elbow_ik(shF, handF, UPPER, FORE, facing=facing)

        def draw_head(front=True):
            ph = self.cam.p(*head)
            R = self.cam.l(HEAD_R)
            ow = max(2.2, self.cam.l(3.6))
            self.d.ellipse([ph[0]-R-ow, ph[1]-R-ow, ph[0]+R+ow, ph[1]+R+ow], fill=(14, 14, 16))
            if rim_col is not None:
                rx, ry = light_dir[0] * R * 0.14, light_dir[1] * R * 0.14
                self.d.ellipse([ph[0]+rx-R-ow*0.5, ph[1]+ry-R-ow*0.5, ph[0]+rx+R+ow*0.5, ph[1]+ry+R+ow*0.5], fill=rim_col)
            c_base = tuple(max(12, int(v * (0.72 if not front else 0.86))) for v in body_col)
            self.d.ellipse([ph[0]-R, ph[1]-R, ph[0]+R, ph[1]+R], fill=c_base)
            if front:
                sx, sy = light_dir[0] * R * 0.14, light_dir[1] * R * 0.16
                self.d.ellipse([ph[0]+sx-R*0.84, ph[1]+sy-R*0.84, ph[0]+sx+R*0.84, ph[1]+sy+R*0.84], fill=body_col)

        def draw_limb(p0, p1, p2, r1, r2, tone, is_leg=False, tilt=0.0):
            self.capsule(p0, p1, r1, tone=tone, light=light_dir, body_col=body_col, rim_col=rim_col)
            self.capsule(p1, p2, r2, tone=tone, light=light_dir, body_col=body_col, rim_col=rim_col)
            if is_leg and style != "stick_outlined":
                self.shoe(p2, facing=facing, radius=0.029*h, length=0.068*h, tilt=tilt, tone=tone, body_col=body_col)

        if facing_mode == "back":
            # Facing away: arms reach forward/away -> occluded behind torso & head
            draw_limb(shB, elB, endHB, r_up, r_fo, "back")
            draw_limb(shF, elF, endHF, r_up, r_fo, "back")
            draw_limb(hipB, kneeB, endFB, r_th, r_sh, "back", is_leg=True, tilt=footB_tilt)
            draw_limb(hipF, kneeF, endFF, r_th, r_sh, "front", is_leg=True, tilt=footF_tilt)
            self.capsule(hip, shoulder, r_tor, tone="front", light=light_dir, body_col=body_col, rim_col=rim_col)
            if accent_col is not None:
                self.line([lerp_pt(hip, shoulder, 0.25), lerp_pt(hip, shoulder, 0.78)], w=4.5, color=accent_col, jitter=0)
            draw_head(front=False)
        else:
            # Side / 3/4 / Front occlusion order: back leg -> back arm -> torso -> head -> front leg -> front arm
            draw_limb(hipB, kneeB, endFB, r_th, r_sh, "back", is_leg=True, tilt=footB_tilt)
            draw_limb(shB, elB, endHB, r_up, r_fo, "back")
            self.capsule(hip, shoulder, r_tor, tone="front", light=light_dir, body_col=body_col, rim_col=rim_col)
            if accent_col is not None:
                # Shoulder/tie stripe distinguishes boss/leader clearly
                self.line([lerp_pt(hip, shoulder, 0.35), lerp_pt(hip, shoulder, 0.85)], w=4.5, color=accent_col, jitter=0)
            neck_top = lerp_pt(shoulder, head, 0.55)
            self.capsule(shoulder, neck_top, r_fo * 0.90, tone="front", light=light_dir, body_col=body_col)
            draw_head(front=True)
            draw_limb(hipF, kneeF, endFF, r_th, r_sh, "front", is_leg=True, tilt=footF_tilt)
            draw_limb(shF, elF, endHF, r_up, r_fo, "front")

        if actor_id and ground_y is not None and hasattr(self, "log_kinematics"):
            self.log_kinematics(actor_id, {
                "ground_y": ground_y,
                "mode": mode,
                "allow_kneel": bool(allow_kneel),
                "facing_mode": facing_mode,
                "max_leg": THIGH + SHIN,
                "hip": [round(hip[0], 1), round(hip[1], 1)],
                "shoulder": [round(shoulder[0], 1), round(shoulder[1], 1)],
                "head": [round(head[0], 1), round(head[1], 1)],
                "kneeF": [round(kneeF[0], 1), round(kneeF[1], 1)],
                "kneeB": [round(kneeB[0], 1), round(kneeB[1], 1)],
                "footF": [round(endFF[0], 1), round(endFF[1], 1)],
                "footB": [round(endFB[0], 1), round(endFB[1], 1)],
                "handF": [round(endHF[0], 1), round(endHF[1], 1)],
                "handB": [round(endHB[0], 1), round(endHB[1], 1)],
                "contact_pin": [round(contact_pin[0], 1), round(contact_pin[1], 1)] if contact_pin else None,
            })

    def mannequin(self, hip, shoulder, head, footF, footB, handF, handB,
                  h=375, facing=1, ground_y=None, footF_tilt=0.0, footB_tilt=0.0,
                  marker_to=None, actor_id=None, mode="stand", contact_pin=None):
        """3D shaded faceless capsule mannequin with anti-kneel anatomical IK + telemetry."""
        THIGH, SHIN = 0.235 * h, 0.225 * h
        UPPER, FORE = 0.185 * h, 0.175 * h
        HEAD_R = 0.088 * h
        r_tor, r_th, r_sh, r_up, r_fo = 0.050 * h, 0.035 * h, 0.029 * h, 0.027 * h, 0.024 * h
        lvec = (0.28 * facing, -0.92)

        kneeB, endFB = solve_knee_ik(hip, footB, THIGH, SHIN, facing=facing, ground_y=ground_y)
        kneeF, endFF = solve_knee_ik(hip, footF, THIGH, SHIN, facing=facing, ground_y=ground_y)
        elB, endHB = solve_elbow_ik(shoulder, handB, UPPER, FORE, facing=facing)
        elF, endHF = solve_elbow_ik(shoulder, handF, UPPER, FORE, facing=facing)

        self.capsule(hip, kneeB, r_th, tone="back", light=lvec)
        self.capsule(kneeB, endFB, r_sh, tone="back", light=lvec)
        self.shoe(endFB, facing=facing, radius=0.029 * h, length=0.068 * h, tilt=footB_tilt, tone="back")

        self.capsule(shoulder, elB, r_up, tone="back", light=lvec)
        self.capsule(elB, endHB, r_fo, tone="back", light=lvec)
        self.capsule(endHB, endHB, r_fo * 1.15, tone="back", light=lvec)

        self.capsule(hip, shoulder, r_tor, tone="front", light=lvec)
        neck_top = (lerp(shoulder[0], head[0], 0.55), lerp(shoulder[1], head[1], 0.55))
        self.capsule(shoulder, neck_top, r_fo * 0.95, tone="front", light=lvec)

        ph = self.cam.p(*head)
        R = self.cam.l(HEAD_R)
        ow = max(2.0, self.cam.l(3.4))
        self.d.ellipse([ph[0] - R - ow, ph[1] - R - ow, ph[0] + R + ow, ph[1] + R + ow], fill=(14, 14, 16))
        self.d.ellipse([ph[0] - R, ph[1] - R, ph[0] + R, ph[1] + R], fill=(164, 160, 152))
        sx, sy = 0.14 * facing * R, -0.18 * R
        self.d.ellipse([ph[0] + sx - R * 0.80, ph[1] + sy - R * 0.80,
                        ph[0] + sx + R * 0.80, ph[1] + sy + R * 0.80], fill=(220, 216, 210))
        hx, hy = 0.28 * facing * R, -0.34 * R
        self.d.ellipse([ph[0] + hx - R * 0.40, ph[1] + hy - R * 0.40,
                        ph[0] + hx + R * 0.40, ph[1] + hy + R * 0.40], fill=(246, 244, 239))

        self.capsule(hip, kneeF, r_th, tone="front", light=lvec)
        self.capsule(kneeF, endFF, r_sh, tone="front", light=lvec)
        self.shoe(endFF, facing=facing, radius=0.030 * h, length=0.070 * h, tilt=footF_tilt, tone="front")

        self.capsule(shoulder, elF, r_up, tone="front", light=lvec)
        self.capsule(elF, endHF, r_fo, tone="front", light=lvec)
        if marker_to is not None:
            self.line([endHF, marker_to], w=6, color=(20, 22, 26), jitter=0.0, cap=True)
        self.capsule(endHF, endHF, r_fo * 1.18, tone="front", light=lvec)

        if actor_id and ground_y is not None and hasattr(self, "log_kinematics"):
            self.log_kinematics(actor_id, {
                "ground_y": ground_y,
                "mode": mode,
                "max_leg": THIGH + SHIN,
                "hip": [round(hip[0], 1), round(hip[1], 1)],
                "kneeF": [round(kneeF[0], 1), round(kneeF[1], 1)],
                "kneeB": [round(kneeB[0], 1), round(kneeB[1], 1)],
                "footF": [round(endFF[0], 1), round(endFF[1], 1)],
                "footB": [round(endFB[0], 1), round(endFB[1], 1)],
                "handF": [round(endHF[0], 1), round(endHF[1], 1)],
                "contact_pin": [round(contact_pin[0], 1), round(contact_pin[1], 1)] if contact_pin else None,
            })

    def morph_stone(self, cx, ground_y, size, round_u, rot_deg=0.0, seed=0, tag="", motion="static"):
        """World-space overhead spotlight shading + independently rotating internal cracks/facets."""
        s = int(round(self.cam.l(size)))
        if s < 16:
            return
        patch_sz = int(s * 1.50)
        tex_sz = int(s * 1.80)
        c_t = tex_sz / 2.0
        half = s / 2.0
        cr = int(round(lerp(max(4.0, s * 0.045), half, clamp(round_u))))

        # 1. Inner stone texture (cracks, asymmetric rock facets & pits) rotated cleanly
        tex = Image.new("RGB", (tex_sz, tex_sz), (150, 143, 132))
        td = ImageDraw.Draw(tex)
        bx0, by0 = c_t - half * 1.08, c_t - half * 1.08
        span_t = s * 1.08

        # Whole-face texture. A pale disc with four cracks on it only changes where the cracks
        # are when it turns: measured, that moved 8 percent of the panel against the source's 24.
        # The source's rock is rough over its entire face, so every degree of rotation changes
        # nearly every pixel inside the disc. Strata give the large areas, mottle the fine grain.
        for k in range(7):
            a0 = h01("sa", seed, k) * math.tau
            off = (0.10 + 0.80 * h01("so", seed, k)) * span_t
            nx, ny = math.cos(a0), math.sin(a0)
            half_w = span_t * (0.030 + 0.030 * h01("sw", seed, k))
            tone = int(lerp(-16.0, 18.0, h01("st", seed, k)))
            px0 = bx0 + nx * off - ny * span_t
            py0 = by0 + ny * off + nx * span_t
            px1 = bx0 + nx * off + ny * span_t
            py1 = by0 + ny * off - nx * span_t
            dxn, dyn = -ny, nx
            poly = [(px0 + dxn * half_w, py0 + dyn * half_w), (px1 + dxn * half_w, py1 + dyn * half_w),
                    (px1 - dxn * half_w, py1 - dyn * half_w), (px0 - dxn * half_w, py0 - dyn * half_w)]
            td.polygon(poly, fill=(150 + tone, 143 + tone, 132 + tone))
        for k in range(300):
            mx = bx0 + (0.06 + 0.88 * h01("mx", seed, k)) * span_t
            my = by0 + (0.06 + 0.88 * h01("my", seed, k)) * span_t
            mr = max(2, int(s * (0.010 + 0.026 * h01("mr", seed, k))))
            tone = int(lerp(-26.0, 26.0, h01("mt", seed, k)))
            td.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(150 + tone, 143 + tone, 132 + tone))

        # Asymmetric darker weathered facet & bright patch so rotation is visually unmistakable
        td.polygon([
            (bx0 + 0.12 * span_t, by0 + 0.16 * span_t),
            (bx0 + 0.44 * span_t, by0 + 0.10 * span_t),
            (bx0 + 0.36 * span_t, by0 + 0.42 * span_t),
            (bx0 + 0.14 * span_t, by0 + 0.36 * span_t),
        ], fill=(154, 146, 132))
        td.polygon([
            (bx0 + 0.56 * span_t, by0 + 0.58 * span_t),
            (bx0 + 0.86 * span_t, by0 + 0.52 * span_t),
            (bx0 + 0.78 * span_t, by0 + 0.84 * span_t),
            (bx0 + 0.52 * span_t, by0 + 0.78 * span_t),
        ], fill=(192, 184, 170))

        for k in range(22):
            px = bx0 + int((0.12 + 0.76 * h01("px", seed, k)) * span_t)
            py = by0 + int((0.12 + 0.76 * h01("py", seed, k)) * span_t)
            pr = max(2, int(s * (0.011 + 0.011 * h01("pr", seed, k))))
            td.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(92, 84, 74))

        cracks = [
            [(0.18, 0.24), (0.36, 0.31), (0.42, 0.48), (0.31, 0.54)],
            [(0.74, 0.18), (0.62, 0.36), (0.78, 0.44)],
            [(0.22, 0.74), (0.40, 0.68), (0.52, 0.82)],
            [(0.74, 0.78), (0.60, 0.69), (0.68, 0.55)],
        ]
        # One dominant landmark that no quarter turn can reproduce: a heavy branching crack
        # running from the top edge down to the left, with two forks. The four even cracks below
        # are near enough to four-fold symmetric that a 90 deg turn looked like no turn at all,
        # which is why the spin read as nothing on screen even while the texture rotated.
        dom = [(0.50, 0.08), (0.44, 0.22), (0.34, 0.30), (0.30, 0.44), (0.20, 0.52)]
        dw = max(4, int(round(s * 0.030)))
        td.line([(bx0 + ux * span_t, by0 + uy * span_t) for ux, uy in dom],
                fill=(52, 46, 40), width=dw, joint="curve")
        td.line([(bx0 + 0.44 * span_t, by0 + 0.22 * span_t), (bx0 + 0.58 * span_t, by0 + 0.28 * span_t)],
                fill=(52, 46, 40), width=max(2, dw - 2), joint="curve")
        td.line([(bx0 + 0.34 * span_t, by0 + 0.30 * span_t), (bx0 + 0.26 * span_t, by0 + 0.18 * span_t)],
                fill=(52, 46, 40), width=max(2, dw - 2), joint="curve")
        # and a dark weathered facet in the opposite quadrant, so the two ends of the landmark differ
        td.polygon([
            (bx0 + 0.62 * span_t, by0 + 0.58 * span_t),
            (bx0 + 0.88 * span_t, by0 + 0.62 * span_t),
            (bx0 + 0.84 * span_t, by0 + 0.88 * span_t),
            (bx0 + 0.64 * span_t, by0 + 0.82 * span_t),
        ], fill=(126, 118, 106))

        cw = max(3, int(round(s * 0.020)))
        for crk in cracks:
            pts = [(bx0 + ux * span_t, by0 + uy * span_t) for (ux, uy) in crk]
            td.line(pts, fill=(64, 57, 49), width=cw, joint="curve")

        if abs(rot_deg) > 0.2:
            tex = tex.rotate(-rot_deg, resample=Image.Resampling.BICUBIC)
        crop0 = int((tex_sz - patch_sz) / 2)
        tex_crop = np.array(tex.crop((crop0, crop0, crop0 + patch_sz, crop0 + patch_sz)), dtype=np.float32)

        # 2. World-space overhead spotlight shading (ALWAYS top-lit, never rotates upside-down!)
        yy, xx = np.mgrid[0:patch_sz, 0:patch_sz].astype(np.float32)
        u_y = np.clip((yy - (patch_sz * 0.16)) / max(1.0, s), 0.0, 1.0)
        u_x = np.clip((xx - (patch_sz * 0.16)) / max(1.0, s), 0.0, 1.0)
        shade = 1.18 - 0.34 * u_y - 0.10 * u_x
        tex_lit = np.clip(tex_crop * shade[:, :, None], 0, 255).astype(np.uint8)
        lit_img = Image.fromarray(tex_lit)

        # 3. Rounded-square outer & inner mask (rotates with square, smooth circle when round_u=1)
        c_p = patch_sz / 2.0
        x0, y0, x1, y1 = int(c_p - half), int(c_p - half), int(c_p + half), int(c_p + half)
        bw = max(3, int(round(s * 0.026)))
        mask_out = Image.new("L", (patch_sz, patch_sz), 0)
        ImageDraw.Draw(mask_out).rounded_rectangle([x0, y0, x1, y1], radius=cr, fill=255)
        mask_in = Image.new("L", (patch_sz, patch_sz), 0)
        ImageDraw.Draw(mask_in).rounded_rectangle([x0 + bw, y0 + bw, x1 - bw, y1 - bw],
                                                  radius=max(2, cr - bw), fill=255)
        if abs(rot_deg) > 0.2 and round_u < 0.99:
            mask_out = mask_out.rotate(-rot_deg, resample=Image.Resampling.BICUBIC)
            mask_in = mask_in.rotate(-rot_deg, resample=Image.Resampling.BICUBIC)

        patch = Image.new("RGBA", (patch_sz, patch_sz), (26, 24, 22, 0))
        border_col = Image.new("RGB", (patch_sz, patch_sz), (34, 30, 26))
        patch.paste(border_col, (0, 0), mask_out)
        patch.paste(lit_img, (0, 0), mask_in)

        ang = math.radians(abs(rot_deg) % 90.0)
        eff_half = lerp(half * (abs(math.cos(ang)) + abs(math.sin(ang))), half, clamp(round_u))
        eff_half = lerp(half, eff_half, 0.45)
        world_cy = ground_y - eff_half
        pc = self.cam.p(cx, world_cy)
        self.img.paste(patch, (int(round(pc[0] - patch_sz / 2)), int(round(pc[1] - patch_sz / 2))), patch)
        self.d = ImageDraw.Draw(self.img)

        if tag and hasattr(self, "log_box"):
            self.log_box("prop", tag, cx - half, ground_y - s, s / self.cam.z, s / self.cam.z)
        if tag and hasattr(self, "log_prop_state"):
            self.log_prop_state(tag, {"cx": round(cx, 1), "cy": round(world_cy, 1),
                                      "size": round(size, 1), "round_u": round(round_u, 3),
                                      "rot_deg": round(rot_deg, 1), "motion": motion})

    def blur_dim(self, blur_u, dim=0.52, max_blur=14.0):
        if blur_u <= 0.01:
            return
        small = self.img.resize((W // 4, H // 4), Image.Resampling.BILINEAR)
        blurred = small.filter(ImageFilter.GaussianBlur(max(0.5, (max_blur / 4.0) * blur_u)))
        up = blurred.resize((W, H), Image.Resampling.BILINEAR)
        dark = Image.new("RGB", (W, H), (8, 8, 10))
        self.img.paste(Image.blend(up, dark, clamp(dim * blur_u)), (0, 0))
        self.d = ImageDraw.Draw(self.img)

    # -- classic stick figure (preserved for film1..6, stick1) --------
    def person(self, x, y, h=430, pose=None, face="neutral", color=INK, w=None,
               flip=False, look=0.0):
        P = dict(lean=0, head=0, ls=8, le=3, rs=8, re=3,
                 lh=5, lk=1, rh=5, rk=1, brow=0, mouth="flat", eye=1.0)
        if pose:
            P.update(pose)
        f = -1 if flip else 1
        ww = w or max(4, h * 0.026)
        R = h * 0.098
        top = y - h
        lean = math.radians(P["lean"])
        hd = (x + math.sin(lean) * h * 0.16 * f, top + R)
        sh = (x + math.sin(lean) * h * 0.14 * f, top + R * 2.05)
        hip = (x, y - h * 0.44)
        sw = R * 0.55
        shl = (sh[0] - sw * f, sh[1] + R * 0.10)
        shr = (sh[0] + sw * f, sh[1] + R * 0.10)
        self.line([hip, sh], w=ww, color=color, seed=("spine", x, y))
        self.line([sh, (hd[0], hd[1] + R * 0.98)], w=ww, color=color, jitter=0.4, seed=("neck", x))
        self.circle(hd[0], hd[1], R, fill=None, outline=color, width=ww)

        def limb(o, a1, a2, l1, l2, sd, side):
            j1 = (o[0] + math.sin(math.radians(a1)) * l1 * f * side, o[1] + math.cos(math.radians(a1)) * l1)
            j2 = (j1[0] + math.sin(math.radians(a1 + a2)) * l2 * f * side, j1[1] + math.cos(math.radians(a1 + a2)) * l2)
            self.line([o, j1, j2], w=ww, color=color, seed=sd)
            return j2

        limb(shl, P["ls"], P["le"], h * 0.19, h * 0.18, ("armL", x), -1)
        limb(shr, P["rs"], P["re"], h * 0.19, h * 0.18, ("armR", x), +1)
        limb(hip, P["lh"], P["lk"], h * 0.24, h * 0.22, ("legL", x), -1)
        limb(hip, P["rh"], P["rk"], h * 0.24, h * 0.22, ("legR", x), +1)
        ey = hd[1] - R * 0.10
        for s in (-1, 1):
            ex = hd[0] + s * R * 0.33 + look * R * 0.10 * f
            er = R * 0.095 * P["eye"]
            p = self.cam.p(ex, ey)
            rr = self.cam.l(max(1.2, er))
            self.d.ellipse([p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr], fill=color)
        for s in (-1, 1):
            bx = hd[0] + s * R * 0.33
            by = ey - R * 0.36
            ang = math.radians(P["brow"] * s)
            self.line([(bx - R * 0.17 * math.cos(ang), by - R * 0.17 * math.sin(ang) * s),
                       (bx + R * 0.17 * math.cos(ang), by + R * 0.17 * math.sin(ang) * s)],
                      w=ww * 0.85, color=color, jitter=0, seed=("brow", x, s))
        mx, my = hd[0], hd[1] + R * 0.40
        m = P["mouth"]
        if m == "flat":
            self.line([(mx - R * 0.20, my), (mx + R * 0.20, my)], w=ww * 0.85, color=color, jitter=0, seed="m1")
        elif m == "smile":
            self.line([(mx - R * 0.22, my - R * 0.07), (mx, my + R * 0.12), (mx + R * 0.22, my - R * 0.07)],
                      w=ww * 0.85, color=color, jitter=0, seed="m2")
        elif m == "frown":
            self.line([(mx - R * 0.22, my + R * 0.09), (mx, my - R * 0.09), (mx + R * 0.22, my + R * 0.09)],
                      w=ww * 0.85, color=color, jitter=0, seed="m3")
        elif m == "o":
            p = self.cam.p(mx, my)
            rr = self.cam.l(R * 0.14)
            self.d.ellipse([p[0] - rr * 0.85, p[1] - rr, p[0] + rr * 0.85, p[1] + rr], fill=color)
        return dict(head=hd, sh=sh, hip=hip, R=R)


# ---------------------------------------------------------------- captions
def lerp_pt(a, b, u):
    return (lerp(a[0], b[0], u), lerp(a[1], b[1], u))


CAP_Y, CAP_H = 1380, 240
def _words(s): return [w for w in s.split(" ") if w]


def caption(c, line, em=None, alpha=1.0, y=CAP_Y, size=62, wmax=920, font=F_AR, rise=0.0):
    if not line:
        return
    _cam = c.cam
    c.cam = Cam()
    words = _words(line)
    if not em and words:
        em = max(words, key=lambda w: (len(w.strip("،؟.!")), -words.index(w)))
    while size > 40:
        ws = [c.textw(w, size, font) for w in words]
        sp = c.textw("ا ا", size, font) - 2 * c.textw("ا", size, font)
        total = sum(ws) + sp * (len(words) - 1)
        if total <= wmax:
            break
        size -= 2
    sp = c.textw("ا ا", size, font) - 2 * c.textw("ا", size, font)
    pad = 38
    yy = y - (1 - alpha) * 40 + rise
    c.plate((W - (total + pad * 2)) / 2, yy, total + pad * 2, CAP_H, color=INK, r=36,
            alpha=int(240 * alpha), tag="caption")
    x = W / 2 + total / 2
    for w, wd in zip(words, ws):
        col = ACCENT if (em and w == em) else CREAM
        c.text(x, yy + CAP_H / 2, w, size=size, color=col, anchor="rm", font=font, tag="caption")
        x -= wd + sp
    c.cam = _cam


def bigtext(c, x, y, s, size=120, color=INK, font=F_AR, maxw=900, anchor="mm"):
    c.text(x, y, s, size=size, color=color, font=font, maxw=maxw, anchor=anchor)


# ---------------------------------------------------------------- render
def render(draw_fn, duration, out_path, fps=30, audio=None, crf=19, contact=None, log=True,
           source=None, plan=None):
    """Draw, encode, and - when the film names its source - evaluate itself against it.

    `source` is the source video id this film copies (profiles/<id>.json must exist and the id
    must have a measured baseline in workflows/studio-pipeline/source-measures.json). Passing it
    makes the self-evaluation run on every render, so a film cannot be finished without being
    measured against its source: build/evaluate.py writes out/records/<film>.json and refuses to
    call a miss resolved unless the film records a deviation with a reason and a rule.
    """
    out_path = resolve_out(out_path)
    if audio:
        audio = resolve_out(audio)
    if contact:
        contact = resolve_out(contact)
    n = int(round(duration * fps))
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-"]
    if audio:
        cmd += ["-i", audio]
    # Colour tags are written on purpose, and they are a guarantee, not a repair: measured on
    # 29 Dec 2026 the encode below left every tag unset (color_range, color_space, color_primaries
    # and color_transfer all "unknown"), while the pixels were already limited range - swscale
    # converts rgb24 to limited by default. An untagged file plays correctly only because players
    # guess; the flags say what the file is. -color_range/-colorspace alone are not enough on this
    # ffmpeg build (they set the range and the matrix and leave primaries and transfer unset), so
    # -x264-params carries all four into the stream. Do not remove either half.
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-pix_fmt", "yuv420p",
            "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709",
            "-color_trc", "bt709",
            "-x264-params", "colorprim=bt709:transfer=bt709:colormatrix=bt709:range=tv",
            "-movflags", "+faststart"]
    if audio:
        cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += [out_path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    shots = []
    lframes = []
    kframes = []
    for i in range(n):
        t = i / fps
        img = draw_fn(t)
        if i % layout_log.SAMPLE_EVERY == 0 and layout_log.CURRENT["c"] is not None:
            cur = layout_log.CURRENT["c"]
            lframes.append(dict(t=round(t, 2), items=list(cur.log)))
            if cur.kin_actors or cur.kin_props:
                kframes.append(dict(
                    t=round(t, 2),
                    ground_scroll_x=round(cur.ground_scroll_x, 2),
                    actors=list(cur.kin_actors),
                    props=list(cur.kin_props),
                ))
        p.stdin.write(img.tobytes())
        if contact is not None and i % 15 == 0:
            shots.append(img.resize((180, 320)))
    p.stdin.close()
    p.wait()
    if p.returncode != 0:
        raise RuntimeError(f"ffmpeg render failed with exit code {p.returncode}")
    layout_log.dump(lframes, os.path.splitext(out_path)[0] + ".labels.json")
    # The cues file is written here, from the draw log of the frames that were just encoded, so it
    # records the boxes the render actually drew instead of a description written later. Fields this
    # film never declared come out null and are named on the next line.
    import cues
    cues_path, cues_real, cues_null = cues.write(out_path, lframes, fps, (W, H))
    print(f"cues: {cues_path}")
    print(f"      real: {', '.join(cues_real) or 'nothing beyond the file identity'}"
          f"  |  null: {', '.join(cues_null) or 'none'}")
    if kframes:
        layout_log.dump(kframes, os.path.splitext(out_path)[0] + ".kinematics.json")
    if contact and shots:
        cols = 6
        rows = math.ceil(len(shots) / cols)
        sheet = Image.new("RGB", (cols * 184, rows * 324), (30, 30, 30))
        for k, im in enumerate(shots):
            sheet.paste(im, ((k % cols) * 184 + 2, (k // cols) * 324 + 2))
        sheet.save(contact, quality=88)
    if log:
        print(f"{out_path}: {n} frames, {os.path.getsize(out_path) / 1e6:.1f} MB")
    if source:
        import evaluate
        tag = os.path.splitext(os.path.basename(out_path))[0]
        rec = os.path.join(os.path.dirname(out_path), "records", tag + ".json")
        dev = os.path.join(os.path.dirname(out_path), "records", tag + ".deviations.json")
        print(f"self-eval: {tag} against {source}")
        evaluate.main(["--film", out_path, "--source", source,
                       "--log", os.path.splitext(out_path)[0] + ".labels.json",
                       "--plan", plan or "",
                       "--record", rec, "--deviations", dev])
    else:
        print("self-eval: skipped - this film names no source, so it was not measured against one")
    return out_path


import layout_log
layout_log._install(sys.modules[__name__])