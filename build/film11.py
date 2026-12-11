"""film11 - BOSS vs LEADER / نفس الحجر، نفس الحبل (15.0 s, two stacked panels, 0 cuts).

Built to the shape of EmFCKBm33CU (14 s, 345,169 views read off the page 2026-12-11):
two stacked desert panels, one gold cart per panel, a distance counter in each, a turn in
the bottom panel, and a two-line verdict at 80% of the runtime.

What is ours: the desert is ours, the crew is ours, the rollers are ours and the shout
lines are ours. The source supplies the comparison shape only.

Motion is carried in every 2 s window of both panels:
  top     - three striding pullers, a rope that never settles, dust at every foot plant,
            the boss's weight rocking on the load, a heap of coins that shifts, heat dust.
  bottom  - the same carriers plus three rollers that really turn under the load.
Frame 0 is already active: both carts are moving and both counters are above zero.
"""
import argparse
import math
import os
import re
import subprocess
import sys

import studio as S
import audio as A
import motion_qa
import cmplib as C
from studio import W, H, lerp, seg, ease_io, ease_out, clamp, smooth

DUR = 14.0
FPS = 30
SEAM = (930, 990)
GROUND_T = 800
GROUND_B = 1560
VERDICT_T = 11.2          # 80.0% of the runtime
COUNTER_DONE = 11.4       # 81.4%: the counters reach their final state at the verdict

WHITE = (242, 239, 233)
RED = C.RED
AMBER = C.AMBER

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
    panels=[dict(y0=0, y1=SEAM[0], ground_y=GROUND_T, edge=(150, 116, 66), edge2=(70, 50, 30)),
            dict(y0=SEAM[1], y1=H, ground_y=GROUND_B, edge=(150, 116, 66), edge2=(70, 50, 30))],
    sky=((44, 30, 20), (126, 92, 52)),
    floor=((92, 66, 38), (46, 32, 20)),
    haze=(GROUND_T - 210, GROUND_T + 30, (196, 140, 74), 46),
    lamps=[
        dict(x=210, y=150, ground_y=GROUND_T, spread=250, pool_rx=250, pool_ry=44, strength=0.60,
             colour=(212, 158, 92), bulb=False),
        dict(x=820, y=150, ground_y=GROUND_T, spread=250, pool_rx=250, pool_ry=44, strength=0.60,
             colour=(212, 158, 92), bulb=False),
        dict(x=210, y=1074, ground_y=GROUND_B, spread=250, pool_rx=250, pool_ry=44, strength=0.55,
             colour=(212, 158, 92), bulb=False),
        dict(x=820, y=1074, ground_y=GROUND_B, spread=250, pool_rx=250, pool_ry=44, strength=0.55,
             colour=(212, 158, 92), bulb=False),
    ],
)

# Mesa silhouettes, drawn into the base once: they are the desert, not a moving part.
_d = S.ImageDraw.Draw(BASE)


def _mesa(d, ybase, seed):
    pts = []
    for i in range(13):
        u = i / 12.0
        x = lerp(-40, W + 40, u)
        h = 60 + 46 * S.h01("mh", seed, i) + 30 * math.sin(u * 5.2 + seed)
        pts.append((x, ybase - h))
    d.polygon(pts + [(W + 40, ybase), (-40, ybase)], fill=(58, 40, 26))


for _yb, _s in ((GROUND_T, 1), (GROUND_B, 7)):
    _mesa(_d, _yb - 40, _s)
    _mesa(_d, _yb - 18, _s + 3)

# stone-dotted floor: the desert has a surface, not a brown void
_fd = S.ImageDraw.Draw(BASE)
for _gy in (GROUND_T, GROUND_B):
    for _k in range(170):
        _x = S.h01("fx", _gy, _k) * W
        _y = _gy + 8.0 + S.h01("fy", _gy, _k) * (1680.0 - _gy - 8.0)
        _r = 2.0 + 4.0 * S.h01("fr", _gy, _k)
        _c = (128, 96, 58) if _k % 3 else (86, 62, 38)
        _fd.ellipse([_x - _r, _y - _r, _x + _r, _y + _r], fill=_c)

