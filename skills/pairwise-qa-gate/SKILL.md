---
name: pairwise-qa-gate
description: Calibrated pairwise QA for films, thumbnails, hooks and ad variants - absolute scores are unreliable, so candidates win only by beating the incumbent in A/B judging with swapped positions, max three visibly-better iterations, real evidence frames instead of fake UI, still-first and preview approval, independent reviewer, and hard-error vs review-hint separation. Supplements, never replaces, studio gate and viral-probability gate.
---

# Pairwise QA Gate

Consolidated 2026-12-17 from the awesome-video-skills study
(editing-music + shorts-story MERGE rows). Original writing; no
code copied.

## Attribution and licence boundary
- YeJe-cpu/SeeCut (NOASSERTION): calibrated pairwise QA, evidence
  screenshots, layered handoff - method only, no code.
- cookbook merge: still-first approval before render spend.
  Jaycheng merge: preview approval + QA evidence, not plans.
  zenstory merge: hard-error vs review-hint split.
- WinkLore/cartoon-shorts-kit (MIT): PASS/FAIL checker pattern.
  DeaglePC merge: independent reviewer who can reject.
  iart-ai merge: A/V sync check. buildwithhanif merge:
  frame-matched recreation loop.

## 1. Why pairwise
A single absolute score ("8/10") drifts with the judge, the day,
and the prompt. A forced choice between two concrete artefacts is
stable enough to act on. Pairwise judging decides *which candidate
ships*; it never manufactures a virality probability and never
overrides a hard gate.

## 2. Protocol
1. Name the incumbent (current best / previous version) and the
   challenger. One variable differs, or the comparison is labelled
   exploratory and cannot justify a rule change.
2. Judge A vs B, then B vs A with positions swapped. Challenger
   must win both to replace the incumbent; a split verdict keeps
   the incumbent and records why.
3. Judge on named criteria only: Frame 0 scroll-stop (muted,
   phone size), hook clarity, one-idea, emotion arc, caption/safe
   zone, Arabic quality where present, payoff/CTA. Criteria are
   written before judging, not invented after.
4. Evidence: real frames/contact sheet/motion strip from the actual
   renders. Fake UI, mock screenshots, or describing a frame that
   was not captured is a hard error.
5. Max three iterations, each visibly better on a named criterion.
   Iteration four means the brief/shot table is wrong - return to
   agent-storyboard-gate instead of polishing.

## 3. Approval ladder (cheapest first)
Still/contact sheet -> preview tier -> final render. Each rung is
pairwise-judged against the incumbent or approved against the shot
table before money/credits move to the next rung
(flow-automation-guardrails spend discipline).

## 4. Checkers beside judging
Deterministic PASS/FAIL checkers run before human/agent judging:
A/V sync, caption safe zones, loudness, duration, text legibility
at 168px/grayscale, Arabic glyph integrity, frame-matched
recreation where a reference is being rebuilt as original
animation. A checker FAIL is a hard error; judging cannot waive it.

## 5. Roles and records
Reviewer did not make the artefact. Record: pair, criteria, both
position verdicts, evidence paths, decision, and the one variable
to change next. Post-publish results are appended later so
pre-publish judgement can be calibrated against VVSA/retention -
judges that keep losing to reality get their criteria revised.

## 6. Hard errors vs hints
Hard: checker FAIL, Arabic veto, rights unclear, fake evidence,
split verdict shipped anyway. Hint: taste-level preferences with
no criterion behind them. Hints are logged, never blocking, and
never upgraded after the fact to explain a result.

## 7. Gate position
Runs at packaging (title/thumbnail/Frame 0), preview, and final.
Studio gate, motion_qa, symptom-cause-fix, persona, and
viral-probability gates all still apply, unchanged.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **pairwise-qa-gate** — Calibrated pairwise QA for films, thumbnails, hooks and ad variants - absolute scores are unreliable, so candidates win only by beating the incumbent in A/B judging with swapped positions, max three visibly-better iterat
- **Candidates:** generate diverse production/QC candidates differing by workflow, check order, evidence capture, threshold, and repair lever; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** defect detection 35, false-alarm control 20, speed/cost 15, evidence quality 15, learning value 15.
- **Hard gates:** hard gates cannot be averaged away; no fake scores; calibrated probability only; final artifact verified in real environment.
- **Evidence:** frame/evidence strip, gate ledger, before/after metrics, calibration log; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify the shipped/published whole and feed measured outcomes into the next climb; then run the repo final-whole climb before ship/publish.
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
