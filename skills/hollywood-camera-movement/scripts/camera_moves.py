#!/usr/bin/env python3
"""
Hollywood camera-move demo reel — SIMULATION from flat art.
720x1280, 30fps, 7 moves x 4s = 28s.
Fake parallax: affine scale/translate/rotate/skew on the flat frame +
a faster-moving blurred foreground band (bottom strip of the same art,
gradient-masked) + vignette. No true depth layers exist in the source,
so every move is labelled SIMULATION on screen.
Audio: synthesized filtered-noise whoosh per move, two-pass loudnorm to -14 LUFS.
"""
import math, os, subprocess, sys, json, wave, struct
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS, SEG = 720, 1280, 30, 4.0
OUT_DIR = os.path.expanduser("~/workspace/your_files/hollywood-camera")
SRC_A = os.path.expanduser("~/workspace/your_files/tawakkul-step-film/start_frame.webp")
SRC_B = os.path.expanduser("~/workspace/your_files/tawakkul-step-film/cast_lineup.webp")
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_C = "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"

def load_vivid(path):
    im = Image.open(path).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.20)
    im = ImageEnhance.Contrast(im).enhance(1.07)
    im = ImageEnhance.Brightness(im).enhance(1.02)
    im = ImageEnhance.Sharpness(im).enhance(1.15)
    return im

A = load_vivid(SRC_A)   # cliff steps, lighthouse
B = load_vivid(SRC_B)   # cast lineup

# ---------- core affine renderer ----------
def render(src, zoom, cx, cy, angle_deg=0.0, skew=0.0, pan_px=0.0, tilt_px=0.0):
    """Map output frame onto flat source. zoom=1 => source width fills frame width.
    cx,cy = source centre in 0..1. pan/tilt shift the image in output px."""
    sw, sh = src.size
    k = (sw / W) / zoom                      # source px per output px
    th = math.radians(angle_deg)
    c, s = math.cos(th), math.sin(th)
    # u = x - W/2 - pan ; v = y - H/2 - tilt ; u' = u + skew*v
    # src_x = cx*sw + (c*u' + s*v)*k ; src_y = cy*sh + (-s*u' + c*v)*k
    a = c * k
    b = (c * skew + s) * k
    d = -s * k
    e = (-s * skew + c) * k
    ox, oy = W / 2 + pan_px, H / 2 + tilt_px
    cc = cx * sw - a * ox - b * oy
    ff = cy * sh - d * ox - e * oy
    return src.transform((W, H), Image.AFFINE, (a, b, cc, d, e, ff),
                         resample=Image.BICUBIC)

# ---------- foreground blur band (fake near layer, moves faster) ----------
def make_fg(src):
    sw, sh = src.size
    strip = src.crop((0, int(sh * 0.80), sw, sh)).resize((860, 300), Image.LANCZOS)
    strip = strip.filter(ImageFilter.GaussianBlur(9))
    strip = ImageEnhance.Color(strip).enhance(1.15)
    alpha = Image.new("L", strip.size, 0)
    px = alpha.load()
    for y in range(strip.size[1]):
        v = int(215 * (y / strip.size[1]) ** 1.6)
        for x in range(strip.size[0]):
            edge = min(1.0, min(x, strip.size[0] - 1 - x) / 90.0)
            px[x, y] = int(v * edge)
    strip.putalpha(alpha)
    return strip

FG_A, FG_B = make_fg(A), make_fg(B)

def add_fg(frame, fg, dx, dy):
    frame.paste(fg, (int(-70 + dx), int(H - 265 + dy)), fg)
    return frame

# ---------- vignette ----------
def make_vignette():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((x - W / 2) / (W * 0.72)) ** 2 + ((y - H / 2) / (H * 0.62)) ** 2)
    alpha = np.clip((r - 0.72) / 0.55, 0, 1) ** 1.5 * 88
    vig = np.zeros((H, W, 4), np.uint8)
    vig[..., 3] = alpha.astype(np.uint8)
    return Image.fromarray(vig, "RGBA")
VIG = make_vignette()

