"""synth_audio.py - 100% original procedural music beds and material foley in pure NumPy.
Generates copyright-free deterministic WAV stems so every studio film passes -14 LUFS and
originality requirements without depending on third-party audio downloads.
"""
import math
import os
import wave
from pathlib import Path
import numpy as np

SR = 44100


def _save_stereo(path, mono_or_stereo):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    arr = np.asarray(mono_or_stereo, dtype=np.float32)
    if arr.ndim == 1:
        arr = np.stack([arr, arr], axis=0)
    peak = float(np.max(np.abs(arr))) or 1.0
    if peak > 0.96:
        arr = arr * (0.96 / peak)
    pcm = (np.clip(arr.T, -1.0, 1.0) * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())
    return str(path)


def synth_groove_bed(path, duration=16.0, bpm=124.0, style="pop_funk"):
    """Generate a punchy original stereo rhythm bed aligned strictly to BPM."""
    n = int(round(duration * SR))
    t = np.arange(n, dtype=np.float32) / SR
    beat_dur = 60.0 / bpm
    rng = np.random.default_rng(42)

    # Chord progression in A minor / Dorian (uplifting drive)
    roots = [110.0, 98.0, 130.81, 146.83]  # A2, G2, C3, D3
    bar_idx = np.floor(t / (beat_dur * 4.0)).astype(np.int32) % len(roots)
    bass_freq = np.array([roots[i] for i in bar_idx], dtype=np.float32)

    beat_pos = (t / beat_dur) % 1.0
    kick_env = np.exp(-beat_pos * 18.0)
    kick = np.sin(2.0 * np.pi * (46.0 + 70.0 * np.exp(-beat_pos * 34.0)) * (beat_pos * beat_dur)) * kick_env

    # Offbeat hi-hat / shaker pulse
    half_pos = (t / (beat_dur * 0.5)) % 1.0
    hat = rng.normal(0.0, 1.0, n).astype(np.float32) * np.exp(-half_pos * 28.0) * 0.14

    # Plucky rhythmic bass + harmonic pad
    sub_pos = (t / (beat_dur * 0.5)) % 1.0
    bass_env = np.exp(-sub_pos * 7.5)
    bass = (0.65 * np.sin(2.0 * np.pi * bass_freq * t) +
            0.25 * np.sin(4.0 * np.pi * bass_freq * t)) * bass_env * 0.42

    # Warm stereo pad & arpeggiator highlight
    arp_step = np.floor(t / (beat_dur * 0.25)).astype(np.int32) % 4
    arp_mult = np.array([2.0, 2.5, 3.0, 4.0], dtype=np.float32)[arp_step]
    arp_pos = (t / (beat_dur * 0.25)) % 1.0
    arp = np.sin(2.0 * np.pi * (bass_freq * arp_mult) * t) * np.exp(-arp_pos * 9.0) * 0.16

    left = 0.55 * kick + 0.85 * bass + 0.70 * hat + 0.90 * arp
    right = 0.55 * kick + 0.85 * bass + 0.90 * hat + 0.70 * np.roll(arp, 140)
    if style == "tense":
        left = 0.45 * kick + 0.90 * bass + 0.45 * hat
        right = left * 0.95
    return _save_stereo(path, np.stack([left, right], axis=0))


def synth_foley_pack(out_dir):
    """Synthesize clean material foley WAVs and return a dict of absolute paths."""
    d = Path(out_dir)
    d.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(7)

    # 1. Lightbulb idea ding
    dur_d = 0.65
    t_d = np.arange(int(dur_d * SR), dtype=np.float32) / SR
    ding = (0.60 * np.sin(2 * np.pi * 1318.5 * t_d) * np.exp(-t_d * 6.5) +
            0.30 * np.sin(2 * np.pi * 2637.0 * t_d) * np.exp(-t_d * 10.0) +
            0.15 * np.sin(2 * np.pi * 3951.0 * t_d) * np.exp(-t_d * 14.0))
    p_ding = _save_stereo(d / "ding.wav", ding)

    # 2. Heavy thud / impact
    dur_t = 0.35
    t_t = np.arange(int(dur_t * SR), dtype=np.float32) / SR
    thud = (np.sin(2 * np.pi * (55.0 + 95.0 * np.exp(-t_t * 28.0)) * t_t) * np.exp(-t_t * 14.0) +
            rng.normal(0.0, 0.15, len(t_t)).astype(np.float32) * np.exp(-t_t * 36.0))
    p_thud = _save_stereo(d / "thud.wav", thud)

    # 3. Wood creak / slot
    dur_w = 0.28
    t_w = np.arange(int(dur_w * SR), dtype=np.float32) / SR
    wood = (0.55 * np.sin(2 * np.pi * 210.0 * t_w) * np.exp(-t_w * 19.0) +
            0.35 * np.sin(2 * np.pi * 435.0 * t_w) * np.exp(-t_w * 26.0))
    p_wood = _save_stereo(d / "wood.wav", wood)

    # 4. Crisp footstep / click
    dur_c = 0.12
    t_c = np.arange(int(dur_c * SR), dtype=np.float32) / SR
    step = (0.5 * np.sin(2 * np.pi * 165.0 * t_c) * np.exp(-t_c * 38.0) +
            rng.normal(0.0, 0.25, len(t_c)).astype(np.float32) * np.exp(-t_c * 52.0))
    p_step = _save_stereo(d / "step.wav", step)

    # 5. Verdict / confirmation chime
    dur_o = 0.75
    t_o = np.arange(int(dur_o * SR), dtype=np.float32) / SR
    ok = (0.45 * np.sin(2 * np.pi * 523.25 * t_o) * np.exp(-t_o * 5.0) +
          0.45 * np.sin(2 * np.pi * 659.25 * np.maximum(0.0, t_o - 0.06)) * (t_o >= 0.06) * np.exp(-np.maximum(0.0, t_o - 0.06) * 5.0) +
          0.55 * np.sin(2 * np.pi * 783.99 * np.maximum(0.0, t_o - 0.12)) * (t_o >= 0.12) * np.exp(-np.maximum(0.0, t_o - 0.12) * 4.5))
    p_ok = _save_stereo(d / "ok.wav", ok)

    return {
        "ding": p_ding,
        "thud": p_thud,
        "wood": p_wood,
        "step": p_step,
        "ok": p_ok,
    }
