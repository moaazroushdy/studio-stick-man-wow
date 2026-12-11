---
name: animator-3d-motion
description: Move solids: rotation, weight, contact. A rolling prop must read as turning in every window, not only at the start.
---

# 3D and Motion Animator — working skill

## Load it when
You are about to touch any of these: rotation curves in the film script, the asymmetry audit. Load it before the first command, not after the render.

## What must exist on disk first
- spec rolling and rotation fields
- build/studio.py morph_stone and primitives
- gate.min_roll_deg_per_3s, rolling_min_rotation_deg

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: rotation curves in the film script.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/motion_qa.py out/<film>.mp4 --strip
```
Pass: rotation floor met in every 3s window, encoded-MP4 asymmetry audit clean.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a stone that will not turn: a 90-degree-symmetric texture that makes rotation invisible. | the measured check above | `python3 build/motion_qa.py out/<film>.mp4 --strip` |

## What you refuse
- a prop with 90-degree symmetry
- a roll under the minimum rotation per 3s window
- a solid that slides without turning

## Escalate when
when a prop cannot be made asymmetric without breaking its silhouette.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `blender/blender` | 23,341 | 2026-12-10 | GPL-3.0 | https://github.com/blender/blender |
| `PixarAnimationStudios/OpenUSD` | 7,711 | 2026-12-09 | Apache-2.0 modified | https://github.com/PixarAnimationStudios/OpenUSD |

## Not covered here
Craft doctrine lives in the studio skills this role loads (movement-and-animation, render-pipeline). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
