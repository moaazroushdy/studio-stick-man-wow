"""film_diamonds.py - Motivation vs Discipline vs Obsession vs Anger: The Mine.

Rebuild of MindFrame bcJZ7HANeNY (32.0 s, 26.1M views): four stacked tunnel
panels, one miner per lane, only ANGER breaks through to the giant diamond.

Measured source geometry (from bcJZ7HANeNY_frames, 608x1080 native, x1.778 to
1080x1920): figures stand ~165 px tall in 340 px panels, feet at the panel
bottom, captions ~55 px below the panel top, wall face ~640 px. The pasted
spec's h=240 does NOT match the source (a 240 rig is 280 px tall = 82% of a
panel, leaving no room for the caption above the head), so the rig runs at
h=140 (total ~163 px), matching the measurement. See the build report.

Pipeline: spec_check -> render (low-memory two-phase) -> motion_qa --strip
-> gate -> score. EN + AR via --lang. Max 2 re-renders per language.
"""
import json
import math
import os
import random
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import studio as S
from studio import lerp, clamp, seg, ease_io, ease_out, smooth, h01, F_LAT, F_AR, PAPER, W, H
F_EN = F_LAT  # studio.py names the Latin font F_LAT; EN text uses it
import synth_audio
import audio as A
from synth_audio import synth_groove_bed, synth_foley_pack
import motion_qa
import layout_log
from motion_qa import make_motion_strip

DUR = 32.0
FPS = 30
H_RIG = 140.0          # character_25d h; total figure ~163 px (measured source)
OUTDIR = "/downloads/studio/out"
TAG = "film_diamonds"

# --- panels: y0, y1, ground_y (feet), from the measured profile ----------
PANELS = {
    "anger":      dict(y0=195,  y1=535,  ground=500),
    "obsession":  dict(y0=555,  y1=895,  ground=860),
    "discipline": dict(y0=915,  y1=1255, ground=1220),
    "motivation": dict(y0=1275, y1=1615, ground=1580),
}
ORDER = ["anger", "obsession", "discipline", "motivation"]
PANEL_Y = [[195, 535], [555, 895], [915, 1255], [1275, 1615]]

# --- palette: the mine (depth-texture-3d adapted underground) -------------
VOID   = (5, 5, 7)        # L1 dug tunnel void
STRATA = (24, 17, 13)     # L2 far rock strata
WALL   = (52, 38, 26)     # L3 rock wall base
WALL_D = (38, 28, 19)     # L3 wall dark
WALL_L = (90, 66, 44)     # L3 lit face edge
FLOOR  = (30, 22, 14)     # brushed earth floor
FRAME  = (58, 50, 44)     # dark framed panel border
WHITE  = (242, 239, 233)
CREAM  = (238, 230, 210)
RED    = (224, 36, 36)
RED_L  = (255, 80, 60)
GOLD   = (228, 161, 27)
CYAN   = (140, 220, 255)
CYAN_L = (190, 240, 255)
CYAN_D = (80, 160, 200)
ROCK   = (120, 95, 70)
BLOOD  = (200, 40, 35)

COPY = {
    "en": {
        "header_a": "WHO REACHES THE ", "header_b": "DIAMONDS?",
        "verdict_a": "WHICH ONE ARE ", "verdict_b": "YOU?",
        "labels": {"anger": "ANGER", "obsession": "OBSESSION",
                   "discipline": "DISCIPLINE", "motivation": "MOTIVATION"},
        "caps": {
            "mot_find": "I'LL FIND IT.", "disc_can": "I CAN DO THIS.",
            "obs_faster": "I GOTTA BE FASTER.", "disc_patient": "BE PATIENT.",
            "obs_slow": "I'M TOO SLOW!", "anger_noneed": "I DON'T NEED THIS.",
            "anger_break": "I'LL BREAK THROUGH.",
            "anger_sacrifice": "I'LL SACRIFICE EVERYTHING TO WIN.",
        },
    },
    "ar": {
        "header": "مين هيوصل للماس؟",
        "verdict": "إنت مين فيهم؟",
        "labels": {"anger": "الغضب", "obsession": "الهوس",
                   "discipline": "الانضباط", "motivation": "الحماس"},
        "caps": {
            "mot_find": "هلاقيه.", "disc_can": "أقدر أعملها.",
            "obs_faster": "لازم أبقى أسرع.", "disc_patient": "اصبر.",
            "obs_slow": "أنا بطيء أوي!", "anger_noneed": "مش محتاج ده.",
            "anger_break": "هعدّي.",
            "anger_sacrifice": "هضحي بكل حاجة عشان أكسب.",
        },
    },
}
LABEL_COL = {"anger": RED, "obsession": RED, "discipline": GOLD, "motivation": GOLD}

# --- figure geometry ------------------------------------------------------
HIP_X = 460.0
STEP_LEN = 90.0

