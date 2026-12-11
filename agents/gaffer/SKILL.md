---
name: gaffer
description: Decide what is lit, from where, and how much. Protect the text: when a verdict enters over a lamp, the lamp dims.
---

# Gaffer — working skill

## Load it when
You are about to touch any of these: lighting block of the spec, the poster frame's measured ink and contrast. Load it before the first command, not after the render.

## What must exist on disk first
- skills/lighting
- build/studio.py lamp primitives
- gate.poster_ink_pct, gate.min_text_contrast, gate.accent_ratio

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: lighting block of the spec.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json
```
Pass: poster ink, text contrast and accent ratio inside their bands, and the verdict window shows the dimmed lamp.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| text lost over a bright centre lamp, which reads as a broken frame rather than a design choice. | the measured check above | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

## What you refuse
- a verdict over a full-strength centre lamp
- a frame where text contrast is under the rule
- light that flattens the subject into the set

## Escalate when
when the source's lighting cannot be reproduced without breaking text contrast.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (lighting, colour-and-grade). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
