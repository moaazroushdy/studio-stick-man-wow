---
name: audio-synthesis-foley
description: Procedurally synthesize 100% original music beds (pop-funk, synthwave, tense pulse) and material foley (wood creaks, heavy thuds, lightbulb dings, wheel rolls, water splashes, confirmation chimes) in pure NumPy so every render is copyright-safe, self-contained, and passes -14 LUFS loudness gates without external asset dependencies.
---
# Procedural Audio & Foley Synthesis
Under YouTube's originality rules and clean open-source distribution, every film must be able to generate its own copyright-free soundtrack and contact foley deterministically from Python.

## 1. Three-Layer Procedural Mix (`build/synth_audio.py` + `build/audio.py`)
1. **Original Rhythmic Bed:** Synthesize bass groove, kick/snare envelope transients, warm chord pads, and arpeggiated pulses aligned to the film's exact `BPM` and `BEATS` grid so cuts and counter ticks lock musically.
2. **Material Foley Cues:** Generate deterministic stereo foley matching prop material (`wood` filtered impulse + resonant body, `ding` harmonic bell partials, `roll` low rumble + wooden rattle, `thud` sub-bass decay) placed `-10..20ms` before visual impact.
3. **Silence & Loudness Gate:** Carve deliberate `>= 0.4s` bed ducks right before the turn/verdict, then normalize via `audio.py` two-pass `ffmpeg loudnorm` to `-14.0 LUFS` and `<= -1.5 dBTP` with zero clipping.

## 2. Reproducibility & Licensing
- Every synthesized asset uses deterministic math (seeded PRNG + fixed `SR = 44100`), requires zero third-party copyright attribution, and runs cleanly on any fresh clone.

## Lessons from teardowns
- [sound] Sync rhythmic musical pulse and contact foley directly to picture beats while ducking before payoff transitions, normalizing final output to -14 LUFS without clipping. (source: AgsHs9AnKvk, 36485928 views)

## Emotional voice storytelling (2026-12-14)
Mandatory companion: skills/emotional-voice-storytelling/SKILL.md — the
voice reacts with feeling while telling the story: emotion-arc mapping
per beat, character-emotion description while speaking (inner state,
body, breath, pace, pitch, volume, pauses, emphasis), voice-direction
sheet, brain-immersion mechanics, 7/7 QC. Load it at script, plan,
audio and gate stages; its declarations (voice.lane / voice.emotion_arc /
voice.sheet / voice.peak) are gate-checked and undeclared is a refusal.
Silent films carry the same arc through captions, music and foley.
