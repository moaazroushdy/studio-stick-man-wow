"""Film 2 - إعادة المحاولة (the retry storm). One idea: retrying in sync is what kills the service."""
import math, studio as S, audio as A, kit as K
from studio import W, H, INK, ALARM, ACCENT, GREEN, SUPPORT, MUTED, CREAM, seg, lerp, ease_out, ease_io, ease_back, clamp

DUR = 30.0
DOOR_X, DOOR_BASE, DOOR_H, DOOR_W = 540, 1402, 620, 300
GROUND = 1402
MUSIC = "audio/music/bgm-investigations.mp3"
SND = dict(
    knock="audio/kenney-impact/impactWood_medium_000.ogg",
    crack="audio/kenney-impact/impactMetal_heavy_001.ogg",
    dead="audio/kenney-interface/error_003.ogg",
    open="audio/kenney-rpg/doorOpen_1.ogg",
    ok="audio/kenney-interface/confirmation_002.ogg",
    tick="audio/kenney-interface/click_001.ogg",
)
PEOPLE = [255, 370, 810]

def cam_at(t):
    if t < 2.8:  return S.Cam.at(t, 0, 2.8, 1.10, 1.16, (540, 1000), (540, 1020))
    if t < 7.2:  return S.Cam.at(t, 2.8, 7.2, 1.16, 1.30, (540, 1020), (540, 980))
    if t < 9.2:  return S.Cam(1.30, 540, 980)
    if t < 13.6: return S.Cam.at(t, 9.2, 13.6, 1.30, 1.12, (540, 980), (540, 1080))
    if t < 19.2: return S.Cam.at(t, 13.6, 19.2, 1.12, 1.06, (540, 1080), (540, 1120))
    if t < 24.8: return S.Cam.at(t, 19.2, 24.8, 1.06, 1.00, (540, 1120), (540, 1040))
    if t < 29.2: return S.Cam.at(t, 24.8, 29.2, 1.00, 0.94, (540, 1040), (540, 1010))
    return S.Cam(0.94, 540, 1010)

def person_knock(c, x, t, phase, amp, up=False):
    a = 120 + amp*40*math.sin(2*math.pi*2.4*t + phase)
    e = 30 + amp*25*math.sin(2*math.pi*2.4*t + phase + 0.4)
    c.person(x, GROUND, 372, pose=dict(ls=a, le=e, rs=14, re=4,
             lh=8, rh=8, mouth="frown" if amp > 0.5 else "flat", brow=12 if amp > 0.5 else 2),
             flip=True, look=0.0)

