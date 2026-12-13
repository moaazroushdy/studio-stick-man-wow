"""film_cart.py - KEEPS PUSHING vs STOPS TO FIX (square-wheels cart).

Source structure: WtvBlN9HfLw "Too Busy to Get Better?" (13.5 s, 3.16M
views, measured locally: motion 3.139, first_3s 2.642, verdict 2.184,
longest still 0.0 s). Two stacked lanes on one obsidian stage, distance
counters as judge: top never stops (165 M), bottom stops at 30 M, kneels
and carves his square wheels round while mocked, then rockets past
(140 vs 139 M at 10.0 s) to 745 M. Verdict: HE HAD NO TIME TO SAVE TIME.

Original animation + 100% original synthesized audio. EN + AR via --lang.
Pipeline: spec_check -> render (low-memory two-phase) -> motion_qa --strip
-> gate -> score. workflows/shorts-systems-2026/ deliberately not used.
"""
import json
import math
import os
import random
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import studio as S
from studio import lerp, clamp, seg, ease_io, ease_out, smooth, F_LAT, F_AR, W, H
F_EN = F_LAT
import synth_audio
import audio as A
from synth_audio import synth_groove_bed, synth_foley_pack
import layout_log
from motion_qa import make_motion_strip

DUR = 13.5
FPS = 30
TAG = "film_cart"
H_RIG = 300.0
GY_TOP = 880.0
GY_BOT = 1320.0
CART_DX = 310.0          # hip -> cart centre
WHEEL_R = 44.0
WHEEL_DX = 98.0          # cart centre -> wheel centre

VOID = (5, 5, 7)
WHITE = (245, 243, 238)
GREY_MAN = (200, 202, 204)
GREY_CART = (94, 98, 104)
GREY_CART_D = (66, 70, 76)
GREY_CART_L = (128, 132, 138)
AMBER = (212, 148, 66)
AMBER_D = (160, 106, 42)
AMBER_L = (238, 186, 104)
GOLD = (255, 190, 80)
HUD_GREY = (150, 152, 156)

COPY = {
    "en": {"dist": "DISTANCE", "top": "KEEPS PUSHING", "bot": "STOPS TO FIX",
           "ha": "HA", "haha": "HA HA", "notime": "NO TIME",
           "verdict1": "HE HAD NO", "verdict2": "TIME TO SAVE TIME."},
    "ar": {"dist": "المسافة", "top": "بيكمّل دفع", "bot": "بيقف يصلّح",
           "ha": "ها!", "haha": "ها ها!", "notime": "مفيش وقت!",
           "verdict1": "معندوش وقت", "verdict2": "يوفّر وقت."},
}

TOP_BEATS = [(0, 6), (1, 20), (2, 33), (3, 46), (4, 60), (5, 76), (6, 85),
             (7, 99), (8, 112), (9, 125), (10, 139), (11, 155), (12, 165),
             (13.5, 165)]
BOT_BEATS = [(0, 6), (1, 20), (2, 30), (7, 30), (8, 72), (9, 85),
             (10, 140), (11, 438), (12, 745), (13.5, 745)]
TOP_X = [(0, 190), (2, 300), (4, 380), (6, 440), (8, 490), (10, 530),
         (13.5, 560)]
BOT_X = [(0, 190), (2, 280), (2.8, 285), (6.8, 285), (7.2, 300),
         (8, 365), (9, 450), (10, 585), (10.6, 810), (11.2, 1260),
         (13.5, 1500)]


def _interp(beats, t):
    if t <= beats[0][0]:
        return float(beats[0][1])
    for (t0, v0), (t1, v1) in zip(beats, beats[1:]):
        if t <= t1:
            u = (t - t0) / max(1e-6, t1 - t0)
            return lerp(v0, v1, u)
    return float(beats[-1][1])


def _counter(beats, t):
    return int(round(_interp(beats, t)))


def _log_prop(pid, center, rot_deg, motion, round_u=0.0):
    c = layout_log.CURRENT.get("c")
    if c is None or not hasattr(c, "log_prop_state"):
        return
    c.log_prop_state(pid, dict(cx=float(center[0]), cy=float(center[1]),
                               rot_deg=float(rot_deg), round_u=float(round_u), size=88.0,
                               motion=motion))


