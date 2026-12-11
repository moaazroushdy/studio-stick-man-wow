"""Stick film 1 - الحيطة كانت باب (the wall was a door).

One idea: he tries three times to get over the wall, then knocks, and the wall was a door.
Wordless but for six short Arabic captions. Every rule it obeys is cited in
build/plans/stick1.plan.json; gate.py refuses the film if the plan cites another library.
"""
import math
import os
import sys

import studio as S
import audio as A
import kit as K
from studio import (W, H, INK, ACCENT, ALARM, GREEN, SUPPORT, MUTED, CREAM,
                    seg, lerp, ease_io, ease_out, ease_in, clamp)

DUR = 20.0
FPS = 30
GROUND = 1560
WALL_X, WALL_TOP, WALL_W = 360, 40, 1000
WALL_C = (206, 198, 184)
FLOOR = (152, 144, 130)
DOOR_X, DOOR_TOP, DOOR_W, DOOR_H = 700, 900, 300, 660
KNOB_X, KNOB_Y = DOOR_X + DOOR_W - 44, DOOR_TOP + DOOR_H * 0.50
MUSIC = "audio/music/bgm-getting-it-done.mp3"
SND = dict(hit="audio/kenney-impact/impactWood_heavy_000.ogg",
           soft="audio/kenney-impact/impactSoft_medium_000.ogg",
           whoosh="audio/artisticdude-swishes/swish-3.wav",
           fall="audio/joedeshon-slide-whistle/79671__joedeshon__slide-whistle-down-01.wav",
           boing="audio/aeva-boing/boing.flac",
           click="audio/kenney-interface/click_002.ogg",
           knock="audio/looneybits-car-door/door_closing.wav",
           open="audio/looneybits-car-door/door_opening.wav",
           ok="audio/kenney-interface/confirmation_002.ogg")


# ------------------------------------------------------------------ camera
def _cam(t):
    if t < 1.10:   return S.Cam.at(t, 0.0, 1.10, 1.04, 1.10, (480, 1120), (620, 1080))
    if t < 2.40:   return S.Cam.at(t, 1.10, 2.40, 1.10, 1.04, (620, 1080), (600, 1120))
    if t < 4.95:   return S.Cam.at(t, 2.40, 4.95, 1.04, 1.09, (600, 1120), (600, 1000))
    if t < 7.60:   return S.Cam.at(t, 4.95, 7.60, 1.09, 1.02, (600, 1000), (600, 1080))
    if t < 10.45:  return S.Cam.at(t, 7.60, 10.45, 1.02, 1.06, (600, 1080), (470, 1160))
    if t < 12.60:  return S.Cam.at(t, 10.45, 12.60, 1.06, 1.22, (470, 1160), (KNOB_X - 80, KNOB_Y + 20))
    if t < 13.40:  return S.Cam.at(t, 12.60, 13.40, 1.22, 1.02, (KNOB_X - 80, KNOB_Y + 20), (700, 1120))
    if t < 15.60:  return S.Cam.at(t, 13.40, 15.60, 1.02, 1.06, (700, 1120), (720, 1130))
    if t < 17.35:  return S.Cam.at(t, 15.60, 17.35, 1.02, 1.07, (700, 1120), (760, 1140))
    return S.Cam.at(t, 17.35, DUR, 1.07, 1.00, (760, 1140), (700, 1160))


BEATS = [0.55, 1.10, 2.35, 2.95, 4.45, 5.55, 6.85, 7.60, 10.45, 12.60, 14.60, 15.60, 17.35]


def cam_at(t):
    return S.Cam.beat(_cam(t), t, BEATS, punch=0.055, ramp=0.14)


# ------------------------------------------------------------------ poses
def run_pose(t, speed=13.0):
    w = t * speed
    return dict(lean=12, ls=40 * math.sin(w), le=16 + 12 * math.sin(w),
                rs=-40 * math.sin(w), re=16 - 12 * math.sin(w),
                lh=36 * math.sin(w + math.pi), lk=18 + 30 * max(0.0, math.sin(w + math.pi)),
                rh=36 * math.sin(w), rk=18 + 30 * max(0.0, math.sin(w)), brow=-7)


