---
name: production-design
description: Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and when a frame looks empty, cluttered, or the viewer cannot tell what they are looking at. It owns staging, prop truth and the visual grammar of the mechanism.
---
# Production design
The set is an argument. Every object in frame either explains the mechanism or takes attention away from it.
Contributes to studio-standard: gate G4, factors P3, P4, P6, P7, P9, P11, P12.
## 1. Stage the mechanism, not a room
An explainer needs a stage that makes the mechanism visible: a belt for a queue, a pipe for a flow, a door for a gate, a shelf for storage, a funnel for a bottleneck. Choose the physical metaphor that already exists in the idea, and then draw it once, well.
- **One metaphor per film.** A queue is a belt. It is not a belt and a river and a queue of people.
- **The metaphor must survive the mechanism.** If the belt has to carry three different object types, the belt must be able to; a metaphor that breaks at step 2 is the wrong metaphor.
- **Do not illustrate the words; build the thing.** A caption that says "it retries" wants a door being knocked on again, not a retry icon.
## 2. Scale
- Put a **known object** in any frame where scale matters: a person, a door, a box the size of a person, a hand.
- The subject at a key beat occupies **at least a third of frame height**.
- Consistency: the same object keeps its size relative to the character across shots. A box that is knee-high in shot 2 and waist-high in shot 4 tells the audience the film is careless.
## 3. Layout, in a vertical frame
1080x1920 has room above and below. Use it:
- **Top 120px and bottom 300px are dead**: platform UI and captions live there. Nothing important inside them.
- **The action lives in the middle band** (roughly y=380 to y=1500).
- **Stack, do not spread**: a vertical frame wants layers (foreground object, subject, background wall), not a wide arrangement.
- **One focal point**: the brightest, most contrasted, most moving thing is the thing you want seen. If two things compete, remove one.
## 4. Props
- Every prop must be recognisable at 390px wide, which is a phone. If it needs a caption to be identified, redraw it bigger or simpler, or remove it.
- Props obey physics: they fall, they stack, they take space. A prop that passes through the floor breaks the world.
- A prop that appears in one shot and not the next must have left for a reason.
- Draw props with the same line family as the cast (character-design owns the family).
## 5. The stage's states
Write the set as a small number of states, each a full description, so the render can reproduce it exactly:
``
state A - running: belt at y=1100, boxes spaced 220px, wall clean, green lamp
state B - jammed: same belt, red box at x=540, boxes piled left, red lamp, wall shadow deeper
state C - parked: side door open at right, red box inside, belt clear, lamp green
``
A film is a sequence of stage states, each with a duration and a transition. That is what makes a 30s film buildable and reviewable.
## 6. Your check
- Cover the captions: the picture still tells you what the mechanism is.
- Every prop identifiable at 390px wide.
- A scale reference exists in every frame where size matters.
- Nothing important in the dead zones; one focal point per frame.
- Stage states are written, and the frames match them exactly.
- No prop appears or vanishes without a reason.
Hands the stage states and the prop list to cinematography (framing per state) and to render-pipeline (as scene functions).
## 7. Five depth layers, squint value bands & ground-scroll references
- **Squint test (5 value bands):** A frame must separate into distinct value tiers (dark void, mid lit wall/cones, textured floor, shaded props, brightest focal cast) so squinting at 180x320 still reveals depth immediately.
- **Ground-scroll reference marks:** When a character walks/pushes or a stone rolls inside a locked-off frame, place continuous scrolling floor pebbles/scuffs/crumbs synced to `scroll_at(t)` so travel speed is unmistakable even without camera panning.
- **Zero prop/label overlap:** Keep >=12px clearance between every prop, character, and panel label; verify via `layout_log`.

## Lessons from teardowns
- [staging] Use five distinct value bands plus continuous ground-scroll debris/marks synced to character stride so locked-off comparison scenes convey real physical travel. (source: jpj3u8o8pv0, 13932201 views)
- [production-design] Classify a long-form source before mining: podcast, interview, tutorial, lecture, commentary, debate, vlog, other; plus density low/medium/high. The classification tunes the mining prompt, it never changes the gate. (source: ai-shorts-gen, 2026-12-11)
- [production-design] Chunk long sources: videos over 30 minutes are mined in 20-minute windows with 60 seconds of overlap so a highlight crossing a boundary is not missed; re-apply global dedupe across chunks. (source: ai-shorts-gen, 2026-12-11)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **production-design** — Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and when a frame looks empty, cluttered, or the viewer cannot tell what t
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
