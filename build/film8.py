"""Stick film 8 - MOTIVATION vs DISCIPLINE vs OBSESSION: 365 Days on One Bar.
Replicates the measured MindFrame source (MBghiGJ6Gso, 33,024,038 views) with the
studio's own drawing: one locked-off night stage, a persistent scoreboard header
(DAY + three live rep counters), one pull-up bar, three faceless capsule figures.
  - Motivation: reps 1->8, stalls, drops at 6s, sits cross-legged breathing forever.
  - Discipline: steady reps, calm hands-on-hips floor rests between sets.
  - Obsession: fastest reps, red glow -> cracks -> bleeding shoulder + blood pool
    -> left arm detaches at 39s, continues one-armed pull-ups to 66,359.
  - Day jumps: DAY 1 (0-14s) -> card -> DAY 30 (16-23s) -> card -> DAY 100
    (25-34s, diagonal rain) -> card -> DAY 365 (36-49s, falling snow).
  - End: NEVER FINISHED. (40s) -> WHO'S GONNA CARRY THE BOATS? (43s) ->
    WHICH ONE ARE YOU? (48s). No end card, no fade: hard cut, loop-ready.
Motion contract (0.90x source): energy >= 2.79, first 3s >= 4.40, verdict
window >= 3.36, longest still <= 3.0s. Micro-carriers in EVERY 2s window:
counters ticking, bar sway, lamp pulse, dust motes, rain, snow, breathing.
"""
import argparse
import math
import os
import sys
import numpy as np
import studio as S
import audio as A
import motion_qa
from studio import (W, H, seg, lerp, ease_io, ease_out, ease_in, smooth, clamp, h01)

DUR = 50.0
FPS = 30
BAR_Y = 600
GROUND_Y = 1560
HEADER_BOTTOM = 520

WHITE = (242, 239, 233)
SOFT_WHITE = (206, 201, 193)
RED = (224, 36, 36)
DARK_RED = (150, 18, 18)
BLOOD = (180, 20, 20)
LAMP_WARM = (252, 232, 185)

AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

COPY = {
    "en": dict(
        names=["MOTIVATION", "DISCIPLINE", "OBSESSION"],
        day_fmt=lambda d: f"DAY {d}",
        card_fmt=lambda d: f"{d} DAYS LATER",
        captions=[
            (7.0, 8.0, "motivation", "I'LL NEVER MAKE IT.", "NEVER"),
            (8.0, 9.0, "motivation", "I'M NOT GOOD ENOUGH.", "ENOUGH."),
            (9.0, 11.0, "obsession", "I'LL NEVER STOP.", "NEVER"),
            (26.0, 28.0, "motivation", "IT'S IMPOSSIBLE.", "IMPOSSIBLE."),
            (28.0, 30.0, "motivation", "HE WAS LUCKY.", "LUCKY."),
            (37.0, 39.0, "motivation", "I'LL START TOMORROW.", "TOMORROW."),
        ],
        verdicts=[
            (40.0, 43.0, "NEVER FINISHED.", "NEVER", 64),
            (43.0, 48.0, "WHO'S GONNA CARRY THE BOATS?", "BOATS?", 54),
            (48.0, 50.0, "WHICH ONE ARE YOU?", "YOU?", 72),
        ],
    ),
    "ar": dict(
        names=["الحماس", "الانضباط", "الهوس"],
        day_fmt=lambda d: "يوم " + str(d).translate(AR_DIGITS),
        card_fmt=lambda d: "بعد " + str(d).translate(AR_DIGITS) + " يوم",
        captions=[
            (7.0, 8.0, "motivation", "مستحيل أوصل.", "مستحيل"),
            (8.0, 9.0, "motivation", "أنا مش كفاية.", "مش"),
            (9.0, 11.0, "obsession", "مش هقف أبدًا.", "أبدًا"),
            (26.0, 28.0, "motivation", "ده مستحيل.", "مستحيل"),
            (28.0, 30.0, "motivation", "هو كان محظوظ.", "محظوظ"),
            (37.0, 39.0, "motivation", "هبدأ بكرة.", "بكرة"),
        ],
        verdicts=[
            (40.0, 43.0, "ماخلصش أبدًا.", "أبدًا", 64),
            (43.0, 48.0, "مين هيشيل المركب؟", "مين", 54),
            (48.0, 50.0, "إنت مين فيهم؟", "مين", 72),
        ],
    ),
}

