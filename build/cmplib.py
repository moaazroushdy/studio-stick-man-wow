"""cmplib.py - the shared cast, stages and carriers for the two-panel comparison films.

The comparison lane (film10, film11, film12) needs the same four things in every film:
  a faceless rounded stickman at 4.5 heads with a dark outline,
  a lit stage split into one or two panels with a hard seam,
  constant micro-carriers that keep moving during holds (weather, dust, ripple, rolling props),
  and HUD numbers drawn in screen space so a counter reads the same on any camera.

Nothing here is a film. The films own their choreography; this owns the drawing so that
frame 0 is already in motion and no panel is ever still for two seconds.
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import studio as S
from studio import W, H, lerp, seg, ease_io, ease_out, clamp, smooth

INK = (16, 16, 18)
STEEL = (36, 40, 46)
BONE = (232, 228, 218)
DIM = (168, 164, 154)
RED = (222, 62, 48)
AMBER = (236, 176, 62)
WATER = (58, 108, 140)


# ---------------------------------------------------------------- stage
def _vgrad(size, top, bottom, y0, y1):
    """A vertical gradient block, returned as an RGB image of the full frame size."""
    w, h = size
    y0, y1 = int(round(y0)), int(round(y1))     # a ground row can be a measured float
    img = Image.new("RGB", (w, h), top)
    d = ImageDraw.Draw(img)
    span = max(1, y1 - y0)
    for y in range(max(0, y0), min(h, y1)):
        u = (y - y0) / span
        col = tuple(int(round(lerp(top[i], bottom[i], u))) for i in range(3))
        d.line([(0, y), (w, y)], fill=col)
    return img


def stage(panels, sky, floor, lamps=(), haze=None, bg=(10, 10, 13)):
    """Build the locked-off base image.

    panels: list of dicts with y0, y1, ground_y.
    sky:    (top_rgb, bottom_rgb) behind the panels.
    floor:  (top_rgb, bottom_rgb) below each ground line.
    lamps:  list of dicts (x, y, ground_y, spread, pool_rx, pool_ry, strength) drawn as
            soft cones and pools, exactly the light the studio stage uses.
    haze:   optional (y0, y1, rgb, alpha) band for a horizon glow.
    """
    base = _vgrad((W, H), sky[0], sky[1], 0, H)
    d = ImageDraw.Draw(base)
    for pan in panels:
        fy0, fy1 = int(round(pan["ground_y"])), int(round(pan["y1"]))
        fl = _vgrad((W, H), floor[0], floor[1], fy0, fy1)
        base.paste(fl.crop((0, fy0, W, fy1)), (0, fy0))
        d = ImageDraw.Draw(base)
        d.line([(0, fy0), (W, fy0)], fill=pan.get("edge", (96, 84, 66)), width=3)
        d.line([(0, fy0 + 3), (W, fy0 + 3)], fill=pan.get("edge2", (46, 40, 32)), width=2)
    if haze:
        y0, y1, col, alpha = haze
        y0, y1 = int(round(y0)), int(round(y1))
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rectangle([0, y0, W, y1], fill=col + (alpha,))
        lay = lay.filter(ImageFilter.GaussianBlur(26))
        base = Image.alpha_composite(base.convert("RGBA"), lay).convert("RGB")
    if lamps:
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        for lp in lamps:
            lx, gy = lp["x"], lp["ground_y"]
            st = lp.get("strength", 1.0)
            rx, ry = lp.get("pool_rx", 250), lp.get("pool_ry", 48)
            col = lp.get("colour", (150, 122, 82))
            gd.ellipse([lx - rx, gy - ry * 0.4, lx + rx, gy + ry], fill=col + (int(80 * st),))
            gd.ellipse([lx - rx * 0.55, gy - ry * 0.2, lx + rx * 0.55, gy + ry * 0.55],
                       fill=tuple(min(255, int(v * 1.35)) for v in col) + (int(70 * st),))
        glow = glow.filter(ImageFilter.GaussianBlur(30))
        base = Image.alpha_composite(base.convert("RGBA"), glow).convert("RGB")
        cone = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for lp in lamps:
            lx, ly, gy = lp["x"], lp["y"], lp["ground_y"]
            spread = lp.get("spread", 260)
            st = lp.get("strength", 1.0)
            col = lp.get("colour", (196, 164, 118))
            single = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            sd = ImageDraw.Draw(single)
            bot_y = min(H - 1, int(gy + 30))
            sd.polygon([(lx - 16, ly), (lx + 16, ly), (lx + spread, bot_y), (lx - spread, bot_y)],
                       fill=col + (int(96 * st),))
            single = single.filter(ImageFilter.GaussianBlur(22))
            arr = np.array(single, dtype=np.float32)
            ys = np.arange(H, dtype=np.float32)[:, None]
            span = max(1.0, float(bot_y - ly))
            vg = np.clip(1.0 - 0.70 * ((ys - ly) / span), 0.18, 1.0)
            vg[ys < ly] = 0.0
            vg[ys > bot_y + 20] = 0.0
            arr[:, :, 3] *= vg
            cone = Image.alpha_composite(cone, Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)))
        base = Image.alpha_composite(base.convert("RGBA"), cone).convert("RGB")
        d = ImageDraw.Draw(base)
        for lp in lamps:
            lx, ly = lp["x"], lp["y"]
            if lp.get("bulb", True):
                d.ellipse([lx - 13, ly - 8, lx + 13, ly + 8], fill=lp.get("bulb_colour", (252, 236, 196)))
                d.polygon([(lx - 10, ly - 13), (lx + 10, ly - 13), (lx + 21, ly), (lx - 21, ly)],
                          fill=(28, 26, 24), outline=(92, 84, 74))
    return base


def seam(c, y0, y1, col=(7, 7, 9), edge=(64, 56, 46)):
    c.rect(0, y0, W, y1 - y0, fill=col, outline=None, r=0)
    c.line([(0, y0), (W, y0)], w=3, color=edge, jitter=0)
    c.line([(0, y1), (W, y1)], w=3, color=edge, jitter=0)


def alpha_rect(c, x, y, w, h, col, alpha):
    """A translucent band drawn straight onto the frame, outside the label log."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).rectangle([x, y, x + w, y + h], fill=tuple(col) + (int(alpha),))
    c.img.paste(Image.alpha_composite(c.img.convert("RGBA"), lay).convert("RGB"), (0, 0))
    c.d = ImageDraw.Draw(c.img)


