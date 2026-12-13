"""cues.py - the boxes the render actually drew, written next to the film it drew them in.

A cues file is a record, not a claim. It is written inside studio.render() from the same draw calls
that made the pixels, so nothing in it is reconstructed afterwards, and it carries the md5 of the
delivered mp4 so a gate can tie the record to the exact encode it describes.

A field the render cannot know is written as null and named in the render's output. An omitted field
would read as a field that does not apply; a declared null says "this render did not know", which is
the honest answer and the one a reader can act on.

Which draw calls carry which tag:
  tag="caption"  the caption plate and its words        -> caption_band_*, captions
  tag="number"   a number drawn as text                 -> number_rects
  tag="panel"    an illustration panel                  -> panel_rect
  tag="strike"   a strike-through bar                   -> strike_x, strike_y
A film that tags none of them still gets a cues file: md5, duration, fps and size are always real.
"""
import hashlib
import json
import os
import subprocess


def md5(path, chunk=1 << 20):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True, check=True).stdout.strip()
    return round(float(out), 3)


def _union(boxes):
    if not boxes:
        return None
    return [int(min(b[0] for b in boxes)), int(min(b[1] for b in boxes)),
            int(max(b[2] for b in boxes)), int(max(b[3] for b in boxes))]


def derive(frames):
    """Every field that can be read off the sampled draw log, and None for the ones it lacks."""
    plates, texts, panels, strikes = [], [], [], []
    numbers, lines = [], []
    for fr in frames:
        t = float(fr.get("t", 0.0))
        words = []
        for it in fr.get("items", []):
            tag = it.get("tag") or ""
            kind = it.get("kind")
            box = it.get("box")
            if tag == "caption":
                if kind == "plate":
                    plates.append(box)
                elif kind == "text":
                    texts.append(box)
                    words.append(it.get("text") or "")
            elif tag == "number" and kind == "text":
                numbers.append((it.get("text") or "", tuple(box), t))
            elif tag == "panel":
                panels.append(box)
            elif tag == "strike":
                strikes.append(box)
        if words:
            lines.append((t, " ".join(words)))

    band = _union(plates) or _union(texts)
    seen = {}
    for text, box, t in numbers:
        seen.setdefault((text, box), t)
    number_rects = [{"text": k[0], "rect": list(k[1]), "t": round(v, 2)} for k, v in seen.items()]

    step = 0.2
    if len(frames) > 1:
        step = round(float(frames[1]["t"]) - float(frames[0]["t"]), 3) or 0.2
    runs = []
    for t, line in lines:
        if runs and runs[-1]["text"] == line:
            runs[-1]["t1"] = round(t + step, 2)
        else:
            runs.append({"t0": round(t, 2), "t1": round(t + step, 2), "text": line})

    panel = _union(panels)
    strike = _union(strikes)
    return {
        "panel_rect": panel,
        "caption_band_x0": band[0] if band else None,
        "caption_band_x1": band[2] if band else None,
        "caption_band_y0": band[1] if band else None,
        "caption_band_y1": band[3] if band else None,
        "number_rects": number_rects,
        "strike_x": [strike[0], strike[2]] if strike else None,
        "strike_y": [strike[1], strike[3]] if strike else None,
        "captions": runs,
    }


def write(out_path, frames, fps, size):
    """Write <film>-cues.json beside the mp4. Returns (path, real fields, null fields)."""
    geo = derive(frames)
    doc = {
        "film": os.path.splitext(os.path.basename(out_path))[0],
        "file": os.path.basename(out_path),
        "md5": md5(out_path),
        "duration": duration(out_path),
        "fps": fps,
        "size": [int(size[0]), int(size[1])],
        "geometry_source": ("written by the render from the boxes it drew, sampled every "
                            f"{len(frames)} frames of the finished film"),
    }
    doc.update(geo)
    GEO = ("panel_rect", "caption_band_x0", "caption_band_x1", "caption_band_y0", "caption_band_y1",
           "number_rects", "strike_x", "strike_y", "captions")
    nulls = sorted(k for k in GEO if doc[k] is None or doc[k] == [])
    doc["null_fields"] = nulls
    dest = os.path.splitext(out_path)[0] + "-cues.json"
    with open(dest, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    real = [k for k in GEO if k not in nulls]
    return dest, real, nulls
