---
name: marketing-manager
description: Own how the film arrives: the title, the promise, the posting slot and the packaging. A strong film with a dead title is a wasted render.
---

# Marketing Manager — working skill

## Load it when
You are about to touch any of these: title pack: 25 scored candidates, the winner and its score, description, tags, category. Load it before the first command, not after the render.

## What must exist on disk first
- skills/marketing-and-distribution
- the film's verdict and poster frame
- channel rules in skills/brand-context.md

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: title pack: 25 scored candidates, the winner and its score.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 workflows/studio-pipeline/check_pipeline.py --packaging <film>.packaging.json
```
Pass: the shipped title scored at least 7/9 on curiosity, specificity and emotion, and every packaging field is filled.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| a film that passed every gate and died on a title nobody scored. | the measured check above | `python3 workflows/studio-pipeline/check_pipeline.py --packaging <film>.packaging.json` |

## What you refuse
- a title with no scored alternatives
- a title with a hashtag doing the work of a hook
- publishing before the gate verdict

## Escalate when
when the platform's own rules conflict with the promise.

## Verified sources

No repository was verified for this role in the wave-1 sweep. The tooling is this repo's own: the scripts named in the procedure above.

## Not covered here
Craft doctrine lives in the studio skills this role loads (marketing-and-distribution, virality-and-algorithm, success-factors). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