# --- rep schedules: (window_start, window_end, counter_base, [rep completion times]) ---
MOT_REPS = [0.0, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 2.8]
DISC_WINDOWS = [
    (0.0, 14.0, 0, [1.2, 2.4, 3.6, 4.8, 6.0, 7.2, 8.4, 9.6, 10.8, 12.0, 13.2, 14.4]),
    (16.0, 23.0, 1347, [16.8, 18.2, 19.6, 21.0, 22.4]),
    (25.0, 34.0, 4238, [26.5, 31.0]),
    (36.0, 49.0, 16454, [38.5, 41.5, 44.5, 47.5]),
]
OBS_WINDOWS = [
    (0.0, 14.0, 0, [0.38 * k for k in range(37)]),
    (16.0, 23.0, 5691, [16.4 + 0.33 * k for k in range(20)]),
    (25.0, 34.0, 18488, [25.4 + 0.4 * k for k in range(22)]),
    (36.0, 49.0, 66343, [36.4 + 0.75 * k for k in range(16)]),
]
# Discipline floor rests: (drop_start, next_rise_start) per gap; stand_u ramps 0->1
# over the first 0.25s and back 1->0 over the last 0.35s.
DISC_STANDS = [(27.3, 30.1), (31.8, 35.5), (39.3, 40.6), (42.3, 43.6), (45.3, 46.6), (48.3, 50.5)]
CARDS = [(15.0, 16.0, 30), (24.0, 25.0, 100), (35.0, 36.0, 365)]

COL_X = {"motivation": 330.0, "discipline": 540.0, "obsession": 750.0}
H_FIG = 360.0
TORSO = 0.315 * H_FIG
UPPER, FORE = 0.185 * H_FIG, 0.175 * H_FIG

MUSIC_BED = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "film8_bed.wav")
IMPACT_WAV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "film8_impact.wav")

_BASE_STAGE = S.build_lit_stage(
    panels=[dict(y0=0, y1=H, ground_y=GROUND_Y)],
    lamps=[
        dict(x=150, y=520, panel_top=520, ground_y=GROUND_Y, spread=300, pool_rx=240, pool_ry=48, strength=0.9),
        dict(x=930, y=520, panel_top=520, ground_y=GROUND_Y, spread=300, pool_rx=240, pool_ry=48, strength=0.9),
    ],
    bg=(7, 7, 9),
    floor_col=(36, 30, 24),
)
_sd = S.ImageDraw.Draw(_BASE_STAGE)
# chain-link fence band behind the figures (y 1320..1560): horizontals, verticals, diagonals
for _fy in (1380, 1460, 1540):
    _sd.line([(0, _fy), (W, _fy)], fill=(46, 42, 38), width=2)
for _fx in range(0, W + 72, 72):
    _sd.line([(_fx, 1320), (_fx, 1560)], fill=(40, 36, 32), width=2)
for _k in range(16):
    _x0 = _k * 72 - 80
    _sd.line([(_x0, 1560), (_x0 + 160, 1320)], fill=(34, 30, 28), width=2)
    _sd.line([(_x0 + 160, 1560), (_x0, 1320)], fill=(34, 30, 28), width=2)
# ground pebbles and cracks (static texture on the floor band)
for _k in range(26):
    _px = h01("pgx", _k) * 1080.0
    _py = 1580.0 + h01("pgy", _k) * 320.0
    _pr = 3.0 + 7.0 * h01("pgr", _k)
    _sd.ellipse([_px - _pr, _py - _pr * 0.5, _px + _pr, _py + _pr * 0.5], fill=(28, 24, 20))


def counter_at(t, windows):
    """Live counter value at time t from (window, base, rep-times) schedule."""
    for w0, w1, base, reps in windows:
        if w0 - 0.5 <= t <= w1 + 0.5:
            done = sum(1 for r in reps if r <= t + 1e-9)
            return base + done
    # inside a card gap: hold the last window's end value
    val = 0
    for w0, w1, base, reps in windows:
        if t >= w1:
            val = base + len(reps)
    return val


def day_at(t):
    if t < 15.0:
        return 1
    if t < 24.0:
        return 30
    if t < 35.0:
        return 100
    return 365


def card_at(t):
    for t0, t1, d in CARDS:
        if t0 <= t < t1:
            return d, t0, t1
    return None