def walk_pose(t, speed=7.0):
    w = t * speed
    return dict(lean=4, ls=18 * math.sin(w), le=6, rs=-18 * math.sin(w), re=6,
                lh=22 * math.sin(w + math.pi), lk=8 + 16 * max(0.0, math.sin(w + math.pi)),
                rh=22 * math.sin(w), rk=8 + 16 * max(0.0, math.sin(w)))


SPLAT = dict(lean=0, ls=96, le=-26, rs=96, re=-26, lh=34, lk=-14, rh=-34, rk=-14,
             mouth="o", eye=0.55, brow=13)
SIT = dict(lean=20, ls=26, le=14, rs=26, re=14, lh=86, lk=-78, rh=78, rk=-70,
           mouth="frown", brow=11, eye=0.9)
FALL = dict(lean=-6, ls=132, le=18, rs=124, re=22, lh=52, lk=-30, rh=30, rk=-24,
            mouth="o", brow=-6)


# ------------------------------------------------------------------ props
def wall(c):
    c.rect(WALL_X, WALL_TOP, WALL_W, GROUND - WALL_TOP, fill=WALL_C, outline=INK, width=8, r=2)
    for i in range(13):
        y = WALL_TOP + 96 + i * 118
        c.line([(WALL_X + 46, y), (WALL_X + WALL_W - 46, y)], w=2, color=(178, 170, 156),
               jitter=1.4, seed=("hatch", i))
    for i in range(6):
        x = WALL_X + 120 + i * 150
        c.line([(x, WALL_TOP + 40), (x, GROUND - 30)], w=2, color=(186, 178, 164),
               jitter=1.2, seed=("vseam", i))


def door_outline(c, a):
    """the seam he notices: grows from the knob outward until it is the whole door."""
    if a <= 0:
        return
    a = clamp(a)
    c.line([(lerp(KNOB_X, DOOR_X, a), DOOR_TOP), (lerp(KNOB_X, DOOR_X + DOOR_W, a), DOOR_TOP)],
           w=4, color=(104, 99, 90), jitter=0.7, seed="s1")
    for x in (DOOR_X, DOOR_X + DOOR_W):
        c.line([(x, DOOR_TOP), (x, lerp(DOOR_TOP, GROUND, a))], w=4, color=(104, 99, 90),
               jitter=0.7, seed=("s2", x))


def door_open(c, u):
    """u = 0 closed .. 1 wide open. The leaf hinges on the left edge."""
    leaf = DOOR_W * (1 - 0.82 * u)
    c.rect(DOOR_X + leaf, DOOR_TOP + 8, DOOR_W - leaf, DOOR_H - 16, fill=(253, 250, 242),
           outline=None, r=2)
    c.rect(DOOR_X, DOOR_TOP, max(6, leaf), DOOR_H, fill=(198, 190, 176), outline=INK, width=6, r=2)
    if leaf > 26:
        c.circle(DOOR_X + leaf - 22, KNOB_Y, 13, fill=ACCENT, outline=INK, width=4)
    for k in range(3):
        x0 = DOOR_X + leaf + 30 + k * 44
        c.line([(x0, DOOR_TOP + 50), (x0 + 44, GROUND - 50)], w=3, color=(228, 192, 122),
               jitter=1.0, seed=("spill", k))


def ladder(c, bx, by, tx, ty, w=130, n=7):
    for s in (-1, 1):
        c.line([(bx + s * w / 2, by), (tx + s * w / 2, ty)], w=9, color=SUPPORT, jitter=0.8, seed=("rail", s))
    for i in range(1, n + 1):
        u = i / (n + 1)
        c.line([(lerp(bx, tx, u) - w / 2, lerp(by, ty, u)), (lerp(bx, tx, u) + w / 2, lerp(by, ty, u))],
               w=7, color=SUPPORT, jitter=0.6, seed=("rung", i))


def seesaw(c, pivot_x, pivot_y, tilt):
    L = 380
    c.poly([(pivot_x - 66, pivot_y + 70), (pivot_x, pivot_y - 30), (pivot_x + 66, pivot_y + 70)],
           fill=(178, 170, 156), outline=INK, width=5)
    dx, dy = math.cos(tilt) * L, math.sin(tilt) * L
    c.line([(pivot_x - dx, pivot_y - dy), (pivot_x + dx, pivot_y + dy)], w=13, color=SUPPORT,
           jitter=0.5, seed="plank")


