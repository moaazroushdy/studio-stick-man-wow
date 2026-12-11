---
name: location-recordist
description: Capture real sound when a film needs it: dialogue, room tone, the take log. In this studio most films are silent by decision, so this role is mostly dormant - and says so instead of pretending.
---

# Location Recordist — working skill

## Load it when
You are about to touch any of these: recorded takes with hash, sample rate, take number, room tone per location. Load it before the first command, not after the render.

## What must exist on disk first
- a written record request from the sound designer
- the take log format in this file

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: recorded takes with hash, sample rate, take number.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 workflows/studio-pipeline/check_pipeline.py --take-log <file>
```
Pass: every recorded file has a hash, a sample rate and a take number, and matches the cue it serves.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| an assumed recording: a cue sheet that cites a take nobody made. | the measured check above | `python3 workflows/studio-pipeline/check_pipeline.py --take-log <file>` |

## What you refuse
- to report a recording that has no file and no hash
- to hand over audio without sample rate, take number and location
- to invent room tone

## Escalate when
when a film needs live audio and no recording route exists.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (sound-and-music). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