def bar_sway(t):
    return 5.0 * math.sin(2.0 * math.pi * t / 1.3) + 2.5 * math.sin(2.0 * math.pi * t / 0.62)


def rep_lift(t, rep_times):
    """Vertical pull-up lift (0..90 px) from a list of rep-completion times.
    Fast spacing (<0.8s) is a continuous sinusoid; slow spacing is a per-rep
    rise (45% of spacing, capped 0.9s) + lower (55%, capped 0.8s)."""
    if not rep_times:
        return 0.0
    spacing = (rep_times[1] - rep_times[0]) if len(rep_times) > 1 else 1.0
    if spacing < 0.8:
        r0 = rep_times[0]
        if t < r0 - spacing / 2.0:
            return 0.0
        return 90.0 * (0.5 + 0.5 * math.cos(2.0 * math.pi * (t - r0) / spacing))
    rise = min(0.45 * spacing, 0.9)
    lower = min(0.55 * spacing, 0.8)
    lift = 0.0
    for r in rep_times:
        if r - rise <= t < r:
            lift = 90.0 * smooth((t - (r - rise)) / rise)
        elif r <= t < r + lower:
            lift = 90.0 * (1.0 - smooth((t - r) / lower))
    return lift


def window_reps(t, windows):
    for w0, w1, _base, reps in windows:
        if w0 - 0.5 <= t <= w1 + 0.5:
            return reps
    return []


def stand_u(t):
    u = 0.0
    for a, b in DISC_STANDS:
        if a <= t < b:
            up = smooth(seg(t, a, a + 0.25))
            dn = 1.0 - smooth(seg(t, b - 0.35, b))
            u = max(u, min(up, dn))
    return u


def fmt_count(v):
    return f"{int(v):,}"


def draw_segmented(c, cx, y, text, em, size, font, rtl=False):
    """One caption with the emphasis word in red, centered as a whole."""
    i = text.find(em)
    parts = []
    if i > 0:
        parts.append((text[:i], WHITE))
    parts.append((em, RED))
    if i + len(em) < len(text):
        parts.append((text[i + len(em):], WHITE))
    widths = [c.textw(p, size, font) for p, _ in parts]
    total = sum(widths)
    if rtl:
        x = cx + total / 2.0
        for (p, col), w in zip(parts, widths):
            c.text(x, y, p, size=size, color=col, anchor="rm", font=font)
            x -= w
    else:
        x = cx - total / 2.0
        for (p, col), w in zip(parts, widths):
            c.text(x, y, p, size=size, color=col, anchor="lm", font=font)
            x += w


def _draw_dust_motes(c, t):
    for k in range(36):
        bx = 120.0 + h01("mx", k) * 840.0
        by = 560.0 + h01("my", k) * 940.0
        mx = bx + 26.0 * math.sin(t * (0.65 + 0.25 * h01("mf", k)) + k)
        my = by - ((t * 14.0 + k * 23.0) % 70.0)
        r = 2.0 + 1.8 * h01("mr", k)
        c.circle(mx, my, r, fill=(195, 175, 140), outline=None)


def _draw_air_motes(c, t):
    """Faint motes drifting across the whole stage, all 50 s: the dry-day
    micro-carrier that keeps the bottom panel alive before the rain/snow."""
    for k in range(48):
        x = (h01("ax", k) * 1080.0 + 12.0 * t) % 1080.0
        y = 620.0 + (h01("ay", k) * 1280.0 - 9.0 * t) % 1280.0
        r = 2.5 + 2.0 * h01("ar", k)
        c.circle(x, y, r, fill=(190, 180, 160), outline=None)


def _draw_rain(c, t):
    for k in range(140):
        x0 = h01("rx", k) * 1080.0
        y0 = h01("ry", k) * 1100.0
        x = (x0 + 140.0 * t + k * 7.0) % 1160.0 - 40.0
        y = (y0 + 900.0 * t) % 1100.0 + 520.0
        c.line([(x, y), (x - 14.0, y + 38.0)], w=3, color=(130, 150, 180), jitter=0)


def _draw_snow(c, t):
    d = c.d
    for k in range(260):
        x = (h01("sx", k) * 1080.0 + 24.0 * math.sin(t * 0.8 + k)) % 1080.0
        y = (h01("sy", k) * 1920.0 + 55.0 * t) % 1920.0
        r = 2.5 + 2.0 * h01("sr", k)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 238, 245))


