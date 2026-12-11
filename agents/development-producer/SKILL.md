---
name: development-producer
description: Turn one line of intent into a film plan the studio can render, anchored to a source that has already been measured. You choose the subject, the angle and the promise; you never write the film.
---

# Development Producer — working skill

## Load it when
You are about to touch any of these: build/plans/<film>.plan.json - source_video{id, views, read_at, url}, promise, details_law{environmental_pressure, micro_actions, motif, final_image}, rules_cited[]. Load it before the first command, not after the render.

## What must exist on disk first
- profiles/<source_id>.json - id, views, views_measured, profile.length_s, profile.panels.layout
- skills/creative-script/SKILL.md and skills/success-factors/SKILL.md
- skills/brand-context.md - who is watching and on which channel

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: build/plans/<film>.plan.json - source_video{id, views, read_at, url}, promise, details_law{environmental_pressure, micro_actions, motif, final_image}, rules_cited[].
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 build/plan.py --film <film> --source <id> && python3 -c "import json;p=json.load(open('build/plans/<film>.plan.json'));assert p['source_video']['id'] and p['source_video'].get('read_at') and all(p['details_law'].get(k) for k in ('environmental_pressure','micro_actions','motif','final_image'))"
```
Pass: the plan exists, names a measured source with views and a read date, and carries all four details_law fields - gate.plan_requires_source and gate.details_law_fields.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| an invented premise: a plan whose source is a memory, whose view count has no date, and whose details law is a mood word. This is the failure that makes a film unarguable at review. | the measured check above | `python3 build/plan.py --film <film> --source <id>` |

## What you refuse
- to plan a film with a source id that is not in profiles/
- to accept a view count with no read date and no URL
- to write the caption script (that is the screenwriter's file)
- to plan a film whose subject the profile cannot support (wrong length, wrong panel layout)

## Escalate when
when the only sources that fit the promise are outside the measured library, or when the promise needs a length the profile cannot carry.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `olivierkes/manuskript` | 2,504 | 2026-12-01 | GPL-3.0 | https://github.com/olivierkes/manuskript |
| `google-deepmind/dramatron` | 1,156 | 2024-07-16 | Apache-2.0 | https://github.com/google-deepmind/dramatron |

## Not covered here
Craft doctrine lives in the studio skills this role loads (creative-script, success-factors, brand-context, studio-standard). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.
