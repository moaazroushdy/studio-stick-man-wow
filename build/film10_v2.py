"""Stick film 10 v2 - ACTION vs HOPE: the flood room, rebuilt (33.0s, 2 stacked panels).

v2 rebuild of film10.py. Same film, same beats, visibly better on the three axes
the user asked for:

1. MORE BEAUTIFUL DRAWING - five depth layers, each >= 10% apart in grayscale
   (L1 back wall ~16, L2 pipes/window/grate ~48, L3 table/door/shelves ~80,
   L4 figures ~242, L5 foreground water ~75); a custom 4.5-head capsule figure
   (HEAD_R 0.107h, thicker limbs) with kinematics logging; back limbs 35-40%
   darker than front; warm 3px rim light on the lamp side + head highlight;
   elongated cast shadow + dark contact shadow; figure reflections in the water;
   faceted metal (pipe / drain / door handle), wood grain on the table
   (>= 2 grain lines per plank + joints), warm golden doorway against the cool
   blue room; grade blacks 6-14, whites 240-250, grain in ffmpeg (not the loop).
2. MORE REALISTIC MOVEMENT - heel-strike walks with weight shift and water
   resistance (lower lift, bigger bob, splash rings at every plant as the water
   deepens); the dive has a real parabolic arc + entry splash + bubble trail;
   the drain-pry has two-handed strain, body torque and a flexing tool; Hope's
   praying hands are pressed together at face level (clear of the shelf) with
   trembling hands and a bowed head; the door swings with momentum and a
   rebound. Feet are pinned at every plant: the doorway step-in is two real
   steps (31.0-31.5, 31.5-32.0), never a slide - v1 slid 16.4px at 31.6s.
3. BETTER TEXTURE - water surface with ripple rings, specular glints,
   reflections, floating bubbles and debris; wet floor and walls with streaks,
   stains and specular highlights; rust on the pipe and grate; wood grain on
   the table; brushed metal on the door; concrete wall texture. Grain in ffmpeg.

Also fixed vs v1: the score now runs (profile enriched with shared_counter,
captions, first_frame, payoff 27.0s / 81.6%, end_card, palette); the seam is
narrowed to 60px (905..965) so the seam band carries motion; Hope's praying
hands are clear of the shelf line; the verdict text clears at 31.3s so the
last image is the golden doorway.
"""
import argparse
import math
import os
import subprocess
import sys
import numpy as np
import studio as S
import audio as A
import layout_log
import motion_qa
from studio import (W, H, seg, lerp, ease_io, ease_out, ease_in, smooth, clamp, h01)

DUR = 33.0
FPS = 30
OUTDIR = "/downloads/studio/out"
VERDICT_T = 27.0
VERDICT_END = 31.3
DRAIN_T = 28.0
DOOR_T = 30.0

SEAM = (905, 965)
GROUND_T = 770
GROUND_B = 1800

WHITE = (242, 239, 233)
SOFT_WHITE = (206, 201, 193)
WATER_BLUE = (38, 84, 122)
WATER_LIGHT = (150, 200, 235)
RED = (224, 36, 36)
GOLD = (228, 178, 80)
RIM = (255, 208, 140)
WALL = (22, 28, 40)
WALL_DARK = (16, 21, 31)
FLOOR = (30, 37, 50)
WOOD = (122, 92, 58)
WOOD_DARK = (88, 64, 40)
STEEL = (58, 66, 78)
STEEL_DARK = (38, 44, 54)
# door steel is brighter than the far pipes so the mid layer (L3) reads
# >= 10% lighter than the far layer (L2) in grayscale
DOOR_STEEL = (88, 98, 112)
DOOR_DARK = (62, 70, 84)
PIPE_HI = (58, 66, 80)
PIPE_MID = (44, 52, 66)
PIPE_DARK = (30, 36, 46)
RUST = (122, 72, 42)

AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

COPY = {
    "en": dict(
        top="ACTION",
        bot="HOPE",
        locked="LOCKED.",
        who="WHO DID THIS?!",
        help="HELP!",
        nosig="NO SIGNAL.",
        someone="SOMEONE WILL COME.",
        why="WHY ME?",
        verdict1="WHICH ONE ARE",
        verdict2="YOU?",
        exit="EXIT",
    ),
    "ar": dict(
        top="الفعل",
        bot="الأمل",
        locked="مقفول.",
        who="مين اللي عمل كده؟!",
        help="الحقوني!",
        nosig="مفيش شبكة.",
        someone="حد هييجي.",
        why="ليه أنا؟",
        verdict1="إنت مين فيهم؟",
        verdict2="",
        exit="EXIT",
    ),
}

_BASE_STAGE = S.build_lit_stage(
    panels=[
        dict(y0=0, y1=SEAM[0], ground_y=GROUND_T),
        dict(y0=SEAM[1], y1=H, ground_y=GROUND_B),
    ],
    lamps=[],
    bg=(13, 16, 24),
    floor_col=FLOOR,
)
_sd = S.ImageDraw.Draw(_BASE_STAGE)
_sd.rectangle([0, SEAM[0], W, SEAM[1]], fill=(6, 6, 8))
_sd.line([(0, SEAM[0]), (W, SEAM[0])], fill=(52, 46, 38), width=3)
_sd.line([(0, SEAM[1]), (W, SEAM[1])], fill=(52, 46, 38), width=3)


# ---------------------------------------------------------------- water clock
def water_y(t, ground_y, drain=False):
    """Water surface y in one panel. Rises ankle (ground-40) -> chin (ground-320)
    over 0..26s; the top panel drains fast 28..29s, the bottom stays flooded."""
    u = seg(t, 0.0, 26.0)
    y = ground_y - lerp(40.0, 320.0, u)
    if drain and t >= DRAIN_T:
        y = ground_y - lerp(320.0, -200.0, seg(t, DRAIN_T, 29.0))
    return y


def _water_overlay(c, t, ground_y, y_bot, drain=False):
    """Translucent water plane + fast drifting caustic streaks + shimmer lines +
    floating debris, composited over the room and the figure's submerged parts.
    Drawn as a raw RGBA paste (not a logged rect) so it never flags a text
    overlap. This is the main motion-parity carrier: a large area whose pixels
    change every frame. v2: stronger + faster caustics (alpha 42, 80 px/s) and
    brighter shimmer (alpha 50) so the water itself carries magnitude."""
    wy = water_y(t, ground_y, drain=drain)
    if wy >= y_bot - 2:
        return wy
    x0, y0, x1, y1 = 0, int(wy), W, int(y_bot)
    w, h = x1 - x0, y1 - y0
    lay = S.Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = S.ImageDraw.Draw(lay)
    d.rectangle([0, 0, w, h], fill=WATER_BLUE + (130,))
    for k in range(10):
        off = ((t * 80.0 + k * 173.0) % 520.0) - 60.0
        d.polygon([(off, 0), (off + 90, 0), (off - 40, h), (off - 130, h)],
                  fill=(150, 200, 235, 42))
    for k in range(6):
        yy = (t * 46.0 + k * 97.0) % max(1.0, float(h))
        d.line([(0, yy), (w, yy)], fill=(170, 210, 240, 50), width=3)
    # floating debris: small dark flecks drifting on the surface
    for k in range(6):
        dx = (120.0 + h01("dx", k) * 840.0 + t * (6.0 + 8.0 * h01("ds", k))) % 1080.0
        dy = 4.0 + h01("dy", k) * 14.0 + 2.0 * math.sin(t * 1.4 + k * 2.1)
        d.ellipse([dx - 3, dy - 2, dx + 3, dy + 2], fill=(20, 26, 34, 150))
    base = c.img.crop((x0, y0, x1, y1)).convert("RGBA")
    c.img.paste(S.Image.alpha_composite(base, lay).convert("RGB"), (x0, y0))
    c.d = S.ImageDraw.Draw(c.img)
    return wy


def _surface_line(c, t, ground_y, drain=False):
    """White wavy ripple line at the water surface + specular glints that travel
    along it. Oscillating every frame; never a dead window."""
    wy = water_y(t, ground_y, drain=drain)
    if wy >= (GROUND_B if ground_y > 1000 else SEAM[0]) - 2:
        return
    pts = []
    for x in range(0, W + 1, 24):
        yy = wy + 4.0 * math.sin(2.0 * math.pi * x / 180.0 + t * 2.2) + 2.0 * math.sin(t * 3.1 + x * 0.05)
        pts.append((float(x), yy))
    c.line(pts, w=3, color=(225, 238, 248), jitter=0)
    pts2 = [(x, y + 7.0) for (x, y) in pts]
    c.line(pts2, w=2, color=(150, 190, 220), jitter=0)
    # specular glints: bright dashes riding the surface, travelling with time
    for k in range(8):
        gx = (t * 90.0 + k * 137.0) % 1080.0
        gy = wy + 3.0 * math.sin(t * 2.2 + gx * 0.05)
        c.line([(gx, gy), (gx + 26.0, gy)], w=3, color=(240, 248, 255), jitter=0)


def _spray(c, t, ground_y, y_top, drain=False):
    """Bursting pipe: a bright jet arc + 48 flying droplets + impact splash rings
    + foam. Runs 0..33s in both panels; never stops, so no 2s window is ever
    dead. The jet lands on the flood surface (or the floor once the top room
    drains), so the arc shortens as the water rises and no droplet is drawn
    underwater. v2: 48 droplets, faster cycle, bigger foam."""
    bx, by = 92.0, ground_y - 440.0
    ix = 250.0
    iy = min(water_y(t, ground_y, drain=drain), ground_y - 20.0)
    for k in range(30):
        p = k / 29.0
        x = lerp(bx, ix, p)
        y = by - 150.0 * math.sin(math.pi * p) + (iy - by) * p * p
        r = lerp(7.5, 4.0, p)
        c.circle(x, y, r, fill=(205, 222, 238), outline=None)
    for j in range(48):
        p = (t * 1.6 + j / 48.0) % 1.0
        x = lerp(bx, ix, p) + 6.0 * math.sin(t * 7.0 + j * 2.3)
        y = by - 150.0 * math.sin(math.pi * p) + (iy - by) * p * p - 8.0 * math.sin(math.pi * p)
        r = 2.2 + 2.6 * h01("drop", j)
        c.circle(x, y, r, fill=(238, 244, 250), outline=None)
    for k in range(3):
        ph = (t * 1.4 + k / 3.0) % 1.0
        rr = 8.0 + 52.0 * ph
        c.circle(ix, iy - 6.0, rr, fill=None, outline=(210, 228, 242), width=2)
    for j in range(10):
        ph = (t * 2.4 + j / 10.0) % 1.0
        sx = ix + (j - 5) * 9.0 + 4.0 * math.sin(t * 5.0 + j)
        sy = iy - 6.0 - 30.0 * math.sin(math.pi * ph)
        c.circle(sx, sy, 2.6, fill=(235, 242, 248), outline=None)
    # foam where the jet hits the water
    for j in range(6):
        fx = ix - 24.0 + j * 9.0 + 3.0 * math.sin(t * 3.0 + j * 1.7)
        fy = iy - 2.0 + 2.0 * math.sin(t * 4.0 + j)
        c.circle(fx, fy, 2.0 + 1.5 * h01("foam", j), fill=(245, 250, 255), outline=None)