def _draw_stars(c, t):
    d = c.d
    for k in range(46):
        x = h01("stx", k) * 1080.0
        y = 60.0 + h01("sty", k) * 440.0
        r = 1.0 + 1.2 * h01("str", k) * (0.7 + 0.3 * math.sin(t * 2.0 + k))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(205, 210, 225))


def _draw_blood_pool(c, t):
    if t < 25.0:
        return
    if t < 34.0:
        rx = 25.0 + (t - 25.0) * 7.0
    else:
        rx = 95.0 + (t - 36.0) * 2.0
    ry = rx * 0.26
    cx, cy = 750.0, 1578.0
    c.d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(150, 18, 18))
    c.d.ellipse([cx - rx * 0.6, cy - ry * 0.55, cx + rx * 0.6, cy + ry * 0.55], fill=(120, 12, 12))
    if t >= 39.0:
        # detached left arm lying in the pool
        c.capsule((672.0, 1572.0), (718.0, 1558.0), 11, tone="front")
        c.capsule((700.0, 1566.0), (724.0, 1552.0), 8, tone="front")


def _draw_drips(c, t, sx, sy):
    for k in range(3):
        y = sy + ((t * 280.0 + k * 300.0) % 850.0)
        if y > GROUND_Y - 6:
            continue
        x = sx + 6.0 * math.sin(t * 2.0 + k)
        c.circle(x, y, 4.0, fill=(200, 30, 30), outline=None)


def _hang_pose(cx, t, lift, sway_x, lean_x=0.0, breath_amp=1.5):
    """Hip/shoulder/head/hands/feet for a figure hanging from the bar."""
    breath = breath_amp * math.sin(t * 2.4)
    swing = 24.0 * math.sin(2.0 * math.pi * t / 1.1 + cx * 0.01)
    # body pendulum under the bar: the hip swings a little wider than the
    # hands, which stay pinned to the bar, so the whole figure sways
    pend = 6.0 * math.sin(2.0 * math.pi * t / 1.1 + cx * 0.01)
    hip = (cx + sway_x + lean_x + pend, 803.0 - lift + breath)
    shoulder = (hip[0] + lean_x * 0.6, hip[1] - TORSO)
    head = (shoulder[0] + 2.0 * math.sin(t * 1.3), shoulder[1] - 45.0)
    bx = bar_sway(t)
    handF = (cx + bx - 26.0, BAR_Y)
    handB = (cx + bx + 26.0, BAR_Y)
    footF = (hip[0] + 14.0 + swing, hip[1] + 148.0)
    footB = (hip[0] - 14.0 - swing, hip[1] + 142.0)
    return hip, shoulder, head, footF, footB, handF, handB


def draw_motivation(c, t, txt):
    cx = COL_X["motivation"]
    if t < 5.5:
        reps = MOT_REPS
        if t <= 2.8:
            lift = rep_lift(t, reps)
        else:
            # stall: slides down the bar, arms straight, straining, then lets go
            lift = 90.0 * (1.0 - seg(t, 2.8, 3.6))
        shake = 2.0 * math.sin(t * 9.0) if 2.8 <= t < 5.5 else 0.0
        hip, shoulder, head, footF, footB, handF, handB = _hang_pose(cx, t, lift, bar_sway(t) + shake)
        c.shadow_oval(hip[0], GROUND_Y + 3, 50, ry=9, alpha=120)
        c.mannequin(hip, shoulder, head, footF, footB, handF, handB,
                    h=H_FIG, facing=1, ground_y=GROUND_Y, actor_id="motivation", mode="hang")
        return head
    # drop 5.5..6.0, then seated cross-legged, head bowed, breathing + resigned shakes
    du = ease_in(seg(t, 5.5, 6.0))
    breath = 6.0 * math.sin(2.0 * math.pi * 0.5 * t)
    shake_w = max(S.pulse(t, 12.0, 1.2), S.pulse(t, 22.0, 1.2), S.pulse(t, 32.0, 1.2), S.pulse(t, 44.0, 1.2))
    hip_y = lerp(803.0, 1465.0, du) + breath * du
    hip = (cx + 2.0 * math.sin(t * 0.9), hip_y)
    shoulder = (hip[0] + 18.0 * du, hip[1] - TORSO * lerp(1.0, 0.96, du))
    head = (shoulder[0] + 14.0 * du + 3.5 * math.sin(t * 7.0) * shake_w,
            shoulder[1] - lerp(45.0, 38.0, du))
    footF = (hip[0] - 42.0, GROUND_Y)
    footB = (hip[0] + 42.0, GROUND_Y)
    handF = (hip[0] - 30.0, hip[1] - 40.0)
    handB = (hip[0] + 30.0, hip[1] - 40.0)
    if du < 1.0:
        # mid-drop: hands still reaching for the bar, feet still dangling
        _hip, _sh, _hd, _fF, _fB, _hF, _hB = _hang_pose(cx, t, 0.0, bar_sway(t))
        handF = (lerp(_hF[0], handF[0], du), lerp(_hF[1], handF[1], du))
        handB = (lerp(_hB[0], handB[0], du), lerp(_hB[1], handB[1], du))
        footF = (lerp(_fF[0], footF[0], du), lerp(_fF[1], footF[1], du))
        footB = (lerp(_fB[0], footB[0], du), lerp(_fB[1], footB[1], du))
    c.shadow_oval(hip[0], GROUND_Y + 3, 58, ry=9, alpha=145)
    c.mannequin(hip, shoulder, head, footF, footB, handF, handB,
                h=H_FIG, facing=1, ground_y=GROUND_Y, actor_id="motivation", mode="sit")
    return head


