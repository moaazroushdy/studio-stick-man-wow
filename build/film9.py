"""Stick film 9 - BOSS vs LEADER (14.0s, counter comparison, desert cart race).

v2 depth upgrade (depth-texture-3d skill): five-layer sunset desert, faceted gold
rock instead of gold balls, textured ground with pebbles <=10px, foreground rocks,
rim-lit figures, upright-squat wheel-lift. Story, counters, duration and payoff
timing unchanged from v1.
Source: mindframe-EmFCKBm33CU (14.0s, 323,054 views). Two stacked desert panels,
a metres counter above each cart. The Boss rides his gold cart while three grey
workers drag it; the Leader pulls in front, stops at 3s with a lightbulb, the crew
lifts the cart and slides three wheels under it, then all four march and roll past
to 13 metres. Verdicts at 10s: BOSS RIDES / LEADER PULLS. No end card, no cuts.
"""
import argparse
import math
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import studio as S
import audio as A
import motion_qa
from studio import (W, H, seg, lerp, ease_io, ease_out, ease_in, smooth, clamp, h01)

DUR = 14.0
FPS = 30
GROUND_T = 830
GROUND_B = 1560
SEAM = (930, 990)
H_FIG = 310.0
THIGH, SHIN = 0.235 * H_FIG, 0.225 * H_FIG
UPPER, FORE = 0.185 * H_FIG, 0.175 * H_FIG
MAX_LEG = THIGH + SHIN
ARM_LEN = UPPER + FORE
AHEAD = 25.0

WHITE = (242, 239, 233)
SOFT_WHITE = (206, 201, 193)
GREY_CORE = (198, 194, 188)
GREY_OUT = (30, 28, 26)
DARK_OUT = (20, 20, 24)
RED = (224, 36, 36)
AMBER = (232, 168, 52)
GOLD = (232, 184, 60)
WOOD = (122, 82, 46)
WOOD_DARK = (70, 46, 28)
SKY_TOP = (214, 110, 58)
SKY_MID = (238, 150, 74)
SKY_HOR = (255, 198, 118)
GND_TOP = (122, 84, 48)
GND_BOT = (88, 58, 34)
MESA = (86, 52, 34)
FAR_MESA = (168, 104, 80)
ROCK_DARK = (46, 32, 22)
CACTUS = (52, 84, 52)
ROPE = (60, 42, 26)

AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

COPY = {
    "en": dict(
        boss="BOSS", leader="LEADER", unit="METRES",
        shouts=["PULL!", "FASTER!", "PATHETIC!", "MOVE IT!"],
        v1="BOSS RIDES", v2="LEADER PULLS",
    ),
    "ar": dict(
        boss="الزعيم", leader="القائد", unit="متر",
        shouts=["شِدّ!", "أسرع!", "يا فاشل!", "اتحرّك!"],
        v1="الزعيم راكب", v2="القائد بيسحب",
    ),
}

LIB = "/home/hatch/workspace/custom-skills/studio/library/audio-library/audio"
MUSIC = os.path.join(LIB, "music/bgm-getting-it-done.mp3")
SND = dict(
    step_a=os.path.join(LIB, "kenney-impact/footstep_concrete_000.ogg"),
    step_b=os.path.join(LIB, "kenney-impact/footstep_concrete_002.ogg"),
    ding=os.path.join(LIB, "kenney-interface/confirmation_002.ogg"),
    creak=os.path.join(LIB, "kenney-impact/impactWood_heavy_000.ogg"),
    hit=os.path.join(LIB, "kenney-impact/impactWood_heavy_000.ogg"),
    soft=os.path.join(LIB, "kenney-impact/impactSoft_medium_000.ogg"),
)

SHOUT_T = [1.0, 2.0, 7.0, 12.0]
VERDICT_T = 10.0


# ---------------------------------------------------------------- scroll
def _scroll_speed(t):
    if t < 0.4:
        return 0.0
    if t < 1.0:
        return 78.0 * smooth((t - 0.4) / 0.6)
    return 88.0


_TS = np.linspace(0.0, DUR, 1401)
_SP = np.array([_scroll_speed(float(tt)) for tt in _TS])
_SCROLL = np.zeros_like(_TS)
for _i in range(1, len(_TS)):
    _SCROLL[_i] = _SCROLL[_i - 1] + 0.5 * (_SP[_i - 1] + _SP[_i]) * (_TS[_i] - _TS[_i - 1])


def scroll_at(t):
    return float(np.interp(clamp(t, 0.0, DUR), _TS, _SCROLL))


# ---------------------------------------------------------------- step schedule
_BOUNDS = [0.4]
_t = 0.4
while _t < 9.0 - 1e-9:
    _t = min(_t + 0.86, 9.0)
    _BOUNDS.append(_t)
while _t < 14.0 - 1e-9:
    _t = min(_t + 5.0 / 9.0, 14.0)
    _BOUNDS.append(_t)


def _step_at(t):
    """(n, t_n, t_n1) for the step containing t; t < 0.4 returns step 0, frac 0."""
    if t <= _BOUNDS[0]:
        return 0, _BOUNDS[0], _BOUNDS[1]
    for n in range(len(_BOUNDS) - 1):
        if _BOUNDS[n] <= t < _BOUNDS[n + 1]:
            return n, _BOUNDS[n], _BOUNDS[n + 1]
    return len(_BOUNDS) - 2, _BOUNDS[-2], _BOUNDS[-1]


def _keyfr(t, pts):
    """Piecewise-smooth keyframed scalar: pts = [(t0, v0), (t1, v1), ...]."""
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t0 <= t <= t1:
            return lerp(v0, v1, smooth(seg(t, t0, t1)))
    return pts[-1][1]


def _hip_w(t, hip_x_fn):
    return hip_x_fn(t) + scroll_at(t)


