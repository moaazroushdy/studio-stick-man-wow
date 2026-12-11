#!/usr/bin/env python3
"""voice.py - neural TTS voiceover + deterministic word-boundary alignment using edge-tts.
Supports Egyptian Arabic (ar-EG-SalmaNeural / ar-EG-ShakirNeural) and English voices,
enforcing <= 1.08x rate cap and outputting WAV + <out>.words.json for synced captions.
"""
import argparse
import asyncio
import json
import os
import subprocess
import sys
from pathlib import Path

VOICES = {
    "ar": "ar-EG-ShakirNeural",
    "ar_f": "ar-EG-SalmaNeural",
    "en": "en-US-AndrewNeural",
    "en_f": "en-US-JennyNeural",
}


async def _synth_async(text, voice, mp3_path, rate="+0%", pitch="+0Hz"):
    try:
        import edge_tts  # type: ignore
    except ImportError as exc:
        raise RuntimeError("edge-tts is not installed. Run: pip install edge-tts") from exc

    comm = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch, boundary="WordBoundary")
    words = []
    with open(mp3_path, "wb") as fh:
        async for chunk in comm.stream():
            ctype = chunk.get("type")
            if ctype == "audio":
                fh.write(chunk["data"])
            elif ctype == "WordBoundary":
                t0 = float(chunk["offset"]) / 10_000_000.0
                dur = float(chunk["duration"]) / 10_000_000.0
                words.append({
                    "word": chunk.get("text", ""),
                    "t0": round(t0, 3),
                    "t1": round(t0 + dur, 3),
                })
    return words


def synthesize(text, out_wav, lang="ar", rate_pct=0, voice_override=None):
    """Synthesize speech WAV + sidecar .words.json, refusing speedups > +8% (1.08x cap)."""
    if rate_pct > 8:
        raise ValueError(f"voice speed +{rate_pct}% violates 1.08x (<= +8%) ceiling; trim script instead")
    rate_str = f"{rate_pct:+d}%"
    voice = voice_override or VOICES.get(lang, VOICES["en"])
    out_wav = str(out_wav)
    os.makedirs(os.path.dirname(os.path.abspath(out_wav)), exist_ok=True)
    mp3_tmp = out_wav + ".raw_vo.mp3"  # never reuse the out path itself
    words = asyncio.run(_synth_async(text, voice, mp3_tmp, rate=rate_str))
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", mp3_tmp, "-ac", "2", "-ar", "44100",
         "-af", "loudnorm=I=-16.7:TP=-1.5:LRA=9", out_wav],
        check=True,
    )
    if os.path.exists(mp3_tmp):
        os.remove(mp3_tmp)
    words_path = os.path.splitext(out_wav)[0] + ".words.json"
    Path(words_path).write_text(json.dumps({"voice": voice, "rate": rate_str, "words": words},
                                           ensure_ascii=False, indent=1), encoding="utf-8")
    return out_wav, words_path, words


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lang", default="ar", choices=tuple(VOICES.keys()))
    ap.add_argument("--rate-pct", type=int, default=0, help="Must stay <= 8 (+8%% = 1.08x max)")
    ap.add_argument("--voice", default=None)
    a = ap.parse_args()
    wav, wp, words = synthesize(a.text, a.out, lang=a.lang, rate_pct=a.rate_pct, voice_override=a.voice)
    print(f"VO written: {wav} ({len(words)} word boundaries -> {wp})")


if __name__ == "__main__":
    main()
