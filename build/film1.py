"""Film 1 - الحدث السام (the poison event). One idea: one bad event must not stop the queue."""
import math, studio as S, audio as A, kit as K
from studio import W, H, INK, ALARM, ACCENT, GREEN, SUPPORT, MUTED, CREAM, seg, lerp, ease_out, ease_io, clamp

PROP = (198, 188, 170)
DUR = 30.5
BELT = 900           # belt top edge
DOOR = 930            # side door x
JAMX = 560            # where the red box stops
BOX = 108

MUSIC = "audio/music/bgm-cipher.mp3"
SND = dict(
    slam="audio/kenney-impact/impactMetal_heavy_001.ogg",
    thud="audio/kenney-impact/impactWood_medium_000.ogg",
    err ="audio/kenney-interface/error_003.ogg",
    door="audio/kenney-rpg/doorOpen_1.ogg",
    slide="audio/kenney-impact/impactMetal_light_001.ogg",
    ok  ="audio/kenney-interface/confirmation_002.ogg",
    tick="audio/kenney-interface/click_001.ogg",
)

# ------------------------------------------------------------------ camera
def cam_at(t):
    if t < 2.6:   return S.Cam.at(t, 0, 2.6, 1.18, 1.26, (520, 900), (600, 930))
    if t < 6.7:   return S.Cam.at(t, 2.6, 6.7, 1.26, 1.30, (600, 930), (610, 880))
    if t < 9.0:   return S.Cam.at(t, 6.7, 9.0, 1.30, 1.36, (610, 880), (600, 900))
    if t < 9.9:   return S.Cam(1.36, 600, 900)
    if t < 13.4:  return S.Cam.at(t, 9.9, 13.4, 1.36, 1.10, (600, 900), (700, 910))
    if t < 19.0:  return S.Cam.at(t, 13.4, 19.0, 1.10, 1.06, (700, 910), (640, 900))
    if t < 24.6:  return S.Cam.at(t, 19.0, 24.6, 1.08, 1.02, (640, 900), (600, 890))
    if t < 29.4:  return S.Cam.at(t, 24.6, 29.4, 1.02, 0.96, (600, 890), (540, 900))
    return S.Cam(0.96, 540, 900)

# ------------------------------------------------------------------ set
def belt(c, t, running, phase):
    y = BELT
    c.rect(40, y, 800, 132, fill=CREAM, outline=INK, width=8, r=22)
    for k in range(8):
        x = 100 + k*104 + (phase % 104)
        if x > 800: continue
        c.circle(x, y+66, 28, fill=PAPER_GREY, outline=INK, width=5)
    c.line([(40, y+132), (840, y+132)], w=7, color=SUPPORT, jitter=0.6, seed="beltbase")

PAPER_GREY = (232, 226, 214)

def box(c, x, y, s, fill, mark=None, rot=0.0):
    c.rect(x-s/2, y-s/2, s, s, fill=fill, outline=INK, width=6, r=12)
    if mark:
        c.line([(x-s*0.22, y), (x+s*0.22, y)], w=5, color=mark, jitter=0.4, seed=("mk", x))

def door(c, x, y, h, open_u, label=True):
    """A side door. open_u 0 = shut, 1 = fully open (leaf swung toward viewer)."""
    w = 190
    c.rect(x-w/2, y-h, w, h, fill=None, outline=INK, width=7, r=10)
    leaf = w*0.92*(1-open_u)
    if leaf > 6:
        c.rect(x-w/2, y-h+8, leaf, h-16, fill=(190, 180, 162), outline=INK, width=6, r=8)
        c.circle(x-w/2+leaf*0.78, y-h*0.52, 8, fill=INK, outline=None)
    else:
        c.rect(x-w/2+6, y-h+8, w-12, h-16, fill=(186, 176, 158), outline=INK, width=6, r=8)
    if label:
        c.text(x, y+52, "طابور الفشل", size=36, color=SUPPORT, font=S.F_ARB)

def lamp(c, x, y, state, t):
    col = {"red": ALARM, "green": GREEN, "off": MUTED}[state]
    c.circle(x, y, 44, fill=col, outline=INK, width=7)
    if state == "red":
        for k in range(2):
            r = 44 + 30*k + 18*((t*1.6) % 1.0)
            p = c.cam.p(x, y); rr = c.cam.l(r)
            c.d.ellipse([p[0]-rr, p[1]-rr, p[0]+rr, p[1]+rr], outline=ALARM, width=3)

def hud_lamp(c, state, t, x=930, y=250):
    _cam = c.cam; c.cam = S.Cam()
    lamp(c, x, y, state, t)
    c.cam = _cam

def counter(c, value, y=300, label="طلب"):
    _cam = c.cam; c.cam = S.Cam()
    s = str(int(value))
    c.text(540, y, s, size=132, color=INK, font=S.F_LAT, maxw=640)
    c.text(540, y+92, label, size=42, color=SUPPORT, font=S.F_ARB)
    c.line([(430, y+142), (650, y+142)], w=5, color=ACCENT, jitter=0.5, seed="cl")
    c.cam = _cam

# ------------------------------------------------------------------ queue state
ENTER = [-1.05 + i*0.42 for i in range(9)]
STOP  = [JAMX] + [JAMX-120] * 8          # tower sits just behind the red box

def queued(t):
    """boxes that have entered, with position."""
    out = []
    for i, e in enumerate(ENTER):
        if t < e: break
        if i == 0:
            dur = (JAMX+120)/760.0
            u = seg(t, e, e+dur)
            x = lerp(-120, JAMX, ease_out(u))
            y = BELT + 56
            squash = 1.0 - 0.16*S.pulse(t, e+dur, 0.18)
            out.append((x, y, ALARM, squash))
        else:
            dur = (STOP[i]+120)/900.0
            u = seg(t, e, e+dur)
            x = lerp(-120, STOP[i], ease_out(u))
            tower = min(i-1, 4)
            y = BELT + 56 - (BOX+8)*tower
            out.append((x, y, PROP, 1.0))
    return out

