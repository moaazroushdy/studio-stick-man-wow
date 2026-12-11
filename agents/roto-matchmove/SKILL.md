---
name: roto-matchmove
description: Separate figure from set: masks, mattes and the tracking that keeps an element locked to its place.
---

# Roto and Matchmove — working skill

## Load it when
You are about to touch any of these: mask and matte code paths, the separation check. Load it before the first command, not after the render.

## What must exist on disk first
- build/silhouette.py
- the layout log's prop positions
- gate.min_subject_contrast

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: mask and matte code paths.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/motion_qa.py out/<film>.mp4 --strip
```
Pass: no label or prop overlap, silhouette separation above the source floor.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a figure lost in set dressing once the frame gets dense, which is the cost of adding density. | the measured check above | `python3 build/motion_qa.py out/<film>.mp4 --strip` |

## What you refuse
- a mask that clips a limb
- an element that drifts against its anchor
- separation that fails on a busy set

## Escalate when
when separation needs a colour change that belongs to the colorist.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (drawing-and-colour, production-design). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