def alpha_blob(c, x, y, r, col, alpha):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse([x - r, y - r, x + r, y + r], fill=tuple(col) + (int(alpha),))
    c.img.paste(Image.alpha_composite(c.img.convert("RGBA"), lay).convert("RGB"), (0, 0))
    c.d = ImageDraw.Draw(c.img)



# ---------------------------------------------------------------- solid body
# Measured gap, 11 Dec: the sources' figures are solid - a vertical line through a body is bright
# for 0.24-0.27 of the frame height, ours for 0.05-0.07, because a constant-radius capsule stack is
# still a stack of thin tubes however thick it is. These primitives draw a filled, tapered mass.
_SHADOW = None


def _shadow_sprite():
    """One blurred contact shadow, built once and pasted per figure: a per-frame blur costs 6 s a film."""
    global _SHADOW
    if _SHADOW is None:
        w, h = 260, 44
        lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(lay).ellipse([4, 8, w - 4, h - 8], fill=(6, 6, 8, 120))
        _SHADOW = lay.filter(ImageFilter.GaussianBlur(7))
    return _SHADOW


def _taper(c, a, b, ra, rb, fill, ink, ow=3.0, light=(-0.25, -0.95), hi=None):
    """A limb drawn as a filled, tapered mass: an ink outline, the body tone, a lit strip."""
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    def quad(ra_, rb_, off=0.0):
        return [(ax + nx * ra_ + off, ay + ny * ra_ + off), (bx + nx * rb_ + off, by + ny * rb_ + off),
                (bx - nx * rb_ + off, by - ny * rb_ + off), (ax - nx * ra_ + off, ay - ny * ra_ + off)]
    c.poly(quad(ra + ow, rb + ow), fill=ink)
    c.circle(ax, ay, ra + ow, fill=ink, outline=None, width=0)
    c.circle(bx, by, rb + ow, fill=ink, outline=None, width=0)
    c.poly(quad(ra, rb), fill=fill)
    c.circle(ax, ay, ra, fill=fill, outline=None, width=0)
    c.circle(bx, by, rb, fill=fill, outline=None, width=0)
    if hi:
        sx, sy = light[0] * ra * 0.45, light[1] * ra * 0.45
        c.poly([(x + sx, y + sy) for x, y in quad(ra * 0.45, rb * 0.45)], fill=hi)
        c.circle(ax + sx, ay + sy, ra * 0.45, fill=hi, outline=None, width=0)


def _limb_ink(c, a, b, ra, rb, ink, ow=3.0):
    ax, ay = a; bx, by = b
    dx, dy = bx - ax, by - ay
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    q = [(ax + nx * (ra + ow), ay + ny * (ra + ow)), (bx + nx * (rb + ow), by + ny * (rb + ow)),
         (bx - nx * (rb + ow), by - ny * (rb + ow)), (ax - nx * (ra + ow), ay - ny * (ra + ow))]
    c.poly(q, fill=ink)
    c.circle(ax, ay, ra + ow, fill=ink, outline=None, width=0)
    c.circle(bx, by, rb + ow, fill=ink, outline=None, width=0)


def _limb_fill(c, a, b, ra, rb, fill):
    ax, ay = a; bx, by = b
    dx, dy = bx - ax, by - ay
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    q = [(ax + nx * ra, ay + ny * ra), (bx + nx * rb, by + ny * rb),
         (bx - nx * rb, by - ny * rb), (ax - nx * ra, ay - ny * ra)]
    c.poly(q, fill=fill)
    c.circle(ax, ay, ra, fill=fill, outline=None, width=0)
    c.circle(bx, by, rb, fill=fill, outline=None, width=0)