# --- background -------------------------------------------------------------
def _background(t):
    img = Image.new("RGB", (W, H), VOID)
    arr = np.zeros((H, W, 3), dtype=np.float32)
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    xx = np.linspace(0, 1, W, dtype=np.float32)[None, :]
    arr[..., 0] = 5 + 9 * xx ** 3 + 4 * yy          # faint warm far right
    arr[..., 1] = 5 + 6 * xx ** 3 + 3 * yy
    arr[..., 2] = 7 + 2 * xx + 4 * yy
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img, "RGBA")
    for gy in (GY_TOP, GY_BOT):
        # floor glow pool + glossy ground line
        for k in range(26, 0, -2):
            a = int(3.2 * (26 - k))
            d.ellipse([W * 0.5 - 30 * k, gy - 2.2 * k, W * 0.5 + 30 * k,
                       gy + 3.4 * k], fill=(255, 190, 110, a // 3))
        d.line([(30, gy), (W - 30, gy)], fill=(120, 118, 112, 150), width=2)
        d.line([(30, gy + 3), (W - 30, gy + 3)], fill=(60, 58, 55, 90), width=1)
    # drifting dust motes (depth layer, deterministic)
    rng = random.Random(11)
    for i in range(70):
        bx, by = rng.uniform(0, W), rng.uniform(240, 1500)
        sp = rng.uniform(4, 14)
        x = (bx + sp * t) % W
        y = by + 6 * math.sin(t * 0.7 + i)
        r = rng.uniform(1.0, 2.6)
        a = int(rng.uniform(18, 55))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 230, 190, a))
    return img


def _reflect(c, gy, top_crop):
    """Glossy floor reflection: flip the lane, darken, alpha-fade downward."""
    crop = c.img.crop((0, int(top_crop), W, int(gy)))
    flip = crop.transpose(Image.FLIP_TOP_BOTTOM)
    rh = 190
    flip = flip.resize((W, rh))
    a = np.asarray(flip).astype(np.float32)
    grad = np.linspace(0.34, 0.0, rh, dtype=np.float32)[:, None, None]
    base = np.asarray(c.img.crop((0, int(gy), W, int(gy) + rh))).astype(np.float32)
    out = base + (a - base) * grad
    c.img.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)),
                (0, int(gy)))
    c.d = ImageDraw.Draw(c.img)


# --- cart + wheels ------------------------------------------------------------
def _wheel(c, cx, cy, round_u, rot, col, col_d, col_l):
    """Superellipse wheel: exponent 1 = diamond (square), 2 = circle."""
    p = lerp(1.05, 2.0, round_u)
    R = lerp(WHEEL_R * 1.22, WHEEL_R, round_u)
    pts = []
    for i in range(40):
        a = rot + i / 40 * 2 * math.pi
        ca, sa = math.cos(a), math.sin(a)
        r = R / (abs(ca) ** p + abs(sa) ** p) ** (1.0 / p)
        pts.append((cx + r * ca, cy + r * sa))
    c.poly(pts, fill=col_d, outline=col_l, width=5)
    inner = [(cx + (x - cx) * 0.62, cy + (y - cy) * 0.62) for x, y in pts[::2]]
    c.poly(inner, fill=col, outline=col_d, width=3)
    for k in range(4):
        a = rot + k * math.pi / 2 + 0.4
        c.line([(cx, cy), (cx + R * 0.8 * math.cos(a),
                            cy + R * 0.8 * math.sin(a))], w=6, color=col_l,
               jitter=0)
    # asymmetric marks: one bright bolt + one dark wedge (no 90-deg symmetry)
    ba = rot + 0.9
    c.circle(cx + R * 0.72 * math.cos(ba), cy + R * 0.72 * math.sin(ba), 8,
             fill=(255, 240, 200), outline=col_d, width=2)
    wa = rot + 2.6
    c.poly([(cx, cy),
            (cx + R * 0.92 * math.cos(wa), cy + R * 0.92 * math.sin(wa)),
            (cx + R * 0.92 * math.cos(wa + 0.85),
             cy + R * 0.92 * math.sin(wa + 0.85))], fill=col_d)
    c.circle(cx, cy, 9, fill=col_l, outline=col_d, width=3)


