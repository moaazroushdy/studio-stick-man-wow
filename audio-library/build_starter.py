#!/usr/bin/env python3
"""build_starter.py - regenerate the starter audio set that ships with this repo.

    python3 audio-library/build_starter.py

Every file here is synthesised from a sine and a noise generator with a fixed
seed, so it is reproducible and nobody else's recording. The set is dedicated
to the public domain (CC0 1.0); see CREDITS.md and LICENCES.md beside this file.

The films name production library paths (audio/music/..., audio/kenney-.../...).
Those files are not redistributed. aliases.json maps each production path onto a
starter file so a fresh clone renders without hunting for a library. Point
STUDIO_AUDIO_LIB at a real library to use it instead: a resolved file always
wins over an alias.
"""
import os
import subprocess
import wave

import numpy as np

SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "starter")
rng = np.random.default_rng(20261211)


def wav(path, x):
    x = np.clip(x, -1.0, 1.0)
    pcm = (x * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def n(dur):
    return int(round(dur * SR))


def decay(dur, rate):
    t = np.arange(n(dur)) / SR
    return np.exp(-t * rate)


def tone(freq, dur, rate, amp=1.0, phase=0.0):
    t = np.arange(n(dur)) / SR
    return amp * np.sin(2 * np.pi * freq * t + phase) * np.exp(-t * rate)


def noise(dur, rate, amp=1.0, lowpass=0.25):
    """White noise with a one-pole lowpass, so it reads as a texture not a hiss."""
    x = rng.standard_normal(n(dur))
    y = np.zeros_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc += lowpass * (v - acc)
        y[i] = acc
    return amp * y * np.exp(-(np.arange(n(dur)) / SR) * rate)


def pad(dur, freqs, amp=0.22):
    t = np.arange(n(dur)) / SR
    x = np.zeros_like(t)
    for k, f in enumerate(freqs):
        trem = 0.75 + 0.25 * np.sin(2 * np.pi * (0.18 + 0.05 * k) * t + k)
        x += amp * np.sin(2 * np.pi * f * t) * trem / (k + 1.4)
    fade = np.minimum(1.0, np.minimum(t / 1.2, (dur - t) / 1.2))
    return x * np.clip(fade, 0.0, 1.0)


def mix(*parts):
    total = max(len(p) for p in parts)
    out = np.zeros(total)
    for p in parts:
        out[:len(p)] += p
    return out


def build():
    os.makedirs(OUT, exist_ok=True)
    files = {}

    # footsteps: a low body and a short scuff, two variants so a walk does not loop
    for name, body, scuff in (("step-a", 72.0, 0.85), ("step-b", 63.0, 1.15)):
        x = mix(tone(body, 0.14, 26.0, 0.85), noise(0.05, 90.0, 0.30 * scuff, 0.5))
        files[name] = x

    # clicks: interface ticks for a counter or a chip dropping in
    files["click-a"] = mix(tone(1500.0, 0.05, 120.0, 0.7), noise(0.012, 400.0, 0.25, 0.6))
    files["click-b"] = mix(tone(1900.0, 0.04, 150.0, 0.6), noise(0.010, 500.0, 0.20, 0.6))

    # impacts: one soft, one woody, for a verdict landing
    files["thud-soft"] = mix(tone(110.0, 0.26, 18.0, 0.9), noise(0.06, 60.0, 0.25, 0.35))
    files["thud-wood"] = mix(tone(170.0, 0.30, 15.0, 0.8),
                             tone(240.0, 0.22, 22.0, 0.4),
                             noise(0.03, 220.0, 0.35, 0.7))

    # confirmation: two rising notes
    files["confirm"] = mix(tone(880.0, 0.10, 26.0, 0.55), tone(1320.0, 0.16, 20.0, 0.45))

    # bed: 25 s of slow pad with a soft pulse on the half second
    dur = 25.0
    bed = pad(dur, (110.0, 164.81, 220.0, 329.63), amp=0.20)
    kick = tone(48.0, 0.12, 34.0, 0.12)
    for i in range(int(dur / 0.5)):
        i0 = int(i * 0.5 * SR)
        seg = kick[:max(0, len(bed) - i0)]
        bed[i0:i0 + len(seg)] += seg
    files["bed-120bpm"] = bed

    for name, x in files.items():
        raw = os.path.join(OUT, name + ".wav")
        wav(raw, x)
        if name.startswith("bed"):
            enc = os.path.join(OUT, name + ".mp3")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-c:a", "libmp3lame",
                            "-q:a", "4", enc], check=True)
        else:
            enc = os.path.join(OUT, name + ".ogg")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-c:a", "libvorbis",
                            "-q:a", "3", enc], check=True)
        os.remove(raw)
        print(f"{os.path.relpath(enc, HERE):<28} {os.path.getsize(enc):>7} bytes")


if __name__ == "__main__":
    build()
