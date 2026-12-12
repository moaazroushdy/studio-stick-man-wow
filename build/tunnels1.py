"""tunnels1 - WHO REACHES THE DIAMONDS? (32.0 s, four stacked tunnel panels, 0 cuts).

Built to the owner's written spec of 12 December 2026, 03:02 (build/specs/tunnels1.spec.json),
not to a measured source video: there is no source film for this one, so the spec is the
reference and gate.py is run with the named exemption at
build/exemptions/tunnels1.exemption.json, which swaps the missing source profile for that spec
and measures the film against it.

What is on screen: one locked-off shot, four equal stacked tunnel panels, a thin dark border
between them, a bold centred header. Every panel: a pitch-black dug chamber on the left, textured
dark-brown rocky earth on the right, one faceless rounded white stickman facing right with a
pickaxe. ANGER holds the pick cocked and still to 17 s, then throws it away and breaks through
bare-fisted into a cavern. OBSESSION swings too fast and burns out. DISCIPLINE swings at a rate
it can hold. MOTIVATION is inches from the diamonds, stops, and walks away.

Every rule it obeys is cited in build/plans/tunnels1.plan.json. The audio is synthesised here
(skills/audio-synthesis-foley): no third-party sample, no narration.
"""
import argparse
import math
import os
import re
import subprocess
import sys

import numpy as np

import studio as S
import audio as A
import motion_qa
import cmplib as C
from studio import W, H, lerp, seg, ease_io, ease_out, ease_in, clamp, smooth

DUR = 32.0
FPS = 30

# ---- frame geometry: header band + four equal panels ----------------------
HEADER_H = 96
PANEL_H = 408                          # four equal panels: 96 + 4*408 = 1728
GROUND_DY = 300                        # floor line inside a panel
FLOOR_H = 192                          # the dark foreground floor under the last panel:
                                       # this is the band the platform UI covers
FIG_H = 190.0                          # the miner, measured off the panel, not the frame
FACE_X = 468                           # the rock face the tunnel was dug into
PICK_L = 0.60 * FIG_H                  # pickaxe length: reaches the face, fits the panel
TAG_Y = 22                             # panel name row
LINE_Y = 42                            # the panel's spoken line, over the rock face

BLACK = (7, 7, 9)
BORDER = (4, 4, 5)
EARTH_HI = (78, 53, 34)
EARTH_LO = (44, 29, 18)
EARTH_STRATA = (33, 21, 13)
EARTH_SPEC = (92, 65, 42)
WHITE = (238, 236, 228)
BONE = (232, 228, 218)
RED = (222, 62, 48)
RED_DARK = (120, 26, 20)
CRIMSON = (198, 34, 44)
GOLD = (236, 186, 72)
CYAN = (96, 226, 236)
CYAN_HOT = (198, 250, 252)
STEEL = (176, 184, 194)
WOOD = (146, 104, 62)

# the four tunnels, in the order the spec gives them
PANELS = [
    dict(key="anger", name="ANGER", dot=RED),
    dict(key="obsession", name="OBSESSION", dot=RED),
    dict(key="discipline", name="DISCIPLINE", dot=WHITE),
    dict(key="motivation", name="MOTIVATION", dot=WHITE),
]


def py_of(i):
    return HEADER_H + i * PANEL_H


def gy_of(i):
    return py_of(i) + GROUND_DY


# ---------------------------------------------------------------- the set
def _grad_line(d, x0, x1, y, col):
    d.line([(x0, y), (x1, y)], fill=col)


def build_base():
    """The static set: header band, four panels, borders, rock face, earth, foreground floor.

    Baked once. Anything that moves is drawn per frame on top of it.

    The earth runs the full height of the panel, not just down to the floor line: a face that
    stops at the floor reads as a shelf, and four shelves stacked is not a tunnel. Below the
    floor line the earth loses its texture and falls into shadow, which is both how a wall's base
    looks and what keeps the platform-UI band free of anything a text detector can bite on.
    """
    img = S.Image.new("RGB", (W, H), BLACK)
    d = S.ImageDraw.Draw(img)
    d.rectangle([0, 0, W, HEADER_H], fill=(9, 9, 11))
    d.rectangle([0, HEADER_H - 3, W, HEADER_H], fill=(28, 24, 18))
    for i in range(4):
        py, gy = py_of(i), gy_of(i)
        pb = py + PANEL_H
        # the dug chamber: near-black, a little lift toward the floor
        for y in range(py, pb):
            u = clamp((y - py) / float(PANEL_H))
            v = int(5 + 6 * u)
            _grad_line(d, 0, FACE_X, y, (v, v, v + 1))
        # the earth face: textured down to the floor line, smooth and dark below it
        for y in range(py, pb):
            u = clamp((y - py) / float(PANEL_H))
            if y <= gy:
                k = (y - py) / float(GROUND_DY)
                col = (int(lerp(EARTH_HI[0], EARTH_LO[0], k)),
                       int(lerp(EARTH_HI[1], EARTH_LO[1], k)),
                       int(lerp(EARTH_HI[2], EARTH_LO[2], k)))
            else:
                k = (y - gy) / float(PANEL_H - GROUND_DY)
                col = (int(lerp(EARTH_LO[0], 21, k ** 0.7)),
                       int(lerp(EARTH_LO[1], 15, k ** 0.7)),
                       int(lerp(EARTH_LO[2], 10, k ** 0.7)))
            _grad_line(d, FACE_X, W, y, col)
        for k in range(7):
            yy = py + 18 + k * (GROUND_DY / 7.6)
            pts = [(FACE_X + 4, yy)]
            for x in range(FACE_X + 4, W, 56):
                pts.append((x, yy + 5.0 * math.sin((x + k * 91.0) / 68.0)))
            d.line(pts, fill=EARTH_STRATA, width=3)
        for k in range(74):
            px = FACE_X + 8 + S.h01("px", i, k) * (W - FACE_X - 16)
            pyy = py + 6 + S.h01("py", i, k) * (GROUND_DY - 14)
            r = 1.8 + 5.2 * S.h01("pr", i, k)
            col = EARTH_SPEC if S.h01("pc", i, k) > 0.52 else (26, 17, 10)
            d.ellipse([px - r, pyy - r * 0.68, px + r, pyy + r * 0.68], fill=col)
        # the rough dug ceiling of the chamber, and the lit lip of the face
        ceil = [(0, py + 5)]
        for x in range(0, FACE_X + 8, 34):
            ceil.append((x, py + 5 + 13 * abs(math.sin(x / 61.0)) + 6 * math.sin(x / 17.0)))
        d.polygon(ceil + [(FACE_X + 8, py + 5)], fill=(3, 3, 4))
        edge = []
        for yy in range(py + 4, pb, 9):
            edge.append((FACE_X + 14 * math.sin((yy - py) / 33.0)
                         + 7 * math.sin((yy - py) / 10.5), yy))
        d.line(edge, fill=(112, 78, 50), width=5)
        d.line([(p[0] + 4, p[1]) for p in edge], fill=(54, 35, 21), width=3)
        # the chamber floor: smooth, dark, no texture (the platform-UI band lives here)
        for y in range(gy, pb):
            k = ((y - gy) / float(PANEL_H - GROUND_DY)) ** 0.8
            _grad_line(d, 0, FACE_X, y,
                       (int(lerp(36, 8, k)), int(lerp(25, 6, k)), int(lerp(17, 5, k))))
        # the floor is a surface, not empty space: a few flat scuff bands, low enough in contrast
        # that they cannot read as type, and a lit rim where the floor meets the wall
        for k in range(6):
            yy = gy + 16 + k * ((PANEL_H - GROUND_DY - 24) / 6.0)
            c0 = 14 + 5 * (k % 2)
            _grad_line(d, 0, W, int(yy), (c0 + 8, c0 + 2, c0 - 2))
        d.line([(0, gy), (W, gy)], fill=(74, 54, 36), width=3)
        d.line([(0, gy + 2), (W, gy + 2)], fill=(18, 13, 9), width=2)
        d.rectangle([0, py, W, py + 5], fill=BORDER)
    # the foreground floor under the four panels: smooth, dark, and empty of anything a text
    # detector or a platform caption would sit on
    band0 = HEADER_H + 4 * PANEL_H
    for y in range(band0, H):
        k = ((y - band0) / float(H - band0)) ** 0.85
        _grad_line(d, 0, W, y, (int(lerp(26, 7, k)), int(lerp(19, 5, k)), int(lerp(13, 4, k))))
    d.rectangle([0, band0, W, band0 + 5], fill=BORDER)
    d.rectangle([0, H - 5, W, H], fill=BORDER)
    return img