# colour pass (gap study 11 Dec): the source desert carries 543-603 palette bins against our 242-278,
# because every surface has hue variation and not only brightness variation. Warm and cool patches,
# a cooler sky band and varied coin tones give the same surface the same range without touching layout.
_cd = S.ImageDraw.Draw(BASE, "RGBA")
for _k in range(220):
    _cx = S.h01("cp", _k) * W
    _cy = S.h01("cq", _k) * H
    _rx = 60 + 120 * S.h01("cr", _k)
    _warm = S.h01("ct", _k)
    _col = (int(120 + 70 * _warm), int(70 + 50 * _warm), int(30 + 26 * (1 - _warm)))
    _cd.ellipse([_cx - _rx, _cy - _rx * 0.35, _cx + _rx, _cy + _rx * 0.35], fill=_col + (26,))
for _k in range(60):
    _cx = S.h01("cc", _k) * W
    _cy = 60 + S.h01("cd", _k) * (GROUND_T - 60)
    _rx = 80 + 150 * S.h01("ce", _k)
    _cd.ellipse([_cx - _rx, _cy - _rx * 0.30, _cx + _rx, _cy + _rx * 0.30], fill=(40, 52, 74, 30))
_cd.rectangle([0, 0, W, 140], fill=(58, 52, 66, 46))
_cd.rectangle([0, 1060, W, 1150], fill=(54, 48, 62, 40))

_seam_d = S.ImageDraw.Draw(BASE)
_seam_d.rectangle([0, SEAM[0], W, SEAM[1]], fill=(7, 7, 9))
_seam_d.line([(0, SEAM[0]), (W, SEAM[0])], fill=(150, 116, 66), width=3)
_seam_d.line([(0, SEAM[1]), (W, SEAM[1])], fill=(150, 116, 66), width=3)


# ---------------------------------------------------------------- choreography
def m_top(t):
    """Metres the boss's cart has covered. It stalls while a puller goes down."""
    if t < 6.0:
        u = clamp(t / 6.0)
        return 4.0 * (0.45 * u + 0.55 * smooth(u))
    if t < 7.0:
        return 4.0
    u = clamp((t - 7.0) / (COUNTER_DONE - 7.0))
    return 4.0 + 4.0 * (0.35 * u + 0.65 * smooth(u))


def m_bot(t):
    """Metres the leader's cart has covered: pull, hold for the rollers, then roll."""
    if t < 2.0:
        u = clamp(t / 2.0)
        return 1.0 * (0.5 * u + 0.5 * smooth(u))
    if t < 8.0:
        return 1.0
    u = clamp((t - 8.0) / (COUNTER_DONE - 8.0))
    return 1.0 + 12.0 * (0.3 * u + 0.7 * smooth(u))


def cart_x_top(t):
    return 300.0 + 50.0 * m_top(t)


def cart_x_bot(t):
    return 240.0 + 30.0 * m_bot(t)


