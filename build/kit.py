"""kit.py - shared props for the studio films."""
import math, studio as S
from studio import W, H, INK, ALARM, ACCENT, GREEN, SUPPORT, MUTED, CREAM, lerp, seg, ease_io, ease_out, clamp
PAPER_GREY = (232, 226, 214)

def hud(c, fn, *a, **k):
    _cam = c.cam; c.cam = S.Cam()
    r = fn(c, *a, **k)
    c.cam = _cam
    return r

def counter(c, value, y=300, label="طلب", color=INK):
    def _d(c):
        s = str(int(value))
        c.text(540, y, s, size=132, color=color, font=S.F_LAT, maxw=640, tag="number")
        c.text(540, y+92, label, size=42, color=SUPPORT, font=S.F_ARB)
        c.line([(430, y+142), (650, y+142)], w=5, color=ACCENT, jitter=0.5, seed="cl")
    hud(c, _d)

def box(c, x, y, s, fill, mark=INK, label=None, t=None):
    c.rect(x-s/2, y-s/2, s, s, fill=fill, outline=INK, width=6, r=12)
    if mark: c.line([(x-s*0.22, y), (x+s*0.22, y)], w=5, color=mark, jitter=0.4, seed=("mk", x))
    if label: c.text(x, y, label, size=s*0.42, color=INK, font=S.F_ARB)

def door(c, x, ybase, h, open_u, label=None, w=190, fill=(214, 206, 192)):
    c.rect(x-w/2, ybase-h, w, h, fill=None, outline=INK, width=7, r=10)
    leaf = w*0.92*(1-open_u)
    if leaf > 6:
        c.rect(x-w/2, ybase-h+8, leaf, h-16, fill=fill, outline=INK, width=6, r=8)
        c.circle(x-w/2+leaf*0.78, ybase-h*0.52, 9, fill=INK, outline=None)
    else:
        c.rect(x-w/2+6, ybase-h+8, w-12, h-16, fill=(206, 198, 184), outline=INK, width=6, r=8)
    if label: c.text(x, ybase+54, label, size=36, color=SUPPORT, font=S.F_ARB)

def lamp(c, x, y, state, t, r=44):
    col = {"red": ALARM, "green": GREEN, "off": MUTED, "amber": ACCENT}[state]
    c.circle(x, y, r, fill=col, outline=INK, width=7)
    if state in ("red", "amber"):
        for k in range(2):
            rr = c.cam.l(r + 30*k + 20*((t*1.5) % 1.0)); p = c.cam.p(x, y)
            c.d.ellipse([p[0]-rr, p[1]-rr, p[0]+rr, p[1]+rr], outline=col, width=3)

def meter(c, x, y, w, h, frac, color=ALARM, label=None, vertical=False):
    c.rect(x, y, w, h, fill=CREAM, outline=INK, width=6, r=14)
    f = clamp(frac)
    if vertical:
        hh = (h-16)*f
        if hh > 2: c.rect(x+8, y+h-8-hh, w-16, hh, fill=color, outline=None, r=8)
    else:
        ww = (w-16)*f
        if ww > 2: c.rect(x+8, y+8, ww, h-16, fill=color, outline=None, r=8)
    if label: c.text(x+w/2, y+h+46, label, size=36, color=SUPPORT, font=S.F_ARB)

def stamp(c, x, y, s=1.0, rot=-8, text="تم"):
    c.circle(x, y, 92*s, fill=None, outline=ALARM, width=9)
    c.circle(x, y, 72*s, fill=None, outline=ALARM, width=4)
    c.text(x, y, text, size=54*s, color=ALARM, font=S.F_ARB)

def receipt(c, x, y, w, h, lines, frac=1.0):
    hh = h*frac
    c.rect(x-w/2, y-hh, w, hh, fill=CREAM, outline=INK, width=5, r=4)
    for i, ln in enumerate(lines[:4]):
        if (i+1)/5 < frac:
            fnt = S.F_LAT if all(ord(ch) < 128 for ch in ln) else S.F_ARB
            c.text(x, y-hh+34+i*40, ln, size=28, color=SUPPORT, font=fnt)

def dots(c, pts, r=7, color=INK):
    for (x, y) in pts: c.circle(x, y, r, fill=color, outline=None)

def flash(c, strength, color=(255, 255, 255)):
    if strength <= 0: return
    lay = S.Image.new("RGBA", (W, H), color + (int(120*clamp(strength)),))
    c.img.paste(S.Image.alpha_composite(c.img.convert("RGBA"), lay).convert("RGB"), (0, 0))