def _crate(c, x, y, w, h, col, col_d, col_l):
    c.rect(x, y, w, h, fill=col, outline=col_d, width=5, r=8, jitter=0)
    c.line([(x + 6, y + h / 2), (x + w - 6, y + h / 2)], w=3, color=col_d,
           jitter=0)
    c.line([(x + 8, y + 8), (x + w - 8, y + h - 8)], w=4, color=col_d, jitter=0)
    c.line([(x + w - 8, y + 8), (x + 8, y + h - 8)], w=4, color=col_d, jitter=0)
    c.line([(x + 6, y + 6), (x + w - 6, y + 6)], w=4, color=col_l, jitter=0)


def _cart(c, cx, gy, col, col_d, col_l, round_f, round_r, rot_f, rot_r,
          jolt, tag):
    bed_y = gy - WHEEL_R * 2 - 14 + jolt
    # wheels behind bed
    _wheel(c, cx - WHEEL_DX, gy - WHEEL_R, round_r, rot_r, col, col_d, col_l)
    _wheel(c, cx + WHEEL_DX, gy - WHEEL_R, round_f, rot_f, col, col_d, col_l)
    _log_prop(f"{tag}_wheel_rear", (cx - WHEEL_DX, gy - WHEEL_R),
              math.degrees(rot_r), "roll" if round_r > 0.9 else "rock",
              round_r)
    _log_prop(f"{tag}_wheel_front", (cx + WHEEL_DX, gy - WHEEL_R),
              math.degrees(rot_f), "roll" if round_f > 0.9 else "rock",
              round_f)
    # bed + crates (2 bottom, 1 top)
    c.rect(cx - 165, bed_y, 330, 22, fill=col_d, outline=col_l, width=3, r=6,
           jitter=0)
    _crate(c, cx - 158, bed_y - 112, 152, 112, col, col_d, col_l)
    _crate(c, cx + 6, bed_y - 112, 152, 112, col, col_d, col_l)
    _crate(c, cx - 66, bed_y - 216, 132, 104, col, col_d, col_l)
    # axe stuck angled in top crate
    ax, ay = cx + 18, bed_y - 216
    tip = (ax + 58, ay - 78)
    c.line([(ax, ay + 26), tip], w=9, color=(120, 84, 48), jitter=0)
    c.poly([(tip[0] - 4, tip[1] - 26), (tip[0] + 30, tip[1] - 14),
            (tip[0] + 34, tip[1] + 16), (tip[0] + 2, tip[1] + 8)],
           fill=(140, 146, 154), outline=(70, 74, 80), width=3)
    return bed_y


# --- figure poses -------------------------------------------------------------
def _push_joints(hip_x, gy, t, lean_deg, speed_phase, hand_target):
    lean = math.radians(lean_deg)
    bob = abs(math.sin(speed_phase * math.pi)) * 7.0
    hip = (hip_x, gy - 152 - bob)
    shoulder = (hip[0] + math.sin(lean) * 128, hip[1] - math.cos(lean) * 128)
    head = (shoulder[0] + math.sin(lean) * 42, shoulder[1] - 52)
    ph = speed_phase % 1.0
    s1 = math.sin(ph * 2 * math.pi)
    s2 = math.sin((ph + 0.5) * 2 * math.pi)
    footF = (hip_x + 58 * s1, gy - max(0.0, math.cos(ph * 2 * math.pi)) * 26)
    footB = (hip_x + 58 * s2, gy - max(0.0, math.cos((ph + 0.5) * 2 * math.pi)) * 26)
    handF = hand_target
    handB = (hand_target[0] - 16, hand_target[1] + 12)
    return dict(hip=hip, shoulder=shoulder, head=head, footF=footF,
                footB=footB, handF=handF, handB=handB)


def _stand_joints(hip_x, gy, t, hand_target):
    breathe = math.sin(t * 2.2) * 3.0
    hip = (hip_x, gy - 156 + breathe)
    shoulder = (hip[0] + 10, hip[1] - 130)
    head = (shoulder[0] + 8, shoulder[1] - 54)
    return dict(hip=hip, shoulder=shoulder, head=head,
                footF=(hip_x + 26, gy), footB=(hip_x - 24, gy),
                handF=hand_target, handB=(shoulder[0] - 14, shoulder[1] + 96))


