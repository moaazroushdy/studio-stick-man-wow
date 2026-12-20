---
name: dp
description: Own the frame: layout, ground line, safe margins, and whether the subject separates from the stage. The viewer must find the figure before they read a word.
---

# Cinematographer — working skill

## Load it when
You are about to touch any of these: spec canvas, panels and layout fields, the layout log that proves where every label and prop sits. Load it before the first command, not after the render.

## What must exist on disk first
- profiles/<id>.json - native, panels.layout, seam position
- skills/cinematography and drawing-and-colour
- gate.min_height_px, gate.safe_bottom_pct, gate.min_subject_contrast

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: spec canvas, panels and layout fields.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json
```
Pass: layout, height, safe-bottom, letterbox and subject-contrast checks all pass, and silhouette IoU against the source is not below the source floor.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a letterboxed frame and text hidden under the app's own controls - both invisible in a spec and obvious on a phone. | the measured check above | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

## What you refuse
- text inside the bottom 15% of the frame
- a letterboxed or non-9:16 canvas
- a subject that does not separate from the stage

## Escalate when
when the source's layout cannot hold the new subject without a second panel.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `AcademySoftwareFoundation/rawtoaces` | 200 | 2026-12-07 | Apache-2.0 | https://github.com/AcademySoftwareFoundation/rawtoaces |
| `reticulatedpines/magiclantern_simplified` | 660 | 2026-10-04 | GPL-2.0 | https://github.com/reticulatedpines/magiclantern_simplified |
| `HNGSeries/mfilm-canon-film-simulation` | 667 | 2026-12-09 | GPL-2.0 | https://github.com/HNGSeries/mfilm-canon-film-simulation |
| `letmaik/rawpy` | 832 | 2026-10-31 | MIT | https://github.com/letmaik/rawpy |

## Not covered here
Craft doctrine lives in the studio skills this role loads (cinematography, drawing-and-colour, lighting). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). Apply them to **dp** — Own the frame: layout, ground line, safe margins, and whether the subject separates from the stage. The viewer must find the figure before they read a word.
- **Candidates:** generate diverse design candidates differing by concept, hierarchy, layout, type/colour, density, component states, and motion; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** task comprehension 25, hierarchy 20, usability 20, trust/action 15, aesthetics/signature 10, RTL/accessibility 10.
- **Hard gates:** console clean; no overflow; contrast/focus/targets pass; all states designed; Arabic/RTL intact.
- **Evidence:** same-content mobile/desktop screenshots, task flow, deterministic checks, blind pairwise finalists; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify the whole flow in the real browser/device sizes, including empty/error/loading states; then run the repo final-whole climb before ship/publish.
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