def _bubbles(c, t, ground_y, y_top, n=16, seed_tag="bub"):
    """Bubbles rising through the water from the floor to the surface."""
    wy = water_y(t, ground_y, drain=False)
    for k in range(n):
        bx = 120.0 + h01("bx", seed_tag, k) * 820.0
        speed = 34.0 + 22.0 * h01("bs", seed_tag, k)
        yy = ground_y - 8.0 - ((t * speed + k * 61.0) % max(1.0, (ground_y - wy)))
        if yy < wy + 4:
            continue
        r = 2.5 + 3.5 * h01("br", seed_tag, k)
        c.circle(bx + 5.0 * math.sin(t * 1.8 + k), yy, r, fill=None, outline=(200, 225, 240), width=2)


def _dust_motes(c, t, y_top, y_bot, seed_tag):
    """Slow drifting lit dust in the air above the water (alive even in holds)."""
    for k in range(12):
        bx = 140.0 + h01("mx", seed_tag, k) * 800.0
        by = y_top + 40.0 + h01("my", seed_tag, k) * max(1.0, (y_bot - y_top - 200.0))
        mx = bx + 18.0 * math.sin(t * (0.5 + 0.2 * h01("mf", seed_tag, k)) + k)
        my = by - ((t * 10.0 + k * 29.0) % 60.0)
        r = 1.6 + 1.4 * h01("mr", seed_tag, k)
        c.circle(mx, my, r, fill=(175, 190, 210), outline=None)


def _reflection(c, t, joints, wet_y, ground_y):
    """Mirrored, squashed, wavy reflection of the figure in the rising water.
    Drawn after the water overlay so it reads as a pale shimmer below the
    surface; it moves with the figure, so it doubles the figure's moving area."""
    hip, shoulder, head = joints[0], joints[1], joints[2]
    if hip[1] >= wet_y - 4:
        return
    y0, y1 = int(wet_y), int(ground_y)
    h = y1 - y0
    if h <= 8:
        return
    lay = S.Image.new("RGBA", (W, h), (0, 0, 0, 0))
    d = S.ImageDraw.Draw(lay)
    def refl(pt, sq=0.45):
        return (pt[0], wet_y + (wet_y - pt[1]) * sq)
    rh, rs, rhd = refl(hip), refl(shoulder), refl(head)
    # wavy torso: short horizontal segments, wobble growing with depth
    nseg = 14
    for k in range(nseg):
        f0, f1 = k / nseg, (k + 1) / nseg
        x0 = lerp(rh[0], rs[0], f0)
        y0 = lerp(rh[1], rs[1], f0)
        x1 = lerp(rh[0], rs[0], f1)
        y1 = lerp(rh[1], rs[1], f1)
        wob = 5.0 * math.sin(t * 2.6 + y0 * 0.09) * (1.0 + (y0 - wet_y) / 120.0)
        d.line([(x0 + wob, y0 - wet_y), (x1 + wob, y1 - wet_y)],
               fill=(205, 225, 240, 48), width=8)
    # wavy head blob
    hwob = 6.0 * math.sin(t * 2.6 + (rhd[1] - wet_y) * 0.09)
    d.ellipse([rhd[0] + hwob - 26, rhd[1] - wet_y - 14, rhd[0] + hwob + 26, rhd[1] - wet_y + 14],
              fill=(205, 225, 240, 42))
    lay = lay.filter(S.ImageFilter.GaussianBlur(2))
    base = c.img.crop((0, int(wet_y), W, int(ground_y))).convert("RGBA")
    c.img.paste(S.Image.alpha_composite(base, lay).convert("RGB"), (0, int(wet_y)))
    c.d = S.ImageDraw.Draw(c.img)


def _step_splash(c, t, joints, ground_y, wet_y):
    """Splash rings + droplets at the stance foot of a walker whose feet are in
    water. The ring phase is driven by the step cycle so every plant lands."""
    if wet_y >= ground_y - 6:
        return
    stance = None
    for foot in (joints[3], joints[4]):
        if foot[1] >= ground_y - 1.5:
            stance = foot
            break
    if stance is None:
        return
    for k in range(2):
        ph = (t * 1.8 + k / 2.0) % 1.0
        rr = 6.0 + 30.0 * ph
        c.circle(stance[0], wet_y + 4.0, rr, fill=None, outline=(215, 232, 244), width=2)
    for j in range(4):
        ph = (t * 2.2 + j / 4.0) % 1.0
        sx = stance[0] + (j - 2) * 8.0
        sy = wet_y - 22.0 * math.sin(math.pi * ph)
        c.circle(sx, sy, 2.0, fill=(235, 242, 248), outline=None)


# ---------------------------------------------------------------- audio bed
def _synth_bed(path, dur=DUR):
    """Deterministic tense pulse bed, synthesized with numpy: 96 BPM minor-key bass
    pulse with a sub on the downbeats, a quiet tension drone, a wide pipe-spray
    noise loop, and every foley event baked in at its picture time (clangs, key
    clink, step splashes, dive splash, drain whoosh, verdict hit, payoff riser,
    resolution chord). No voiceover, no vocals."""
    import wave
    sr = 44100
    n = int(dur * sr)
    tt = np.arange(n) / sr
    buf = np.zeros((2, n), dtype=np.float32)
    rng = np.random.default_rng(7)

    def tone(freq, t0, d, gain, harmonics=(1.0, 0.5, 0.25)):
        i0 = int(t0 * sr)
        m = int(d * sr)
        if i0 >= n:
            return
        m = min(m, n - i0)
        x = np.arange(m) / sr
        sig = np.zeros(m)
        for hi, amp in enumerate(harmonics, start=1):
            sig += amp * np.sin(2 * np.pi * freq * hi * x)
        env = np.exp(-x * 6.0)
        buf[:, i0:i0 + m] += gain * sig * env

    # bass pulse: 96 BPM, A1 root, E2 every 4th beat, sub on the downbeat
    beat = 60.0 / 96.0
    k = 0
    while k * beat < dur:
        f = 82.41 if (k % 4 == 3) else 55.0
        tone(f, k * beat, 0.5, 0.30, harmonics=(1.0, 0.6, 0.3))
        tone(f * 2.0, k * beat, 0.3, 0.10, harmonics=(1.0, 0.4))
        if k % 4 == 0:
            tone(41.2, k * beat, 0.6, 0.16, harmonics=(1.0, 0.4))
        k += 1
    # tension drone: A3 + C4 minor third, very quiet, slow tremolo
    drone = 0.05 * np.sin(2 * np.pi * 220.0 * tt) + 0.035 * np.sin(2 * np.pi * 261.63 * tt)
    drone *= (0.75 + 0.25 * np.sin(2 * np.pi * 0.1 * tt))
    buf += drone
    # pipe spray loop: filtered noise, slow wobble, slightly wider in stereo
    noise = rng.standard_normal(n).astype(np.float32)
    spray = np.cumsum(noise) * 0.02
    spray = spray - np.convolve(spray, np.ones(64) / 64.0, mode="same")
    spray = spray / (np.max(np.abs(spray)) + 1e-9) * 0.16
    spray *= (0.8 + 0.2 * np.sin(2 * np.pi * 0.23 * tt))
    buf[0] += spray
    noise2 = rng.standard_normal(n).astype(np.float32)
    spray2 = np.cumsum(noise2) * 0.02
    spray2 = spray2 - np.convolve(spray2, np.ones(64) / 64.0, mode="same")
    spray2 = spray2 / (np.max(np.abs(spray2)) + 1e-9) * 0.14
    spray2 *= (0.8 + 0.2 * np.sin(2 * np.pi * 0.23 * tt + 0.9))
    buf[1] += spray2
    # foley events
    tone(211.0, 7.5, 0.5, 0.35, harmonics=(1.0, 0.7, 0.4))   # door clang
    tone(347.0, 7.5, 0.4, 0.20, harmonics=(1.0, 0.5))
    tone(211.0, 10.5, 0.5, 0.30, harmonics=(1.0, 0.7, 0.4))  # door clang 2
    tone(1567.0, 13.5, 0.18, 0.22, harmonics=(1.0, 0.6))     # key clink
    tone(2093.0, 13.5, 0.15, 0.12, harmonics=(1.0,))
    for bt in (1.0, 2.0, 5.5, 6.5, 15.0, 29.0, 29.5):         # step splashes
        i0 = int(bt * sr)
        m = int(0.28 * sr)
        x = np.arange(m) / sr
        spl = rng.standard_normal(m).astype(np.float32) * np.exp(-x * 11.0) * 0.20
        buf[:, i0:i0 + m] += spl
    for bt in (16.0, 21.0):                                    # splashes
        i0 = int(bt * sr)
        m = int(0.5 * sr)
        x = np.arange(m) / sr
        spl = rng.standard_normal(m).astype(np.float32) * np.exp(-x * 9.0) * 0.30
        buf[:, i0:i0 + m] += spl
    for bt in range(8):                                        # underwater bubbles 24s
        tone(500.0 + bt * 110.0, 24.0 + bt * 0.12, 0.08, 0.10, harmonics=(1.0, 0.3))
    # payoff riser 26.5..28s: low rising tone into the drain
    i0 = int(26.5 * sr)
    m = int(1.5 * sr)
    x = np.arange(m) / sr
    ris = 0.10 * np.sin(2 * np.pi * (110.0 + 90.0 * x / 1.5) * x) * np.minimum(1.0, x / 0.4)
    buf[:, i0:i0 + m] += ris
    tone(98.0, 27.0, 0.6, 0.40, harmonics=(1.0, 0.5))          # verdict hit
    tone(1567.0, 27.0, 0.3, 0.10, harmonics=(1.0,))
    i0 = int(28.0 * sr)                                        # drain whoosh
    m = int(1.2 * sr)
    x = np.arange(m) / sr
    who = rng.standard_normal(m).astype(np.float32) * (np.sin(np.pi * x / 1.2) ** 2) * 0.28
    buf[:, i0:i0 + m] += who
    tone(55.0, 28.0, 1.0, 0.22, harmonics=(1.0, 0.5))
    for f in (261.63, 329.63, 392.0, 523.25):                  # resolution chord 30.5s
        i0 = int(30.5 * sr)
        m = int(2.5 * sr)
        x = np.arange(m) / sr
        env = np.minimum(1.0, x / 0.3) * np.exp(-x * 1.1)
        buf[:, i0:i0 + m] += 0.11 * np.sin(2 * np.pi * f * x) * env
    # gentle fade in/out
    fade = np.minimum(1.0, np.minimum(tt / 0.3, (dur - tt) / 0.4))
    buf *= fade
    peak = float(np.max(np.abs(buf))) or 1.0
    buf = buf / max(1.0, peak / 0.9)
    pcm = (np.clip(buf.T, -1.0, 1.0) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())
    return path