# ------------------------------------------------------------------ frame
def draw(t):
    c = S.Canvas(cam_at(t))
    running = not (2.6 < t < 13.4)
    phase = t*520 % 92
    belt(c, t, running, phase if running else 520*2.6 % 92)

    # the door is present from the start (it is the answer hiding in plain sight)
    open_u = ease_io(seg(t, 10.1, 11.0)) * (1 - ease_io(seg(t, 13.6, 14.4)))
    door(c, DOOR, BELT+132, 430, open_u)

    # boxes (jam is over after the cut; the flow shot takes over)
    for k, (x, y, fill, sq) in enumerate((queued(t) if t < 13.4 else [])):
        if k == 0 and t > 10.4: continue
        s = BOX*sq
        box(c, x, y, s, fill, mark=INK)

    # the red box slides into the door during 10.4-11.6, then the tower is gone
    if 10.2 < t < 13.4:
        u = ease_io(seg(t, 10.4, 11.5))
        rx = lerp(JAMX, DOOR, u); ry = BELT+56 - 46*u
        box(c, rx, ry, BOX, ALARM, mark=INK)

    # flow after release
    if t >= 13.4:
        for k in range(10):
            x = -120 + ((t-13.4)*560 + k*160) % 1600 - 60
            if x < -110 or x > 880: continue
            box(c, x, BELT+56, BOX, PROP, mark=INK)

    # the fix beat: the queue clears and the count lands
    if 26.4 <= t < 29.4:
        u = ease_out(seg(t, 26.4, 26.9))
        K.stamp(c, 300, 760, s=0.85*u, rot=6, text="تم")
    if 21.2 <= t < 24.6:
        u = ease_out(seg(t, 21.2, 21.8))
        K.stamp(c, 880, 760, s=0.9*u, rot=-7, text="1000")
    # lamp
    if t < 6.7:      hud_lamp(c, "green", t)
    elif t < 19.0:   hud_lamp(c, "red", t)
    else:            hud_lamp(c, "green", t)

    # counter
    if t < 6.9:      pass
    elif t < 13.4:   counter(c, min(1000, int(1000*seg(t, 6.9, 13.0)**1.5)))
    elif t < 19.2:   counter(c, 1000)
    else:            counter(c, int(1000*seg(t, 19.4, 23.4)))

    # captions
    if   0.00 <= t < 2.55: S.caption(c, "حدث واحد بايظ", em="بايظ")
    elif 2.70 <= t < 4.65: S.caption(c, "وقف 1000", em="1000")
    elif 4.65 <= t < 6.60: S.caption(c, "طلب وراه", em="وراه")
    elif 6.80 <= t < 8.35: S.caption(c, "الطابور كله", em="الطابور")
    elif 8.35 <= t < 9.90: S.caption(c, "استنى", em="استنى")
    elif 10.10 <= t < 11.70: S.caption(c, "فيه باب", em="باب")
    elif 11.70 <= t < 13.30: S.caption(c, "للحدث الفاشل", em="الفاشل")
    elif 13.60 <= t < 16.30: S.caption(c, "بيتحجز لوحده", em="بيتحجز")
    elif 16.30 <= t < 19.00: S.caption(c, "والباقي بيكمل", em="بيكمل")
    elif 19.20 <= t < 21.50: S.caption(c, "1000 طلب عدّوا", em="1000")
    elif 21.50 <= t < 23.00: S.caption(c, "الطابور مشي", em="مشي")
    elif 23.00 <= t < 24.50: S.caption(c, "تاني", em="تاني")
    elif 24.70 <= t < 27.15: S.caption(c, "حدث بايظ", em="بايظ")
    elif 27.15 <= t < 29.60: S.caption(c, "مايوقفش الطابور", em="مايوقفش")
    return c.img

def cues():
    out = [dict(t=1.75, f=SND["slam"], g=0.55),
           dict(t=6.70, f=SND["err"], g=0.30),
           dict(t=10.15, f=SND["door"], g=0.34),
           dict(t=10.95, f=SND["slide"], g=0.26),
           dict(t=13.45, f=SND["tick"], g=0.30),
           dict(t=19.10, f=SND["ok"], g=0.34)]
    for i in range(8):
        out.append(dict(t=ENTER[i+1]+0.55, f=SND["thud"], g=0.16))
    return out

def music_points():
    return [(0, 0.0), (0.6, 0.20), (6.6, 0.20), (6.9, 0.0), (10.0, 0.0),
            (10.4, 0.15), (13.4, 0.15), (19.0, 0.22), (28.5, 0.22), (30.5, 0.0)]

# ---------------------------------------------------------------- beat grid
BEATS = [0.4, 1.5, 3.0, 6.0, 9.0, 12.0, 15.0, 18.0, 21.0, 24.0, 27.0, 29.5]
_cam_base = cam_at
def cam_at(t):
    """every beat is a cut: punch in, punch out, so no picture is held past 3 seconds"""
    return S.Cam.beat(_cam_base(t), t, BEATS)


if __name__ == "__main__":
    A.build(DUR, MUSIC, music_points(), cues(), out="/downloads/studio/out/f1.wav")
    S.render(draw, DUR, "/downloads/studio/out/f1.mp4", audio="/downloads/studio/out/f1.wav",
             contact="/downloads/studio/out/f1_contact.jpg")