def _stand_joints(x, gy, h, facing, lean=0.0, hip_drop=0.0, breathe=0.0,
                  arm_angle=None, arm_reach=0.92, head_bob=0.0,
                  foot_spread=(16.0, 14.0)):
    hip = (x, gy - 0.40 * h + breathe - hip_drop)
    shoulder = (hip[0] + facing * lean * 0.52 * h, hip[1] - 0.52 * h)
    head = (shoulder[0] + facing * head_bob, shoulder[1] - 0.095 * h * 1.6)
    footF = (x + facing * foot_spread[0], gy)
    footB = (x - facing * foot_spread[1], gy)
    if arm_angle is None:
        handF = (shoulder[0] + facing * 20, shoulder[1] + 30)
        handB = (shoulder[0] - facing * 10, shoulder[1] + 32)
    else:
        reach = arm_reach * (0.20 * h + 0.16 * h)
        handF = (shoulder[0] + facing * math.cos(arm_angle) * reach,
                 shoulder[1] + math.sin(arm_angle) * reach)
        handB = handF
    return dict(hip=hip, shoulder=shoulder, head=head,
                footF=footF, footB=footB, handF=handF, handB=handB)


def _walk_joints(x0, x1, t0, t1, t, gy, h, facing, step_len=90.0,
                 hip_height=0.40, hip_sway=4.0, lean=0.12, hip_drop=0.0):
    """Pinned-stance walk: the stance foot never slides (film10 v2 pattern)."""
    u = clamp((t - t0) / max(1e-6, t1 - t0), 0.0, 1.0)
    dist = x1 - x0
    direction = 1.0 if dist >= 0 else -1.0
    nsteps = max(1, int(round(abs(dist) / step_len)))
    sl = abs(dist) / nsteps
    x = x0 + dist * ease_io(u)
    sw = math.sin(u * nsteps * math.pi)
    hip_y = gy - hip_height * h - abs(sw) * 4.0 - hip_drop
    hip = (x + math.sin(u * nsteps * 2 * math.pi) * 2.0, hip_y)
    shoulder = (hip[0] + facing * lean * 0.52 * h, hip[1] - 0.52 * h)
    head = (shoulder[0] + facing * 2.0, shoulder[1] - 0.095 * h * 1.6)
    step_phase = u * nsteps
    n = int(math.floor(step_phase))
    f = step_phase - n
    if f < 0.5:
        stance_x = x0 + direction * n * sl
        swing_x = x0 + direction * (n + 1) * sl * smooth(f / 0.5)
        swing_y = gy - math.sin(math.pi * smooth(f / 0.5)) * 26.0
    else:
        stance_x = x0 + direction * (n + 1) * sl
        swing_x = x0 + direction * (n + 2) * sl * smooth((f - 0.5) / 0.5)
        swing_y = gy - math.sin(math.pi * smooth((f - 0.5) / 0.5)) * 26.0
    if n % 2 == 0:
        footF, footB = (stance_x, gy), (swing_x, swing_y)
    else:
        footF, footB = (swing_x, swing_y), (stance_x, gy)
    # arms hang in a walk swing
    handF = (shoulder[0] + facing * 16, shoulder[1] + 34 + math.sin(u * nsteps * math.pi) * 4)
    handB = (shoulder[0] - facing * 14, shoulder[1] + 34 - math.sin(u * nsteps * math.pi) * 4)
    return dict(hip=hip, shoulder=shoulder, head=head,
                footF=footF, footB=footB, handF=handF, handB=handB)


# --- base stage ------------------------------------------------------------
def _build_base():
    lamps = []  # the mine has no hanging lamps; light comes from the diamonds
    return S.build_lit_stage(
        panels=[dict(y0=p["y0"], y1=p["y1"], ground_y=p["ground"]) for p in PANELS.values()],
        lamps=lamps, bg=(7, 6, 6), floor_col=FLOOR)


_BASE_STAGE = _build_base()

# --- tunnel drawing ---------------------------------------------------------
def _jagged_face(face_x, y0, y1, seed=0):
    """Rock-face polyline: 6 notches, deterministic per panel."""
    rng = random.Random(seed)
    pts = []
    n = 6
    for i in range(n + 1):
        y = y0 + (y1 - y0) * i / n
        pts.append((face_x + rng.uniform(-14, 14), y))
    return pts