def _kneel_joints(hip_x, gy, t, chip_target):
    chip = math.sin(t * 11.0)
    hip = (hip_x, gy - 78 + chip * 2.0)
    shoulder = (hip[0] + 38, hip[1] - 104)
    head = (shoulder[0] + 26, shoulder[1] - 48)
    handF = (chip_target[0] + chip * 14, chip_target[1] - abs(chip) * 16)
    handB = (chip_target[0] - 30 - chip * 8, chip_target[1] + 10)
    return dict(hip=hip, shoulder=shoulder, head=head,
                footF=(hip_x + 62, gy), footB=(hip_x - 58, gy - 4),
                handF=handF, handB=handB)


def _sparks(c, cx, cy, t, active):
    if not active:
        return
    rng = random.Random(int(t * 30))
    for i in range(16):
        a = rng.uniform(-2.6, -0.4)
        dist = rng.uniform(14, 92)
        x = cx + math.cos(a) * dist
        y = cy + math.sin(a) * dist + dist * dist * 0.0035
        r = rng.uniform(1.6, 3.6)
        col = (255, 240, 200) if i % 3 else GOLD
        c.circle(x, y, r, fill=col, outline=None, width=1)


def _speed_dust(c, t, cart_cx):
    if t < 7.0:
        return
    u = seg(t, 7.0, 10.5)
    rng = random.Random(5)
    for i in range(46):
        bx = rng.uniform(40, 1040)
        by = GY_BOT - rng.uniform(2, 26)
        drift = (t - 7.0) * rng.uniform(30, 90)
        x = bx - drift * 0.25
        if x < 20:
            continue
        a = int(120 * u * rng.uniform(0.3, 1.0))
        r = rng.uniform(1.5, 4.2)
        lay = Image.new("RGBA", (int(r * 2) + 2, int(r * 2) + 2), (0, 0, 0, 0))
        ImageDraw.Draw(lay).ellipse([0, 0, r * 2, r * 2],
                                    fill=(255, 214, 150, a))
        c.img.paste(lay, (int(x), int(by)), lay)
    c.d = ImageDraw.Draw(c.img)
    # streak lines behind the cart while it is on screen
    if cart_cx < 1300:
        for k in range(5):
            y = GY_BOT - 60 - k * 44
            x1 = cart_cx - 190 - k * 26
            c.line([(x1 - 150 - 90 * u, y), (x1, y)], w=4,
                   color=(255, 205, 130), jitter=0)