def draw_discipline(c, t, txt):
    cx = COL_X["discipline"]
    reps = window_reps(t, DISC_WINDOWS)
    lift = rep_lift(t, reps)
    su = stand_u(t)
    # hanging geometry, then blended toward the standing rest by stand_u
    hip_h, shoulder_h, head_h, footF_h, footB_h, handF_h, handB_h = _hang_pose(cx, t, lift, bar_sway(t))
    breath = 6.0 * math.sin(2.0 * math.pi * 0.5 * t)
    hip_s = (cx + 2.0 * math.sin(t * 0.9), 1400.0 + breath)
    shoulder_s = (hip_s[0], hip_s[1] - TORSO)
    head_s = (shoulder_s[0], shoulder_s[1] - 45.0)
    footF_s = (cx - 30.0, GROUND_Y)
    footB_s = (cx + 30.0, GROUND_Y)
    handF_s = (hip_s[0] - 48.0, hip_s[1] - 25.0)
    handB_s = (hip_s[0] + 48.0, hip_s[1] - 25.0)
    hip = (lerp(hip_h[0], hip_s[0], su), lerp(hip_h[1], hip_s[1], su))
    shoulder = (lerp(shoulder_h[0], shoulder_s[0], su), lerp(shoulder_h[1], shoulder_s[1], su))
    head = (lerp(head_h[0], head_s[0], su), lerp(head_h[1], head_s[1], su))
    footF = (lerp(footF_h[0], footF_s[0], su), lerp(footF_h[1], footF_s[1], su))
    footB = (lerp(footB_h[0], footB_s[0], su), lerp(footB_h[1], footB_s[1], su))
    handF = (lerp(handF_h[0], handF_s[0], su), lerp(handF_h[1], handF_s[1], su))
    handB = (lerp(handB_h[0], handB_s[0], su), lerp(handB_h[1], handB_s[1], su))
    c.shadow_oval(hip[0], GROUND_Y + 3, 52, ry=9, alpha=130)
    c.mannequin(hip, shoulder, head, footF, footB, handF, handB,
                h=H_FIG, facing=1, ground_y=GROUND_Y, actor_id="discipline",
                mode="stand" if su >= 0.5 else "hang")
    return head