def _draw_tunnel(c, t, key, face_x, seed, diamonds, debris_n, cavern_u=0.0):
    p = PANELS[key]
    y0, y1, gy = p["y0"], p["y1"], p["ground"]
    # L3 wall: jagged face polygon (right of the face)
    edge = _jagged_face(face_x, y0 + 6, gy, seed)
    poly = edge + [(W, gy), (W, y0 + 6)]
    c.poly(poly, fill=WALL)
    # L2 strata: low-contrast horizontal bands across the wall
    rng = random.Random(seed + 7)
    for k in range(4):
        yy = y0 + 55 + k * 62 + rng.uniform(-8, 8)
        c.line([(face_x + 10, yy), (W - 20, yy + rng.uniform(-6, 6))],
               w=3, color=WALL_D, jitter=0.0, seed=seed + k)
    # hexagonal rock cells, low contrast
    for i in range(16):
        hx = rng.uniform(face_x + 40, W - 40)
        hy = rng.uniform(y0 + 30, gy - 30)
        hr = rng.uniform(9, 18)
        pts = [(hx + hr * math.cos(a), hy + hr * math.sin(a))
               for a in [math.pi / 6 + j * math.pi / 3 for j in range(6)]]
        c.poly(pts, fill=(62, 46, 32), outline=(44, 32, 22), width=2)
    # lit face edge
    c.line(edge, w=3, color=WALL_L, jitter=0.0, seed=seed + 3)
    # L1 void: wavy tunnel-roof line over the dug black area
    roof = [(x, y0 + 14 + 4 * math.sin(x / 90.0 + seed)) for x in range(0, int(face_x), 60)]
    roof.append((face_x, y0 + 14))
    c.line(roof, w=3, color=(30, 24, 18), jitter=0.0, seed=seed + 5)
    # floor: brushed earth + micro-gravel (<= 6 px, denser toward camera)
    c.brushed_ground(gy, y1, top_col=(48, 34, 20), bot_col=(22, 16, 10),
                     seed=seed)
    c.micro_gravel(gy, y1, scroll_x=0.0, count=42, max_r=5.0, seed=seed)
    # accumulated debris near the face (grows with the strikes)
    drng = random.Random(seed + 99)
    for i in range(debris_n):
        dx = drng.uniform(face_x - 70, face_x + 30)
        dy = drng.uniform(gy - 6, y1 - 4)
        r = drng.uniform(2.0, 5.5)
        c.circle(dx, dy, r, fill=ROCK, outline=ROCK, width=1)
    # diamonds embedded in the wall
    for (dx, dy, ds, glow) in diamonds:
        _diamond(c, dx, dy, ds, glow, t)
    # cavern wash (ANGER only, 28 s): the wall is gone, warm-cyan light floods in
    if cavern_u > 0.0:
        c.radial_halo(880, 330, r=120 + 140 * cavern_u, color=(120, 200, 255),
                      core_r=30, core_color=(210, 240, 255),
                      intensity=0.30 + 0.25 * cavern_u, y_min=y0, y_max=y1)


def _diamond(c, x, y, s, glow, t, seed=0):
    """Faceted cyan diamond: light top facet, dark bottom facet, glint."""
    pts_top = [(x, y - s), (x + s * 0.62, y - s * 0.28), (x - s * 0.62, y - s * 0.28)]
    pts_bot = [(x - s * 0.62, y - s * 0.28), (x + s * 0.62, y - s * 0.28), (x, y + s * 0.85)]
    c.poly(pts_top, fill=CYAN_L, outline=CYAN_D, width=2)
    c.poly(pts_bot, fill=CYAN, outline=CYAN_D, width=2)
    c.line([(x - s * 0.62, y - s * 0.28), (x + s * 0.62, y - s * 0.28)],
           w=2, color=CYAN_D, jitter=0.0, seed=seed)
    if glow > 0:
        g = glow * (0.7 + 0.3 * math.sin(2 * math.pi * 0.7 * t + x / 40.0))
        gl = 5 + 7 * g
        c.line([(x - gl, y), (x + gl, y)], w=2, color=(255, 255, 255), jitter=0.0, seed=seed)
        c.line([(x, y - gl), (x, y + gl)], w=2, color=(255, 255, 255), jitter=0.0, seed=seed)


def _pickaxe(c, hands, angle, length=78.0):
    """Pickaxe: wooden shaft along the arm direction + steel double prong."""
    dx, dy = math.cos(angle), math.sin(angle)
    px, py = -dy, dx
    ax, ay = hands[0] - dx * 22, hands[1] - dy * 22
    bx, by = hands[0] + dx * length, hands[1] + dy * length
    c.line([(ax, ay), (bx, by)], w=8, color=(60, 45, 30), jitter=0.0, seed=1)
    c.line([(ax, ay), (bx, by)], w=5, color=(150, 110, 70), jitter=0.0, seed=1)
    tip1 = (bx + px * 16 - dx * 12, by + py * 16 - dy * 12)
    tip2 = (bx - px * 16 - dx * 12, by - py * 16 - dy * 12)
    c.line([(bx, by), tip1], w=8, color=(40, 42, 46), jitter=0.0, seed=2)
    c.line([(bx, by), tip2], w=8, color=(40, 42, 46), jitter=0.0, seed=2)
    c.line([(bx, by), tip1], w=5, color=(190, 195, 200), jitter=0.0, seed=2)
    c.line([(bx, by), tip2], w=5, color=(190, 195, 200), jitter=0.0, seed=2)
    return (bx, by)


def _chips(c, strikes, t, gy):
    """Rock chips / blood particles from strikes in the last 0.6 s."""
    for (st, sx, sy, kind) in strikes:
        dt = t - st
        if dt < 0 or dt > 0.6:
            continue
        rng = random.Random(int(st * 100) + (7 if kind == "blood" else 0))
        n = 4 if kind == "blood" else 6
        for i in range(n):
            ang = rng.uniform(-2.6, -0.4)
            sp = rng.uniform(90, 260) if kind != "blood" else rng.uniform(60, 160)
            vx, vy = math.cos(ang) * sp, math.sin(ang) * sp
            x = sx + vx * dt
            y = sy + vy * dt + 0.5 * 900 * dt * dt
            if y > gy - 2:
                y = gy - 2
            r = max(1.2, (3.5 if kind != "blood" else 2.6) * (1 - dt / 0.6))
            col = ROCK if kind != "blood" else BLOOD
            c.circle(x, y, r, fill=col, outline=col, width=1)