def _gait(t, hip_x_fn, ground_y):
    """World-anchored no-slip gait. Returns (footF, footB, liftF, liftB) in screen coords.

    The stance foot is planted at a fixed world position (hip world at step start +
    AHEAD) so it travels back at exactly the scroll rate. The swing foot travels in
    world space from its old plant to the next plant. Feet alternate each step.
    """
    n, t_n, t_n1 = _step_at(t)
    frac = clamp((t - t_n) / max(1e-6, t_n1 - t_n))
    # world position of the stance plant for this step
    stance_w = _hip_w(t_n, hip_x_fn) + AHEAD
    # world position where the swing foot starts (previous plant, or the braced rear foot)
    if n == 0:
        swing_from_w = hip_x_fn(_BOUNDS[0]) - 35.0
    else:
        swing_from_w = _hip_w(_BOUNDS[n - 1], hip_x_fn) + AHEAD
    swing_to_w = _hip_w(t_n1, hip_x_fn) + AHEAD
    sw_w = lerp(swing_from_w, swing_to_w, smooth(frac))
    lift = 28.0 * math.sin(math.pi * clamp(frac))
    stance = (stance_w - scroll_at(t), ground_y)
    swing = (sw_w - scroll_at(t), ground_y - lift)
    if n % 2 == 0:
        return stance, swing, 0.0, lift
    return swing, stance, lift, 0.0


# ---------------------------------------------------------------- stage
def _build_stage():
    # Layer 1 sky: three-stop sunset gradient (numpy, per panel) + haze band.
    # Layer 2 far: lighter mesas. Layer 3 mid: near mesas + fence/cactus/tent.
    arr = np.zeros((H, W, 3), dtype=np.uint8)
    for (y0, y1) in ((0, 760), (990, 1490)):
        n = y1 - y0
        ys = np.linspace(0.0, 1.0, n)[:, None]
        c0, c1, c2 = (np.array(SKY_TOP, float), np.array(SKY_MID, float),
                      np.array(SKY_HOR, float))
        grad = np.where(ys < 0.5,
                        c0[None, :] * (1 - ys * 2) + c1[None, :] * (ys * 2),
                        c1[None, :] * (1 - (ys - 0.5) * 2) + c2[None, :] * ((ys - 0.5) * 2))
        arr[y0:y1, :, :] = grad[:, None, :].astype(np.uint8)
    for (y0, y1) in ((760, 930), (1490, 1920)):
        ys = np.linspace(0.0, 1.0, y1 - y0)[:, None]
        grad = (np.array(GND_TOP, float)[None, :] * (1 - ys)
                + np.array(GND_BOT, float)[None, :] * ys).astype(np.uint8)
        arr[y0:y1, :, :] = grad[:, None, :]
    base = Image.fromarray(arr)
    d = ImageDraw.Draw(base)
    for y_hor in (760, 1490):
        # haze band on the horizon (pale warm, 50px)
        hz = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(hz).rectangle([0, y_hor - 50, W, y_hor],
                                     fill=(255, 210, 140, 70))
        base = Image.alpha_composite(base.convert("RGBA"), hz).convert("RGB")
        d = ImageDraw.Draw(base)
        # far mesas (lighter, desaturated) behind near mesas (darker)
        for (x0, x1, top) in ((40, 260, 44), (700, 980, 52)):
            d.polygon([(x0, y_hor), (x0 + 16, y_hor - top), (x1 - 16, y_hor - top),
                       (x1, y_hor)], fill=FAR_MESA)
        for (x0, x1, top) in ((60, 300, 58), (330, 620, 74), (660, 900, 62), (930, 1060, 70)):
            d.polygon([(x0, y_hor), (x0 + 18, y_hor - top), (x1 - 18, y_hor - top),
                       (x1, y_hor)], fill=MESA)
            d.polygon([(x0 + 60, y_hor - top), (x0 + 90, y_hor - top - 22),
                       (x1 - 90, y_hor - top - 22), (x1 - 60, y_hor - top)], fill=MESA)
        # mid layer: fence with rails across the horizon, a cactus, a tent, crates
        for px in range(30, W, 150):
            d.rectangle([px - 4, y_hor - 78, px + 4, y_hor], fill=(52, 34, 22))
        d.line([(0, y_hor - 62), (W, y_hor - 62)], fill=(52, 34, 22), width=3)
        d.line([(0, y_hor - 34), (W, y_hor - 34)], fill=(52, 34, 22), width=3)
        # cactus (right side, clear of the counter)
        cx0 = 985
        d.rounded_rectangle([cx0 - 9, y_hor - 118, cx0 + 9, y_hor], radius=9, fill=CACTUS)
        d.rounded_rectangle([cx0 - 34, y_hor - 88, cx0 - 16, y_hor - 66], radius=8, fill=CACTUS)
        d.rounded_rectangle([cx0 - 34, y_hor - 88, cx0 - 26, y_hor - 58], radius=7, fill=CACTUS)
        # tent (left-mid, pale triangle with a dark door)
        d.polygon([(700, y_hor), (740, y_hor - 58), (780, y_hor)], fill=(190, 160, 120))
        d.polygon([(740, y_hor), (740, y_hor - 30), (760, y_hor)], fill=(52, 34, 22))
        # crates stacked near the right fence
        d.rectangle([880, y_hor - 34, 916, y_hor], fill=(96, 64, 36))
        d.rectangle([884, y_hor - 62, 912, y_hor - 34], fill=(110, 74, 42))
        d.line([(0, y_hor), (W, y_hor)], fill=(56, 38, 24), width=3)
    d.line([(0, GROUND_T), (W, GROUND_T)], fill=(48, 34, 20), width=3)
    d.line([(0, GROUND_B), (W, GROUND_B)], fill=(48, 34, 20), width=3)
    d.rectangle([0, SEAM[0], W, SEAM[1]], fill=(6, 6, 8))
    d.line([(0, SEAM[0]), (W, SEAM[0])], fill=(140, 104, 58), width=3)
    d.line([(0, SEAM[1]), (W, SEAM[1])], fill=(140, 104, 58), width=3)
    return base


_BASE_STAGE = _build_stage()


def _dim_overlay(c, y0, y1, alpha):
    """Unlogged translucent dark overlay (drawn straight onto the pixels)."""
    if alpha <= 0.01:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).rectangle([0, y0, W, y1], fill=(8, 8, 10, int(255 * clamp(alpha))))
    c.img.paste(Image.alpha_composite(c.img.convert("RGBA"), lay).convert("RGB"), (0, 0))
    c.d = ImageDraw.Draw(c.img)


def _flash_overlay(c, y0, y1, alpha):
    """Unlogged bright flash overlay (drawn straight onto the pixels)."""
    if alpha <= 0.01:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).rectangle([0, y0, W, y1], fill=(255, 246, 210, int(255 * clamp(alpha))))
    c.img.paste(Image.alpha_composite(c.img.convert("RGBA"), lay).convert("RGB"), (0, 0))
    c.d = ImageDraw.Draw(c.img)


