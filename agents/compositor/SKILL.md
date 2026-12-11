---
name: compositor
description: Assemble the frame: layer order, alpha, grade, and the composited result the audience actually sees.
---

# Compositor — working skill

## Load it when
You are about to touch any of these: final frames in out/, the layer manifest. Load it before the first command, not after the render.

## What must exist on disk first
- layer stack from the film script
- skills/colour-and-grade
- gate.min_subject_contrast, accent_ratio

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: final frames in out/.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json
```
Pass: subject contrast, accent ratio and letterbox checks pass on the composited file.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a muddy composite where the subject disappears into the set at phone size. | the measured check above | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

## What you refuse
- a composite that drops the subject's contrast
- an alpha edge that shows the layer boundary
- a grade that departs from the palette without the colorist

## Escalate when
when layers cannot be merged without a visible edge.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (colour-and-grade, drawing-and-colour). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