def dust(c, x, y, u, seed=0):
    if u <= 0 or u >= 1:
        return
    for k in range(6):
        a = -0.9 + k * 0.36
        r = 26 + 96 * u
        c.circle(x + math.cos(a) * r, y + math.sin(a) * r * 0.5, 9 * (1 - u) + 2,
                 fill=None, outline=(150, 142, 128), width=3)


def star(c, x, y, u):
    """the hit: short lines thrown out from the contact point."""
    if u <= 0 or u >= 1:
        return
    for k in range(9):
        a = -math.pi + k * (math.pi / 8)
        r0 = 40 + 70 * u
        r1 = r0 + 70 * (1 - u)
        c.line([(x + math.cos(a) * r0, y + math.sin(a) * r0),
                (x + math.cos(a) * r1, y + math.sin(a) * r1)], w=7, color=INK, jitter=1.0, seed=("star", k))


def rock(c, x, y):
    c.poly([(x - 96, y), (x - 70, y - 54), (x - 10, y - 74), (x + 62, y - 52), (x + 96, y)],
           fill=(190, 182, 168), outline=INK, width=5)


def impact_frame(c):
    """one near-black frame with a single white slash: the strike, drawn in two frames."""
    c.img.paste(S.Image.new("RGB", (W, H), (14, 15, 18)), (0, 0))
    c.line([(300, 1500), (760, 560)], w=16, color=(250, 248, 244), jitter=3, seed="slash")
    c.line([(420, 1580), (860, 700)], w=6, color=(250, 248, 244), jitter=4, seed="slash2")