def draw_obsession(c, t, txt):
    cx = COL_X["obsession"]
    reps = window_reps(t, OBS_WINDOWS)
    lift = rep_lift(t, reps)
    one_arm = t >= 39.0
    lean = 14.0 if one_arm else 0.0
    hip, shoulder, head, footF, footB, handF, handB = _hang_pose(
        cx, t, lift, bar_sway(t), lean_x=lean, breath_amp=1.0)
    if one_arm:
        # left (back) arm collapses to the shoulder: a torn stump, not a limb
        handB = (shoulder[0] - 12.0, shoulder[1] + 6.0)
    c.shadow_oval(hip[0], GROUND_Y + 3, 50, ry=9, alpha=120)
    c.mannequin(hip, shoulder, head, footF, footB, handF, handB,
                h=H_FIG, facing=1, ground_y=GROUND_Y, actor_id="obsession", mode="hang")
    # damage arc, drawn over the arms after the figure
    glow = 0.0
    if 4.0 <= t < 16.0:
        glow = seg(t, 4.0, 7.0)
    elif 16.0 <= t < 25.0:
        glow = 1.0
    elif 25.0 <= t:
        glow = 1.0
    if glow > 0.0:
        glow_hands = (handF,) if one_arm else (handF, handB)
        for hand in glow_hands:
            el, _end = S.solve_elbow_ik(shoulder, hand, UPPER, FORE, facing=1)
            mid = (lerp(el[0], hand[0], 0.5), lerp(el[1], hand[1], 0.5))
            r = 9.0 * glow
            c.circle(mid[0], mid[1], r, fill=RED, outline=None)
            c.circle(el[0], el[1], r * 0.75, fill=RED, outline=None)
            for k in range(3):
                a = -0.6 + k * 0.6
                c.line([(el[0], el[1]),
                        (el[0] + 18.0 * math.cos(a), el[1] + 18.0 * math.sin(a))],
                       w=2, color=RED, jitter=0)
    if 16.0 <= t < 25.0:
        # red cracks across the shoulders
        for k, (dx, dy) in enumerate(((-30, -8), (24, -14), (-18, 10), (30, 4))):
            c.line([(shoulder[0] + dx, shoulder[1] + dy),
                    (shoulder[0] + dx + 12.0, shoulder[1] + dy + 9.0),
                    (shoulder[0] + dx + 22.0, shoulder[1] + dy + 2.0)],
                   w=3, color=RED, jitter=0)
    if 25.0 <= t < 39.0:
        # bleeding right shoulder + drips to the pool
        c.circle(shoulder[0] + 10.0, shoulder[1] + 4.0, 15.0, fill=DARK_RED, outline=None)
        _draw_drips(c, t, shoulder[0] + 10.0, shoulder[1] + 10.0)
    if one_arm:
        # torn stump: red cap over the collapsed left arm + dripping blood
        c.circle(shoulder[0] - 12.0, shoulder[1] + 6.0, 17.0, fill=RED, outline=(120, 10, 10), width=2)
        c.circle(shoulder[0] - 12.0, shoulder[1] + 16.0, 7.0, fill=DARK_RED, outline=None)
        _draw_drips(c, t, shoulder[0] - 12.0, shoulder[1] + 14.0)
    return head


def draw_scoreboard(c, t, txt):
    day = day_at(t)
    c.text(540, 95, txt["day_fmt"](day), size=76, color=WHITE,
           font=S.F_LAT if txt["day_fmt"](day).isascii() else S.F_AR)
    names = txt["names"]
    counts = [counter_at(t, [(0.0, 14.0, 0, MOT_REPS)]),
              counter_at(t, DISC_WINDOWS),
              counter_at(t, OBS_WINDOWS)]
    cols = [270.0, 540.0, 810.0]
    for x, name, v in zip(cols, names, counts):
        is_obs = (name == names[2])
        col = RED if (is_obs and t >= 2.0) else WHITE
        fnt = S.F_LAT if name.isascii() else S.F_AR
        c.text(x, 235, name, size=40, color=col, font=fnt)
        c.text(x, 325, fmt_count(v), size=66, color=col, font=S.F_LAT)
    c.line([(0, HEADER_BOTTOM), (W, HEADER_BOTTOM)], w=2, color=(40, 36, 32), jitter=0)