BASE = build_base()


# ---------------------------------------------------------------- the pickaxe
def pickaxe(c, grip, ang_deg, scale=1.0, steel=STEEL, wood=WOOD):
    """A pickaxe whose head sits at `grip` + PICK_L along `ang_deg` from vertical."""
    a = math.radians(ang_deg)
    L = PICK_L * scale
    hx, hy = grip
    tipx, tipy = hx + L * math.sin(a), hy - L * math.cos(a)
    c.line([(hx - 0.16 * L * math.sin(a), hy + 0.16 * L * math.cos(a)), (tipx, tipy)],
           w=max(3, int(5.0 * scale)), color=wood, jitter=0.5, seed=("pk", hx, hy))
    nx, ny = math.cos(a), math.sin(a)          # perpendicular to the handle
    hw, hh = 0.27 * L, 0.10 * L
    pts = [(tipx - nx * hw, tipy - ny * hw),
           (tipx - nx * hw * 0.55 + math.sin(a) * hh, tipy - ny * hw * 0.55 - math.cos(a) * hh),
           (tipx + nx * hw, tipy + ny * hw),
           (tipx + nx * hw * 0.55 + math.sin(a) * hh * 1.3, tipy + ny * hw * 0.55 - math.cos(a) * hh * 1.3)]
    c.poly(pts, fill=steel, outline=(24, 24, 26), width=max(2, int(2.4 * scale)))
    c.line([(tipx - nx * hw * 0.9, tipy - ny * hw * 0.9), (tipx + nx * hw * 0.9, tipy + ny * hw * 0.9)],
           w=max(2, int(2.0 * scale)), color=(226, 232, 238), jitter=0.3, seed=("pkh", hx))
    return (tipx, tipy)


# ---------------------------------------------------------------- rig helpers
def strike_phase(t, cycle, phase0=0.0, wind=0.62):
    u = (t / cycle + phase0) % 1.0
    return u, (0.0 if u < wind else (u - wind) / (1.0 - wind))


def strike_times(cycle, wind=0.62, t0=0.0, t1=DUR, land=0.60):
    """The exact instants a swing lands, from the same phase the picture draws with."""
    out, k = [], 0
    while True:
        tt = (k + wind + land * (1.0 - wind)) * cycle
        if tt > t1:
            break
        if tt >= t0:
            out.append(round(tt, 3))
        k += 1
    return out


# one table, shared by the picture and the mix, so a crunch is never off its strike
STRIKES = {
    "obsession_fast": strike_times(0.31, t1=11.0),
    "obsession_slow": strike_times(0.62, t0=11.0),
    "discipline": strike_times(0.95),
    "motivation": strike_times(1.6, t1=9.6),
    "anger": [round(20.4 + k * 0.42, 3) for k in range(18)],
}


def miner(c, i, hx, hip_dy, handF, handB, lean, ink=C.INK, body=BONE, mode="dig",
          actor="anger", head_fill=(248, 246, 240), h=FIG_H):
    """One stickman in one panel, with the rig's joints logged for motion_qa."""
    gy = gy_of(i)
    hip = (hx, gy + hip_dy - 0.44 * h)
    return C.stick(c, hip, (hx + 0.11 * h, gy + hip_dy), (hx - 0.13 * h, gy + hip_dy),
                   handF, handB, h=h, facing=1, ground_y=gy + hip_dy,
                   actor_id=actor, mode=mode, lean=lean, ink=ink, body=body,
                   head_fill=head_fill, solid=True, shadow=True)


def grip_for(i, u, ang, hx, back=0.0, up=0.0):
    """Where both hands hold the pickaxe handle, inside arm's reach of the shoulder."""
    gy = gy_of(i)
    if u < 0.62:
        e = ease_io(u / 0.62)
        return (hx + lerp(0.16, 0.03, e) * FIG_H, gy - lerp(0.52, 0.58, e) * FIG_H)
    e = clamp((u - 0.62) / 0.38)
    es = e ** 1.7
    return (hx + lerp(0.03, 0.34, es) * FIG_H, gy - lerp(0.58, 0.50, es) * FIG_H)


# ---------------------------------------------------------------- effects
def chips(c, i, x, y, t, t0, n=7, seed="ch", col=(120, 84, 54), life=0.55, power=1.0):
    """Rock chips thrown off a strike: deterministic ballistic arcs."""
    dt = t - t0
    if dt < 0 or dt > life:
        return
    for k in range(n):
        vx = (60 + 150 * S.h01("vx", seed, k)) * power
        vy = -(120 + 210 * S.h01("vy", seed, k)) * power
        px = x + vx * dt
        py = y + vy * dt + 900 * dt * dt
        r = 1.6 + 3.4 * S.h01("vr", seed, k) * (1 - dt / life)
        if py < py_of(i) + 4 or py > gy_of(i) + 6:
            continue
        c.circle(px, py, r, fill=col, outline=None)


