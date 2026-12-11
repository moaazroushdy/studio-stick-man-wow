---
name: director
description: Own the shot. Decide what is on screen at 0.0s, where every figure stands, what is already moving, and where the turn lands. The spec is your document.
---

# Director — working skill

## Load it when
You are about to touch any of these: build/specs/<film>.spec.json, the shot list inside it, one entry per panel change. Load it before the first command, not after the render.

## What must exist on disk first
- build/plans/<film>.plan.json
- profiles/<id>.json - profile.panels, profile.first_frame, profile.visual_mechanics, profile.payoff_pct
- skills/scene-description, cinematography, studio-standard

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: build/specs/<film>.spec.json.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py
```
Pass: zero AST, signature, carrier and counter-sync errors before a single frame is rendered.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| dead air in the first three seconds and a stage where nothing happens, which is how a film loses the viewer before its argument starts. | the measured check above | `python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py` |

## What you refuse
- a shot with nothing moving at t=0.0s
- a cut that changes nothing on screen
- a spec that disagrees with the profile's measured layout without a written reason

## Escalate when
when the source's structure cannot carry the new subject without changing the promise.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `manimCommunity/manim` | 43,839 | 2026-11-30 | MIT | https://github.com/manimCommunity/manim |
| `Zulko/moviepy` | 15,292 | 2026-08-26 | MIT | https://github.com/Zulko/moviepy |
| `ArcReel/ArcReel` | 7,492 | 2026-12-10 | AGPL-3.0 | https://github.com/ArcReel/ArcReel |
| `HBAI-Ltd/Toonflow-app` | 24,155 | 2026-12-08 | MIT | https://github.com/HBAI-Ltd/Toonflow-app |

## Not covered here
Craft doctrine lives in the studio skills this role loads (scene-description, cinematography, studio-standard, edit-and-rhythm). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
