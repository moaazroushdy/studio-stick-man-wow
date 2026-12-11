"""motion.py - the studio rig, rebuilt the way movement-and-animation says it must be.

Targets, not angles. Feet plant. Keys every 3 frames. Easing per channel. Smear on the
fastest frame. Squash with a 2-frame hold. Head on a 2-frame lag.

    python3 motion.py            # render the 4 s motion test (run + impact)
    python3 motion.py --stills   # key frames to /downloads/studio/out/motion_stills
"""
import math
import os
import sys

import studio as S
import audio as A
from studio import W, H, INK, ACCENT, SUPPORT, CREAM, seg, lerp, clamp

FPS = 30
DUR = 4.0
GROUND = 1560
WALL_X, WALL_TOP, WALL_W = 360, 40, 1000
WALL_C = (206, 198, 184)
FLOOR = (152, 144, 130)
BH = 430.0                       # body height
THIGH, SHIN = 0.24 * BH, 0.22 * BH
UPPER, FORE = 0.19 * BH, 0.18 * BH
HIP_DROP = 0.44 * BH
SH_DROP = 0.34 * BH
HEAD_R = 0.098 * BH

# ---------------------------------------------------------------- easing (manim names)
def smooth(t):
    t = clamp(t); s = 1 - t
    return t * t * t * (10 * s * s + 5 * s * t + t * t)


def rush_into(t):  return 2 * smooth(0.5 * clamp(t))


def rush_from(t):  return 2 * smooth(0.5 * (clamp(t) + 1)) - 1


def slow_into(t):
    t = clamp(t); return math.sqrt(max(0.0, 1 - (1 - t) ** 2))


def there_and_back(t):
    t = clamp(t); return smooth(2 * t if t < 0.5 else 2 * (1 - t))


def bez(vals, t):
    v = list(vals)
    while len(v) > 1:
        v = [v[i] + (v[i + 1] - v[i]) * clamp(t) for i in range(len(v) - 1)]
    return v[0]


def overshoot(t):  return bez([0, 0, 1.5, 1.5, 1, 1], t)


# ---------------------------------------------------------------- two-bone IK
def ik(root, target, l1, l2, bend=1.0):
    dx, dy = target[0] - root[0], target[1] - root[1]
    d = min(math.hypot(dx, dy) or 1e-6, (l1 + l2) * 0.995)
    c = max(-1.0, min(1.0, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))
    a = math.acos(c)
    base = math.atan2(dx, dy)
    a1 = base + bend * a
    knee = (root[0] + l1 * math.sin(a1), root[1] + l1 * math.cos(a1))
    return knee, a1


# ---------------------------------------------------------------- the rig
class Pose:
    __slots__ = ("root", "lean", "head", "sx", "sy", "footL", "footR", "handL", "handR",
                 "brow", "mouth", "eye")

    def __init__(self, root, lean=0.0, head=0.0, sx=1.0, sy=1.0,
                 footL=None, footR=None, handL=None, handR=None,
                 brow=0.0, mouth="flat", eye=1.0):
        self.root, self.lean, self.head = root, lean, head
        self.sx, self.sy = sx, sy
        self.footL, self.footR = footL, footR
        self.handL, self.handR = handL, handR
        self.brow, self.mouth, self.eye = brow, mouth, eye


def skeleton(P):
    """joints in world coords, squash applied about the root ground point"""
    rx, ry = P.root

    def sq(pt):
        return (rx + (pt[0] - rx) * P.sx, ry - (ry - pt[1]) * P.sy)

    hip = (rx, ry - HIP_DROP)
    la = math.radians(P.lean)
    sh = (hip[0] + math.sin(la) * SH_DROP, hip[1] - math.cos(la) * SH_DROP)
    ha = math.radians(P.lean + P.head)
    hd = (sh[0] + math.sin(ha) * HEAD_R * 2.0, sh[1] - math.cos(ha) * HEAD_R * 2.0)
    knL, _ = ik(hip, P.footL, THIGH, SHIN, 1.0)
    knR, _ = ik(hip, P.footR, THIGH, SHIN, 1.0)
    elL, _ = ik(sh, P.handL, UPPER, FORE, -1.0)
    elR, _ = ik(sh, P.handR, UPPER, FORE, -1.0)
    return dict(hip=sq(hip), sh=sq(sh), head=sq(hd), knL=sq(knL), knR=sq(knR),
                ftL=sq(P.footL), ftR=sq(P.footR), elL=sq(elL), elR=sq(elR),
                haL=sq(P.handL), haR=sq(P.handR), R=HEAD_R * P.sy)