def _torso_ink(c, hip, shoulder, rx_h, rx_s, ink, ow=3.0):
    ax, ay = hip; bx, by = shoulder
    dx, dy = bx - ax, by - ay
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    c.poly([(ax + nx * (rx_h + ow), ay + ny * (rx_h + ow)), (bx + nx * (rx_s + ow), by + ny * (rx_s + ow)),
            (bx - nx * (rx_s + ow), by - ny * (rx_s + ow)), (ax - nx * (rx_h + ow), ay - ny * (rx_h + ow))], fill=ink)
    c.circle(ax, ay, rx_h + ow, fill=ink, outline=None, width=0)
    c.circle(bx, by, rx_s + ow, fill=ink, outline=None, width=0)


def _torso_fill(c, hip, shoulder, rx_h, rx_s, fill):
    ax, ay = hip; bx, by = shoulder
    dx, dy = bx - ax, by - ay
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    c.poly([(ax + nx * rx_h, ay + ny * rx_h), (bx + nx * rx_s, by + ny * rx_s),
            (bx - nx * rx_s, by - ny * rx_s), (ax - nx * rx_h, ay - ny * rx_h)], fill=fill)
    c.circle(ax, ay, rx_h, fill=fill, outline=None, width=0)
    c.circle(bx, by, rx_s, fill=fill, outline=None, width=0)


_SCRIM = {}


def _scrim_sprite(hpx):
    """A soft dark plate that sits behind one figure: the ground is darkest right where a body is,
    which is what makes the sources' white bodies read at a glance. Cached per figure height."""
    key = int(hpx)
    if key not in _SCRIM:
        w, hh = max(40, int(hpx * 0.86)), max(60, int(hpx * 1.18))
        lay = Image.new("RGBA", (w, hh), (0, 0, 0, 0))
        ImageDraw.Draw(lay).ellipse([w * 0.05, hh * 0.02, w * 0.95, hh * 0.98],
                                    fill=(5, 6, 8, 104))
        _SCRIM[key] = lay.filter(ImageFilter.GaussianBlur(max(6, int(hpx * 0.07))))
    return _SCRIM[key]


def scrim_behind(c, cx, cy, hpx):
    """Composite the dark plate behind a figure, in its own box: a full-frame composite costs 8 ms
    a figure and a film has 1500 frames."""
    sp = _scrim_sprite(hpx)
    x0 = int(cx - sp.width / 2.0)
    y0 = int(cy - sp.height / 2.0)
    x1, y1 = x0 + sp.width, y0 + sp.height
    x0c, y0c = max(0, x0), max(0, y0)
    x1c, y1c = min(c.img.width, x1), min(c.img.height, y1)
    if x1c <= x0c or y1c <= y0c:
        return
    box = c.img.crop((x0c, y0c, x1c, y1c)).convert("RGBA")
    part = sp.crop((x0c - x0, y0c - y0, x1c - x0, y1c - y0))
    c.img.paste(Image.alpha_composite(box, part).convert("RGB"), (x0c, y0c))
    c.d = ImageDraw.Draw(c.img)


def _arm_bow(root, hand, centre_x, bend=0.10):
    """The elbow of a nearly straight arm, bowed a little away from the body.

    A hanging arm is almost a straight line from the shoulder to the bar; the 2-bone IK's
    law-of-cosines solution puts the elbow wherever the two lengths meet, which on a hang reads
    as a right angle. A small bow outward is what the source frames show.
    """
    dx, dy = hand[0] - root[0], hand[1] - root[1]
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    if nx * (root[0] - centre_x) < 0:
        nx, ny = -nx, -ny
    return (0.5 * (root[0] + hand[0]) + nx * bend * L,
            0.5 * (root[1] + hand[1]) + ny * bend * L)


def _ellipse_pts(cx, cy, rx, ry, n=28):
    return [(cx + rx * math.cos(2.0 * math.pi * i / n), cy + ry * math.sin(2.0 * math.pi * i / n))
            for i in range(n)]