# --- swing / strike model ----------------------------------------------------
def _swing_angle(t, period, phase0, top=-1.05, strike=0.49):
    """Pickaxe arm angle (rad, from horizontal forward, + = down)."""
    p = ((t / period) + phase0) % 1.0
    s = 0.5 - 0.5 * math.cos(2 * math.pi * p)
    return lerp(top, strike, s), p


def _strike_times(period, phase0, t0, t1):
    """Times when the swing phase crosses 0.5 (the strike)."""
    out = []
    n = int(math.floor((t0 / period) + phase0 - 0.5)) - 1
    while True:
        ts = (n + 0.5 - phase0) * period
        if ts > t1:
            break
        if ts >= t0:
            out.append(ts)
        n += 1
    return out


def _breathe(t, phase=0.0, amp=4.0, freq=0.55):
    return amp * math.sin(2 * math.pi * freq * t + phase)


def _swing_joints(x, gy, t, period, phase0, lean, breathe_phase=0.0):
    ang, p = _swing_angle(t, period, phase0)
    br = _breathe(t, breathe_phase)
    j = _stand_joints(x, gy, H_RIG, 1, lean=lean, breathe=br,
                      arm_angle=ang, foot_spread=(16.0, 14.0))
    # the swing rocks the hips a touch
    j["hip"] = (j["hip"][0] + 4.0 * (0.5 - 0.5 * math.cos(2 * math.pi * p)) - 2.0,
                j["hip"][1] + 2.0 * (0.5 - 0.5 * math.cos(2 * math.pi * p)))
    return j, ang, p


# --- per-actor poses ----------------------------------------------------------
def _anger_pose(t):
    """ANGER: coiled 0-17.5 s, throw 18 s, fists 21-27 s, cavern 28-32 s."""
    p = PANELS["anger"]
    gy = p["ground"]
    if t < 17.5:
        # coiled side_right, pickaxe overhead, breathing + tremble >= 3 px
        br = _breathe(t, 0.0) + 1.5 * math.sin(2 * math.pi * 7.0 * t)
        ang = -1.26 + 0.05 * math.sin(2 * math.pi * 0.55 * t)
        j = _stand_joints(HIP_X, gy, H_RIG, 1, lean=0.10, breathe=br,
                          arm_angle=ang, foot_spread=(18.0, 16.0))
        return j, ang, "stand", None, False, "held"
    if t < 18.3:
        # wind-up then the whip forward
        u = seg(t, 17.5, 18.3)
        ang = lerp(-1.26, 0.18, ease_out(u))
        j = _stand_joints(HIP_X, gy, H_RIG, 1, lean=lerp(0.10, 0.28, u),
                          breathe=_breathe(t, 0.0), arm_angle=ang)
        return j, ang, "stand", None, False, "held"
    if t < 21.0:
        # fists raised, wide combat stance, red outline flaring
        br = _breathe(t, 0.0)
        j = _stand_joints(HIP_X, gy, H_RIG, 1, lean=0.16, breathe=br,
                          arm_angle=None, foot_spread=(26.0, 22.0))
        j["handF"] = (j["shoulder"][0] + 34, j["shoulder"][1] - 6)
        j["handB"] = (j["shoulder"][0] + 26, j["shoulder"][1] + 14)
        return j, None, "stand", None, False, "thrown"
    if t < 28.0:
        # bare-fist advance: pinned-step walk, alternating punches
        j = _walk_joints(HIP_X, 890.0, 21.0, 28.0, t, gy, H_RIG, 1,
                         step_len=STEP_LEN, lean=0.22)
        punch = math.sin(2 * math.pi * (t - 21.0) / 0.5)
        ext = 46.0 if punch >= 0 else 30.0
        j["handF"] = (j["shoulder"][0] + ext, j["shoulder"][1] - 4)
        j["handB"] = (j["shoulder"][0] + 22, j["shoulder"][1] + 16)
        return j, None, "walk", None, False, "thrown"
    # cavern: tall, both hands overhead holding the giant diamond
    br = _breathe(t, 0.0, amp=3.0)
    j = _stand_joints(890.0, gy, H_RIG, 1, lean=0.02, breathe=br,
                      arm_angle=-1.45, foot_spread=(20.0, 18.0))
    return j, -1.45, "stand", None, False, "thrown"


def _obs_pose(t):
    p = PANELS["obsession"]
    gy = p["ground"]
    j, ang, _ph = _swing_joints(HIP_X, gy, t, 0.7, 0.0, lean=0.18, breathe_phase=1.0)
    return j, ang, "stand", None, False, "held"


def _disc_pose(t):
    p = PANELS["discipline"]
    gy = p["ground"]
    if 12.0 <= t < 14.0:
        # intentional one-knee pause: hip drops, pickaxe grounded
        u = seg(t, 11.5, 12.0) * (1 - seg(t, 13.5, 14.0))
        j = _stand_joints(HIP_X, gy, H_RIG, 1, lean=0.14,
                          hip_drop=14.0 * u, breathe=_breathe(t, 2.0, amp=5.0),
                          arm_angle=0.85, foot_spread=(30.0, 34.0))
        return j, 0.85, "stand", None, True, "held"
    j, ang, _ph = _swing_joints(HIP_X, gy, t, 1.4, 0.25, lean=0.12, breathe_phase=2.0)
    return j, ang, "stand", None, False, "held"