def boulders(c, i, x, y, t, t0, n=5, seed="bd", life=0.9):
    """The big pieces, on longer arcs: they are what sells the break-through."""
    dt = t - t0
    if dt < 0 or dt > life:
        return
    for k in range(n):
        vx = -(40 + 230 * S.h01("bx", seed, k))
        vy = -(150 + 230 * S.h01("by", seed, k))
        px = x + vx * dt
        py = y + vy * dt + 1250 * dt * dt
        r = 4 + 9 * S.h01("br", seed, k)
        if py < py_of(i) + 6 or px < 0 or px > W:
            continue
        c.circle(px, py, r, fill=(84, 58, 38), outline=(30, 20, 13), width=2)


def blood_mist(c, i, x, y, t, t0, u, col=CRIMSON):
    """A soft red haze off the knuckles: a blurred tile composited, not a flat disc."""
    if u <= 0.0 or u >= 1.0:
        return
    r = int(26 + 74 * u)
    tile = S.Image.new("RGBA", (r * 2, r * 2), (0, 0, 0, 0))
    d = S.ImageDraw.Draw(tile)
    for k in range(7):
        a0 = k * 0.9 + t0
        ox = math.cos(a0) * r * 0.42 * u
        oy = math.sin(a0 * 1.3) * r * 0.34 * u
        rr = r * (0.30 + 0.22 * S.h01("bm", t0, k))
        d.ellipse([r + ox - rr, r + oy - rr, r + ox + rr, r + oy + rr],
                  fill=col + (int(150 * (1 - u)),))
    tile = tile.filter(S.ImageFilter.GaussianBlur(r * 0.30))
    x0, y0 = int(x - r), int(y - r)
    box = (max(0, x0), max(py_of(i) + 4, y0), min(W, x0 + 2 * r), min(py_of(i) + PANEL_H - 4, y0 + 2 * r))
    if box[2] <= box[0] or box[3] <= box[1]:
        return
    part = tile.crop((box[0] - x0, box[1] - y0, box[2] - x0, box[3] - y0))
    c.img.paste(S.Image.alpha_composite(c.img.crop(box).convert("RGBA"), part).convert("RGB"), box[:2])
    c.d = S.ImageDraw.Draw(c.img)


_GLOW = {}


def glow_sprite(rad, col):
    key = (rad, col)
    sp = _GLOW.get(key)
    if sp is None:
        n = rad * 2
        y, x = np.mgrid[0:n, 0:n]
        d = np.sqrt((x - rad) ** 2 + (y - rad) ** 2) / float(rad)
        a = np.clip(1.0 - d, 0, 1) ** 2.1
        rgba = np.zeros((n, n, 4), dtype=np.uint8)
        rgba[..., 0], rgba[..., 1], rgba[..., 2] = col
        rgba[..., 3] = (a * 255).astype(np.uint8)
        sp = S.Image.fromarray(rgba, "RGBA")
        _GLOW[key] = sp
    return sp


def bloom(c, i, x, y, rad, col=CYAN, strength=1.0):
    sp = glow_sprite(rad, col)
    if strength < 0.999:
        sp = sp.copy()
        alpha = sp.split()[3].point(lambda v: int(v * strength))
        sp.putalpha(alpha)
    box = (int(x - rad), int(y - rad), int(x + rad), int(y + rad))
    cb = (max(0, box[0]), max(py_of(i) + 3, box[1]), min(W, box[2]), min(py_of(i) + PANEL_H - 3, box[3]))
    if cb[2] <= cb[0] or cb[3] <= cb[1]:
        return
    part = sp.crop((cb[0] - box[0], cb[1] - box[1], cb[2] - box[0], cb[3] - box[1]))
    c.img.paste(S.Image.alpha_composite(c.img.crop(cb).convert("RGBA"), part).convert("RGB"), cb[:2])
    c.d = S.ImageDraw.Draw(c.img)


def impact_flash(c, i, u, alpha=24, col=(255, 238, 208)):
    """A strike lights the dust in its own tunnel for two frames.

    Not decoration: a pick biting rock throws a shower that lifts the whole face for an instant,
    and it is the one event in this film that moves a large area fast enough to be measured as
    motion rather than as a small object moving. It is confined to its own panel.
    """
    if u <= 0.0:
        return
    py = py_of(i)
    box = (0, py, W, py + PANEL_H)
    lay = S.Image.new("RGBA", (W, PANEL_H), col + (int(alpha * u),))
    c.img.paste(S.Image.alpha_composite(c.img.crop(box).convert("RGBA"), lay).convert("RGB"), box[:2])
    c.d = S.ImageDraw.Draw(c.img)


def last_strike(times, t, window=0.11):
    u = 0.0
    for t0 in times:
        if t0 <= t < t0 + window:
            u = max(u, 1.0 - (t - t0) / window)
    return u


def spark(c, i, x, y, t, t0, dur=0.14, rad=118, col=(255,246,220)):
    """The strike itself: a 4-frame flash at the pick head and four thrown streaks.

    A pickaxe biting rock in a dark tunnel throws sparks. It is also what keeps a film of four
    small figures inside one dark frame from measuring as a still picture: the flash moves a
    large area for three frames, at the rate of the work.
    """
    dt = t - t0
    if dt < 0 or dt > dur:
        return
    u = dt / dur
    bloom(c, i, x, y, rad, col, strength=(1.0 - u) ** 1.6)
    bloom(c, i, x, y, int(rad * 0.34), (255, 255, 248), strength=(1.0 - u) ** 1.1)
    for k in range(4):
        a = -2.4 + k * 0.66
        L = (24 + 46 * S.h01("sp", k)) * (0.35 + 1.1 * u)
        c.line([(x, y), (x + math.cos(a) * L, y + math.sin(a) * L)],
               w=2, color=(255, 250, 232), jitter=0.5, seed=("spk", k))


