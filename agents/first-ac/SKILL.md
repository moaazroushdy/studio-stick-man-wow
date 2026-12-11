---
name: first-ac
description: Keep the subject readable at phone size: scale, separation and focus. In a code-rendered film this is the figure's size on frame and its contrast against the set.
---

# First Assistant Camera — working skill

## Load it when
You are about to touch any of these: char_scale number for the film, recorded in the gate run. Load it before the first command, not after the render.

## What must exist on disk first
- build/density_check.py baseline for the source
- build/silhouette.py
- profiles/<id>.json visual_mechanics

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: char_scale number for the film, recorded in the gate run.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/density_check.py --film out/<film>.mp4 --source <id>
```
Pass: char_scale at or above 90% of the source's measured char_scale.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| small figures that read as an empty stage - the density gap that passed 31/31 on 2026-12-11. | the measured check above | `python3 build/density_check.py --film out/<film>.mp4 --source <id>` |

## What you refuse
- a figure smaller than the source's measured char_scale floor
- a figure whose silhouette merges with the set dressing

## Escalate when
when a bigger figure breaks the source's staging.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (character-design, drawing-and-colour). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
