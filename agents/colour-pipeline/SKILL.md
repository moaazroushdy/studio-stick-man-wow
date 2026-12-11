---
name: colour-pipeline
description: Make the colour survive the encode: spaces, matrices, tags, and the numbers ffprobe reports on the delivered file.
---

# Colour Pipeline Lead — working skill

## Load it when
You are about to touch any of these: encode command and its probe record. Load it before the first command, not after the render.

## What must exist on disk first
- ffmpeg encode parameters
- ffprobe on the delivered file
- gate.letterbox_max_bar_pct

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: encode command and its probe record.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
ffprobe -v error -show_entries stream=pix_fmt,color_range,color_space,color_primaries,color_transfer -of json out/<film>.mp4
```
Pass: tags match the grade's intent, no bars above the limit, no visible banding in the grade.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| colours that shift after encode because nobody tagged them, and a file that looks different on the client's phone. | the measured check above | `ffprobe -v error -show_entries stream=pix_fmt,color_range,color_space,color_primaries,color_transfer -of json out/<film>.mp4` |

## What you refuse
- an encode without explicit colour tags
- a delivery whose probe does not match the grade
- bars or padding nobody asked for

## Escalate when
when the platform re-encodes in a way that breaks the intended look.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (colour-and-grade, render-pipeline). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
