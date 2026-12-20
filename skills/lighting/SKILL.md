---
name: lighting
description: Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subject does not separate from the background. It owns key direction, contrast ratio, lit/unlit areas and the light change at the turn. It does not choose colours (colour-and-grade) or framing (cinematography).
---
# Lighting
Light is how the viewer knows where to look, and what time of day it is, and whether something is wrong. In a drawn film you have no real light, so you invent it and then you hold it consistent.
Contributes to studio-standard: gate G4, factors L1, L2, L6, L7.
## 1. One key per scene, written down
Every scene states: **key direction, key height, key softness, and what is left dark.**
``
scene 2 - the queue room
key: upper left, 45 degrees, hard edge
fill: none; background wall at 60% value
dark: the floor under the pile, the space behind the belt
``
That note is not decoration. It is what stops shot 4 from being lit from the right when shots 1-3 were lit from the left, which is the single most common way a drawn film looks amateur.
## 2. The separation rule
The subject must differ from what is behind it by **value or hue**, at phone size, in motion.
- Value first: a light subject on a mid background, or a dark subject on a light one. Aim for at least 25% value difference on the subject's silhouette.
- Hue second: never two similar mid-tones touching.
- Test: convert a frame to grayscale. If the subject merges into the background, the shot fails regardless of colour.
## 3. Contrast ratios, by job
| Job | Ratio (brightest : darkest in frame) | Feel |
|---|---|---|
| Explain, read, teach | 3:1 to 5:1 | clear, flat-ish, nothing hidden |
| Turn, tension | 8:1 to 15:1 | hard, directional, part of the frame gone |
| Payoff, relief | 4:1, warm key | open, readable |
| Comedy beat | 5:1, soft key, no fill | bright and readable beats dramatic |
The turn is where the light changes. A film that is lit the same way in the problem and in the payoff has thrown away a free signal.
## 4. Practical light in a drawn film
- **Rim or edge light** on the subject's key side is the cheapest way to separate it from a busy background.
- **A pool of light** (a lit area on the floor or wall) creates geography without drawing a set.
- **Darkness is a budget**: decide what is not lit, and let that be where the eye does not go.
- **Never light everything evenly** unless the film's whole premise is flat clarity (a diagram film). Even then, one darker area gives the eye a rest.
- **Glow and bloom are expensive in attention.** One glow per shot maximum, on the thing that matters.
## 5. Consistency checks
- Key direction identical across a scene's shots, unless a motivated source changes (a door opens, a screen turns on).
- No shot is 20% brighter than its neighbours for no reason.
- The grade never lifts blacks to grey in one shot and crushes them in the next (colour-and-grade owns the curve; lighting owns the intent).
- Shadows fall in the same direction on the floor, on props and on the subject.
## 6. Your check
- Each scene has a written key note, and every shot obeys it.
- Grayscale test: subject separates in every shot.
- The turn has a visible light change; the payoff is readable.
- No pure black (#000) and no pure white (#fff) in the image area: keep the floor at 4-251.
- At phone size, the important thing is the brightest or the most contrasted thing in frame.
Hands the lighting intent to colour-and-grade as a palette plus a curve, and to movement-and-animation as the direction shadows must follow.
## 7. Volumetric spotlights on a dark stage
Never fake a spotlight with opaque flat ellipses. Build a real lit stage (`build_lit_stage` in `studio.py`):
- Hanging lamp hardware (cord + metallic hood + bright warm bulb) placed above the key action, clear of header text.
- Soft Gaussian-blurred volumetric light cones with vertical alpha falloff descending onto the ground band.
- Soft elliptical floor glow under each lamp + soft dark contact shadows directly beneath feet, tripod legs, and props.
- **Center-lamp verdict dimming:** When header verdict typography enters over a center spotlight (`20.0s..24.0s`), smoothly blend to a dimmed center-lamp stage (`strength <= 0.18`) so the verdict text stands out cleanly without spotlight glare behind it.
## Lessons from teardowns
- [lighting] Render dark-stage spotlights as hanging bulb fixtures with soft Gaussian-blurred volumetric cones, vertical alpha falloff, floor glow pools, and grounded contact shadows rather than flat opaque ovals. (source: jpj3u8o8pv0, 13932201 views)
- [lighting] Dim the center overhead spotlight fixture and volumetric cone smoothly when header verdict typography enters over that zone, keeping text contrast clean without changing other panel lamps. (source: jpj3u8o8pv0, 13932201 views)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **lighting** — Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subject does not separate from the background. It owns key direction, cont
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


<!-- ricksclips-merge:2026-12-20 -->
## RicksClips light merge (owner order 2026-12-20)
Lamps as real lights (core L>=85, halo, warm floor pool), violet-indigo shadows never grey, distance-only haze + dust, depth planes: `skills/ricksclips-color-and-light/SKILL.md` §1-2. Stricter rule wins.
