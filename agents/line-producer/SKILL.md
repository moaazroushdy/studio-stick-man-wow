---
name: line-producer
description: Own the cost and the clock: what a film takes to render and gate, and whether three a day is a measurement or a wish.
---

# Line Producer — working skill

## Load it when
You are about to touch any of these: the capacity record: films per day, mean render, mean gate. Load it before the first command, not after the render.

## What must exist on disk first
- slate timings
- render and gate wall times
- python3 studio doctor output

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: the capacity record: films per day, mean render, mean gate.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 workflows/studio-pipeline/check_pipeline.py --slate workflows/studio-pipeline/slate/<date>.json --capacity
```
Pass: the day's three slots each finished inside their window, with timings recorded per stage.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a cadence that only exists on paper and collapses on the second film. | the measured check above | `python3 workflows/studio-pipeline/check_pipeline.py --slate workflows/studio-pipeline/slate/<date>.json --capacity` |

## What you refuse
- a cadence claim with no timing record
- a slot that starts without the machine checked
- hiding a refused render from the slate

## Escalate when
when capacity and cadence cannot both be true.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (render-pipeline, agent-design). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
