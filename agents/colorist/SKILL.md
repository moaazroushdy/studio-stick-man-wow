---
name: colorist
description: Own colour: the palette, what each colour means, and the grade that keeps every shot in one film.
---

# Colorist — working skill

## Load it when
You are about to touch any of these: palette and grade code, the colour note in the spec. Load it before the first command, not after the render.

## What must exist on disk first
- skills/colour-and-grade
- profiles/<id>.json palette
- gate.accent_ratio, accent_share, min_text_contrast

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: palette and grade code.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json
```
Pass: accent ratio and share inside their bands, text contrast above the rule.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a frame that goes muddy on a phone, where the subject and the set collapse into one tone. | the measured check above | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` |

## What you refuse
- a palette that breaks the accent budget
- a grade that changes between panels
- a colour that carries meaning nobody wrote down

## Escalate when
when a client asks for a look the palette budget cannot hold.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `AcademySoftwareFoundation/OpenColorIO` | 2,163 | 2026-10-01 | BSD-3-Clause | https://github.com/AcademySoftwareFoundation/OpenColorIO |
| `colour-science/colour` | 2,718 | 2026-12-04 | BSD-3-Clause | https://github.com/colour-science/colour |
| `darktable-org/darktable` | 13,602 | 2026-12-10 | GPL-3.0 | https://github.com/darktable-org/darktable |
| `ampas/aces-dev` | 862 | 2026-09-01 | Apache-2.0 | https://github.com/ampas/aces-dev |

## Not covered here
Craft doctrine lives in the studio skills this role loads (colour-and-grade, drawing-and-colour). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
