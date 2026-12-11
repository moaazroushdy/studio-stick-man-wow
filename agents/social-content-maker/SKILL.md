---
name: social-content-maker
description: Turn one film into the posts around it: the description that earns a comment, the tags in both languages, the cut for each platform.
---

# Social Content Maker — working skill

## Load it when
You are about to touch any of these: packaging file: description, tags ar+en, category, cut variants. Load it before the first command, not after the render.

## What must exist on disk first
- the film and its verdict
- skills/marketing-and-distribution
- the channel's language rules

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: packaging file: description, tags ar+en, category, cut variants.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 workflows/studio-pipeline/check_pipeline.py --packaging <film>.packaging.json
```
Pass: description carries a question, tags present in both languages, category matches the lane.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a two-line description, no tags and a #shorts doing the work - the packaging failure he called out on 2026-12-11. | the measured check above | `python3 workflows/studio-pipeline/check_pipeline.py --packaging <film>.packaging.json` |

## What you refuse
- a description shorter than the question it needs to ask
- tags in one language only
- a hashtag with no reach behind it

## Escalate when
when a platform's category taxonomy does not fit the film.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (marketing-and-distribution, virality-and-algorithm). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
