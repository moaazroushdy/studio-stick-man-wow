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

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **audio-synthesis-foley** — Procedurally synthesize 100% original music beds pop-funk, synthwave, tense pulse and material foley wood creaks, heavy thuds, lightbulb dings, wheel rolls, water splashes, confirmation chimes in pure NumPy so every rend
- **Candidates:** generate diverse voice/audio candidates differing by performer/voice, emotion direction, pace, pause map, music/SFX, and mix; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** intelligibility 30, emotion fit 25, dialect/pronunciation 20, rhythm 15, mix/loudness 10.
- **Hard gates:** Egyptian dialect where required; no meaning-changing pronunciation error; gender/character match; no music unless ordered/appropriate.
- **Evidence:** hardest-line audition, transcribe-back, loudness/true-peak, first-3s and closing listen; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check voice against picture beats, captions, emotion arc, and ending; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