def diamond(c, x, y, r, lit=1.0, col=CYAN, hot=CYAN_HOT):
    """A cut diamond: crown, girdle, pavilion, one highlight."""
    c.poly([(x, y - r), (x + r * 0.78, y - r * 0.30), (x, y + r * 1.10), (x - r * 0.78, y - r * 0.30)],
           fill=tuple(int(lerp(28, col[k], lit)) for k in range(3)), outline=(14, 40, 44), width=2)
    c.poly([(x - r * 0.78, y - r * 0.30), (x, y - r), (x + r * 0.78, y - r * 0.30), (x, y - r * 0.12)],
           fill=tuple(int(lerp(40, hot[k], lit)) for k in range(3)), outline=None)
    c.line([(x, y - r * 0.12), (x, y + r * 1.02)], w=2, color=(226, 252, 254), jitter=0)


def cracks(c, i, x0, growth, seed="cr", col=(20, 13, 8), n=4):
    """The face breaking up: jagged lines that lengthen with `growth` 0..1."""
    if growth <= 0.02:
        return
    gy = gy_of(i)
    for k in range(n):
        x, y = x0 - 4, gy - 26 - k * 26
        pts = [(x, y)]
        L = (14 + 96 * growth) * (0.6 + 0.7 * S.h01("cl", seed, k))
        for j in range(5):
            x += L / 5.0
            y += (S.h01("cj", seed, k, j) - 0.5) * 22
            pts.append((x, y))
        c.line(pts, w=2 + int(2 * growth), color=col, jitter=1.0, seed=("ck", seed, k))


def grit(c, i, t, n=26, seed="g", col=(104, 92, 72)):
    """Grit falling off the chamber roof, in every panel, from frame 0.

    A dug tunnel with a pick swinging in it is never a still picture: the roof sheds. It is also
    the carrier that keeps a panel alive while its figure holds, which is what edit-and-rhythm/L15
    asks for, and it is the reason the four-panel frame reads as moving at all when every figure
    in it is small.
    """
    py, gy = py_of(i), gy_of(i)
    span = float(gy - py - 12)
    for k in range(n):
        bx = 8 + S.h01("gx", seed, k) * (FACE_X + 150)
        sp = 150.0 + 220.0 * S.h01("gv", seed, k)
        y = py + 6 + ((t * sp + S.h01("gy", seed, k) * span) % span)
        x = bx + 9.0 * math.sin(t * (0.7 + 0.5 * S.h01("gf", seed, k)) + k)
        r = 1.7 + 2.7 * S.h01("gr", seed, k)
        c.circle(x, y, r, fill=col, outline=None)


def dust(c, i, t, seed="d", n=26, col=(150, 128, 96), chamber=True):
    x0, x1 = (6, FACE_X - 12) if chamber else (FACE_X + 10, W - 8)
    C.motes(c, t, x0, x1, py_of(i) + 8, gy_of(i) - 4, n=n, seed=seed, col=col, drift=13.0, fall=9.0)


# ---------------------------------------------------------------- the four tunnels
def panel_anger(c, t, i):
    """Coiled and still to 17 s, then the throw, the fists, and the cavern."""
    py, gy = py_of(i), gy_of(i)
    grit(c, i, t, n=34, seed="ga")
    hx0 = 320.0
    tremor = 1.9 * math.sin(t * 8.1) + 1.1 * math.sin(t * 3.3)
    breath = 1.4 * math.sin(t * 2.2)

    if t < 17.0:                                     # ---- coiled, motionless
        u, ang = 0.0, -22.0
        hx = hx0 + 1.0 * math.sin(t * 1.7)
        grip = (hx + 0.06 * FIG_H + tremor, gy - 0.52 * FIG_H + 0.4 * tremor)
        handF = (grip[0] + 9, grip[1] + 4)
        handB = (grip[0] - 10, grip[1] + 11)
        pickaxe(c, grip, ang, 1.0)
        miner(c, i, hx, breath, handF, handB, math.radians(6), mode="hold", actor="anger")
    elif t < 18.0:                                   # ---- the last wind-up
        e = ease_io(seg(t, 17.0, 17.9))
        hx = hx0
        grip = (hx + lerp(0.06, 0.01, e) * FIG_H, gy - lerp(0.52, 0.60, e) * FIG_H)
        handF = (grip[0] + 9, grip[1] + 4)
        handB = (grip[0] - 10, grip[1] + 11)
        pickaxe(c, grip, lerp(-22, -44, e), 1.0)
        miner(c, i, hx, breath - 5.0 * e, handF, handB, math.radians(6 - 5 * e),
              mode="wind", actor="anger")
    elif t < 18.9:                                   # ---- turns red, throws it away
        u = seg(t, 18.0, 18.9)
        hx = hx0 + 6.0 * u
        handF = (hx + 0.30 * FIG_H, gy - 0.50 * FIG_H)
        handB = (hx + 0.20 * FIG_H, gy - 0.42 * FIG_H)
        miner(c, i, hx, 0.0, handF, handB, math.radians(-4 + 8 * u), ink=RED,
              mode="throw", actor="anger")
        # the pick tumbling back over his shoulder, out of his hands
        p = (lerp(hx + 30, hx - 150, ease_out(u)), lerp(gy - 110, gy - 50, u) - 46 * math.sin(math.pi * u))
        pickaxe(c, p, -44 - 520 * ease_out(u), 1.0)
        if u < 0.6:
            bloom(c, i, hx + 6, gy - 0.55 * FIG_H, 44, RED, strength=0.7 * (1 - u / 0.6))
    elif t < 20.4:                                   # ---- charge the face
        u = ease_io(seg(t, 18.9, 20.2))
        hx = lerp(hx0 + 6.0, 404.0, u)
        walk = math.sin(t * 13.0)
        handF = (hx + 0.16 * FIG_H, gy - 0.46 * FIG_H + 4 * walk)
        handB = (hx - 0.10 * FIG_H, gy - 0.44 * FIG_H - 4 * walk)
        miner(c, i, hx, -3.0 * abs(walk), handF, handB, math.radians(16), ink=RED,
              mode="charge", actor="anger")
        if t > 19.4:
            dust(c, i, t, seed="chg", n=16, col=(120, 100, 78))
    else:                                            # ---- fists on the rock, then the cavern
        hx = 404.0
        cavern = clamp(seg(t, 27.9, 29.6))
        # punch cycle
        cyc = 0.42
        ph = (t - 20.4) / cyc
        punch = abs(math.sin(math.pi * ph)) ** 0.6
        handF = (hx + lerp(0.10, 0.34, punch) * FIG_H, gy - 0.56 * FIG_H)
        handB = (hx - 0.06 * FIG_H, gy - 0.40 * FIG_H - 6 * punch)
        lift = clamp(seg(t, 29.3, 30.4))
        if lift > 0.0:                               # both bleeding hands raise the diamond
            handF = (hx + lerp(0.34, 0.16, lift) * FIG_H, gy - lerp(0.56, 0.80, lift) * FIG_H)
            handB = (hx + lerp(-0.06, 0.10, lift) * FIG_H, gy - lerp(0.40, 0.78, lift) * FIG_H)
        miner(c, i, hx, -2.0 * punch, handF, handB,
              math.radians(lerp(20, -4, lift)), ink=RED, mode="punch", actor="anger")
        # impact accents: chips, boulders, blood, and the growing break
        for n_, tt in enumerate(STRIKES["anger"]):
            chips(c, i, FACE_X - 8, gy - 0.56 * FIG_H, t, tt, n=6, seed=("a", n_))
            spark(c, i, FACE_X - 10, gy - 0.56 * FIG_H, t, tt, rad=104, col=(255, 236, 206))
            if n_ % 4 == 0:
                boulders(c, i, FACE_X - 8, gy - 0.56 * FIG_H, t, tt, n=4, seed=("ab", n_))
            blood_mist(c, i, FACE_X - 10, gy - 0.56 * FIG_H, t, tt, clamp((t - tt) / 0.42))
        cracks(c, i, FACE_X, clamp(seg(t, 20.4, 27.9)) * 0.75, seed="ang")
        if cavern > 0.0:
            # the earth is gone: a radiant chamber, diamonds on the floor, one in his hands
            top = py + 4
            c.poly([(FACE_X - 6, top), (W, top), (W, gy + 2), (FACE_X - 6, gy + 2)],
                   fill=tuple(int(lerp(0, v, cavern)) for v in (24, 92, 106)))
            bloom(c, i, 760, gy - 86, 300, CYAN, strength=0.95 * cavern)
            bloom(c, i, 700, gy - 70, 168, CYAN_HOT, strength=0.80 * cavern)
            bloom(c, i, 560, gy - 40, 110, CYAN, strength=0.55 * cavern)
            for k in range(9):
                dx = 500 + k * 62 + 12 * math.sin(t * 1.3 + k)
                dy = gy - 12 - 8 * S.h01("dg", k)
                diamond(c, dx, dy, 7 + 5 * S.h01("dr", k), lit=cavern)
            lift2 = clamp(seg(t, 29.3, 30.6))
            if lift2 > 0.0:
                dh = 22 + 26 * lift2
                cy = gy - lerp(0.86, 1.10, lift2) * FIG_H
                bloom(c, i, hx + 12, cy, 96, CYAN_HOT, strength=0.9 * lift2)
                diamond(c, hx + 12, cy, dh, lit=1.0)
        else:
            for k in range(3):
                bloom(c, i, FACE_X - 4, gy - 0.56 * FIG_H, 30, RED,
                      strength=0.45 * clamp(math.sin(math.pi * ((t - 20.4) / cyc % 1.0))))

    impact_flash(c, i, last_strike(STRIKES["anger"], t, 0.13))
    if 18.0 <= t < 20.0:
        line(c, i, "I DON'T NEED THIS.")
    elif 20.5 <= t < 23.0:
        line(c, i, "I'LL BREAK THROUGH.")
    elif 23.2 <= t < 27.6:
        line(c, i, "I'LL SACRIFICE EVERYTHING TO WIN.", size=26)