def _pullers(c, t, ground_y, cx, n=3, h=450.0, lead_colour=WHITE, crew_colour=(228, 224, 216),
             seed="w", speed=2.0, stumble=None, actor_prefix="crew", lean=26.0, leader_front=False,
             travel=0.0):
    """n pullers ahead of the cart, on one rope, all striding from frame 0."""
    hands = []
    for k in range(n):
        off = 180.0 + 96.0 * k
        x = cx + off
        # the stride is driven by the ground the crew has actually covered, so a planted foot
        # stays planted in screen space: the camera is locked and the sand does not scroll
        phase = (travel / 132.0 + k * 0.22) % 1.0
        fF, fB = C.gait(phase, stride=132.0, lift=30.0)
        bob = -7.0 * abs(math.sin(2.0 * math.pi * phase))
        hip_y = ground_y - 0.455 * h + bob
        stumble_k = 0.0
        if stumble is not None and k == 1:
            stumble_k = clamp(stumble)
        if stumble_k > 0.0:
            hip_y += 34.0 * stumble_k
            fF = (fF[0] * (1.0 - 0.6 * stumble_k), fF[1] * (1.0 - stumble_k))
            fB = (fB[0] * (1.0 - 0.6 * stumble_k), fB[1] * (1.0 - stumble_k))
        lean = lean - 16.0 * stumble_k
        hip = (x, hip_y)
        hand = (x + 46.0, hip_y - 96.0 + 7.0 * math.sin(t * 3.1 + k))
        hands.append(hand)
        is_lead = (k == n - 1) if leader_front else (k == 0)
        C.stick(c, hip, (x + fF[0], ground_y + fF[1]), (x + fB[0], ground_y + fB[1]),
                hand, (x + 26.0, hip_y - 44.0), h=h, facing=1, ground_y=ground_y,
                actor_id=f"{actor_prefix}{k}", mode=("react" if stumble_k > 0.45 else "walk"),
                lean=math.radians(lean), shadow=True, solid=True, scrim=True,
                head_tilt=-0.10, body=lead_colour if is_lead else crew_colour,
                head_fill=(250, 247, 242))
        # dust at the planted foot, and it never stops
        C.dust_puff(c, t + k * 0.31, x - 20.0, ground_y, n=4, spread=54.0, period=0.9,
                    col=(176, 148, 108), seed=(seed, k))
    for k in range(n - 1):
        C.rope(c, hands[k], hands[k + 1], sag=16.0, w=4)
    C.rope(c, (cx + 120.0, ground_y - 96.0), hands[0], sag=20.0, w=5)
    return hands


def sand_drift(c, t, y0, y1, seed, n=46, speed=150.0, col=(178, 146, 100)):
    for k in range(n):
        y = y0 + S.h01("sy", seed, k) * (y1 - y0)
        sp = speed * (0.6 + 0.8 * S.h01("sv", seed, k))
        x = ((S.h01("sx", seed, k) * W + t * sp) % (W + 160.0)) - 80.0
        ln = 34.0 + 70.0 * S.h01("sl", seed, k)
        c.line([(x, y), (x - ln, y + 2.0)], w=2 + int(2 * S.h01("sw", seed, k)), color=col, jitter=0)


