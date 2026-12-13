"""Stick film 6 - نفس الطلب (the same order).

Source structure: jpj3u8o8pv0 "Overthinker vs Doer: Same Stone" (13,911,048 views,
measured 2026-12-10 21:47 Cairo). Counter comparison: two stacked panels, one stage,
one live counter per panel, no cuts inside a panel, the counter carries the argument.

One idea: the same order, one man prepares it, one man delivers it, and the counter
shows who learns faster. No invented number: every number on screen is a count of
boxes drawn in the frame.
"""
import math, os, sys
import studio as S
import audio as A
import kit as K
from studio import (W, H, INK, ACCENT, ALARM, GREEN, SUPPORT, MUTED, CREAM,
                    seg, lerp, ease_io, ease_out, ease_in, ease_back, clamp)

DUR = 26.0
FPS = 30
PAPER_GREY = (216, 209, 195)
PANEL_T = (40, 860)       # top panel: y0, y1
PANEL_B = (880, 1360)     # bottom panel
GROUND_T = 780
GROUND_B = 1280
FLOOR = (184, 176, 162)
WALL = (226, 219, 205)
MUSIC = "audio/music/bgm-getting-it-done.mp3"
SND = dict(hit="audio/kenney-impact/impactWood_heavy_000.ogg",
           soft="audio/kenney-impact/impactSoft_medium_000.ogg",
           click="audio/kenney-interface/click_002.ogg",
           ok="audio/kenney-interface/confirmation_002.ogg",
           whoosh="audio/artisticdude-swishes/swish-3.wav")

# ---- the counter schedule: every tick is a box that exists on screen
BOT_TICKS = [1.40, 3.60, 6.40, 9.20, 12.40, 15.60, 18.40]
TOP_PENDING = [3.00, 6.50, 10.00, 13.50, 17.00]
TOP_DELIVER = 20.90
CAPS = [(0.30, 3.20, "نفس الطلب", "الطلب"),
        (3.40, 6.60, "واحد بيجهّز", "بيجهّز"),
        (6.80, 9.60, "وواحد بيسلّم", "بيسلّم"),
        (9.80, 13.00, "كل تسليم بيعلّمه", "بيعلّمه"),
        (13.20, 16.60, "والتجهيز لسه شغال", "شغال"),
        (17.00, 20.40, "العدّاد بيحكم", "العدّاد"),
        (20.80, 23.40, "اللي بيسلّم بيتعلم", "بيتعلم"),
        (23.60, 25.80, "ابدأ بطلب واحد", "بطلب")]


LINE = SUPPORT


def panel(c, y0, y1):
    c.rect(24, y0, W - 48, y1 - y0, fill=PAPER_GREY, outline=LINE, width=5, r=28, tag="panel")


def ground(c, gy):
    c.line([(40, gy), (W - 40, gy)], w=6, color=LINE, jitter=0.8, seed=("g", gy))


def pending_box(c, x, y, s, u):
    """an outlined box: planned, not delivered"""
    s2 = s * ease_back(u)
    c.rect(x - s2 / 2, y - s2, s2, s2, fill=None, outline=SUPPORT, width=4, r=8)
    c.line([(x - s2 * 0.22, y - s2 * 0.5), (x + s2 * 0.22, y - s2 * 0.5)], w=3, color=SUPPORT, jitter=0.4, seed=("pb", x))


def done_box(c, x, y, s, u):
    s2 = s * ease_back(u)
    c.rect(x - s2 / 2, y - s2, s2, s2, fill=CREAM, outline=INK, width=5, r=8)
    c.line([(x - s2 * 0.22, y - s2 * 0.52), (x + s2 * 0.22, y - s2 * 0.52)], w=4, color=INK, jitter=0.4, seed=("db", x))
    c.line([(x - s2 * 0.30, y - s2 * 0.20), (x - s2 * 0.06, y - s2 * 0.06), (x + s2 * 0.30, y - s2 * 0.44)],
           w=4, color=GREEN, jitter=0.4, seed=("ck", x))


