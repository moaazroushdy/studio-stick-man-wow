---
name: modeller
description: Build the objects: figures, props, the set's solids. Clean geometry that the rig, the light and the roll can use.
---

# 3D Modeller — working skill

## Load it when
You are about to touch any of these: geometry code, the asymmetry note for the texture. Load it before the first command, not after the render.

## What must exist on disk first
- spec prop fields
- build/studio.py primitives
- gate rolling and clearance rules

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: geometry code.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/motion_qa.py out/<film>.mp4 --strip
```
Pass: no prop overlap, rotation floors met on every solid.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a prop that reads as a static shape because its geometry cannot show rotation. | the measured check above | `python3 build/motion_qa.py out/<film>.mp4 --strip` |

## What you refuse
- geometry with symmetric surfaces on anything that turns
- props that intersect a body
- a model that changes silhouette between frames

## Escalate when
when a prop needs more polygons than the render budget allows.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `PixarAnimationStudios/OpenUSD` | 7,711 | 2026-12-09 | Apache-2.0 modified | https://github.com/PixarAnimationStudios/OpenUSD |

## Not covered here
Craft doctrine lives in the studio skills this role loads (production-design, render-pipeline). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