# ------------------------------------------------------------------ the film
def draw(t):
    c = S.Canvas(cam_at(t))

    if 1.10 <= t < 1.175 or 6.85 <= t < 6.92:      # two impact frames, two frames long
        impact_frame(c)
        return c.img

    c.rect(-200, GROUND, W + 400, H, fill=FLOOR, outline=None, r=0)
    c.line([(-200, GROUND), (W + 400, GROUND)], w=6, color=INK, jitter=0.8, seed="ground")
    wall(c)
    if t < 15.60:
        door_outline(c, seg(t, 10.45, 11.50))
        glow = 0.0
        if 10.45 <= t < 12.85:
            glow = S.pulse(t, 10.45, 0.5) + S.pulse(t, 11.35, 0.5)
        c.circle(KNOB_X, KNOB_Y, 13 + 7 * glow, fill=ACCENT, outline=INK, width=4)
    else:
        door_open(c, ease_io(seg(t, 16.00, 17.35)))

    # ---- props that belong to one attempt only
    if 2.75 <= t < 4.95:
        bx = lerp(lerp(-150, WALL_X + 150, ease_out(seg(t, 2.35, 2.95))) - 40, WALL_X + 210,
                  seg(t, 2.75, 2.95))
        ladder(c, bx, GROUND, WALL_X + 250, 900)
    if 5.00 <= t < 6.10:
        tilt = 0.10
        if t >= 5.55:
            tilt = lerp(0.10, 0.34, ease_in(seg(t, 5.55, 5.72)))
        if t >= 5.72:
            tilt = lerp(0.34, -0.30, ease_out(seg(t, 5.72, 6.05)))
        seesaw(c, 250, GROUND - 40, tilt)

    # ---- one body per frame, in order
    if t < 1.10:                                    # the run
        x = lerp(220, WALL_X + 104, ease_out(seg(t, 0.0, 1.10)))
        c.person(x, GROUND, h=430, pose=run_pose(t + 0.075, speed=15.0))
        for k in range(3):
            c.line([(x - 96 - k * 48, GROUND - 300 + k * 92), (x - 44 - k * 48, GROUND - 300 + k * 92)],
                   w=5, color=(150, 142, 128), jitter=1.0, seed=("speed", k))
    elif t < 1.60:                                  # squashed flat on the wall
        sq = ease_out(seg(t, 1.175, 1.30))
        c.person(WALL_X + 104, lerp(1284, 1320, sq), h=lerp(430, 348, sq), pose=SPLAT)
        dust(c, WALL_X + 104, 1296, seg(t, 1.175, 1.60))
        star(c, WALL_X + 104, 1160, seg(t, 1.175, 1.70))
    elif t < 2.35:                                  # peels off and slides down
        c.person(WALL_X + 104, lerp(1320, GROUND, ease_in(seg(t, 1.60, 2.30))), h=430, pose=SPLAT)
    elif t < 2.95:                                  # drags the ladder in
        c.person(lerp(-150, WALL_X + 150, ease_out(seg(t, 2.35, 2.95))), GROUND, h=430, pose=walk_pose(t))
    elif t < 4.05:                                  # climbs, and the ladder is short
        u = seg(t, 2.95, 4.05)
        w = t * 6
        c.person(lerp(WALL_X + 130, WALL_X + 232, u), lerp(GROUND, 900, ease_io(u)), h=430,
                 pose=dict(lean=4, ls=150 + 12 * math.sin(w), le=10, rs=140 - 12 * math.sin(w), re=10,
                           lh=16 + 10 * math.sin(w), lk=34, rh=10 - 10 * math.sin(w), rk=30, brow=-4))
    elif t < 4.45:                                  # reaches, tips back
        u = seg(t, 4.05, 4.45)
        c.person(WALL_X + 236, lerp(900, 860, u), h=430,
                 pose=dict(lean=-26 * u, ls=168, le=6, rs=150, re=8, lh=26, lk=30, rh=-18, rk=20,
                           mouth="o", brow=-8))
    elif t < 4.90:                                  # falls
        u = ease_in(seg(t, 4.45, 4.88))
        c.person(lerp(WALL_X + 236, WALL_X + 206, u), lerp(860, GROUND - 20, u), h=430, pose=FALL)
    elif t < 5.55:                                  # walks to the plank
        c.person(lerp(WALL_X + 200, 570, ease_io(seg(t, 4.90, 5.55))), GROUND, h=430, pose=walk_pose(t))
        if t < 5.10:
            dust(c, WALL_X + 200, GROUND - 10, seg(t, 4.90, 5.10))
    elif t < 5.72:                                  # stamps the plank
        c.person(570, GROUND, h=430,
                 pose=dict(lean=8, lh=10, lk=6, rh=12, rk=6, ls=22, le=6, rs=22, re=6, brow=-6))
    elif t < 6.85:                                  # the flight
        u = seg(t, 5.72, 6.85)
        c.person(lerp(570, WALL_X + 150, u), lerp(GROUND, 700, math.sin(math.pi * u) * 0.94), h=430,
                 pose=dict(lean=-30 + 40 * u, ls=150, le=12, rs=140, re=14,
                           lh=40, lk=-18, rh=-30, rk=-10, mouth="o", brow=-8))
    elif t < 7.60:                                  # slides down the wall
        c.person(WALL_X + 150, lerp(700, GROUND, ease_in(seg(t, 6.92, 7.55))), h=430, pose=SPLAT)
    elif t < 10.45:                                 # sits, beaten
        rock(c, 560, GROUND)
        c.person(560, GROUND - 40, h=430, pose=dict(SIT, head=2.5 * math.sin(t * 3.1),
                                                   lean=20 + 1.5 * math.sin(t * 2.3)))
    elif t < 12.60:                                 # looks up at the knob
        look = ease_out(seg(t, 10.60, 11.20))
        rock(c, 560, GROUND)
        c.person(560, GROUND - 40, h=430, pose=dict(SIT, head=-7 * look + 2.5 * math.sin(t * 3.1),
                                                   lean=20 + 1.5 * math.sin(t * 2.3)), look=look)
    elif t < 14.40:                                 # walks to the door
        c.person(lerp(560, DOOR_X + 96, ease_io(seg(t, 12.60, 14.40))), GROUND, h=430, pose=walk_pose(t))
    elif t < 15.60:                                 # knocks
        knock = max(S.pulse(t, 14.60, 0.16), S.pulse(t, 14.88, 0.16))
        c.person(DOOR_X + 96, GROUND, h=430,
                 pose=dict(lean=6, lh=8, rh=6, ls=lerp(26, 122, knock), le=lerp(6, -22, knock),
                           rs=18, re=6, brow=-6))
        if knock > 0.1:
            for k in range(3):
                c.circle(DOOR_X + 44, KNOB_Y - 40, 30 + 54 * k + 26 * knock, fill=None,
                         outline=(150, 142, 128), width=3)
    elif t < 17.35:                                 # watches it swing
        c.person(DOOR_X + 96, GROUND, h=430, pose=dict(lean=4, ls=26, le=6, rs=18, re=6, brow=-4))
    else:                                           # walks through
        u = seg(t, 17.35, 18.95)
        c.person(lerp(DOOR_X + 96, DOOR_X + 240, ease_io(u)), GROUND, h=lerp(430, 400, u),
                 pose=walk_pose(t, 6.0), color=(40, 42, 48))

    # ---- six captions, one idea each
    if 0.30 <= t < 2.85:     S.caption(c, "عايز يعدي الحيطة", em="يعدي")
    elif 3.10 <= t < 4.85:   S.caption(c, "السلم قصير", em="قصير")
    elif 6.40 <= t < 8.70:   S.caption(c, "والطيران فشل", em="فشل")
    elif 8.90 <= t < 10.30:  S.caption(c, "ولا محاولة نفعت", em="نفعت")
    elif 13.10 <= t < 15.30: S.caption(c, "قام خبط", em="خبط")
    elif 17.60 <= t < 19.75: S.caption(c, "الباب كان مفتوح", em="مفتوح")

    # ---- the counter carries the attempts
    if 1.70 <= t < 4.60:    K.counter(c, 1, y=270, label="محاولة")
    elif 4.60 <= t < 7.70:  K.counter(c, 2, y=270, label="محاولة")
    elif 7.70 <= t < 10.30: K.counter(c, 3, y=270, label="محاولة")
    return c.img