def panel_obsession(c, t, i):
    """Too fast: frantic swings, a crimson burnout, then grinding inches behind."""
    py, gy = py_of(i), gy_of(i)
    grit(c, i, t, n=30, seed="go")
    hx = 322.0 + 6.0 * clamp(seg(t, 15.0, 32.0))
    burnout = clamp(seg(t, 11.0, 11.5)) * (1.0 - clamp(seg(t, 12.4, 13.0)))
    cyc = 0.31 if t < 15.0 else 0.62
    if t >= 11.0 and t < 12.6:                       # the body seizes: the swing stutters
        cyc = 0.31
    u, ang = 0.0, -30.0
    if t < 11.0 or t >= 12.6:
        u, _e = strike_phase(t, cyc, 0.0)
        grip = grip_for(i, u, ang, hx)
    else:
        u = 0.5
        grip = (hx + 0.03 * FIG_H + 1.6 * math.sin(t * 31.0), gy - 0.66 * FIG_H)
        ang = -44
    ink = CRIMSON if burnout > 0.35 else C.INK
    body = tuple(int(lerp(v, 226, burnout)) for v in BONE)
    handF = (grip[0] + 9, grip[1] + 4)
    handB = (grip[0] - 10, grip[1] + 11)
    tip = pickaxe(c, grip, ang, 1.0)
    if 11.0 <= t < 13.2:
        bloom(c, i, hx, gy - 0.6 * FIG_H, 76, CRIMSON, strength=0.75 * burnout)
    miner(c, i, hx, 1.6 * math.sin(t * 6.0), handF, handB,
          math.radians(9 + 5 * burnout), ink=ink, body=body, mode="swing", actor="obsession")
    for n_, t0 in enumerate(STRIKES["obsession_fast"] + STRIKES["obsession_slow"]):
        chips(c, i, tip[0], tip[1], t, t0, n=5, seed=("o", n_), life=0.4)
        spark(c, i, tip[0], tip[1], t, t0, rad=92)
    cracks(c, i, FACE_X, 0.30 * clamp(seg(t, 0.0, 32.0)) ** 0.5, seed="obs", n=3)
    dust(c, i, t, seed="ob", n=18)
    impact_flash(c, i, last_strike(STRIKES["obsession_fast"] + STRIKES["obsession_slow"], t, 0.11))
    if 1.0 <= t < 3.6:
        line(c, i, "I GOTTA BE FASTER.")
    elif 12.8 <= t < 15.4:
        line(c, i, "I'M TOO SLOW!")