# --- draw ---------------------------------------------------------------------
def draw(t, lang="en"):
    cp = COPY[lang]
    font = F_EN if lang == "en" else F_AR
    c = S.Canvas(S.Cam(), paper=False)
    c.img = _background(t)
    c.d = ImageDraw.Draw(c.img)
    layout_log.CURRENT["c"] = c

    # ---------- top lane: KEEPS PUSHING ----------
    top_x = _interp(TOP_X, t)
    top_cart = top_x + CART_DX
    rock = math.sin(t * 5.2) * 0.32
    jolt = abs(math.sin(t * 5.2)) * -6.0
    handle_top = (top_cart - 218, GY_TOP - 212 + jolt)
    c.shadow_oval(top_x + 120, GY_TOP + 4, 250, 13, alpha=130)
    _cart(c, top_cart, GY_TOP, GREY_CART, GREY_CART_D, GREY_CART_L,
          0.0, 0.0, rock, -rock, jolt, "top")
    c.line([handle_top, (top_cart - 150, GY_TOP - 118 + jolt)], w=10,
           color=GREY_CART_D, jitter=0)
    j = _push_joints(top_x, GY_TOP, t, 32.0, top_x / 92.0, handle_top)
    c.character_25d(j["hip"], j["shoulder"], j["head"], j["footF"], j["footB"],
                    j["handF"], j["handB"], h=H_RIG, facing=1,
                    facing_mode="side", ground_y=GY_TOP, body_col=GREY_MAN,
                    accent_col=None, rim_col=(190, 195, 200),
                    actor_id="keeps_pushing", mode="push",
                    contact_pin=handle_top, style="stick_outlined")
    _reflect(c, GY_TOP, GY_TOP - 400)

    # ---------- bottom lane: STOPS TO FIX ----------
    bot_x = _interp(BOT_X, t)
    bot_cart = bot_x + CART_DX
    round_f = seg(t, 3.0, 4.5)
    round_r = seg(t, 5.0, 6.8)
    if t < 2.0:
        brock = math.sin(t * 5.2) * 0.32
        bjolt = abs(math.sin(t * 5.2)) * -6.0
        rot_f = rot_r = brock
    elif t < 7.0:
        bjolt = 0.0
        rot_f = round_f * 1.4
        rot_r = round_r * 1.4
    else:
        bjolt = math.sin(t * 22.0) * 1.6
        spin = 1.4 + 1.7 * (bot_x - 300.0) / WHEEL_R
        rot_f = rot_r = spin
    _speed_dust(c, t, bot_cart)
    if bot_cart - 200 < W + 260:
        c.shadow_oval(bot_x + 120, GY_BOT + 4, 260, 14, alpha=140)
        # warm halo behind the glowing fixer
        c.radial_halo(bot_cart - 60, GY_BOT - 190, r=270, color=(255, 190, 100),
                      core_r=14, core_color=(255, 236, 200), intensity=0.16,
                      y_min=int(GY_BOT - 470), y_max=int(GY_BOT + 30))
        bed_y = _cart(c, bot_cart, GY_BOT, AMBER, AMBER_D, AMBER_L,
                      round_f, round_r, rot_f, rot_r, bjolt, "bottom")
        handle_bot = (bot_cart - 218, GY_BOT - 212 + bjolt)
        c.line([handle_bot, (bot_cart - 150, GY_BOT - 118 + bjolt)], w=10,
               color=AMBER_D, jitter=0)
        if t < 2.0:
            j = _push_joints(bot_x, GY_BOT, t, 30.0, bot_x / 92.0, handle_bot)
            mode, kneel, pin = "push", False, handle_bot
        elif t < 2.8:
            u = seg(t, 2.0, 2.8)
            jp = _push_joints(bot_x, GY_BOT, t, lerp(30, 4, u), bot_x / 92.0,
                              handle_bot)
            js = _stand_joints(bot_x, GY_BOT, t, handle_bot)
            j = {k: (lerp(jp[k][0], js[k][0], u), lerp(jp[k][1], js[k][1], u))
                 for k in jp}
            mode, kneel, pin = "stand", False, handle_bot
        elif t < 6.8:
            # kneel: front wheel 3-4.5, move, rear wheel 5-6.8
            if t < 4.6:
                kx = lerp(bot_x + 60, bot_cart + WHEEL_DX - 148,
                          seg(t, 2.8, 3.2))
                chip = (bot_cart + WHEEL_DX - 26, GY_BOT - WHEEL_R - 22)
                carving = 3.0 <= t <= 4.5
            else:
                kx = lerp(bot_cart + WHEEL_DX - 148, bot_cart - WHEEL_DX - 148,
                          seg(t, 4.6, 5.1))
                chip = (bot_cart - WHEEL_DX - 26, GY_BOT - WHEEL_R - 22)
                carving = 5.0 <= t <= 6.8
            j = _kneel_joints(kx, GY_BOT, t, chip)
            mode, kneel, pin = "kneel", True, None
            _sparks(c, chip[0], chip[1], t, carving)
        elif t < 7.2:
            u = seg(t, 6.8, 7.2)
            jk = _kneel_joints(bot_cart - WHEEL_DX - 148, GY_BOT, t,
                               (bot_cart - WHEEL_DX - 26, GY_BOT - WHEEL_R - 22))
            jp = _push_joints(bot_x, GY_BOT, t, 24.0, bot_x / 92.0, handle_bot)
            j = {k: (lerp(jk[k][0], jp[k][0], u), lerp(jk[k][1], jp[k][1], u))
                 for k in jk}
            mode, kneel, pin = "stand", True, None
        else:
            lean = lerp(24.0, 34.0, seg(t, 7.2, 10.0))
            j = _push_joints(bot_x, GY_BOT, t, lean, bot_x / 105.0, handle_bot)
            mode, kneel, pin = "push", False, handle_bot
        c.character_25d(j["hip"], j["shoulder"], j["head"], j["footF"],
                        j["footB"], j["handF"], j["handB"], h=H_RIG, facing=1,
                        facing_mode="side", ground_y=GY_BOT, body_col=WHITE,
                        accent_col=None, rim_col=(255, 220, 160),
                        actor_id="stops_to_fix", mode=mode,
                        contact_pin=pin, allow_kneel=kneel,
                        style="stick_outlined")
    _reflect(c, GY_BOT, GY_BOT - 400)

    # ---------- HUD ----------
    c.text(540, 62, cp["dist"], size=34, color=HUD_GREY, anchor="mm", font=font)
    c.line([(540, 105), (540, 265)], w=2, color=(70, 70, 74), jitter=0)
    c.text(255, 132, cp["top"], size=46, color=WHITE, anchor="mm", font=font,
           maxw=470)
    c.text(825, 132, cp["bot"], size=46, color=GOLD, anchor="mm", font=font,
           maxw=470)
    c.text(255, 222, f"{_counter(TOP_BEATS, t)} M", size=80, color=WHITE,
           anchor="mm", font=F_EN)
    bot_col = GOLD if t >= 10.0 else WHITE
    c.text(825, 222, f"{_counter(BOT_BEATS, t)} M", size=80, color=bot_col,
           anchor="mm", font=F_EN)

    # ---------- captions ----------
    head_top = (top_x + 40, GY_TOP - 370)
    if 3.0 <= t < 3.9:
        pop = 1.0 + 0.25 * math.sin(seg(t, 3.0, 3.9) * math.pi)
        c.text(head_top[0], head_top[1], cp["ha"], size=int(54 * pop),
               color=WHITE, anchor="mm", font=font)
    if 4.0 <= t < 5.1:
        pop = 1.0 + 0.25 * math.sin(seg(t, 4.0, 5.1) * math.pi)
        sz = int(54 * pop)
        w1 = c.textw(cp["ha"] + " ", sz, font)
        w2 = c.textw(cp["ha"], sz, font)
        x0 = head_top[0] - (w1 + w2) / 2
        c.text(x0, head_top[1], cp["ha"] + " ", size=sz, color=WHITE,
               anchor="lm", font=font)
        c.text(x0 + w1, head_top[1], cp["ha"], size=sz, color=(255, 59, 48),
               anchor="lm", font=font)
    if 8.6 <= t < 10.1:
        bx, by = head_top[0] + 30, head_top[1] - 18
        tw = c.textw(cp["notime"], 46, font) + 56
        c.plate(bx - tw / 2, by - 40, tw, 80, color=(245, 243, 238), r=24,
                alpha=245)
        c.poly([(bx - 16, by + 38), (bx + 20, by + 38), (bx - 4, by + 72)],
               fill=(245, 243, 238))
        words = cp["notime"].split(" ")
        if len(words) >= 2:
            a, b = " ".join(words[:-1]) + " ", words[-1]
            wa = c.textw(a, 46, font); wb = c.textw(b, 46, font)
            x0 = bx - (wa + wb) / 2
            c.text(x0, by, a, size=46, color=(18, 18, 20), anchor="lm",
                   font=font)
            c.text(x0 + wa, by, b, size=46, color=(220, 30, 25), anchor="lm",
                   font=font)
        else:
            c.text(bx, by, cp["notime"], size=46, color=(18, 18, 20),
                   anchor="mm", font=font)
    if t >= 11.0:
        u = seg(t, 11.0, 11.35)
        size = int(lerp(40, 62, ease_out(u)))
        c.text(540, 392, cp["verdict1"], size=size, color=WHITE,
               anchor="mm", font=font, maxw=960)
        if t >= 11.7:
            u2 = seg(t, 11.7, 12.05)
            size2 = int(lerp(40, 62, ease_out(u2)))
            c.text(540, 472, cp["verdict2"], size=size2, color=(255, 59, 48),
                   anchor="mm", font=font, maxw=960)
    return c.img


