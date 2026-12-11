"""film12 - ACTION vs HOPE / نفس الغرفة، نفس المية (33.0 s, two stacked panels, 0 cuts).

Built to the shape of fCuHLv8N8LM (33 s, 1,154,043 views read off the page 2026-12-11, and
my own frame teardown in ref/TEARDOWN-fCuHLv8N8LM.md): one slate-blue room per panel, a
bursting pipe on the left, a table in the middle, a locked EXIT door on the right, one
translucent water line rising through both panels, and a question at 87% of the runtime.

What is ours: our room, our two men, our depth readout, our drain. The source supplies the
two-panel comparison and the rising clock.

No voice: sound design only (hard rule, skills/laman/SKILL.md "Where a voice is allowed").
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

DUR = 33.0
FPS = 30
SEAM = (900, 950)
GROUND_T = 830
GROUND_B = 1600
CHIN_T = 600
CHIN_B = 1370
RISE_END = 26.0
PAYOFF_T = 28.7          # 87.0%
COUNTER_END = 28.8

WHITE = (238, 240, 244)
PALE = (206, 214, 222)
WARM = (250, 216, 140)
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
    panels=[dict(y0=0, y1=SEAM[0], ground_y=GROUND_T, edge=(96, 116, 132), edge2=(40, 52, 64)),
            dict(y0=SEAM[1], y1=H, ground_y=GROUND_B, edge=(96, 116, 132), edge2=(40, 52, 64))],
    sky=((25, 34, 52), (52, 66, 84)),
    floor=((52, 62, 74), (26, 32, 40)),
    haze=(GROUND_T - 150, GROUND_T + 10, (96, 128, 152), 34),
    lamps=[
        dict(x=300, y=120, ground_y=GROUND_T, spread=300, pool_rx=300, pool_ry=40, strength=0.42,
             colour=(150, 186, 210), bulb=False),
        dict(x=800, y=120, ground_y=GROUND_T, spread=300, pool_rx=300, pool_ry=40, strength=0.42,
             colour=(150, 186, 210), bulb=False),
        dict(x=300, y=1010, ground_y=GROUND_B, spread=300, pool_rx=300, pool_ry=40, strength=0.38,
             colour=(150, 186, 210), bulb=False),
        dict(x=800, y=1010, ground_y=GROUND_B, spread=300, pool_rx=300, pool_ry=40, strength=0.38,
             colour=(150, 186, 210), bulb=False),
    ],
)
_sd = S.ImageDraw.Draw(BASE)
_sd.rectangle([0, SEAM[0], W, SEAM[1]], fill=(4, 5, 7))
_sd.line([(0, SEAM[0]), (W, SEAM[0])], fill=(96, 116, 132), width=3)
_sd.line([(0, SEAM[1]), (W, SEAM[1])], fill=(96, 116, 132), width=3)
# floor grate lines, drawn once into the base
for _gy in (GROUND_T, GROUND_B):
    for _k in range(14):
        _x = 60 + _k * 74
        _sd.line([(_x, _gy + 6), (_x, _gy + 34)], fill=(70, 82, 94), width=3)
    # tiled wall: courses and grout, so the room has a surface and not a flat wash
    for _ty in range(_gy - 420, _gy, 84):
        _sd.line([(0, _ty), (W, _ty)], fill=(44, 56, 70), width=2)
        _off = 46 if (_ty // 84) % 2 else 0
        for _tx in range(_off, W, 92):
            _sd.line([(_tx, _ty), (_tx, _ty + 84)], fill=(42, 54, 68), width=2)
    for _k in range(26):
        _bx = S.h01("box", _gy, _k) * (W - 80) + 20
        _by = _gy - 40 - S.h01("by", _gy, _k) * 240
        _bw = 26 + 40 * S.h01("bw", _gy, _k)
        _sd.rectangle([_bx, _by, _bx + _bw, _by + _bw * 0.8], fill=(40, 50, 62), outline=(30, 38, 48), width=2)


def water_y(t, ground, chin):
    u = clamp(t / RISE_END)
    return lerp(ground, chin, 0.45 * u + 0.55 * smooth(u))


def depth_cm(t, ground, chin, drained=False):
    wy = water_y(t, ground, chin)
    if drained:
        wy = lerp(wy, ground, clamp(seg(t, 27.0, 29.6)))
    return int(round((ground - wy) / (ground - chin) * 160.0))


# ---------------------------------------------------------------- poses
def pose_at(keys, t):
    """Piecewise pose from a keyframe list: (t, x, hip_dy, arms).

    x and hip_dy interpolate; the arm pose is whichever key is nearer, because an arm
    between two poses is not a pose.
    """
    if t <= keys[0][0]:
        return keys[0][1], keys[0][2], keys[0][3]
    for i in range(len(keys) - 1):
        t0, x0, y0, a0 = keys[i]
        t1, x1, y1, a1 = keys[i + 1]
        if t0 <= t <= t1:
            u = 0.0 if t1 <= t0 else (t - t0) / (t1 - t0)
            e = ease_io(u)
            return lerp(x0, x1, e), lerp(y0, y1, e), (a1 if u > 0.5 else a0)
    return keys[-1][1], keys[-1][2], keys[-1][3]


def hands_for(arms, hip, shoulder, facing, t):
    sx, sy = shoulder
    if arms == "up":
        return (sx + facing * 26.0, sy - 92.0), (sx - facing * 26.0, sy - 92.0)
    if arms == "out":
        return (sx + facing * 96.0, sy - 26.0), (sx - facing * 96.0, sy - 26.0)
    if arms == "pray":
        return (sx + facing * 12.0, sy - 74.0 + 4.0 * math.sin(t * 3.0)), (sx - facing * 12.0, sy - 74.0 + 4.0 * math.sin(t * 3.0))
    if arms == "reach":
        return (sx + facing * 88.0, sy - 46.0), (sx + facing * 60.0, sy - 10.0)
    if arms == "phone":
        return (sx + facing * 34.0, sy - 62.0), (sx + facing * 6.0, sy - 30.0)
    if arms == "hip":
        return (sx + facing * 40.0, sy + 46.0), (sx - facing * 40.0, sy + 46.0)
    if arms == "push":
        return (sx + facing * 76.0, sy - 24.0), (sx + facing * 70.0, sy + 12.0)
    if arms == "swim":
        return ((sx + facing * 92.0, sy - 30.0 + 16.0 * math.sin(t * 4.0)),
                (sx - facing * 30.0, sy + 26.0 - 12.0 * math.sin(t * 4.0)))
    return (sx + facing * 30.0, sy + 60.0), (sx - facing * 30.0, sy + 60.0)


TOP_KEYS = [
    (0.0, 852.0, 0.0, "push"),
    (3.0, 852.0, 0.0, "up"),
    (6.8, 820.0, 0.0, "reach"),
    (8.4, 760.0, 0.0, "push"),
    (9.6, 470.0, 0.0, "reach"),
    (13.0, 452.0, 0.0, "down"),
    (14.4, 806.0, 0.0, "reach"),
    (17.4, 806.0, -150.0, "up"),
    (20.4, 700.0, -186.0, "swim"),
    (22.6, 380.0, -206.0, "swim"),
    (27.0, 372.0, -60.0, "down"),
    (28.4, 372.0, 0.0, "down"),
    (31.6, 852.0, 0.0, "reach"),
    (33.0, 852.0, 0.0, "up"),
]
BOT_KEYS = [
    (0.0, 560.0, 0.0, "out"),
    (3.0, 560.0, 0.0, "out"),
    (5.0, 560.0, -150.0, "up"),
    (6.6, 560.0, -150.0, "phone"),
    (9.6, 800.0, 0.0, "push"),
    (12.0, 560.0, -150.0, "down"),
    (16.0, 560.0, -150.0, "down"),
    (18.0, 560.0, -150.0, "hip"),
    (20.6, 560.0, -150.0, "pray"),
    (33.0, 560.0, -150.0, "pray"),
]

LINES_TOP = ((6.6, 8.6, "LOCKED."), (18.0, 20.0, "CLIMB."), (24.0, 26.4, "THE DRAIN."), (29.2, 31.6, "OUT."))
LINES_BOT = ((1.0, 3.0, "WHO DID THIS?!"), (4.6, 6.4, "HELP!"), (6.8, 8.8, "NO SIGNAL."),
             (9.8, 11.8, "LOCKED."), (12.6, 15.4, "SOMEONE WILL COME."), (16.4, 19.0, "WHY ME?"))


def _line(t, table):
    for a, b, s in table:
        if a <= t < b:
            return s
    return None


def draw_panel(c, t, which):
    top = which == "top"
    gy = GROUND_T if top else GROUND_B
    chin = CHIN_T if top else CHIN_B
    keys = TOP_KEYS if top else BOT_KEYS
    x, hip_dy, arms = pose_at(keys, t)

    # the room: pipe, table, door, and the room never sits still
    C.pipe(c, 128.0, gy - 250.0, burst=1.0, t=t, side=1, col=(104, 128, 142))
    C.table(c, 560.0, gy, w=264.0, h=172.0)
    lit = 0.0
    open_u = 0.0
    if top:
        lit = clamp(seg(t, 31.0, 32.4))
        open_u = clamp(seg(t, 31.0, 32.2))
    C.exit_door(c, 900.0, gy, h=306.0, w=180.0, open_u=open_u, lit=lit)

    # the man
    h = 362.0
    # a working body never holds still: 4 px of weight shift on a 2 s cycle, plus breath
    ph = 0.0 if top else 1.7
    hip = (x + 4.0 * math.sin(t * 2.1 + ph), gy + hip_dy - 0.46 * h + 3.0 * math.sin(t * 1.7 + ph))
    shoulder = (hip[0], hip[1] - 0.30 * h)
    hs = hands_for(arms, hip, shoulder, 1, t)
    handF, handB = hs[0], hs[1]
    if len(hs) == 1:
        handB = (shoulder[0] - 40.0, shoulder[1] + 40.0)
    C.stick(c, hip, (hip[0] + 30.0, gy + hip_dy), (hip[0] - 34.0, gy + hip_dy), handF, handB,
            h=h, facing=1, ground_y=gy + hip_dy, actor_id=("action" if top else "hope"),
            mode="react", lean=math.radians(4.0 + 2.0 * math.sin(t * 1.5 + ph)),
            solid=True, scrim=True, shadow=True,
            body=WHITE if top else PALE, head_fill=(250, 252, 254))

    # the key, the phone, the tool: one held object, drawn where the hand is
    if top and 3.0 <= t < 17.4:
        kx = handF[0] + 8.0
        ky = handF[1] - 10.0 + (60.0 * seg(t, 14.4, 16.4))
        c.circle(kx, ky, 9.0, fill=(238, 206, 96), outline=(40, 36, 30), width=2)
        c.line([(kx, ky + 8.0), (kx, ky + 26.0)], w=4, color=(238, 206, 96), jitter=0)
    if not top and 6.6 <= t < 9.6:
        c.rect(handF[0] - 9.0, handF[1] - 16.0, 18.0, 30.0, fill=(38, 44, 52), outline=(200, 206, 214), width=2, r=3)

    # rising water, its ripple, its bubbles, and the drain at the end
    wy = water_y(t, gy, chin)
    drain = clamp(seg(t, 27.0, 29.6)) if top else 0.0
    if drain > 0.0:
        wy = lerp(wy, gy, drain)
    C.water(c, wy, gy, col=(58, 108, 140), alpha=112)
    C.ripple(c, t, wy, 10, W - 10, col=(206, 226, 240), amp=3.2, seed=("rp", which))
    C.bubbles(c, t, 30, W - 30, wy, gy, n=38, seed=("bb", which), rise=120.0)

    # spray mist drifting across the room: large-area motion from frame 0, so the picture is
    # moving before the first caption arrives
    for k in range(70):
        my = gy - 40.0 - S.h01("my", which, k) * 260.0
        spd = 120.0 + 150.0 * S.h01("mv", which, k)
        mx = ((S.h01("mx", which, k) * W + t * spd) % (W + 140.0)) - 70.0
        c.circle(mx, my + 8.0 * math.sin(t * 2.0 + k), 1.6 + 2.2 * S.h01("mr", which, k),
                 fill=(186, 214, 232), outline=None)

    line = _line(t, LINES_TOP if top else LINES_BOT)
    if line:
        c.text(540, (gy - 330.0) if top else (gy - 300.0), line, size=44,
               color=RED if line in ("LOCKED.", "NO SIGNAL.") else WHITE, font=S.F_LAT)


def draw(t):
    c = S.Canvas(S.Cam(), paper=False)
    c.set_base(BASE)
    draw_panel(c, t, "top")
    draw_panel(c, t, "bottom")

    def _hud(c):
        C.label(c, 96, 56, "ACTION", size=40, color=WHITE, anchor="lm")
        C.num(c, 1004, 58, depth_cm(t, GROUND_T, CHIN_T, drained=True), size=54, color=(196, 220, 236), anchor="rm")
        C.label(c, 96, 1010, "HOPE", size=40, color=PALE, anchor="lm")
        C.num(c, 1004, 1012, depth_cm(t, GROUND_B, CHIN_B), size=54, color=(196, 220, 236), anchor="rm")
        if t >= PAYOFF_T:
            u = ease_out(seg(t, PAYOFF_T, PAYOFF_T + 0.5))
            C.label(c, 540, 250, "WHICH ONE ARE YOU?", size=int(58 + 8 * u), color=WHITE)
    C.hud(c, _hud)
    return c.img


def cues():
    out = []
    for i in range(int(DUR / 0.5)):
        out.append(dict(t=0.2 + i * 0.5, f=SND["step_a"] if i % 2 == 0 else SND["step_b"], g=0.10))
    for a, b, s in LINES_TOP + LINES_BOT:
        out.append(dict(t=a, f=SND["click"], g=0.11))
    out.append(dict(t=3.0, f=SND["ok"], g=0.20))
    out.append(dict(t=27.0, f=SND["soft"], g=0.30))     # the drain opens
    out.append(dict(t=31.0, f=SND["ok"], g=0.30))       # the door opens
    out.append(dict(t=PAYOFF_T, f=SND["hit"], g=0.42))
    return out


def music_points():
    return [(0.0, 0.0), (0.4, 0.16), (24.0, 0.18), (27.0, 0.10), (31.0, 0.20), (DUR - 0.4, 0.14), (DUR, 0.0)]


def write_listen(wav_path, out_path):
    windows = [(0.0, 1.6, "the hook: pipe already bursting, water already moving"),
               (27.0, 27.6, "the drain: does the room audibly change"),
               (31.0, 31.6, "the door: the resolution accent")]
    rows = []
    for t0, t1, what in windows:
        err = subprocess.run(["ffmpeg", "-v", "info", "-ss", str(t0), "-t", str(t1 - t0), "-i", wav_path,
                              "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        I = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
        P = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
        rows.append(f"| {t0:.1f}-{t1:.1f} | {what} | measured {I[-1] if I else 'n/a'} LUFS, peak {P[-1] if P else 'n/a'} dBFS |")
    err = subprocess.run(["ffmpeg", "-v", "info", "-i", wav_path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    P = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
    body = ["# LISTEN - film12 (ACTION vs HOPE)", "",
            "Measured on the mix this render produced. No voice: sound design only.", "",
            "| Time | What to listen for | What the mix measures |", "|---|---|---|"] + rows + ["",
            f"Whole film: {I[-1] if I else 'n/a'} LUFS integrated, peak {P[-1] if P else 'n/a'} dBFS.", ""]
    open(out_path, "w", encoding="utf-8").write("\n".join(body))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", action="store_true")
    a = ap.parse_args()
    tag = "film12"
    if a.stills:
        d = S.resolve_out(f"/downloads/studio/out/{tag}_stills/")
        os.makedirs(d, exist_ok=True)
        for t in [0.0, 1.4, 6.8, 9.8, 14.0, 18.0, 22.0, 27.4, 29.4, 32.0]:
            draw(t).save(os.path.join(d, f"t{t:05.2f}.png"))
        print(f"stills written to {d}")
        sys.exit(0)
    wav_out = S.resolve_out(f"/downloads/studio/out/{tag}.wav")
    mp4_out = S.resolve_out(f"/downloads/studio/out/{tag}.mp4")
    cnt_out = S.resolve_out(f"/downloads/studio/out/{tag}_contact.jpg")
    A.build(DUR, MUSIC, music_points(), cues(), out=wav_out)
    S.render(draw, DUR, mp4_out, audio=wav_out, contact=cnt_out,
             source="fCuHLv8N8LM", plan="build/plans/film12.plan.json")
    motion_qa.make_motion_strip(mp4_out)
    write_listen(wav_out, S.resolve_out(f"/downloads/studio/out/{tag}_LISTEN.md"))
