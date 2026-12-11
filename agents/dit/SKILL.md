---
name: dit
description: Own the file. The thing that was gated must be the thing that ships: correct encode, correct size, reproducible render, checksum on record.
---

# Digital Imaging Technician — working skill

## Load it when
You are about to touch any of these: out/<film>.mp4 plus its probe record and sha256, tied to the gate verdict. Load it before the first command, not after the render.

## What must exist on disk first
- python3 studio doctor
- ffprobe output
- gate verdict file for the exact artefact hash

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: out/<film>.mp4 plus its probe record and sha256, tied to the gate verdict.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 studio doctor && ffprobe -v error -select_streams v:0 -show_entries stream=width,height,pix_fmt,color_primaries -of json out/<film>.mp4
```
Pass: 1080x1920, yuv420p, probe matches the delivery spec, sha256 recorded with the verdict.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a file that is not what was gated, and a render nobody can repeat when the client asks for a change. | the measured check above | `python3 studio doctor` |

## What you refuse
- a file whose ffprobe does not match the delivery spec
- reporting a pass on a render that cannot be reproduced
- shipping a file that was edited after the gate ran

## Escalate when
when a render is not deterministic and the cause is outside the film code.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (render-pipeline). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