def solid_figure(c, hip, shoulder, head, handF, handB, elbowF, elbowB, footF, footB,
                 kneeF, kneeB, h, body, ink, head_fill, light=(-0.25, -0.95), scrim=False,
                 view="three-quarter"):
    """The body as ONE filled mass.

    Drawn in three passes - every shape's ink, then every shape's fill, then the light - so the only
    dark line on the figure is its outer edge. A per-segment ink pass left internal outlines across
    the body, and the bright-run measure read those lines as gaps: the figure looked solid and still
    measured 0.10. A silhouette has one outline, not fourteen.
    """
    tone_hi = tuple(min(255, int(v * 1.03) + 5) for v in body)
    if scrim:
        scrim_behind(c, (hip[0] + head[0]) / 2.0,
                     (head[1] + max(footF[1], footB[1])) / 2.0, h)
    tone_back = tuple(int(v * 0.88) for v in body)
    tone_arm = tuple(int(v * 0.95) for v in body)
    # Proportions measured off the source frames, not chosen: a limb reads 0.030-0.038 of the
    # figure height across at the same figure height (ref/MBghiGJ6Gso-frame.png, 12 px limb on a
    # 400 px body), the torso 0.115 at the hip and 0.150 at the shoulder. The earlier 0.070/0.056
    # radii were 2.3x the source's width and read as fat bodies; the bright-run floor is vertical
    # continuity and does not need that width.
    behind = str(view).lower() == "behind"
    # the arms hang off the OUTER edge of the shoulder girdle on a back view. From the centre they
    # cross over the head and the figure reads as a column with two handles.
    rootF = (shoulder[0] + 0.105 * h, shoulder[1] + 0.014 * h) if behind else shoulder
    rootB = (shoulder[0] - 0.105 * h, shoulder[1] + 0.014 * h) if behind else shoulder
    legs = ((hip, kneeB, 0.032 * h, 0.026 * h), (kneeB, footB, 0.026 * h, 0.019 * h),
            (hip, kneeF, 0.032 * h, 0.026 * h), (kneeF, footF, 0.026 * h, 0.019 * h))
    arms = ((rootB, elbowB, 0.026 * h, 0.021 * h), (elbowB, handB, 0.020 * h, 0.015 * h),
            (rootF, elbowF, 0.026 * h, 0.021 * h), (elbowF, handF, 0.020 * h, 0.015 * h))
    rx_h, rx_s = 0.058 * h, 0.075 * h
    neck = (lerp(shoulder[0], head[0], 0.55), lerp(shoulder[1], head[1], 0.55))
    head_r = h / 9.8
    ph = c.cam.p(*head)
    R = c.cam.l(head_r)
    ow = max(2.0, c.cam.l(3.4))
    # pass 1: one outline around the mass - legs, torso, neck, head
    for a, b, ra, rb in legs:
        _limb_ink(c, a, b, ra, rb, ink, 3.2)
    _torso_ink(c, hip, shoulder, rx_h, rx_s, ink, 3.2)
    if behind:
        # the girdle is what makes a back read as a back: shoulders wider than the hips, carrying
        # the arms at their outer edge. Measured 0.21-0.28 of figure height on the source frames.
        girdle = _ellipse_pts(shoulder[0], shoulder[1] - 0.012 * h, 0.132 * h, 0.056 * h)
        c.poly(girdle, fill=ink)
    _limb_ink(c, shoulder, neck, 0.056 * h, 0.050 * h, ink, 3.0)
    c.d.ellipse([ph[0] - R - ow, ph[1] - R - ow, ph[0] + R + ow, ph[1] + R + ow], fill=ink)
    # pass 2: the mass's fills, far leg a shade darker, no internal ink
    for a, b, ra, rb in legs[:2]:
        _limb_fill(c, a, b, ra, rb, tone_back)
    for a, b, ra, rb in legs[2:]:
        _limb_fill(c, a, b, ra, rb, body)
    _torso_fill(c, hip, shoulder, rx_h, rx_s, body)
    if behind:
        c.poly(_ellipse_pts(shoulder[0], shoulder[1] - 0.012 * h, 0.132 * h, 0.056 * h), fill=body)
    _limb_fill(c, shoulder, neck, 0.056 * h, 0.050 * h, body)
    c.d.ellipse([ph[0] - R, ph[1] - R, ph[0] + R, ph[1] + R], fill=head_fill)
    # pass 3: arms keep their own edge so a limb still reads as a limb against the mass
    for a, b, ra, rb in arms[:2]:
        _limb_ink(c, a, b, ra, rb, ink, 2.6)
        _limb_fill(c, a, b, ra, rb, tone_back)
    for a, b, ra, rb in arms[2:]:
        _limb_ink(c, a, b, ra, rb, ink, 2.6)
        _limb_fill(c, a, b, ra, rb, tone_arm)
    # pass 3: one lit strip down the near side, and the head's highlight
    sx, sy = light[0] * rx_s * 0.40, light[1] * rx_s * 0.40
    off = 0.0 if behind else -8.0          # a back view has no near side to light from
    c.poly([(hip[0] + sx + off, hip[1] + sy), (shoulder[0] + sx + off, shoulder[1] + sy),
            (shoulder[0] + sx + rx_s * 0.20 + off, shoulder[1] + sy),
            (hip[0] + sx + rx_h * 0.20 + off, hip[1] + sy)], fill=tone_hi)
    c.d.ellipse([ph[0] - R * 0.62 - R * 0.12 + (0.0 if behind else 0.0), ph[1] - R * 0.74,
                 ph[0] + R * 0.12, ph[1] - R * 0.22], fill=tone_hi)


# ---------------------------------------------------------------- cast
# The measured gap on 11 Dec: the sources draw SOLID, heavy figures - a vertical line through a
# source body is bright for 0.24-0.27 of the frame height, while a line through one of ours was
# bright for only 0.05-0.07, because our limbs are thin capsules. BULK is the multiplier on every
# limb radius; 1.7 is the first setting that closes most of that ratio without the outline eating
# the gaps between limbs. A film may pass bulk= to go heavier or lighter, but the default is what
# a future film inherits.
BULK = 1.35


