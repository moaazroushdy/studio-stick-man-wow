"""film10 - MOTIVATION / DISCIPLINE / OBSESSION (50.0 s, one alley stage, 0 cuts, no voice).

Built to the shape of MBghiGJ6Gso (50 s, 33,032,053 views read off the page 2026-12-11):
one locked-off stage, three figures hanging from one bar, one counter each, dry then rain
then snow, and the turn at 86% of the runtime.

What is ours: our alley, our three temperaments, our weather schedule, our counters.
The source supplies the three-counter comparison shape only.

Frame 0 is already active: three bodies on the bar, three counters climbing, dust in the lamp
light, the bar already dipping under them. Sound design only, no narrator.
"""
import argparse
import math
import os
import re
import subprocess
import sys

import json
import studio as S
import audio as A
import motion_qa
import cmplib as C
import camera as CAM
import frame_layout as FL
from studio import W, H, lerp, seg, ease_io, ease_out, clamp, smooth

FRAME_H = H

# The shot is the plan's, not this file's: the camera block carries the angle read off the
# source frames and the framing measured there, and build/camera.py turns it into rows. A film
# that hardcodes where the bar sits is a film whose camera can drift without anyone noticing.
PLAN_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plans", "film10.plan.json")
try:
    with open(PLAN_PATH, "r", encoding="utf-8") as _fh:
        SHOT = CAM.shot_for(json.load(_fh))
except Exception:
    SHOT = CAM.Shot({})

DUR = 50.0
FPS = 30
GROUND = SHOT.ground_y        # 1374.7 - the wall base, 0.716 of frame height (source: 0.716)
BAR_Y = SHOT.bar_y            # 816.0 - the row the hands hold, 0.425 (source: 0.425)
CAST_BOTTOM = SHOT.cast_bottom_y   # 1584.0 - the lowest figure, in the foreground (source: 0.825)
HORIZON = SHOT.horizon_y      # 977 - a level camera at hip height puts the horizon on the hip row
LOOP_START = 47.4             # the rewind begins: the film returns to frame 0 and starts again
LOOP_END = 49.6               # ...and lands exactly on it, so the last frame IS frame 0
LANG = "en"
PAYOFF_T = 43.0          # 86.0% of the runtime
COUNTER_END = 43.0       # the counters reach their last state at the payoff, then hold
QUIT_T = 8.0             # the one who quits at 8
RAIN_T = 24.0
SNOW_T = 35.0
ARM_T = 39.0             # the third loses an arm and keeps going

WHITE = (251, 249, 246)
PALE = (229, 225, 217)
AMBER = C.AMBER
RED = C.RED

MUSIC = "audio/music/bgm-getting-it-done.mp3"
SND = dict(
    step_a="audio/kenney-impact/footstep_concrete_000.ogg",
    step_b="audio/kenney-impact/footstep_concrete_002.ogg",
    click="audio/kenney-interface/click_001.ogg",
    soft="audio/kenney-impact/impactSoft_medium_000.ogg",
    hit="audio/kenney-impact/impactWood_heavy_000.ogg",
    ok="audio/kenney-interface/confirmation_002.ogg",
)

BASE = C.stage(
    panels=[dict(y0=0, y1=FRAME_H, ground_y=GROUND, edge=(122, 96, 62), edge2=(58, 46, 30))],
    sky=((6, 6, 9), (22, 19, 21)),
    floor=((46, 41, 38), (17, 15, 15)),
    haze=(GROUND - 300, GROUND + 30, (140, 108, 64), 46),
    lamps=[
        dict(x=140, y=330, ground_y=GROUND, spread=300, pool_rx=280, pool_ry=46, strength=0.66,
             colour=(206, 158, 96)),
        dict(x=940, y=330, ground_y=GROUND, spread=300, pool_rx=280, pool_ry=46, strength=0.66,
             colour=(206, 158, 96)),
    ],
)

