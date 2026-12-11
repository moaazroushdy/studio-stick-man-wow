---
name: texture-shader
description: Give surfaces their material: strata, grain, wear, and the asymmetry that makes a turn visible.
---

# Texture and Shader Artist — working skill

## Load it when
You are about to touch any of these: material code, the asymmetry proof. Load it before the first command, not after the render.

## What must exist on disk first
- spec material fields
- skills/drawing-and-colour
- gate 3s asymmetry audit

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: material code.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/motion_qa.py out/<film>.mp4 --strip
```
Pass: encoded-MP4 asymmetry audit clean over every rolling phase.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a texture so symmetric that a 90-degree turn looks like no turn at all. | the measured check above | `python3 build/motion_qa.py out/<film>.mp4 --strip` |

## What you refuse
- a symmetric pattern on a rotating prop
- a texture that changes tone with rotation
- materials that only work in one renderer

## Escalate when
when a material needs a renderer the pipeline does not have.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `AcademySoftwareFoundation/MaterialX` | 2,328 | 2026-12-02 | Apache-2.0 | https://github.com/AcademySoftwareFoundation/MaterialX |
| `KhronosGroup/glTF-Blender-IO` | 1,709 | 2026-12-10 | Apache-2.0 | https://github.com/KhronosGroup/glTF-Blender-IO |

## Not covered here
Craft doctrine lives in the studio skills this role loads (drawing-and-colour, colour-and-grade). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