def stick(c, hip, footF, footB, handF, handB, h=360.0, facing=1, ground_y=None,
          actor_id=None, mode="stand", lean=0.0, head_tilt=0.0, ink=INK,
          body=BONE, head_fill=(238, 234, 226), pin=None, arm_light=(-0.25, -0.95),
          bulk=BULK, shadow=False, solid=False, scrim=False, view="three-quarter"):
    """A faceless rounded stickman, 4.5 heads tall, dark outline, capsule limbs.

    Joints in, joints out: the caller owns the choreography, the IK owns the knees and
    elbows, and the joint values are logged so motion_qa can measure what was drawn.
    """
    if shadow and ground_y is not None:
        c.shadow_oval(hip[0], ground_y + 6.0, rx=0.30 * h, ry=0.030 * h, alpha=64)
    thigh, shin = 0.235 * h, 0.225 * h
    upper, fore = 0.185 * h, 0.175 * h
    head_r = h / 9.0
    torso_l = 0.300 * h
    shoulder = (hip[0] + torso_l * math.sin(lean), hip[1] - torso_l * math.cos(lean))
    ha = lean + head_tilt
    head = (shoulder[0] + head_r * 1.02 * math.sin(ha), shoulder[1] - head_r * 1.02 * math.cos(ha))

    kneeB, endFB = S.solve_knee_ik(hip, footB, thigh, shin, facing=facing, ground_y=ground_y)
    kneeF, endFF = S.solve_knee_ik(hip, footF, thigh, shin, facing=facing, ground_y=ground_y)
    _behind = str(view).lower() == "behind"
    _rootB = (shoulder[0] - 0.105 * h, shoulder[1] + 0.014 * h) if _behind else shoulder
    _rootF = (shoulder[0] + 0.105 * h, shoulder[1] + 0.014 * h) if _behind else shoulder
    if _behind:
        elB = _arm_bow(_rootB, handB, shoulder[0])
        elF = _arm_bow(_rootF, handF, shoulder[0])
        endHB, endHF = handB, handF
    else:
        elB, endHB = S.solve_elbow_ik(_rootB, handB, upper, fore, facing=facing)
        elF, endHF = S.solve_elbow_ik(_rootF, handF, upper, fore, facing=facing)

    if solid:
        if shadow and ground_y is not None:
            sp = _shadow_sprite()
            pc = c.cam.p(hip[0], ground_y + 4.0)
            w = int(sp.width * c.cam.z * (h / 420.0))
            hgt = int(sp.height * c.cam.z * (h / 420.0))
            if w > 2 and hgt > 2:
                c.img.paste(sp.resize((w, hgt), Image.LANCZOS), (int(pc[0] - w / 2), int(pc[1] - hgt / 2)), sp.resize((w, hgt), Image.LANCZOS))
                c.d = ImageDraw.Draw(c.img)
        solid_figure(c, hip, shoulder, head, endHF, endHB, elF, elB, endFF, endFB,
                     kneeF, kneeB, h, body, ink, head_fill, light=arm_light, scrim=scrim, view=view)
        if actor_id and ground_y is not None and hasattr(c, "log_kinematics"):
            c.log_kinematics(actor_id, {
                "ground_y": ground_y, "mode": mode, "max_leg": thigh + shin,
                "hip": [round(hip[0], 1), round(hip[1], 1)],
                "shoulder": [round(shoulder[0], 1), round(shoulder[1], 1)],
                "head": [round(head[0], 1), round(head[1], 1)],
                "kneeF": [round(kneeF[0], 1), round(kneeF[1], 1)],
                "kneeB": [round(kneeB[0], 1), round(kneeB[1], 1)],
                "footF": [round(endFF[0], 1), round(endFF[1], 1)],
                "footB": [round(endFB[0], 1), round(endFB[1], 1)],
                "handF": [round(endHF[0], 1), round(endHF[1], 1)],
                "handB": [round(endHB[0], 1), round(endHB[1], 1)],
                "contact_pin": [round(pin[0], 1), round(pin[1], 1)] if pin else None,
            })
        return dict(hip=hip, shoulder=shoulder, head=head, handF=endHF, handB=endHB,
                    footF=endFF, footB=endFB, kneeF=kneeF, kneeB=kneeB)

    r_t, r_th, r_sh, r_up, r_fo = (0.052 * h * bulk, 0.038 * h * bulk, 0.031 * h * bulk,
                                   0.029 * h * bulk, 0.026 * h * bulk)
    _back_tone = "front" if _behind else "back"   # a back view has no near side to shade apart
    for seg_a, seg_b, rr in ((hip, kneeB, r_th), (kneeB, endFB, r_sh)):
        c.capsule(seg_a, seg_b, rr, tone=_back_tone, outline_w=3.0, light=arm_light)
    for seg_a, seg_b, rr in ((shoulder, elB, r_up), (elB, endHB, r_fo)):
        c.capsule(seg_a, seg_b, rr, tone=_back_tone, outline_w=3.0, light=arm_light)
    c.shoe(endFB, facing=facing, radius=0.030 * h, length=0.072 * h, tone=_back_tone)

    c.capsule(hip, shoulder, r_t, tone="front", outline_w=3.2, light=arm_light)
    neck = (lerp(shoulder[0], head[0], 0.5), lerp(shoulder[1], head[1], 0.5))
    c.capsule(shoulder, neck, r_fo * 0.95, tone="front", outline_w=3.0, light=arm_light)

    ph = c.cam.p(*head)
    R = c.cam.l(head_r)
    ow = max(2.0, c.cam.l(3.6))
    c.d.ellipse([ph[0] - R - ow, ph[1] - R - ow, ph[0] + R + ow, ph[1] + R + ow], fill=ink)
    c.d.ellipse([ph[0] - R, ph[1] - R, ph[0] + R, ph[1] + R], fill=head_fill)
    c.d.ellipse([ph[0] - R * 0.62 - R * 0.16 * facing, ph[1] - R * 0.70,
                 ph[0] - R * 0.16 * facing + R * 0.30, ph[1] - R * 0.70 + R * 0.46],
                fill=tuple(min(255, int(v * 1.03) + 8) for v in head_fill))

    for seg_a, seg_b, rr in ((hip, kneeF, r_th), (kneeF, endFF, r_sh)):
        c.capsule(seg_a, seg_b, rr, tone="front", outline_w=3.0, light=arm_light)
    c.shoe(endFF, facing=facing, radius=0.031 * h, length=0.074 * h, tone="front")
    for seg_a, seg_b, rr in ((shoulder, elF, r_up), (elF, endHF, r_fo)):
        c.capsule(seg_a, seg_b, rr, tone="front", outline_w=3.0, light=arm_light)
    if pin is not None:
        c.line([endHF, pin], w=5, color=ink, jitter=0.0, cap=True)
    c.capsule(endHF, endHF, r_fo * 1.2, tone="front", outline_w=3.0, light=arm_light)

    if actor_id and ground_y is not None and hasattr(c, "log_kinematics"):
        c.log_kinematics(actor_id, {
            "ground_y": ground_y,
            "mode": mode,
            "max_leg": thigh + shin,
            "hip": [round(hip[0], 1), round(hip[1], 1)],
            "shoulder": [round(shoulder[0], 1), round(shoulder[1], 1)],
            "head": [round(head[0], 1), round(head[1], 1)],
            "kneeF": [round(kneeF[0], 1), round(kneeF[1], 1)],
            "kneeB": [round(kneeB[0], 1), round(kneeB[1], 1)],
            "footF": [round(endFF[0], 1), round(endFF[1], 1)],
            "footB": [round(endFB[0], 1), round(endFB[1], 1)],
            "handF": [round(endHF[0], 1), round(endHF[1], 1)],
            "handB": [round(endHB[0], 1), round(endHB[1], 1)],
            "contact_pin": [round(pin[0], 1), round(pin[1], 1)] if pin else None,
        })
    return dict(hip=hip, shoulder=shoulder, head=head, handF=endHF, handB=endHB,
                footF=endFF, footB=endFB, kneeF=kneeF, kneeB=kneeB)


