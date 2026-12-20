---
name: agent-design
description: Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between steps. Load it when setting up a pipeline, a series, or any film big enough to split across agents. It is the DAG and the handoff contracts, not the craft.
---

# Agent design

A production that is split across agents fails at the seams, not in the craft. So design the seams: one owner per artifact, one format per artifact, and a check at each handoff.

Contributes to studio-standard: the crew table, and gate G5's evidence trail.

## 1. One artifact, one owner

Every file in the film has exactly one agent that writes it and everyone else reads it. Two writers on one file is the most expensive mistake in a pipeline.

| Artifact | Owner | Format | Consumers |
|---|---|---|---|
| brief.md | story-and-hook | the one line, audience, promise | everyone |
| script.md | story-and-hook | beat table: t, caption, picture job, sound cue | production-design, edit |
| cast.md | character-design | shapes, expressions, drawing functions | movement, production |
| stage.md | production-design | named states, prop list, scale | cinematography, render |
| shots.md | cinematography | the six-layer table | lighting, movement, edit |
| timeline.json | render-pipeline | machine-readable: shots, cues, captions | render, audio, qa |
| mix.wav | sound-and-music | stems plus a level log | render, qa |
| film.mp4 | render-pipeline | 1080x1920, 30fps | qa, the client |
| qa.md | qa-gate | gate results with evidence | the client |

## 2. The DAG

```
idea -> brief -> script -> cast + stage -> shots -> timeline -> frames -> mix -> mux -> qa -> deliver
```

Rules:

- **A node starts only when its input artifact exists and is final.** Re-planning a finished node is how a pipeline loses a day.
- **Parallel where independent**: cast and stage can run together; frames and mix can run together because both read the same timeline.
- **One integration point**: the timeline. Everything downstream reads it, nothing downstream invents its own copy of a time.

## 3. Handoff contracts

A handoff is a file plus a one-line summary. Never a conversation. Each handoff states:

1. What was produced (path).
2. What the receiver must not change.
3. What is uncertain.
4. What the receiver owes back.

The last one is the one everybody forgets, and it is the one that makes a pipeline feel like a team.

## 4. Verification between agents

- The receiver verifies the input against its own needs before starting, and reports a mismatch immediately rather than improvising a fix.
- **A report of "done" is not evidence.** Evidence is the artifact plus a measurement: a frame, a timestamp, a level, a count.
- Every agent reports failures with the frame or timestamp, never with an adjective.
- If an agent cannot do its job, it says so in one line with what it tried. Silence is the only unacceptable output.

## 5. Bounded retries

- One fix round per gate. Fix everything found in one pass, then check once more.
- After the second check, anything bigger than a level or a frame goes to the client as a stated limitation, not a silent rewrite.
- Never re-render a whole film to fix one shot. The frame function is deterministic; render the shot.

## 6. Scaling to a series

For a series, the agents stay and the inputs change:

- The **standard and the crew are fixed**; the idea, script and cast vary per episode.
- Keep `episodes.md`: number, one line, hook type, mechanism, echo line, runtime. It is the series' memory and it is how you avoid shipping the same film five times.
- Reuse the drawing functions and the stage kit across episodes; never reuse the story.

## 7. Your check

- Every artifact has one owner, one path, one format.
- The DAG has no cycles and no orphan inputs.
- Each handoff has a stated "what you owe back".
- Every agent's report contains a measurement, not an opinion.
- Retries are bounded and the client hears about anything unresolved.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **agent-design** — Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between steps. Load it when setting up a pipeline, a series, or any film big eno
- **Candidates:** generate diverse design candidates differing by concept, hierarchy, layout, type/colour, density, component states, and motion; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** task comprehension 25, hierarchy 20, usability 20, trust/action 15, aesthetics/signature 10, RTL/accessibility 10.
- **Hard gates:** console clean; no overflow; contrast/focus/targets pass; all states designed; Arabic/RTL intact.
- **Evidence:** same-content mobile/desktop screenshots, task flow, deterministic checks, blind pairwise finalists; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify the whole flow in the real browser/device sizes, including empty/error/loading states; then run the repo final-whole climb before ship/publish.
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
