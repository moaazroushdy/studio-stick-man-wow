---
name: narration-measured-cuts
description: Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repeats picture or dialogue, 10-25s narration blocks against 5-15s original-audio peaks, reaction/empty-shot B-roll under voiceover, channel isolation, whole-script continuous TTS with a separate spoken_text pronunciation layer, cuts on measured voice duration never time-stretch, and hard-error vs review-hint QC.
---

# Narration Measured Cuts

Consolidated 2026-12-17 from the awesome-video-skills study
(editing-music MERGE row zenstory-ai/video-recap-skills, MIT;
shorts-story voice merges). Original writing; rules re-expressed,
no code or text copied.

## Attribution and licence boundary
- zenstory-ai/video-recap-skills (MIT): watch-first narration,
  voice/picture division, spoken_text layer, measured-duration cuts,
  tiered QC, reference teardown.
- DeaglePC/Aria merge: emotion-tagged narration, export checks.
- louisedesadeleer/cut-video merge: preserve laughs/comic pauses.
- NOASSERTION/AGPL sources in the study contribute no code here.

## 1. Watch before writing
Build timestamped frame contact-sheets of the source/material and
read them before drafting narration. Write against what the picture
already says: narration adds inner state, cause, stakes, or the
fact the frame cannot show. If a line merely describes the visible
action, delete it or replace it with subtext (emotional-voice
Gaiman rule, unchanged).

## 2. Block structure
- Narration blocks of roughly 10-25s, alternating with 5-15s
  original-audio peaks (dialogue, ambient, music) that are allowed
  to play without voiceover. Ranges are planning defaults labelled
  [ASSUMPTION] per format, tuned by retention data, never presented
  as measured law.
- Under voiceover, prefer reaction shots and empty/establishing
  shots over busy action the viewer must also parse.
- One emotion turn per block; arc declared in the shot table
  (agent-storyboard-gate) with one peak.

## 3. spoken_text layer (pronunciation contract)
Every line carries two strings:
```json
{"display_text":"<what captions show>","spoken_text":"<what TTS says>",
 "emotion":"defiance:9","emphasis":"<one word>"}
```
spoken_text carries selective tashkeel / phonetic respelling,
separated numbers, and pause marks; display_text stays clean.
Arabic: egyptian-golden-announcer + arabic-ai-voice-pronunciation
rules govern spoken_text; garbled pronunciation vetoes the film.
Emotion tags travel with the line into TTS direction, never as
visible caption text.

## 4. Record whole, cut on measured duration
- Synthesise/record the whole script continuously so prosody flows
  across lines; do not stitch isolated sentences and hope.
- Measure the real duration of each voiced block, then cut picture
  to the measured voice. Never time-stretch voice to fit a
  pre-decided picture length; re-plan the shot or re-voice the line.
- Channel isolation: original dialogue/ambient and narration live
  on separate stems so original voice never bleeds under narration;
  ducking is measured, not guessed.
- Tightening removes silences/ums/dead air but preserves laughs,
  comic pauses, and the budgeted silence before the peak.

## 5. Tiered QC (hard error vs review hint)
Hard errors (block ship): narration repeats picture/dialogue,
spoken line missing or garbled, voice stretched, bleed under
narration, caption outside safe zone, Arabic veto failures.
Review hints (human judges): block slightly long, B-roll busier
than ideal, emphasis choice debatable. Hints never silently become
passes, and hard errors never downgrade to hints to ship on time.

## 6. Reference teardown
When imitating a proven narration format: extract block lengths,
voice/picture division, and peak placement as structure; write
original lines for our subject. Structure-not-footage and
genuine-addition rules unchanged.

## 7. Gate
Shot table + spoken_text sheet + measured durations are declared
before render. Studio gate, emotional-voice 7/7, Arabic veto,
persona, and viral-probability gates unchanged.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **narration-measured-cuts** — Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repeats picture or dialogue, 10-25s narration blocks against 5-15s original
- **Candidates:** generate diverse edit/transition candidates differing by cut point, motion direction, sound bridge, rhythm, and information reveal; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** comprehension 25, retention/state change 25, continuity 20, emotion 15, technical cleanliness 15.
- **Hard gates:** no still/dead gap beyond format limit; cuts on meaning/beat; no confusing camera chaos; captions/audio stay synced.
- **Evidence:** frame strip around cuts, motion QA, loudness/sync checks, muted and sound-on review; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** watch the full sequence for rhythm, fatigue, and payoff timing; then run the repo final-whole climb before ship/publish.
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