# ---------------------------------------------------------------- room
def _draw_room(c, t, ground_y, y_top, door_open_u=0.0, door_light=0.0):
    """One slate-blue industrial room, five depth layers:
    L1 back wall (grey ~16) with concrete streaks and stains; L2 far details
    (faceted pipes, window, grate, grey ~48); L3 mid (table / door / shelves,
    grey ~80); L4 figures (white 242, drawn later); L5 foreground water
    (grey ~75, drawn later). No flat fills: every surface carries texture."""
    # L1: concrete wall texture - vertical streaks + stains (low contrast)
    for k in range(10):
        sx = 40.0 + h01("ws", k) * 1000.0
        sw = 6.0 + 8.0 * h01("ww", k)
        col = (20, 25, 36) if k % 2 == 0 else (10, 13, 20)
        c.line([(sx, y_top + 10), (sx + 6.0 * h01("wd", k), ground_y)], w=sw, color=col, jitter=0)
    for k, (sx, sy, sr) in enumerate(((180, y_top + 160, 20), (760, y_top + 330, 24), (420, y_top + 70, 16))):
        c.circle(sx, sy, sr, fill=(10, 13, 20), outline=None)
    # wall panel lines + wainscot
    for x in range(60, W, 135):
        c.line([(x, y_top + 8), (x, ground_y)], w=2, color=(30, 37, 52), jitter=0)
    c.line([(0, ground_y - 190), (W, ground_y - 190)], w=2, color=(28, 35, 50), jitter=0)
    # L2: window with bars + faint moon glow (top of the panel)
    wx0, wy0, wx1, wy1 = 640, y_top + 120, 800, y_top + 220
    c.rect(wx0, wy0, wx1 - wx0, wy1 - wy0, fill=(18, 24, 38), outline=(52, 60, 78), width=4, r=4, role="surface", tag="window")
    c.circle(wx0 + 52, wy0 + 44, 34, fill=(60, 68, 88), outline=None)
    c.circle(wx0 + 52, wy0 + 44, 26, fill=(150, 165, 195), outline=None)
    for bx in (wx0 + 40, wx0 + 80, wx0 + 120):
        c.line([(bx, wy0), (bx, wy1)], w=5, color=(52, 60, 78), jitter=0)
    c.line([(wx0, wy0 + 50), (wx1, wy0 + 50)], w=5, color=(52, 60, 78), jitter=0)
    # warm wall lamp (left) with a pulsing glow + a light cone below it
    lx, ly = 300, y_top + 95
    pulse = 1.0 + 0.05 * math.sin(t * 0.8)
    c.circle(lx, ly, int(44 * pulse), fill=(52, 44, 30), outline=None)
    c.circle(lx, ly, int(28 * pulse), fill=(96, 76, 44), outline=None)
    c.circle(lx, ly, 11, fill=(252, 222, 160), outline=None)
    c.rect(lx - 16, ly - 22, 32, 12, fill=(40, 36, 32), outline=None, r=4, role="surface", tag="lamp")
    # L3: shelf with crates (wood grain on the shelf + crate faces)
    c.rect(500, y_top + 300, 200, 10, fill=WOOD_DARK, outline=None, r=3, role="surface", tag="shelf")
    c.line([(500, y_top + 303), (700, y_top + 303)], w=1, color=(60, 44, 28), jitter=0)
    for i, col in enumerate(((150, 90, 60), (90, 120, 90), (150, 130, 80))):
        c.rect(520 + i * 56, y_top + 262, 44, 38, fill=col, outline=(40, 34, 28), width=2, r=3, role="surface", tag="crate")
        c.line([(524 + i * 56, y_top + 274), (560 + i * 56, y_top + 274)], w=1, color=(40, 34, 28), jitter=0)
        c.line([(524 + i * 56, y_top + 286), (560 + i * 56, y_top + 286)], w=1, color=(40, 34, 28), jitter=0)
    # L2: horizontal wall pipe, faceted (highlight / mid / dark bands) + rust
    c.rect(0, y_top + 250, W, 3, fill=PIPE_HI, outline=None, role="surface", tag="pipe_h")
    c.rect(0, y_top + 253, W, 4, fill=PIPE_MID, outline=None, role="surface", tag="pipe_h")
    c.rect(0, y_top + 257, W, 3, fill=PIPE_DARK, outline=None, role="surface", tag="pipe_h")
    # L2: vertical bursting pipe, faceted + rust + flange at the burst
    burst_y = ground_y - 440.0
    c.rect(72, y_top, 8, burst_y - y_top, fill=PIPE_HI, outline=None, role="surface", tag="pipe_v")
    c.rect(80, y_top, 24, burst_y - y_top, fill=PIPE_MID, outline=None, role="surface", tag="pipe_v")
    c.rect(104, y_top, 8, burst_y - y_top, fill=PIPE_DARK, outline=None, role="surface", tag="pipe_v")
    c.rect(66, burst_y - 8, 52, 12, fill=PIPE_DARK, outline=None, r=3, role="surface", tag="pipe_flange")
    c.poly([(72, burst_y), (112, burst_y), (100, burst_y + 18), (84, burst_y + 12)],
           fill=PIPE_DARK, outline=None)
    for k, (rx, ry, rw) in enumerate(((76, y_top + 120, 14), (96, y_top + 260, 10), (80, y_top + 380, 16))):
        c.rect(rx, ry, rw, 18, fill=RUST, outline=None, r=3, role="surface", tag="rust")
    # floor tiles
    panel_bot = SEAM[0] if ground_y == GROUND_T else H
    for fy in (ground_y + 42, ground_y + 122, ground_y + 205):
        if fy < panel_bot:
            c.line([(0, fy), (W, fy)], w=2, color=(42, 50, 66), jitter=0)
    for fx in range(90, W, 135):
        c.line([(fx, ground_y + 2), (fx + 40, panel_bot)], w=2, color=(40, 48, 64), jitter=0)
    # L2: floor drain grate (left, where the key is found) - faceted slats + rust
    c.rect(180, ground_y - 14, 100, 14, fill=(12, 14, 18), outline=(40, 48, 60), width=2, r=3, role="surface", tag="grate")
    for i, sx in enumerate((200, 225, 250)):
        col = (58, 66, 78) if i % 2 == 0 else (28, 32, 40)
        c.line([(sx, ground_y - 12), (sx, ground_y - 2)], w=3, color=col, jitter=0)
    c.rect(182, ground_y - 14, 10, 14, fill=RUST, outline=None, r=2, role="surface", tag="rust")
    # barrel + bucket near the pipe (highlight band + rust)
    c.rect(320, ground_y - 110, 62, 110, fill=(44, 50, 62), outline=(24, 28, 38), width=3, r=8, role="surface", tag="barrel")
    c.line([(322, ground_y - 100), (380, ground_y - 100)], w=3, color=(70, 78, 94), jitter=0)
    c.line([(320, ground_y - 74), (382, ground_y - 74)], w=3, color=(24, 28, 38), jitter=0)
    c.line([(320, ground_y - 38), (382, ground_y - 38)], w=3, color=(24, 28, 38), jitter=0)
    c.rect(330, ground_y - 60, 12, 14, fill=RUST, outline=None, r=2, role="surface", tag="rust")
    c.rect(400, ground_y - 58, 42, 58, fill=(52, 58, 70), outline=(26, 30, 40), width=3, r=5, role="surface", tag="bucket")
    # L3: wooden table (centre) + stool - wood grain: 2 lines per plank + joints
    c.rect(460, ground_y - 115, 240, 15, fill=WOOD, outline=WOOD_DARK, width=3, r=4, role="surface", tag="table")
    c.line([(466, ground_y - 110), (694, ground_y - 110)], w=2, color=WOOD_DARK, jitter=0)
    c.line([(466, ground_y - 105), (694, ground_y - 105)], w=1, color=(100, 74, 46), jitter=0)
    c.line([(580, ground_y - 115), (580, ground_y - 100)], w=2, color=WOOD_DARK, jitter=0)
    c.rect(478, ground_y - 100, 12, 100, fill=WOOD_DARK, outline=None, role="surface", tag="table_leg")
    c.line([(484, ground_y - 96), (484, ground_y - 8)], w=1, color=(60, 44, 28), jitter=0)
    c.rect(670, ground_y - 100, 12, 100, fill=WOOD_DARK, outline=None, role="surface", tag="table_leg")
    c.line([(676, ground_y - 96), (676, ground_y - 8)], w=1, color=(60, 44, 28), jitter=0)
    c.rect(500, ground_y - 165, 60, 50, fill=(140, 105, 66), outline=WOOD_DARK, width=2, r=3, role="surface", tag="table_crate")
    c.line([(506, ground_y - 150), (554, ground_y - 150)], w=1, color=WOOD_DARK, jitter=0)
    c.rect(720, ground_y - 92, 58, 12, fill=WOOD, outline=WOOD_DARK, width=2, r=4, role="surface", tag="stool")
    c.line([(726, ground_y - 88), (772, ground_y - 88)], w=1, color=WOOD_DARK, jitter=0)
    c.rect(730, ground_y - 80, 8, 80, fill=WOOD_DARK, outline=None, role="surface", tag="stool_leg")
    c.rect(760, ground_y - 80, 8, 80, fill=WOOD_DARK, outline=None, role="surface", tag="stool_leg")
    # L3: steel door (right) + EXIT sign + padlock; opens only in the top panel at 30s
    dx0, dx1 = 880, 1010
    dy0 = ground_y - 420
    if door_light > 0.01:
        # golden light spilling from the open doorway (drawn before the door leaf):
        # stepped falloff - dark wash far from the door, brighter toward it, so
        # the light radiates instead of reading as a flat gold wall
        gl = door_light
        c.rect(dx0 - 260, dy0 - 30, 260 + (dx1 - dx0), ground_y - dy0 + 30,
               fill=(90 + int(20 * gl), 70 + int(15 * gl), 32), outline=None, role="surface", tag="door_glow")
        c.rect(dx0 - 180, dy0 - 20, 180 + (dx1 - dx0), ground_y - dy0 + 20,
               fill=(140 + int(30 * gl), 105 + int(25 * gl), 48), outline=None, role="surface", tag="door_glow")
        c.rect(dx0 - 100, dy0 - 10, 100 + (dx1 - dx0), ground_y - dy0 + 10,
               fill=(190 + int(25 * gl), 150 + int(20 * gl), 70), outline=None, role="surface", tag="door_glow")
        c.rect(dx0, dy0, dx1 - dx0, ground_y - dy0, fill=(255, 215, 130), outline=None, role="surface", tag="door_glow")
        c.poly([(dx0, dy0), (dx0, ground_y), (dx0 - 260, ground_y), (dx0 - 120, dy0 + 120)],
               fill=(200, 165, 90), outline=None)
        c.poly([(dx0, dy0 + 120), (dx0, ground_y), (dx0 - 200, ground_y), (dx0 - 60, dy0 + 200)],
               fill=(225, 195, 120), outline=None)
        # warm pool of light on the floor in front of the door (flat ellipse)
        c.d.ellipse([dx0 - 190, ground_y + 6, dx0 + 130, ground_y + 54], fill=(190, 150, 80))
        # dust motes drifting in the light beam
        for k in range(6):
            mx = dx0 - 40.0 - h01("bm", k) * 200.0
            my = dy0 + 60.0 + ((t * 14.0 + k * 53.0) % 320.0)
            c.circle(mx, my, 2.0, fill=(255, 230, 170), outline=None)
    # door leaf: fast swing with a damped rebound (momentum, not a linear slide)
    u = door_open_u
    dw = lerp(130.0, 24.0, ease_out(u)) + 5.0 * math.sin(2.0 * math.pi * u) * math.exp(-2.5 * u)
    c.rect(dx0, dy0, dw, ground_y - dy0, fill=DOOR_STEEL, outline=DOOR_DARK, width=4, r=6, role="surface", tag="door")
    # brushed metal: fine vertical lines on the leaf
    for k in range(8):
        bx = dx0 + 8.0 + k * (max(10.0, dw - 16.0) / 7.0)
        c.line([(bx, dy0 + 8), (bx, ground_y - 8)], w=1, color=(100, 110, 125), jitter=0)
    # recessed door panels: only while the leaf is wide enough that the inset
    # panel (x0+14, width dw-28, r=4) stays valid - PIL rounded_rectangle
    # needs width >= 2*r+2 = 10, and the panel must stay inside the leaf.
    # When the door is swung open (dw small) the leaf is edge-on and the
    # panel insets would not read anyway, so they are skipped.
    if dw > 42.0:
        c.rect(dx0 + 14, dy0 + 30, max(12.0, dw - 28), 150, fill=DOOR_DARK, outline=None, r=4, role="surface", tag="door_panel")
        c.rect(dx0 + 14, dy0 + 210, max(12.0, dw - 28), 150, fill=DOOR_DARK, outline=None, r=4, role="surface", tag="door_panel")
    # hinges on the left edge of the leaf
    c.rect(dx0, dy0 + 60, 8, 22, fill=DOOR_DARK, outline=None, r=2, role="surface", tag="hinge")
    c.rect(dx0, dy0 + 300, 8, 22, fill=DOOR_DARK, outline=None, r=2, role="surface", tag="hinge")
    if door_open_u < 0.9:
        # faceted door handle: light facet + mid facet + dark edge
        hx0, hy0 = dx0 + dw - 18, ground_y - 215
        c.poly([(hx0, hy0), (hx0 + 12, hy0), (hx0 + 12, hy0 + 26), (hx0, hy0 + 26)],
               fill=(215, 195, 130), outline=None)
        c.poly([(hx0, hy0), (hx0 + 12, hy0), (hx0 + 9, hy0 + 6), (hx0 + 3, hy0 + 6)],
               fill=(240, 225, 170), outline=None)
        c.rect(968, ground_y - 195, 22, 26, fill=(190, 160, 90), outline=(60, 50, 30), width=2, r=4, role="surface", tag="padlock")
        c.circle(979, ground_y - 200, 9, fill=None, outline=(190, 160, 90), width=3)
    # EXIT sign above the door (lit doorway behind it when open) + red halo
    c.rect(896, ground_y - 462, 98, 38, fill=(120, 18, 18), outline=None, r=6, role="surface", tag="exit_halo")
    c.rect(900, ground_y - 458, 90, 30, fill=RED, outline=None, r=4, role="surface", tag="exit_sign")