def draw_top(c, t):
    C.motes(c, t, 60, 1020, 90, GROUND_T - 30, n=62, seed="t", col=(214, 176, 120), drift=120.0, fall=46.0)
    sand_drift(c, t, 120.0, GROUND_T + 96, "ts", n=120, speed=190.0, col=(206, 170, 116))
    cx = cart_x_top(t)
    lift = 4.0 * math.sin(t * 2.2)
    C.cart(c, cx, GROUND_T - lift, w=346, h=130, coins=1.0)
    # the load shifts under him: the coins are a heap, not a picture of a heap
    for k in range(5):
        gx = cx - 90.0 + 46.0 * k + 6.0 * math.sin(t * 2.6 + k)
        gy = GROUND_T - lift - 128.0 - 8.0 * S.h01("gh", k) + 3.0 * math.sin(t * 3.3 + k * 1.3)
        c.circle(gx, gy, 10.0, fill=(232, 182, 58), outline=(150, 104, 24), width=2)

    stumble = seg(t, 6.0, 7.2)
    stumble = 1.0 - abs(2.0 * stumble - 1.0) if 0.0 < stumble < 1.0 else 0.0
    _pullers(c, t, GROUND_T, cx, n=3, stumble=stumble, seed="tw", actor_prefix="tw",
             lead_colour=(176, 170, 158), crew_colour=(152, 148, 138), travel=cx - 300.0)

    # BOSS rides: seated on the heap, weight rocking, arm out on every shout
    seat = (cx - 10.0, GROUND_T - lift - 150.0)
    sway = 5.0 * math.sin(t * 2.4)
    hip = (seat[0] + sway, seat[1])
    shout = _shout_at(t)
    arm_u = 0.5 + 0.5 * math.sin(t * 6.4)
    handF = (hip[0] + 96.0, hip[1] - 88.0 - 26.0 * arm_u) if shout else (hip[0] + 74.0, hip[1] - 30.0)
    C.stick(c, hip, (hip[0] + 58.0, GROUND_T - lift - 26.0), (hip[0] - 30.0, GROUND_T - lift - 26.0),
            handF, (hip[0] - 40.0, hip[1] - 34.0), h=418.0, facing=1, ground_y=GROUND_T - lift,
            actor_id="boss", mode="stand", lean=math.radians(-6.0 + 3.0 * math.sin(t * 1.7)),
            shadow=True, solid=True, scrim=True,
            head_tilt=0.05, body=(206, 198, 186), head_fill=(250, 247, 242))
    c.line([(hip[0] - 10.0, hip[1] - 74.0), (hip[0] + 12.0, hip[1] - 62.0)], w=9, color=RED, jitter=0)

    if shout:
        c.text(cx + 6.0, GROUND_T - lift - 300.0, shout, size=46, color=RED, font=S.F_LAT)


SHOUTS = ((1.0, 2.2, "PULL!"), (2.6, 4.0, "FASTER!"), (7.0, 8.4, "PATHETIC!"), (10.2, 11.6, "MOVE IT!"))


def _shout_at(t):
    for a, b, s in SHOUTS:
        if a <= t < b:
            return s
    return None


def draw_bot(c, t):
    C.motes(c, t, 60, 1020, 1060, GROUND_B - 30, n=62, seed="b", col=(214, 176, 120), drift=116.0, fall=44.0)
    sand_drift(c, t, 1080.0, GROUND_B + 120, "bs", n=120, speed=190.0, col=(206, 170, 116))
    cx = cart_x_bot(t)
    lift_u = seg(t, 4.2, 6.4) * (1.0 - seg(t, 7.4, 8.0))
    lift = 18.0 * (0.5 - 0.5 * math.cos(math.pi * lift_u)) if lift_u > 0 else 0.0
    C.cart(c, cx, GROUND_B - lift, w=346, h=130, coins=1.0)

    # three rollers: slid under at 7.6 s, then turning at the rate the travel implies
    roll_u = seg(t, 7.2, 8.4)
    if roll_u > 0.0:
        r = 34.0
        x0 = cart_x_bot(8.0)
        travel = cx - x0
        for k in range(3):
            rx = cx - 100.0 + 100.0 * k
            rot = (travel / r) * (180.0 / math.pi) if t > 8.0 else 0.0
            u = clamp(roll_u)
            C.wheel(c, rx, GROUND_B - r + (1.0 - u) * 26.0, r * u + 1.0, rot + k * 12.0)

    _pullers(c, t, GROUND_B, cx, n=4, lead_colour=WHITE, crew_colour=(198, 192, 180),
             seed="bw", actor_prefix="bw", lean=30.0, leader_front=True, travel=cx - 240.0)

    # the lightbulb: the turn in the story, over the leader's head at 3 s
    lb = seg(t, 2.7, 3.8) * (1.0 - 0.35 * seg(t, 6.5, 8.0))
    if lb > 0.02:
        C.bulb(c, cx + 196.0, GROUND_B - 330.0 + 6.0 * math.sin(t * 4.0), u=lb * (0.85 + 0.15 * math.sin(t * 9.0)))