def panel_discipline(c, t, i):
    """One rate it can hold: steady swings, one knee, then calm digging to the end."""
    py, gy = py_of(i), gy_of(i)
    grit(c, i, t, n=34, seed="gd")
    hx = 320.0
    kneel = clamp(seg(t, 12.4, 13.0)) * (1.0 - clamp(seg(t, 14.2, 14.9)))
    cyc = 0.95
    u, e = strike_phase(t, cyc, 0.0)
    ang = lerp(-24.0, -44.0, ease_io(u / 0.62)) if u < 0.62 else lerp(-44.0, 62.0, ease_in((u - 0.62) / 0.38))
    grip = grip_for(i, u, ang, hx)
    if kneel > 0.0:                                  # the knee goes down, the pick rests
        grip = (lerp(grip[0], hx + 0.10 * FIG_H, kneel), lerp(grip[1], gy - 0.44 * FIG_H, kneel))
        ang = lerp(ang, 44.0, kneel)
    handF = (grip[0] + 9, grip[1] + 4)
    handB = (grip[0] - 10, grip[1] + 11)
    tip = pickaxe(c, grip, ang, 1.0)
    hip_dy = -34.0 * kneel + 1.2 * math.sin(t * 2.0)
    miner(c, i, hx, hip_dy, handF, handB, math.radians(7 - 10 * kneel),
          mode="kneel" if kneel > 0.4 else "swing", actor="discipline")
    for n_, t0 in enumerate(STRIKES["discipline"]):
        chips(c, i, tip[0], tip[1], t, t0, n=4, seed=("d", n_), life=0.45, col=(126, 92, 60))
        spark(c, i, tip[0], tip[1], t, t0, rad=86)
    cracks(c, i, FACE_X, 0.42 * clamp(seg(t, 0.0, 32.0)) ** 0.55, seed="dis", n=4)
    if t > 27.0:                                     # a promise of cyan, deep in the rock
        bloom(c, i, FACE_X + 46, gy - 30, 40, CYAN, strength=0.30 * clamp(seg(t, 27.0, 31.0)))
    dust(c, i, t, seed="di", n=20)
    impact_flash(c, i, last_strike(STRIKES["discipline"], t, 0.12))
    if 1.0 <= t < 3.6:
        line(c, i, "I CAN DO THIS.")
    elif 12.6 <= t < 14.4:
        line(c, i, "BE PATIENT.")


def panel_motivation(c, t, i):
    """Inches from the diamonds: he stops, asks, drops the pick and walks away."""
    py, gy = py_of(i), gy_of(i)
    grit(c, i, t, n=28, seed="gm")
    pulse = 0.55 + 0.45 * math.sin(t * 2.4)
    # the buried gems, glowing through the rock face the whole time
    for k in range(3):
        gx = FACE_X + 54 + k * 46
        bloom(c, i, gx, gy - 34 - 6 * k, 46, CYAN, strength=(0.42 + 0.22 * pulse) * 0.9)
        diamond(c, gx, gy - 34 - 6 * k, 9 + 3 * k, lit=0.55 + 0.35 * pulse)
    hx = 320.0
    if t < 9.6:                                      # slow swings
        u, e = strike_phase(t, 1.6, 0.0)
        ang = lerp(-24.0, -44.0, ease_io(u / 0.62)) if u < 0.62 else lerp(-44.0, 62.0, ease_in((u - 0.62) / 0.38))
        grip = grip_for(i, u, ang, hx)
        handF = (grip[0] + 9, grip[1] + 4)
        handB = (grip[0] - 10, grip[1] + 11)
        tip = pickaxe(c, grip, ang, 1.0)
        miner(c, i, hx, 1.0 * math.sin(t * 1.6), handF, handB, math.radians(5),
              mode="swing", actor="motivation")
        for n_, t0 in enumerate(STRIKES["motivation"]):
            chips(c, i, tip[0], tip[1], t, t0, n=3, seed=("m", n_), life=0.5)
            spark(c, i, tip[0], tip[1], t, t0, rad=80, col=(255, 238, 208))
    elif t < 13.4:                                   # the pause: "?" then "???"
        e = ease_out(seg(t, 9.6, 10.4))
        grip = (lerp(hx + 0.34 * FIG_H, hx + 0.14 * FIG_H, e), lerp(gy - 0.50 * FIG_H, gy - 0.44 * FIG_H, e))
        ang = lerp(62, 30, e)
        handF = (grip[0] + 9, grip[1] + 4)
        handB = (grip[0] - 10, grip[1] + 11)
        pickaxe(c, grip, ang, 1.0)
        miner(c, i, hx, 1.9 * math.sin(t * 1.7) + 1.1 * math.sin(t * 3.9),
              (handF[0] + 2.4 * math.sin(t * 2.3), handF[1] + 1.8 * math.sin(t * 3.1)),
              (handB[0] - 2.0 * math.sin(t * 2.1), handB[1] + 1.6 * math.sin(t * 2.7)),
              math.radians(3), mode="hold", actor="motivation")
        if 10.2 <= t < 11.4:
            line(c, i, "?")
        elif 11.8 <= t < 13.4:
            line(c, i, "???")
    else:                                            # drops it, turns, walks into the shadows
        drop = clamp(seg(t, 13.4, 13.8))
        walk = clamp(seg(t, 13.9, 16.8))
        if drop < 1.0:                               # the pick falling to the floor
            p = (hx + lerp(0.14, 0.30, drop) * FIG_H, lerp(gy - 0.44 * FIG_H, gy - 0.06 * FIG_H, ease_in(drop)))
            pickaxe(c, p, lerp(30, 96, ease_in(drop)), 1.0)
        else:
            pickaxe(c, (hx + 0.30 * FIG_H, gy - 0.05 * FIG_H), 96, 1.0)
        x = lerp(hx, 96.0, ease_io(walk))
        fade = clamp(seg(t, 14.6, 17.4))
        body = tuple(int(lerp(v, 26, fade)) for v in BONE)
        ink = tuple(int(lerp(v, 12, fade)) for v in C.INK)
        slump = math.radians(lerp(4, 22, walk))
        step = math.sin(t * 5.2) if walk < 0.98 else 0.0
        handF = (x + 0.10 * FIG_H, gy - 0.50 * FIG_H + 3 * step)
        handB = (x - 0.12 * FIG_H, gy - 0.48 * FIG_H - 3 * step)
        if walk >= 0.98:                             # a slumped silhouette in the far shadows
            handF = (x + 0.10 * FIG_H, gy - 0.50 * FIG_H + 2.6 * math.sin(t * 1.9))
            handB = (x - 0.11 * FIG_H, gy - 0.48 * FIG_H - 2.6 * math.sin(t * 1.7))
        miner(c, i, x, 3.0 * math.sin(t * 5.2) * (1 - walk) - 6 * walk, handF, handB, slump,
              ink=ink, body=body, head_fill=tuple(int(lerp(v, 30, fade)) for v in (248, 246, 240)),
              mode="slump", actor="motivation")
    cracks(c, i, FACE_X, 0.10, seed="mot", n=2)
    dust(c, i, t, seed="mo", n=16)
    impact_flash(c, i, last_strike(STRIKES["motivation"], t, 0.12))


DRAWERS = [panel_anger, panel_obsession, panel_discipline, panel_motivation]


# ---------------------------------------------------------------- type
def line(c, i, s, size=30, colour=WHITE, y=None):
    """The panel's spoken line, over the rock face, clear of the figure and of the floor band."""
    py = py_of(i)
    c.text(1052, py + (LINE_Y if y is None else y), s, size=size, color=colour,
           anchor="rm", font=S.F_LAT, maxw=560)