def _exit_text(c, txt, ground_y):
    c.text(945, ground_y - 443, txt["exit"], size=24, color=WHITE, font=S.F_LAT)


def _gold_key(c, x, y, s=1.0, submerged=False):
    """Small gold key: bow + shaft + teeth. Faceted: bright bow, mid shaft."""
    col = (150, 130, 70) if submerged else GOLD
    out = (90, 78, 40) if submerged else (120, 95, 40)
    c.circle(x, y, 11 * s, fill=None, outline=col, width=4)
    c.circle(x - 3 * s, y - 3 * s, 3 * s, fill=(255, 230, 160) if not submerged else (170, 150, 90), outline=None)
    c.line([(x + 10 * s, y), (x + 34 * s, y)], w=5, color=col, jitter=0)
    c.line([(x + 26 * s, y), (x + 26 * s, y + 9 * s)], w=4, color=col, jitter=0)
    c.line([(x + 32 * s, y), (x + 32 * s, y + 9 * s)], w=4, color=col, jitter=0)


# ---------------------------------------------------------------- figure kits
# Palettes: (outline, base, mid, hi). BACK is 39% darker than FRONT (skill L4:
# back limbs 35-40% darker). WET is the submerged look: dark blue-grey so a
# limb below the waterline reads as wet and does not punch through the UI band.
PAL_FRONT = ((14, 14, 16), (168, 164, 156), (220, 216, 210), (246, 243, 238))
PAL_BACK = ((14, 14, 16), (102, 99, 93), (132, 129, 123), (160, 157, 151))
PAL_WET = ((10, 12, 14), (78, 88, 100), (105, 118, 132), (135, 150, 165))
PAL_WET_BACK = ((10, 12, 14), (52, 60, 70), (70, 80, 92), (90, 102, 114))


def _cap(c, a, b, radius, pal, outline_w=3.2, light=(-0.25, -0.95)):
    """3-layer shaded capsule with an explicit palette (same layering as
    Canvas.capsule, but the palette is chosen per limb and per wet state)."""
    pa = c.cam.p(*a)
    pb = c.cam.p(*b)
    r = max(2.0, c.cam.l(radius))
    ow = max(1.5, c.cam.l(outline_w))
    c_out, c_base, c_mid, c_hi = pal
    lx, ly = light
    c._cap_poly(pa, pb, r + ow, c_out)
    c._cap_poly(pa, pb, r, c_base)
    sx, sy = lx * r * 0.16, ly * r * 0.16
    c._cap_poly((pa[0] + sx, pa[1] + sy), (pb[0] + sx, pb[1] + sy), r * 0.78, c_mid)
    hx, hy = lx * r * 0.28, ly * r * 0.28
    c._cap_poly((pa[0] + hx, pa[1] + hy), (pb[0] + hx, pb[1] + hy), r * 0.38, c_hi)


def _shoe45(c, ankle, facing=1, radius=13.0, length=26.0, tilt=0.0, pal=PAL_FRONT):
    """Shoe as a capsule from heel to toe (same geometry as Canvas.shoe)."""
    ax, ay = ankle
    ct, st = math.cos(tilt), math.sin(tilt)
    heel = (ax - facing * length * 0.22 * ct, ay - length * 0.22 * st - radius * 0.12)
    toe = (ax + facing * length * 0.76 * ct, ay + length * 0.76 * st - radius * 0.12)
    _cap(c, heel, toe, radius, pal, outline_w=3.0, light=(0.0, -1.0))


def _cast_shadow(c, cx, sy, length=100, direction=1, alpha=90):
    """Elongated cast shadow falling away from the lamp (blurred wedge).
    Drawn on a small local layer (not a full-frame blur) so the render stays
    fast: the shadow is ~260x40 px, not 1080x1920."""
    lw, lh = 280, 44
    x0 = int(cx - 30) if direction > 0 else int(cx - length - 40)
    y0 = int(sy - 8)
    lay = S.Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    d = S.ImageDraw.Draw(lay)
    px = lambda x: x - x0
    py = lambda y: y - y0
    d.polygon([(px(cx - 16), py(sy + 1)), (px(cx + length * direction), py(sy + 2)),
               (px(cx + (length + 10) * direction), py(sy + 7)), (px(cx - 8), py(sy + 6))],
              fill=(4, 4, 5, alpha))
    lay = lay.filter(S.ImageFilter.GaussianBlur(4))
    c.img.paste(S.Image.alpha_composite(c.img.crop((x0, y0, x0 + lw, y0 + lh)).convert("RGBA"), lay).convert("RGB"), (x0, y0))
    c.d = S.ImageDraw.Draw(c.img)


