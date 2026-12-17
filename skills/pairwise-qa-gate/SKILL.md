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