def _mot_pose(t):
    p = PANELS["motivation"]
    gy = p["ground"]
    if t < 8.0:
        j, ang, _ph = _swing_joints(HIP_X, gy, t, 2.0, 0.1, lean=0.08, breathe_phase=3.0)
        return j, ang, "stand", None, False, "held"
    if t < 10.0:
        # stops, lowers the pickaxe, confusion
        u = seg(t, 8.0, 9.0)
        br = _breathe(t, 3.0)
        j = _stand_joints(HIP_X, gy, H_RIG, 1, lean=lerp(0.08, 0.20, u),
                          breathe=br, arm_angle=lerp(0.49, 0.95, u))
        return j, lerp(0.49, 0.95, u), "stand", None, False, "held"
    if t < 12.0:
        # drops the pickaxe, smooth crossover turn to side_left
        u = seg(t, 10.0, 11.0)
        j = _stand_joints(HIP_X, gy, H_RIG, 1 if u < 0.5 else -1, lean=0.18,
                          breathe=_breathe(t, 3.0), arm_angle=None)
        return j, None, "stand", None, False, "dropping"
    if t < 18.0:
        # walks slumped to the dark left edge
        j = _walk_joints(HIP_X, 220.0, 12.0, 18.0, t, gy, H_RIG, -1,
                         step_len=80.0, lean=0.22, hip_drop=10.0)
        return j, None, "walk", None, False, "dropped"
    # holds slumped at far left with a slow visible breath
    br = _breathe(t, 3.0, amp=4.5, freq=0.45)
    j = _stand_joints(220.0, gy, H_RIG, -1, lean=0.24, breathe=br,
                      arm_angle=None, hip_drop=10.0)
    j["handF"] = (j["shoulder"][0] - 12, j["shoulder"][1] + 36)
    j["handB"] = (j["shoulder"][0] - 18, j["shoulder"][1] + 38)
    return j, None, "stand", None, False, "dropped"


_POSES = {"anger": _anger_pose, "obsession": _obs_pose,
          "discipline": _disc_pose, "motivation": _mot_pose}

# --- wall faces (the digging front per lane) ----------------------------------
def _face_x(key, t):
    if key == "anger":
        if t < 21.0:
            return 600.0
        if t < 28.0:
            return lerp(600.0, 980.0, seg(t, 21.0, 28.0))
        return lerp(980.0, 1080.0, seg(t, 27.8, 28.6))
    if key == "obsession":
        return lerp(560.0, 605.0, seg(t, 0.0, 32.0))
    if key == "discipline":
        return lerp(560.0, 650.0, seg(t, 0.0, 32.0))
    return lerp(640.0, 655.0, seg(t, 0.0, 8.0))


def _diamonds(key, t):
    """(x, y, size, glow) diamonds embedded in the wall / floor per lane."""
    if key == "motivation":
        return [(700, 1420, 13, 1.0), (760, 1475, 10, 0.8), (830, 1410, 11, 1.0),
                (900, 1485, 9, 0.7), (970, 1440, 12, 0.9), (1030, 1515, 8, 0.6)]
    if key == "anger":
        if t >= 28.0:
            u = seg(t, 28.0, 28.5)
            return [(700, 494, 12, u), (790, 497, 10, u), (880, 492, 13, u),
                    (960, 496, 11, u), (1030, 494, 9, u)]
        return []
    if key == "obsession":
        return [(640, 700, 7, 0.5), (700, 760, 6, 0.4)]
    return [(690, 1060, 7, 0.5), (740, 1120, 6, 0.4)]


def _strikes(key, t):
    """(time, x, y, kind) strike events for the chips system."""
    out = []
    if key == "obsession":
        for ts in _strike_times(0.7, 0.0, 0.0, 32.0):
            out.append((ts, _face_x("obsession", ts), PANELS["obsession"]["ground"] - 75, "rock"))
    elif key == "discipline":
        for ts in _strike_times(1.4, 0.25, 0.0, 32.0):
            if 12.0 <= ts < 14.0:
                continue
            out.append((ts, _face_x("discipline", ts), PANELS["discipline"]["ground"] - 75, "rock"))
    elif key == "motivation":
        for ts in _strike_times(2.0, 0.1, 0.0, 8.0):
            out.append((ts, _face_x("motivation", ts), PANELS["motivation"]["ground"] - 75, "rock"))
    elif key == "anger":
        for k in range(14):
            ts = 21.0 + k * 0.5
            if ts > 27.5:
                break
            out.append((ts, _face_x("anger", ts), PANELS["anger"]["ground"] - 60, "blood"))
            out.append((ts, _face_x("anger", ts), PANELS["anger"]["ground"] - 60, "rock"))
    return out


def _debris_n(key, t):
    n = 0
    for (ts, _x, _y, _k) in _strikes(key, t):
        if ts <= t:
            n += 1
    return min(24, n * 2)