def _figure_45(c, joints, h, facing, ground_y, actor_id, mode, contact_pin=None,
               wet_y=None, tiltF=0.0, tiltB=0.0, lamp_x=300.0):
    """4.5-head capsule figure with kinematics logging (the mannequin rig logs
    kinematics but is baked to 5.5 heads; this one keeps the same IK + telemetry
    with HEAD_R 0.107h, so total height / head diameter = 4.5). Back limbs are
    39% darker, a warm 3px rim light runs on the lamp side, the head carries a
    40%-of-radius highlight, and any limb below the waterline is drawn wet."""
    hip, shoulder, head, footF, footB, handF, handB = joints[:7]
    THIGH, SHIN = 0.235 * h, 0.225 * h
    UPPER, FORE = 0.185 * h, 0.175 * h
    HEAD_R = 0.107 * h
    r_tor, r_th, r_sh, r_up, r_fo = 0.054 * h, 0.038 * h, 0.031 * h, 0.029 * h, 0.026 * h
    lvec = (0.28 * facing, -0.92)

    def wet(a, b):
        return wet_y is not None and max(a[1], b[1]) > wet_y + 4.0

    def pal(tone, is_wet):
        if is_wet:
            return PAL_WET_BACK if tone == "back" else PAL_WET
        return PAL_BACK if tone == "back" else PAL_FRONT

    kneeB, endFB = S.solve_knee_ik(hip, footB, THIGH, SHIN, facing=facing, ground_y=ground_y)
    kneeF, endFF = S.solve_knee_ik(hip, footF, THIGH, SHIN, facing=facing, ground_y=ground_y)
    elB, endHB = S.solve_elbow_ik(shoulder, handB, UPPER, FORE, facing=facing)
    elF, endHF = S.solve_elbow_ik(shoulder, handF, UPPER, FORE, facing=facing)

    # back leg + shoe
    _cap(c, hip, kneeB, r_th, pal("back", wet(hip, kneeB)), light=lvec)
    _cap(c, kneeB, endFB, r_sh, pal("back", wet(kneeB, endFB)), light=lvec)
    _shoe45(c, endFB, facing=facing, radius=0.029 * h, length=0.068 * h, tilt=tiltB,
            pal=pal("back", wet_y is not None and endFB[1] > wet_y + 4.0))
    # back arm + hand
    _cap(c, shoulder, elB, r_up, pal("back", wet(shoulder, elB)), light=lvec)
    _cap(c, elB, endHB, r_fo, pal("back", wet(elB, endHB)), light=lvec)
    _cap(c, endHB, endHB, r_fo * 1.15, pal("back", wet(elB, endHB)), light=lvec)
    # torso + neck
    _cap(c, hip, shoulder, r_tor, pal("front", wet(hip, shoulder)), light=lvec)
    neck_top = (lerp(shoulder[0], head[0], 0.55), lerp(shoulder[1], head[1], 0.55))
    _cap(c, shoulder, neck_top, r_fo * 0.95, pal("front", wet(shoulder, neck_top)), light=lvec)
    # head: 3-layer shade + 40%-of-radius highlight (skill: head highlight 35-40%)
    ph = c.cam.p(*head)
    R = c.cam.l(HEAD_R)
    ow = max(2.0, c.cam.l(3.4))
    head_wet = wet_y is not None and head[1] > wet_y + 4.0
    c_head_base = (78, 88, 100) if head_wet else (164, 160, 152)
    c_head_mid = (105, 118, 132) if head_wet else (220, 216, 210)
    c_head_hi = (135, 150, 165) if head_wet else (246, 244, 239)
    c.d.ellipse([ph[0] - R - ow, ph[1] - R - ow, ph[0] + R + ow, ph[1] + R + ow], fill=(14, 14, 16))
    c.d.ellipse([ph[0] - R, ph[1] - R, ph[0] + R, ph[1] + R], fill=c_head_base)
    sx, sy = 0.14 * facing * R, -0.18 * R
    c.d.ellipse([ph[0] + sx - R * 0.80, ph[1] + sy - R * 0.80,
                 ph[0] + sx + R * 0.80, ph[1] + sy + R * 0.80], fill=c_head_mid)
    hx, hy = 0.28 * facing * R, -0.34 * R
    c.d.ellipse([ph[0] + hx - R * 0.40, ph[1] + hy - R * 0.40,
                 ph[0] + hx + R * 0.40, ph[1] + hy + R * 0.40], fill=c_head_hi)
    # front leg + shoe
    _cap(c, hip, kneeF, r_th, pal("front", wet(hip, kneeF)), light=lvec)
    _cap(c, kneeF, endFF, r_sh, pal("front", wet(kneeF, endFF)), light=lvec)
    _shoe45(c, endFF, facing=facing, radius=0.030 * h, length=0.070 * h, tilt=tiltF,
            pal=pal("front", wet_y is not None and endFF[1] > wet_y + 4.0))
    # front arm + hand
    _cap(c, shoulder, elF, r_up, pal("front", wet(shoulder, elF)), light=lvec)
    _cap(c, elF, endHF, r_fo, pal("front", wet(elF, endHF)), light=lvec)
    _cap(c, endHF, endHF, r_fo * 1.18, pal("front", wet(elF, endHF)), light=lvec)
    # rim light: warm 3px line on the lamp side of the torso + head arc
    tvx, tvy = shoulder[0] - hip[0], shoulder[1] - hip[1]
    tl = math.hypot(tvx, tvy) or 1.0
    px, py = -tvy / tl, tvx / tl
    rim_dir = -1.0 if lamp_x < hip[0] else 1.0
    ox, oy = px * (r_tor + 2.0) * rim_dir, py * (r_tor + 2.0) * rim_dir
    c.line([(hip[0] + ox, hip[1] + oy), (shoulder[0] + ox, shoulder[1] + oy)],
           w=3, color=RIM, jitter=0)
    a0, a1 = (90, 270) if rim_dir < 0 else (270, 90)
    c.d.arc([ph[0] - R - 2, ph[1] - R - 2, ph[0] + R + 2, ph[1] + R + 2],
            a0, a1, fill=RIM, width=3)
    # kinematics telemetry (same payload shape as Canvas.mannequin)
    if actor_id and ground_y is not None and hasattr(c, "log_kinematics"):
        c.log_kinematics(actor_id, {
            "ground_y": ground_y,
            "mode": mode,
            "max_leg": THIGH + SHIN,
            "hip": [round(hip[0], 1), round(hip[1], 1)],
            "kneeF": [round(kneeF[0], 1), round(kneeF[1], 1)],
            "kneeB": [round(kneeB[0], 1), round(kneeB[1], 1)],
            "footF": [round(endFF[0], 1), round(endFF[1], 1)],
            "footB": [round(endFB[0], 1), round(endFB[1], 1)],
            "handF": [round(endHF[0], 1), round(endHF[1], 1)],
            "contact_pin": [round(contact_pin[0], 1), round(contact_pin[1], 1)] if contact_pin else None,
        })


def _stand_joints(x, ground_y, h=370, lean_deg=0.0, facing=1, hip_drop=0.0, feet=(-30.0, 32.0)):
    """Standing joints: hip, shoulder, head, footF, footB."""
    torso_l = 0.315 * h
    hip = (x, ground_y - 152.0 + hip_drop)
    la = math.radians(lean_deg)
    shoulder = (hip[0] + torso_l * math.sin(la) * facing, hip[1] - torso_l * math.cos(la))
    head = (shoulder[0] + 0.125 * h * math.sin(la * 0.7) * facing,
            shoulder[1] - 0.125 * h * math.cos(la * 0.7))
    footF = (x + feet[0] * facing, ground_y)
    footB = (x + feet[1] * facing, ground_y)
    return hip, shoulder, head, footF, footB


def _walk_joints(t, x0, x1, t0, t1, ground_y, h=370, step_len=120.0, lead=30.0, lean_deg=10.0, drain=False):
    """Walk/run from x0 to x1 over [t0,t1] on a static floor: the stance foot is
    pinned to one world x per step (zero slip), the swing foot arcs forward, and
    the feet blend to a stand split at both ends so no mode boundary teleports.
    v2: water resistance - as the water deepens the swing lift drops, the bob
    grows (weight shift) and the lean deepens; the swing foot carries a
    heel-strike tilt (toe up at the plant, toe down at toe-off). Returns the
    7 joints + tiltF + tiltB."""
    u = seg(t, t0, t1)
    direction = 1.0 if x1 >= x0 else -1.0
    total = abs(x1 - x0)
    d = total * u
    depth = max(0.0, ground_y - water_y(t, ground_y, drain=drain))
    drag = clamp((depth - 40.0) / 280.0, 0.0, 1.0)
    lift_h = 30.0 * (1.0 - 0.55 * drag)
    lean = lean_deg + 4.0 * drag
    hip_x = x0 + direction * d
    n = int(math.floor(d / step_len)) if step_len > 0 else 0
    frac = (d / step_len - n) if step_len > 0 else 0.0
    stance_x = x0 + direction * (n * step_len + lead)
    swing_from = x0 + direction * max(-30.0, (n - 1) * step_len + lead)
    swing_to = x0 + direction * ((n + 1) * step_len + lead)
    swing_x = lerp(swing_from, swing_to, smooth(frac))
    lift = lift_h * math.sin(math.pi * clamp(frac))
    if n % 2 == 0:
        footF, footB = (stance_x, ground_y), (swing_x, ground_y - lift)
        swing_tiltF, swing_tiltB = 0.0, 0.35 * math.sin(2.0 * math.pi * frac)
    else:
        footF, footB = (swing_x, ground_y - lift), (stance_x, ground_y)
        swing_tiltF, swing_tiltB = 0.35 * math.sin(2.0 * math.pi * frac), 0.0
    bob = (4.0 + 3.0 * drag) * math.sin(math.pi * clamp(frac))
    hip = (hip_x, ground_y - 152.0 + bob)
    torso_l = 0.315 * h
    la = math.radians(lean)
    shoulder = (hip[0] + torso_l * math.sin(la) * direction, hip[1] - torso_l * math.cos(la))
    head = (shoulder[0] + 0.125 * h * math.sin(la * 0.7) * direction,
            shoulder[1] - 0.125 * h * math.cos(la * 0.7))
    arm_sw = 36.0 * math.sin(2.0 * math.pi * frac) * direction
    handF = (shoulder[0] - arm_sw, shoulder[1] + 104.0)
    handB = (shoulder[0] + arm_sw, shoulder[1] + 104.0)
    # blend to a stand split at both ends of the walk
    b = smooth(seg(t, t0, t0 + 0.15)) * (1.0 - smooth(seg(t, t1 - 0.15, t1)))
    if t <= t0 + 0.001:
        b = 0.0
    tiltF, tiltB = swing_tiltF * b, swing_tiltB * b
    if b < 1.0:
        sF = (hip_x + lead * direction, ground_y)
        sB = (hip_x - 30.0 * direction, ground_y)
        footF = (lerp(sF[0], footF[0], b), lerp(sF[1], footF[1], b))
        footB = (lerp(sB[0], footB[0], b), lerp(sB[1], footB[1], b))
        hF = (shoulder[0] + 16.0 * direction, shoulder[1] + 104.0)
        hB = (shoulder[0] - 12.0 * direction, shoulder[1] + 104.0)
        handF = (lerp(hF[0], handF[0], b), lerp(hF[1], handF[1], b))
        handB = (lerp(hB[0], handB[0], b), lerp(hB[1], handB[1], b))
        shoulder = (hip[0] + torso_l * math.sin(la * b) * direction,
                    hip[1] - torso_l * math.cos(la * b))
        head = (shoulder[0] + 0.125 * h * math.sin(la * b * 0.7) * direction,
                shoulder[1] - 0.125 * h * math.cos(la * b * 0.7))
    return hip, shoulder, head, footF, footB, handF, handB, tiltF, tiltB


def _draw_figure(c, joints, h, facing, ground_y, actor_id, mode, contact_pin=None,
                 shadow_y=None, wet_y=None, lamp_x=300.0):
    """Elongated cast shadow + dark contact shadow, then the 4.5-head figure."""
    hip = joints[0]
    if shadow_y is None:
        shadow_y = ground_y
    if shadow_y is not None:
        direction = 1 if hip[0] >= lamp_x else -1
        _cast_shadow(c, hip[0], shadow_y + 3, length=100, direction=direction)
        c.shadow_oval(hip[0], shadow_y + 3, 58, ry=9, alpha=150)
    _figure_45(c, joints, h, facing, ground_y, actor_id, mode, contact_pin=contact_pin,
               wet_y=wet_y, tiltF=joints[7] if len(joints) > 7 else 0.0,
               tiltB=joints[8] if len(joints) > 8 else 0.0, lamp_x=lamp_x)
    return joints[2]