def draw_figure(c, P, color=INK, ghost=0.0):
    J = skeleton(P)
    col = color if ghost <= 0 else (176, 170, 160)
    w = 9 if ghost <= 0 else 6
    c.line([J["hip"], J["sh"]], w=w, color=col, jitter=0.6, seed="spine")
    c.line([J["sh"], J["head"]], w=w, color=col, jitter=0.4, seed="neck")
    for a, b, cc in (("hip", "knL", "ftL"), ("knL", "ftL", None),
                     ("hip", "knR", "ftR"), ("knR", "ftR", None),
                     ("sh", "elL", "haL"), ("elL", "haL", None),
                     ("sh", "elR", "haR"), ("elR", "haR", None)):
        if cc is None:
            continue
        c.line([J[a], J[b], J[cc]], w=w, color=col, jitter=0.5, seed=a + b)
    c.circle(J["head"][0], J["head"][1], J["R"], fill=None, outline=col, width=w)
    if ghost > 0:
        return
    R = J["R"]
    ey = J["head"][1] - R * 0.10
    for s in (-1, 1):
        ex = J["head"][0] + s * R * 0.33
        c.circle(ex, ey, max(1.6, R * 0.095 * P.eye), fill=color, outline=None)
    my = J["head"][1] + R * 0.42
    if P.mouth == "flat":
        c.line([(J["head"][0] - R * 0.2, my), (J["head"][0] + R * 0.2, my)], w=4, color=color,
               jitter=0, seed="m1")
    elif P.mouth == "o":
        c.circle(J["head"][0], my, R * 0.14, fill=color, outline=None)
    elif P.mouth == "frown":
        c.line([(J["head"][0] - R * 0.2, my + R * 0.07), (J["head"][0], my - R * 0.07),
                (J["head"][0] + R * 0.2, my + R * 0.07)], w=4, color=color, jitter=0, seed="m3")


def smear(c, a, b, w=8):
    """the swept shape between two joint positions: one frame of blur"""
    if a is None or b is None:
        return
    c.line([a, b], w=w * 2, color=(146, 140, 130), jitter=0.8, seed=("sm", a[0]))


# ---------------------------------------------------------------- the test clip
CYCLE = 16.0
STRIDE = 122.0
SPEED0 = STRIDE / CYCLE


def root_x(f):
    if f < 0:
        return 220 + SPEED0 * f
    return lerp(220, 464, rush_from(min(1.0, f / 32.0)))


def foot_world(f, offset):
    """planted during stance (world x frozen), parabolic arc during swing"""
    ph = f / CYCLE + offset
    p = ph - math.floor(ph)
    if p < 0.6:
        f_land = f - p * CYCLE
        return (root_x(f_land) + 0.35 * STRIDE, GROUND)
    s = (p - 0.6) / 0.4
    f_lift = f - (p - 0.6) * CYCLE
    f_next = f_lift + 0.4 * CYCLE
    x0 = root_x(f_lift) + 0.35 * STRIDE
    x1 = root_x(f_next) + 0.35 * STRIDE
    return (lerp(x0, x1, smooth(s)), GROUND - 132 * math.sin(math.pi * s))


def pose_at(f):
    """the whole 4 s test as a function of frame number"""
    if f <= 32:
        rx = root_x(f)
        ph = f / CYCLE
        fL = foot_world(f, 0.0)
        fR = foot_world(f, 0.5)
        bob = -16 - 20 * abs(math.sin(2 * math.pi * ph))
        hip_y = GROUND + bob
        hipx = rx
        sh_y = hip_y - SH_DROP
        sw = 74 * math.sin(2 * math.pi * ph)
        handL = (hipx - 34 - sw, sh_y + 60 + 34 * math.sin(2 * math.pi * ph))
        handR = (hipx + 30 + sw, sh_y + 56 - 34 * math.sin(2 * math.pi * ph))
        # head lags the torso by two frames
        lag = -(root_x(f) - root_x(max(-6, f - 2))) * 1.1
        return Pose((rx, hip_y), lean=12.0, head=clamp(lag, -10, 10), footL=fL, footR=fR,
                    handL=handL, handR=handR, brow=-7, mouth="flat")

    # ---- impact: 33..42
    if f <= 42:
        if f <= 36:
            sq = 1.0 - 0.22 * smooth((f - 33) / 3.0)
            wd = 1.0 + 0.24 * smooth((f - 33) / 3.0)
        else:
            u = smooth((f - 36) / 6.0)
            sq = lerp(0.78, 1.0, u) + 0.05 * math.sin(math.pi * u) * (1 - u)
            wd = lerp(1.24, 1.0, u)
        return Pose((464, 1284), lean=0.0, head=6.0, sx=wd, sy=sq,
                    footL=(464 - 60, 1320), footR=(464 + 60, 1320),
                    handL=(464 - 96, 1120), handR=(464 + 96, 1120),
                    brow=13, mouth="o", eye=0.55)

    # ---- peel and slide to the ground: 43..70
    if f <= 70:
        u = rush_into((f - 43) / 27.0)
        y = lerp(1284, GROUND, u)
        return Pose((464, y), lean=0.0, head=4.0 * (1 - u),
                    footL=(464 - 52, y + 36), footR=(464 + 52, y + 36),
                    handL=(464 - 92, y - 150 + 40 * u), handR=(464 + 92, y - 150 + 40 * u),
                    brow=9, mouth="o", eye=0.8)

    # ---- land squash and settle: 71..119
    if f <= 78:
        u = smooth((f - 71) / 7.0)
        return Pose((464, GROUND), lean=lerp(6, 0, u), head=0.0,
                    sx=lerp(1.12, 1.0, u), sy=lerp(0.88, 1.0, u),
                    footL=(464 - 62, GROUND), footR=(464 + 56, GROUND),
                    handL=(464 - 84, GROUND - 120), handR=(464 + 78, GROUND - 116),
                    brow=8, mouth="flat", eye=1.0)
    u = smooth((f - 78) / 30.0)
    breath = 2.6 * math.sin((f - 78) * 0.34)
    return Pose((464, GROUND + breath * 0.4), lean=lerp(4, 1, u), head=1.5 * math.sin(f * 0.22),
                footL=(464 - 56, GROUND), footR=(464 + 50, GROUND),
                handL=(464 - 62, GROUND - 108 + breath), handR=(464 + 58, GROUND - 104 + breath),
                brow=lerp(6, 1, u), mouth="flat")


