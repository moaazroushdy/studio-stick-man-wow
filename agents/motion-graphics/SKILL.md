---
name: motion-graphics
description: Typeset the film: captions, labels, counters. Readable at phone size, clear of the platform's UI, in step with the picture.
---

# Motion Graphics Designer — working skill

## Load it when
You are about to touch any of these: caption and label draw calls, the layout log. Load it before the first command, not after the render.

## What must exist on disk first
- spec captions, labels, counter
- gate caption, dwell and overlap rules
- fonts/ (Noto Sans Arabic, DejaVu)

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: caption and label draw calls.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py
```
Pass: zero counter-desync errors and zero label overlaps; captions within char and dwell limits.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| text printed over text, and a counter that says DAY 40 while the picture is at DAY 12. | the measured check above | `python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py` |

## What you refuse
- a caption over the character limit
- a label that overlaps another label
- a counter that drifts from the picture's state

## Escalate when
when a label cannot fit without changing the line.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (scene-description, edit-and-rhythm, ar-ai-tells). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