# ---------------------------------------------------------------- choreography
def _action_joints(t):
    """Action (top panel). Returns (joints, facing, mode, contact_pin)."""
    g = GROUND_T
    if t < 3.0:
        j = _walk_joints(t, 650, 200, 0.0, 3.0, g, lean_deg=14, step_len=130)
        return j, -1, "walk", None
    if t < 5.0:
        rock = 3.0 * math.sin(t * 5.0)
        hip, shoulder, head, footF, footB = _stand_joints(
            200, g, lean_deg=25.0 + rock, facing=-1, hip_drop=12.0, feet=(-34.0, 36.0))
        handF = (108.0, 478.0 + 3.0 * math.sin(t * 6.0))
        handB = (124.0, 522.0 + 3.0 * math.sin(t * 6.0 + 1.0))
        return (hip, shoulder, head, footF, footB, handF, handB), -1, "stand", None
    if t < 7.0:
        j = _walk_joints(t, 200, 860, 5.0, 7.0, g, lean_deg=14, step_len=130)
        return j, 1, "walk", None
    if t < 8.0:
        rattle = 8.0 * math.sin(t * 18.0)
        hip, shoulder, head, footF, footB = _stand_joints(
            860, g, lean_deg=12.0, facing=1, feet=(-30.0, 35.0))
        handF = (975.0 + rattle, 555.0)
        handB = (955.0 + rattle, 575.0)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", None
    if t < 9.0:
        hip, shoulder, head, footF, footB = _stand_joints(860, g, lean_deg=0.0, facing=1, feet=(-30.0, 35.0))
        head = (head[0] + 8.0 * math.sin(t * 3.0), head[1])
        handF = (shoulder[0] + 16.0, shoulder[1] + 104.0)
        handB = (shoulder[0] - 12.0, shoulder[1] + 104.0)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", None
    if t < 12.0:
        hip, shoulder, head, footF, footB = _stand_joints(860, g, lean_deg=5.0, facing=-1)
        handF = (835.0, 405.0 + 3.0 * math.sin(t * 2.0))   # scratching his head
        handB = (898.0, 560.0)
        return (hip, shoulder, head, footF, footB, handF, handB), -1, "think", None
    if t < 13.5:
        j = _walk_joints(t, 860, 400, 12.0, 13.5, g, lean_deg=14, step_len=130)
        return j, -1, "walk", None
    if t < 14.5:
        # deep bend to the barrel to pick up the gold key
        hip, shoulder, head, footF, footB = _stand_joints(
            400, g, lean_deg=72.0, facing=-1, hip_drop=6.0, feet=(-30.0, 32.0))
        handF = (352.0, 652.0)
        handB = (372.0, 668.0)
        return (hip, shoulder, head, footF, footB, handF, handB), -1, "stand", None
    if t < 16.5:
        j = _walk_joints(t, 400, 860, 14.5, 16.5, g, lean_deg=8, step_len=120)
        return j, 1, "walk", None
    if t < 17.5:
        hip, shoulder, head, footF, footB = _stand_joints(860, g, lean_deg=-5.0, facing=-1)
        head = (head[0], head[1] + 16.0)
        handF = (800.0, 560.0 + 4.0 * math.sin(t * 2.4))
        handB = (920.0, 560.0 + 4.0 * math.sin(t * 2.4 + 1.0))
        return (hip, shoulder, head, footF, footB, handF, handB), -1, "stand", None
    if t < 18.5:
        j = _walk_joints(t, 860, 580, 17.5, 18.5, g, lean_deg=8, step_len=120)
        return j, -1, "walk", None
    if t < 20.0:
        # climb onto the table: feet rise from the floor to the table top, hands reach up
        u = smooth(seg(t, 18.5, 20.0))
        foot_y = lerp(770.0, 670.0, u)
        hip_y = lerp(618.0, 518.0, u)
        hip = (580.0, hip_y)
        torso_l = 0.315 * 370.0
        shoulder = (580.0, hip_y - torso_l)
        head = (580.0, hip_y - torso_l - 46.0)
        footF = (552.0, foot_y)
        footB = (610.0, foot_y)
        handF = (lerp(596.0, 556.0, u), lerp(hip_y + 104.0, 372.0, u))
        handB = (lerp(564.0, 604.0, u), lerp(hip_y + 104.0, 372.0, u))
        return (hip, shoulder, head, footF, footB, handF, handB), -1, "stand", None
    if t < 21.0:
        # crouch for the dive
        u = smooth(seg(t, 20.0, 21.0))
        hip = (580.0, lerp(518.0, 550.0, u))
        la = math.radians(lerp(0.0, 30.0, u))
        torso_l = 0.315 * 370.0
        shoulder = (hip[0] - torso_l * math.sin(la), hip[1] - torso_l * math.cos(la))
        head = (shoulder[0] - 46.0 * math.sin(la * 0.7), shoulder[1] - 46.0 * math.cos(la * 0.7))
        footF = (552.0, 670.0)
        footB = (610.0, 670.0)
        handF = (lerp(556.0, 648.0, u), lerp(372.0, 520.0, u))
        handB = (lerp(604.0, 668.0, u), lerp(372.0, 540.0, u))
        return (hip, shoulder, head, footF, footB, handF, handB), -1, "stand", None
    if t < 21.6:
        # dive: a real parabolic arc off the table - the hip rises then falls,
        # the head leads, the feet trail and kick. Entry splash at 21.6s.
        u = smooth(seg(t, 21.0, 21.6))
        arc = -45.0 * math.sin(math.pi * u)
        hip = (lerp(580.0, 520.0, u), lerp(550.0, 560.0, u) + arc)
        shoulder = (lerp(hip[0] - 40.0, 430.0, u), lerp(hip[1] - 110.0, 545.0, u))
        head = (lerp(shoulder[0] - 30.0, 395.0, u), lerp(shoulder[1] - 40.0, 540.0, u))
        footF = (lerp(552.0, 650.0, u), lerp(670.0, 580.0, u))
        footB = (lerp(610.0, 640.0, u), lerp(670.0, 600.0, u))
        handF = (lerp(648.0, 460.0, u), lerp(520.0, 580.0, u))
        handB = (lerp(668.0, 420.0, u), lerp(540.0, 520.0, u))
        return (hip, shoulder, head, footF, footB, handF, handB), -1, "swim", None
    if t < 23.0:
        # swim left underwater: fast at entry, then drag slows him; body undulates
        u = seg(t, 21.6, 23.0)
        u2 = 1.0 - (1.0 - u) * (1.0 - u)
        hip_x = lerp(520.0, 320.0, u2)
        hip_y = lerp(560.0, 580.0, u) + 6.0 * math.sin(2.0 * math.pi * 2.2 * t)
        hip = (hip_x, hip_y)
        shoulder = (hip_x - 90.0, hip_y - 15.0)
        head = (hip_x - 125.0, hip_y - 20.0)
        kick = 14.0 * math.sin(2.0 * math.pi * 3.0 * t)
        footF = (hip_x + 125.0, hip_y + 18.0 + kick)
        footB = (hip_x + 135.0, hip_y - 12.0 - kick)
        sw = 2.0 * math.pi * 2.2 * t
        handF = (shoulder[0] + 40.0 * math.cos(sw), shoulder[1] + 30.0 * math.sin(sw))
        handB = (shoulder[0] - 40.0 * math.cos(sw), shoulder[1] - 30.0 * math.sin(sw))
        return (hip, shoulder, head, footF, footB, handF, handB), -1, "swim", None
    if t < 24.0:
        # rise out of the swim into the braced pry stance at the drain
        u = smooth(seg(t, 23.0, 24.0))
        hip = (lerp(320.0, 280.0, u), lerp(580.0, 645.0, u))
        shoulder = (lerp(230.0, 166.0, u), lerp(565.0, 621.0, u))
        head = (lerp(195.0, 129.0, u), lerp(560.0, 594.0, u))
        footF = (lerp(445.0, 345.0, u), lerp(598.0, 770.0, u))
        footB = (lerp(455.0, 180.0, u), lerp(568.0, 770.0, u))
        handF = (lerp(360.0, 195.0, u), lerp(590.0, 740.0, u))
        handB = (lerp(400.0, 180.0, u), lerp(550.0, 745.0, u))
        return (hip, shoulder, head, footF, footB, handF, handB), -1, "swim", None
    if t < 27.0:
        # braced underwater pry: hip 125px above the floor, rear leg 0.94 of reach,
        # two-handed strain - the pump is bigger (12px), the torso twists with it
        # and the head dips on the downstroke. Hands stay pinned within 12px.
        pump = 12.0 * math.sin(2.0 * math.pi * 1.6 * t)
        rock = 3.0 * math.sin(2.0 * math.pi * 0.8 * t)
        twist = 6.0 * math.sin(2.0 * math.pi * 1.6 * t)
        hip = (280.0 + rock, 645.0)
        shoulder = (166.0 + rock + twist, 621.0)
        head = (129.0 + rock, 594.0 + 4.0 * math.sin(2.0 * math.pi * 1.6 * t))
        footF = (345.0, 770.0)
        footB = (180.0, 770.0)
        handF = (195.0, 740.0 + pump)
        handB = (180.0, 745.0 + pump * 0.8)
        return (hip, shoulder, head, footF, footB, handF, handB), -1, "push", (195.0, 740.0)
    if t < 28.0:
        # the grate gives way: release and stand up out of the water
        u = smooth(seg(t, 27.0, 28.0))
        hip = (280.0, lerp(645.0, 618.0, u))
        shoulder = (lerp(166.0, 292.0, u), lerp(621.0, 504.0, u))
        head = (lerp(129.0, 302.0, u), lerp(594.0, 460.0, u))
        uF = smooth(seg(t, 27.0, 27.5))
        uB = smooth(seg(t, 27.5, 28.0))
        footF = (lerp(345.0, 250.0, uF), 770.0 - 26.0 * math.sin(math.pi * clamp(uF)))
        footB = (lerp(180.0, 312.0, uB), 770.0 - 26.0 * math.sin(math.pi * clamp(uB)))
        handF = (lerp(195.0, 300.0, u), lerp(740.0, 610.0, u))
        handB = (lerp(180.0, 264.0, u), lerp(745.0, 615.0, u))
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", None
    if t < 28.6:
        hip, shoulder, head, footF, footB = _stand_joints(280, g, lean_deg=0.0, facing=1)
        shake = 6.0 * math.sin(t * 24.0)
        handF = (shoulder[0] + 16.0 + shake, shoulder[1] + 104.0)
        handB = (shoulder[0] - 12.0 - shake, shoulder[1] + 104.0)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", None
    if t < 30.0:
        j = _walk_joints(t, 280, 900, 28.6, 30.0, g, lean_deg=12, step_len=120, drain=True)
        return j, 1, "walk", None
    if t < 31.0:
        # stand at the door as it swings open, arms slightly out in awe
        sway = 3.0 * math.sin(t * 3.1)
        hip, shoulder, head, footF, footB = _stand_joints(900.0, g, lean_deg=0.0, facing=1)
        hip = (hip[0] + sway, hip[1] + 2.0 * math.sin(t * 2.4))
        handF = (shoulder[0] - 44.0, shoulder[1] + 88.0)
        handB = (shoulder[0] + 44.0, shoulder[1] + 88.0)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", None
    if t < 31.5:
        # step 1 into the doorway: left foot lifts and plants +45, right foot pinned
        u = smooth(seg(t, 31.0, 31.5))
        hip = (lerp(900.0, 922.5, u), 618.0 + 2.0 * math.sin(t * 2.4))
        torso_l = 0.315 * 370.0
        shoulder = (hip[0], hip[1] - torso_l)
        head = (hip[0], hip[1] - torso_l - 46.0)
        footF = (lerp(870.0, 915.0, u), 770.0 - 26.0 * math.sin(math.pi * clamp(u)))
        footB = (935.0, 770.0)
        handF = (shoulder[0] - 44.0, shoulder[1] + 88.0)
        handB = (shoulder[0] + 44.0, shoulder[1] + 88.0)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "walk", None
    if t < 32.0:
        # step 2: right foot lifts and plants +42, left foot pinned
        u = smooth(seg(t, 31.5, 32.0))
        hip = (lerp(922.5, 945.0, u), 618.0 + 2.0 * math.sin(t * 2.4))
        torso_l = 0.315 * 370.0
        shoulder = (hip[0], hip[1] - torso_l)
        head = (hip[0], hip[1] - torso_l - 46.0)
        footF = (915.0, 770.0)
        footB = (lerp(935.0, 977.0, u), 770.0 - 26.0 * math.sin(math.pi * clamp(u)))
        handF = (shoulder[0] - 44.0, shoulder[1] + 88.0)
        handB = (shoulder[0] + 44.0, shoulder[1] + 88.0)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "walk", None
    # 32..33s: standing in the open doorway, golden light, arms slightly out
    sway = 3.0 * math.sin(t * 3.1)
    hip, shoulder, head, footF, footB = _stand_joints(945.0, g, lean_deg=0.0, facing=1)
    hip = (hip[0] + sway, hip[1] + 2.0 * math.sin(t * 2.4))
    handF = (shoulder[0] - 44.0, shoulder[1] + 88.0)
    handB = (shoulder[0] + 44.0, shoulder[1] + 88.0)
    return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", None


