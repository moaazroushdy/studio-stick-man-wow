---
name: animation-director
description: Own motion as a system: which carrier moves, from which frame, with what easing, and what keeps moving after the hero stops.
---

# Animation Director — working skill

## Load it when
You are about to touch any of these: motion curves in the film script, the motion_qa clean run. Load it before the first command, not after the render.

## What must exist on disk first
- spec motion_carriers
- profiles/<id>.json calibrated_motion
- skills/movement-and-animation

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: motion curves in the film script.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/motion_qa.py out/<film>.mp4 --strip && python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json
```
Pass: motion ratio at or above the source floor, no panel still beyond its ceiling, no 3s window with dead roll.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a film asleep compared with its source: correct structure, no motion parity. | the measured check above | `python3 build/motion_qa.py out/<film>.mp4 --strip` |

## What you refuse
- a panel that goes static while the other works
- a carrier that starts after t=0.0s
- motion that does not match the source's measured motion ratio

## Escalate when
when the source's motion budget cannot be met at the render cost.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `OpenToonz/OpenToonz` | 8,474 | 2026-12-07 | BSD-3-Clause | https://github.com/OpenToonz/OpenToonz |
| `synfig/synfig` | 2,524 | 2026-12-07 | GPL-3.0 | https://github.com/synfig/synfig |
| `pencil2d/pencil` | 1,955 | 2026-11-23 | GPL-2.0 | https://github.com/pencil2d/pencil |
| `DanielSWolf/rhubarb-lip-sync` | 2,868 | 2025-04-03 | MIT | https://github.com/DanielSWolf/rhubarb-lip-sync |

## Not covered here
Craft doctrine lives in the studio skills this role loads (movement-and-animation, edit-and-rhythm). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). Apply them to **animation-director** — Own motion as a system: which carrier moves, from which frame, with what easing, and what keeps moving after the hero stops.
- **Candidates:** generate diverse art/visual candidates differing by silhouette, composition, palette, lighting, camera, pose, and motion language; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** beauty/appeal 25, story clarity 25, character consistency 20, motion readability 15, production feasibility 15.
- **Hard gates:** no crude placeholder as final; character/style locks preserved; anatomy/hands/text checked; safe zones respected.
- **Evidence:** contact sheet, character/style lock comparison, motion strip, mobile-size review, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge art inside the timed sequence with voice, captions, and platform UI; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.