def finish(frame):
    frame = frame.convert("RGBA")
    frame.alpha_composite(VIG)
    return frame.convert("RGB")

# ---------- labels ----------
def fit_font(text, path, start, max_w):
    size = start
    while size > 14:
        f = ImageFont.truetype(path, size)
        if ImageDraw.Draw(Image.new("RGB", (8, 8))).textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return ImageFont.truetype(path, size)

MOVES = [
    ("1/7  EPIC CRANE-ORBIT", "scale 1.20>1.45 | arc 12deg | crane up | fg 1.6x"),
    ("2/7  ROMANTIC ARC",     "orbit sway +-2.5deg | scale 1.12>1.18 | warm grade"),
    ("3/7  SLOW PUSH-IN",     "scale 1.00>1.45 | ease in-out | to the map"),
    ("4/7  PULL-BACK REVEAL", "scale 1.55>1.02 | ease-out | wide reveal"),
    ("5/7  WHIP PAN",         "720px in 0.5s | horizontal streak blur | A>B"),
    ("6/7  HANDHELD BREATHING","noise x+-6 y+-8px | roll +-0.6deg | 0.25Hz"),
    ("7/7  DOLLY-ZOOM VERTIGO","subject 1.00>1.50 vs bg 1.35>1.00 counter"),
]

def label(frame, idx, progress):
    d = ImageDraw.Draw(frame, "RGBA")
    title, spec = MOVES[idx]
    d.rounded_rectangle([24, 30, W - 24, 178], 22, fill=(8, 10, 18, 178),
                        outline=(255, 190, 80, 255), width=3)
    d.text((48, 48), title, font=fit_font(title, FONT_C, 52, W - 96),
           fill=(255, 214, 110, 255))
    d.text((48, 116), spec, font=fit_font(spec, FONT_R, 27, W - 96),
           fill=(240, 244, 255, 255))
    # progress bar inside label card
    d.rounded_rectangle([48, 158, W - 48, 166], 4, fill=(255, 255, 255, 60))
    d.rounded_rectangle([48, 158, 48 + (W - 96) * progress, 166], 4,
                        fill=(255, 120, 60, 255))
    # honest simulation pill, bottom
    txt = "SIMULATION - flat art, fake parallax (no real 3D)"
    f = fit_font(txt, FONT_B, 24, W - 110)
    tw = d.textlength(txt, font=f)
    d.rounded_rectangle([(W - tw) / 2 - 18, H - 74, (W + tw) / 2 + 18, H - 26],
                        20, fill=(8, 10, 18, 165))
    d.text(((W - tw) / 2, H - 64), txt, font=f, fill=(255, 235, 200, 255))
    return frame

# ---------- easing ----------
def ss(t):   return t * t * (3 - 2 * t)          # smoothstep
def eo(t):   return 1 - (1 - t) ** 3             # ease-out cubic
def lerp(a, b, t): return a + (b - a) * t

# feathered ellipse mask for dolly-zoom subject patch
def ellipse_mask(cx, cy, rx, ry, feather=90):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather))