# ------------------------------------------------------------------ sound
def cues():
    return [dict(t=0.05, f=SND["whoosh"], g=0.20),
            dict(t=1.10, f=SND["hit"], g=0.55),
            dict(t=1.19, f=SND["soft"], g=0.30),
            dict(t=1.66, f=SND["fall"], g=0.16, trim=0.9),
            dict(t=2.40, f=SND["soft"], g=0.22),
            dict(t=2.98, f=SND["whoosh"], g=0.12),
            dict(t=4.06, f=SND["fall"], g=0.16, trim=0.7),
            dict(t=4.50, f=SND["hit"], g=0.45),
            dict(t=5.57, f=SND["boing"], g=0.34),
            dict(t=5.74, f=SND["whoosh"], g=0.22),
            dict(t=6.88, f=SND["hit"], g=0.55),
            dict(t=7.28, f=SND["fall"], g=0.12, trim=0.5),
            dict(t=7.62, f=SND["soft"], g=0.18),
            dict(t=10.48, f=SND["click"], g=0.22),
            dict(t=11.35, f=SND["click"], g=0.18),
            dict(t=12.88, f=SND["soft"], g=0.14),
            dict(t=14.62, f=SND["knock"], g=0.42),
            dict(t=14.90, f=SND["knock"], g=0.42),
            dict(t=15.66, f=SND["open"], g=0.34),
            dict(t=17.40, f=SND["ok"], g=0.26)]


def music_points():
    return [(0.0, 0.0), (0.4, 0.20), (10.4, 0.20), (10.6, 0.0), (12.8, 0.0),
            (13.0, 0.13), (15.6, 0.13), (15.8, 0.0), (17.2, 0.0), (17.5, 0.22), (19.6, 0.22), (DUR, 0.0)]


if __name__ == "__main__":
    if "--stills" in sys.argv:
        os.makedirs("/downloads/studio/out/stick1_stills", exist_ok=True)
        for t in [0.0, 0.55, 1.12, 1.35, 1.95, 2.6, 3.5, 4.3, 4.75, 5.3, 6.2, 6.88, 7.3,
                  8.6, 11.1, 13.7, 14.7, 16.5, 17.6, 18.8]:
            draw(t).save(f"/downloads/studio/out/stick1_stills/t{t:05.2f}.png")
        print("stills written")
        sys.exit(0)
    A.build(DUR, MUSIC, music_points(), cues(), out="/downloads/studio/out/stick1.wav")
    S.render(draw, DUR, "/downloads/studio/out/stick1.mp4", audio="/downloads/studio/out/stick1.wav",
             contact="/downloads/studio/out/stick1_contact.jpg")
