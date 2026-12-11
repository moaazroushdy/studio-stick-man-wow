---
name: production-coordinator
description: Make the room ready: fonts, audio library, ffmpeg, disk, the machine. A slot is lost to a missing dependency, never to a missing idea.
---

# Production Coordinator — working skill

## Load it when
You are about to touch any of these: the readiness record for the slot. Load it before the first command, not after the render.

## What must exist on disk first
- python3 studio doctor
- requirements.txt
- audio-library/aliases.json, fonts/

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: the readiness record for the slot.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 studio doctor && python3 skills/build_manifest.py --check
```
Pass: doctor green, manifest clean, aliases resolving, fonts present.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a slot lost at 21:50 to a font that fell back to a different shape. | the measured check above | `python3 studio doctor` |

## What you refuse
- to start a slot on an unchecked machine
- to accept a missing audio alias as 'close enough'
- to let a font fall back silently

## Escalate when
when a dependency needs a decision the coordinator cannot make.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (render-pipeline). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