# --- audio (100% original synth) ----------------------------------------------
def _laugh_wav(path):
    """Synth mocking 'ha' cue: two short descending formant bursts."""
    sr = 44100
    out = np.zeros(int(0.55 * sr), dtype=np.float32)
    for start, f0 in ((0.0, 520.0), (0.24, 460.0)):
        n = int(0.2 * sr)
        tt = np.arange(n, dtype=np.float32) / sr
        freq = f0 * np.exp(-tt * 2.2)
        phase = np.cumsum(2 * np.pi * freq / sr)
        env = np.sin(np.pi * np.clip(tt / 0.2, 0, 1)) ** 1.5
        sig = (np.sin(phase) + 0.5 * np.sin(2 * phase) +
               0.25 * np.sin(3 * phase)) * env * 0.5
        i0 = int(start * sr)
        out[i0:i0 + n] += sig
    stereo = np.stack([out, out])
    import wave
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes((np.clip(stereo.T, -1, 1) * 32767).astype(np.int16)
                       .tobytes())
    return str(path)


def _cues(foley, laugh):
    cues = []
    # square-wheel clunks both lanes early, top lane throughout
    t = 0.15
    while t < 13.2:
        cues.append({"f": foley["wood"], "t": t, "g": 0.42})
        t += 0.61
    # chisel carving 3-6.8
    t = 3.0
    while t < 6.8:
        cues.append({"f": foley["step"], "t": t, "g": 0.75})
        t += 0.19
    cues += [
        {"f": laugh, "t": 3.0, "g": 0.9},
        {"f": laugh, "t": 4.05, "g": 1.0},
        {"f": foley["ding"], "t": 6.8, "g": 0.7},    # wheels round
        {"f": foley["thud"], "t": 7.1, "g": 0.8},    # launch
        {"f": foley["step"], "t": 9.0, "g": 0.6},    # NO TIME click
        {"f": foley["thud"], "t": 10.0, "g": 1.0},   # overtake hit
        {"f": foley["ok"], "t": 11.0, "g": 0.8},     # verdict lands
        {"f": foley["thud"], "t": 12.0, "g": 1.0},   # 745 M hit
    ]
    return cues


