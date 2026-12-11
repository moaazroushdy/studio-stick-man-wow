"""Film 4 - ألف طلب على نفس المفتاح (cache stampede). One idea: when a cached key expires, exactly one caller rebuilds it and the rest wait."""
import math, studio as S, audio as A, kit as K
from studio import INK, ALARM, ACCENT, GREEN, SUPPORT, MUTED, CREAM, seg, lerp, ease_out, ease_io, clamp

PROP = (198, 188, 170)
DUR = 29.0
MUSIC = "audio/music/bgm-volatile-reaction.mp3"
SND = dict(boom="kenney-impact/impactMetal_heavy_001.ogg",
           err="kenney-interface/error_003.ogg",
           lock="kenney-rpg/metalLatch.ogg",
           ok="kenney-interface/confirmation_002.ogg",
           tick="kenney-interface/click_001.ogg")
CX, CY, CW, CH = 540, 620, 420, 200
DB_Y = 1060
COLS, ROWS, CHW, CHH, GAP = 6, 2, 76, 56, 20
GX0 = (1080 - (COLS*CHW + (COLS-1)*GAP)) / 2
GY0 = 890

def chip_xy(i):
    return (GX0 + (i % COLS)*(CHW+GAP) + CHW/2, GY0 + (i//COLS)*(CHH+30) + CHH/2)

def cam_at(t):
    if t < 2.6:  return S.Cam.at(t, 0, 2.6, 1.02, 1.08, (540, 900), (540, 880))
    if t < 7.2:  return S.Cam.at(t, 2.6, 7.2, 1.08, 1.10, (540, 880), (540, 900))
    if t < 9.2:  return S.Cam(1.10, 540, 900)
    if t < 13.6: return S.Cam.at(t, 9.2, 13.6, 1.10, 1.04, (540, 900), (540, 880))
    if t < 19.2: return S.Cam.at(t, 13.6, 19.2, 1.04, 1.08, (540, 880), (540, 900))
    if t < 24.0: return S.Cam.at(t, 19.2, 24.0, 1.08, 1.00, (540, 900), (540, 900))
    return S.Cam(1.00, 540, 900)

def draw(t):
    c = S.Canvas(cam_at(t))
    broken = 2.6 <= t < 19.2
    # ---- cache box
    fill = (214, 186, 174) if broken else (168, 200, 178)
    c.rect(CX-CW/2, CY, CW, CH, fill=fill, outline=INK, width=8, r=24)
    c.text(CX, CY+72, "الكاش", size=52, color=INK, font=S.F_ARB)
    c.text(CX, CY+150, "منتهي" if broken else "فيه الإجابة", size=34,
           color=ALARM if broken else GREEN, font=S.F_ARB)
    # ---- key tag (top left)
    kx, ky = 210, 470
    c.rect(kx-95, ky-34, 190, 68, fill=ACCENT, outline=INK, width=6, r=12)
    c.text(kx, ky, "المفتاح", size=34, color=INK, font=S.F_ARB)
    if broken:
        c.line([(kx-100, ky+40), (kx+100, ky-40)], w=8, color=ALARM, jitter=1.0, seed="kx")
    # ---- single-flight badge
    if t >= 9.6:
        s = 1.0 - 0.35*S.pulse(t, 9.6, 0.35)
        c.circle(540, 470, 44*s, fill=ACCENT, outline=INK, width=6)
        c.text(540, 470, "1", size=42*s, color=INK, font=S.F_LAT)
    # ---- database
    c.rect(340, DB_Y, 400, 150, fill=CREAM, outline=INK, width=7, r=16)
    for k in range(3):
        c.circle(400 + k*140, DB_Y+75, 34, fill=(226, 219, 205), outline=INK, width=5)
    c.text(540, DB_Y+178, "قاعدة البيانات", size=38, color=SUPPORT, font=S.F_ARB)
    # ---- request chips
    for i in range(COLS*ROWS):
        x, y = chip_xy(i)
        if t < 0.35 + i*0.13: continue
        pop = ease_out(clamp((t - (0.35 + i*0.13))/0.35))
        if pop < 0.18: continue
        w, h = CHW*pop, CHH*pop
        col, fillc = INK, PROP
        if broken and t < 13.6: col, fillc = ALARM, (216, 196, 186)
        if t >= 10.2 and i == 0: col, fillc = INK, ACCENT
        if t >= 10.6 and i != 0: col, fillc = MUTED, (236, 233, 226)
        if t >= 19.2: col, fillc = GREEN, (226, 236, 226)
        # chip 0 dives into the cache at the turn
        if i == 0 and t >= 10.2:
            v = ease_io(seg(t, 10.2, 11.6))
            x, y = lerp(x, CX, v), lerp(y, CY+CH/2, v)
            if v > 0.92 and t < 19.2: continue
        if i == 0 and t >= 19.2:
            x, y = chip_xy(0)
        if 2.6 <= t < 10.2: y += 7*math.sin(t*7.0 + i*1.3)          # stampede jitter
        elif 10.6 <= t < 19.2 and i != 0: x += 9*math.sin(t*3.2 + i)   # the queue shuffles
        elif t >= 19.2: y -= 22*S.pulse(t, 24.1 + 0.08*i, 0.45) + 16*S.pulse(t, 27.1 + 0.05*i, 0.4)
        c.rect(x-w/2, y-h/2, w, h, fill=fillc, outline=col, width=6, r=10)
        if pop > 0.6:
            c.line([(x-16, y), (x+16, y)], w=5, color=col, jitter=0.6, seed=("c", i))

    if t < 19.2: K.counter(c, int(1000*seg(t, 1.2, 6.0)**0.55), y=250, label="طلب على نفس المفتاح", color=ALARM if broken else INK)
    else:        K.counter(c, int(1000*seg(t, 19.2, 23.4)), y=250, label="طلب خدمهم واحد")

    if   0.00 <= t < 2.55: S.caption(c, "المفتاح انتهى", em="انتهى")
    elif 2.75 <= t < 4.92: S.caption(c, "1000 طلب راحوا", em="1000")
    elif 4.92 <= t < 7.10: S.caption(c, "على الداتابيز", em="الداتابيز")
    elif 7.30 <= t < 9.10: S.caption(c, "كلهم بيسألوا نفس السؤال", em="بيسألوا")
    elif 9.30 <= t < 11.35: S.caption(c, "خلي واحد بس", em="واحد")
    elif 11.35 <= t < 13.40: S.caption(c, "يبني الإجابة", em="الإجابة")
    elif 13.60 <= t < 16.20: S.caption(c, "والباقي يستنى", em="يستنى")
    elif 16.20 <= t < 19.10: S.caption(c, "في الطابور", em="الطابور")
    elif 19.30 <= t < 21.60: S.caption(c, "1000 طلب من", em="1000")
    elif 21.60 <= t < 23.90: S.caption(c, "بناء واحد", em="بناء")
    elif 24.10 <= t < 26.20: S.caption(c, "القفل بيمنع الزحمة", em="القفل")
    elif 26.20 <= t < 28.40: S.caption(c, "ومش بيمنع الطلبات", em="الطلبات")
    return c.img

def cues():
    return [dict(t=2.10, f=SND["boom"], g=0.30), dict(t=2.60, f=SND["err"], g=0.22),
            dict(t=11.00, f=SND["lock"], g=0.34), dict(t=13.90, f=SND["tick"], g=0.20),
            dict(t=19.20, f=SND["ok"], g=0.32)]

def music_points():
    return [(0, 0.0), (0.5, 0.22), (7.0, 0.22), (7.2, 0.0), (9.2, 0.0),
            (9.6, 0.12), (19.2, 0.12), (19.6, 0.22), (27.5, 0.22), (29.0, 0.0)]

# ---------------------------------------------------------------- beat grid
BEATS = [0.4, 1.5, 3.0, 6.0, 9.0, 12.0, 15.0, 18.0, 21.0, 24.0, 27.0, 29.5]
_cam_base = cam_at
def cam_at(t):
    """every beat is a cut: punch in, punch out, so no picture is held past 3 seconds"""
    return S.Cam.beat(_cam_base(t), t, BEATS)


if __name__ == "__main__":
    A.build(DUR, MUSIC, music_points(), cues(), out="/downloads/studio/out/f4.wav")
    S.render(draw, DUR, "/downloads/studio/out/f4.mp4", audio="/downloads/studio/out/f4.wav",
             contact="/downloads/studio/out/f4_contact.jpg")