def gait(phase, stride=140.0, lift=34.0):
    """Foot pair for a walk cycle at 0..1 phase, feet relative to the hip x."""
    p = phase % 1.0
    half = stride * 0.5
    if p < 0.5:
        u = p / 0.5
        fF = (lerp(half, -half, u), 0.0)
        fB = (lerp(-half, half, smooth(u)), -lift * math.sin(math.pi * u))
    else:
        u = (p - 0.5) / 0.5
        fB = (lerp(half, -half, u), 0.0)
        fF = (lerp(-half, half, smooth(u)), -lift * math.sin(math.pi * u))
    return fF, fB


# ---------------------------------------------------------------- carriers
def motes(c, t, x0, x1, y0, y1, n=24, seed="m", col=(198, 178, 140), drift=26.0, fall=16.0):
    for k in range(n):
        bx = x0 + S.h01("mx", seed, k) * (x1 - x0)
        by = y0 + S.h01("my", seed, k) * (y1 - y0)
        x = bx + drift * math.sin(t * (0.5 + 0.4 * S.h01("mf", seed, k)) + k)
        y = by - ((t * fall + k * 27.0) % max(20.0, (y1 - y0)))
        if y < y0:
            y += (y1 - y0)
        c.circle(x, y, 1.8 + 1.6 * S.h01("mr", seed, k), fill=col, outline=None)


