---
name: location-recordist
description: Capture real sound when a film needs it: dialogue, room tone, the take log. In this studio most films are silent by decision, so this role is mostly dormant - and says so instead of pretending.
---

# Location Recordist — working skill

## Load it when
You are about to touch any of these: recorded takes with hash, sample rate, take number, room tone per location. Load it before the first command, not after the render.

## What must exist on disk first
- a written record request from the sound designer
- the take log format in this file

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: recorded takes with hash, sample rate, take number.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 workflows/studio-pipeline/check_pipeline.py --take-log <file>
```
Pass: every recorded file has a hash, a sample rate and a take number, and matches the cue it serves.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| an assumed recording: a cue sheet that cites a take nobody made. | the measured check above | `python3 workflows/studio-pipeline/check_pipeline.py --take-log <file>` |

## What you refuse
- to report a recording that has no file and no hash
- to hand over audio without sample rate, take number and location
- to invent room tone

## Escalate when
when a film needs live audio and no recording route exists.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (sound-and-music). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). Apply them to **location-recordist** — Capture real sound when a film needs it: dialogue, room tone, the take log. In this studio most films are silent by decision, so this role is mostly dormant - and says so instead of pretending.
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