# the alley itself: brick courses with real tonal variation, soil pipes, a doorway with light
# spill, a fire escape, a hanging bulb, a drain, puddles and props that sit still. The source's
# stage is dense; a flat black wall behind the figures was the first thing the comparison showed.
_bd = S.ImageDraw.Draw(BASE)
for _y in range(40, int(GROUND), 76):
    _bd.line([(0, _y), (W, _y)], fill=(15, 14, 14), width=2)
    _off = 38 if (_y // 76) % 2 else 0
    for _x in range(_off, W, 76):
        _bd.line([(_x, _y), (_x, _y + 76)], fill=(14, 13, 13), width=2)
        _t = S.h01("brick", _x, _y)
        if _t > 0.74:
            _bd.rectangle([_x + 4, _y + 4, _x + 68, _y + 68],
                          fill=(11 + int(4 * _t), 10 + int(3 * _t), 10 + int(3 * _t)))

# two soil pipes running the full height, with collars
for _px, _w in ((96.0, 26), (1004.0, 22)):
    _bd.rectangle([_px - _w // 2, 60, _px + _w // 2, GROUND], fill=(58, 54, 50))
    _bd.rectangle([_px - _w // 2, 60, _px + _w // 2, GROUND], outline=(24, 22, 22), width=3)
    for _cy in range(140, int(GROUND) - 40, 210):
        _bd.rectangle([_px - _w // 2 - 6, _cy, _px + _w // 2 + 6, _cy + 20], fill=(72, 68, 62),
                      outline=(26, 24, 24), width=2)

# a doorway on the left with light spilling out of it
_bd.rectangle([150, 700, 350, GROUND - 6], fill=(46, 36, 26), outline=(20, 18, 18), width=6)
_bd.rectangle([166, 716, 334, GROUND - 12], fill=(58, 45, 32))
_bd.rectangle([166, 716, 334, GROUND - 12], outline=(30, 24, 20), width=4)
_bd.rectangle([166, 716, 334, 760], fill=(96, 70, 44))
for _k in range(6):
    _bd.line([(166, 760 + _k * 96), (334, 760 + _k * 96)], fill=(44, 34, 24), width=3)

# a fire escape on the right: two platforms and a ladder
for _py in (470, 900):
    _bd.rectangle([820, _py, 1060, _py + 16], fill=(86, 80, 72), outline=(24, 22, 22), width=3)
    for _bx in range(830, 1056, 34):
        _bd.line([(_bx, _py + 16), (_bx, _py + 84)], fill=(76, 70, 64), width=3)
    _bd.line([(820, _py + 84), (1060, _py + 84)], fill=(76, 70, 64), width=3)
for _k in range(14):
    _bd.line([(1006, 486 + _k * 30), (1046, 486 + _k * 30)], fill=(70, 66, 60), width=4)

# the floor: kerb, drain, puddles, loose stones. Every line that runs away from the camera meets
# at the camera's own horizon (a level camera at hip height, HORIZON), and the cross lines crowd
# towards the wall base as they recede. The old diamond grid was wallpaper: it had no vanishing
# point, so the ground read as a pattern rather than as ground the figures stand on.
_bd.rectangle([0, GROUND + 6, W, FRAME_H], fill=(26, 24, 23))
_vt = (GROUND + 6 - HORIZON) / (FRAME_H - HORIZON)
for _x in range(-900, W + 900, 110):
    _x0 = W / 2 + _vt * (_x - W / 2)
    _bd.line([(_x0, GROUND + 6), (_x, FRAME_H)], fill=(52, 52, 56), width=2)
_y, _step = GROUND + 14.0, 7.0
while _y < FRAME_H:
    _bd.line([(0, _y), (W, _y)], fill=(44, 44, 48), width=2)
    _step *= 1.24
    _y += _step
_bd.line([(0, GROUND + 6), (W, GROUND + 6)], fill=(108, 96, 76), width=5)
_bd.line([(150, 60), (150, 560)], fill=(40, 38, 34), width=3)
_bd.ellipse([128, 556, 172, 600], fill=(250, 226, 160), outline=(28, 26, 24), width=3)
_bd.ellipse([132, 560, 168, 592], fill=(255, 244, 208))
_bd.rectangle([430, GROUND + 22, 640, GROUND + 62], fill=(40, 40, 42), outline=(84, 80, 72), width=3)
for _k in range(6):
    _bd.line([(444 + _k * 32, GROUND + 26), (444 + _k * 32, GROUND + 58)], fill=(78, 76, 70), width=4)
for _cx, _cy, _rx in ((250, GROUND + 90, 150), (700, GROUND + 210, 200), (960, GROUND + 350, 130)):
    _bd.ellipse([_cx - _rx, _cy - _rx * 0.26, _cx + _rx, _cy + _rx * 0.26], fill=(30, 32, 35))
    _bd.ellipse([_cx - _rx * 0.6, _cy - _rx * 0.12, _cx + _rx * 0.2, _cy + _rx * 0.04], fill=(38, 42, 46))
for _k in range(70):
    _sx = S.h01("st", _k) * W
    _sy = GROUND + 24 + S.h01("sy", _k) * (FRAME_H - GROUND - 60)
    _sr = 3 + 5 * S.h01("sr", _k)
    _bd.ellipse([_sx - _sr, _sy - _sr * 0.6, _sx + _sr, _sy + _sr * 0.6],
                fill=(44, 42, 40) if _k % 3 else (34, 33, 32))

# props that sit still: two crates and a barrel against the fence
_bd.rectangle([60, GROUND - 96, 190, GROUND - 4], fill=(96, 70, 44), outline=(26, 22, 20), width=5)
_bd.line([(60, GROUND - 60), (190, GROUND - 60)], fill=(64, 46, 28), width=4)
_bd.rectangle([196, GROUND - 66, 290, GROUND - 4], fill=(84, 62, 40), outline=(26, 22, 20), width=4)
_bd.ellipse([700, GROUND - 132, 800, GROUND - 4], fill=(62, 64, 68), outline=(24, 24, 26), width=5)
_bd.ellipse([706, GROUND - 128, 794, GROUND - 96], fill=(78, 80, 84))
# ---------------------------------------------------------------- choreography
def bar_dy(t):
    """The bar is loaded: it dips and shivers under the three bodies."""
    return 2.6 * math.sin(2.0 * math.pi * t / 2.4) + 1.3 * math.sin(2.0 * math.pi * t / 0.9)


def pull_u(t, phase, rate=2.4):
    """One pull cycle: the body rises as the arms fold, then hangs again."""
    return 0.5 - 0.5 * math.cos(2.0 * math.pi * (t / rate) + phase)


def days_mot(t):
    """The one who quits at 8: his counter stops dead at 8."""
    u = clamp(t / QUIT_T)
    return int(round(1 + 7 * (0.5 * u + 0.5 * smooth(u))))


def days_dis(t):
    """The steady one: one day at a time, and the count is still going at the payoff."""
    u = clamp(t / COUNTER_END)
    return int(round(1 + 364 * u))


def reps_obs(t):
    """The one who will not stop: reps, not days, and a bigger number than the other two."""
    u = clamp(t / COUNTER_END)
    return int(round(1 + 999 * (0.35 * u + 0.65 * u * u)))


H = SHOT.figure_h            # 537.6 - one hanging figure, 0.28 of frame height (source: 0.28)
ARM = 0.21 * H               # hands this far either side of the body: 0.42 h apart, the source's span


def _hang(t, i):
    """Joints for a body hanging from the bar: hands on the bar, feet clear of the floor."""
    x = (232.0, 520.0, 806.0)[i]
    rate = (2.4, 2.4, 1.9)[i]
    phase = (1.571, 3.671, 4.971)[i]
    up = pull_u(t, phase, rate)
    by = BAR_Y + bar_dy(t)
    hip_y = by + 308.0 - 28.0 * up + 2.4 * math.sin(t * 2.6 + i * 1.4)
    sway = 5.2 * math.sin(t * 1.6 + i * 2.0) + 1.8 * math.sin(t * 2.9 + i)
    hip = (x + sway, hip_y)
    hand_y = by + 5.0
    handF = (x + ARM, hand_y)
    handB = (x - ARM, hand_y)
    swing = 9.0 * math.sin(t * 2.3 + i * 1.7)
    footF = (x + 0.085 * H + swing * 0.3, hip_y + 0.465 * H - 8.0 * up)
    footB = (x - 0.085 * H + swing * 0.2, hip_y + 0.475 * H - 6.0 * up)
    if i == 2 and t >= ARM_T:
        handB = (x - 4.0, hip_y - 0.30 * H + 14.0)
    return dict(x=x, hip=hip, handF=handF, handB=handB, footF=footF, footB=footB, mode="react")


def quitter(t):
    """The one who quits at 8: he lets go, lands, walks out of the light into the foreground and
    sits with his back to the bar.

    He walks towards the camera, so the ground he walks on drops down the frame and the plan's
    long lens makes him a little bigger as he comes - that is the depth cue the shot asks for,
    and it is also the story: he leaves the group's plane, not just the group.
    """
    hs = H * SHOT.depth_scale(220.0 * clamp(seg(t, 9.0, 15.0)))
    if t < QUIT_T:
        return _hang(t, 0)
    if t < 9.0:
        u = clamp((t - QUIT_T) / 1.0)
        e = u * u
        hip_y = lerp(BAR_Y + bar_dy(t) + 308.0 - 28.0 * pull_u(t, 1.571), CAST_BOTTOM - 0.455 * H, e)
        hip = (232.0 + 4.0 * u, hip_y)
        # the feet land where the walk will pick them up, so the join has no step in it: the motion
        # check read the join as a 19 px slip and it was right
        wf, wb = C.gait(0.0, stride=0.22 * H, lift=0.05 * H)
        footF = (lerp(hip[0] + 16.0, 232.0 + wf[0], u), lerp(hip_y + 0.42 * H, CAST_BOTTOM + wf[1], u))
        footB = (lerp(hip[0] - 16.0, 232.0 + wb[0], u), lerp(hip_y + 0.42 * H, CAST_BOTTOM + wb[1], u))
        return dict(x=232.0, hip=hip, handF=(hip[0] + 46.0, hip_y - 40.0 + 48.0 * u),
                    handB=(hip[0] - 46.0, hip_y - 40.0 + 48.0 * u),
                    footF=footF, footB=footB,
                    mode="react", h=H, ground=GROUND)
    if t < 15.2:
        u = ease_io(seg(t, 9.0, 14.0))
        x = lerp(232.0, 150.0, u)
        # he steps down into the foreground only in the last beat, and both feet are moving while
        # the ground under them drops: a planted foot with a moving ground is a slip, and the
        # motion check is right to call it one
        # he lands in the foreground and walks there: the ground under him never moves, so no
        # planted foot can slide (the motion check called it, twice, and it was right both times)
        gy = CAST_BOTTOM
        # the gait is driven by TRAVEL, not by the clock: a stance foot then moves back under the
        # body at exactly the body's speed and stands still in the world, which is the whole
        # difference between a walk and a slide
        # |travel|: he walks LEFT, so an unsigned phase would run the cycle backwards and the
        # stance foot would travel with the body instead of standing still in the world
        fF, fB = C.gait(abs(x - 232.0) / (0.22 * hs), stride=0.22 * hs, lift=0.05 * hs)
        bob = 0.0   # no vertical bob on the walk: it shifts the body under a planted foot
        hip_y = gy - 0.420 * hs + bob
        hip = (x, hip_y)
        return dict(x=x, hip=hip,
                    handF=(x + 0.085 * hs, hip_y - 0.18 * hs + 0.013 * hs * math.sin(t * 3.4)),
                    handB=(x - 0.072 * hs, hip_y - 0.125 * hs - 0.013 * hs * math.sin(t * 3.1)),
                    footF=(x + fF[0], gy + fF[1]), footB=(x + fB[0], gy + fB[1]),
                    mode="walk", h=hs, ground=CAST_BOTTOM)
    # sitting in the foreground, below the wall base, head down, still breathing: he is not
    # coming back up, and the cast now reaches 0.825 of frame height the way the source's does
    br = 0.008 * hs * math.sin(t * 2.0) + 0.003 * hs * math.sin(t * 3.3)
    x = 150.0 + 0.006 * hs * math.sin(t * 1.3)
    hip = (x, CAST_BOTTOM - 0.175 * hs + br * 0.4)
    return dict(x=x, hip=hip,
                handF=(x + 0.135 * hs, CAST_BOTTOM - 0.215 * hs + br * 0.3),
                handB=(x + 0.105 * hs, CAST_BOTTOM - 0.205 * hs + br * 0.3),
                footF=(x + 0.145 * hs, CAST_BOTTOM - 0.006 * hs),
                footB=(x + 0.100 * hs, CAST_BOTTOM - 0.004 * hs),
                mode="react", h=hs, ground=CAST_BOTTOM)


def draw_figure(c, t, i):
    p = quitter(t) if i == 0 else _hang(t, i)
    body = (WHITE, PALE, (238, 234, 226))[i]
    lean = math.radians((1.5, -1.0, 2.5)[i] * math.sin(t * 1.4 + i))
    # secondary motion: the feet lag the hip by a sixth of a second, so a pull is a chain and not a
    # body moving as one block
    lag = 1.0 / 6.0
    q = quitter(t - lag) if i == 0 else _hang(t - lag, i)
    footF = (p["footF"][0] + 0.35 * (q["footF"][0] - p["footF"][0]),
             p["footF"][1] + 0.35 * (q["footF"][1] - p["footF"][1]))
    footB = (p["footB"][0] + 0.35 * (q["footB"][0] - p["footB"][0]),
             p["footB"][1] + 0.35 * (q["footB"][1] - p["footB"][1]))
    # A thin line figure: thin capsule limbs, no filled torso, no bulk. He asked for the first
    # version's stick twice; the solid silhouette was our idea and it was wrong for him. The
    # bright-run floor below is style-dependent and is set from THIS style, not the other way round.
    C.stick(c, p["hip"], footF, footB, p["handF"], p["handB"], h=p.get("h", H), facing=1,
            ground_y=p.get("ground", GROUND), actor_id=("mot", "dis", "obs")[i], mode=p["mode"], lean=lean,
            shadow=True, solid=False, bulk=1.0,
            view=SHOT.azimuth,
            head_tilt=(-0.06, 0.04, -0.10)[i] * (1.0 + 0.4 * math.sin(t * 1.9 + i)),
            body=body, head_fill=(252, 250, 246))
    # the breath is visible: a small chest line that moves with the pull
    return p


def draw_bar(c, t):
    by = BAR_Y + bar_dy(t)
    c.rect(96.0, by - 6.0, 888.0, 22.0, fill=(168, 154, 132), outline=C.INK, width=5, r=8)
    c.rect(112.0, by + 6.0, 856.0, 5.0, fill=(72, 66, 58), outline=None, r=2)
    for px in (112.0, 968.0):
        c.rect(px - 9.0, 120.0, 18.0, by - 120.0, fill=(84, 78, 68), outline=C.INK, width=3, r=6)


def drift_sheet(c, t, speed=1400.0, n=110, col=(64, 58, 50)):
    """Dust moving across the whole frame at a constant rate: the baseline motion of the alley."""
    for k in range(n):
        y = 150.0 + S.h01("dy", k) * (GROUND - 180.0)
        sp = speed * (0.55 + 0.9 * S.h01("dv", k))
        x = ((S.h01("dx", k) * (W + 200.0) + t * sp) % (W + 220.0)) - 110.0
        ln = 30.0 + 64.0 * S.h01("dl", k)
        c.line([(x, y), (x - ln, y + 1.5)], w=2 + int(2 * S.h01("dw", k)), color=col, jitter=0)


def weather(c, t):
    """Dry, then rain, then snow. It turns on screen; nothing here is a cut."""
    drift_sheet(c, t)
    C.motes(c, t, 40, 1040, 240, GROUND - 20, n=48, seed="dust", col=(198, 172, 132),
            drift=40.0, fall=150.0)
    r = clamp(seg(t, RAIN_T, RAIN_T + 0.7))
    if r > 0.02:
        rr = r * (1.0 - clamp(seg(t, SNOW_T, SNOW_T + 1.0)))
        if rr > 0.02:
            C.rain(c, t, -40, W + 40, 160, GROUND, n=int(40 * rr), speed=820.0, slant=0.26,
                   col=(184, 202, 218), seed="rn")
        for k in range(26):
            sx = S.h01("sp", k) * W
            u = (t * 1.7 + S.h01("so", k)) % 1.0
            c.circle(sx + 18.0 * (S.h01("sx", k) - 0.5), GROUND - 4.0 - 16.0 * u,
                     2.4 * (1.0 - 0.7 * u), fill=(186, 206, 222), outline=None)
    s = clamp(seg(t, SNOW_T, SNOW_T + 0.8))
    if s > 0.02:
        C.snow(c, t, -40, W + 40, 150, GROUND, n=int(54 * s), col=(240, 244, 250), seed="sn")
        # snow settling on the ground: one continuous drift, not a row of discs
        pts = [(x, GROUND - 2.0 - s * (10.0 + 7.0 * math.sin(x * 0.017) + 4.0 * math.sin(x * 0.041)))
               for x in range(-20, W + 40, 24)]
        c.line(pts, w=10, color=(226, 232, 240), jitter=0.6, seed="drift")
        c.line([(x, y + 9.0) for x, y in pts], w=6, color=(196, 204, 214), jitter=0.6, seed="drift2")


# ---------------------------------------------------------------- language
# The call to action is in the film's own language: an Arabic film asks in Arabic, an English
# film in English, and no film mixes the two on one card. The HUD follows the same switch, so a
# viewer never reads two languages in one frame.
STRINGS = {
    "en": dict(mot="MOTIVATION", dis="DISCIPLINE", obs="OBSESSION", days="DAYS", reps="REPS",
               verdict1="TWO STILL HANGING", verdict2="ONE WENT HOME AT 8",
               question="WHICH ONE ARE YOU?", cta="FOLLOW  ·  SUBSCRIBE  ·  LIKE"),
    "ar": dict(mot="الإرادة", dis="الانتظام", obs="الهوس", days="يوم", reps="تكرار",
               verdict1="اتنين لسه معلقين", verdict2="وواحد راح البيت عند ٨",
               question="إنت مين فيهم؟", cta="متابعة  ·  اشتراك  ·  لايك"),
}
PAYOFF_Q = 44.4
CTA_T = 45.2
TEXT_OFF = 47.2          # every word leaves before the rewind, so the last frame is frame 0


def T(key):
    return STRINGS[LANG][key]


def hud_font():
    return S.F_AR if LANG == "ar" else S.F_LAT


def tau_of(t):
    """Story time. The last 2.2 s is a rewind that lands exactly on frame 0, so the film restarts
    itself instead of stopping: a replay is continuous, and the closing frame IS the opening one.
    Everything that draws the scene reads this clock; the words read the real one, so they are
    gone before the rewind starts."""
    if t <= LOOP_START:
        return t
    if t >= LOOP_END:
        return 0.0
    return LOOP_START * (1.0 - (t - LOOP_START) / (LOOP_END - LOOP_START))


def draw(t):
    ts = tau_of(t)
    c = S.Canvas(S.Cam(), paper=False)
    c.set_base(BASE)
    weather(c, ts)
    draw_bar(c, ts)
    for i in range(3):
        draw_figure(c, ts, i)
    # the third one's arm is gone from 39 s: a sleeve stub where the arm was
    if ts >= ARM_T:
        hx = 806.0 - 0.10 * H + 3.6 * math.sin(ts * 1.6 + 4.0)
        hy = BAR_Y + bar_dy(ts) + 308.0 - 28.0 * pull_u(ts, 4.971, 1.9) - 0.30 * H
        c.circle(hx, hy + 22.0, 12.0, fill=(150, 60, 52), outline=C.INK, width=3)

    def _hud(c):
        font = hud_font()
        band = FL.counter_row(c, [
            (T("mot"), days_mot(ts), T("days")),
            (T("dis"), days_dis(ts), T("days")),
            (T("obs"), reps_obs(ts), T("reps")),
        ], y_label=401, y_value=478, y_unit=548, pitch=313, gutter=24,
            label_size=64, num_size=148, unit_size=36, font=font,
            widest="66,351")
        colours = {T("mot"): RED, T("dis"): AMBER, T("obs"): (176, 214, 236)}
        FL.draw_counters(c, band, colour_of=lambda k: colours.get(k, WHITE),
                      unit_colour=(216, 200, 176), num_colour=WHITE,
                      font=font, num_font=S.F_LAT)
        if t >= PAYOFF_T and t < TEXT_OFF:
            u = ease_out(seg(t, PAYOFF_T, PAYOFF_T + 0.5))
            C.label(c, 540, 1652, T("verdict1"), size=int(92 + 6 * u), color=WHITE, font=font)
            C.label(c, 540, 1740, T("verdict2"), size=int(72 + 4 * u), color=RED, font=font)
        if PAYOFF_Q <= t < TEXT_OFF:
            C.label(c, 540, 1552, T("question"), size=76, color=AMBER, font=font)
        if CTA_T <= t < TEXT_OFF:
            u = ease_out(seg(t, CTA_T, CTA_T + 0.4))
            C.label(c, 540, 1842, T("cta"), size=int(58 + 6 * u), color=(238, 232, 220), font=font)
    C.hud(c, _hud)
    return c.img


def cues():
    out = []
    # the bar creaks on every pull, three bodies out of phase
    for i, (rate, ph) in enumerate(((2.4, 0.0), (2.4, 2.1), (1.9, 3.4))):
        tt = 0.0
        while tt < DUR:
            out.append(dict(t=round(tt, 3), f=SND["soft"], g=(0.16, 0.13, 0.19)[i]))
            tt += rate
    # the walk: a foot every 0.5 s while he leaves
    k = 0
    tt = 9.1
    while tt < 14.6:
        out.append(dict(t=round(tt, 3), f=SND["step_a"] if k % 2 == 0 else SND["step_b"], g=0.16))
        tt += 0.5
        k += 1
    # rain, then snow: a fine rhythmic bed so every picture change is heard
    tt = RAIN_T
    while tt < SNOW_T:
        out.append(dict(t=round(tt, 3), f=SND["click"], g=0.09))
        tt += 0.35
    tt = SNOW_T
    while tt < DUR - 0.5:
        out.append(dict(t=round(tt, 3), f=SND["click"], g=0.06))
        tt += 0.45
    out.append(dict(t=QUIT_T, f=SND["hit"], g=0.34))        # he lets go
    out.append(dict(t=RAIN_T, f=SND["soft"], g=0.30))       # the rain turns
    out.append(dict(t=SNOW_T, f=SND["soft"], g=0.28))       # the snow turns
    out.append(dict(t=ARM_T, f=SND["hit"], g=0.40))         # the arm
    out.append(dict(t=PAYOFF_T, f=SND["hit"], g=0.42))
    out.append(dict(t=PAYOFF_T + 0.06, f=SND["ok"], g=0.24))
    out.append(dict(t=47.2, f=SND["ok"], g=0.22))
    return out


def music_points():
    return [(0.0, 0.0), (0.4, 0.15), (14.6, 0.17), (RAIN_T, 0.20), (SNOW_T, 0.15),
            (PAYOFF_T, 0.20), (DUR - 0.8, 0.13), (DUR, 0.0)]


def write_listen(wav_path, out_path):
    windows = [(0.0, 1.6, "the hook: the bar already dipping, three bodies already pulling"),
               (RAIN_T, RAIN_T + 0.7, "the rain turns on: does the room change audibly"),
               (ARM_T, ARM_T + 0.7, "the arm: the accent lands on the one-armed pull"),
               (PAYOFF_T, PAYOFF_T + 0.7, "the payoff: does the accent land under the verdict")]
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
    body = ["# LISTEN - film10 (MOTIVATION / DISCIPLINE / OBSESSION)", "",
            "Measured on the mix this render produced, not judged by ear. No voice: sound design only.", "",
            "| Time | What to listen for | What the mix measures |", "|---|---|---|"] + rows + ["",
            f"Whole film: {I[-1] if I else 'n/a'} LUFS integrated, peak {P[-1] if P else 'n/a'} dBFS.", ""]
    open(out_path, "w", encoding="utf-8").write("\n".join(body))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--no-eval", action="store_true", help="skip the self-evaluation pass")
    ap.add_argument("--lang", choices=("en", "ar"), default="en",
                    help="the film's own language: the HUD, the verdict and the call to action")
    a = ap.parse_args()
    LANG = a.lang
    tag = f"film10_{LANG}"
    if a.stills:
        d = S.resolve_out(f"/downloads/studio/out/{tag}_stills/")
        os.makedirs(d, exist_ok=True)
        for t in [0.0, 1.2, 8.4, 10.0, 13.0, 18.0, 26.0, 36.0, 39.6, 43.4, 48.0, 49.9]:
            draw(t).save(os.path.join(d, f"t{t:05.2f}.png"))
        print(f"stills written to {d}")
        sys.exit(0)
    wav_out = S.resolve_out(f"/downloads/studio/out/{tag}.wav")
    mp4_out = S.resolve_out(f"/downloads/studio/out/{tag}.mp4")
    cnt_out = S.resolve_out(f"/downloads/studio/out/{tag}_contact.jpg")
    A.build(DUR, MUSIC, music_points(), cues(), out=wav_out)
    S.render(draw, DUR, mp4_out, audio=wav_out, contact=cnt_out,
             source=None if a.no_eval else "MBghiGJ6Gso", plan="build/plans/film10.plan.json")
    motion_qa.make_motion_strip(mp4_out)
    write_listen(wav_out, S.resolve_out(f"/downloads/studio/out/{tag}_LISTEN.md"))
