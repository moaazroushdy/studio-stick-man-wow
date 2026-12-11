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
