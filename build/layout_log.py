"""layout_log.py - records every label, prop box, and actor kinematics while a film renders.
Imported by studio.py. render() samples every SAMPLE_EVERY frames and writes
<out>.labels.json + <out>.kinematics.json (when kinematics are logged).
"""
import json
from PIL import ImageFont

SAMPLE_EVERY = 6          # 0.2 s at 30 fps
CURRENT = {"c": None}


def _has_arabic(s):
    return any("\u0600" <= ch <= "\u06FF" or "\u0750" <= ch <= "\u077F" for ch in s)


def _install(S):
    C = S.Canvas
    _init, _text, _rect, _plate, _circle = C.__init__, C.text, C.rect, C.plate, C.circle

    def init(self, *a, **k):
        _init(self, *a, **k)
        self.log = []
        self.kin_actors = []
        self.kin_props = []
        self.ground_scroll_x = 0.0
        CURRENT["c"] = self

    def rec(self, kind, text, box, tag=""):
        self.log.append(dict(z=len(self.log), kind=kind, text=text, tag=tag, box=[round(v) for v in box]))

    def log_box(self, kind, tag, x, y, w, h, text=""):
        p0 = self.cam.p(x, y)
        p1 = self.cam.p(x + w, y + h)
        rec(self, kind, text, (min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1])), tag=tag)

    def log_kinematics(self, actor_id, data):
        item = dict(data)
        item["id"] = actor_id
        self.kin_actors.append(item)

    def log_prop_state(self, prop_id, data):
        item = dict(data)
        item["id"] = prop_id
        self.kin_props.append(item)

    def text(self, x, y, s, size=64, color=S.INK, anchor="mm", font=S.F_AR, maxw=None, cam=True, tag=""):
        p = _text(self, x, y, s, size=size, color=color, anchor=anchor, font=font, maxw=maxw, cam=cam)
        try:
            px = max(10, int(round(self.cam.l(size) if cam else size)))
            f = S._font(font, px) if hasattr(S, "_font") else ImageFont.truetype(font, px)
            kw = dict(direction="rtl", language="ar") if (getattr(S, "HAS_RAQM", True) and _has_arabic(s)) else {}
            b = self.d.textbbox(p, s, font=f, anchor=anchor, **kw)
            rec(self, "text", s, b, tag=tag)
        except Exception:
            pass
        return p

    def rect(self, x, y, w, h, *a, **k):
        role = k.get("role", "rect")
        tag = k.get("tag", "")
        r = _rect(self, x, y, w, h, *a, **k)
        p0 = self.cam.p(x, y)
        p1 = self.cam.p(x + w, y + h)
        kind = "prop" if role == "prop" else "rect"
        rec(self, kind, "", (*p0, *p1), tag=tag)
        return r

    def plate(self, x, y, w, h, *a, **k):
        tag = k.get("tag", "")
        r = _plate(self, x, y, w, h, *a, **k)
        p0 = self.cam.p(x, y)
        p1 = self.cam.p(x + w, y + h)
        rec(self, "plate", "", (*p0, *p1), tag=tag)
        return r

    def circle(self, x, y, r, *a, **k):
        o = _circle(self, x, y, r, *a, **k)
        p = self.cam.p(x, y)
        rr = self.cam.l(r)
        rec(self, "circle", "", (p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr))
        return o

    C.log_box = log_box
    C.log_kinematics = log_kinematics
    C.log_prop_state = log_prop_state
    C.__init__, C.text, C.rect, C.plate, C.circle = init, text, rect, plate, circle


def _inter(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    return (w * h) if w > 0 and h > 0 else 0


def labels_overlaps(frames, min_frac=0.12):
    out = []
    for fr in frames:
        items = fr["items"]
        for a in items:
            if a["kind"] != "text" or not a["text"].strip():
                continue
            area = max(1, (a["box"][2] - a["box"][0]) * (a["box"][3] - a["box"][1]))
            for b in items:
                if b["z"] == a["z"] or b["kind"] == "circle":
                    continue
                if b["kind"] == "prop":
                    frac = _inter(a["box"], b["box"]) / area
                    if frac >= min_frac:
                        out.append(dict(t=fr["t"], label=a["text"], by=b.get("tag") or "prop",
                                        kind="prop_overlap_text", frac=round(frac, 2)))
                    continue
                # Two texts that overlap are a clash whichever was drawn last. Skipping the
                # earlier one hid the end card landing on "SAME STONE / DAY 100" at 24 s:
                # the end card is drawn last, so it covered them and nothing reported it.
                if b["kind"] == "text":
                    if b["z"] < a["z"]:
                        continue
                    frac = _inter(a["box"], b["box"]) / area
                    if frac >= min_frac:
                        out.append(dict(t=fr["t"], label=a["text"], by=b["text"],
                                        kind="clash", frac=round(frac, 2)))
                    continue
                if b["z"] <= a["z"]:
                    continue
                frac = _inter(a["box"], b["box"]) / area
                if frac >= min_frac:
                    out.append(dict(t=fr["t"], label=a["text"], by=b["text"] or b["kind"],
                                    kind="covered", frac=round(frac, 2)))
    return out


def prop_overlaps(frames, min_frac=0.05):
    out = []
    for fr in frames:
        props = [it for it in fr["items"] if it["kind"] == "prop" and it.get("tag")]
        for i in range(len(props)):
            a = props[i]
            area_a = max(1, (a["box"][2] - a["box"][0]) * (a["box"][3] - a["box"][1]))
            for j in range(i + 1, len(props)):
                b = props[j]
                if a["tag"] == b["tag"]:
                    continue
                area_b = max(1, (b["box"][2] - b["box"][0]) * (b["box"][3] - b["box"][1]))
                inter = _inter(a["box"], b["box"])
                frac = inter / min(area_a, area_b)
                if frac >= min_frac:
                    out.append(dict(t=fr["t"], a=a["tag"], b=b["tag"], frac=round(frac, 2)))
    return out


def dump(frames, path):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(frames, fh, ensure_ascii=False)