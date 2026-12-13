"""The encode setting, read from ENCODING.md, and the size it produces, reported and never gated.

The setting lives in exactly one place - the json block in ENCODING.md - and this module reads it
rather than holding its own copy. Written 13 Dec 2026 after a pace constant was found governing every
format from a number derived for one: a number quoted in two files drifts, and the second copy is
always the one that is wrong.

A 15 MiB cap lived in that block and in a refusal here for a few hours on 13 Dec 2026. It was removed
the same day because it could not say who set it: no platform, no measurement, no person, and no rule
in the library behind it. A threshold that refuses films and cannot name its source is the fault this
lane keeps recording, and law 5 forbids an unsourced number on screen. What replaces it is report():
the size and duration of every encoded film, printed with no threshold attached. If a delivery limit
ever bites it will bite as a failed send, and that is an event worth citing instead of a remembered
figure.
"""
import json
import re
import subprocess
from pathlib import Path

DOC = Path(__file__).resolve().parent.parent / "ENCODING.md"


def setting():
    text = DOC.read_text(encoding="utf-8")
    m = re.search(r"```json\s*(\{.*?\})\s*```", text, re.S)
    if not m:
        raise SystemExit(f"refused: {DOC} carries no json setting block, so the encode cannot be read")
    return json.loads(m.group(1))


def video_cmd(src, dst):
    v = setting()["video"]
    return ["ffmpeg", "-y", "-v", "error", "-i", src,
            "-c:v", v["codec"], "-profile:v", v["profile"], "-pix_fmt", v["pix_fmt"],
            "-crf", str(v["crf"]), "-maxrate", v["maxrate"], "-bufsize", v["bufsize"],
            "-preset", v["preset"], "-an", dst]


def mux_cmd(video, audio_src, dst):
    a = setting()["audio"]
    return ["ffmpeg", "-y", "-v", "error", "-i", video, "-i", audio_src,
            "-map", "0:v", "-map", "1:a", "-c:v", "copy",
            "-af", f"loudnorm={a['loudnorm']}", "-c:a", a["codec"], "-b:a", a["bitrate"],
            "-ar", str(a["rate"]), "-shortest", "-movflags", "+faststart", dst]


def duration(path):
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=nw=1:nk=1", str(path)],
            capture_output=True, text=True, check=True).stdout.strip()
        return round(float(out), 2)
    except Exception as e:
        raise SystemExit(f"refused: cannot read the duration of {path}: {e}")


def report(path):
    """The encoded size and duration. Reported on every film; no threshold, by design."""
    p = Path(path)
    if not p.exists():
        raise SystemExit(f"refused: no file at {path}")
    b = p.stat().st_size
    return {"file": str(p), "bytes": b, "mib": round(b / 1048576.0, 2), "duration_s": duration(p)}


if __name__ == "__main__":
    import sys
    print(json.dumps(setting(), ensure_ascii=False, indent=1))
    if len(sys.argv) > 1:
        print(json.dumps(report(sys.argv[1]), ensure_ascii=False, indent=1))
