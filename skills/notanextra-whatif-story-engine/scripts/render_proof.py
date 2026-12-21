#!/usr/bin/env python3
"""Proof-frame renderer for the what-if story engine (1280x720, 2:1 letterbox).
Deterministic PIL drawing, 2x supersample. Reused as the film frame(t) base.
Usage: python3 render_proof.py --out <dir>   (writes frame1/2/3.png + checks)
Original characters/sets; construction grammar measured in teardowns/XsGxLAZHxaU.md.
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample
W, H = 1280 * S, 720 * S
BAR = 40 * S               # letterbox bar (reference ~5.6% of 720)
PY0, PY1 = BAR, H - BAR    # picture area 1280x640 at 1x
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(px): return ImageFont.truetype(FONT, int(px * S))
def C(hexs): return tuple(int(hexs[i:i+2], 16) for i in (1, 3, 5))

LAV, NAVY, LILAC, WHITE, MINT = C("#B8A7D7"), C("#353556"), C("#E8D6EF"), C("#EEF3F6"), C("#D1E8EC")
HEAD, DEEP, FURN, WIN = C("#0C0E11"), C("#18162B"), C("#6F5293"), C("#AAD5EA")
TEAL, CORAL, SAGE, PINK, YEL, CREAM = C("#1E8A96"), C("#F08C5A"), C("#6FA287"), C("#E8A7C3"), C("#F2C14E"), C("#EFE6D0")
RED, GREEN, FLOOR = C("#D64541"), C("#2E9E5B"), C("#FFD166")

def beams(img, alpha=40):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for x in range(-300 * S, W, 340 * S):
        d.polygon([(x, PY0), (x + 150 * S, PY0), (x - 90 * S, PY1), (x - 240 * S, PY1)],
                  fill=(255, 255, 255, alpha))
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")

def char(d, x, y, h, suit, pose="stand", expr="flat", hair=None, shoe=None):
    """x,y = feet centre (1x coords), h = figure height px (1x). Head = 25% h."""
    x, y, h = x * S, y * S, h * S
    r = h * 0.125; hx, hy = x, y - h + r; hip = y - h * 0.40; lw = max(3, int(h * 0.052))
    d.ellipse([x - h * 0.20, y - 6 * S, x + h * 0.20, y + 5 * S], fill=(0, 0, 0))  # contact shadow (softened by downscale)
    legs = {"walk": [(x - h*0.17, y), (x + h*0.15, y - h*0.07)],
            "sit": [(x + h*0.24, hip), (x + h*0.24, y)],
            "crouch": [(x - h*0.20, y), (x + h*0.20, y)]}.get(pose, [(x - h*0.09, y), (x + h*0.09, y)])
    if pose == "sit":
        d.line([x, hip, legs[0][0], legs[0][1]], fill=suit, width=lw)
        d.line([legs[0][0], legs[0][1], legs[1][0], legs[1][1]], fill=suit, width=lw)
    else:
        for fx, fy in legs: d.line([x, hip, fx, fy], fill=suit, width=lw)
    if shoe:
        for fx, fy in legs[-2:]:
            d.rounded_rectangle([fx - h*0.055, fy - h*0.028, fx + h*0.075, fy], int(h*0.02), fill=shoe)
    top = hy + r * 0.62
    d.polygon([(x - h*0.105, top), (x + h*0.105, top), (x + h*0.082, hip), (x - h*0.082, hip)], fill=suit)
    d.line([x, top, x, hip], fill=tuple(max(0, c - 45) for c in suit), width=max(2, int(h * 0.012)))  # zipper
    sh = (x, top + h * 0.05)
    arms = {"stand": [(x - h*0.25, hip - h*0.04), (x + h*0.25, hip - h*0.04)],
            "point": [(x - h*0.20, hip), (x + h*0.36, top + h*0.06)],
            "shrug": [(x - h*0.31, top + h*0.16), (x + h*0.31, top + h*0.16)],
            "panic": [(x - h*0.31, hy - r*0.5), (x + h*0.31, hy - r*0.5)],
            "hold": [(x - h*0.18, hip), (x + h*0.30, hip - h*0.14)],
            "stamp": [(x - h*0.20, hip), (x + h*0.30, hip + h*0.10)],
            "walk": [(x - h*0.24, hip - h*0.07), (x + h*0.21, hip + h*0.03)],
            "sit": [(x - h*0.20, hip - h*0.02), (x + h*0.27, hip - h*0.10)],
            "crouch": [(x - h*0.28, y - h*0.10), (x + h*0.28, y - h*0.10)]}.get(pose, [(x - h*0.25, hip), (x + h*0.25, hip)])
    for a in arms:
        d.line([sh, a], fill=suit, width=int(lw * 0.88))
        d.ellipse([a[0] - lw*0.42, a[1] - lw*0.42, a[0] + lw*0.42, a[1] + lw*0.42], fill=HEAD)
    d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=HEAD)
    d.arc([hx - r*0.8, hy - r*0.92, hx + r*0.8, hy + r*0.2], 200, 320, fill=(90, 90, 110), width=max(2, int(r * 0.06)))
    if hair == "bob":
        d.rectangle([hx - r*1.02, hy - r*0.25, hx - r*0.70, hy + r*1.7], fill=HEAD)
        d.rectangle([hx + r*0.70, hy - r*0.25, hx + r*1.02, hy + r*1.7], fill=HEAD)
    elif hair == "bun":
        d.ellipse([hx - r*0.34, hy - r*1.42, hx + r*0.34, hy - r*0.78], fill=HEAD)
    ey, ex, er = hy - r * 0.02, r * 0.36, max(2.5 * S, r * 0.105)
    wd = max(2, int(r * 0.075))
    if expr == "sleepy":
        for s in (-1, 1): d.line([hx + s*ex - er*1.7, ey, hx + s*ex + er*1.7, ey + er*0.5], fill=WHITE, width=wd)
        d.line([hx - r*0.18, hy + r*0.5, hx + r*0.18, hy + r*0.5], fill=WHITE, width=wd)
    elif expr == "shock":
        for s in (-1, 1): d.ellipse([hx + s*ex - er*1.5, ey - er*1.5, hx + s*ex + er*1.5, ey + er*1.5], fill=WHITE)
        d.ellipse([hx - r*0.15, hy + r*0.34, hx + r*0.15, hy + r*0.70], fill=WHITE)
    elif expr == "happy":
        for s in (-1, 1): d.arc([hx + s*ex - er*1.7, ey - er*0.6, hx + s*ex + er*1.7, ey + er*2.1], 180, 360, fill=WHITE, width=wd)
        d.arc([hx - r*0.34, hy + r*0.12, hx + r*0.34, hy + r*0.74], 0, 180, fill=WHITE, width=wd)
    elif expr == "determined":
        for s in (-1, 1): d.line([hx + s*ex - er*1.7, ey - er*0.8, hx + s*ex + er*1.7, ey + er*0.7], fill=WHITE, width=wd)
        d.line([hx - r*0.2, hy + r*0.52, hx + r*0.2, hy + r*0.52], fill=WHITE, width=wd)
    else:
        for s in (-1, 1): d.ellipse([hx + s*ex - er, ey - er, hx + s*ex + er, ey + er], fill=WHITE)
        d.line([hx - r*0.2, hy + r*0.48, hx + r*0.2, hy + r*0.48], fill=WHITE, width=wd)

def sign(d, x, y, text, sub=None, bg=C("#232946"), fg=WHITE, size=34, sub_fg=YEL):
    x, y = x * S, y * S; f = font(size); bb = d.textbbox((0, 0), text, font=f)
    w = bb[2] - bb[0] + 46 * S; h = (size + 36 + (30 if sub else 0)) * S
    d.rounded_rectangle([x, y, x + w, y + h], 18 * S, fill=bg)
    d.text((x + 23 * S, y + 15 * S), text, font=f, fill=fg)
    if sub: d.text((x + 23 * S, y + (size + 24) * S), sub, font=font(19), fill=sub_fg)
    return (w / S, h / S)

def bubble(d, x, y, lines, accent_last=True, size=36):
    x, y = x * S, y * S; f = font(size)
    w = max(d.textbbox((0, 0), t, font=f)[2] for t in lines) + 64 * S
    h = (len(lines) * (size + 12) + 34) * S
    d.ellipse([x, y, x + w, y + h], fill=(255, 255, 255))
    d.polygon([(x + 30*S, y + h - 12*S), (x + 58*S, y + h + 34*S), (x + 92*S, y + h - 20*S)], fill=(255, 255, 255))
    for i, t in enumerate(lines):
        col = RED if (accent_last and i == len(lines) - 1 and len(lines) > 1) else C("#232946")
        d.text((x + 34 * S, y + (20 + i * (size + 12)) * S), t, font=f, fill=col)
    return w / S, h / S

def stage(wall, floor):
    img = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(img)
    d.rectangle([0, PY0, W, PY1], fill=wall)
    d.rectangle([0, 560 * S, W, PY1], fill=floor)
    d.rectangle([0, 560 * S, W, 570 * S], fill=FLOOR)
    return img, d

def finish(img, path):
    img.resize((1280, 720), Image.LANCZOS).save(path); print("wrote", path)

def frame1(path):  # START: interview, stamp withheld
    img, d = stage(LAV, C("#8C7CC5"))
    d.rectangle([70*S, 150*S, 330*S, 560*S], fill=C("#A08FD0"))          # window wall panel
    for wy in range(190, 520, 80):
        for wx in range(100, 300, 70): d.rectangle([wx*S, wy*S, (wx+44)*S, (wy+52)*S], fill=WIN)
    sign(d, 880, 92, "THINK QUIETLY", "CITY ORDINANCE 12", size=30)
    d.rectangle([430*S, 470*S, 900*S, 500*S], fill=FURN)                  # desk
    d.rectangle([460*S, 500*S, 486*S, 620*S], fill=FURN); d.rectangle([850*S, 500*S, 876*S, 620*S], fill=FURN)
    d.rectangle([640*S, 448*S, 760*S, 472*S], fill=WHITE)                 # resume paper
    char(d, 520, 640, 330, TEAL, "panic", "shock", shoe=YEL)              # you
    char(d, 830, 640, 320, SAGE, "stamp", "flat", hair="bun")             # interviewer
    d.rounded_rectangle([838*S, 470*S, 900*S, 500*S], 8*S, fill=RED)      # stamp block, mid-air
    img = beams(img); d = ImageDraw.Draw(img)
    bubble(d, 300, 96, ["I LIED ON", "MY RESUME."], size=38)
    finish(img, path)

def frame2(path):  # KEY BEAT: bus, cone hat, thought tax
    img, d = stage(MINT, C("#9FC6CC"))
    d.rectangle([40*S, 170*S, 1240*S, 560*S], fill=C("#BFE0E4"))
    for wx in range(80, 1180, 150): d.rounded_rectangle([wx*S, 210*S, (wx+110)*S, 330*S], 16*S, fill=WIN)
    for sx in (180, 430, 680, 930): d.rounded_rectangle([sx*S, 470*S, (sx+170)*S, 560*S], 14*S, fill=FURN)
    char(d, 300, 560, 270, CORAL, "stand", "flat")                        # cone-hat man
    d.polygon([(262*S, 300*S), (338*S, 300*S), (300*S, 205*S)], fill=C("#F07B2D"))
    d.rectangle([278*S, 258*S, 322*S, 278*S], fill=WHITE)
    char(d, 590, 620, 310, TEAL, "shrug", "shock", shoe=YEL)              # you
    char(d, 880, 560, 270, PINK, "point", "flat", hair="bob")
    char(d, 1100, 560, 285, CREAM, "point", "happy")
    img = beams(img, 30); d = ImageDraw.Draw(img)
    bubble(d, 430, 84, ["HIS HAT IS A", "TRAFFIC CONE."], size=34)
    sign(d, 930, 96, "THOUGHT TAX", "DUE FRIDAY", bg=WHITE, fg=C("#232946"), size=28, sub_fg=RED)
    finish(img, path)

def frame3(path):  # KEY BEAT: goodnight street, night palette swap
    img, d = stage(NAVY, DEEP)
    for x, c in [(60, C("#2A2A4A")), (330, C("#3A3A63")), (880, C("#2A2A4A")), (1080, C("#3A3A63"))]:
        d.rectangle([x*S, 190*S, (x+150)*S, 560*S], fill=c)
        for wy in range(230, 520, 72):
            for wx in range(x + 24, x + 128, 50):
                d.rectangle([wx*S, wy*S, (wx+28)*S, (wy+36)*S], fill=YEL if (wx + wy) % 3 else WIN)
    sign(d, 470, 92, "THINK QUIETLY", "CITY ORDINANCE 12", size=30)
    char(d, 640, 645, 320, TEAL, "stand", "happy", shoe=YEL)
    char(d, 360, 645, 280, CORAL, "stand", "happy")
    char(d, 930, 645, 280, PINK, "stand", "happy", hair="bob")
    char(d, 1120, 645, 260, SAGE, "shrug", "happy", hair="bun")
    img = beams(img, 26); d = ImageDraw.Draw(img)
    bubble(d, 520, 210, ["GOODNIGHT."], accent_last=False, size=34)
    bubble(d, 210, 250, ["GOODNIGHT."], accent_last=False, size=24)
    bubble(d, 830, 250, ["GOODNIGHT."], accent_last=False, size=24)
    finish(img, path)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default=".")
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    frame1(os.path.join(a.out, "frame1_start_interview.png"))
    frame2(os.path.join(a.out, "frame2_bus_cone_hat.png"))
    frame3(os.path.join(a.out, "frame3_goodnight_street.png"))
