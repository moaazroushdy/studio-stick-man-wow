"""Film 3 - الطلب اتخصم مرتين (the double charge). One idea: a retry charges twice unless the request has a name."""
import math, studio as S, audio as A, kit as K
from studio import W, H, INK, ALARM, ACCENT, GREEN, SUPPORT, MUTED, CREAM, seg, lerp, ease_out, ease_io, ease_back, clamp

PROP = (198, 188, 170)
DUR = 28.0
MUSIC = "audio/music/bgm-marty-gots-a-plan.mp3"
SND = dict(printer="audio/kenney-impact/impactWood_medium_000.ogg",
           coin="audio/kenney-rpg/handleCoins2.ogg",
           err="audio/kenney-interface/error_003.ogg",
           stamp="audio/kenney-impact/impactMetal_heavy_002.ogg",
           ok="audio/kenney-interface/confirmation_002.ogg",
           tick="audio/kenney-interface/click_001.ogg")
TERM_X, TERM_Y, TERM_W, TERM_H = 540, 700, 400, 260

def cam_at(t):
    if t < 2.6:  return S.Cam.at(t, 0, 2.6, 1.12, 1.20, (540, 1000), (540, 1010))
    if t < 7.2:  return S.Cam.at(t, 2.6, 7.2, 1.20, 1.30, (540, 1010), (540, 1080))
    if t < 9.2:  return S.Cam(1.30, 540, 1080)
    if t < 13.6: return S.Cam.at(t, 9.2, 13.6, 1.30, 1.10, (540, 1080), (540, 940))
    if t < 19.2: return S.Cam.at(t, 13.6, 19.2, 1.10, 1.18, (540, 940), (540, 1000))
    if t < 24.0: return S.Cam.at(t, 19.2, 24.0, 1.18, 1.02, (540, 1000), (540, 980))
    return S.Cam(1.02, 540, 980)

def request(c, x, y, key=False, dup=False):
    c.rect(x-120, y-52, 240, 104, fill=PROP if not dup else (214, 204, 186), outline=INK, width=6, r=14)
    c.text(x, y, "طلب", size=44, color=INK, font=S.F_ARB)
    if key:
        c.circle(x+86, y-40, 26, fill=ACCENT, outline=INK, width=4)
        c.text(x+86, y-40, "K", size=26, color=INK, font=S.F_LAT)

