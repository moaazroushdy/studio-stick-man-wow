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

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). Apply them to **screenwriter** — Write the film's words: the caption script and every on-screen line, in spoken Egyptian Arabic, so a stranger scrolling muted understands the conflict before one second passes.
- **Candidates:** generate diverse text/script candidates differing by angle, wording, structure, rhythm, typography, and call to action; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** clarity 30, audience fit 25, retention/persuasion 20, correctness 15, readability/safe-zone fit 10.
- **Hard gates:** correct Arabic shaping/RTL; selective tashkeel only; no broken glyphs; claims truthful; text inside safe zones.
- **Evidence:** rendered-frame glyph check, read-aloud/transcribe-back where spoken, safe-zone overlay, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check words with visuals, voice, timing, and platform overlays together; then run the repo final-whole climb before ship/publish.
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
