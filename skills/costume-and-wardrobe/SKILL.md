---
name: costume-and-wardrobe
description: Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters, a role-driven story (the operator, the customer, the on-call engineer), or when two characters are hard to tell apart at phone size. It owns silhouette difference, role markers and wardrobe continuity.
---

# Costume and wardrobe

In a 30-second film you have no time to explain who someone is. Wardrobe does it in one glance: a hat, a lanyard, a phone in hand, a uniform.

Contributes to studio-standard: gate G4, factors P4, P10, P11.

## 1. Silhouette first

At thumbnail size, a character is a shape. Before any detail, each character must be identifiable from a filled black silhouette.

- Give each character **one dominant shape difference**: a hat, a different head shape, a bag, a long coat, a tool held in a fixed hand.
- Two characters in the same silhouette with a different colour is a failure: colour is the first thing lost in a small, moving, compressed video.
- The protagonist gets the most distinct silhouette and the accent colour. Everyone else is support or ink.

## 2. Role markers

One prop or garment per role, used consistently:

| Role | Marker | Reads as |
|---|---|---|
| Operator / on-call | headset or pager in hand | someone who will be woken up |
| Customer / user | shopping bag, phone, plain clothes | someone with no context |
| The system | not a person; a machine body, a door, a pipe | an entity with rules |
| The fix | a toolbox, a clipboard, a second pair of hands | an intervention |
| The problem | never a costume; always a colour and a shape | the anomaly is not a person |

Rule: **the problem is not dressed as a person.** If the failure is a monster with a face, the film becomes about that character instead of the mechanism.

## 3. Continuity

- Write the wardrobe once in the cast sheet: colours, markers, which hand holds what.
- Wardrobe does not change mid-film without a story reason. A costume change is a cut the audience will read as a new scene.
- If a character must change (a uniform put on, a badge removed), that change is a beat with its own shot, not an accident between frames.

## 4. Economy

- **Two or three characters maximum** in a 30s film. More than that and no one is a character, they are a crowd.
- A crowd is drawn as repeated simple shapes, one colour, no faces. It reads as "many" and costs nothing.
- Hands are where wardrobe lives: what a character holds tells you their job faster than any uniform.

## 5. Your check

- Silhouette test: fill every character black, at 40px tall. Each is still distinguishable.
- Role test: cover the captions. Can you still tell who does what?
- Continuity: the cast sheet matches the frames, every shot.
- The problem has no face and no costume, only a colour and a shape.
- No more than three named characters.

Hands the cast sheet (shapes, markers, colours) to character-design for the drawing, and to production-design so props match the hands that hold them.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **costume-and-wardrobe** — Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters, a role-driven story the operator, the customer, the on-call engineer,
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