def draw(t, lang="en"):
    txt = COPY[lang]
    rtl = (lang == "ar")
    c = S.Canvas(S.Cam(), paper=False)
    c.set_base(_BASE_STAGE)
    c.ground_scroll_x = 0.0

    card = card_at(t)
    if card:
        d, t0, t1 = card
        u = min(1.0, (t - t0) / 0.2, (t1 - t) / 0.2)
        alpha = int(255 * clamp(u, 0.0, 1.0))
        c.plate(0, 0, W, H, color=(0, 0, 0), r=0, alpha=alpha)
        if u > 0.5:
            fnt = S.F_LAT if txt["card_fmt"](d).isascii() else S.F_AR
            c.text(540, 960, txt["card_fmt"](d), size=64, color=WHITE, font=fnt)
            c.line([(440, 1015), (640, 1015)], w=3, color=(120, 110, 100), jitter=0)
        return c.img

    # micro-carriers: lamp pulse, dust motes, weather, bar sway
    pulse = 14.0 + 2.5 * math.sin(t * 2.1)
    c.circle(150, 520, pulse, fill=LAMP_WARM, outline=None)
    c.circle(930, 520, 14.0 + 2.5 * math.sin(t * 2.1 + 1.4), fill=LAMP_WARM, outline=None)
    _draw_dust_motes(c, t)
    _draw_air_motes(c, t)
    if 25.0 <= t < 35.0:
        _draw_rain(c, t)
    if t >= 36.0:
        _draw_stars(c, t)
        _draw_snow(c, t)

    # bar + posts (swaying with the pull rhythm)
    bx = bar_sway(t)
    c.line([(170 + bx, BAR_Y), (910 + bx, BAR_Y)], w=14, color=(205, 200, 192), jitter=0)
    c.line([(170 + bx, BAR_Y), (170 + bx, GROUND_Y)], w=10, color=(90, 86, 80), jitter=0)
    c.line([(910 + bx, BAR_Y), (910 + bx, GROUND_Y)], w=10, color=(90, 86, 80), jitter=0)
    c.line([(150 + bx, GROUND_Y), (190 + bx, GROUND_Y)], w=8, color=(90, 86, 80), jitter=0)
    c.line([(890 + bx, GROUND_Y), (930 + bx, GROUND_Y)], w=8, color=(90, 86, 80), jitter=0)

    _draw_blood_pool(c, t)

    head_mot = draw_motivation(c, t, txt)
    head_dis = draw_discipline(c, t, txt)
    head_obs = draw_obsession(c, t, txt)
    heads = {"motivation": head_mot, "discipline": head_dis, "obsession": head_obs}

    draw_scoreboard(c, t, txt)

    # head captions (one speaker at a time)
    for t0, t1, actor, text, em in txt["captions"]:
        if t0 <= t < t1:
            hx, hy = heads[actor]
            fnt = S.F_LAT if text.isascii() else S.F_AR
            draw_segmented(c, hx, hy - 110.0, text, em, 40, fnt, rtl=rtl)
    # center verdict lines (y=1100: above the standing heads at ~1210, below
    # the hanging feet at ~1000)
    for t0, t1, text, em, size in txt["verdicts"]:
        if t0 <= t < t1:
            fnt = S.F_LAT if text.isascii() else S.F_AR
            draw_segmented(c, 540, 1100, text, em, size, fnt, rtl=rtl)

    return c.img


def cues():
    # Gains kept low on purpose: the impacts are mixed AFTER the bed is
    # loudnormed to -14 LUFS, so a hot impact drives the AAC sample peak over
    # 0 dBFS (gate peak_dbfs). 0.3x keeps the post-AAC peak under -0.3 dBFS
    # while the accent flux still reads ~10x the median (gate needs 3x).
    imp = IMPACT_WAV
    out = [dict(t=0.2, f=imp, g=0.08)]
    for tt, g in ((6.0, 0.17), (15.0, 0.18), (24.0, 0.18), (35.0, 0.18),
                  (39.0, 0.21), (40.0, 0.20), (43.0, 0.18), (48.0, 0.20)):
        out.append(dict(t=tt, f=imp, g=g))
    return out


def music_points():
    return [(0.0, 0.0), (0.3, 0.8), (49.0, 0.8), (DUR, 0.0)]