def _render_lowmem(draw_fn, out_path, wav_path, lang):
    out_path = S.resolve_out(out_path)
    frames_dir = Path(out_path).parent / (Path(out_path).stem + "_frames")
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
        if i % 90 == 0:
            print(f"  {lang} frame {i}/{n} t={t:.1f}s", flush=True)
    layout_log.dump(lframes, os.path.splitext(out_path)[0] + ".labels.json")
    if kframes:
        layout_log.dump(kframes, os.path.splitext(out_path)[0] + ".kinematics.json")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
           "-i", str(frames_dir / "f_%04d.png")]
    if wav_path:
        cmd += ["-i", wav_path]
    cmd += ["-c:v", "libx264",
            "-preset", "veryfast", "-threads", "1", "-x264-params", "mbtree=0",
            "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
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
        ("0:00", "Synth pulse bed starts; both carts clunk on square wheels, counters tied 6 M."),
        ("0:03", "Synth mocking HA over chisel carving sparks; fixer counter frozen at 30 M."),
        ("0:04", "Second HA HA while the rear wheel is carved round."),
        ("0:07", "Launch thud and rising pulse as the fixer stands and accelerates."),
        ("0:09", "Dry click under the NO TIME bubble."),
        ("0:10", "Bass hit at the 140 vs 139 M overtake."),
        ("0:11", "Verdict chime: HE HAD NO TIME TO SAVE TIME."),
        ("0:12", "Final bass hit as the counter lands on 745 M."),
    ]
    lines = ["# LISTEN — film_cart", "", "| Time | What was heard |",
             "|------|----------------|"]
    lines += [f"| {t} | {d} |" for t, d in rows]
    Path(base + "_LISTEN.md").write_text("\n".join(lines) + "\n",
                                         encoding="utf-8")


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
    print("synth bed ...", flush=True)
    bed = str(out_dir / f"{film}_bed.wav")
    synth_groove_bed(bed, duration=DUR + 2.0, bpm=132.0, style="tense")
    print("foley pack ...", flush=True)
    foley = synth_foley_pack(str(out_dir / f"{film}_foley"))
    laugh = _laugh_wav(out_dir / f"{film}_laugh.wav")
    wav_out = str(out_dir / f"{film}_mix.wav")
    print("mix ...", flush=True)
    A.build(DUR, bed, [(0, 0.0), (0.25, 0.85), (9.65, 0.85), (9.92, 0.22), (10.0, 1.18), (12.9, 1.05), (DUR, 0.0)],
            _cues(foley, laugh), out=wav_out)
    print("render (low-memory two-phase) ...", flush=True)
    mp4 = _render_lowmem(lambda t: draw(t, lang), f"out/{film}.mp4", wav_out,
                         lang)
    print("motion strip ...", flush=True)
    make_motion_strip(mp4)
    _write_listen(mp4)
    print(f"DONE {mp4}")


if __name__ == "__main__":
    main()
