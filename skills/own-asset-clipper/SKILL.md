---
name: own-asset-clipper
description: Clip Moaaz's OWN long assets (Rih film, documentaries, explainers, long ads, podcasts he owns) into standalone Shorts - local transcription with word timestamps, five-dimension segment scoring, human approval table, boundary snapping to word/sentence/silence, face/active-speaker aware reframing, word-exact captions in safe zones, and a genuine-addition check. Rights-owned or licensed material only; never a re-upload evasion tool.
---

# Own-Asset Clipper

Consolidated 2026-12-17 from the awesome-video-skills study
(shorts-story + editing-music, ADOPT+MERGE rows). Original writing;
no code copied.

## Attribution and licence boundary
- ghost1412/shorts-generator (MIT): long-to-Shorts lane, local
  Whisper, face tracking, active-speaker cuts, captioned 9:16.
- AgriciDaniel/claude-shorts (MIT): segment scoring, approval table,
  boundary snapping, platform encodes.
- openclaw-easy/ViralMint (AGPL-3.0) and dedup/remix evasion tools:
  rejected - no code, and evasion of originality detection is banned
  outright. Popost-style link-remake (NOASSERTION): idea only, and
  only for structure study, never footage reuse.

## 1. Rights gate (first, blocking)
Source must be owned by Moaaz or explicitly licensed for Shorts
reuse. Record source, rights basis, and original publish date.
Clipping someone else's long video into "our" Short is refused;
mining others' proven Shorts stays in the idea/teardown lane
(structure, never footage), per genuine-addition policy.

## 2. Transcribe and segment
- Local transcription with word-level timestamps (no upload of
  unreleased material to a third party without approval).
- Detect content type per segment (story beat, explanation, payoff,
  joke, claim) before scoring; a payoff without its setup scores
  low on standalone clarity no matter how strong it sounds.
- Candidate segments start at tension, not setup (legendary-viral-
  shorts shortform-clipping rule, unchanged).

## 3. Score, then approve (never auto-publish)
Five dimensions, each 0-2, written beside the candidate:
hook, coherence, emotion, value, payoff. Plus standalone clarity
as a veto: if a cold viewer cannot follow it, it does not ship.
Candidates go into an approval table (start, end, score, hook text,
title) and a human/agent reviewer approves rows before encoding.
LLM scores are hypotheses for ranking, never evidence of virality;
viral-probability gate still applies to the finished clip.

## 4. Boundary snapping
Snap in/out points to word, sentence, or silence boundaries - never
mid-word, never cutting a breath that carries emotion. Preserve
laughs and comic pauses when tightening (study merge:
louisedesadeleer pause-preservation). Re-check the first 1.5s after
snapping: the hook must survive the snap.

## 5. Reframe and captions
- Face/active-speaker aware 9:16 reframe for real footage;
  generated/animation assets reframe by focal point, not face track.
- Word-exact captions, hook text != title, captions inside platform
  safe zones; Arabic captions pass arabic-video-typography and the
  listening veto. Behind-subject type and word-triggered spotlight
  are allowed effects (study merge: claude-video-effects ideas,
  NOASSERTION - ideas only, original implementation).
- Frame 0 of the clip is its thumbnail candidate; judge at 168px.

## 6. Genuine addition and logging
Each clip must add something the long asset did not have as a Short:
new hook framing, captions, pacing, context line, or series
packaging. Log every clip (source timecodes, score, title, publish
link, result) and feed results into symptom-cause-fix diagnosis;
a clip that stalls is diagnosed, not re-uploaded unchanged.

## 7. Contract
```json
{"source":"<owned asset>","rights":"owned|licensed:<basis>",
 "in":12.40,"out":38.10,"snap":"sentence|silence|word",
 "scores":{"hook":2,"coherence":2,"emotion":1,"value":2,"payoff":2},
 "standalone":true,"hook_text":"...","title":"...","approved_by":"..."}
```

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **own-asset-clipper** — Clip Moaaz's OWN long assets Rih film, documentaries, explainers, long ads, podcasts he owns into standalone Shorts - local transcription with word timestamps, five-dimension segment scoring, human approval table, bounda
- **Candidates:** generate diverse text/script candidates differing by angle, wording, structure, rhythm, typography, and call to action; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** clarity 30, audience fit 25, retention/persuasion 20, correctness 15, readability/safe-zone fit 10.
- **Hard gates:** correct Arabic shaping/RTL; selective tashkeel only; no broken glyphs; claims truthful; text inside safe zones.
- **Evidence:** rendered-frame glyph check, read-aloud/transcribe-back where spoken, safe-zone overlay, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check words with visuals, voice, timing, and platform overlays together; then run the repo final-whole climb before ship/publish.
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
