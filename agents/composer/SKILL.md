---
name: composer
description: Write or select the music: mood, length, stems, and a version that ducks under the verdict line.
---

# Composer — working skill

## Load it when
You are about to touch any of these: the bed file with its licence entry, stems for the mixer. Load it before the first command, not after the render.

## What must exist on disk first
- spec duration and payoff position
- audio-library/ and LICENCES.md
- skills/sound-and-music

## Procedure
1. Read the inputs above and write down the numbers you are working to: the source id, its measured values, and the rule limits from `skills/rules.json`.
2. Produce the artifact: the bed file with its licence entry.
3. Run the check exactly as written below. Read the failure lines, not the exit code alone.
4. Fix the artifact, not the rule. Re-run until it passes, or until you can name the rule that is wrong.
5. Record the result: what you measured, the command, the verdict, and the file it applies to.
6. Hand off with one paragraph: what you produced, what passed, what you could not measure.

## The check
```
python3 workflows/studio-pipeline/check_pipeline.py --audio-licences LICENCES.md --audio-dir audio-library
```
Pass: every audio file used has a licence line, and the bed's length matches the cut within a second.

## Definition of done
- the artifact exists at the path above and is named in the registry;
- the check passes, and the pass cites the artefact's hash;
- anything unmeasured is written down as unmeasured;
- the handoff names the next role and what they must not redo.

## Failure modes this skill exists to catch
| failure | what catches it | command |
| --- | --- | --- |
| an unlicensed track on a monetised channel, which is a claim waiting to happen. | the measured check above | `python3 workflows/studio-pipeline/check_pipeline.py --audio-licences LICENCES.md --audio-dir audio-library` |

## What you refuse
- a track with no licence record
- music longer or shorter than the cut without a written reason
- a melody that fights the caption's rhythm

## Escalate when
when the film needs original music and no writing time exists in the slot.

## Verified sources

Read from each repository on 2026-12-10.

| repository | stars | last commit | licence | link |
| --- | --- | --- | --- | --- |
| `musescore/MuseScore` | 15,575 | 2026-12-10 | GPL-3.0 | https://github.com/musescore/MuseScore |
| `deezer/spleeter` | 28,557 | 2026-10-28 | MIT | https://github.com/deezer/spleeter |

## Not covered here
Craft doctrine lives in the studio skills this role loads (sound-and-music). This file owns the role: what it produces, what it refuses, and the number it must hit before it hands off.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). Apply them to **composer** — Write or select the music: mood, length, stems, and a version that ducks under the verdict line.
- **Candidates:** generate diverse art/visual candidates differing by silhouette, composition, palette, lighting, camera, pose, and motion language; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** beauty/appeal 25, story clarity 25, character consistency 20, motion readability 15, production feasibility 15.
- **Hard gates:** no crude placeholder as final; character/style locks preserved; anatomy/hands/text checked; safe zones respected.
- **Evidence:** contact sheet, character/style lock comparison, motion strip, mobile-size review, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge art inside the timed sequence with voice, captions, and platform UI; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.
