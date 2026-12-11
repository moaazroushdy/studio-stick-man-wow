---
name: wardrobe-makeup
description: Decide what each character wears and what it says before they speak: one drawing family, a colour budget, a silhouette that survives a muted phone.
---

# Wardrobe and Makeup — working skill

## Load it when
You are about to touch any of these: costume and palette block of the spec. Load it before the first command, not after the render.

## What must exist on disk first
- skills/costume-and-wardrobe and character-design
- gate.accent_ratio and gate.accent_share
- profiles/<id>.json character_style

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: costume and palette block of the spec.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json
```
Pass: accent ratio and share inside their bands, and the character-design L1 rule passes.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a cast that reads as a different studio's film, which breaks the channel's one-look promise. | the measured check above | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

## What you refuse
- a cast that looks like two different films
- an accent colour that breaks the frame's colour budget
- a costume that hides the silhouette

## Escalate when
when a costume needs a silhouette the drawing system cannot draw.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (costume-and-wardrobe, character-design). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
