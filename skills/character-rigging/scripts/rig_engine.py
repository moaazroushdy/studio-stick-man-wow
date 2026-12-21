#!/usr/bin/env python3
"""
rig_engine.py — cutout-puppet character rigging engine for studio-stick-man-wow.

Painted, articulated 2D characters (NOT moving stills, NOT kindergarten figures):
every part is a separate shaded shape hung on an explicit joint pivot —
head / torso / upper+lower arms / hands / upper+lower legs / feet / hair /
eyes+eyelids / brows / mouth visemes — posed by FK joint angles, a walk
cycle, gesture presets, idle breathing, blink and expression. Props ride the
hand bone. Backgrounds are painted scenes in FG/MG/BG parallax layers.

Dependencies: PIL + numpy only. Deterministic: same (t, pose) -> same frame.

Quick start (film renderer):
    from rig_engine import draw_scene, draw_character, blink_amount, talk_viseme
    frame = draw_scene("fog_path", 720, 1280, t=2.0, camera_x=40)
    draw_character(frame, "youssef", x=360, ground_y=1080, height=620,
                   gesture="point", walk_phase=t*5.2, t=t,
                   blink=blink_amount(t), mouth=talk_viseme(t),
                   expression="worried")
    frame.save("frame.png")

Pose dict (degrees, + = forward toward facing direction; limbs measured
from straight down, torso/head from straight up):
    torso_lean, head_tilt, head_turn(-1..1),
    shoulder_f, elbow_f, shoulder_b, elbow_b,   # f=front arm, b=back arm
    hip_f, knee_f, hip_b, knee_b,               # knee = bend (shin back)
    root_drop (px, crouch/kneel), squash (sy about ground)
Gesture presets override/animate pose channels: idle, walk, talk, point,
hold_lantern, hold_map, hold_compass, hold_boat, hold_plank, step, kneel,
build, think, wave, celebrate.
Mouth visemes: closed, small, open, wide, round  (Arabic map: VISEMES_AR).
Expressions: neutral, happy, worried, wow, sad, determined.
Scenes: fog_path, workshop, lighthouse_dock, dawn_summit, village_lane, sea.
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

# ---------------------------------------------------------------- colour ---
def C(hexs):
    h = hexs.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def shade(c, t):   # t>0 lighten toward warm white, t<0 darken toward violet
    return mix(c, (255, 244, 224), t) if t >= 0 else mix(c, (38, 30, 74), -t)

# ------------------------------------------------------------- cast locks ---
# Identity locks (CAST_AND_PLACES.md): silhouette + hair + costume + prop.
CHARACTERS = {
    "youssef": dict(
        skin=C("#E8A87C"), hair=C("#2B2118"), beard="trimmed",
        garment=C("#0E7C86"), garment2=C("#0A5A63"), pants=C("#33383F"),
        shoes=C("#6B4226"), accent=C("#FFAA3C"), scarf=None,
        backpack=C("#B4552D"), prop="map", build=1.0, head=0.088,
        torso=0.30, thigh=0.245, shin=0.225, hair_style="wavy"),
    "salem": dict(
        skin=C("#D99A6C"), hair=C("#E8E4DA"), beard="full",
        garment=C("#E08A1E"), garment2=C("#B96A10"), pants=C("#4A3428"),
        shoes=C("#3E2A1A"), accent=C("#7A1F2B"), scarf=C("#7A1F2B"),
        backpack=None, prop="lantern", build=1.18, head=0.092,
        torso=0.32, thigh=0.235, shin=0.215, hair_style="silver"),
    "layan": dict(
        skin=C("#F0B48A"), hair=C("#33231A"), beard=None,
        garment=C("#FF6B4A"), garment2=C("#E04E30"), pants=C("#FFF3E0"),
        shoes=C("#8A4B2A"), accent=C("#FFF3E0"), scarf=C("#FFF3E0"),
        backpack=None, prop="boat", build=0.82, head=0.108,
        torso=0.27, thigh=0.20, shin=0.185, hair_style="curly"),
}

# Arabic lip-sync: phoneme group -> viseme shape.
VISEMES_AR = {
    "closed": "بم", "small": "فتثذسزص", "open": "اأإآعهحخغ",
    "wide": "يئشج", "round": "وؤقك",
}
_PHONEME = {ch: v for v, chars in VISEMES_AR.items() for ch in chars}

def viseme_for_char(ch):
    return _PHONEME.get(ch, "small")

def talk_viseme(t, rate=7.0, seed=0):
    """Deterministic talking mouth cycle (use real phoneme timing when the
    voice track exists; this is the rehearsal/proof driver)."""
    seq = ["small", "open", "wide", "small", "round", "open", "closed", "small"]
    return seq[int(t * rate + seed) % len(seq)]

def blink_amount(t, offset=0.0, period=3.1):
    """0=open, 1=closed. 150ms blink every ~3s, double-blink friendly."""
    ph = (t + offset) % period
    for start in (0.0, 0.42):          # second = occasional double blink
        if start <= ph < start + 0.16:
            return math.sin((ph - start) / 0.16 * math.pi)
    return 0.0

# ----------------------------------------------------------------- easing ---
def ease_inout(t): return t * t * (3 - 2 * t)
def ease_out_back(t):
    c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def clamp(v, a, b): return max(a, min(b, v))
def lerp(a, b, t): return a + (b - a) * t

def interpolate_pose(a, b, t):
    t = ease_inout(clamp(t, 0, 1))
    keys = set(a) | set(b)
    return {k: lerp(a.get(k, 0.0), b.get(k, 0.0), t) for k in keys}

def two_bone_ik(root, target, l1, l2, bend=+1):
    """Law-of-cosines IK: returns (joint_xy, end_xy) for hand/foot targets.
    bend=+1 knee/elbow forward, -1 backward. Use when a hand/foot must hit
    a world target (plant foot, grip prop); FK angles otherwise."""
    dx, dy = target[0] - root[0], target[1] - root[1]
    d = clamp(math.hypot(dx, dy), abs(l1 - l2) + 1e-6, l1 + l2 - 1e-6)
    a = math.acos(clamp((l1*l1 + d*d - l2*l2) / (2 * l1 * d), -1, 1))
    base = math.atan2(dy, dx)
    jx = root[0] + l1 * math.cos(base + bend * a)
    jy = root[1] + l1 * math.sin(base + bend * a)
    return (jx, jy), target

# ------------------------------------------------------------ pose presets --
BASE_POSE = dict(torso_lean=2, head_tilt=0, head_turn=0.25,
                 shoulder_f=6, elbow_f=14, shoulder_b=-6, elbow_b=14,
                 hip_f=4, knee_f=4, hip_b=-4, knee_b=4,
                 root_drop=0.0, squash=1.0)

GESTURES = {
    "idle":       dict(),
    "talk":       dict(shoulder_f=30, elbow_f=38, shoulder_b=8, elbow_b=24,
                       torso_lean=5),
    "point":      dict(shoulder_f=82, elbow_f=4, shoulder_b=-18, elbow_b=24,
                       torso_lean=8, head_turn=0.55),
    "hold_lantern": dict(shoulder_f=26, elbow_f=16, shoulder_b=-8, elbow_b=18,
                         torso_lean=4),
    "hold_map":   dict(shoulder_f=38, elbow_f=42, shoulder_b=34, elbow_b=46,
                       torso_lean=9, head_tilt=10),
    "hold_compass": dict(shoulder_f=24, elbow_f=52, shoulder_b=-6, elbow_b=16,
                         head_tilt=12),
    "hold_boat":  dict(shoulder_f=34, elbow_f=40, shoulder_b=30, elbow_b=44,
                       torso_lean=6),
    "hold_plank": dict(shoulder_f=26, elbow_f=20, shoulder_b=22, elbow_b=26,
                       torso_lean=10),
    "step":       dict(hip_f=52, knee_f=58, hip_b=-6, knee_b=6, torso_lean=11,
                       shoulder_f=-30, elbow_f=18, shoulder_b=28, elbow_b=20,
                       head_tilt=8),
    "kneel":      dict(hip_f=68, knee_f=74, hip_b=-14, knee_b=112,
                       torso_lean=14, root_drop=0.20,
                       shoulder_f=30, elbow_f=26, shoulder_b=-10, elbow_b=20),
    "build":      dict(hip_f=68, knee_f=74, hip_b=-14, knee_b=112,
                       torso_lean=24, root_drop=0.20, head_tilt=14,
                       shoulder_b=46, elbow_b=30),
    "think":      dict(shoulder_f=24, elbow_f=118, shoulder_b=-4, elbow_b=22,
                       head_tilt=9, torso_lean=6),
    "wave":       dict(shoulder_f=148, elbow_f=18, shoulder_b=-8, elbow_b=16,
                       torso_lean=-3),
    "celebrate":  dict(shoulder_f=152, elbow_f=14, shoulder_b=138, elbow_b=20,
                       torso_lean=-5, head_tilt=-6),
}
# gesture -> prop automatically in hand (override with prop=...)
GESTURE_PROP = {"hold_lantern": "lantern", "hold_map": "map",
                "hold_compass": "compass", "hold_boat": "boat",
                "hold_plank": "plank", "build": "hammer"}

def walk_pose(phase, arm_swing=1.0):
    """Walk cycle channels from phase (radians). Feet arc, knees flex on
    swing, arms counter-swing, body bobs twice per cycle."""
    s, s2 = math.sin(phase), math.sin(phase + math.pi)
    return dict(
        hip_f=25 * s, hip_b=25 * s2,
        knee_f=7 + 30 * max(0.0, math.sin(phase + 2.4)) ** 1.5,
        knee_b=7 + 30 * max(0.0, math.sin(phase + math.pi + 2.4)) ** 1.5,
        shoulder_f=26 * s2 * arm_swing, shoulder_b=26 * s * arm_swing,
        elbow_f=18 + 10 * max(0.0, s2), elbow_b=18 + 10 * max(0.0, s),
        torso_lean=7, bob=abs(math.cos(phase)) * 0.014)

# ---------------------------------------------------------- drawing helpers -
def _pt(p, length, ang_deg):
    a = math.radians(ang_deg)
    return (p[0] + length * math.sin(a), p[1] + length * math.cos(a))

def _capsule(d, p, q, w0, w1, fill, hi=None):
    """Tapered limb with round caps (square-knee law: silhouette stays
    rounded through the bend) + painted highlight along the light side."""
    d.line([p, q], fill=shade(fill, -0.22), width=int(w0 * 1.12))
    steps = 7
    for i in range(steps):
        t0, t1 = i / steps, (i + 1) / steps
        a = (lerp(p[0], q[0], t0), lerp(p[1], q[1], t0))
        b = (lerp(p[0], q[0], t1), lerp(p[1], q[1], t1))
        d.line([a, b], fill=fill, width=max(2, int(lerp(w0, w1, t0))))
    for c, w in ((p, w0), (q, w1)):
        d.ellipse([c[0]-w/2, c[1]-w/2, c[0]+w/2, c[1]+w/2], fill=fill)
    if hi:
        off = (-w0 * 0.18, -w0 * 0.10)
        d.line([(p[0]+off[0], p[1]+off[1]), (q[0]+off[0], q[1]+off[1])],
               fill=hi, width=max(2, int(w0 * 0.30)))

def _poly_shaded(d, pts, fill, light_dir=-1):
    """Painted garment panel: base + violet shadow side + warm rim edge."""
    d.polygon(pts, fill=shade(fill, -0.18))
    cx = sum(p[0] for p in pts) / len(pts)
    inner = [(cx + (p[0]-cx) * 0.86, p[1]) for p in pts]
    d.polygon(inner, fill=fill)
    lit = [(cx + (p[0]-cx) * 0.55 + light_dir * 2, p[1]) for p in pts]
    d.polygon(lit, fill=shade(fill, 0.13))

def _soft_ellipse(img, box, rgba, blur=18):
    # cropped layer only — full-frame blur per shadow/glow is 10x slower
    pad = blur * 2
    x0, y0 = int(box[0] - pad), int(box[1] - pad)
    x1, y1 = int(box[2] + pad), int(box[3] + pad)
    layer = Image.new("RGBA", (max(2, x1 - x0), max(2, y1 - y0)), (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse(
        [box[0] - x0, box[1] - y0, box[2] - x0, box[3] - y0], fill=rgba)
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(blur)),
                        (x0, y0))

def _hand(d, wrist, ang_deg, size, skin, grip=False):
    """Hand built ON the forearm axis (broken-hand law): palm elongated
    along wrist->fingertips, 4 fingers continue the axis, thumb inner."""
    tip = _pt(wrist, size, ang_deg)
    _capsule(d, wrist, tip, size * 0.52, size * 0.42, skin,
             hi=shade(skin, 0.18))
    for i, spread in enumerate((-16, -5, 6, 17)):
        base = _pt(wrist, size * 0.82, ang_deg + spread * 0.35)
        if grip:   # fingers curl over the prop edge
            end = _pt(base, size * 0.42, ang_deg + 95 + spread)
        else:
            end = _pt(base, size * (0.52 - abs(i - 1.5) * 0.07),
                      ang_deg + spread)
        _capsule(d, base, end, size * 0.17, size * 0.13, skin)
    thumb_base = _pt(wrist, size * 0.35, ang_deg - 38)
    _capsule(d, thumb_base, _pt(thumb_base, size * 0.42, ang_deg - 12),
              size * 0.19, size * 0.14, skin)
    return tip

# ------------------------------------------------------------------- props --
def _prop(img, d, name, hand, ang, s, t):
    """Props ride the hand bone; s = character height px. Lantern is a real
    light source: warm core + halo + pool (ricksclips colour law)."""
    x, y = hand
    if name == "lantern":
        sway = math.sin(t * 2.1) * 0.06 * s
        cx, cy = x + sway, y + 0.10 * s
        _soft_ellipse(img, [cx-.30*s, cy-.30*s, cx+.30*s, cy+.30*s],
                      (255, 176, 72, 110), blur=int(0.07 * s))
        d.line([hand, (cx, cy - 0.075 * s)], fill=C("#5A3A16"), width=max(2, int(.008*s)))
        w, h = 0.052 * s, 0.085 * s
        d.rounded_rectangle([cx-w, cy-h, cx+w, cy+h], radius=int(.02*s),
                            fill=C("#8A5A1E"), outline=C("#5A3A16"), width=max(2, int(.006*s)))
        d.rounded_rectangle([cx-w*.68, cy-h*.72, cx+w*.68, cy+h*.72],
                            radius=int(.016*s), fill=C("#FFD98A"))
        d.ellipse([cx-w*.34, cy-h*.4, cx+w*.34, cy+h*.42], fill=C("#FFF3C4"))
        d.polygon([(cx-w*1.15, cy-h), (cx+w*1.15, cy-h), (cx, cy-h*1.55)],
                  fill=C("#6B4214"))
    elif name == "map":
        w, h = 0.17 * s, 0.13 * s
        cx, cy = x + 0.05 * s, y + 0.02 * s
        pts = [(cx-w, cy-h), (cx-w*.3, cy-h*.82), (cx+w*.35, cy-h), (cx+w, cy-h*.8),
               (cx+w, cy+h*.8), (cx+w*.35, cy+h), (cx-w*.3, cy+h*.82), (cx-w, cy+h)]
        d.polygon(pts, fill=C("#F3E2BC"), outline=C("#B98D4F"))
        route = [(cx-w*.75, cy+h*.55), (cx-w*.3, cy+h*.1), (cx+w*.15, cy+h*.3),
                 (cx+w*.55, cy-h*.35)]
        d.line(route, fill=C("#C0392B"), width=max(2, int(.007*s)))
        for px, py in route[::3]:
            d.ellipse([px-4, py-4, px+4, py+4], fill=C("#C0392B"))
        d.line([(cx-w*.8, cy-h*.55), (cx+w*.8, cy-h*.55)], fill=C("#C9A86A"), width=2)
    elif name == "compass":
        r = 0.038 * s
        d.ellipse([x-r, y-r, x+r, y+r], fill=C("#C9962E"), outline=C("#7A5510"), width=3)
        d.ellipse([x-r*.78, y-r*.78, x+r*.78, y+r*.78], fill=C("#FFF6DC"))
        a = t * 0.7
        d.line([x, y, x + r*.62*math.sin(a), y - r*.62*math.cos(a)],
               fill=C("#C0392B"), width=max(2, int(.008*s)))
        d.line([x, y, x - r*.5*math.sin(a), y + r*.5*math.cos(a)],
               fill=C("#33404F"), width=max(2, int(.008*s)))
    elif name == "boat":
        w, h = 0.16 * s, 0.055 * s
        cx, cy = x + 0.03 * s, y + 0.045 * s
        d.polygon([(cx-w, cy-h), (cx+w, cy-h), (cx+w*.68, cy+h), (cx-w*.68, cy+h)],
                  fill=C("#9A5B2E"), outline=C("#5E3517"))
        for i in range(3):
            yy = cy - h + (i + 1) * (2 * h / 4)
            d.line([(cx-w*.92, yy), (cx+w*.92, yy)], fill=C("#6E3F1D"), width=2)
        d.line([(cx, cy-h), (cx, cy-h*2.6)], fill=C("#5E3517"), width=max(2, int(.008*s)))
        d.polygon([(cx, cy-h*2.6), (cx, cy-h*1.05), (cx+w*.55, cy-h*1.05)],
                  fill=C("#FFF3E0"), outline=C("#D9C4A3"))
    elif name == "plank":
        w, h = 0.30 * s, 0.035 * s
        cx, cy = x + 0.10 * s, y + 0.03 * s
        d.rounded_rectangle([cx-w, cy-h, cx+w, cy+h], radius=int(h*.5),
                            fill=C("#B07A42"), outline=C("#6E451F"), width=2)
        for i in (-0.6, -0.2, 0.25, 0.65):
            d.line([(cx+i*w, cy-h*.7), (cx+i*w+6, cy+h*.7)], fill=C("#8A5A2C"), width=2)
    elif name == "hammer":
        tip = _pt(hand, 0.13 * s, ang)
        _capsule(d, hand, tip, 0.022*s, 0.018*s, C("#8A5A2C"))
        hx, hy = tip
        d.rounded_rectangle([hx-.045*s, hy-.028*s, hx+.045*s, hy+.028*s],
                            radius=int(.012*s), fill=C("#5B6672"),
                            outline=C("#333B44"), width=2)

# --------------------------------------------------------------- character --
def draw_character(img, name, x, ground_y, height, pose=None, gesture=None,
                   walk_phase=None, t=0.0, blink=0.0, mouth="closed",
                   expression="neutral", flip=False, prop="auto",
                   gaze=(0.4, 0.0), shadow=True):
    """Draw one rigged character onto RGBA img. (x, ground_y) = ground point
    under pelvis; height = full character height px at this img scale.
    Returns joint dict (world coords) for QC / prop / caption anchoring."""
    if flip:   # render on own layer, mirror it, keep ground point at x
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        joints = draw_character(layer, name, x, ground_y, height, pose,
                                gesture, walk_phase, t, blink, mouth,
                                expression, False, prop, gaze, shadow)
        img.alpha_composite(layer.transpose(Image.FLIP_LEFT_RIGHT),
                            (int(2 * x - img.size[0]), 0))
        return joints
    spec = CHARACTERS[name]
    H = float(height)
    p = dict(BASE_POSE)
    if walk_phase is not None:
        p.update(walk_pose(walk_phase,
                           arm_swing=0.25 if gesture else 1.0))
    if gesture:
        p.update(GESTURES[gesture])
    if pose:
        p.update(pose)
    # idle breathing + gesture micro-motion (never a dead still)
    breath = math.sin(t * 1.9) * 0.006
    if gesture == "talk":
        p["shoulder_f"] += math.sin(t * 4.6) * 9
        p["elbow_f"] += math.sin(t * 4.6 + 1.2) * 12
        p["head_tilt"] += math.sin(t * 2.3) * 2.5
    if gesture == "wave":
        p["elbow_f"] += math.sin(t * 7.0) * 26
    if gesture == "build":   # hammer cycle: raise slow, strike fast
        cyc = (t * 1.4) % 1.0
        swing = math.sin(cyc * math.pi) ** 2
        p["shoulder_f"] = 18 + 62 * swing
        p["elbow_f"] = 70 - 52 * swing
    if gesture == "point":
        p["shoulder_f"] += math.sin(t * 3.0) * 2.5

    d = ImageDraw.Draw(img, "RGBA")
    leg = (spec["thigh"] + spec["shin"]) * H
    bob = p.get("bob", 0.0) * H
    pelvis = (x, ground_y - leg + p["root_drop"] * H - bob)
    lean = p["torso_lean"]
    torso_len = spec["torso"] * H * (1 + breath)
    shoulder_c = (pelvis[0] + torso_len * math.sin(math.radians(lean)),
                  pelvis[1] - torso_len * math.cos(math.radians(lean)))
    head_r = spec["head"] * H
    neck = (shoulder_c[0] + head_r * 0.55 * math.sin(math.radians(lean)),
            shoulder_c[1] - head_r * 0.55)
    head_c = (neck[0] + head_r * 0.95 * math.sin(math.radians(lean + p["head_tilt"])),
              neck[1] - head_r * 0.92)

    def limb(root, a1, l1, bend, l2):
        joint = _pt(root, l1, a1)
        end = _pt(joint, l2, a1 - bend)
        return joint, end

    hip_off = 0.045 * H * spec["build"]
    hip_f = (pelvis[0] + hip_off * 0.55, pelvis[1] + 0.01 * H)
    hip_b = (pelvis[0] - hip_off * 0.75, pelvis[1] + 0.012 * H)
    knee_f, ankle_f = limb(hip_f, p["hip_f"], spec["thigh"]*H, p["knee_f"], spec["shin"]*H)
    knee_b, ankle_b = limb(hip_b, p["hip_b"], spec["thigh"]*H, p["knee_b"], spec["shin"]*H)
    sh_off = 0.085 * H * spec["build"]
    perp = (math.cos(math.radians(lean)), math.sin(math.radians(lean)))
    sh_f = (shoulder_c[0] + perp[0]*sh_off*0.42, shoulder_c[1] + perp[1]*sh_off*0.42 + 0.012*H)
    sh_b = (shoulder_c[0] - perp[0]*sh_off*0.72, shoulder_c[1] - perp[1]*sh_off*0.72 + 0.016*H)
    ua, fa = 0.165 * H, 0.15 * H
    el_f, wr_f = limb(sh_f, p["shoulder_f"], ua, -p["elbow_f"], fa)
    el_b, wr_b = limb(sh_b, p["shoulder_b"], ua, -p["elbow_b"], fa)
    # note: elbow bends forearm FORWARD (+), knee bends shin BACK (-)

    if shadow:
        _soft_ellipse(img, [x-.30*H, ground_y-.035*H, x+.34*H, ground_y+.045*H],
                      (20, 16, 48, 120), blur=int(0.03 * H) + 4)
        d = ImageDraw.Draw(img, "RGBA")

    skin, gar, gar2 = spec["skin"], spec["garment"], spec["garment2"]
    def arm(sh, el, wr, base, sleeve):
        _capsule(d, sh, el, 0.072*H*spec["build"], 0.058*H*spec["build"],
                 sleeve, hi=shade(sleeve, 0.22))
        mid = (lerp(el[0], wr[0], 0.38), lerp(el[1], wr[1], 0.38))
        _capsule(d, el, mid, 0.056*H*spec["build"], 0.048*H*spec["build"], sleeve)
        _capsule(d, mid, wr, 0.046*H*spec["build"], 0.038*H*spec["build"],
                 base, hi=shade(base, 0.20))
    def leg_draw(hip, knee, ankle, pants, shoe):
        _capsule(d, hip, knee, 0.105*H*spec["build"], 0.082*H*spec["build"],
                 pants, hi=shade(pants, 0.20))
        _capsule(d, knee, ankle, 0.078*H*spec["build"], 0.056*H*spec["build"],
                 pants, hi=shade(pants, 0.16))
        # shoe: flat sole forward from ankle, rounded toe, heel
        fw, fh = 0.115 * H, 0.038 * H
        pts = [(ankle[0]-fw*.32, ankle[1]-fh*.4), (ankle[0]+fw*.55, ankle[1]-fh*.55),
               (ankle[0]+fw*.78, ankle[1]+fh*.25), (ankle[0]+fw*.72, ankle[1]+fh*.8),
               (ankle[0]-fw*.34, ankle[1]+fh*.8)]
        d.polygon(pts, fill=shoe)
        d.line([pts[3], pts[4]], fill=shade(shoe, -0.3), width=max(2, int(.008*H)))
        d.line([pts[1], pts[2]], fill=shade(shoe, 0.30), width=3)

    # back arm + back leg (darker = depth), backpack behind torso
    arm(sh_b, el_b, wr_b, shade(skin, -0.14), shade(gar, -0.20))
    _hand(d, wr_b, p["shoulder_b"] + p["elbow_b"], 0.075*H, shade(skin, -0.14),
          grip=(gesture in ("hold_map", "hold_boat", "hold_plank")))
    leg_draw(hip_b, knee_b, ankle_b, shade(spec["pants"], -0.18),
             shade(spec["shoes"], -0.15))
    if spec["backpack"]:
        bw, bh = 0.13*H, 0.20*H
        bx, by = shoulder_c[0] - 0.115*H, shoulder_c[1] + 0.10*H
        d.rounded_rectangle([bx-bw/2, by-bh/2, bx+bw/2, by+bh/2],
                            radius=int(.04*H), fill=spec["backpack"],
                            outline=shade(spec["backpack"], -0.3), width=3)
        d.rounded_rectangle([bx-bw*.34, by-bh*.1, bx+bw*.34, by+bh*.38],
                            radius=int(.025*H), fill=shade(spec["backpack"], 0.16))
        d.line([(bx-bw*.3, by-bh*.42), (bx+bw*.3, by-bh*.42)],
               fill=shade(spec["backpack"], 0.35), width=max(2, int(.01*H)))
    leg_draw(hip_f, knee_f, ankle_f, spec["pants"], spec["shoes"])

    # torso garment: coat / jacket / dress, hem follows character
    hem_drop = {"youssef": 0.10, "salem": 0.24, "layan": 0.17}[name] * H
    hem_y = pelvis[1] + hem_drop + math.sin(t * 2.2) * 0.004 * H  # cloth lag
    tw = 0.115 * H * spec["build"]
    hem_w = tw * (1.55 if name == "layan" else 1.22)
    waist = tw * 0.82
    mid_y = lerp(shoulder_c[1], hem_y, 0.55)
    torso_pts = [(shoulder_c[0]-tw*0.72, shoulder_c[1]-0.035*H),
                 (shoulder_c[0]+tw*0.72, shoulder_c[1]-0.035*H),
                 (shoulder_c[0]+tw, shoulder_c[1]+0.03*H),
                 (lerp(shoulder_c[0], pelvis[0], 0.55)+waist, mid_y),
                 (pelvis[0]+hem_w, hem_y), (pelvis[0]-hem_w, hem_y),
                 (lerp(shoulder_c[0], pelvis[0], 0.55)-waist, mid_y),
                 (shoulder_c[0]-tw, shoulder_c[1]+0.03*H)]
    _poly_shaded(d, torso_pts, gar)
    for sh in (sh_f, sh_b):   # rounded shoulder caps, no square corners
        rr = 0.052 * H * spec["build"]
        d.ellipse([sh[0]-rr, sh[1]-rr, sh[0]+rr, sh[1]+rr], fill=gar)
        d.arc([sh[0]-rr, sh[1]-rr, sh[0]+rr, sh[1]+rr], 100, 230,
              fill=shade(gar, 0.35), width=3)
    # chest opening / shirt / dress sash + buttons / belt
    if name == "layan":
        d.polygon([(shoulder_c[0]-tw*.5, shoulder_c[1]), (shoulder_c[0]+tw*.5, shoulder_c[1]),
                   (pelvis[0]+hem_w*.4, hem_y), (pelvis[0]-hem_w*.4, hem_y)],
                  fill=shade(gar, 0.18))
        d.line([(pelvis[0]-hem_w*.8, pelvis[1]+.02*H), (pelvis[0]+hem_w*.8, pelvis[1]+.02*H)],
               fill=C("#FFF3E0"), width=int(.028*H))
    else:
        d.polygon([(shoulder_c[0]-tw*.42, shoulder_c[1]-.005*H),
                   (shoulder_c[0]+tw*.30, shoulder_c[1]-.005*H),
                   (pelvis[0]+tw*.1, pelvis[1]+.04*H)],
                  fill=C("#FFF1DC") if name == "youssef" else shade(gar, -0.12))
        for i in range(3):
            byy = lerp(shoulder_c[1], pelvis[1], 0.35 + i * 0.24)
            bxx = lerp(shoulder_c[0], pelvis[0], 0.35 + i * 0.24) + tw * 0.42
            d.ellipse([bxx-4, byy-4, bxx+4, byy+4], fill=C("#FFD98A"))
    if spec["backpack"]:  # strap across chest
        d.line([(shoulder_c[0]-tw*.8, shoulder_c[1]+.01*H),
                (pelvis[0]+tw*.7, pelvis[1]+.05*H)],
               fill=shade(spec["backpack"], -0.1), width=int(.032*H))
    # neck trapezoid UNDER head, OVER torso (zero-gap law) + collar/scarf
    nw = head_r * 0.42
    d.polygon([(neck[0]-nw, neck[1]+head_r*.75), (neck[0]+nw, neck[1]+head_r*.75),
               (head_c[0]+nw*.8, head_c[1]+head_r*.55),
               (head_c[0]-nw*.8, head_c[1]+head_r*.55)], fill=shade(skin, -0.10))
    if spec["scarf"]:
        d.rounded_rectangle([neck[0]-tw*.78, neck[1]+head_r*.28,
                             neck[0]+tw*.78, neck[1]+head_r*.95],
                            radius=int(.016*H), fill=spec["scarf"])
        sway = math.sin(t * 2.4) * 0.012 * H
        d.polygon([(neck[0]-tw*.55, neck[1]+head_r*.8),
                   (neck[0]-tw*.1, neck[1]+head_r*.85),
                   (neck[0]-tw*.25+sway, pelvis[1]-.02*H),
                   (neck[0]-tw*.7+sway, pelvis[1]-.05*H)],
                  fill=shade(spec["scarf"], -0.12))

    _draw_head(img, d, spec, head_c, head_r, p, blink, mouth, expression,
               gaze, t, H)

    # front arm over torso, hand on forearm axis, prop in grip
    arm(sh_f, el_f, wr_f, skin, gar)
    hand_ang = p["shoulder_f"] + p["elbow_f"]
    use_prop = GESTURE_PROP.get(gesture) if prop == "auto" else prop
    _hand(d, wr_f, hand_ang, 0.078*H, skin, grip=bool(use_prop))
    if use_prop:
        grip_pt = _pt(wr_f, 0.055*H, hand_ang)
        _prop(img, ImageDraw.Draw(img, "RGBA"), use_prop, grip_pt, hand_ang, H, t)
        d = ImageDraw.Draw(img, "RGBA")
    if name == "salem" and gesture != "hold_compass":
        pass  # compass lives on chest chain when not held
    joints = dict(pelvis=pelvis, shoulder=shoulder_c, head=head_c,
                  elbow_f=el_f, wrist_f=wr_f, elbow_b=el_b, wrist_b=wr_b,
                  knee_f=knee_f, ankle_f=ankle_f, knee_b=knee_b,
                  ankle_b=ankle_b, pose=p)
    return joints

def _draw_head(img, d, spec, c, r, p, blink, mouth, expression, gaze, t, H):
    skin, hair = spec["skin"], spec["hair"]
    turn = clamp(p.get("head_turn", 0.25), -1, 1)
    fx = c[0] + turn * r * 0.30          # feature plane shifts with turn
    # ears
    for sgn in (-1, 1):
        ex = c[0] + sgn * r * 0.92
        d.ellipse([ex-r*.20, c[1]-r*.05, ex+r*.20, c[1]+r*.38], fill=shade(skin, -0.06))
    # face: painted gradient via layered ellipses + warm rim on light side
    d.ellipse([c[0]-r, c[1]-r*1.06, c[0]+r, c[1]+r*1.10], fill=shade(skin, -0.16))
    d.ellipse([c[0]-r*.94, c[1]-r*1.02, c[0]+r*.88, c[1]+r*1.04], fill=skin)
    d.ellipse([c[0]-r*.72, c[1]-r*.88, c[0]+r*.45, c[1]+r*.55], fill=shade(skin, 0.13))
    d.arc([c[0]-r, c[1]-r*1.06, c[0]+r, c[1]+r*1.10], 105, 215,
          fill=(255, 214, 150), width=max(2, int(r * 0.07)))   # rim light
    # cheeks
    for sgn in (-1, 1):
        cx = fx + sgn * r * 0.55
        d.ellipse([cx-r*.24, c[1]+r*.34, cx+r*.24, c[1]+r*.62],
                  fill=mix(skin, C("#FF8A70"), 0.45))
    # beard (under mouth) / trimmed jaw shadow
    if spec["beard"] == "full":
        # teardrop beard mass: cheeks -> point well below chin, over coat
        d.polygon([(c[0]-r*.98, c[1]+r*.05), (c[0]+r*.98, c[1]+r*.05),
                   (c[0]+r*.78, c[1]+r*1.05), (c[0]+r*.30, c[1]+r*1.72),
                   (c[0], c[1]+r*1.88), (c[0]-r*.34, c[1]+r*1.66),
                   (c[0]-r*.80, c[1]+r*1.0)], fill=hair)
        for i in range(7):   # strand shading
            x0 = c[0] - r * 0.6 + i * r * 0.2
            d.line([(x0, c[1]+r*.75), (x0 - 3, c[1]+r*1.45)],
                   fill=shade(hair, -0.20), width=max(2, int(r*.06)))
        d.ellipse([fx-r*.40, c[1]+r*.38, fx+r*.40, c[1]+r*.92], fill=skin)
    elif spec["beard"] == "trimmed":
        d.polygon([(c[0]-r*.92, c[1]+r*.28), (c[0]+r*.92, c[1]+r*.28),
                   (c[0]+r*.66, c[1]+r*.98), (c[0], c[1]+r*1.22),
                   (c[0]-r*.66, c[1]+r*.98)],
                  fill=mix(hair, skin, 0.18))
        d.ellipse([fx-r*.60, c[1]+r*.14, fx+r*.60, c[1]+r*.94], fill=skin)
    # hair mass by style (secondary bounce from t)
    bounce = math.sin(t * 3.1) * r * 0.03
    if spec["hair_style"] == "curly":
        for i in range(26):
            a = math.radians(180 + i * (180 / 25) + (i % 3) * 7)
            hx = c[0] + math.cos(a) * r * 0.98
            hy = c[1] - r * 0.18 + math.sin(a) * r * 0.92 + bounce
            rr = r * (0.34 + (i % 4) * 0.05)
            d.ellipse([hx-rr, hy-rr, hx+rr, hy+rr],
                      fill=shade(hair, 0.10 if i % 3 else -0.05))
        for sgn in (-1, 1):   # side volume down to shoulders
            for j in range(4):
                hx, hy = c[0] + sgn * r * 1.02, c[1] + r * (0.25 + j * 0.42) + bounce
                rr = r * 0.36
                d.ellipse([hx-rr, hy-rr, hx+rr, hy+rr], fill=shade(hair, 0.06))
        d.ellipse([c[0]-r*.30, c[1]-r*1.28, c[0]+r*.05, c[1]-r*.95],
                  fill=C("#FFD166"))   # hair clip accent
    elif spec["hair_style"] == "silver":
        d.pieslice([c[0]-r*1.04, c[1]-r*1.22, c[0]+r*1.04, c[1]+r*.30],
                   180, 360, fill=hair)
        for i in range(6):
            a = math.radians(195 + i * 30)
            x0 = c[0] + math.cos(a) * r * 0.9
            y0 = c[1] - r * 0.42 + math.sin(a) * r * 0.72
            d.arc([x0-r*.3, y0-r*.3, x0+r*.3, y0+r*.3], 180, 330,
                  fill=shade(hair, -0.22), width=max(2, int(r*.07)))
    else:  # wavy
        d.pieslice([c[0]-r*1.03, c[1]-r*1.20, c[0]+r*1.03, c[1]+r*.34],
                   175, 365, fill=hair)
        for i in range(7):
            hx = c[0] - r * 0.85 + i * r * 0.28
            hy = c[1] - r * (0.62 + 0.16 * math.sin(i * 1.7)) + bounce
            rr = r * 0.32
            d.ellipse([hx-rr, hy-rr*.8, hx+rr, hy+rr*.8],
                      fill=shade(hair, 0.12 if i % 2 else 0.0))
        for sgn in (-1, 1):   # side hair over ears
            d.ellipse([c[0]+sgn*r*1.02-r*.26, c[1]-r*.55,
                       c[0]+sgn*r*1.02+r*.26, c[1]+r*.30], fill=hair)
    # brows by expression
    brow = {"neutral": (0, 0), "happy": (-4, 6), "worried": (9, -12),
            "wow": (-9, 4), "sad": (7, -8), "determined": (5, 10)}[expression]
    for sgn in (-1, 1):
        bx = fx + sgn * r * 0.38
        by = c[1] - r * 0.30 + brow[0] * r / 60
        tilt = brow[1] * sgn
        d.line([(bx - r*.24, by + tilt*r/300), (bx + r*.24, by - tilt*r/300)],
               fill=shade(hair, -0.05), width=max(3, int(r * 0.11)))
    # eyes: white, iris, pupil, catchlight, EYELID blink (never scaleY)
    eye_open = 1.0 - clamp(blink, 0, 1)
    if expression == "wow":
        eye_open = min(1.25, eye_open + 0.25)
    for sgn in (-1, 1):
        ex = fx + sgn * r * 0.38
        ew = r * (0.27 if sgn > 0 else 0.27 - abs(turn) * 0.05)
        eh = r * 0.34 * max(eye_open, 0.04)
        ey = c[1] - r * 0.02
        d.ellipse([ex-ew, ey-eh, ex+ew, ey+eh], fill=(255, 252, 246))
        gx, gy = gaze[0] * ew * 0.45, gaze[1] * eh * 0.4
        ir = ew * 0.62
        d.ellipse([ex+gx-ir, ey+gy-ir, ex+gx+ir, ey+gy+ir], fill=C("#4A2C17"))
        d.ellipse([ex+gx-ir*.55, ey+gy-ir*.55, ex+gx+ir*.55, ey+gy+ir*.55],
                  fill=C("#140B06"))
        d.ellipse([ex+gx-ir*.1, ey+gy-ir*.75, ex+gx+ir*.45, ey+gy-ir*.2],
                  fill=(255, 255, 255))
        if blink > 0.03:   # lid descends with lash line
            lid_y = ey - eh + 2 * eh * clamp(blink, 0, 1)
            d.pieslice([ex-ew, ey-eh, ex+ew, ey+eh], 180, 360, fill=shade(skin, 0.04))
            d.line([(ex-ew, lid_y), (ex+ew, lid_y)], fill=shade(skin, -0.25),
                   width=max(2, int(r * 0.06)))
        d.arc([ex-ew, ey-eh*1.15, ex+ew, ey+eh*0.7], 190, 350,
              fill=shade(hair, 0.05), width=max(2, int(r * 0.07)))  # lashes
    # nose
    d.arc([fx-r*.02, c[1]+r*.18, fx+r*.24, c[1]+r*.48], 300, 95,
          fill=shade(skin, -0.30), width=max(2, int(r * 0.06)))
    # mouth viseme (+ expression corners)
    mx, my = fx + r * 0.04, c[1] + r * 0.66
    lip = C("#9A4A3A")
    smile = {"happy": 1, "wow": 0.4, "worried": -1, "sad": -1}.get(expression, 0)
    if mouth == "closed":
        d.arc([mx-r*.30, my-r*.22+smile*r*.05, mx+r*.30, my+r*.20],
              15 if smile >= 0 else 195, 165 if smile >= 0 else 345,
              fill=lip, width=max(3, int(r * 0.09)))
    elif mouth == "round":
        d.ellipse([mx-r*.16, my-r*.16, mx+r*.16, my+r*.20], fill=C("#6E2A20"),
                  outline=lip, width=max(2, int(r*.06)))
    else:
        w, h = {"small": (0.30, 0.13), "open": (0.34, 0.34),
                "wide": (0.46, 0.20)}[mouth]
        d.ellipse([mx-r*w, my-r*h*.7, mx+r*w, my+r*h], fill=C("#6E2A20"),
                  outline=lip, width=max(2, int(r*.06)))
        if mouth in ("open", "wide"):   # teeth + tongue
            d.pieslice([mx-r*w*.85, my-r*h*.7, mx+r*w*.85, my+r*h*.25],
                       0, 180, fill=(255, 250, 240))
            d.ellipse([mx-r*w*.5, my+r*h*.35, mx+r*w*.5, my+r*h*.95],
                      fill=C("#D96A5E"))

# ------------------------------------------------------------------ scenes --
_SCENE_CACHE = {}

def _sky(w, h, top, mid, bot):
    yy = np.linspace(0, 1, h)[:, None]
    arr = np.zeros((h, w, 3), dtype=np.uint8)
    for i in range(3):
        arr[:, :, i] = np.where(yy < 0.55,
                                top[i] + (mid[i]-top[i]) * (yy/0.55),
                                mid[i] + (bot[i]-mid[i]) * ((yy-0.55)/0.45))
    return Image.fromarray(arr, "RGB").convert("RGBA")

def _ridge(d, w, base_y, amp, color, seed, xoff=0):
    rng = np.random.default_rng(seed)
    pts = [(-60, base_y)]
    n = 9
    for i in range(n + 1):
        pts.append((-60 + (w + 120) * i / n,
                    base_y - amp * (0.35 + 0.65 * rng.random())))
    pts += [(w + 60, base_y + amp * 2.2), (-60, base_y + amp * 2.2)]
    d.polygon([(px + xoff, py) for px, py in pts], fill=color)

def _scene_layers(name, w, h):
    """Painted BG/MG/FG layers, each w+240 wide for parallax travel."""
    W = w + 240
    bg = Image.new("RGBA", (W, h), (0, 0, 0, 0))
    mg = Image.new("RGBA", (W, h), (0, 0, 0, 0))
    fg = Image.new("RGBA", (W, h), (0, 0, 0, 0))
    db, dm, df = ImageDraw.Draw(bg), ImageDraw.Draw(mg), ImageDraw.Draw(fg)
    gy = int(h * 0.845)
    if name == "fog_path":
        bg.paste(_sky(W, h, C("#3B3A6E"), C("#8E7FB8"), C("#E8C9A8")), (0, 0))
        _soft_ellipse(bg, [W*.55, h*.06, W*.95, h*.34], (255, 205, 130, 150), 60)
        db = ImageDraw.Draw(bg)
        _ridge(db, W, h*.52, h*.16, C("#5A548E"), 3)
        _ridge(db, W, h*.64, h*.12, C("#47406E"), 7)
        for i in range(14):   # pine silhouettes MG
            px = (i * 173) % W
            ph = h * (0.10 + (i % 4) * 0.025)
            py = gy - h * 0.02 - (i % 3) * 14
            dm.polygon([(px, py-ph), (px-ph*.22, py), (px+ph*.22, py)],
                       fill=C("#2E2A52"))
            dm.rectangle([px-4, py-6, px+4, py+16], fill=C("#241F42"))
        dm.rectangle([0, gy, W, h], fill=C("#3E3663"))
        for i in range(9):    # stepping stones, one golden
            sx = W * (0.08 + i * 0.11)
            sy = gy + h * (0.035 + (i % 2) * 0.03)
            col = C("#FFC95E") if i == 4 else C("#8E86B8")
            dm.ellipse([sx-70, sy-20, sx+70, sy+24], fill=col)
            dm.ellipse([sx-70, sy-20, sx+70, sy+8], fill=shade(col, 0.22))
    elif name == "workshop":
        bg.paste(_sky(W, h, C("#2E3A5C"), C("#4A5578"), C("#6B5A72")), (0, 0))
        db = ImageDraw.Draw(bg)
        db.rectangle([0, 0, W, gy], fill=C("#5C4A3E"))
        for i in range(8):
            db.line([(0, i*h*.11), (W, i*h*.11)], fill=C("#4E3E33"), width=3)
        # window with dawn light
        wx, wy, ww, wh = W*.60, h*.10, W*.26, h*.30
        db.rounded_rectangle([wx, wy, wx+ww, wy+wh], 18, fill=C("#F7C873"),
                             outline=C("#3A2C22"), width=10)
        _ridge(db, int(ww), wy+wh*.75, wh*.3, C("#B87A4A"), 5, xoff=int(wx))
        db.line([(wx+ww/2, wy), (wx+ww/2, wy+wh)], fill=C("#3A2C22"), width=8)
        # pinned maps (no text) + shelves with jars/books
        for i, (mx, my) in enumerate([(W*.08, h*.14), (W*.30, h*.20), (W*.16, h*.36)]):
            db.rectangle([mx, my, mx+W*.17, my+h*.15], fill=C("#F3E2BC"),
                         outline=C("#B98D4F"), width=3)
            db.line([(mx+16, my+h*.11), (mx+W*.07, my+h*.05),
                     (mx+W*.13, my+h*.09)], fill=C("#C0392B"), width=4)
        for sx in (W*.06, W*.66):
            dm.rectangle([sx, h*.56, sx+W*.28, h*.575], fill=C("#6E4A2C"))
            for j in range(6):
                dm.rounded_rectangle([sx+14+j*W*.042, h*.505, sx+44+j*W*.042, h*.56],
                                     6, fill=[C("#0E7C86"), C("#E08A1E"),
                                              C("#FF6B4A"), C("#7A1F2B")][j % 4])
        dm.rectangle([0, gy, W, h], fill=C("#4A3828"))
        for i in range(10):
            dm.line([(i*W/9, gy), (i*W/9-60, h)], fill=C("#3A2C1E"), width=4)
        dm.rectangle([W*.30, gy-h*.09, W*.72, gy-h*.065], fill=C("#7A5230"))  # bench
        dm.rectangle([W*.33, gy-h*.065, W*.36, gy], fill=C("#5E3E22"))
        dm.rectangle([W*.66, gy-h*.065, W*.69, gy], fill=C("#5E3E22"))
    elif name in ("lighthouse_dock", "sea"):
        bg.paste(_sky(W, h, C("#27436E"), C("#5E8FB8"), C("#F2C98A")), (0, 0))
        _soft_ellipse(bg, [W*.02, h*.05, W*.42, h*.33], (255, 205, 130, 160), 60)
        db = ImageDraw.Draw(bg)
        if name == "lighthouse_dock":
            lx = W * 0.74
            for i in range(6):
                yy0 = h * 0.20 + i * h * 0.075
                col = C("#F4EFE6") if i % 2 == 0 else C("#D64541")
                db.polygon([(lx-52+i*3, yy0+h*.075), (lx+52-i*3, yy0+h*.075),
                            (lx+46-i*3, yy0), (lx-46+i*3, yy0)], fill=col)
            db.rectangle([lx-34, h*.145, lx+34, h*.205], fill=C("#33404F"))
            db.ellipse([lx-20, h*.155, lx+20, h*.195], fill=C("#FFE9A8"))
            db.polygon([(lx-44, h*.145), (lx+44, h*.145), (lx, h*.095)],
                       fill=C("#26303C"))
            _soft_ellipse(bg, [lx-130, h*.06, lx+130, h*.28], (255, 220, 140, 90), 50)
            db = ImageDraw.Draw(bg)
        _ridge(db, W, h*.60, h*.07, C("#3E6391"), 11)
        dm.rectangle([0, h*.62, W, h], fill=C("#146B7A"))       # sea
        for i in range(46):   # wave sparkles
            rng = np.random.default_rng(i * 7 + 1)
            wx, wy = rng.random() * W, h * (0.64 + rng.random() * 0.30)
            ln = 26 + rng.random() * 60
            dm.arc([wx-ln, wy-9, wx+ln, wy+11], 15, 165,
                   fill=(190, 235, 240, 200), width=4)
        if name == "lighthouse_dock":
            dm.rectangle([0, gy, W, h], fill=C("#7A5230"))     # dock
            for i in range(12):
                dm.line([(i*W/11, gy), (i*W/11-40, h)], fill=C("#5E3E22"), width=5)
            dm.line([(0, gy+8), (W, gy+8)], fill=C("#9A6B3E"), width=8)
            for px in (W*.12, W*.88):   # posts + rope
                dm.rectangle([px-13, gy-h*.11, px+13, gy+30], fill=C("#5E3E22"))
            dm.arc([W*.12, gy-h*.13, W*.88, gy+h*.02], 8, 172,
                   fill=C("#D9C4A3"), width=6)
        else:
            bx, by = W * 0.5, h * 0.80   # boat hull MG
            dm.polygon([(bx-260, by), (bx+260, by), (bx+180, by+110), (bx-180, by+110)],
                       fill=C("#9A5B2E"), outline=C("#5E3517"))
            dm.line([(bx, by), (bx, by-h*.24)], fill=C("#5E3517"), width=10)
            dm.polygon([(bx, by-h*.24), (bx, by-16), (bx+190, by-16)],
                       fill=C("#FFF3E0"), outline=C("#D9C4A3"))
    elif name == "dawn_summit":
        bg.paste(_sky(W, h, C("#4A3A7A"), C("#E87A8A"), C("#FFD98A")), (0, 0))
        _soft_ellipse(bg, [W*.28, h*.10, W*.78, h*.48], (255, 214, 130, 190), 70)
        db = ImageDraw.Draw(bg)
        db.ellipse([W*.42, h*.22, W*.62, h*.36], fill=C("#FFF0BC"))
        _ridge(db, W, h*.58, h*.15, C("#6E548E"), 13)
        _ridge(db, W, h*.70, h*.11, C("#4E3A6E"), 17)
        dm.polygon([(0, h), (W*.30, gy-h*.04), (W*.62, gy+h*.02), (W, gy-h*.02),
                    (W, h)], fill=C("#3E2F5C"))
        for i in range(7):    # golden steps up the summit
            sx = W * (0.16 + i * 0.115)
            sy = gy + h * 0.055 - i * h * 0.012
            dm.ellipse([sx-64, sy-18, sx+64, sy+22], fill=C("#FFC95E"))
            dm.ellipse([sx-64, sy-18, sx+64, sy+6], fill=C("#FFE3A0"))
        for i in range(20):   # birds
            rng = np.random.default_rng(i + 40)
            bx, by = rng.random() * W, h * (0.10 + rng.random() * 0.22)
            db.arc([bx-16, by-8, bx, by+8], 200, 340, fill=C("#33284E"), width=3)
            db.arc([bx, by-8, bx+16, by+8], 200, 340, fill=C("#33284E"), width=3)
    elif name == "village_lane":
        bg.paste(_sky(W, h, C("#3A4A8E"), C("#C97A9A"), C("#FFD9A0")), (0, 0))
        _soft_ellipse(bg, [W*.55, h*.04, W*.95, h*.30], (255, 205, 130, 140), 55)
        db = ImageDraw.Draw(bg)
        _ridge(db, W, h*.50, h*.10, C("#5A548E"), 19)
        houses = [(0.02, "#F2D8B0", "#B4552D"), (0.30, "#F7E8D0", "#7A1F2B"),
                  (0.58, "#EFD0A8", "#0E7C86"), (0.84, "#F7E8D0", "#B4552D")]
        for fx, wall, roof in houses:
            hx, hw, hh = W*fx, W*0.24, h*0.24
            hy = gy - hh
            dm.rectangle([hx, hy, hx+hw, gy], fill=C(wall))
            dm.polygon([(hx-18, hy), (hx+hw+18, hy), (hx+hw/2, hy-h*.085)],
                       fill=C(roof))
            for wx_ in (hx+hw*.16, hx+hw*.60):
                dm.rounded_rectangle([wx_, hy+hh*.22, wx_+hw*.24, hy+hh*.52],
                                     8, fill=C("#FFD98A"), outline=C("#8A6A42"), width=4)
            dm.rounded_rectangle([hx+hw*.38, hy+hh*.55, hx+hw*.62, gy],
                                 10, fill=C("#6E451F"))
        dm.rectangle([0, gy, W, h], fill=C("#5C5480"))
        for i in range(26):   # cobbles
            rng = np.random.default_rng(i * 3 + 2)
            cx, cy = rng.random() * W, gy + 18 + rng.random() * (h - gy - 30)
            dm.ellipse([cx-42, cy-13, cx+42, cy+15], fill=C("#6E6494"),
                       outline=C("#4A4270"))
    else:
        raise ValueError(f"unknown scene {name!r}")
    # foreground silhouettes (fastest parallax): grass / rocks bottom corners
    for i in range(30):
        rng = np.random.default_rng(i * 13 + 5)
        gx = rng.random() * W
        gh = h * (0.016 + rng.random() * 0.028)
        df.line([(gx, h), (gx + (rng.random()-0.5)*36, h-gh)],
                fill=(30, 26, 58, 170), width=5)
    return bg, mg, fg

def draw_scene(name, w, h, t=0.0, camera_x=0.0):
    """Composite painted scene with FG/MG/BG parallax. camera_x in px of
    travel; layers move at 0.25 / 0.55 / 1.0 rates. Fog + light drift with t.
    Returns RGBA frame; draw characters between MG and FG by calling
    scene_layers() directly when foreground must overlap feet."""
    bg, mg, fg = scene_layers(name, w, h)
    frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for layer, rate in ((bg, 0.25), (mg, 0.55), (fg, 1.0)):
        x0 = int(clamp(120 + camera_x * rate, 0, 240))
        frame.alpha_composite(layer.crop((x0, 0, x0 + w, h)), (0, 0))
    if name == "fog_path":   # drifting fog bands over the path
        for i in range(4):
            fy = h * (0.55 + i * 0.11)
            fx = ((t * (14 + i * 7) + i * 260) % (w + 500)) - 250
            _soft_ellipse(frame, [fx-260, fy-42, fx+260, fy+42],
                          (232, 226, 248, 74), blur=34)
    # vignette
    vig = _vignette(w, h)
    frame.alpha_composite(vig, (0, 0))
    return frame

def scene_layers(name, w, h):
    key = (name, w, h)
    if key not in _SCENE_CACHE:
        _SCENE_CACHE[key] = _scene_layers(name, w, h)
    return _SCENE_CACHE[key]

_VIG = {}
def _vignette(w, h):
    if (w, h) not in _VIG:
        yy, xx = np.mgrid[0:h, 0:w]
        dist = np.sqrt(((xx-w/2)/(w*0.72))**2 + ((yy-h/2)/(h*0.72))**2)
        alpha = (np.clip(dist-0.72, 0, 1) ** 2 * 120).astype(np.uint8)
        arr = np.zeros((h, w, 4), dtype=np.uint8)
        arr[:, :, 3] = alpha
        arr[:, :, 0], arr[:, :, 1], arr[:, :, 2] = 24, 18, 52
        _VIG[(w, h)] = Image.fromarray(arr, "RGBA")
    return _VIG[(w, h)]

# ------------------------------------------------------------ proof render --
def proof_frame(t, w=720, h=1280):
    """14s directing proof: each character walks, talks (viseme cycle),
    gestures and blinks; finale = all three, step onto the golden stone."""
    gy = int(h * 0.845)
    if t < 3.5:        # Youssef: fog path, worried talk -> point -> map
        frame = draw_scene("fog_path", w, h, t, camera_x=t * 26)
        g = "talk" if t < 1.6 else ("point" if t < 2.6 else "hold_map")
        draw_character(frame, "youssef", w*0.46, gy, h*0.52, gesture=g,
                       walk_phase=t*5.4 if t < 2.6 else None, t=t,
                       blink=blink_amount(t), mouth=talk_viseme(t),
                       expression="worried" if t < 2.6 else "determined")
    elif t < 7.0:      # Salem: lighthouse dock, lantern walk -> compass talk
        lt = t - 3.5
        frame = draw_scene("lighthouse_dock", w, h, t, camera_x=lt * 18)
        g = "hold_lantern" if lt < 1.9 else "hold_compass"
        draw_character(frame, "salem", w*0.44, gy, h*0.50, gesture=g,
                       walk_phase=lt*4.2 if lt < 1.9 else None, t=t,
                       blink=blink_amount(t, 1.1), mouth=talk_viseme(t, seed=3),
                       expression="happy")
    elif t < 10.5:     # Layan: village lane, boat walk -> kneel + build
        lt = t - 7.0
        frame = draw_scene("village_lane", w, h, t, camera_x=lt * 30)
        if lt < 1.7:
            draw_character(frame, "layan", w*0.46, gy, h*0.40,
                           gesture="hold_boat", walk_phase=lt*6.4, t=t,
                           blink=blink_amount(t, 2.0),
                           mouth=talk_viseme(t, seed=5), expression="happy")
        else:
            draw_character(frame, "layan", w*0.42, gy, h*0.40,
                           gesture="build", t=t, blink=blink_amount(t, 2.0),
                           mouth=talk_viseme(t, seed=5) if lt > 2.9 else "closed",
                           expression="determined")
            d = ImageDraw.Draw(frame)
            d.rounded_rectangle([w*0.52, gy-16, w*0.86, gy+4], 8,
                                fill=C("#B07A42"), outline=C("#6E451F"), width=3)
    else:              # finale: dawn summit, the step, all three talk/react
        lt = t - 10.5
        frame = draw_scene("dawn_summit", w, h, t, camera_x=lt * 12)
        draw_character(frame, "salem", w*0.20, gy, h*0.44,
                       gesture="hold_lantern", t=t, blink=blink_amount(t, 0.6),
                       mouth="closed", expression="happy")
        step = lt > 1.1
        draw_character(frame, "youssef", w*0.50, gy - (h*0.018 if step else 0),
                       h*0.47, gesture="step" if step else "talk", t=t,
                       blink=blink_amount(t, 1.7),
                       mouth=talk_viseme(t, seed=1),
                       expression="wow" if step else "worried")
        draw_character(frame, "layan", w*0.72, gy, h*0.36,
                       gesture="celebrate" if lt > 2.2 else "hold_boat", t=t,
                       blink=blink_amount(t, 2.6),
                       mouth=talk_viseme(t, seed=6) if lt > 2.2 else "closed",
                       expression="happy")
    return frame.convert("RGB")

def render_proof(out_mp4, sheet_jpg, seconds=14.0, fps=24, w=720, h=1280):
    import subprocess
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19",
         "-movflags", "+faststart", out_mp4],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL)
    sheet_times = [0.7, 2.1, 3.1, 4.4, 6.2, 8.0, 9.6, 10.2, 11.0, 12.2, 13.0, 13.8]
    sheet = []
    for i in range(int(seconds * fps)):
        t = i / fps
        frame = proof_frame(t, w, h)
        proc.stdin.write(frame.tobytes())
        if any(abs(t - s) < 0.5 / fps for s in sheet_times):
            sheet.append((t, frame.resize((w // 3, h // 3))))
    proc.stdin.close()
    proc.wait()
    cols, rows = 4, 3
    tw, th = w // 3, h // 3
    contact = Image.new("RGB", (cols * tw, rows * (th + 26)), (18, 16, 34))
    d = ImageDraw.Draw(contact)
    for i, (t, thumb) in enumerate(sheet[:12]):
        cx, cy = (i % cols) * tw, (i // cols) * (th + 26)
        contact.paste(thumb, (cx, cy + 26))
        d.text((cx + 8, cy + 6), f"t={t:.1f}s", fill=(255, 220, 150))
    contact.save(sheet_jpg, quality=88)
    return out_mp4, sheet_jpg

if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "rig_test.mp4"
    sheet = sys.argv[2] if len(sys.argv) > 2 else "rig_sheet.jpg"
    print(render_proof(out, sheet))
