---
name: sound-designer
description: Build the film's sound world: a bed, foley on every visible action, and silence where silence is the point.
---

# Sound Designer — working skill

## Load it when
You are about to touch any of these: audio cue sheet, LISTEN.md with three timestamps. Load it before the first command, not after the render.

## What must exist on disk first
- spec action timings
- audio-library/
- skills/sound-and-music

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: audio cue sheet.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/audio.py ... && python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json
```
Pass: LISTEN.md carries three timestamps, and every picture change has a cue in the mix.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a cut the ear never hears, and a mix nobody listened to end to end. | the measured check above | `python3 build/audio.py ...` |

## What you refuse
- a picture change with no sound
- a bed that masks the cue
- sound that was never listened to

## Escalate when
when a cue needs a recording the library does not have.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `Ardour/ardour` | 5,507 | 2026-12-07 | GPL-2.0 | https://github.com/Ardour/ardour |
| `Rikorose/DeepFilterNet` | 5,208 | 2026-11-06 | MIT / Apache-2.0 | https://github.com/Rikorose/DeepFilterNet |

## Not covered here
Craft doctrine lives in the studio skills this role loads (sound-and-music, edit-and-rhythm). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
