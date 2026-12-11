"""audio.py - numpy mixer: one bed, foley cues, deliberate silence, -14 LUFS out."""
import json
import os
import subprocess
import wave
from pathlib import Path
import numpy as np

SR = 44100
_BUILD_DIR = Path(__file__).resolve().parent
_STUDIO_DIR = _BUILD_DIR.parent


def _resolve_lib():
    """Find the audio library cross-platform via env var or known studio locations."""
    candidates = [
        os.environ.get("STUDIO_AUDIO_LIB"),
        str(_STUDIO_DIR / "audio-library"),
        str(_STUDIO_DIR / "starter-pack"),
        "/downloads/studio/audio-library",
        "/downloads/studio/repos/stickman-video-director/skills/directing-stickman-videos/assets/b-audio-library",
    ]
    for cand in candidates:
        if cand and os.path.isdir(cand):
            return cand
    return candidates[-1]


LIB = _resolve_lib()


def _resolve_asset(rel):
    """Resolve relative audio path gracefully with or without 'audio/' prefix."""
    p = Path(rel)
    if p.is_absolute() and p.exists():
        return str(p)
    trials = [
        os.path.join(LIB, rel),
        os.path.join(LIB, "audio", rel),
        os.path.join(LIB, rel[6:]) if rel.startswith("audio/") else None,
        os.path.join(str(_STUDIO_DIR / "audio-library"), rel),
        os.path.join(str(_STUDIO_DIR / "audio-library"), rel[6:]) if rel.startswith("audio/") else None,
    ]
    for path in trials:
        if path and os.path.exists(path):
            return path
    alias = _resolve_alias(rel)
    if alias:
        return alias
    raise FileNotFoundError(
        f"audio asset not found: {rel!r} (checked under LIB={LIB!r} and the starter aliases)")


def _resolve_alias(rel):
    """Answer a production-library path with a bundled starter file.

    The production library is not redistributed. audio-library/aliases.json maps
    each path the films ask for onto a synthesised starter file, so a fresh clone
    renders. A real file at the requested path is always found before this runs,
    and STUDIO_AUDIO_LIB pointing at a real library keeps the aliases unused.
    """
    path = _STUDIO_DIR / "audio-library" / "aliases.json"
    if not path.is_file():
        return None
    try:
        mapping = json.loads(path.read_text(encoding="utf-8")).get("map") or {}
    except (OSError, ValueError):
        return None
    target = mapping.get(rel) or mapping.get(rel[6:] if rel.startswith("audio/") else rel)
    if not target:
        return None
    cand = _STUDIO_DIR / "audio-library" / target
    return str(cand) if cand.is_file() else None


def decode(path, sr=SR):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"]
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg decode failed for {path}: {res.stderr.decode(errors='replace')}")
    raw = res.stdout
    a = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).T.copy()
    return a


def load(rel):
    return decode(_resolve_asset(rel))


def place(buf, a, t, gain=1.0, fade=0.01, trim=None):
    i0 = int(t * SR)
    if trim:
        a = a[:, :int(trim * SR)]
    n = a.shape[1]
    if i0 < 0:
        a = a[:, -i0:]
        n = a.shape[1]
        i0 = 0
    if i0 + n > buf.shape[1]:
        n = buf.shape[1] - i0
    if n <= 0:
        return
    seg = a[:, :n] * gain
    f = int(fade * SR)
    if f > 1 and n > 2 * f:
        env = np.ones(n, dtype=np.float32)
        env[:f] = np.linspace(0, 1, f)
        env[-f:] = np.linspace(1, 0, f)
        seg = seg * env
    buf[:, i0:i0 + n] += seg


def env_curve(duration, points):
    """points: [(t, gain), ...] -> per-sample gain curve."""
    n = int(duration * SR)
    xs = np.array([p[0] for p in points], dtype=np.float32)
    ys = np.array([p[1] for p in points], dtype=np.float32)
    return np.interp(np.arange(n) / SR, xs, ys).astype(np.float32)


def write_wav(path, buf):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    x = np.clip(buf.T, -1.0, 1.0)
    pcm = (x * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def loudnorm(src, dst, I=-14.0, TP=-1.5):
    r = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-v", "info", "-i", src,
         "-af", f"loudnorm=I={I}:TP={TP}:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    js = r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1]
    m = json.loads(js)
    af = (
        f"loudnorm=I={I}:TP={TP}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
        f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
    )
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-af", af, "-ar", "44100", dst], check=True)
    return m


def build(duration, music=None, music_points=None, cues=(), out="out/mix.wav", log=True):
    n = int(duration * SR)
    buf = np.zeros((2, n), dtype=np.float32)
    cache = {}

    def _get(rel):
        if rel not in cache:
            cache[rel] = load(rel)
        return cache[rel]

    if music:
        m = _get(music)
        reps = int(np.ceil(n / m.shape[1]))
        m = np.tile(m, (1, reps))[:, :n]
        g = env_curve(duration, music_points or [(0, 0.0), (0.3, 1.0), (duration - 0.5, 1.0), (duration, 0.0)])
        buf += m * g
    for c in cues:
        a = _get(c["f"])
        place(buf, a, c["t"], c.get("g", 1.0), c.get("fade", 0.008), c.get("trim"))
    peak = float(np.max(np.abs(buf))) or 1.0
    buf = buf / max(1.0, peak / 0.95)
    raw = out.replace(".wav", "_raw.wav")
    write_wav(raw, buf)
    m = loudnorm(raw, out)
    if log:
        print(f"{out}  in={m['input_i']} LUFS -> -14  peak={m['input_tp']} dBTP")
    return out