def counter(c, x, y, value, label, color=INK, pop=0.0):
    def _d(c):
        sz = 96 + 26 * pop
        c.text(x, y, str(int(value)), size=sz, color=color, font=S.F_LAT, maxw=420)
        c.text(x, y + 76, label, size=38, color=SUPPORT, font=S.F_ARB)
    K.hud(c, _d)


def label_plate(c, x, y, txt, color):
    def _d(c):
        wd = c.textw(txt, 46, S.F_ARB) + 52
        c.rect(x - wd / 2, y - 34, wd, 68, fill=CREAM, outline=color, width=4, r=20)
        c.text(x, y, txt, size=46, color=color, font=S.F_ARB)
    K.hud(c, _d)


def pop(t, t0, dur=0.30):
    return S.pulse(t, t0, dur)


def bot_count(t):
    n = 0
    for i, tk in enumerate(BOT_TICKS):
        if t >= tk: n = i + 1
    return n


def top_count(t):
    return 1 if t >= TOP_DELIVER else 0


BEATS = sorted(set(BOT_TICKS + TOP_PENDING + [c[0] for c in CAPS] + [TOP_DELIVER, 8.0, 20.8, 23.6]))


def draw(t):
    base = S.Cam(1.0 + 0.030 * ease_io(t / DUR), 540, 700)
    c = S.Canvas(S.Cam.beat(base, t, BEATS, punch=0.014, ramp=0.12))

    # ---------------- top panel: preparing
    panel(c, *PANEL_T)
    c.rect(28, 44, W - 56, GROUND_T - 44, fill=WALL, outline=None, r=26)
    c.rect(28, GROUND_T, W - 56, PANEL_T[1] - GROUND_T - 4, fill=FLOOR, outline=None, r=0)
    ground(c, GROUND_T)
    for k in range(2):
        yy = 190 + k * 130
        c.line([(690, yy), (1010, yy)], w=4, color=(198, 191, 178), jitter=0.5, seed=("sh", k))
        for m in range(3):
            c.rect(710 + m * 100, yy - 56, 50, 50, fill=None, outline=(198, 191, 178), width=3, r=4)
    c.rect(560, GROUND_T - 130, 430, 130, fill=(206, 199, 186), outline=LINE, width=6, r=12)
    for i, tk in enumerate(TOP_PENDING):
        if t >= tk:
            u = seg(t, tk, tk + 0.22)
            pending_box(c, 630 + (i % 3) * 112, GROUND_T - 130 - (i // 3) * 104, 88, u)
    if t >= 8.0:
        u = ease_out(seg(t, 8.0, 8.4))
        c.rect(596, GROUND_T - 186, 170 * u, 104 * u, fill=CREAM, outline=INK, width=5, r=6)
        for k in range(3):
            if u > 0.5:
                c.line([(612, GROUND_T - 160 + k * 24), (612 + 136 * u, GROUND_T - 160 + k * 24)],
                       w=4, color=SUPPORT, jitter=0.4, seed=("pl", k))
    meas = 0.5 + 0.5 * math.sin(t * 2.6)
    c.person(330, GROUND_T, h=430,
             pose=dict(lean=6, ls=lerp(44, 86, meas), le=lerp(8, -22, meas),
                       rs=26, re=8, lh=6, lk=2, rh=-8, rk=2, brow=-5, mouth="flat"),
             look=0.5)
    if t >= TOP_DELIVER:
        done_box(c, 560, GROUND_T, 88, seg(t, TOP_DELIVER, TOP_DELIVER + 0.2))
    label_plate(c, 130, 118, "بيفكّر", ALARM)
    counter(c, 910, 112, top_count(t), "طلب مسلّم", ALARM, pop=pop(t, TOP_DELIVER, 0.5))

    # ---------------- bottom panel: delivering
    panel(c, *PANEL_B)
    c.rect(28, PANEL_B[0] + 4, W - 56, GROUND_B - PANEL_B[0] - 4, fill=WALL, outline=None, r=26)
    c.rect(28, GROUND_B, W - 56, PANEL_B[1] - GROUND_B - 4, fill=FLOOR, outline=None, r=0)
    ground(c, GROUND_B)
    c.rect(760, GROUND_B - 96, 260, 96, fill=(206, 199, 186), outline=LINE, width=5, r=10)
    n = bot_count(t)
    for i in range(n):
        tk = BOT_TICKS[i]
        u = seg(t, tk, tk + 0.20)
        cx = 800 + (i % 3) * 88
        cy = GROUND_B - 96 - (i // 3) * 88
        done_box(c, cx, cy, 78, u)
    act = 0.5 + 0.5 * math.sin(t * 5.2)
    c.person(200, GROUND_B, h=300,
             pose=dict(lean=10, ls=lerp(58, 100, act), le=lerp(6, -24, act),
                       rs=lerp(24, 58, act), re=lerp(4, -16, act),
                       lh=6, lk=2, rh=-6, rk=2, brow=-6, mouth="smile"),
             look=0.7)
    done_box(c, 292, GROUND_B - 120, 80, 1.0 if t < 1.5 else max(0.0, 1.0 - seg(t, 1.4, 1.7)))
    label_plate(c, 130, 946, "بيبدأ", GREEN)
    last = BOT_TICKS[max(0, n - 1)] if n else 0.0
    counter(c, 430, 918, n, "طلب مسلّم", GREEN, pop=pop(t, last, 0.45) if n else 0.0)

    # ---------------- captions, in clear paper below both panels
    for t0, t1, line, em in CAPS:
        if t0 <= t < t1:
            a = min(1.0, seg(t, t0, t0 + 0.16), 1.0 - seg(t, t1 - 0.14, t1))
            S.caption(c, line, em=em, alpha=max(0.0, a), wmax=460, y=1390)
            break

    if 20.80 <= t < 23.40:
        u = ease_out(seg(t, 20.80, 21.10))
        c.line([(70, 1650), (1010, 1650)], w=4 * u, color=MUTED, jitter=0.6, seed="fin")
    return c.img


def cues():
    out = []
    for tk in BOT_TICKS:
        out.append(dict(t=tk, f=SND["click"], g=0.30))
        out.append(dict(t=tk + 0.02, f=SND["soft"], g=0.16))
    for tk in TOP_PENDING:
        out.append(dict(t=tk, f=SND["soft"], g=0.13))
    out.append(dict(t=8.05, f=SND["soft"], g=0.12))
    out.append(dict(t=TOP_DELIVER, f=SND["ok"], g=0.34))
    for t0, _, _, _ in CAPS:
        out.append(dict(t=max(0.02, t0 + 0.01), f=SND["click"], g=0.10))
    out.append(dict(t=20.80, f=SND["hit"], g=0.34))
    out.append(dict(t=23.62, f=SND["soft"], g=0.16))
    return out


def music_points():
    return [(0.0, 0.0), (0.4, 0.16), (20.4, 0.16), (20.6, 0.05), (20.9, 0.13),
            (23.4, 0.13), (23.6, 0.06), (25.4, 0.06), (DUR, 0.0)]


if __name__ == "__main__":
    if "--stills" in sys.argv:
        d = "/downloads/studio/out/film6_stills"
        os.makedirs(d, exist_ok=True)
        for t in [0.0, 1.0, 1.45, 4.45, 7.45, 8.6, 10.45, 13.45, 16.45, 18.9, 20.65, 20.95, 21.4, 23.7, 25.5]:
            draw(t).save(f"{d}/t{t:05.2f}.png")
        print("stills written")
        sys.exit(0)
    A.build(DUR, MUSIC, music_points(), cues(), out="/downloads/studio/out/film6.wav")
    S.render(draw, DUR, "/downloads/studio/out/film6.mp4", audio="/downloads/studio/out/film6.wav",
             contact="/downloads/studio/out/film6_contact.jpg")
