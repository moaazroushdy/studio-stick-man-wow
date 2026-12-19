---
name: vfx-supervisor
description: Own what changes state: morphs, transitions, the end card, and the rule that every picture change is heard.
---

# VFX Supervisor — working skill

## Load it when
You are about to touch any of these: transition and end-card code, the heard-change list. Load it before the first command, not after the render.

## What must exist on disk first
- spec transition and end_card fields
- skills/sound-and-music for the cue
- gate.freeze_s, end-card blur rules

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: transition and end-card code.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json
```
Pass: no freeze, every picture change has a cue, end card clear of pre-blur labels.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a cut the eye sees and the ear does not, which reads as a glitch. | the measured check above | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

## What you refuse
- a state change with no sound on it
- an end card that clashes with pre-blur text
- a frozen frame

## Escalate when
when a shot needs a technique the render pipeline cannot do deterministically.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `NatronGitHub/Natron` | 5,825 | 2026-12-10 | GPL-2.0 | https://github.com/NatronGitHub/Natron |
| `AcademySoftwareFoundation/OpenRV` | 804 | 2026-12-10 | Apache-2.0 | https://github.com/AcademySoftwareFoundation/OpenRV |
| `AcademySoftwareFoundation/OpenImageIO` | 2,422 | 2026-12-06 | Apache-2.0 | https://github.com/AcademySoftwareFoundation/OpenImageIO |
| `AcademySoftwareFoundation/OpenCue` | 1,014 | 2026-12-10 | Apache-2.0 | https://github.com/AcademySoftwareFoundation/OpenCue |

## Not covered here
Craft doctrine lives in the studio skills this role loads (sound-and-music, render-pipeline). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). Apply them to **vfx-supervisor** — Own what changes state: morphs, transitions, the end card, and the rule that every picture change is heard.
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
