---
name: voice-and-captions-sync
description: Generate neural voiceover audio with word-boundary timestamps using edge-tts (Egyptian Arabic and English), auto-duck background music, enforce the 1.08x maximum voice speed ceiling, and render RTL-correct highlighted captions inside the UI safe zone. Load whenever a short includes narration or spoken word-timed captions.
---
# Voiceover & Word-Timed Caption Sync
Speech and captions share one deterministic timestamp log (`voice.words.json`), eliminating manual guesswork and rushed sped-up audio.

## 1. Synthesis & Timing Rules
- **Tooling:** `build/voice.py` uses `edge-tts` (requires network access to Microsoft's TTS service; offline it fails loudly instead of producing silence) (`Communicate` + `WordBoundary` / `SentenceBoundary` events) requiring zero API key, supporting Egyptian Arabic (`ar-EG-SalmaNeural`, `ar-EG-ShakirNeural`) and English (`en-US-AndrewNeural`, `en-US-JennyNeural`).
- **1.08x Speed Cap:** Never compress or speed up spoken VO past `1.08x` (`rate <= +8%`) to squeeze an over-written sentence into a shot. Trim words or show numbers visually as counters instead.
- **Arabic Cleanliness:** Lint every line against `skills/studio-standard/references/brand-context.md` and `skills/creative-script/references/ar-ai-tells.md` before synthesis; use digits (`100`, `2x`, `13`) and natural Egyptian verbs.

## 2. Mix & Caption Integration
- **VO Dominance:** Normalize VO stem near `-16.7 dBFS`; duck music bed between `-25` and `-31 dBFS` so speech stays `>= +6 dB` above bed+SFX (`LISTEN.md` logs 3 ear-check timestamps).
- **RTL & Safe Zone:** Render Arabic with `libraqm` (`direction="rtl", language="ar"`) or `arabic_reshaper` + `python-bidi` fallback, keep text `<= 32` chars/line, `>= 4.5:1` contrast on a dark plate, and strictly above the bottom 15% YouTube UI band (`y < 1632` at `1080x1920`).

## Lessons from teardowns
- [caption] Keep spoken captions concise (1-5 words per chunk), anchored above the bottom 15% platform UI margin with high-contrast backing and semantic word emphasis synced to delivery. (source: UwMS0J2eTXE, 13383502 views)

## Emotional voice storytelling (2026-12-14)
Mandatory companion: skills/emotional-voice-storytelling/SKILL.md — the
voice reacts with feeling while telling the story: emotion-arc mapping
per beat, character-emotion description while speaking (inner state,
body, breath, pace, pitch, volume, pauses, emphasis), voice-direction
sheet, brain-immersion mechanics, 7/7 QC. Load it at script, plan,
audio and gate stages; its declarations (voice.lane / voice.emotion_arc /
voice.sheet / voice.peak) are gate-checked and undeclared is a refusal.
Silent films carry the same arc through captions, music and foley.