def draw(t):
    c = S.Canvas(cam_at(t))
    # ground line
    c.line([(60, GROUND+4), (1020, GROUND+4)], w=6, color=SUPPORT, jitter=0.8, seed="gnd")

    # the service door
    dead = 7.2 <= t < 19.2
    opened = ease_io(seg(t, 19.2, 20.2))
    fill = (206, 198, 184) if not dead else (188, 182, 170)
    K.door(c, DOOR_X, DOOR_BASE, DOOR_H, opened, label=None, w=DOOR_W, fill=fill)
    c.text(DOOR_X, DOOR_BASE-DOOR_H+62, "الخدمة", size=44, color=SUPPORT, font=S.F_ARB)
    if dead and opened < 0.5:
        # cracks
        for k, dx in enumerate((-46, 18, 74)):
            c.line([(DOOR_X+dx, DOOR_BASE-DOOR_H+120), (DOOR_X+dx*0.7, DOOR_BASE-DOOR_H*0.42),
                    (DOOR_X+dx*1.15, DOOR_BASE-DOOR_H*0.30)], w=4, color=ALARM, jitter=1.6, seed=("cr", k))

    # knockers
    for i, x in enumerate(PEOPLE):
        if t < 2.8:
            person_knock(c, x, t, 0.0, 1.0)
        elif t < 9.2:
            person_knock(c, x, t, 0.0, 1.0 if t < 7.2 else 0.25)
        elif t < 13.6:
            # they step back, one by one
            back = ease_out(seg(t, 10.2 + i*0.9, 11.4 + i*0.9))
            c.person(x - 70*back, GROUND, 372,
                     pose=dict(ls=lerp(55, 20, back), le=lerp(45, 8, back), rs=lerp(50, 18, back),
                               re=lerp(40, 8, back), lh=7, rh=7, mouth="flat", brow=2), flip=True)
        else:
            ph = i*1.7
            a = 60 + 26*math.sin(2*math.pi*0.9*t + ph)
            step = sum(1 for b in (14.2, 16.2, 18.2) if t >= b)
            c.person(x - 70 - 34*step, GROUND, 372, pose=dict(ls=a, le=26, rs=12, re=4, lh=8, rh=8,
                     mouth="smile" if t > 20 else "flat", brow=-4 if t > 20 else 2), flip=True)

    # wait meters: the staggered backoff, shown
    if 13.6 <= t < 20.4:
        def _bars(c):
            c.text(880, 760, "الانتظار", size=34, color=SUPPORT, font=S.F_ARB)
            for i, mult in enumerate((1, 2, 4)):
                g = seg(t, 13.6 + i*0.45, 19.0)
                h = 190*g*mult/4
                c.rect(800 + i*62, 1060 - h, 44, max(6, h), fill=ACCENT if i < 2 else GREEN, outline=INK, width=4, r=8)
                c.text(822 + i*62, 1092, f"x{mult}", size=30, color=SUPPORT, font=S.F_LAT)
        K.hud(c, _bars)

    # lamp above the door
    state = "green" if t < 7.2 else ("red" if t < 19.2 else "green")
    K.lamp(c, 872, 560, state, t)

    # counter: requests per second hammering the door
    if t < 9.2:    K.counter(c, int(1000*seg(t, 0.2, 6.6)**0.7), y=250, label="طلب في الثانية")
    elif t < 19.2: K.counter(c, 1000, y=250, label="طلب في الثانية", color=ALARM)
    else:          K.counter(c, int(1000*seg(t, 19.2, 24.0)), y=250, label="طلب عدّى")

    if   0.00 <= t < 2.70: S.caption(c, "كلهم دقّوا مع بعض", em="مع")
    elif 2.90 <= t < 5.00: S.caption(c, "الخدمة ماتت من", em="ماتت")
    elif 5.00 <= t < 7.10: S.caption(c, "كتر الطلبات", em="الطلبات")
    elif 7.30 <= t < 9.10: S.caption(c, "1000 طلب في الثانية", em="1000")
    elif 9.30 <= t < 11.40: S.caption(c, "الحل مش إنك", em="الحل")
    elif 11.40 <= t < 13.50: S.caption(c, "تجرب أسرع", em="أسرع")
    elif 13.70 <= t < 16.00: S.caption(c, "استنى ضعف الوقت", em="ضعف")
    elif 16.00 <= t < 17.55: S.caption(c, "وزوّد عليه", em="وزوّد")
    elif 17.55 <= t < 19.10: S.caption(c, "عشوائية", em="عشوائية")
    elif 19.30 <= t < 22.00: S.caption(c, "الباب بيفتح لما", em="الباب")
    elif 22.00 <= t < 24.70: S.caption(c, "الطلبات تتباعد", em="تتباعد")
    elif 24.90 <= t < 27.10: S.caption(c, "الضغط المتساوي هو", em="المتساوي")
    elif 27.10 <= t < 29.30: S.caption(c, "اللي بيكسرها", em="بيكسرها")
    return c.img

def cues():
    out = []
    # synced knocking before the turn, staggered after
    for i in range(0, 46):
        tt = 0.1 + i*0.15
        if tt < 7.0: out.append(dict(t=tt, f=SND["knock"], g=0.11))
    for i in range(0, 10):
        tt = 13.8 + i*0.55
        out.append(dict(t=tt, f=SND["knock"], g=0.07))
    out += [dict(t=7.15, f=SND["crack"], g=0.42), dict(t=7.45, f=SND["dead"], g=0.30),
            dict(t=19.25, f=SND["open"], g=0.34), dict(t=24.0, f=SND["ok"], g=0.30)]
    return out

def music_points():
    return [(0, 0.0), (0.5, 0.24), (7.0, 0.24), (7.2, 0.0), (9.2, 0.0),
            (9.6, 0.12), (19.2, 0.12), (19.6, 0.24), (28.0, 0.24), (30.0, 0.0)]

# ---------------------------------------------------------------- beat grid
BEATS = [0.4, 1.5, 3.0, 6.0, 9.0, 12.0, 15.0, 18.0, 21.0, 24.0, 27.0, 29.5]
_cam_base = cam_at
def cam_at(t):
    """every beat is a cut: punch in, punch out, so no picture is held past 3 seconds"""
    return S.Cam.beat(_cam_base(t), t, BEATS)


if __name__ == "__main__":
    A.build(DUR, MUSIC, music_points(), cues(), out="/downloads/studio/out/f2.wav")
    S.render(draw, DUR, "/downloads/studio/out/f2.mp4", audio="/downloads/studio/out/f2.wav",
             contact="/downloads/studio/out/f2_contact.jpg")
