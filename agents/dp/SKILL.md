---
name: dp
description: Own the frame: layout, ground line, safe margins, and whether the subject separates from the stage. The viewer must find the figure before they read a word.
---

# Cinematographer — working skill

## Load it when
You are about to touch any of these: spec canvas, panels and layout fields, the layout log that proves where every label and prop sits. Load it before the first command, not after the render.

## What must exist on disk first
- profiles/<id>.json - native, panels.layout, seam position
- skills/cinematography and drawing-and-colour
- gate.min_height_px, gate.safe_bottom_pct, gate.min_subject_contrast

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: spec canvas, panels and layout fields.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json
```
Pass: layout, height, safe-bottom, letterbox and subject-contrast checks all pass, and silhouette IoU against the source is not below the source floor.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a letterboxed frame and text hidden under the app's own controls - both invisible in a spec and obvious on a phone. | the measured check above | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

## What you refuse
- text inside the bottom 15% of the frame
- a letterboxed or non-9:16 canvas
- a subject that does not separate from the stage

## Escalate when
when the source's layout cannot hold the new subject without a second panel.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `AcademySoftwareFoundation/rawtoaces` | 200 | 2026-12-07 | Apache-2.0 | https://github.com/AcademySoftwareFoundation/rawtoaces |
| `reticulatedpines/magiclantern_simplified` | 660 | 2026-10-04 | GPL-2.0 | https://github.com/reticulatedpines/magiclantern_simplified |
| `HNGSeries/mfilm-canon-film-simulation` | 667 | 2026-12-09 | GPL-2.0 | https://github.com/HNGSeries/mfilm-canon-film-simulation |
| `letmaik/rawpy` | 832 | 2026-10-31 | MIT | https://github.com/letmaik/rawpy |

## Not covered here
Craft doctrine lives in the studio skills this role loads (cinematography, drawing-and-colour, lighting). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
