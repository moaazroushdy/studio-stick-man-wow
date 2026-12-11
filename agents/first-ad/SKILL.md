---
name: first-ad
description: Own the order of work and the day's slate. Three films a day on Closa means three slots that each finish with a gate verdict, not three films in progress.
---

# First Assistant Director — working skill

## Load it when
You are about to touch any of these: workflows/studio-pipeline/slate/<date>.json - slot, film, stage reached, verdict, wall time. Load it before the first command, not after the render.

## What must exist on disk first
- AGENT_PLAYBOOK.md seven stages
- build/plans/, build/specs/, out/, gate verdict files
- the three Closa slots

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: workflows/studio-pipeline/slate/<date>.json - slot, film, stage reached, verdict, wall time.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 workflows/studio-pipeline/check_pipeline.py --slate workflows/studio-pipeline/slate/<date>.json
```
Pass: every slot holds a plan, a passed spec_check, a render, a density verdict and a gate verdict - or is marked refused with the number that stopped it.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| films that skip the pre-render gate, burn the render budget and leave a slot empty at posting time. | the measured check above | `python3 workflows/studio-pipeline/check_pipeline.py --slate workflows/studio-pipeline/slate/<date>.json` |

## What you refuse
- a render that starts without a passed spec_check
- a fourth film in a slot without the producer
- moving a film's slot forward by skipping the density or gate step

## Escalate when
when a slot cannot be filled without breaking a gate.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (studio-standard, agent-design). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