# ---------- per-move frame ----------
def frame_for(idx, t):
    """t in 0..1 within the 4s segment."""
    e = ss(t)
    if idx == 0:  # epic crane-orbit
        f = render(A, lerp(1.20, 1.45, e), lerp(0.54, 0.44, e), lerp(0.56, 0.42, e),
                   angle_deg=lerp(-6, 6, e), skew=lerp(-0.025, 0.025, e))
        f = add_fg(f, FG_A, lerp(46, -46, e), lerp(-14, 26, e))  # fg faster = parallax
    elif idx == 1:  # romantic arc
        sway = math.sin(t * math.pi)          # out and settle
        f = render(B, lerp(1.12, 1.18, e), 0.5 + 0.035 * math.sin(t * math.pi * 2 - math.pi / 2) * -1,
                   lerp(0.50, 0.46, e), angle_deg=lerp(-2.5, 2.5, e))
        f = add_fg(f, FG_B, lerp(-26, 26, e), 6 * sway)
        warm = Image.new("RGB", (W, H), (255, 138, 60))
        f = Image.blend(f, warm, 0.05 + 0.10 * e)
        f = ImageEnhance.Color(f).enhance(1.10)
    elif idx == 2:  # slow push-in
        f = render(A, lerp(1.00, 1.45, e), lerp(0.50, 0.37, e), lerp(0.50, 0.36, e))
        f = add_fg(f, FG_A, 0, lerp(0, 40, e))
    elif idx == 3:  # pull-back reveal
        e2 = eo(t)
        f = render(B, lerp(1.55, 1.02, e2), 0.50, lerp(0.40, 0.50, e2))
        f = add_fg(f, FG_B, 0, lerp(46, 0, e2))
    elif idx == 4:  # whip pan A -> B at 1.4s..1.9s
        sec = t * SEG
        fa = render(A, 1.10, 0.50, 0.48)
        fb = render(B, 1.10, 0.50, 0.48)
        if sec < 1.4:
            f = render(A, lerp(1.06, 1.10, sec / 1.4), lerp(0.52, 0.50, sec / 1.4), 0.48)
            f = add_fg(f, FG_A, lerp(20, 0, sec / 1.4), 0)
        elif sec > 1.9:
            u = (sec - 1.9) / (SEG - 1.9)
            f = render(B, lerp(1.10, 1.16, ss(u)), lerp(0.50, 0.48, ss(u)), 0.47)
            f = add_fg(f, FG_B, lerp(-20, 0, ss(u)), 0)
        else:
            u = (sec - 1.4) / 0.5
            ue = u * u * (3 - 2 * u)
            canvas = Image.new("RGB", (W, H), (10, 10, 16))
            canvas.paste(fa, (int(-W * ue), 0))
            canvas.paste(fb, (int(W * (1 - ue)), 0))
            # horizontal streak blur: squash width hard, stretch back
            squash = max(36, int(W * (1 - 0.92 * math.sin(u * math.pi))))
            f = canvas.resize((squash, H), Image.BILINEAR).resize((W, H), Image.BILINEAR)
    elif idx == 5:  # handheld breathing
        sec = t * SEG
        dx = 4.5 * math.sin(sec * 2 * math.pi * 0.25) + 1.5 * math.sin(sec * 2 * math.pi * 0.9 + 1.7)
        dy = 6.0 * math.sin(sec * 2 * math.pi * 0.25 + 0.9) + 2.0 * math.sin(sec * 2 * math.pi * 0.63)
        roll = 0.45 * math.sin(sec * 2 * math.pi * 0.19 + 0.4) + 0.15 * math.sin(sec * 2 * math.pi * 0.8)
        f = render(B, 1.16, 0.50, 0.47, angle_deg=roll, pan_px=dx, tilt_px=dy)
        f = add_fg(f, FG_B, dx * 1.7, dy * 1.7)   # near layer shakes more
    else:  # dolly-zoom vertigo: subject grows, background counter-shrinks
        bg = render(A, lerp(1.35, 1.00, e), lerp(0.50, 0.43, e), 0.48)
        bg = bg.filter(ImageFilter.GaussianBlur(2)) if e > 0.5 else bg
        subj = render(A, lerp(1.00, 1.50, e), lerp(0.50, 0.42, e), lerp(0.50, 0.42, e))
        mask = ellipse_mask(W * 0.44, H * 0.44, lerp(300, 345, e), lerp(440, 500, e))
        f = Image.composite(subj, bg, mask)
        f = add_fg(f, FG_A, 0, lerp(0, 30, e))
    return label(finish(f), idx, t)

def _frame_bytes(i):
    idx = min(6, int(i / (SEG * FPS)))
    t = (i - idx * SEG * FPS) / (SEG * FPS)
    return frame_for(idx, t).tobytes()

