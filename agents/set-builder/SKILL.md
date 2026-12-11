---
name: set-builder
description: Build it in geometry: ground line, walls, props, clearance. Every element sits where it can be seen and collides with nothing.
---

# Set Builder — working skill

## Load it when
You are about to touch any of these: set geometry in the film script, a clean layout log with no prop overlap. Load it before the first command, not after the render.

## What must exist on disk first
- spec set block
- build/studio.py primitives
- gate knee, hip, trailing-leg and slip limits

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: set geometry in the film script.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/motion_qa.py out/<film>.mp4 --strip
```
Pass: no prop-overlap or label-overlap errors, and kinematic clearance inside its limits.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a prop through a body and a knee through the floor - physical errors the eye reads as broken before it reads the story. | the measured check above | `python3 build/motion_qa.py out/<film>.mp4 --strip` |

## What you refuse
- a prop that overlaps a body
- geometry inside the label's clearance zone
- a ground line that moves between shots

## Escalate when
when a set element cannot be placed without breaking a clearance rule.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (production-design, movement-and-animation). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