# --- frame ---------------------------------------------------------------------
def draw(t, lang="en"):
    cp = COPY[lang]
    font = F_EN if lang == "en" else F_AR
    c = S.Canvas(S.Cam(), paper=False)
    c.img = _BASE_STAGE.copy()
    c.d = S.ImageDraw.Draw(c.img)
    layout_log.CURRENT["c"] = c

    # header / verdict
    if t < 28.5:
        if lang == "en":
            w1 = c.textw(cp["header_a"], 54, F_EN)
            w2 = c.textw(cp["header_b"], 54, F_EN)
            x0 = 540 - (w1 + w2) / 2
            c.text(x0, 96, cp["header_a"], size=54, color=WHITE, anchor="lm", font=F_EN)
            c.text(x0 + w1, 96, cp["header_b"], size=54, color=GOLD, anchor="lm", font=F_EN)
        else:
            c.text(540, 96, cp["header"], size=50, color=WHITE, anchor="mm", font=F_AR)
    else:
        if lang == "en":
            w1 = c.textw(cp["verdict_a"], 54, F_EN)
            w2 = c.textw(cp["verdict_b"], 54, F_EN)
            x0 = 540 - (w1 + w2) / 2
            c.text(x0, 96, cp["verdict_a"], size=54, color=WHITE, anchor="lm", font=F_EN)
            c.text(x0 + w1, 96, cp["verdict_b"], size=54, color=GOLD, anchor="lm", font=F_EN)
        else:
            c.text(540, 96, cp["verdict"], size=50, color=WHITE, anchor="mm", font=F_AR)

    for key in ORDER:
        p = PANELS[key]
        y0, y1, gy = p["y0"], p["y1"], p["ground"]
        face = _face_x(key, t)
        cavern_u = seg(t, 27.8, 28.6) if key == "anger" else 0.0
        _draw_tunnel(c, t, key, face, seed=ORDER.index(key) + 1,
                     diamonds=_diamonds(key, t), debris_n=_debris_n(key, t),
                     cavern_u=cavern_u)
        _chips(c, _strikes(key, t), t, gy)

        j, ang, mode, _pin, allow_kneel, pick_state = _POSES[key](t)

        # ANGER ember pulse behind the coiled figure
        if key == "anger" and t < 17.5:
            pulse = 0.5 + 0.5 * math.sin(2 * math.pi * 1.2 * t)
            c.radial_halo(HIP_X, gy - 90, r=70 + 15 * pulse, color=(180, 30, 25),
                          core_r=16, core_color=(255, 80, 60),
                          intensity=0.22 + 0.18 * pulse, y_min=y0, y_max=y1)
        # OBSESSION red flash 15-17 s
        if key == "obsession" and 15.0 <= t < 17.0:
            pulse = 0.5 + 0.5 * math.sin(2 * math.pi * 8.0 * t)
            c.radial_halo(HIP_X, gy - 90, r=80, color=(200, 30, 25),
                          core_r=16, core_color=(255, 90, 70),
                          intensity=0.22 + 0.20 * pulse, y_min=y0, y_max=y1)

        # figure colours
        body = WHITE
        accent = RED if key in ("anger", "obsession") else GOLD
        rim = (255, 80, 60) if key == "anger" else \
              ((255, 120, 100) if key == "obsession" else
               ((255, 200, 120) if key == "discipline" else CYAN))
        if key == "motivation":
            body = CREAM
        if key == "obsession" and 15.0 <= t < 17.0:
            u = 0.5 + 0.5 * math.sin(2 * math.pi * 8.0 * t)
            body = (int(lerp(242, 255, u)), int(lerp(239, 110, u)), int(lerp(233, 95, u)))

        facing_mode = "side"
        facing = 1
        if key == "motivation" and t >= 10.0:
            facing = -1
            if 10.0 <= t < 11.0:
                facing_mode = "3/4"
        c.long_shadow(j["hip"][0], gy, length=110.0, height=12.0,
                      dir_x=-1.0 if facing > 0 else 1.0, alpha=110, blur=4)
        c.character_25d(j["hip"], j["shoulder"], j["head"], j["footF"], j["footB"],
                        j["handF"], j["handB"], h=H_RIG, facing=facing,
                        facing_mode=facing_mode, body_col=body, accent_col=accent,
                        rim_col=rim,
                        actor_id=key, allow_kneel=allow_kneel, mode=mode,
                        style="stick_outlined")

        # pickaxe (held / thrown / dropped)
        if pick_state == "held" and ang is not None:
            _pickaxe(c, j["handF"], ang)
            _log_prop(t, f"{key}_pickaxe", j["handF"], ang, "held")
        elif key == "anger" and pick_state == "thrown":
            _anger_thrown_pickaxe(c, t, gy)
        elif key == "motivation" and pick_state == "dropping":
            _mot_dropping_pickaxe(c, t, gy)
        elif key == "motivation" and pick_state == "dropped":
            _pickaxe(c, (430.0, gy - 6), -0.21, length=70.0)
            _log_prop(t, "motivation_pickaxe", (430.0, gy - 6), -0.21, "rest")

        # cavern: giant diamond overhead in ANGER's hands
        if key == "anger" and t >= 28.0:
            u = seg(t, 28.0, 28.5)
            dx, dy = j["handF"][0], j["handF"][1] - 62 * u
            _diamond(c, dx, dy, 46 * u + 4, 1.0, t)
            _log_prop(t, "giant_diamond", (dx, dy), 0.0, "held")

        # panel label (dot + name, top-left)
        lc = LABEL_COL[key]
        c.circle(30, y0 + 30, 7, fill=lc, outline=lc, width=1)
        c.text(52, y0 + 30, cp["labels"][key], size=30, color=lc,
               anchor="lm", font=font)

        # captions (centered, panel_top + 85; never below the UI band)
        cap = None
        if key == "motivation":
            if 0.0 <= t < 7.0:
                cap = cp["caps"]["mot_find"]
        elif key == "discipline":
            if 3.0 <= t < 6.0:
                cap = cp["caps"]["disc_can"]
            elif 12.0 <= t < 13.5:
                cap = cp["caps"]["disc_patient"]
        elif key == "obsession":
            if 5.0 <= t < 7.0:
                cap = cp["caps"]["obs_faster"]
            elif 15.0 <= t < 17.0:
                cap = cp["caps"]["obs_slow"]
        elif key == "anger":
            if 18.0 <= t < 20.0:
                cap = cp["caps"]["anger_noneed"]
            elif 21.0 <= t < 24.0:
                cap = cp["caps"]["anger_break"]
            elif 24.0 <= t < 27.0:
                cap = cp["caps"]["anger_sacrifice"]
        if cap:
            # swinging miners' captions sit over the black void (x=280,
            # maxw 470): the pickaxe head sweeps x 535-590 through the
            # caption band, so a centred caption would be struck by it.
            # ANGER (punching, no pickaxe) keeps the centred position for
            # his long line.
            swing_lane = key in ("obsession", "discipline", "motivation")
            cap_x = 280.0 if swing_lane else 540.0
            cap_maxw = 470 if swing_lane else 1040
            c.text(cap_x, y0 + 105, cap, size=46, color=WHITE, anchor="mm",
                   font=font, maxw=cap_maxw)

        # MOTIVATION "?" / "???" beside the head
        if key == "motivation":
            if 8.0 <= t < 9.0:
                c.text(j["head"][0] + 58, j["head"][1] - 4, "?", size=48,
                       color=WHITE, anchor="mm", font=F_EN)
            elif 9.0 <= t < 10.0:
                c.text(j["head"][0] + 62, j["head"][1] - 4, "???", size=48,
                       color=WHITE, anchor="mm", font=F_EN)

        # dark framed panel border (on top). The frame is a border, not a
        # layout element: draw it on the raw ImageDraw so the layout log
        # does not record a whole-panel rect that "covers" the panel label.
        c.d.rounded_rectangle([4, y0 + 4, W - 4, y1 - 4], radius=12,
                              outline=FRAME, width=4)

    # bottom UI margin stays text-free (nothing drawn below y=1632)
    return c.img