def runs_centred(c, x, y, parts, size, font=S.F_LAT):
    """Words in more than one colour, centred on x. Returns the width."""
    sp = c.textw("N N", size, font) - 2 * c.textw("N", size, font)
    widths = [c.textw(t, size, font) for t, _ in parts]
    total = sum(widths) + sp * (len(parts) - 1)
    cur = x - total / 2.0
    for (txt, col), w in zip(parts, widths):
        c.text(cur, y, txt, size=size, color=col, anchor="lm", font=font)
        cur += w + sp
    return total


def header(c, t):
    if t < 29.0:
        parts = [("WHO REACHES THE", WHITE), ("DIAMONDS?", GOLD)]
        size = 50
    else:
        parts = [("WHICH ONE ARE", WHITE), ("YOU?", GOLD)]
        size = 50
    pop = 1.0 + 0.06 * math.sin(math.pi * clamp(seg(t, 29.0, 29.5)))
    runs_centred(c, W / 2.0, HEADER_H / 2.0 + 2, parts, int(size * pop))


def tags(c):
    for i, p in enumerate(PANELS):
        py = py_of(i)
        c.circle(30, py + TAG_Y + 10, 7.5, fill=p["dot"], outline=None)
        c.text(48, py + TAG_Y + 10, p["name"], size=27, color=(196, 192, 182),
               anchor="lm", font=S.F_LAT)


def draw(t):
    c = S.Canvas(S.Cam(), paper=False)
    c.set_base(BASE)
    for i, fn in enumerate(DRAWERS):
        fn(c, t, i)
    tags(c)
    header(c, t)
    return c.img


# ---------------------------------------------------------------- sound
SR = A.SR


def _env(n, a, d, s, r, dur):
    """Simple ADSR over n samples."""
    x = np.arange(n) / SR
    e = np.ones(n, dtype=np.float32) * s
    na, nd = max(1, int(a * SR)), max(1, int(d * SR))
    e[:na] = np.linspace(0, 1, na)
    if na + nd < n:
        e[na:na + nd] = np.linspace(1, s, nd)
    nr = max(1, int(r * SR))
    if nr < n:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def _saw(freq, n, detune=0.004):
    t = np.arange(n, dtype=np.float32) / SR
    out = np.zeros(n, dtype=np.float32)
    for k in (-1, 0, 1):
        f = freq * (1 + detune * k)
        ph = (t * f) % 1.0
        out += (2.0 * ph - 1.0) / 3.0
    return out


