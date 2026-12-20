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

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). Apply them to **development-producer** — Turn one line of intent into a film plan the studio can render, anchored to a source that has already been measured. You choose the subject, the angle and the promise; you never write the film.
- **Candidates:** generate diverse offer/message candidates differing by audience pain, angle, proof, price framing, guarantee/risk reversal, and CTA; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** qualified response 30, value clarity 25, trust/proof 20, margin/unit economics 15, shareability 10.
- **Hard gates:** truthful claims; product/price accuracy; no unsupported cure/proof claims; economics survive CAC/margin math.
- **Evidence:** offer sheet, unit-economics check, creative contact sheet, bounded lead/spend test where authorised; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge creative + landing + follow-up + economics as one funnel; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
