"""Film 5 - الملف اللي بلع الديسك (unbounded log). Idea: a log with no cap fills the disk and stops the server; a size cap plus rotation keeps it breathing."""
import math, studio as S, audio as A, kit as K
from studio import W, H, INK, ALARM, ACCENT, GREEN, SUPPORT, MUTED, CREAM, seg, lerp, ease_out, ease_io, clamp

DUR = 28.0
MUSIC = "audio/music/bgm-getting-it-done.mp3"
SND = dict(boom="kenney-impact/impactMetal_heavy_001.ogg",
           err="kenney-interface/error_003.ogg",
           snip="kenney-impact/impactGeneric_light_002.ogg",
           ok="kenney-interface/confirmation_002.ogg",
           tick="kenney-interface/click_001.ogg")
BAR_X, BAR_W, BAR_TOP, BAR_BOT = 290, 220, 620, 1230

def cam_at(t):
    if t < 2.4:  return S.Cam.at(t, 0, 2.4, 1.04, 1.14, (540, 1000), (540, 980))
    if t < 7.2:  return S.Cam.at(t, 2.4, 7.2, 1.14, 1.22, (540, 980), (540, 950))
    if t < 9.0:  return S.Cam(1.22, 540, 950)
    if t < 13.4: return S.Cam.at(t, 9.0, 13.4, 1.22, 1.06, (540, 950), (540, 980))
    if t < 19.0: return S.Cam.at(t, 13.4, 19.0, 1.06, 1.10, (540, 980), (600, 980))
    if t < 24.0: return S.Cam.at(t, 19.0, 24.0, 1.10, 1.02, (600, 980), (540, 980))
    return S.Cam(1.02, 540, 980)

def frac_at(t):
    if t < 9.0:  return clamp(0.10 + 0.90*seg(t, 0.2, 8.5)**0.8)
    if t < 9.6: return 1.0
    if t < 12.0: return 1.0 - 0.05*seg(t, 9.6, 12.0)
    if t < 19.0: return lerp(1.0, 0.22, ease_io(seg(t, 12.0, 18.4)))
    return clamp(0.22 + 0.28*seg(t, 19.0, 26.5))

def draw(t):
    c = S.Canvas(cam_at(t))
    full = 7.2 <= t < 18.6
    f = frac_at(t); h = (BAR_BOT-BAR_TOP)*f
    # log bar
    c.rect(BAR_X, BAR_TOP, BAR_W, BAR_BOT-BAR_TOP, fill=CREAM, outline=INK, width=7, r=16)
    if h > 4:
        c.rect(BAR_X+8, BAR_BOT-8-h, BAR_W-16, h, fill=ALARM if full else INK, outline=None, r=8)
    c.text(BAR_X+BAR_W/2, BAR_BOT+58, "ملف اللوج", size=36, color=SUPPORT, font=S.F_ARB)
    # lines of log inside the bar
    n = int(h/56)
    for k in range(min(n, 18)):
        yy = BAR_BOT - 44 - k*56
        c.line([(BAR_X+26, yy), (BAR_X+BAR_W-26, yy)], w=5, color=CREAM, jitter=0.8, seed=("lg", k))
    # rotation cuts
    if 11.6 <= t < 16.0:
        for k in range(3):
            u = ease_io(clamp((t - (11.8 + k*0.55))/1.1))
            y = BAR_BOT - 80 - k*130
            c.line([(BAR_X-46, y), (BAR_X+BAR_W+46, y)], w=7, color=ALARM, jitter=1.2, seed=("cut", k))
    if t >= 13.6:
        for k in range(3):
            u = ease_out(clamp((t - (13.8 + k*0.5))/0.9))
            if u <= 0: continue
            x = lerp(BAR_X+BAR_W+90, 570, u)
            c.rect(x, 690 + k*150, 190, 118, fill=(226, 219, 205), outline=INK, width=6, r=12)
            c.text(x+95, 749 + k*150, f".{k+1}", size=38, color=SUPPORT, font=S.F_LAT)
        c.text(665, 600, "أرشيف", size=36, color=SUPPORT, font=S.F_ARB)
    # disk meter
    disk = frac_at(t) if t < 19 else lerp(0.22, 0.50, seg(t, 19.0, 26.5))
    K.meter(c, 880, 830, 88, 330, disk, color=ALARM if disk > 0.9 else GREEN, label="الديسك", vertical=True)
    K.counter(c, int(100*disk), y=230, label="نسبة الامتلاء", color=ALARM if disk > 0.9 else INK)
    K.lamp(c, 880, 560, "red" if full else "green", t, r=40)

    if   0.00 <= t < 2.35: S.caption(c, "الملف بيكبر كل ثانية", em="بيكبر")
    elif 2.55 <= t < 4.80: S.caption(c, "لحد ما", em="لحد")
    elif 4.80 <= t < 7.05: S.caption(c, "الديسك يخلص", em="الديسك")
    elif 7.25 <= t < 8.95: S.caption(c, "السيرفر وقف", em="السيرفر")
    elif 9.15 <= t < 11.20: S.caption(c, "حدد حجم أقصى", em="أقصى")
    elif 11.20 <= t < 13.30: S.caption(c, "للملف", em="للملف")
    elif 13.50 <= t < 16.20: S.caption(c, "ولما يوصل،", em="ولما")
    elif 16.20 <= t < 18.90: S.caption(c, "قسّمه وانقله", em="قسّمه")
    elif 19.10 <= t < 21.45: S.caption(c, "اللوج بيكبر من", em="اللوج")
    elif 21.45 <= t < 23.80: S.caption(c, "غير ما يخنق", em="يخنق")
    elif 24.00 <= t < 25.70: S.caption(c, "الديسك بيتنفس لما", em="الديسك")
    elif 25.70 <= t < 27.40: S.caption(c, "الملف ليه سقف", em="سقف")
    return c.img

def cues():
    return [dict(t=7.15, f=SND["boom"], g=0.34), dict(t=7.45, f=SND["err"], g=0.26),
            dict(t=11.90, f=SND["snip"], g=0.24), dict(t=12.60, f=SND["snip"], g=0.24),
            dict(t=13.30, f=SND["snip"], g=0.24), dict(t=14.20, f=SND["tick"], g=0.18),
            dict(t=19.15, f=SND["ok"], g=0.30)]

def music_points():
    return [(0, 0.0), (0.5, 0.20), (7.0, 0.20), (7.2, 0.0), (9.0, 0.0),
            (9.4, 0.12), (19.0, 0.12), (19.4, 0.22), (26.5, 0.22), (28.0, 0.0)]

# ---------------------------------------------------------------- beat grid
BEATS = [0.4, 1.5, 3.0, 6.0, 9.0, 12.0, 15.0, 18.0, 21.0, 24.0, 27.0, 29.5]
_cam_base = cam_at
def cam_at(t):
    """every beat is a cut: punch in, punch out, so no picture is held past 3 seconds"""
    return S.Cam.beat(_cam_base(t), t, BEATS)


if __name__ == "__main__":
    A.build(DUR, MUSIC, music_points(), cues(), out="/downloads/studio/out/f5.wav")
    S.render(draw, DUR, "/downloads/studio/out/f5.mp4", audio="/downloads/studio/out/f5.wav",
             contact="/downloads/studio/out/f5_contact.jpg")