def synth_bed(dur=DUR, bpm=122.0):
    """A high-energy synthwave bed: pulsing eighths, a minor arp, kick, snare, hats."""
    n = int(dur * SR)
    out = np.zeros((2, n), dtype=np.float32)
    beat = 60.0 / bpm
    rng = np.random.default_rng(20261212)
    roots = [110.00, 110.00, 130.81, 98.00]          # A2 A2 C3 G2
    chord = {0: (220.0, 261.63, 329.63), 1: (220.0, 261.63, 329.63),
             2: (261.63, 329.63, 392.00), 3: (196.00, 246.94, 293.66)}
    # arp: sixteenths, an octave up
    step = beat / 4.0
    k = 0
    while k * step < dur:
        t0 = k * step
        i0 = int(t0 * SR)
        seg_n = int(step * 1.6 * SR)
        if i0 >= n:
            break
        seg_n = min(seg_n, n - i0)
        bar = int(t0 / (beat * 4)) % 4
        note = chord[bar][k % 3] * (2.0 if (k // 3) % 2 == 0 else 4.0)
        e = _env(seg_n, 0.004, 0.05, 0.30, 0.05, seg_n / SR)
        tone = np.sin(2 * np.pi * note * np.arange(seg_n) / SR).astype(np.float32)
        bright = 0.25 * np.sign(tone) * e
        out[0, i0:i0 + seg_n] += (tone * e) * 0.16 + bright * 0.05
        out[1, i0:i0 + seg_n] += (tone * e) * 0.16 - bright * 0.05
        k += 1
    # bass: eighths, root of the bar
    k = 0
    while k * (beat / 2.0) < dur:
        t0 = k * (beat / 2.0)
        i0 = int(t0 * SR)
        seg_n = min(int(beat / 2.0 * 1.05 * SR), n - i0)
        if seg_n <= 0:
            break
        bar = int(t0 / (beat * 4)) % 4
        e = _env(seg_n, 0.006, 0.09, 0.55, 0.04, seg_n / SR)
        out[0, i0:i0 + seg_n] += _saw(roots[bar], seg_n) * e * 0.30
        out[1, i0:i0 + seg_n] += _saw(roots[bar], seg_n) * e * 0.30
        k += 1
    # pad: one chord per bar
    for bar in range(int(dur / (beat * 4)) + 1):
        t0 = bar * beat * 4
        i0 = int(t0 * SR)
        seg_n = min(int(beat * 4.2 * SR), n - i0)
        if seg_n <= 0:
            break
        e = _env(seg_n, 0.25, 0.4, 0.7, 0.6, seg_n / SR)
        for f in chord[bar % 4]:
            out[0, i0:i0 + seg_n] += _saw(f, seg_n, 0.002) * e * 0.055
            out[1, i0:i0 + seg_n] += _saw(f * 1.002, seg_n, 0.002) * e * 0.055
    # drums
    k = 0
    while k * beat < dur:
        t0 = k * beat
        i0 = int(t0 * SR)
        if i0 < n:
            seg_n = min(int(0.30 * SR), n - i0)
            ph = np.arange(seg_n) / SR
            kick = np.sin(2 * np.pi * (52 + 92 * np.exp(-ph * 30)) * ph) * np.exp(-ph * 11)
            out[:, i0:i0 + seg_n] += kick.astype(np.float32) * 0.42
        # snare on 2 and 4
        if k % 4 in (1, 3):
            i0 = int((t0) * SR)
            seg_n = min(int(0.20 * SR), n - i0)
            if seg_n > 0:
                nz = rng.normal(0, 1, seg_n).astype(np.float32)
                body = np.sin(2 * np.pi * 190 * np.arange(seg_n) / SR).astype(np.float32)
                e = np.exp(-np.arange(seg_n) / SR * 26)
                out[0, i0:i0 + seg_n] += (0.35 * nz + 0.25 * body) * e * 0.30
                out[1, i0:i0 + seg_n] += (0.33 * nz + 0.25 * body) * e * 0.30
        # hats on the offbeat eighths
        i0 = int((t0 + beat / 2) * SR)
        if i0 < n:
            seg_n = min(int(0.05 * SR), n - i0)
            if seg_n > 0:
                nz = rng.normal(0, 1, seg_n).astype(np.float32)
                e = np.exp(-np.arange(seg_n) / SR * 90)
                out[0, i0:i0 + seg_n] += nz * e * 0.10
                out[1, i0:i0 + seg_n] += np.roll(nz, 7) * e * 0.10
        k += 1
    return out


def foley_crunch(n, power=1.0, rng=None):
    """A rock impact: a low thump under a short burst of filtered noise."""
    ph = np.arange(n) / SR
    thump = np.sin(2 * np.pi * (70 + 120 * np.exp(-ph * 26)) * ph) * np.exp(-ph * 17)
    nz = (rng.normal(0, 1, n).astype(np.float32)) if rng is not None else np.zeros(n, dtype=np.float32)
    # one-pole high-pass so the burst reads as grit, not as a hum
    hp = np.zeros(n, dtype=np.float32)
    prev = 0.0
    for i in range(n):
        hp[i] = 0.86 * (prev + nz[i] - (nz[i - 1] if i else 0.0))
        prev = hp[i]
    return (0.75 * thump + 0.55 * hp * np.exp(-ph * 34)) * power


def build_mix(path):
    n = int(DUR * SR)
    buf = synth_bed()
    rng = np.random.default_rng(4242)

    def put(t, sig, gain, pan=0.0):
        i0 = int(t * SR)
        m = min(len(sig), n - i0)
        if m <= 0:
            return
        buf[0, i0:i0 + m] += sig[:m] * gain * (1.0 - max(0.0, pan))
        buf[1, i0:i0 + m] += sig[:m] * gain * (1.0 + min(0.0, pan))

    # one crunch per landed swing, per panel, at that panel's own rate
    for t0 in STRIKES["obsession_fast"]:
        put(t0, foley_crunch(int(0.16 * SR), 1.0, rng), 0.30, pan=-0.18)
    for t0 in STRIKES["obsession_slow"]:
        put(t0, foley_crunch(int(0.16 * SR), 0.7, rng), 0.20, pan=-0.18)
    for t0 in STRIKES["discipline"]:
        put(t0, foley_crunch(int(0.16 * SR), 0.85, rng), 0.24, pan=0.18)
    for t0 in STRIKES["motivation"]:
        put(t0, foley_crunch(int(0.16 * SR), 0.6, rng), 0.18, pan=0.32)
    # ANGER: the throw, the punches, the break, the cavern
    put(18.0, foley_crunch(int(0.5 * SR), 1.3, rng), 0.42)
    for tt in STRIKES["anger"]:
        put(tt, foley_crunch(int(0.14 * SR), 1.5, rng), 0.40)
    put(27.9, foley_crunch(int(0.7 * SR), 2.0, rng), 0.60)
    # the pick hitting the floor in MOTIVATION
    put(13.72, foley_crunch(int(0.3 * SR), 0.8, rng), 0.26, pan=0.32)
    # the cavern bloom: a slow bright swell, filtered noise + stacked fifths
    i0 = int(27.9 * SR)
    seg_n = n - i0
    ph = np.arange(seg_n) / SR
    swell = np.zeros(seg_n, dtype=np.float32)
    for f, g in ((523.25, 0.16), (784.0, 0.12), (1046.5, 0.09), (1568.0, 0.05)):
        swell += (g * np.sin(2 * np.pi * f * ph + 0.6 * np.sin(2 * np.pi * 0.7 * ph))).astype(np.float32)
    att = np.clip(ph / 1.6, 0, 1) ** 1.5
    swell *= att * (0.55 + 0.45 * np.clip((ph - 1.6) / 2.0, 0, 1))
    buf[0, i0:] += swell * 0.55
    buf[1, i0:] += swell * 0.55

    peak = float(np.max(np.abs(buf))) or 1.0
    buf = buf / max(1.0, peak / 0.95)
    raw = path.replace(".wav", "_raw.wav")
    A.write_wav(raw, buf)
    A.loudnorm(raw, path, TP=-3.0)
    return path


def write_listen(wav_path, out_path):
    windows = [(0.0, 1.6, "the hook: four tunnels already working, the bed at full energy"),
               (17.9, 18.9, "the throw: does the pick leaving his hands land as a sound"),
               (27.9, 29.4, "the cavern: the bloom swell under the break-through"),
               (29.0, 31.6, "the lift: the brightest picture, and the header flipping")]
    rows = []
    for t0, t1, what in windows:
        err = subprocess.run(["ffmpeg", "-v", "info", "-ss", str(t0), "-t", str(t1 - t0), "-i", wav_path,
                              "-af", "ebur128=peak=true", "-f", "null", "-"],
                             capture_output=True, text=True).stderr
        I = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
        P = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
        rows.append(f"| {t0:.1f}-{t1:.1f} | {what} | measured {I[-1] if I else 'n/a'} LUFS, "
                    f"peak {P[-1] if P else 'n/a'} dBFS |")
    err = subprocess.run(["ffmpeg", "-v", "info", "-i", wav_path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    P = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
    body = ["# LISTEN - tunnels1 (WHO REACHES THE DIAMONDS?)", "",
            "Measured on the mix this render produced. No narration: bed and foley only.", "",
            "| Time | What to listen for | What the mix measures |", "|---|---|---|"] + rows + ["",
            f"Whole film: {I[-1] if I else 'n/a'} LUFS integrated, peak {P[-1] if P else 'n/a'} dBFS.", ""]
    open(out_path, "w", encoding="utf-8").write("\n".join(body))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--out", default="out")
    a = ap.parse_args()
    tag = "tunnels1"
    if a.stills:
        d = S.resolve_out(f"/downloads/studio/out/{tag}_stills/")
        os.makedirs(d, exist_ok=True)
        for t in [0.0, 2.0, 9.0, 11.4, 13.6, 15.0, 18.2, 21.0, 25.0, 28.6, 30.2, 31.6]:
            draw(t).save(os.path.join(d, f"t{t:05.2f}.png"))
        print(f"stills written to {d}")
        sys.exit(0)
    wav = S.resolve_out(f"{a.out}/{tag}.wav")
    mp4 = S.resolve_out(f"{a.out}/{tag}.mp4")
    sheet = S.resolve_out(f"{a.out}/{tag}_contact.jpg")
    build_mix(wav)
    S.render(draw, DUR, mp4, audio=wav, contact=sheet)
    motion_qa.make_motion_strip(mp4)
    write_listen(wav, S.resolve_out(f"{a.out}/{tag}_LISTEN.md"))