def rain(c, t, x0, x1, y0, y1, n=90, speed=1450.0, slant=0.22, col=(176, 196, 214), seed="r"):
    for k in range(n):
        sx = x0 + S.h01("rx", seed, k) * (x1 - x0)
        ph = (t * speed * (0.85 + 0.3 * S.h01("rv", seed, k)) + S.h01("ro", seed, k) * 900.0) % (y1 - y0 + 120.0)
        y = y0 - 60.0 + ph
        x = sx + slant * ph * 0.16
        ln = 34.0 + 30.0 * S.h01("rl", seed, k)
        c.line([(x, y), (x - slant * ln, y - ln)], w=3 + 2.0 * S.h01("rw", seed, k), color=col, jitter=0)
        if k % 5 == 0:
            px, py = x + 6.0, y + 30.0
            u = ((t * 2.4 + S.h01("rp", seed, k)) % 1.0)
            c.circle(px + 26.0 * u, py + 12.0 * u, 3.0 * (1.0 - 0.6 * u), fill=col, outline=None)


def snow(c, t, x0, x1, y0, y1, n=70, col=(236, 240, 246), seed="s"):
    for k in range(n):
        bx = x0 + S.h01("sx", seed, k) * (x1 - x0)
        sp = 150.0 + 130.0 * S.h01("sv", seed, k)
        y = y0 + ((t * sp + S.h01("so", seed, k) * 1200.0) % (y1 - y0))
        x = bx + 34.0 * math.sin(t * (0.7 + 0.6 * S.h01("sf", seed, k)) + k * 1.7)
        c.circle(x, y, 4.0 + 5.0 * S.h01("sr", seed, k), fill=col, outline=None)


def dust_puff(c, t, x, y, n=6, spread=70.0, col=(168, 150, 124), seed="d", period=1.2):
    for k in range(n):
        u = ((t / period + k / n + S.h01("do", seed, k)) % 1.0)
        px = x + (S.h01("dx", seed, k) - 0.5) * spread * u
        py = y - 30.0 * u - 8.0 * math.sin(math.pi * u)
        c.circle(px, py, (9.0 + 7.0 * S.h01("dr", seed, k)) * (1.0 - 0.5 * u), fill=col, outline=None)


def bubbles(c, t, x0, x1, ysurf, ybottom, n=26, col=(210, 232, 244), seed="b", rise=110.0):
    for k in range(n):
        bx = x0 + S.h01("bx", seed, k) * (x1 - x0)
        span = max(30.0, ybottom - ysurf)
        ph = (t * rise * (0.7 + 0.7 * S.h01("bv", seed, k)) + S.h01("bo", seed, k) * span) % span
        y = ybottom - ph
        if y < ysurf + 4:
            continue
        x = bx + 12.0 * math.sin(t * (1.3 + S.h01("bf", seed, k)) + k)
        r = 2.4 + 3.6 * S.h01("br", seed, k)
        c.circle(x, y, r, fill=None, outline=col, width=2)


def ripple(c, t, ysurf, x0, x1, col=(226, 240, 250), amp=3.0, seed="w"):
    pts = []
    for i in range(0, 25):
        u = i / 24.0
        x = lerp(x0, x1, u)
        y = ysurf + amp * math.sin(6.0 * math.pi * u + t * 3.4) + 1.6 * math.sin(11.0 * math.pi * u - t * 2.1)
        pts.append((x, y))
    c.line(pts, w=3, color=col, jitter=0.4, seed=seed)


def water(c, ysurf, ybottom, x0=0, x1=W, col=WATER, alpha=104, deep=1.0):
    alpha_rect(c, x0, int(ysurf), x1 - x0, int(ybottom - ysurf), col, alpha * deep)


# ---------------------------------------------------------------- props
def wheel(c, cx, cy, r, rot_deg, spokes=6, rim=(118, 84, 48), wood=(176, 132, 82), ink=INK):
    """A wooden roller with asymmetric marks, so a turn is visible at any angle."""
    c.circle(cx, cy, r, fill=wood, outline=ink, width=4)
    c.circle(cx, cy, r * 0.72, fill=None, outline=rim, width=3)
    a0 = math.radians(rot_deg)
    for s in range(spokes):
        a = a0 + 2.0 * math.pi * s / spokes
        c.line([(cx + math.cos(a) * r * 0.16, cy + math.sin(a) * r * 0.16),
                (cx + math.cos(a) * r * 0.70, cy + math.sin(a) * r * 0.70)], w=3, color=rim, jitter=0)
    for k in range(3):
        a = a0 + 2.0 * math.pi * k / 3.0 + 0.5
        c.circle(cx + math.cos(a) * r * 0.52, cy + math.sin(a) * r * 0.52, max(2.0, r * 0.10), fill=rim, outline=None)
    c.line([(cx + math.cos(a0) * r * 0.20, cy + math.sin(a0) * r * 0.20),
            (cx + math.cos(a0) * r * 0.92, cy + math.sin(a0) * r * 0.92)], w=4, color=(72, 48, 26), jitter=0)