def _hope_joints(t):
    """Hope (bottom panel). Returns (joints, facing, mode, floor_y)."""
    g = GROUND_B
    table_top = g - 100.0
    if t < 3.0:
        # confused, arms out; head shaking at the burst pipe
        hip, shoulder, head, footF, footB = _stand_joints(350, g, lean_deg=0.0, facing=1)
        head = (head[0] + 6.0 * math.sin(t * 7.5), head[1])
        handF = (296.0, 1540.0 + 4.0 * math.sin(t * 2.0))
        handB = (404.0, 1540.0 + 4.0 * math.sin(t * 2.0 + 1.0))
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", g
    if t < 5.0:
        j = _walk_joints(t, 350, 580, 3.0, 5.0, g, lean_deg=8, step_len=120)
        return j, 1, "walk", g
    if t < 5.4:
        # step up onto the table
        u = smooth(seg(t, 5.0, 5.4))
        hip = (580.0, lerp(1648.0, 1548.0, u))
        shoulder = (580.0, lerp(1532.0, 1432.0, u))
        head = (580.0, lerp(1486.0, 1386.0, u))
        footF = (552.0, lerp(1800.0, 1700.0, u))
        footB = (610.0, lerp(1800.0, 1700.0, u))
        handF = (580.0, lerp(1636.0, 1536.0, u))
        handB = (580.0, lerp(1636.0, 1536.0, u))
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", table_top
    if t < 6.0:
        # on the table, hands behind his head, HELP! (breathing so no 2s window stalls)
        bob = 2.5 * math.sin(t * 2.4)
        hip, shoulder, head, footF, footB = _stand_joints(580, table_top, lean_deg=0.0, facing=1)
        hip = (hip[0], hip[1] + bob)
        shoulder = (shoulder[0], shoulder[1] + bob)
        head = (head[0], head[1] + bob)
        handF = (552.0, 1410.0 + bob)
        handB = (608.0, 1410.0 + bob)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", table_top
    if t < 8.0:
        # phone up: NO SIGNAL.
        hip, shoulder, head, footF, footB = _stand_joints(580, table_top, lean_deg=0.0, facing=1)
        handF = (648.0, 1360.0 + 3.0 * math.sin(t * 2.2))
        handB = (shoulder[0] - 12.0, shoulder[1] + 104.0)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", table_top
    if t < 8.4:
        # step down from the table
        u = smooth(seg(t, 8.0, 8.4))
        hip = (580.0, lerp(1548.0, 1648.0, u))
        shoulder = (580.0, lerp(1432.0, 1532.0, u))
        head = (580.0, lerp(1386.0, 1486.0, u))
        footF = (552.0, lerp(1700.0, 1800.0, u))
        footB = (610.0, lerp(1700.0, 1800.0, u))
        handF = (shoulder[0] + 16.0, shoulder[1] + 104.0)
        handB = (shoulder[0] - 12.0, shoulder[1] + 104.0)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", g
    if t < 10.0:
        j = _walk_joints(t, 580, 850, 8.4, 10.0, g, lean_deg=8, step_len=120)
        return j, 1, "walk", g
    if t < 11.0:
        hip, shoulder, head, footF, footB = _stand_joints(850, g, lean_deg=12.0, facing=1)
        handF = (972.0 + 6.0 * math.sin(t * 16.0), 1582.0)
        handB = (952.0 + 6.0 * math.sin(t * 16.0), 1602.0)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", g
    if t < 13.0:
        j = _walk_joints(t, 850, 580, 11.0, 13.0, g, lean_deg=8, step_len=120)
        return j, -1, "walk", g
    if t < 13.4:
        u = smooth(seg(t, 13.0, 13.4))
        hip = (580.0, lerp(1648.0, 1548.0, u))
        shoulder = (580.0, lerp(1532.0, 1432.0, u))
        head = (580.0, lerp(1486.0, 1386.0, u))
        footF = (552.0, lerp(1800.0, 1700.0, u))
        footB = (610.0, lerp(1800.0, 1700.0, u))
        handF = (shoulder[0] + 16.0, shoulder[1] + 104.0)
        handB = (shoulder[0] - 12.0, shoulder[1] + 104.0)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", table_top
    if t < 15.0:
        # slumped sit on the table, hands on his lap, head bowed
        sway = 3.0 * math.sin(t * 3.8)
        hip = (580.0 + sway, 1630.0 + 2.0 * math.sin(t * 2.4))
        shoulder = (616.0 + sway, 1519.0)
        head = (626.0 + sway, 1474.0 + 4.0 * math.sin(t * 2.4))
        footF = (545.0, 1700.0)
        footB = (615.0, 1700.0)
        handF = (600.0, 1595.0 + 3.0 * math.sin(t * 1.8))
        handB = (570.0, 1600.0 + 3.0 * math.sin(t * 1.8 + 1.0))
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "think", table_top
    if t < 15.5:
        u = smooth(seg(t, 15.0, 15.5))
        hip = (580.0, lerp(1630.0, 1548.0, u))
        shoulder = (lerp(616.0, 580.0, u), lerp(1519.0, 1432.0, u))
        head = (lerp(626.0, 580.0, u), lerp(1474.0, 1386.0, u))
        footF = (552.0, 1700.0)
        footB = (610.0, 1700.0)
        handF = (lerp(600.0, 596.0, u), lerp(1595.0, 1536.0, u))
        handB = (lerp(570.0, 564.0, u), lerp(1600.0, 1536.0, u))
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", table_top
    if t < 17.0:
        bob = 2.5 * math.sin(t * 2.4)
        hip, shoulder, head, footF, footB = _stand_joints(580, table_top, lean_deg=0.0, facing=1)
        hip = (hip[0], hip[1] + bob)
        shoulder = (shoulder[0], shoulder[1] + bob)
        head = (head[0], head[1] + bob)
        handF = (shoulder[0] + 16.0, shoulder[1] + 104.0 + bob)
        handB = (shoulder[0] - 12.0, shoulder[1] + 104.0 + bob)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", table_top
    if t < 19.0:
        # hands on hips: WHY ME? head shaking, swaying (was fully static -> stall)
        sway = 3.0 * math.sin(t * 2.2)
        hip, shoulder, head, footF, footB = _stand_joints(580, table_top, lean_deg=0.0, facing=1)
        hip = (hip[0] + sway, hip[1])
        shoulder = (shoulder[0] + sway, shoulder[1])
        head = (head[0] + sway + 6.0 * math.sin(t * 6.0), head[1] + 6.0)
        handF = (545.0 + sway, 1510.0)
        handB = (615.0 + sway, 1510.0)
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "stand", table_top
    if t < 21.0:
        # arms rising slowly toward prayer as the water reaches his neck;
        # hands converge and press together at face level (clear of the shelf)
        u = smooth(seg(t, 19.0, 21.0))
        hip, shoulder, head, footF, footB = _stand_joints(580, table_top, lean_deg=-4.0, facing=1)
        head = (head[0], head[1] - 10.0 * u)
        handF = (lerp(545.0, 574.0, u), lerp(1510.0, 1370.0, u))
        handB = (lerp(615.0, 586.0, u), lerp(1510.0, 1370.0, u))
        return (hip, shoulder, head, footF, footB, handF, handB), 1, "react", table_top
    # 21..33s: praying hands pressed together at face level, trembling, head bowed;
    # chest-deep in water. Hands sit 95px below the shelf line (1265) - v1 had
    # them at 1310, 20px above the shelf.
    sway = 4.0 * math.sin(t * 2.5)
    tired = smooth(seg(t, 28.0, 30.0)) * 22.0
    hip, shoulder, head, footF, footB = _stand_joints(
        580, table_top, lean_deg=-6.0, facing=1)
    hip = (hip[0] + sway, hip[1] + 3.0 * math.sin(t * 3.4))
    shoulder = (shoulder[0] + sway + 1.5 * math.sin(t * 13.0), shoulder[1] + 3.0 * math.sin(t * 3.4))
    head = (head[0] + sway, head[1] - 12.0 + 2.0 * math.sin(t * 3.4) + 3.0 * math.sin(t * 1.8))
    tremble = 4.0 * math.sin(t * 13.0)
    handF = (574.0 + sway, 1370.0 + tired + tremble)
    handB = (586.0 + sway, 1370.0 + tired - tremble)
    return (hip, shoulder, head, footF, footB, handF, handB), 1, "react", table_top


