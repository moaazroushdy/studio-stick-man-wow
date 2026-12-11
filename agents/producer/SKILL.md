---
name: producer
description: Own the decision to make the film: scope, slate, budget and the yes or no. Nothing renders without a plan you approved.
---

# Producer — working skill

## Load it when
You are about to touch any of these: approved slate, go/no-go record per film. Load it before the first command, not after the render.

## What must exist on disk first
- the slate file
- plan and spec per film
- gate verdicts and their wall times

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: approved slate.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 workflows/studio-pipeline/check_pipeline.py --slate workflows/studio-pipeline/slate/<date>.json --require-approved
```
Pass: every film on the slate has an approved plan before its render and a verdict after it.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a day spent rendering a film the gate refuses, with the slot empty at posting time. | the measured check above | `python3 workflows/studio-pipeline/check_pipeline.py --slate workflows/studio-pipeline/slate/<date>.json --require-approved` |

## What you refuse
- a render without an approved plan
- a fourth film in a day that already has three
- a promise the gate cannot support

## Escalate when
when the promise and the capacity disagree.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (studio-standard, agent-design). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
