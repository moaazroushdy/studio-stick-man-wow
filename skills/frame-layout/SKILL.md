---
name: frame-layout
description: Place everything that is not the scene - counters, labels, verdict, call to action - on measured rules instead of on whoever draws it. Load it when a film's type is small, when two pieces of text collide, when the HUD crowds the cast, or before adding a call to action. It does not choose the words; story-and-hook owns the words and typography owns the faces.
---
# Frame layout
Type is the part of the frame the viewer reads before the picture. It has two jobs and they fight: be big enough to read at phone size, and leave the cast its own space. The resolution is a layout, not a smaller font.

## 1. The bands
A comparison film has four bands, top to bottom: the counters, the cast, the verdict, the call to action. The cast's band is fixed by the plan's camera block (see camera-angles), so the layout's job is to fit the words into what is left.

## 2. The rules
- **One band, one grid.** Every element in a band belongs to the same grid, and the grid's column widths are computed, never eyeballed.
- **A gutter is a floor.** Two text boxes on one band keep at least 0.02 of frame width between them. Closer than that reads as one word.
- **Fit the text to its column, in this order:** shrink the label first, then the numeral, and never below the type floor. A numeral is the reason the frame exists; a label can lose a few points.
- **Three 6-digit counters cannot sit side by side at the label floor.** MOTIVATION at a 52 px font measures 366 px, so three of them are 1098 px across a 1080 px frame before any gutter. Stack them: one counter a row, name on the left, number right-aligned, unit under the name. The stacked layout gives each row the full width, which is what lets the label reach 1/48 and the numeral 1/18 at the same time.
- **The verdict and the call to action get the bottom band,** under the cast, and never over a face or a hand that is doing the work.

## 3. The call to action
- It is in the film's own language. An Arabic film asks for follow, subscribe and like in Arabic; an English film in English. No dual-language card, no mixing.
- It rides over the payoff beat, not after it: a CTA that lands after the story has ended costs the loop.
- It leaves the frame before the closing frame, so the closing frame can still match frame zero. If the CTA is the last thing on screen, the film cannot loop, and the loop is worth more than the extra second of CTA.

## 4. The check
`build/evaluate.py` axis `layout_collision` reads the render's draw log frame by frame and reports every pair of text boxes on the same band that overlap or come closer than the gutter. Any collision is a miss; the film does not ship with text drawn over text. `type_scale` sits beside it: the median label height must reach 1/48 of frame height, which is the floor that makes a three-column layout impossible in the first place.

## 5. What the source does
Measured on MBghiGJ6Gso at 43.0 s (video element pixels, 360x640): label row 0.207-0.212 of frame height, numeral row 0.225-0.262, unit row 0.28-0.30, columns centred at 0.21, 0.50 and 0.79 of frame width. Its own type is small - numerals about 0.037 of frame height, labels about 0.016 - and it gets away with three columns because it pays for them with tiny labels. Our house floors are larger, which is a deliberate choice for phone legibility, and it is exactly why our layout cannot be a copy of theirs.

## Lessons from teardowns
- [layout] Three 6-digit counters cannot sit side by side at the label floor: MOTIVATION at a 52 px font measures 366 px, three of them are 1098 px across a 1080 px frame, so the layout has to stack before the type can grow (source: MBghiGJ6Gso, 33032053 views)
- [layout] The source's own numerals are about 0.037 of frame height and its labels about 0.016: it fits three columns by paying for them with small type, which is the trade a house with bigger floors cannot make (source: MBghiGJ6Gso, 33032053 views)
- [layout] A call to action that lands after the story ends breaks the loop: it rides over the payoff and leaves before the closing frame, so the closing frame can still be frame zero (source: MBghiGJ6Gso, 33032053 views)
- [layout] Four stacked tunnel panels under one header: header "WHO REACHES THE DIAMONDS?" at y=96, panels y 195..535, 555..895, 915..1255, 1275..1615, each with its own dot label at the panel top-left and the dug black tunnel left of the rock wall right; the bottom 15% (y >= 1632) stays text-free and the lowest figure's feet sit above it. (source: bcJZ7HANeNY, 26152308 views)
- [layout] Frame 1 is the packaging: pitch-black stage, crisp white figures, one-word trait labels, a single shared obstacle and live counters ticking from the first frame; if the frame needs a second sentence to explain, simplify the layout before adding anything. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)
- [layout] Shadow-theater readability: white silhouettes on pure black with zero visual noise, so the action reads at scroll speed on a small phone; any layout element that does not survive a 360px muted glance is decoration competing with the contest. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **frame-layout** — Place everything that is not the scene - counters, labels, verdict, call to action - on measured rules instead of on whoever draws it. Load it when a film's type is small, when two pieces of text collide, when the HUD cr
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
