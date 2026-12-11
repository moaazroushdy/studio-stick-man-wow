---
name: key-art-designer
description: Own the frame that sells the film: the poster frame and the thumbnail, legible at 120 pixels wide.
---

# Key Art Designer — working skill

## Load it when
You are about to touch any of these: the chosen poster frame with its ink measurement, the thumbnail asset. Load it before the first command, not after the render.

## What must exist on disk first
- gate.poster_ink_pct
- the film's frames
- skills/marketing-and-distribution

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: the chosen poster frame with its ink measurement.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json
```
Pass: poster ink above the rule, subject legible at thumbnail size, frame present in the delivered film.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a thumbnail that is an empty stage, so the best film in the slate gets no tap. | the measured check above | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

## What you refuse
- an empty stage as a poster frame
- text that dies below 120px
- a poster frame that is not in the film

## Escalate when
when no frame in the film works as a poster.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (marketing-and-distribution, drawing-and-colour). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
