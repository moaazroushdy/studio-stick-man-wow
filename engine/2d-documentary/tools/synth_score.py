#!/usr/bin/env python3
"""The score for the four-tunnel film, synthesised: no samples, no library.

120 bpm, A minor. Kick on every beat, a bass line per bar, a pad chord per bar, hats on the eighths,
and a filter-swept noise burst wherever a fist lands on rock. From 28 s the pad opens into the cavern
bloom. Deterministic: the same seed gives the same wav.
"""
import sys, wave, numpy as np

SR = 44100
DUR = 32.0
N = int(SR * DUR)
rng = np.random.default_rng(7)
t = np.arange(N) / SR
mix = np.zeros(N)

def add(sig, at):
    i = int(at * SR)
    n = min(len(sig), N - i)
    if n > 0:
        mix[i:i + n] += sig[:n]

def env(n, a=0.005, d=0.25):
    e = np.ones(n)
    na, nd = max(1, int(a * SR)), max(1, int(d * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nd:] *= np.linspace(1, 0, nd)
    return e

# Kick: a pitch-dropping sine.
def kick():
    n = int(0.34 * SR)
    f = np.linspace(120, 44, n)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-np.arange(n) / (0.09 * SR))
    return s

# Snare/clap on the backbeat.
def snare():
    n = int(0.18 * SR)
    noise = rng.standard_normal(n) * np.exp(-np.arange(n) / (0.05 * SR))
    return 0.5 * noise + 0.3 * np.sin(2 * np.pi * 180 * np.arange(n) / SR) * np.exp(-np.arange(n) / (0.06 * SR))

def hat():
    n = int(0.05 * SR)
    return rng.standard_normal(n) * np.exp(-np.arange(n) / (0.012 * SR)) * 0.28

def saw(f, n, detune=0.0):
    ph = (np.arange(n) * (f * (1 + detune)) / SR) % 1.0
    return 2 * ph - 1

def bass(f, dur):
    n = int(dur * SR)
    s = 0.6 * saw(f, n) + 0.25 * np.sin(2 * np.pi * f * np.arange(n) / SR)
    return s * env(n, 0.004, 0.08) * 0.5

def pad(freqs, dur, level=0.16):
    n = int(dur * SR)
    s = np.zeros(n)
    for f in freqs:
        s += saw(f, n, 0.004) + saw(f, n, -0.004)
    s /= max(1, len(freqs) * 2)
    e = np.ones(n)
    a = int(0.5 * SR)
    e[:a] = np.linspace(0, 1, a)
    e[-int(0.4 * SR):] *= np.linspace(1, 0, int(0.4 * SR))
    return s * e * level

# Rock impact: a filtered noise crunch with a thump under it.
def impact():
    n = int(0.5 * SR)
    noise = rng.standard_normal(n)
    k = np.hanning(24)
    noise = np.convolve(noise, k / k.sum(), mode="same")
    thump = np.sin(2 * np.pi * 62 * np.arange(n) / SR) * np.exp(-np.arange(n) / (0.1 * SR))
    return (0.7 * noise * np.exp(-np.arange(n) / (0.16 * SR)) + 0.5 * thump) * 0.55

BEAT = 0.5
BAR = 4 * BEAT
CHORDS = [[220.0, 261.63, 329.63], [196.0, 246.94, 293.66], [174.61, 220.0, 261.63], [164.81, 207.65, 246.94]]
ROOTS = [55.0, 49.0, 43.65, 41.2]

for b in range(int(DUR / BEAT)):
    at = b * BEAT
    add(kick(), at)
    if b % 2 == 1:
        add(snare(), at)
    add(hat(), at + BEAT / 2)

bar_i = 0
at = 0.0
while at < DUR - 0.1:
    add(pad(CHORDS[bar_i % 4], BAR, 0.14), at)
    for k in range(4):
        add(bass(ROOTS[bar_i % 4] * (2 if k % 2 else 1), 0.34), at + k * BEAT)
    bar_i += 1
    at += BAR

# Fists on rock: panel 1 from 18 s to 28 s, and a slower run in the other panels.
for i in range(20):
    add(impact(), 18.0 + i * 0.5 + 0.06 * (i % 3))
for i in range(8):
    add(impact() * 0.35, 2.0 + i * 4.0)

# The cavern bloom: a bright cluster that opens when the diamond comes out.
n = int(4.2 * SR)
tt = np.arange(n) / SR
bloom = np.zeros(n)
for f in (523.25, 659.25, 783.99, 1046.5):
    bloom += np.sin(2 * np.pi * f * tt) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.7 * tt))
bloom = bloom / 4 * np.exp(-tt / 2.2) * np.minimum(1, tt / 0.6) * 0.35
add(bloom, 27.8)

mix = np.tanh(mix * 1.15)
mix /= max(1e-9, np.abs(mix).max())
mix *= 0.89
stereo = np.stack([mix, np.roll(mix, 220)], axis=1)
pcm = (stereo * 32767).astype("<i2")
out = sys.argv[1] if len(sys.argv) > 1 else "out/score.wav"
with wave.open(out, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print(out, f"{DUR}s")
