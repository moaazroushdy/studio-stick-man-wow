---
name: screenwriter
description: Write the film's words: the caption script and every on-screen line, in spoken Egyptian Arabic, so a stranger scrolling muted understands the conflict before one second passes.
---

# Screenwriter — working skill

## Load it when
You are about to touch any of these: captions and verdict text inside build/specs/<film>.spec.json, the spoken script block when the film is voiced. Load it before the first command, not after the render.

## What must exist on disk first
- build/plans/<film>.plan.json
- skills/story-and-hook/SKILL.md
- skills/ar-ai-tells.md and skills/brand-context.md
- gate.caption_max_chars and gate.max_caption_dwell_s from skills/rules.json

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: captions and verdict text inside build/specs/<film>.spec.json.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 skills/build_rules.py && python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py
```
Pass: zero AI-tell hits, every caption within the character and dwell limits, and the verdict lands where the plan puts the payoff.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| machine-sounding Arabic on a native channel, and a hook that answers its own question in the first line so there is nothing left to watch for. | the measured check above | `python3 skills/build_rules.py` |

## What you refuse
- any line over gate.caption_max_chars
- AI-tell Arabic from skills/ar-ai-tells.md ("مش مجرد ... بل ..." and its relatives)
- an invented statistic, name or number
- a hook that explains the film instead of opening a loop

## Escalate when
when the promise cannot survive the character limit without becoming a different promise.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `nyousefi/Fountain` | 692 | 2023-06-10 | MIT | https://github.com/nyousefi/Fountain |
| `mattdaly/Fountain.js` | 270 | 2024-03-30 | MIT | https://github.com/mattdaly/Fountain.js |

## Not covered here
Craft doctrine lives in the studio skills this role loads (story-and-hook, ar-ai-tells, brand-context). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