def draw(t):
    c = S.Canvas(S.Cam(1.42, 520, 1150))
    c.rect(-200, GROUND, W + 400, H, fill=FLOOR, outline=None, r=0)
    c.line([(-200, GROUND), (W + 400, GROUND)], w=6, color=INK, jitter=0.8, seed="g")
    c.rect(WALL_X, WALL_TOP, WALL_W, GROUND - WALL_TOP, fill=WALL_C, outline=INK, width=8, r=2)
    for i in range(13):
        y = WALL_TOP + 96 + i * 118
        c.line([(WALL_X + 46, y), (WALL_X + WALL_W - 46, y)], w=2, color=(178, 170, 156),
               jitter=1.4, seed=("h", i))

    f = int(round(t * FPS))

    # the strike: two frames of near-black with one white slash
    if 34 <= f <= 35:
        c.img.paste(S.Image.new("RGB", (W, H), (14, 15, 18)), (0, 0))
        c.line([(300, 1500), (760, 560)], w=16, color=(250, 248, 244), jitter=3, seed="s1")
        c.line([(420, 1580), (860, 700)], w=6, color=(250, 248, 244), jitter=4, seed="s2")
        return c.img

    P = pose_at(f)
    # motion blur: ghosts while the root is fast, cut the frame it stops
    if f >= 2:
        P0, P1, P2 = pose_at(f - 1), pose_at(f - 2), pose_at(f - 3)
        speed = math.hypot(P.root[0] - P0.root[0], P.root[1] - P0.root[1])
        if speed > 10:
            draw_figure(c, P2, ghost=1)
            draw_figure(c, P1, ghost=1)


    draw_figure(c, P)

    if 33 <= f <= 45:                       # contact dust
        u = seg(f, 33, 45)
        for k in range(6):
            ang = -0.9 + k * 0.36
            r = 30 + 110 * u
            c.circle(464 + math.cos(ang) * r, 1300 + math.sin(ang) * r * 0.5, 9 * (1 - u) + 2,
                     fill=None, outline=(150, 142, 128), width=3)
    return c.img


def cues():
    return [dict(t=0.02, f="audio/artisticdude-swishes/swish-3.wav", g=0.18),
            dict(t=0.42, f="audio/kenney-impact/footstep_concrete_002.ogg", g=0.16),
            dict(t=0.66, f="audio/kenney-impact/footstep_concrete_000.ogg", g=0.16),
            dict(t=0.92, f="audio/kenney-impact/footstep_concrete_003.ogg", g=0.16),
            dict(t=1.13, f="audio/kenney-impact/impactWood_heavy_000.ogg", g=0.55),
            dict(t=1.16, f="audio/kenney-impact/impactSoft_medium_000.ogg", g=0.30),
            dict(t=2.36, f="audio/kenney-impact/impactSoft_medium_000.ogg", g=0.24),
            dict(t=2.45, f="audio/kenney-impact/footstep_carpet_000.ogg", g=0.18)]


if __name__ == "__main__":
    if "--stills" in sys.argv:
        os.makedirs("/downloads/studio/out/motion_stills", exist_ok=True)
        for f in [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 40, 45, 55, 65, 72, 80, 110]:
            draw(f / FPS).save(f"/downloads/studio/out/motion_stills/f{f:03d}.png")
        print("stills written")
        sys.exit(0)
    A.build(DUR, None, None, cues(), out="/downloads/studio/out/motion.wav")
    S.render(draw, DUR, "/downloads/studio/out/motion.mp4", audio="/downloads/studio/out/motion.wav",
             contact="/downloads/studio/out/motion_contact.jpg")