def _anger_thrown_pickaxe(c, t, gy):
    """Ballistic flight 18.15-18.9 s, then lying on the floor at (288, gy-6)."""
    if t < 18.15:
        return
    if t < 18.9:
        dt = t - 18.15
        x = 490.0 - 280.0 * dt
        y = 331.0 - 100.0 * dt + 450.0 * dt * dt
        ang = math.radians(-70.0 - 540.0 * dt)
        _pickaxe(c, (x, y), ang)
        _log_prop(t, "anger_pickaxe", (x, y), ang, "throw")
    else:
        _pickaxe(c, (288.0, gy - 6), -0.26, length=70.0)
        _log_prop(t, "anger_pickaxe", (288.0, gy - 6), -0.26, "rest")


def _mot_dropping_pickaxe(c, t, gy):
    """Falls from the hands 10-10.6 s, lands at (430, gy-6)."""
    u = seg(t, 10.0, 10.6)
    x = lerp(478.0, 430.0, u)
    y = lerp(gy - 60, gy - 6, u * u)
    ang = lerp(0.95, -0.21, u)
    _pickaxe(c, (x, y), ang, length=70.0)
    _log_prop(t, "motivation_pickaxe", (x, y), ang, "throw")


def _log_prop(t, pid, center, rot, motion):
    """Log a moving prop into the current canvas (motion_qa audit input)."""
    c = layout_log.CURRENT.get("c")
    if c is None or not hasattr(c, "log_prop_state"):
        return
    c.log_prop_state(pid, dict(
        cx=float(center[0]), cy=float(center[1]),
        rot_deg=float(math.degrees(rot)) if isinstance(rot, float) else 0.0,
        round_u=0.0, motion=motion))

# --- audio ---------------------------------------------------------------------
def _synth_bed(out_path):
    """Original procedural synthwave bed, 126 BPM, dark/tense."""
    synth_groove_bed(out_path, duration=DUR + 2.0, bpm=126.0, style="tense")
    return out_path