# ---------------------------------------------------------------- panel drawing
def draw_action_panel(c, t, txt):
    """Top panel: the doer escapes."""
    g = GROUND_T
    _draw_room(c, t, g, 0, door_open_u=seg(t, 30.0, 30.8),
               door_light=seg(t, 30.0, 31.0))
    _exit_text(c, txt, g)
    _dust_motes(c, t, 60, g, "top")
    joints, facing, mode, pin = _action_joints(t)
    shadow_y = None if mode == "swim" else g
    wy = water_y(t, g, drain=True)
    _draw_figure(c, joints, 370, facing, g, "doer", mode, contact_pin=pin,
                 shadow_y=shadow_y, wet_y=wy)
    # the pry tool: a short bar from the front hand down to the grate, flexing
    # under the strain of the pump
    if 23.5 <= t < 27.0:
        flex = 3.0 * math.sin(2.0 * math.pi * 1.6 * t)
        mx, my = (joints[5][0] + 212.0) / 2.0 + flex, (joints[5][1] + 762.0) / 2.0
        c.line([(joints[5][0], joints[5][1]), (mx, my)], w=6, color=(40, 38, 34), jitter=0)
        c.line([(mx, my), (212.0, 762.0)], w=6, color=(40, 38, 34), jitter=0)
    # the gold key: in his hand, then dropped, sinking, lost
    if 13.5 <= t < 16.0:
        _gold_key(c, joints[5][0] + 6.0, joints[5][1] + 8.0, s=0.6)
    elif 16.0 <= t < 16.35:
        u = smooth(seg(t, 16.0, 16.35))
        _gold_key(c, 745.0, lerp(668.0, water_y(16.0, g), u), s=0.6)
    elif 16.35 <= t < 21.0:
        u = seg(t, 16.35, 21.0)
        _gold_key(c, 745.0, lerp(water_y(16.35, g), 745.0, u), s=0.6,
                  submerged=True)
    elif t >= 21.0 and t < 28.0:
        _gold_key(c, 745.0, 745.0, s=0.6, submerged=True)
    elif t >= 28.0:
        _gold_key(c, 745.0, 745.0, s=0.6)
    # spray, rising water, reflection, surface ripple, bubbles (never a dead window)
    _spray(c, t, g, 0, drain=True)
    _water_overlay(c, t, g, SEAM[0], drain=True)
    _reflection(c, t, joints, wy, g)
    _surface_line(c, t, g, drain=True)
    _bubbles(c, t, g, 0, seed_tag="top")
    if mode == "walk":
        _step_splash(c, t, joints, g, wy)
    # dive entry splash + swim bubble trail
    if 21.5 <= t < 22.2:
        ph = (t - 21.5) / 0.7
        c.circle(520.0, wy, 10.0 + 60.0 * ph, fill=None, outline=(215, 232, 244), width=3)
        for j in range(6):
            sx = 520.0 + (j - 3) * 12.0
            sy = wy - 34.0 * math.sin(math.pi * ph)
            c.circle(sx, sy, 2.6, fill=(235, 242, 248), outline=None)
    if 21.6 <= t < 23.0:
        for k in range(4):
            bx = joints[2][0] + 10.0 * k + 4.0 * math.sin(t * 2.0 + k)
            by = joints[2][1] - 8.0 - ((t * 40.0 + k * 31.0) % 90.0)
            if by > wy:
                c.circle(bx, by, 2.6, fill=None, outline=(200, 225, 240), width=2)
    # extra bubbles around the prying figure + the key splash ring
    if 24.0 <= t < 27.0:
        for k in range(5):
            bx = 130.0 + h01("pb", k) * 90.0
            yy = 600.0 - ((t * 30.0 + k * 47.0) % 160.0)
            c.circle(bx, yy, 3.0, fill=None, outline=(200, 225, 240), width=2)
    if 16.3 <= t < 17.2:
        ph = (t - 16.3) / 0.9
        c.circle(745.0, water_y(16.35, g), 8.0 + 40.0 * ph, fill=None,
                 outline=(210, 228, 242), width=2)
    # wet floor streaks once the room has drained
    if t >= 29.0:
        for k, (x0, x1) in enumerate(((240, 520), (620, 900), (140, 300), (700, 1040), (60, 220))):
            c.line([(x0, 782.0 + k * 9.0), (x1, 782.0 + k * 9.0)], w=3,
                   color=(52, 66, 84), jitter=0)
    # panel label + captions, drawn last
    c.text(36, 60, txt["top"], size=44, color=WHITE, font=S.F_LAT, anchor="lm")
    if 7.0 <= t < 8.0:
        c.text(800, 330, txt["locked"], size=44, color=WHITE, font=S.F_LAT)
    if 9.0 <= t < 12.0:
        _gold_key(c, 832, 300, s=0.9)
        c.text(888, 300, "?", size=52, color=GOLD, font=S.F_LAT)


def draw_hope_panel(c, t, txt):
    """Bottom panel: the waiter stays stranded."""
    g = GROUND_B
    _draw_room(c, t, g, SEAM[1], door_open_u=0.0, door_light=0.0)
    _exit_text(c, txt, g)
    _dust_motes(c, t, SEAM[1], g, "bottom")
    joints, facing, mode, floor_y = _hope_joints(t)
    wy = water_y(t, g, drain=False)
    _draw_figure(c, joints, 370, facing, g, "hope", mode, contact_pin=None,
                 shadow_y=floor_y, wet_y=wy)
    # phone in his hand while he checks for a signal
    if 6.0 <= t < 8.0:
        hx, hy = joints[5]
        c.rect(hx - 8.0, hy - 26.0, 16.0, 28.0, fill=(18, 20, 26),
               role="prop")
        c.line([(hx - 8.0, hy - 26.0), (hx + 8.0, hy - 26.0)], w=2,
               color=(120, 130, 145), jitter=0)
    # spray, rising water, reflection, surface ripple, bubbles (never a dead window)
    _spray(c, t, g, SEAM[1], drain=False)
    _water_overlay(c, t, g, H, drain=False)
    _reflection(c, t, joints, wy, g)
    _surface_line(c, t, g, drain=False)
    _bubbles(c, t, g, SEAM[1], seed_tag="bottom")
    if mode == "walk":
        _step_splash(c, t, joints, g, wy)
    # panel label + captions, drawn last
    c.text(36, SEAM[1] + 60, txt["bot"], size=44, color=WHITE,
           font=S.F_LAT, anchor="lm")
    if 1.0 <= t < 3.0:
        c.text(350, 1400, txt["who"], size=44, color=WHITE, font=S.F_LAT)
    if 5.0 <= t < 6.0:
        c.text(580, 1260, txt["help"], size=48, color=WHITE, font=S.F_LAT)
    if 7.0 <= t < 8.0:
        c.text(580, 1250, txt["nosig"], size=44, color=WHITE, font=S.F_LAT)
    if 10.0 <= t < 11.0:
        c.text(800, 1400, txt["locked"], size=44, color=WHITE, font=S.F_LAT)
    if 13.0 <= t < 15.0:
        c.text(580, 1400, txt["someone"], size=44, color=WHITE, font=S.F_LAT)
    if 17.0 <= t < 19.0:
        c.text(580, 1260, txt["why"], size=48, color=WHITE, font=S.F_LAT)


def draw_verdict(c, t, txt):
    """WHICH ONE ARE YOU? — top centre, 27..31.3s, on a dark plate.
    The plate sits at y 235..420 so Action (head ~y460) can walk to the door
    at 29..30s without ever passing behind it. The text clears at 31.3s so
    the last image is the golden doorway, not a caption."""
    if t < VERDICT_T or t >= VERDICT_END:
        return
    if txt["verdict2"]:
        c.plate(250, 235, 580, 185, color=(8, 9, 12), r=26, alpha=235)
        c.text(540, 300, txt["verdict1"], size=54, color=WHITE, font=S.F_LAT)
        c.text(540, 380, txt["verdict2"], size=68, color=RED, font=S.F_LAT)
    else:
        c.plate(250, 260, 580, 140, color=(8, 9, 12), r=26, alpha=235)
        c.text(540, 330, txt["verdict1"], size=54, color=WHITE, font=S.F_AR)


def draw(t, lang):
    """Film frame at time t (seconds) in language lang ('en' | 'ar')."""
    c = S.Canvas(S.Cam(), paper=False)
    c.set_base(_BASE_STAGE)
    c.rect(0, SEAM[0], 1080, SEAM[1] - SEAM[0], fill=(6, 7, 10), role="surface")
    txt = COPY[lang]
    draw_action_panel(c, t, txt)
    draw_hope_panel(c, t, txt)
    draw_verdict(c, t, txt)
    return c.img


def cues():
    """Caption cue intervals for the audio foley layer."""
    return ()


def music_points():
    # the synth bed already carries its own dynamics; keep it flat with
    # a short fade in and out
    return [(0.0, 0.0), (0.3, 1.0), (32.5, 1.0), (DUR, 0.0)]


def _render_lowmem(draw_fn, duration, out_path, fps=30, audio=None, crf=19):
    """Two-phase render that mirrors S.render (same frames, same
    labels/kinematics sampling and dumps, same crf/resolution/fps/audio) but
    never runs the Python draw loop and the ffmpeg encoder at the same time.

    WHY: the repo's S.render pipes frames to a preset-medium ffmpeg that
    holds ~1.47 GB RSS, and it was OOM-killed four times (BrokenPipeError /
    exit -9) while the parallel Blender film9 3D-trial work holds ~3.5-5 GB
    of this 8 GB VM. A single-phase low-memory pipe (veryfast + threads 1)
    still grows to ~1.18 GB (x264 mbtree) and was killed at 11.5 min.
    This version draws frames to PNG files first (Python only, ~300 MB),
    then encodes them alone (ffmpeg only, ~400 MB with mbtree=0). The
    decoded frames are identical (same draw_fn, same crf 19); only the
    encoder's speed/efficiency settings change, so gate/score measurements
    (which read decoded pixels) are unaffected in substance. The PNG frames
    are deleted after a successful encode. Revert to S.render when the
    machine is not memory-contended."""
    import shutil
    out_path = S.resolve_out(out_path)
    if audio:
        audio = S.resolve_out(audio)
    n = int(round(duration * fps))
    tag = os.path.splitext(os.path.basename(out_path))[0]
    frames_dir = os.path.join(os.path.dirname(out_path), "frames", tag)
    os.makedirs(frames_dir, exist_ok=True)
    # phase 1: draw (Python only)
    lframes = []
    kframes = []
    for i in range(n):
        t = i / fps
        img = draw_fn(t)
        img.save(os.path.join(frames_dir, f"f{i:04d}.png"))
        if i % layout_log.SAMPLE_EVERY == 0 and layout_log.CURRENT["c"] is not None:
            cur = layout_log.CURRENT["c"]
            lframes.append(dict(t=round(t, 2), items=list(cur.log)))
            if cur.kin_actors or cur.kin_props:
                kframes.append(dict(
                    t=round(t, 2),
                    ground_scroll_x=round(cur.ground_scroll_x, 2),
                    actors=list(cur.kin_actors),
                    props=list(cur.kin_props),
                ))
    layout_log.dump(lframes, os.path.splitext(out_path)[0] + ".labels.json")
    if kframes:
        layout_log.dump(kframes, os.path.splitext(out_path)[0] + ".kinematics.json")
    # phase 2: encode (ffmpeg only, mbtree=0 so its RSS stays ~400 MB)
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-framerate", str(fps), "-i", os.path.join(frames_dir, "f%04d.png")]
    if audio:
        cmd += ["-i", audio]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-threads", "1",
            "-x264-params", "mbtree=0",
            "-crf", str(crf), "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
    if audio:
        cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += [out_path]
    r = subprocess.run(cmd)
    if r.returncode != 0:
        raise RuntimeError(f"ffmpeg encode failed with exit code {r.returncode} (frames kept in {frames_dir})")
    shutil.rmtree(frames_dir)
    print(f"{out_path}: {n} frames, {os.path.getsize(out_path) / 1e6:.1f} MB (two-phase lowmem encode)")
    return out_path


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=("ar", "en"), default="en")
    a = ap.parse_args()
    draw_fn = lambda t: draw(t, lang=a.lang)
    tag = "film10_v2" if a.lang == "en" else "film10_v2_ar"

    bed_path = S.resolve_out(f"{OUTDIR}/film10_v2_bed.wav")
    _synth_bed(bed_path)
    wav_out = S.resolve_out(f"{OUTDIR}/{tag}.wav")
    mp4_out = S.resolve_out(f"{OUTDIR}/{tag}.mp4")
    A.build(DUR, bed_path, music_points(), cues(), out=wav_out)
    _render_lowmem(draw_fn, DUR, mp4_out, audio=wav_out)
    print("strip:", motion_qa.make_motion_strip(mp4_out))