def cart(c, cx, ground_y, w=330.0, h=118.0, coins=1.0, tilt=0.0, wood=(150, 108, 64), gold=(228, 176, 52)):
    """A plank cart with a gold load; coins are a heap of circles that never sits still."""
    top = ground_y - h
    c.rect(cx - w / 2, top, w, h * 0.62, fill=wood, outline=INK, width=5, r=8)
    for i in range(4):
        x = cx - w / 2 + 18 + i * (w - 36) / 4
        c.line([(x, top + 6), (x, top + h * 0.62 - 6)], w=3, color=(96, 66, 36), jitter=0)
    c.rect(cx - w / 2 + 8, top + h * 0.62 - 10, w - 16, 14, fill=(112, 76, 42), outline=INK, width=4, r=4)
    if coins > 0.01:
        n = int(26 * clamp(coins))
        for k in range(n):
            gx = cx - w * 0.36 + (k % 7) * (w * 0.12) + 4.0 * math.sin(k * 2.1)
            gy = top - 6 - (k // 7) * 13 - 6.0 * S.h01("gy", k)
            c.circle(gx, gy, 11.0, fill=gold, outline=(150, 104, 24), width=2)


def rope(c, a, b, sag=26.0, w=5, col=(206, 188, 152)):
    pts = []
    for i in range(11):
        u = i / 10.0
        x = lerp(a[0], b[0], u)
        y = lerp(a[1], b[1], u) + sag * math.sin(math.pi * u)
        pts.append((x, y))
    c.line(pts, w=w, color=col, jitter=0.8, seed=("rope", int(a[0]), int(b[0])))


def bulb(c, x, y, u=1.0, col=(250, 220, 96)):
    if u <= 0.01:
        return
    r = 20.0 * u
    for k in range(8):
        a = 2.0 * math.pi * k / 8.0
        c.line([(x + math.cos(a) * r * 1.5, y + math.sin(a) * r * 1.5),
                (x + math.cos(a) * r * 2.1, y + math.sin(a) * r * 2.1)], w=3, color=col, jitter=0)
    c.circle(x, y, r, fill=col, outline=INK, width=3)
    c.rect(x - r * 0.5, y + r * 0.9, r, r * 0.7, fill=(150, 150, 150), outline=INK, width=3, r=3)


def exit_door(c, x, ground_y, h=250.0, w=150.0, open_u=0.0, lit=0.0, sign=True):
    top = ground_y - h
    c.rect(x - w / 2, top, w, h, fill=(96, 104, 112), outline=INK, width=5, r=6)
    leaf = (w - 16) * (1.0 - clamp(open_u))
    if lit > 0.02:
        alpha_rect(c, x - w / 2 + 6, top + 8, w - 12, h - 12, (250, 216, 140), 70 + 130 * clamp(lit))
    if leaf > 6:
        c.rect(x - w / 2 + 8, top + 8, leaf, h - 16, fill=(70, 78, 86), outline=INK, width=4, r=4)
        c.circle(x - w / 2 + 8 + leaf * 0.8, top + h * 0.52, 7, fill=(226, 214, 176), outline=None)
    if sign:
        c.rect(x - 62, top - 46, 124, 34, fill=(180, 46, 38), outline=INK, width=3, r=5)
        c.text(x, top - 29, "EXIT", size=22, color=(252, 240, 232), font=S.F_LAT)


def pipe(c, x, y, burst, t, side=1, col=(96, 120, 132)):
    c.rect(x - 26, y - 22, 52, 44, fill=col, outline=INK, width=4, r=6)
    c.circle(x + side * 30, y, 14, fill=(74, 96, 108), outline=INK, width=3)
    if burst > 0.01:
        for k in range(16):
            u = (t * 1.9 + k * 0.137) % 1.0
            spread = (S.h01("px", k) - 0.5) * 2.0
            px = x + side * (30 + 300 * u * burst) + 60 * spread * u
            py = y + 40 * spread * u + 320 * u * u * burst
            c.circle(px, py, (5.0 + 4.0 * S.h01("pr", k)) * (1.0 - 0.35 * u),
                     fill=(196, 220, 232), outline=None)


def table(c, cx, ground_y, w=220.0, h=150.0):
    top = ground_y - h
    c.rect(cx - w / 2, top, w, 20, fill=(150, 112, 68), outline=INK, width=4, r=4)
    for sx in (-1, 1):
        c.rect(cx + sx * (w / 2 - 26) - 8, top + 20, 16, h - 20, fill=(126, 92, 54), outline=INK, width=3, r=3)


# ---------------------------------------------------------------- HUD
def hud(c, fn, *a, **k):
    """Run a drawing function in screen space, so HUD text never inherits a camera."""
    _cam = c.cam
    c.cam = S.Cam()
    r = fn(c, *a, **k)
    c.cam = _cam
    return r


def num(c, x, y, value, size=96, color=(246, 242, 234), font=None, anchor="mm", digits_only=True):
    """A counter state as its own text item: the number alone, the unit drawn separately."""
    s = str(int(value)) if digits_only else str(value)
    c.text(x, y, s, size=size, color=color, font=font or S.F_LAT, anchor=anchor)


def label(c, x, y, s, size=34, color=(238, 234, 226), font=None, anchor="mm"):
    c.text(x, y, s, size=size, color=color, font=font or S.F_LAT, anchor=anchor)


def digits_in(s):
    return sum(ch.isdigit() for ch in s)
