---
name: editor
description: Own the cut: where shots change, how long they hold, and whether the film breathes or dies between two frames.
---

# Editor — working skill

## Load it when
You are about to touch any of these: cut structure in the film script, the timeline record. Load it before the first command, not after the render.

## What must exist on disk first
- spec hard_cuts
- profiles/<id>.json length_s and cut_interval_s
- skills/edit-and-rhythm

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: cut structure in the film script.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json
```
Pass: length, still, gap and motion-parity checks all pass.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| dead air in the middle: the failure the still and gap rules exist for. | the measured check above | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

## What you refuse
- a still picture longer than the rule
- a gap with nothing on it
- a film that drifts more than the tolerance from the source's length

## Escalate when
when the promised length cannot hold the argument.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `AcademySoftwareFoundation/OpenTimelineIO` | 2,151 | 2026-12-09 | Apache-2.0 | https://github.com/AcademySoftwareFoundation/OpenTimelineIO |
| `mltframework/shotcut` | 15,912 | 2026-12-09 | GPL-3.0 | https://github.com/mltframework/shotcut |
| `Breakthrough/PySceneDetect` | 5,804 | 2026-12-05 | BSD-3-Clause | https://github.com/Breakthrough/PySceneDetect |
| `FFmpeg/FFmpeg` | 69,188 | 2026-12-10 | LGPL-2.1+ | https://github.com/FFmpeg/FFmpeg |

## Not covered here
Craft doctrine lives in the studio skills this role loads (edit-and-rhythm, story-and-hook). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
