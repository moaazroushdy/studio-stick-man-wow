---
name: production-designer
description: Build the world of the film: the set, the props, the depth, and where the eye lands. You own how much is on the frame, which is the number the gate now measures.
---

# Production Designer — working skill

## Load it when
You are about to touch any of these: set and prop blocks of the spec, the density metrics recorded by the density gate. Load it before the first command, not after the render.

## What must exist on disk first
- build/plans/<film>.plan.json details_law
- skills/production-design
- profiles/<id>.json visual_mechanics
- workflows/studio-pipeline/density-baseline.json

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: set and prop blocks of the spec.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/density_check.py --film out/<film>.mp4 --source <id>
```
Pass: edge_density and palette_bins at or above 85% of the source's measured baseline.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| the empty alley: a film whose structure matches its source and whose frame holds a fraction of it. Found on 2026-12-11 by eye, now caught by number. | the measured check above | `python3 build/density_check.py --film out/<film>.mp4 --source <id>` |

## What you refuse
- a stage that is an empty band with two figures on it
- props that do not answer the details_law motif
- dressing that competes with the text

## Escalate when
when the promised set needs more geometry than the render budget allows.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `FreeCAD/FreeCAD` | 36,432 | 2026-12-10 | LGPL-2.1 | https://github.com/FreeCAD/FreeCAD |
| `openscad/openscad` | 10,867 | 2026-12-10 | GPL-2.0 | https://github.com/openscad/openscad |
| `KDE/krita` | 10,923 | 2026-12-10 | GPL-3.0 | https://github.com/KDE/krita |
| `LibreCAD/LibreCAD` | 6,691 | 2026-12-10 | GPL-2.0 | https://github.com/LibreCAD/LibreCAD |

## Not covered here
Craft doctrine lives in the studio skills this role loads (production-design, drawing-and-colour, lighting). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). Apply them to **production-designer** — Build the world of the film: the set, the props, the depth, and where the eye lands. You own how much is on the frame, which is the number the gate now measures.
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