def draw(t):
    c = S.Canvas(cam_at(t))
    c.rect(TERM_X-TERM_W/2, TERM_Y, TERM_W, TERM_H, fill=(206, 196, 178), outline=INK, width=8, r=22)
    c.rect(TERM_X-120, TERM_Y+40, 240, 70, fill=(226, 219, 205), outline=INK, width=5, r=10)
    c.text(TERM_X, TERM_Y+76, "الخصم", size=34, color=SUPPORT, font=S.F_ARB)
    c.rect(TERM_X-120, TERM_Y+TERM_H-34, 240, 18, fill=INK, outline=None, r=6)

    for i, t0 in enumerate((0.5, 3.0, 13.4)):
        if t < t0: continue
        u = ease_out(seg(t, t0, t0+1.3))
        x = lerp(-140, TERM_X-270, u)
        y = TERM_Y + 120
        if i == 2 and t > 15.2:
            b = ease_io(seg(t, 15.2, 16.6))
            x = lerp(TERM_X-270, -160, b)
        request(c, x, y, key=(t > 11.4), dup=(i > 0))

    recs = []
    if t > 1.9: recs.append((TERM_X-150, 1.9))
    if t > 4.2: recs.append((TERM_X+150, 4.2))
    if t > 20.4: recs = [(TERM_X, 20.4)]
    for (rx, t0) in recs:
        f = ease_out(seg(t, t0, t0+0.9))
        ry = TERM_Y+TERM_H+250
        if t < 13.0: ry += 9*math.sin(t*5.0 + rx)              # receipts bob while both wait
        if t >= 20.4: ry -= 30*S.pulse(t, 24.1, 0.5) + 24*S.pulse(t, 25.6, 0.5)   # settles at 24.1 and 25.6
        if t >= 26.1: ry += 7*math.sin((t-26.1)*6.0)
        K.receipt(c, rx, ry, 230, 240, ["خصم", "199 ج", "A7"], frac=f)

    if 10.6 <= t < 20.0:
        press = 1.0 - 0.55*S.pulse(t, 11.4, 0.3)
        K.stamp(c, TERM_X-270, TERM_Y+120, s=0.72*press, text="K")
        c.text(TERM_X-250, TERM_Y-70, "مفتاح الطلب", size=54, color=ALARM, font=S.F_ARB)
    if 15.4 <= t < 20.0:
        c.text(TERM_X-300, TERM_Y+430, "مرفوض", size=52, color=ALARM, font=S.F_AR)

    # the second copy is refused: a stamp lands, then the receipt goes
    if 15.0 <= t < 19.2:
        u = ease_out(seg(t, 15.0, 15.5))
        K.stamp(c, TERM_X+150, TERM_Y+TERM_H+90, s=0.85*u, rot=9, text="مرفوض")
    if t >= 25.0:
        u = ease_out(seg(t, 25.0, 25.5))
        K.stamp(c, TERM_X, TERM_Y+TERM_H+250, s=0.9*u, rot=-8, text="تم")
    if t < 9.2:    K.counter(c, 2 if t > 4.4 else 1, label="خصم", color=ALARM)
    elif t < 20.4: K.counter(c, 2, label="خصم", color=ALARM)
    else:          K.counter(c, 1, label="خصم", color=GREEN)

    if   0.00 <= t < 2.55: S.caption(c, "طلب واحد وصل مرتين", em="مرتين")
    elif 2.75 <= t < 4.92: S.caption(c, "فالخصم اتنفذ", em="فالخصم")
    elif 4.92 <= t < 7.10: S.caption(c, "مرتين", em="مرتين")
    elif 7.30 <= t < 9.10: S.caption(c, "العميل دفع ضعف الفلوس", em="ضعف")
    elif 9.30 <= t < 11.35: S.caption(c, "كل طلب", em="طلب")
    elif 11.35 <= t < 13.40: S.caption(c, "ليه مفتاح", em="مفتاح")
    elif 13.60 <= t < 16.00: S.caption(c, "التاني بيترفض", em="بيترفض")
    elif 16.00 <= t < 19.10: S.caption(c, "من غير تنفيذ", em="تنفيذ")
    elif 19.30 <= t < 22.20: S.caption(c, "خصم واحد بس", em="واحد")
    elif 22.20 <= t < 23.90: S.caption(c, "لكل طلب", em="لكل")
    elif 24.10 <= t < 25.60: S.caption(c, "نفس المفتاح", em="المفتاح")
    elif 25.60 <= t < 27.60: S.caption(c, "مايتنفذش مرتين", em="مرتين")
    return c.img

def cues():
    return [dict(t=1.85, f=SND["printer"], g=0.30), dict(t=4.15, f=SND["printer"], g=0.30),
            dict(t=4.45, f=SND["coin"], g=0.26), dict(t=4.70, f=SND["err"], g=0.20),
            dict(t=11.40, f=SND["stamp"], g=0.40), dict(t=15.30, f=SND["err"], g=0.24),
            dict(t=20.30, f=SND["printer"], g=0.26), dict(t=22.00, f=SND["ok"], g=0.30)]

def music_points():
    return [(0, 0.0), (0.5, 0.22), (7.0, 0.22), (7.2, 0.0), (9.2, 0.0),
            (9.6, 0.14), (19.2, 0.14), (19.6, 0.22), (26.5, 0.22), (28.0, 0.0)]

# ---------------------------------------------------------------- beat grid
BEATS = [0.4, 1.5, 3.0, 6.0, 9.0, 12.0, 15.0, 18.0, 21.0, 24.0, 27.0, 29.5]
_cam_base = cam_at
def cam_at(t):
    """every beat is a cut: punch in, punch out, so no picture is held past 3 seconds"""
    return S.Cam.beat(_cam_base(t), t, BEATS)


if __name__ == "__main__":
    A.build(DUR, MUSIC, music_points(), cues(), out="/downloads/studio/out/f3.wav")
    S.render(draw, DUR, "/downloads/studio/out/f3.mp4", audio="/downloads/studio/out/f3.wav",
             contact="/downloads/studio/out/f3_contact.jpg")
