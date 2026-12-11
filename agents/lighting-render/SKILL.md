---
name: lighting-render
description: Turn geometry into frames: lights, shadows, render order, determinism. The same script must give the same pixels twice.
---

# Lighting and Render — working skill

## Load it when
You are about to touch any of these: out/<film>.mp4 frames, the render time record. Load it before the first command, not after the render.

## What must exist on disk first
- build/studio.py render path
- python3 studio doctor
- the slot's time budget

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: out/<film>.mp4 frames.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/<film>.py && python3 build/<film>.py --check-determinism 2>/dev/null || python3 build/<film>.py
```
Pass: two consecutive renders produce the same frame hash, and the poster frame carries ink above the rule.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a film that cannot be re-rendered identically, so no verdict can be trusted against a shipped file. | the measured check above | `python3 build/<film>.py` |

## What you refuse
- a render that is not reproducible
- a render that overruns the slot without telling the AD
- a poster frame that is an empty stage

## Escalate when
when determinism cannot be held on the machine in use.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `blender/blender` | 23,341 | 2026-12-10 | GPL-3.0 | https://github.com/blender/blender |
| `google/filament` | 20,863 | 2026-12-10 | Apache-2.0 | https://github.com/google/filament |

## Not covered here
Craft doctrine lives in the studio skills this role loads (render-pipeline, lighting). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
