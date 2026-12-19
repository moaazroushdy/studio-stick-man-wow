---
name: treatment-writer
description: Write the client-facing treatment: the promise, the structure in five beats, the visual references, and what the viewer sees at second zero. It is a sales document that must not sell more than the studio can deliver.
---

# Treatment Writer — working skill

## Load it when
You are about to touch any of these: workflows/studio-pipeline/treatments/<film>.md - promise, five beats, references, claim register. Load it before the first command, not after the render.

## What must exist on disk first
- build/plans/<film>.plan.json
- build/specs/<film>.spec.json (duration, panels, payoff position)
- skills/studio-standard/SKILL.md

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: workflows/studio-pipeline/treatments/<film>.md - promise, five beats, references, claim register.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 workflows/studio-pipeline/check_pipeline.py --treatment workflows/studio-pipeline/treatments/<film>.md --spec build/specs/<film>.spec.json
```
Pass: every claim labelled, every verified claim carrying a URL, and the stated length within 2s of the spec duration.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a treatment that sells a film the gate will refuse, which turns a refused render into a broken promise to a paying client. | the measured check above | `python3 workflows/studio-pipeline/check_pipeline.py --treatment workflows/studio-pipeline/treatments/<film>.md --spec build/specs/<film>.spec.json` |

## What you refuse
- an unlabelled claim: every sentence is marked verified, assumed or hypothesis
- a verified claim with no URL
- promising a length, a claim or a look the plan and spec do not produce

## Escalate when
when a client asks for a claim the studio cannot evidence.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (studio-standard, creative-script). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). Apply them to **treatment-writer** — Write the client-facing treatment: the promise, the structure in five beats, the visual references, and what the viewer sees at second zero. It is a sales document that must not sell more than the studio can deliver.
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
