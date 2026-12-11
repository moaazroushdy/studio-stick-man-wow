---
name: storyboard-previz
description: Show the film before it exists. Turn the spec into a strip of frames the director can reject in a minute instead of after a render.
---

# Storyboard and Previz Artist — working skill

## Load it when
You are about to touch any of these: the contact sheet and motion strip, with the three frames that decide the film named. Load it before the first command, not after the render.

## What must exist on disk first
- build/specs/<film>.spec.json
- profiles/<id>.json first_frame
- a rendered draft or the previous film in the lane

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: the contact sheet and motion strip, with the three frames that decide the film named.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/motion_qa.py out/<film>.mp4 --strip
```
Pass: zero knee, slip, window-roll, asymmetry and panel-stall errors, and a written read of the strip's first, turn and end frames.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a film that is correct on paper and empty on screen - the exact gap that a strip shows and a spec does not. | the measured check above | `python3 build/motion_qa.py out/<film>.mp4 --strip` |

## What you refuse
- to approve a spec from reading code only
- to approve a strip without looking at all twelve frames

## Escalate when
when the spec cannot be drawn without inventing a shot.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (scene-description, cinematography, drawing-and-colour). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