# ---------- audio: synthesized whooshes ----------
def synth_audio(path):
    sr, dur = 48000, int(SEG * 7)
    n = sr * dur
    rng = np.random.default_rng(7)
    noise = rng.standard_normal(n).astype(np.float64)
    out = np.zeros(n)
    # (start_s, length_s, gain, sweep_dir +1 up / -1 down, tone_hz or 0)
    events = [
        (0.15, 3.4, 0.55, +1, 0),    # crane-orbit rising whoosh
        (4.15, 3.4, 0.30, +1, 0),    # romantic soft swell
        (8.15, 3.4, 0.38, +1, 0),    # push-in
        (12.15, 3.4, 0.45, -1, 0),   # pull-back falling
        (16 + 1.32, 0.75, 0.95, +1, 0),  # whip crack
        (20.15, 3.4, 0.16, +1, 0),   # handheld breath
        (24.15, 3.4, 0.55, +1, 220), # vertigo + rising tone
    ]
    for start, length, gain, direction, tone in events:
        i0, m = int(start * sr), int(length * sr)
        seg = noise[i0:i0 + m].copy()
        # time-varying one-pole lowpass = filter sweep (whoosh)
        frac = np.linspace(0, 1, m)
        fc = 400 * (14 ** frac) if direction > 0 else 5600 * (14 ** -frac)
        alpha = 1 - np.exp(-2 * np.pi * fc / sr)
        y = np.empty(m); acc = 0.0
        for i in range(m):
            acc += alpha[i] * (seg[i] - acc)
            y[i] = acc
        env = np.sin(np.pi * frac) ** 1.5
        y = y * env * gain * 3.2
        if tone:
            f = tone * (2 ** frac)  # octave rise
            phase = 2 * np.pi * np.cumsum(f) / sr
            y += 0.10 * np.sin(phase) * env
        out[i0:i0 + m] += y
    out /= max(1e-9, np.max(np.abs(out)))
    out *= 0.89
    stereo = np.stack([out, out * 0.97], axis=1)
    pcm = (np.clip(stereo, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())

# ---------- render + mux ----------
def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    silent = os.path.join(OUT_DIR, "_silent.mp4")
    wav = os.path.join(OUT_DIR, "_whoosh.wav")
    final = os.path.join(OUT_DIR, "camera_moves_demo.mp4")
    total = int(SEG * 7 * FPS)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", silent]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    from multiprocessing import Pool
    with Pool(3) as pool:
        for i, raw in enumerate(pool.imap(_frame_bytes, range(total), chunksize=5)):
            proc.stdin.write(raw)
            if i % 120 == 0:
                print(f"frame {i}/{total}", flush=True)
    proc.stdin.close(); proc.wait()
    print("video done", flush=True)
    synth_audio(wav)
    # loudnorm pass 1: measure
    meas = subprocess.run(
        ["ffmpeg", "-i", wav, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"], capture_output=True, text=True).stderr
    stats = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
    print("loudnorm measured:", stats, flush=True)
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={stats['input_i']}"
          f":measured_TP={stats['input_tp']}:measured_LRA={stats['input_lra']}"
          f":measured_thresh={stats['input_thresh']}:offset={stats['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-i", silent, "-i", wav, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-af", ln, "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", final],
                   check=True, capture_output=True)
    os.remove(silent); os.remove(wav)
    # strip: one frame per move (whip caught mid-streak at 17.65s)
    times = [2.0, 6.0, 10.0, 14.0, 17.65, 22.0, 26.0]
    tiles = []
    for i, ts in enumerate(times):
        p = os.path.join(OUT_DIR, f"_strip_{i}.jpg")
        subprocess.run(["ffmpeg", "-y", "-ss", str(ts), "-i", final,
                        "-frames:v", "1", "-vf", "scale=360:640", p],
                       check=True, capture_output=True)
        tiles.append(Image.open(p)); os.remove(p)
    strip = Image.new("RGB", (360 * 7, 640), (0, 0, 0))
    for i, tile in enumerate(tiles):
        strip.paste(tile, (360 * i, 0))
    strip_path = os.path.join(OUT_DIR, "camera_moves_strip.jpg")
    strip.save(strip_path, quality=90)
    print("FINAL", final)
    print("STRIP", strip_path)

if __name__ == "__main__":
    main()
