---
name: sound-and-music
description: Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when a film feels cheap, flat or exhausting. It owns the cue map, the -14 LUFS aim and the rule that sound leads the cut.
---
# Sound and music
Sound is half the film. In a muted-first format it is still the half that makes the picture feel real: a box that lands without a thud looks like a shape moving.
Contributes to studio-standard: gate G4, factors A1-A11.
## 1. Three layers, always
| Layer | Job | Level |
|---|---|---|
| Bed (music or pulse) | continuity, energy, the film's pulse | 18-20dB under the primary element |
| Foley | proof of contact: landings, grabs, doors, paper, clicks | 6dB under the primary element |
| Punctuation | one accent at the turn or the payoff: a hit, a riser, a bell | at or just above foley, once |
A film with only a bed feels like a slideshow. A film with foley and no bed feels like a demo. A film with no silence feels like an advert.
## 2. The cue map comes before the mix
Write the cue map from the animation's action timestamps, not from taste:
``
t=0.00  bed in (soft), 0.3s fade
t=0.85  foley: metal clank (the bad event lands)
t=2.50  foley: three pile thuds (0.18s apart)
t=5.00  bed ducks to -inf, room tone only    <- the silence
t=5.60  foley: one drip
t=7.50  foley: door slide, then a soft servo
t=10.0  bed returns at full, one hit on the restart
t=13.0  bed out over 0.6s, last frame holds
``
Rules:
- **Sound starts 10-20ms before the visual** it belongs to. The brain expects it.
- **Every visible contact gets a sound**, and it is the material the thing is made of: wood, metal, paper, cloth, water.
- **At least one real silence** (0.4s or more, bed ducked to nothing) before the turn or the payoff. The first sound after it is the most important sound in the film.
- **Two sound-led transitions**: bring the next scene's sound in early, or let the last scene's sound run over the cut.
- **Do not put a pop on every caption.** Two or three accents per film, on meaning.
## 3. Mix numbers
- Integrated loudness: **about -14 LUFS**, true peak **≤ -1 dBTP**. That -14 is the observed point where YouTube turns loud audio down, not a published target: YouTube publishes no loudness figure at all (support.google.com/youtube/answer/16619284 describes automatic audio enhancement without a number), and independent measurements of the turn-down converge on about -14. Quiet audio is left alone, so mastering louder than -14 buys nothing and costs the peaks. Anyone quoting a platform number here is quoting an observation, and this record says which it is.
- Measure with `ffmpeg -af loudnorm=print_format=json` on the final mix, two-pass if the first pass is off by more than 1 LU.
- Music under speech or under the caption's reading level: **18-20dB** below.
- Foley: **6dB** below the primary element; a single impact may touch the primary for one frame, no more.
- Mono compatibility: the mix must survive a phone speaker. Check that nothing important lives only in a wide stereo field.
## 4. Choosing the music
- Match the tempo to the cut rhythm: 90-110 BPM for explainers, 120-140 for energetic.
- Instrumental only when there is speech. No lyrics competing with captions.
- A bed that loops must loop seamlessly; if it cannot, cut it to length with a musical ending rather than a fade in the middle of a phrase.
- One track per film. Two tracks is a montage, and a 30s film is not a montage.
## 5. Rights
Every audio file gets a line in `CREDITS.md`: title, author, licence, source URL, and whether it was modified. CC0 needs no credit but is still recorded. CC-BY needs the credit line exactly as the licence asks. A film without its credits file is not deliverable.
## 6. Your check
- Cue map exists and matches the animation's action times within 1 frame.
- Three layers present; at least one silence; two sound-led transitions.
- Measured -14 LUFS ±1 and peak ≤ -1 dBTP, numbers recorded.
- Listened to at phone speaker level, full length, with no clipping, no seam, no pop fatigue.
- Every file credited.
Hands the mixed audio and the cue map to qa-gate, and the beat grid to edit-and-rhythm so cuts can land on it.
## 7. Mix by numbers, 1.08x VO cap & LISTEN.md (when voiceover is present)
Because automated pipelines cannot hear, measure audio stems numerically:
- **Voice-over dominance:** When VO exists, normalize VO near `-16.7 ± 2.0 dBFS`, keep music bed between `-25` and `-31 dBFS` (~10 dB below VO with sidechain ducking + ~2.5 kHz EQ carve), and enforce `>= +6 dB` word clarity above combined bed+SFX (`>= +5 dB` for quiet words).
- **1.08x speed ceiling:** Never speed up spoken VO past `1.08x` to fit a visual shot. Trim script words or display numbers visually on screen instead.
- **True silent gaps:** Silence beats before a payoff must drop bed and SFX to true silence, never faint residual noise.
- **LISTEN.md:** Every build writes `LISTEN.md` listing 3 exact timestamps (opening cue, pre-turn silence + hit, payoff resolution) for a mandatory human ear check.

## Lessons from teardowns
- [sound] Maintain consistent bed energy under pacing, carving space before payoff transitions rather than letting competing tracks clash. (source: AgsHs9AnKvk, 36M views)
- [sound-and-music] Transcripts are cached as .srt next to the output and reused when newer than the source; an empty cache is deleted and the source is re-transcribed, never trusted. (source: ai-shorts-gen, 2026-12-11)
- [sound] Put the music beat drop on the turning point: the mid-video twist or time jump lands on a drop, so the ear marks the escalation the eye is watching; a drop anywhere else is decoration. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)
- [sound] Zero narration is a distribution feature: body language, live counters and single-word trait tags carry the information and one music track carries the emotion, so the film crosses language borders with no dubbing and no subtitles. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)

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

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **sound-and-music** — Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when a film feels cheap, flat or exhausting. It owns the cue map, the -14 L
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