# ---------------------------------------------------------------- stickman
def _upper(hip, lean_deg):
    torso_l = 0.315 * H_FIG
    la = math.radians(lean_deg)
    shoulder = (hip[0] + torso_l * math.sin(la), hip[1] - torso_l * math.cos(la))
    head = (shoulder[0] + 0.125 * H_FIG * math.sin(la * 0.7),
            shoulder[1] - 0.125 * H_FIG * math.cos(la * 0.7))
    return shoulder, head


def _limb(c, a, b, w, core, out):
    c.line([a, b], w=w + 8, color=out, jitter=0)
    c.line([a, b], w=w, color=core, jitter=0)


def _stick(c, hip, shoulder, head, footF, footB, handF, handB,
           facing=1, ground_y=None, actor_id=None, mode="walk", contact_pin=None,
           core=WHITE, out=DARK_OUT, red_stripe=False):
    # v2 depth: back limbs 35-40% darker than front limbs; warm rim light on the
    # sun side (right). Grey workers stay grey, Boss/Leader stay white (L8).
    dark = tuple(int(v * 0.62) for v in core)
    kneeB, endFB = S.solve_knee_ik(hip, footB, THIGH, SHIN, facing=facing, ground_y=ground_y)
    kneeF, endFF = S.solve_knee_ik(hip, footF, THIGH, SHIN, facing=facing, ground_y=ground_y)
    elB, endHB = S.solve_elbow_ik(shoulder, handB, UPPER, FORE, facing=facing)
    elF, endHF = S.solve_elbow_ik(shoulder, handF, UPPER, FORE, facing=facing)
    # back leg, back arm, torso, head, front leg, front arm
    _limb(c, hip, kneeB, 14, dark, out)
    _limb(c, kneeB, endFB, 14, dark, out)
    _limb(c, shoulder, elB, 12, dark, out)
    _limb(c, elB, endHB, 12, dark, out)
    _limb(c, hip, shoulder, 16, core, out)
    # rim light: warm line offset toward the sun (upper right) along the torso
    c.line([(hip[0] + 9, hip[1]), (shoulder[0] + 9, shoulder[1])],
           w=3, color=(255, 208, 140), jitter=0)
    c.circle(head[0] + 8, head[1] - 8, 6, fill=(255, 226, 170), outline=None)
    if red_stripe:
        mx, my = (hip[0] + shoulder[0]) / 2, (hip[1] + shoulder[1]) / 2
        dx, dy = shoulder[0] - hip[0], shoulder[1] - hip[1]
        L = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L, dx / L
        c.line([(mx - nx * 14, my - ny * 14), (mx + nx * 14, my + ny * 14)],
               w=9, color=RED, jitter=0)
    c.circle(head[0], head[1], 0.088 * H_FIG, fill=core, outline=out, width=4)
    _limb(c, hip, kneeF, 14, core, out)
    _limb(c, kneeF, endFF, 14, core, out)
    _limb(c, shoulder, elF, 12, core, out)
    _limb(c, elF, endHF, 12, core, out)
    c.circle(endHF[0], endHF[1], 6, fill=core, outline=out, width=2)
    c.circle(endHB[0], endHB[1], 6, fill=core, outline=out, width=2)
    if actor_id and ground_y is not None and hasattr(c, "log_kinematics"):
        c.log_kinematics(actor_id, {
            "ground_y": ground_y, "mode": mode, "max_leg": MAX_LEG,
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
    return dict(kneeF=kneeF, kneeB=kneeB, footF=endFF, footB=endFB,
                handF=endHF, handB=endHB)


# ---------------------------------------------------------------- choreography
def _heave(t, i):
    """Rhythmic pull strain: lean oscillates, hip bobs +/-2 px.

    Pull (0-3s): +/-7 deg at 1.75 Hz — the opening motion carrier (without it the
    braced stance is still for the first 0.4 s while the scroll ramps from 0 and
    the gate reads first motion late). Lift (5-7.5s): +/-5 deg at 1.5 Hz strain.
    """
    if t < 3.0:
        ph = 2.0 * math.pi * 1.75 * t + i * 0.9
        return 7.0 * math.sin(ph), 2.0 * math.sin(ph)
    if 5.0 <= t < 7.5:
        ph = 2.0 * math.pi * 1.5 * (t - 5.0) + i * 0.9
        return 5.0 * math.sin(ph), 2.0 * math.sin(ph)
    return 0.0, 0.0


def _march_bob(t):
    """Hip bob in step with the march (9-13s): +/-3 px, highest mid-step."""
    if t < 9.0 or t >= 13.0:
        return 0.0
    _n, t_n, t_n1 = _step_at(t)
    frac = clamp((t - t_n) / max(1e-6, t_n1 - t_n))
    return 3.0 * math.cos(2.0 * math.pi * clamp(frac))


def _cart_top_cx(t):
    return 620.0 + 20.0 * smooth(seg(t, 0.0, 13.0))


def _cart_bot_cx(t):
    if t < 9.0:
        return 430.0
    return 430.0 + 270.0 * smooth(seg(t, 9.0, 13.0))


def _bed_rise(t):
    return 56.0 * (smooth(seg(t, 5.0, 6.0)) - smooth(seg(t, 7.0, 8.0)))


def _leader_x(t):
    return _keyfr(t, [(0.0, 90.0), (3.0, 100.0), (3.5, 100.0), (5.5, 290.0),
                      (7.5, 290.0), (8.5, 300.0), (9.0, 300.0), (13.0, 570.0), (14.0, 570.0)])


def _leader_hip_h(t):
    # v2: upright squat — hip floor 80px (was 68), torso stays up, hands reach the rim
    return _keyfr(t, [(0.0, 126.0), (3.0, 126.0), (3.5, 130.0), (4.8, 120.0),
                      (5.4, 80.0), (7.2, 80.0), (8.2, 118.0), (9.0, 118.0), (14.0, 118.0)])


def _leader_lean(t):
    return _keyfr(t, [(0.0, 25.0), (3.0, 25.0), (3.5, 5.0), (4.8, 15.0),
                      (5.4, 18.0), (7.2, 18.0), (8.2, 20.0), (9.0, 20.0), (14.0, 20.0)])


def _crew_x(i, t):
    tab = {
        0: [(0.0, 160.0), (3.0, 165.0), (3.5, 165.0), (5.5, 360.0), (7.0, 360.0),
            (9.0, 540.0), (13.0, 810.0), (14.0, 810.0)],
        1: [(0.0, 230.0), (3.0, 235.0), (3.5, 235.0), (5.5, 500.0), (7.0, 500.0),
            (9.0, 600.0), (13.0, 870.0), (14.0, 870.0)],
        2: [(0.0, 300.0), (3.0, 305.0), (3.5, 305.0), (5.5, 570.0), (7.0, 570.0),
            (9.0, 660.0), (13.0, 930.0), (14.0, 930.0)],
    }[i]
    return _keyfr(t, tab)


def _crew_hip_h(t):
    # v2: upright squat — hip floor 80px (was 70)
    return _keyfr(t, [(0.0, 122.0), (3.0, 122.0), (3.5, 126.0), (4.8, 118.0),
                      (5.4, 80.0), (7.2, 80.0), (8.2, 118.0), (9.0, 118.0), (14.0, 118.0)])


def _crew_lean(t):
    return _keyfr(t, [(0.0, 25.0), (3.0, 25.0), (3.5, 8.0), (4.8, 15.0),
                      (5.4, 18.0), (7.2, 18.0), (8.2, 20.0), (9.0, 20.0), (14.0, 20.0)])


def _top_worker_x(i, t):
    base = (320.0, 400.0, 480.0)[i]
    return base + 20.0 * smooth(seg(t, 0.0, 13.0))


def _top_worker_hip_h(i, t):
    h = 124.0
    if i == 1:  # middle worker collapses 6-7s, recovers by 8s
        h -= 36.0 * smooth(seg(t, 6.0, 6.5)) * (1.0 - smooth(seg(t, 7.0, 8.0)))
    return h


def _counter_top(t):
    return min(8, int(math.floor(8.0 * seg(t, 0.0, 13.0) + 1e-9)))


def _counter_bot(t):
    if t < 2.0:
        return min(1, int(math.floor(1.0 * seg(t, 0.0, 2.0) + 1e-9)))
    if t < 9.0:
        return 1
    return min(13, 2 + int(math.floor(11.0 * seg(t, 9.0, 13.0) + 1e-9)))


# wheels: slide in from the right, then roll with the cart
_WHEEL_R = 28.0
_WHEEL_TGT = (-60.0, 0.0, 60.0)


def _wheel_x(i, t):
    tgt = _cart_bot_cx(t) + _WHEEL_TGT[i]
    a, b = 4.0 + i * 0.7, 5.5 + i * 0.7
    if t < a:
        return 1150.0 + i * 45.0
    return lerp(1150.0 + i * 45.0, tgt, smooth(seg(t, a, b)))


_WT = np.linspace(0.0, DUR, 1401)
_WROT = []
for _i in range(3):
    _xs = np.array([_wheel_x(_i, float(tt)) for tt in _WT])
    _rot = np.zeros_like(_WT)
    for _k in range(1, len(_WT)):
        _rot[_k] = _rot[_k - 1] + (abs(_xs[_k] - _xs[_k - 1]) + (_SCROLL[_k] - _SCROLL[_k - 1])) / _WHEEL_R * (180.0 / math.pi)
    _WROT.append(_rot)


def _wheel_rot(i, t):
    return float(np.interp(clamp(t, 0.0, DUR), _WT, _WROT[i]))


def _boulder_x(t):
    return 60.0 + 15.0 * t


def _boulder_rot(t):
    return (15.0 * t + scroll_at(t)) / 55.0 * (180.0 / math.pi)

# ---------------------------------------------------------------- draw
def _draw_cart(c, cx, bed_top, wheels=None, gold=True, t=0.0):
    # skid rails or wheels under the bed
    if wheels is None:
        c.rect(cx - 95, GROUND_T - 8, 190, 8, fill=WOOD_DARK, outline=(30, 20, 12), width=2)
    else:
        # front handle post + rear push bar (the pushers grip these at waist height)
        c.line([(cx - 90, GROUND_B - 40), (cx - 90, GROUND_B - 110)], w=6, color=WOOD_DARK, jitter=0)
        c.line([(cx - 105, GROUND_B - 110), (cx - 75, GROUND_B - 110)], w=6, color=WOOD_DARK, jitter=0)
        c.line([(cx + 85, GROUND_B - 40), (cx + 110, GROUND_B - 110)], w=5, color=WOOD_DARK, jitter=0)
        c.line([(cx + 85, GROUND_B - 40), (cx + 200, GROUND_B - 110)], w=5, color=WOOD_DARK, jitter=0)
        c.line([(cx + 60, GROUND_B - 110), (cx + 235, GROUND_B - 110)], w=7, color=WOOD_DARK, jitter=0)
    # bed
    c.rect(cx - 90, bed_top, 180, 40, fill=WOOD, outline=WOOD_DARK, width=3)
    c.line([(cx - 90, bed_top + 13), (cx + 90, bed_top + 13)], w=2, color=WOOD_DARK, jitter=0)
    c.line([(cx - 90, bed_top + 27), (cx + 90, bed_top + 27)], w=2, color=WOOD_DARK, jitter=0)
    c.rect(cx - 66, bed_top, 5, 40, fill=WOOD_DARK)
    c.rect(cx + 61, bed_top, 5, 40, fill=WOOD_DARK)
    # v2: faceted gold rock on the sled, not a pile of gold coins
    if gold:
        _draw_gold_rock(c, cx, bed_top, t)
    # wheels
    if wheels:
        for (wx, wy, rot) in wheels:
            c.circle(wx, wy, _WHEEL_R, fill=(90, 62, 32), outline=(30, 20, 12), width=3)
            c.circle(wx, wy, _WHEEL_R - 4, fill=(150, 104, 52))
            for k in range(3):
                a = math.radians(rot + k * 120.0)
                c.line([(wx, wy), (wx + 21 * math.cos(a), wy + 21 * math.sin(a))],
                       w=5, color=(90, 62, 32), jitter=0)
            # asymmetric marker dot so the spin reads
            a = math.radians(rot + 40.0)
            c.circle(wx + 13 * math.cos(a), wy + 13 * math.sin(a), 4, fill=(255, 220, 130), outline=None)
            c.circle(wx, wy, 7, fill=(60, 40, 20))


def _draw_sun(c, x, y, dim_u, pulse):
    # v2: sun = bright core inside a Gaussian-blurred glow (depth-texture-3d L2).
    # Never a flat disc: core r=52, mid glow r=90, outer glow r=150, blur 34.
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    gr = 150 + 8 * math.sin(pulse)
    ld.ellipse([x - gr, y - gr, x + gr, y + gr], fill=(250, 200, 120, 90))
    ld.ellipse([x - 90, y - 90, x + 90, y + 90], fill=(252, 214, 140, 130))
    lay = lay.filter(ImageFilter.GaussianBlur(34))
    c.img.paste(Image.alpha_composite(c.img.convert("RGBA"), lay).convert("RGB"), (0, 0))
    c.d = ImageDraw.Draw(c.img)
    r = 52 + 3 * math.sin(pulse)
    glow = (250, 220, 150) if dim_u < 0.5 else (214, 176, 96)
    core = (255, 240, 190) if dim_u < 0.5 else (228, 196, 116)
    c.circle(x, y, r + 26, fill=glow, outline=None)
    c.circle(x, y, r, fill=core, outline=(214, 176, 96), width=2)


def _ground_pebbles(c, t, y0, y1, count, low_contrast=False):
    # v2: pebbles are texture — radius 3-10px, never over 12px, low contrast.
    # The old bright cream pebbles (210,170,110) were the loudest thing in frame.
    sc = scroll_at(t)
    for k in range(count):
        r = 3 + 7 * h01(k, "peb")
        bx = h01(k, "pbx") * 1240.0
        by = y0 + h01(k, "pby") * (y1 - y0)
        x = (bx - sc) % 1240.0 - 80.0
        if low_contrast:
            col = (58, 40, 24) if k % 2 else (104, 72, 44)
        else:
            col = (52, 36, 22) if k % 3 == 0 else ((118, 84, 52) if k % 3 == 1 else (158, 116, 70))
        c.circle(x, by, r, fill=col, outline=None)


def _birds(c, t, y0, y1):
    # v2: two small dark bird silhouettes crossing each sky, 14s crossing,
    # flap bob 3px at 2Hz. Honest motion carrier in an otherwise static sky.
    for k in range(2):
        bx = -60 + (1200.0 * ((t + k * 7.0) / 14.0))
        by = y0 + 90 + k * 70 + 3.0 * math.sin(2.0 * math.pi * 2.0 * t + k)
        w = 14
        c.line([(bx - w, by - 5), (bx, by), (bx + w, by - 5)], w=3,
               color=(60, 40, 28), jitter=0)


def _ground_streaks(c, t, y0, y1, count):
    # v2: brush-stroke ground grain — short horizontal streaks, scrolling with the ground.
    sc = scroll_at(t)
    for k in range(count):
        bx = h01(k, "stx") * 1240.0
        by = y0 + h01(k, "sty") * (y1 - y0)
        x = (bx - sc) % 1240.0 - 80.0
        ln = 30 + 40 * h01(k, "stl")
        col = (110, 78, 48) if k % 2 else (66, 46, 28)
        c.line([(x, by), (x + ln, by)], w=4, color=col, jitter=0)


def _foreground_rocks(c, t, y0, y1):
    # v2: layer 5 foreground — dark faceted rocks in the near ground band,
    # 180px+ below the figures' feet line, scrolling at 1.5x (parallax).
    sc = scroll_at(t)
    for k in range(3):
        bx = h01(k, "fgx") * 1240.0
        x = (bx - sc * 1.5) % 1240.0 - 80.0
        w = 110 + 40 * h01(k, "fgw")
        hgt = 52 + 20 * h01(k, "fgh")
        yb = y1 - 4
        pts = [(x, yb), (x + 8, yb - hgt), (x + w * 0.45, yb - hgt - 10),
               (x + w * 0.8, yb - hgt * 0.6), (x + w, yb)]
        c.poly(pts, fill=ROCK_DARK, outline=(28, 20, 14), width=3)
        c.line([(x + w * 0.45, yb - hgt - 10), (x + w * 0.5, yb - 6)],
               w=2, color=(70, 50, 34), jitter=0)
        c.line([(x + 8, yb - hgt), (x + w * 0.45, yb - hgt - 10)],
               w=3, color=(200, 160, 110), jitter=0)


def _draw_gold_rock(c, cx, bed_top, t):
    # v2: the load is a faceted rock studded with gold crystals (depth-texture-3d L5).
    # Gold balls / coin piles are refused; crystals have light + mid facets + sparkles.
    # v2b: rock enlarged to 260px wide (source rock dominates the panel) with bright
    # sun-lit facets — a large high-contrast moving area, which is what the
    # calibrated motion measure counts. A small grey rock on brown ground is camouflage.
    top = bed_top - 95
    pts = [(cx - 130, bed_top + 38), (cx - 124, bed_top - 42), (cx - 66, bed_top - 82),
           (cx + 2, top), (cx + 78, bed_top - 68), (cx + 126, bed_top - 24),
           (cx + 130, bed_top + 38)]
    c.poly(pts, fill=(122, 110, 94), outline=(34, 30, 26), width=3)
    ccx, ccy = cx, bed_top - 24
    for (vx, vy) in pts[:-1]:
        c.line([(ccx, ccy), (vx, vy)], w=2, color=(78, 70, 60), jitter=0)
    c.poly([(cx - 124, bed_top - 42), (cx - 66, bed_top - 82), (ccx, ccy)],
           fill=(185, 168, 138), outline=None)
    c.poly([(cx + 2, top), (cx + 78, bed_top - 68), (ccx, ccy)],
           fill=(185, 168, 138), outline=None)
    # warm sun-lit top edge
    c.line([(cx - 66, bed_top - 82), (cx + 2, top), (cx + 78, bed_top - 68)],
           w=3, color=(255, 210, 150), jitter=0)
    crystals = [(-88, -38, 22), (-38, -58, 24), (18, -44, 22),
                (72, -52, 20), (-62, -10, 18), (4, -16, 20),
                (52, -8, 16), (-14, -30, 15), (92, -28, 14)]
    for j, (dx, dy, r) in enumerate(crystals):
        gx, gy = cx + dx, bed_top + dy
        c.poly([(gx, gy - r), (gx + r * 0.7, gy), (gx, gy + r), (gx - r * 0.7, gy)],
               fill=GOLD, outline=(120, 90, 20), width=2)
        c.poly([(gx, gy - r), (gx + r * 0.7, gy), (gx, gy)],
               fill=(255, 226, 120), outline=None)
        # sparkle glint, pulsing, never all at once
        pu = 0.5 + 0.5 * math.sin(2.0 * math.pi * 0.7 * t + j * 2.1)
        ln = 8 + 10 * pu
        c.line([(gx - ln, gy - r - 6), (gx + ln, gy - r - 6)], w=2,
               color=(255, 240, 170), jitter=0)
        c.line([(gx, gy - r - 6 - ln), (gx, gy - r - 6 + ln)], w=2,
               color=(255, 240, 170), jitter=0)


def _dust_motes(c, t, y0, y1, n, seed):
    for k in range(n):
        x = (h01(k, seed) * 1080.0 + 22.0 * t) % 1080.0
        y = y0 + h01(k, seed + "y") * (y1 - y0) + 9.0 * math.sin(2.0 * t + k * 1.7)
        c.circle(x, y, 3.5, fill=(200, 170, 120), outline=None)


def _foot_puffs(c, t, hip_x_fn, ground_y, color=(206, 176, 128)):
    big = 2.2 if t >= 9.0 else 1.0  # the march kicks up more dust
    for n in range(len(_BOUNDS) - 1):
        tb = _BOUNDS[n]
        if t < tb or t - tb > 0.7:
            continue
        age = t - tb
        wx = _hip_w(tb, hip_x_fn) + AHEAD
        x = wx - scroll_at(t)
        r = (4 + 10 * age) * big
        c.circle(x, ground_y - 3, r, fill=color, outline=None)


def make_draw(lang):
    txt = COPY[lang]
    ar = lang == "ar"

    def fmt_num(v):
        s = str(v)
        return s.translate(AR_DIGITS) if ar else s

    def draw(t):
        c = S.Canvas(S.Cam(), paper=False)
        c.set_base(_BASE_STAGE)
        c.ground_scroll_x = scroll_at(t)
        verdict_u = smooth(seg(t, VERDICT_T, VERDICT_T + 0.5))
        sc = scroll_at(t)

        # ---- suns + birds (sky life)
        _draw_sun(c, 860, 170, verdict_u, 1.4 * t)
        _draw_sun(c, 860, 1160, verdict_u, 1.4 * t + 1.3)
        _birds(c, t, 60, 700)
        _birds(c, t, 1050, 1450)

        # ---- scrolling ground texture
        _ground_pebbles(c, t, 765, 925, 130)
        _ground_pebbles(c, t, 1500, 1600, 120)
        _ground_pebbles(c, t, 1640, 1900, 50, low_contrast=True)
        _ground_streaks(c, t, 770, 920, 40)
        _ground_streaks(c, t, 1500, 1900, 40)
        _dust_motes(c, t, 60, 700, 24, "mt")
        _dust_motes(c, t, 1050, 1450, 24, "mb")

        # ---- boulder (rolling prop, top panel) — drawn behind the workers
        bx = _boulder_x(t)
        c.morph_stone(bx, GROUND_T, 110, 0.9, _boulder_rot(t), tag="boulder", motion="roll")

        # ---- TOP PANEL: workers + cart + Boss
        top_cx = _cart_top_cx(t)
        top_bed = GROUND_T - 40
        # rope from cart front to the pullers' chests
        rope_pts = []
        for i in range(3):
            hx = _top_worker_x(i, t)
            hl, hd_y = _heave(t, i)
            hip = (hx, GROUND_T - _top_worker_hip_h(i, t) + hd_y)
            sh, _hd = _upper(hip, 25.0 + hl)
            rope_pts.append((hx + 20, sh[1] + 35))
        c.line([(top_cx - 90, top_bed + 4)] + rope_pts, w=4, color=ROPE, jitter=0)
        # workers
        for i in range(3):
            hx = _top_worker_x(i, t)
            hh = _top_worker_hip_h(i, t)
            hl, hd_y = _heave(t, i)
            hip = (hx, GROUND_T - hh + hd_y)
            sh, hd = _upper(hip, 25.0 + hl if i != 1 else 25.0 + hl + 18.0 * smooth(seg(t, 6.0, 6.5)) * (1.0 - smooth(seg(t, 7.0, 8.0))))
            footF, footB, liftF, liftB = _gait(t, lambda tt, i=i: _top_worker_x(i, tt), GROUND_T)
            c.shadow_oval(hx - 48, GROUND_T + 3, 95, ry=7, alpha=90)
            c.shadow_oval(hx, GROUND_T + 3, 48, ry=8, alpha=150)
            # hands on the rope at chest height
            handF = (hx + 25, sh[1] + 35)
            handB = (hx + 5, sh[1] + 55)
            pin = handF if t < 13.0 else None
            if i == 1 and 6.0 <= t <= 8.0:
                # collapsing: front hand goes to the front knee
                kneeF, _ = S.solve_knee_ik(hip, footF, THIGH, SHIN, facing=1, ground_y=GROUND_T)
                handF = (kneeF[0] + 10, kneeF[1] - 5)
                handB = (hx - 10, sh[1] + 60)
                pin = None
            _stick(c, hip, sh, hd, footF, footB, handF, handB, facing=1,
                   ground_y=GROUND_T, actor_id=("tw%d" % i), mode="walk",
                   contact_pin=pin, core=GREY_CORE, out=GREY_OUT)
            _foot_puffs(c, t, lambda tt, i=i: _top_worker_x(i, tt), GROUND_T)
        # top cart + Boss
        _draw_cart(c, top_cx, top_bed, t=t)
        # v2: Boss sits on the faceted rock top (rock top is bed_top-95)
        boss_hip = (top_cx + 30, top_bed - 132)
        boss_sh, boss_hd = _upper(boss_hip, -8.0)
        boss_footF = (top_cx - 12, top_bed - 88)
        boss_footB = (top_cx + 68, top_bed - 82)
        # Boss idle: breathing + head turns; shout gesture when a shout is live
        shout_live = any(t0 <= t < t0 + 0.9 for t0 in SHOUT_T)
        bob = 3.0 * math.sin(2.2 * t)
        boss_sh = (boss_sh[0], boss_sh[1] + bob)
        boss_hd = (boss_hd[0] + 6 * math.sin(0.9 * t), boss_hd[1] + bob)
        if shout_live:
            handF = (boss_sh[0] - 70, boss_hd[1] - 30)
            handB = (boss_sh[0] + 30, boss_sh[1] + 45)
        else:
            handF = (boss_sh[0] - 25, boss_sh[1] + 55)
            handB = (boss_sh[0] + 35, boss_sh[1] + 50)
        _stick(c, boss_hip, boss_sh, boss_hd, boss_footF, boss_footB, handF, handB,
               facing=1, ground_y=GROUND_T, actor_id="boss", mode="sit",
               core=WHITE, out=DARK_OUT, red_stripe=True)
        # shouts above the Boss
        for k, t0 in enumerate(SHOUT_T):
            if t0 <= t < t0 + 0.9:
                pop = ease_out(seg(t, t0, t0 + 0.15))
                c.text(top_cx + 30, 530, txt["shouts"][k], size=48 * (0.8 + 0.2 * pop),
                       color=RED, anchor="mm", font=fnt(txt["shouts"][k]))

        # ---- BOTTOM PANEL: Leader + crew + cart
        bot_cx = _cart_bot_cx(t)
        rise = _bed_rise(t)
        bot_bed = GROUND_B - 40 - rise
        # rope: taut 0-3s, slack 3-9s, gone after
        if t < 3.0:
            rope_pts = []
            for k, hx_fn in enumerate((_leader_x, lambda tt: _crew_x(0, tt),
                                       lambda tt: _crew_x(1, tt), lambda tt: _crew_x(2, tt))):
                hx = hx_fn(t)
                hl, hd_y = _heave(t, k)
                hh = _leader_hip_h(t) if k == 0 else _crew_hip_h(t)
                hip = (hx, GROUND_B - hh + hd_y)
                sh, _hd = _upper(hip, 25.0 + hl)
                rope_pts.append((hx + 20, sh[1] + 35))
            c.line([(bot_cx - 90, bot_bed + 4)] + rope_pts, w=4, color=ROPE, jitter=0)
        elif t < 9.0:
            sag = 30.0 * smooth(seg(t, 3.0, 3.6))
            c.line([(bot_cx - 90, bot_bed + 4), (bot_cx - 160, GROUND_B - 20 + sag),
                    (bot_cx - 260, GROUND_B - 6)], w=4, color=ROPE, jitter=0)
        # wheels
        wheels = [( _wheel_x(i, t), GROUND_B - _WHEEL_R, _wheel_rot(i, t)) for i in range(3)]
        _draw_cart(c, bot_cx, bot_bed, wheels=wheels, t=t)
        # crew
        for i in range(3):
            hx = _crew_x(i, t)
            hh = _crew_hip_h(t)
            lean = _crew_lean(t)
            hl, hd_y = _heave(t, i + 1)
            hip = (hx, GROUND_B - hh + hd_y + _march_bob(t))
            sh, hd = _upper(hip, lean + hl)
            footF, footB, liftF, liftB = _gait(t, lambda tt, i=i: _crew_x(i, tt), GROUND_B)
            c.shadow_oval(hx - 48, GROUND_B + 3, 95, ry=7, alpha=90)
            c.shadow_oval(hx, GROUND_B + 3, 48, ry=8, alpha=150)
            mode = "walk"
            pin = None
            if t < 3.0:
                handF = (hx + 25, sh[1] + 35)
                handB = (hx + 5, sh[1] + 55)
                pin = handF
                mode = "push"
            elif t < 5.0:
                handF = (sh[0] + 20, sh[1] + 85)
                handB = (sh[0] - 15, sh[1] + 90)
            elif t < 7.5:
                # lifting: hands reach down to the bed rim as the squat deepens
                rim_x = bot_cx + (-70, 70, 130)[i]
                rimF = (rim_x, bot_bed)
                rimB = (rim_x + 18, bot_bed + 6)
                walkF = (sh[0] + 20, sh[1] + 85)
                walkB = (sh[0] - 15, sh[1] + 90)
                u = smooth(seg(t, 5.0, 5.4))
                handF = (lerp(walkF[0], rimF[0], u), lerp(walkF[1], rimF[1], u))
                handB = (lerp(walkB[0], rimB[0], u), lerp(walkB[1], rimB[1], u))
                pin = handF if 5.4 <= t <= 7.2 else None
                mode = "walk"
            else:
                # pushing: hands on the rear push bar, reached over 7.5-9s
                rimF = (bot_cx + (-70, 70, 130)[i], bot_bed)
                barF = (hx, GROUND_B - 110)
                barB = (hx - 15, GROUND_B - 100)
                u = smooth(seg(t, 7.5, 9.0))
                handF = (lerp(rimF[0], barF[0], u), lerp(rimF[1], barF[1], u))
                handB = (lerp(rimF[0] + 18, barB[0], u), lerp(rimF[1] + 6, barB[1], u))
                pin = handF if t >= 9.0 else None
                mode = "walk"
            _stick(c, hip, sh, hd, footF, footB, handF, handB, facing=1,
                   ground_y=GROUND_B, actor_id=("w%d" % i), mode=mode,
                   contact_pin=pin, core=GREY_CORE, out=GREY_OUT)
            _foot_puffs(c, t, lambda tt, i=i: _crew_x(i, tt), GROUND_B)
        # Leader (the doer)
        lx = _leader_x(t)
        lh = _leader_hip_h(t)
        lean = _leader_lean(t)
        hl, hd_y = _heave(t, 0)
        hip = (lx, GROUND_B - lh + hd_y + _march_bob(t))
        sh, hd = _upper(hip, lean + hl)
        footF, footB, liftF, liftB = _gait(t, _leader_x, GROUND_B)
        c.shadow_oval(lx - 48, GROUND_B + 3, 95, ry=7, alpha=90)
        c.shadow_oval(lx, GROUND_B + 3, 48, ry=8, alpha=150)
        mode = "push" if t < 3.0 else "walk"
        pin = None
        if t < 3.0:
            handF = (lx + 25, sh[1] + 35)
            handB = (lx + 5, sh[1] + 55)
            pin = handF if 0.3 <= t else None
        elif t < 3.5:
            # thinking: front hand to chin, back hand on hip
            handF = (hd[0] - 5, hd[1] + 25)
            handB = (hip[0] + 35, hip[1] - 10)
            mode = "stand"
        elif t < 5.0:
            handF = (sh[0] + 20, sh[1] + 85)
            handB = (sh[0] - 15, sh[1] + 90)
        elif t < 7.5:
            # lifting: front hand reaches down to the bed rim as the squat deepens
            rimF = (bot_cx - 140, bot_bed)
            rimB = (bot_cx - 122, bot_bed + 6)
            walkF = (sh[0] + 20, sh[1] + 85)
            walkB = (sh[0] - 15, sh[1] + 90)
            u = smooth(seg(t, 5.0, 5.4))
            handF = (lerp(walkF[0], rimF[0], u), lerp(walkF[1], rimF[1], u))
            handB = (lerp(walkB[0], rimB[0], u), lerp(walkB[1], rimB[1], u))
            pin = handF if 5.4 <= t <= 7.2 else None
        else:
            # pushing: front hand on the cart's front handle, reached over 7.5-9s
            rimF = (bot_cx - 140, bot_bed)
            gripF = (bot_cx - 90, GROUND_B - 110)
            gripB = (bot_cx - 105, GROUND_B - 100)
            u = smooth(seg(t, 7.5, 9.0))
            handF = (lerp(rimF[0], gripF[0], u), lerp(rimF[1], gripF[1], u))
            handB = (lerp(rimF[0] + 18, gripB[0], u), lerp(rimF[1] + 6, gripB[1], u))
            pin = handF if t >= 9.0 else None
        _stick(c, hip, sh, hd, footF, footB, handF, handB, facing=1,
               ground_y=GROUND_B, actor_id="doer", mode=mode,
               contact_pin=pin, core=WHITE, out=DARK_OUT)
        _foot_puffs(c, t, _leader_x, GROUND_B)
        # lightbulb over the Leader's head at 3s
        if 2.9 <= t < 3.6:
            glow_u = 1.0 - smooth(seg(t, 3.3, 3.6))
            bx, by = hd[0] + 10, hd[1] - 62
            c.circle(bx, by, 30 + 8 * glow_u, fill=(250, 220, 130), outline=None)
            c.circle(bx, by, 18, fill=(255, 240, 170), outline=(214, 176, 96), width=3)
            c.line([(bx - 8, by + 18), (bx + 8, by + 18)], w=4, color=(120, 90, 20), jitter=0)
            c.line([(bx - 5, by + 24), (bx + 5, by + 24)], w=4, color=(120, 90, 20), jitter=0)
            c.line([(bx, by + 24), (bx, by + 34)], w=4, color=(120, 90, 20), jitter=0)
            if t < 3.2:
                # bright flash: the source's hard cut at 3.03s
                _flash_overlay(c, 990, 1920, 0.35 * (1.0 - smooth(seg(t, 3.0, 3.2))))

        # ---- foreground layer (layer 5): dark rocks, 180px+ below the feet line
        _foreground_rocks(c, t, 840, 930)
        _foreground_rocks(c, t, 1800, 1920)

        # ---- labels + counters (standalone digit texts for the scorecard)
        c.text(40, 48, txt["boss"], size=46, color=RED, anchor="lm", font=fnt(txt["boss"]))
        c.text(930, 48, fmt_num(_counter_top(t)), size=44, color=WHITE, anchor="rm",
               font=fnt(fmt_num(_counter_top(t))))
        c.text(945, 48, txt["unit"], size=24, color=SOFT_WHITE, anchor="lm", font=fnt(txt["unit"]))
        c.text(40, 1038, txt["leader"], size=46, color=AMBER, anchor="lm", font=fnt(txt["leader"]))
        c.text(930, 1038, fmt_num(_counter_bot(t)), size=44, color=WHITE, anchor="rm",
               font=fnt(fmt_num(_counter_bot(t))))
        c.text(945, 1038, txt["unit"], size=24, color=SOFT_WHITE, anchor="lm", font=fnt(txt["unit"]))

        # ---- verdicts (10-14s) over a dimmed stage, throbbing at 1 Hz
        if t >= VERDICT_T:
            throb = 0.05 * math.sin(2.0 * math.pi * 1.0 * (t - VERDICT_T))
            _dim_overlay(c, 0, 930, (0.22 + throb) * verdict_u)
            _dim_overlay(c, 990, 1920, (0.22 + throb) * verdict_u)
            pop = ease_out(seg(t, VERDICT_T, VERDICT_T + 0.3))
            pulse = 1.0 + 0.08 * (0.5 - 0.5 * math.cos(2.0 * math.pi * 1.0 * (t - VERDICT_T)))
            c.text(540, 880, txt["v1"], size=54 * (0.85 + 0.15 * pop) * pulse, color=RED,
                   anchor="mm", font=fnt(txt["v1"]))
            c.text(540, 1120, txt["v2"], size=54 * (0.85 + 0.15 * pop) * pulse, color=AMBER,
                   anchor="mm", font=fnt(txt["v2"]))
        return c.img

    return draw


def fnt(s):
    return S.F_LAT if s.isascii() else S.F_ARB


def cues():
    out = []
    for n, tb in enumerate(_BOUNDS[:-1]):
        if tb < 0.4 or tb > 13.9:
            continue
        out.append(dict(t=tb, f=SND["step_a" if n % 2 == 0 else "step_b"], g=0.11))
    out += [
        dict(t=3.0, f=SND["ding"], g=0.35),
        dict(t=5.5, f=SND["creak"], g=0.20),
        dict(t=7.0, f=SND["creak"], g=0.20),
        dict(t=10.0, f=SND["hit"], g=0.45),
        dict(t=13.0, f=SND["soft"], g=0.25),
    ]
    return sorted(out, key=lambda c: c["t"])


def music_points():
    return [(0.0, 0.0), (0.25, 0.16), (9.0, 0.19), (10.0, 0.23), (13.5, 0.16), (14.0, 0.0)]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="en", choices=["en", "ar"])
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--v2", action="store_true",
                    help="write film9_v2 / film9_v2_ar, never overwrite the v1 render")
    args = ap.parse_args()
    if args.v2:
        tag = "film9_v2" if args.lang == "en" else "film9_v2_ar"
    else:
        tag = "film9" if args.lang == "en" else "film9_ar"
    draw_fn = lambda t: make_draw(args.lang)(t)
    if args.stills:
        d = os.path.join("out", tag + "_stills")
        os.makedirs(d, exist_ok=True)
        for t in [0.0, 0.5, 1.5, 3.0, 3.5, 5.5, 6.5, 7.5, 9.5, 10.5, 12.0, 13.5]:
            draw_fn(t).save(os.path.join(d, f"t{t:05.2f}.png"))
        print(f"stills written to {d}")
        sys.exit(0)
    wav_out = os.path.join("out", tag + ".wav")
    mp4_out = os.path.join("out", tag + ".mp4")
    cnt_out = os.path.join("out", tag + "_contact.jpg")
    A.build(DUR, MUSIC, music_points(), cues(), out=wav_out)
    S.render(draw_fn, DUR, mp4_out, audio=wav_out, contact=cnt_out)
    motion_qa.make_motion_strip(mp4_out)
    print("wrote", mp4_out)
