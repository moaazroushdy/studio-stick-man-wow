#!/usr/bin/env python3
"""Validate text/face boxes against platform safe zones (1080x1920).

Usage: qc_safe_zones.py boxes.json [--platform master|tiktok|youtube|meta]
boxes.json: [{"name":"caption","x":140,"y":990,"w":620,"h":250}, ...]
Optional "role": "hook" | "eyes" | "caption" adds the owner-order
2026-12-21 placement checks (reel عبدالرحمن خالد 2026-12-14; pixel values
are our measured MASTER system):
  hook    -> top pill/banner y300-420 (2-line may extend to y560 if
             "two_line": true is declared); never below eye line y640
  eyes    -> eye-line lock: box centre y within 640+-20 (band y600-700)
  caption -> lower-middle zone y990-1240
Any box entering the red ERROR ZONE (top y<288, bottom y1498-1920,
right rail x780-1080 below y840 on MASTER) is a hard FAIL.

The bottom edge is MEASURED: the app's overlay starts at y1498 on a 1080x1920 frame
(22% of the height), read 2026-12-22. The 1248 this gate used before was an estimate
made before that measurement, and it refused a CTA at 1346-1450 that is clear.
Exit 1 if any box violates."""
import json, sys
# Bottom: measured 2026-12-22, the app's overlay starts at y1498 (22% of 1920). The 1248 the gate
# used before that was an estimate, and it refused clear work.
# Right: 144 is the one figure measured here (browser, phone viewport on m.youtube.com, 22 Dec: the
# like/comment/share/sound column starts at x338 of 390). 162 (Shorts) and 184 (TikTok, Reels) come
# from another team's table of the app's overlay: a reference, not our measurement, and labelled so.
# 192 is Google's ad diagram. Master keeps 184, the strictest reference.
ZONES = {  # top,bottom,left,right,right_low,low_y
 "master": (288,422,120,184,300,840), "tiktok": (240,422,120,120,300,840),
 "youtube": (288,422,48,162,None,840), "meta": (269,422,65,65,227,1152)}
EYE_LINE, EYE_TOL = 640, 20
def check(box, z):
    top,bottom,left,right,rl,ly = z; x,y,w,h = box["x"],box["y"],box["w"],box["h"]
    errs=[]
    if y < top: errs.append(f"ERROR-ZONE top {y}<{top}")
    if y+h > 1920-bottom: errs.append(f"ERROR-ZONE bottom {y+h}>{1920-bottom}")
    if x < left: errs.append(f"ERROR-ZONE left {x}<{left}")
    if x+w > 1080-right: errs.append(f"ERROR-ZONE right {x+w}>{1080-right}")
    if rl and y+h > ly and x+w > 1080-rl: errs.append(f"ERROR-ZONE right-rail {x+w}>{1080-rl} below y{ly}")
    role = box.get("role")
    if role == "hook":
        limit = 560 if box.get("two_line") else 420
        if y < 300 or y+h > limit: errs.append(f"hook pill zone y300-{limit}, got y{y}-{y+h}")
        if y+h > EYE_LINE: errs.append(f"hook below eye line {EYE_LINE}")
    elif role == "eyes":
        cy = y + h/2
        if abs(cy - EYE_LINE) > EYE_TOL: errs.append(f"eye-line lock centre y{cy:.0f} outside {EYE_LINE}+-{EYE_TOL}")
    elif role == "caption":
        if y < 990 or y+h > 1240: errs.append(f"caption lower-middle zone y990-1240, got y{y}-{y+h}")
    return errs
if __name__ == "__main__":
    plat = sys.argv[sys.argv.index("--platform")+1] if "--platform" in sys.argv else "master"
    boxes = json.load(open(sys.argv[1])); bad=0
    for b in boxes:
        e = check(b, ZONES[plat])
        print(("FAIL " if e else "OK   ")+b["name"]+(": "+"; ".join(e) if e else ""))
        bad += bool(e)
    sys.exit(1 if bad else 0)
