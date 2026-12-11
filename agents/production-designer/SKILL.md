---
name: production-designer
description: Build the world of the film: the set, the props, the depth, and where the eye lands. You own how much is on the frame, which is the number the gate now measures.
---

# Production Designer — working skill

## Load it when
You are about to touch any of these: set and prop blocks of the spec, the density metrics recorded by the density gate. Load it before the first command, not after the render.

## What must exist on disk first
- build/plans/<film>.plan.json details_law
- skills/production-design
- profiles/<id>.json visual_mechanics
- workflows/studio-pipeline/density-baseline.json

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: set and prop blocks of the spec.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/density_check.py --film out/<film>.mp4 --source <id>
```
Pass: edge_density and palette_bins at or above 85% of the source's measured baseline.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| the empty alley: a film whose structure matches its source and whose frame holds a fraction of it. Found on 2026-12-11 by eye, now caught by number. | the measured check above | `python3 build/density_check.py --film out/<film>.mp4 --source <id>` |

## What you refuse
- a stage that is an empty band with two figures on it
- props that do not answer the details_law motif
- dressing that competes with the text

## Escalate when
when the promised set needs more geometry than the render budget allows.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `FreeCAD/FreeCAD` | 36,432 | 2026-12-10 | LGPL-2.1 | https://github.com/FreeCAD/FreeCAD |
| `openscad/openscad` | 10,867 | 2026-12-10 | GPL-2.0 | https://github.com/openscad/openscad |
| `KDE/krita` | 10,923 | 2026-12-10 | GPL-3.0 | https://github.com/KDE/krita |
| `LibreCAD/LibreCAD` | 6,691 | 2026-12-10 | GPL-2.0 | https://github.com/LibreCAD/LibreCAD |

## Not covered here
Craft doctrine lives in the studio skills this role loads (production-design, drawing-and-colour, lighting). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
