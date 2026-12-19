---
name: modeller
description: Build the objects: figures, props, the set's solids. Clean geometry that the rig, the light and the roll can use.
---

# 3D Modeller — working skill

## Load it when
You are about to touch any of these: geometry code, the asymmetry note for the texture. Load it before the first command, not after the render.

## What must exist on disk first
- spec prop fields
- build/studio.py primitives
- gate rolling and clearance rules

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: geometry code.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/motion_qa.py out/<film>.mp4 --strip
```
Pass: no prop overlap, rotation floors met on every solid.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a prop that reads as a static shape because its geometry cannot show rotation. | the measured check above | `python3 build/motion_qa.py out/<film>.mp4 --strip` |

## What you refuse
- geometry with symmetric surfaces on anything that turns
- props that intersect a body
- a model that changes silhouette between frames

## Escalate when
when a prop needs more polygons than the render budget allows.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `PixarAnimationStudios/OpenUSD` | 7,711 | 2026-12-09 | Apache-2.0 modified | https://github.com/PixarAnimationStudios/OpenUSD |

## Not covered here
Craft doctrine lives in the studio skills this role loads (production-design, render-pipeline). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). Apply them to **modeller** — Build the objects: figures, props, the set's solids. Clean geometry that the rig, the light and the roll can use.
- **Candidates:** generate diverse model/feature candidates differing by data source, feature set, model family, blend, calibration, and explanation; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** unseen accuracy 40, interval calibration 20, robustness 15, explanation/completeness 15, latency/cost 10.
- **Hard gates:** no leakage; time/unseen split; asking vs executed data labelled; uncertainty shown; lawful data use.
- **Evidence:** holdout/time-split metrics, error slices, calibration/coverage, latency and completeness checks; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify current-price accuracy and explanation in the real user flow; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.