def synth_bed(path, dur=DUR, bpm=128.0, sr=44100):
    """Deterministic driving pulse: soft kick + offbeat bass + hats + claps + Am pad.
    The bed is deliberately low-flux (mellow low end) so the impact cues read as
    accents >= 3x the median flux at the picture changes."""
    import wave
    n = int(dur * sr)
    t = np.arange(n) / sr
    bed = np.zeros((2, n), dtype=np.float32)
    for f, g in ((110.0, 0.05), (130.81, 0.04), (164.81, 0.04)):
        bed += g * np.sin(2.0 * np.pi * f * t)[None, :]
    beat = 60.0 / bpm
    rng = np.random.default_rng(8)
    noise = rng.standard_normal(n).astype(np.float32)
    for b in range(int(dur / beat) + 1):
        t0 = b * beat
        i0 = int(t0 * sr)
        # kick: pitch drop 130 -> 48 Hz over 0.14 s
        L = int(0.14 * sr)
        if 0 <= i0 and i0 + L < n:
            tt = np.arange(L) / sr
            ph = 2.0 * np.pi * (48.0 * tt + 82.0 * 0.03 * (1.0 - np.exp(-tt / 0.03)))
            env = 0.5 * np.exp(-tt / 0.09)
            bed[0, i0:i0 + L] += env * np.sin(ph)
            bed[1, i0:i0 + L] += env * np.sin(ph)
        # offbeat bass (A1 / E2 alternating)
        t1 = t0 + beat / 2.0
        i1 = int(t1 * sr)
        L2 = int(0.22 * sr)
        if 0 <= i1 and i1 + L2 < n:
            f0 = 55.0 if b % 2 == 0 else 82.41
            tt = np.arange(L2) / sr
            env = 0.20 * np.exp(-tt / 0.12)
            sig = np.sin(2.0 * np.pi * f0 * tt) + 0.3 * np.sin(2.0 * np.pi * 2 * f0 * tt)
            bed[0, i1:i1 + L2] += env * sig
            bed[1, i1:i1 + L2] += env * sig
        # clap on beats 2 and 4
        if b % 2 == 1:
            L3 = int(0.09 * sr)
            if 0 <= i0 and i0 + L3 < n:
                tt = np.arange(L3) / sr
                env = 0.10 * np.exp(-tt / 0.03)
                bed[0, i0:i0 + L3] += env * noise[i0:i0 + L3]
                bed[1, i0:i0 + L3] += env * noise[i0:i0 + L3]
    # hats on every 16th, alternating pan
    step = beat / 4.0
    for k in range(int(dur / step) + 1):
        i0 = int(k * step * sr)
        L4 = int(0.03 * sr)
        if 0 <= i0 and i0 + L4 < n:
            seg = np.diff(noise[i0:i0 + L4], prepend=0.0)
            env = 0.05 * np.exp(-np.arange(L4) / sr / 0.012)
            ch = 0 if k % 2 == 0 else 1
            bed[ch, i0:i0 + L4] += env * seg
    peak = float(np.max(np.abs(bed))) or 1.0
    bed = bed / peak * 0.8
    pcm = (np.clip(bed.T, -1.0, 1.0) * 32767).astype(np.int16)
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())
    return path


def synth_impact(path, sr=44100):
    """Short bass impact + noise crack, 0.5 s, for the picture-change accents."""
    import wave
    n = int(0.5 * sr)
    t = np.arange(n) / sr
    rng = np.random.default_rng(4)
    sub = 0.9 * np.exp(-t / 0.22) * np.sin(2.0 * np.pi * (38.0 * t + 62.0 * 0.05 * (1.0 - np.exp(-t / 0.05))))
    crack = 0.5 * np.exp(-t / 0.06) * rng.standard_normal(n)
    sig = np.clip(sub + crack, -1.0, 1.0)
    pcm = (np.stack([sig, sig], axis=1) * 32767).astype(np.int16)
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())
    return path


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=("en", "ar"), default="en")
    ap.add_argument("--stills", action="store_true")
    a = ap.parse_args()

    draw_fn = lambda t: draw(t, lang=a.lang)
    tag = "film8" if a.lang == "en" else "film8_ar"

    if a.stills:
        d = S.resolve_out(f"/downloads/studio/out/{tag}_stills/")
        os.makedirs(d, exist_ok=True)
        for t in [0.0, 0.4, 2.0, 5.8, 7.5, 10.0, 15.5, 20.0, 24.5, 28.0, 35.5, 39.5, 44.0, 48.5]:
            draw_fn(t).save(os.path.join(d, f"t{t:05.2f}.png"))
        print(f"stills written to {d}")
        sys.exit(0)

    synth_bed(MUSIC_BED)
    synth_impact(IMPACT_WAV)
    wav_out = S.resolve_out(f"/downloads/studio/out/{tag}.wav")
    mp4_out = S.resolve_out(f"/downloads/studio/out/{tag}.mp4")
    cnt_out = S.resolve_out(f"/downloads/studio/out/{tag}_contact.jpg")
    A.build(DUR, MUSIC_BED, music_points(), cues(), out=wav_out)
    S.render(draw_fn, DUR, mp4_out, audio=wav_out, contact=cnt_out)
    motion_qa.make_motion_strip(mp4_out)