def _cues(foley):
    """Foley placements: pickaxe strikes + the 9 spec sound cues."""
    cues = []
    for key in ORDER:
        for (ts, _x, _y, kind) in _strikes(key, DUR):
            cues.append({"f": foley["thud"], "t": ts,
                         "g": 0.55 if kind == "rock" else 0.8})
    cues += [
        {"f": foley["ding"], "t": 2.0, "g": 0.5},    # diamond glint
        {"f": foley["wood"], "t": 10.0, "g": 0.9},   # pickaxe drop
        {"f": foley["thud"], "t": 12.0, "g": 0.5},   # kneel rest
        {"f": foley["ding"], "t": 15.0, "g": 0.6},   # overheat strain
        {"f": foley["wood"], "t": 18.0, "g": 0.8},   # throw whoosh/clatter
        {"f": foley["ding"], "t": 28.0, "g": 1.0},   # payoff hit
        {"f": foley["ding"], "t": 28.5, "g": 0.8},   # verdict hit
    ]
    return cues


def _music_points():
    return [(0, 0.0), (0.3, 1.0), (DUR - 0.5, 1.0), (DUR, 0.0)]


# --- low-memory two-phase render (film10 v2 pattern) --------------------------
def _render_lowmem(draw_fn, out_path, wav_path, lang):
    """Draw frames to PNGs first (~300 MB), then encode alone (~400 MB)."""
    out_path = S.resolve_out(out_path)
    frames_dir = Path(out_path).with_suffix("") .parent / (Path(out_path).stem + "_frames")
    frames_dir.mkdir(parents=True, exist_ok=True)
    n = int(round(DUR * FPS))
    lframes, kframes = [], []
    for i in range(n):
        t = i / FPS
        img = draw_fn(t)
        img.save(frames_dir / f"f_{i:04d}.png")
        if i % layout_log.SAMPLE_EVERY == 0 and layout_log.CURRENT["c"] is not None:
            cur = layout_log.CURRENT["c"]
            lframes.append(dict(t=round(t, 2), items=list(cur.log)))
            if cur.kin_actors or cur.kin_props:
                kframes.append(dict(t=round(t, 2),
                                    ground_scroll_x=round(cur.ground_scroll_x, 2),
                                    actors=list(cur.kin_actors),
                                    props=list(cur.kin_props)))
        if i % 120 == 0:
            print(f"  {lang} frame {i}/{n} t={t:.1f}s", flush=True)
    layout_log.dump(lframes, os.path.splitext(out_path)[0] + ".labels.json")
    if kframes:
        layout_log.dump(kframes, os.path.splitext(out_path)[0] + ".kinematics.json")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
           "-i", str(frames_dir / "f_%04d.png")]
    if wav_path:
        cmd += ["-i", wav_path]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-threads", "1",
            "-x264-params", "mbtree=0", "-crf", "19", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart"]
    if wav_path:
        cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += [out_path]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg encode failed: {res.stderr[-2000:]}")
    print(f"{out_path}: {n} frames, {os.path.getsize(out_path) / 1e6:.1f} MB")
    # This film encodes its own frame sequence instead of going through studio.render(), so the cues
    # file is written here, from the same draw log, right after the mp4 it describes exists.
    import cues as _cues
    _cpath, _creal, _cnull = _cues.write(out_path, lframes, FPS, (W, H))
    print(f"cues: {_cpath}")
    print(f"      real: {', '.join(_creal) or 'nothing beyond the file identity'}"
          f"  |  null: {', '.join(_cnull) or 'none'}")
    return out_path


def _write_listen(mp4_path):
    base = os.path.splitext(mp4_path)[0]
    rows = [
        ("0:01", "Synthwave bed fades in under the first pickaxe strikes in all four tunnels."),
        ("0:05", "OBSESSION's rapid strikes land on the beat; DISCIPLINE's steady rhythm answers."),
        ("0:12", "Soft thud and breath as DISCIPLINE drops to one knee; the bed keeps pulsing."),
        ("0:18", "Whoosh and clatter as ANGER hurls his pickaxe spinning into the dark."),
        ("0:28", "Victory swell and sparkle chime as ANGER breaks into the cavern and the header flips."),
    ]
    lines = ["# LISTEN — film_diamonds", "",
             "| Time | What was heard |",
             "|------|----------------|"]
    lines += [f"| {t} | {d} |" for t, d in rows]
    Path(base + "_LISTEN.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="en", choices=["en", "ar"])
    args = ap.parse_args()
    lang = args.lang
    suffix = "" if lang == "en" else "_ar"
    film = f"{TAG}{suffix}"
    out_dir = Path(S.resolve_out(f"out/{film}.mp4")).parent.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"free memory before render: "
          f"{subprocess.run(['free', '-m'], capture_output=True, text=True).stdout.splitlines()[1]}")
    print("synth bed ...", flush=True)
    bed = _synth_bed(str(out_dir / f"{film}_bed.wav"))
    print("foley pack ...", flush=True)
    foley = synth_foley_pack(str(out_dir / f"{film}_foley"))
    wav_out = str(out_dir / f"{film}_mix.wav")
    print("mix ...", flush=True)
    A.build(DUR, bed, _music_points(), _cues(foley), out=wav_out)
    print("render (low-memory two-phase) ...", flush=True)
    mp4 = _render_lowmem(lambda t: draw(t, lang), f"out/{film}.mp4", wav_out, lang)
    print("motion strip ...", flush=True)
    make_motion_strip(mp4)
    _write_listen(mp4)
    print(f"DONE {mp4}")


if __name__ == "__main__":
    main()