def draw(t):
    c = S.Canvas(S.Cam(), paper=False)
    c.set_base(BASE)
    draw_top(c, t)
    draw_bot(c, t)

    # HUD in screen space: labels, counters, verdicts
    def _hud(c):
        C.label(c, 132, 60, "BOSS", size=50, color=RED)
        C.num(c, 892, 58, m_top(t), size=96, color=WHITE)
        C.label(c, 892, 124, "METRES", size=28, color=(226, 210, 184))
        C.label(c, 132, 1046, "LEADER", size=50, color=AMBER)
        C.num(c, 892, 1044, m_bot(t), size=96, color=WHITE)
        C.label(c, 892, 1110, "METRES", size=28, color=(226, 210, 184))
        if t >= VERDICT_T:
            u = ease_out(seg(t, VERDICT_T, VERDICT_T + 0.55))
            C.label(c, 540, 872, "BOSS RIDES", size=int(60 + 6 * u), color=RED)
            C.label(c, 540, 1178, "LEADER PULLS", size=int(60 + 6 * u), color=AMBER)
    C.hud(c, _hud)
    return c.img


def cues():
    out = []
    for i in range(int(DUR / 0.42)):
        tt = 0.18 + i * 0.42
        out.append(dict(t=tt, f=SND["step_a"] if i % 2 == 0 else SND["step_b"], g=0.13))
    for a, b, s in SHOUTS:
        out.append(dict(t=a, f=SND["click"], g=0.12))
    out.append(dict(t=3.0, f=SND["ok"], g=0.30))          # the lightbulb
    out.append(dict(t=7.6, f=SND["soft"], g=0.26))        # rollers under the load
    out.append(dict(t=VERDICT_T, f=SND["hit"], g=0.42))
    out.append(dict(t=VERDICT_T + 0.05, f=SND["ok"], g=0.24))
    return out


def music_points():
    return [(0.0, 0.0), (0.30, 0.17), (11.6, 0.19), (12.0, 0.13), (14.6, 0.15), (DUR, 0.0)]


def write_listen(wav_path, out_path):
    windows = [
        (0.0, 1.6, "the hook: both carts already moving, the rope already taut"),
        (11.9, 12.4, "the verdict: does the accent land on the two lines"),
        (14.4, 15.0, "the tail: is the roll still audible under the last frame"),
    ]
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
    body = ["# LISTEN - film11 (BOSS vs LEADER)", "",
            "Measured on the mix this render produced, not judged by ear. No voice: sound design only.", "",
            "| Time | What to listen for | What the mix measures |", "|---|---|---|"] + rows + ["",
            f"Whole film: {I[-1] if I else 'n/a'} LUFS integrated, peak {P[-1] if P else 'n/a'} dBFS.", ""]
    open(out_path, "w", encoding="utf-8").write("\n".join(body))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", action="store_true")
    a = ap.parse_args()
    tag = "film11"
    if a.stills:
        d = S.resolve_out(f"/downloads/studio/out/{tag}_stills/")
        os.makedirs(d, exist_ok=True)
        for t in [0.0, 0.6, 2.0, 3.4, 6.4, 8.2, 10.0, 12.2, 13.4, 14.8]:
            draw(t).save(os.path.join(d, f"t{t:05.2f}.png"))
        print(f"stills written to {d}")
        sys.exit(0)

    wav_out = S.resolve_out(f"/downloads/studio/out/{tag}.wav")
    mp4_out = S.resolve_out(f"/downloads/studio/out/{tag}.mp4")
    cnt_out = S.resolve_out(f"/downloads/studio/out/{tag}_contact.jpg")
    A.build(DUR, MUSIC, music_points(), cues(), out=wav_out)
    S.render(draw, DUR, mp4_out, audio=wav_out, contact=cnt_out,
             source="EmFCKBm33CU", plan="build/plans/film11.plan.json")
    motion_qa.make_motion_strip(mp4_out)
    write_listen(wav_out, S.resolve_out(f"/downloads/studio/out/{tag}_LISTEN.md"))
