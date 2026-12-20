---
name: camera-angles
description: Read the camera angle off a source film, write it into the plan as numbers, and refuse a shot whose rendered frame does not match it. Load it before a shot is planned, and whenever a film's figures look wrong in a way that is really the camera - the wrong side, the wrong height, a cast that fills the wrong share of the frame. It does not choose the story, the look or the lens language; cinematography owns those.
---
# Camera angles
A shot is a position in space before it is a picture. When the angle is wrong, every other craft decision is spent drawing the wrong view well.

The angle is not a mood. It is four numbers a renderer can draw from and a check can measure back out: **azimuth** (which side of the subject the camera is on), **elevation** (level, above, below), **lens** (how much nearer things grow), and **height** (where the horizon sits). Add **framing** - the share of frame height the cast fills - and the shot is closed.

## 1. Read the angle off the source, in this order
1. **Azimuth.** Look for a facing side: a profile edge, an eye, a lit cheek, a near shoulder drawn in front of the far one. No facing side and a silhouette that mirrors about its own axis means **behind**. A back view is the default for these films because it makes the body a shape instead of a character, and because the counter is the character.
2. **Elevation.** Find the horizon the floor runs to, and compare it with the subject's own height. Horizon at the hip or eye row is **eye**. A ground plane seen from above the subject's head is **high**. A figure whose feet sit low and whose body foreshortens upward is **low**.
3. **Lens.** Compare the nearest figure with the furthest. A long lens grows the near one by under 10%; a wide lens by 40% or more, and the set's verticals converge.
4. **Height.** Where the horizon lands in frame, as a row.
5. **Framing.** The share of frame height the cast fills - measured as the block from the highest hands to the lowest figure, not as one figure.

## 2. Write it into the plan, with its evidence
The plan's `camera.shots[]` carries azimuth, elevation, lens, camera_height, and a `framing` block of rows and shares. Every field carries the line of evidence that produced it, because the next run has only the plan.

The renderer does not carry these numbers in its own source. `build/camera.py` reads the block and returns rows: `bar_y`, `ground_y`, `cast_bottom_y`, `figure_h`, `horizon_y`, and a depth scale per lens. A film that hardcodes where its bar sits is a film whose camera can drift without anyone noticing - and film10 did exactly that for three runs.

## 3. The check
`build/evaluate.py` axis `camera_angle` measures the rendered frame back out and refuses a shot that does not match the plan:
- `cast_top` (the highest hands) against the plan's bar row, within 0.06 of frame height
- `cast_bottom` (the lowest figure) against the plan's cast bottom, within 0.045
- `figure_h` (the tallest single figure) against the plan's figure height, within 0.06
- `symmetry` (mirror overlap of that figure about its own axis) at or above 0.60 when the plan says the azimuth is behind

Measurement rules that matter, learned the hard way: blank any full-width bright row (the bar, a ground line) before separating figures, or three bodies joined by a bar read as one; split a column of figures on a real row gap, or the one still hanging and the one who quit merge into a 0.43-tall body; and measure where no overlay text sits, or the verdict line joins the cast.

## 4. What the numbers look like on a real source
Measured on MBghiGJ6Gso (50 s, 33,032,053 views read on the watch page 2026-12-11) by drawing the video element's own pixels to a canvas at 8.0, 20.0 and 43.0 s and taking the bright-pixel row profile:

| row | share of frame height |
|---|---|
| highest hands | 0.406 |
| bar | 0.425 |
| wall base | 0.716 |
| lowest figure | 0.825 |
| cast block | 0.420 |
| one hanging figure | 0.28 at 43 s, 0.19 at 20 s |

## 5. Your check
- The plan's camera block names azimuth, elevation, lens, camera height and framing, each with its evidence.
- The renderer reads the block; no camera number is typed into a film file.
- `evaluate.py` reports `camera_angle` clean, and the numbers it prints are the plan's numbers.
- A shot whose measured angle differs is refused, not accepted with a note.

## Lessons from teardowns
- [camera] The cast block - highest hands to lowest figure - is 0.420 of frame height in the source, and one hanging figure is 0.28: the film's framing is the block, not the figure, and a run that sizes the figure to the block's share draws a body twice too big (source: MBghiGJ6Gso, 33032053 views)
- [camera] The bar sits at 0.425 of frame height and the wall base at 0.716, so the hanging feet just clear the wall base; ours sat at 0.344 and left a dead band of floor under the bodies (source: MBghiGJ6Gso, 33032053 views)
- [camera] A vertical share read off a page screenshot is inflated by the crop: 336x506 out of a 640-row frame multiplies every share by 1.265, which is how 0.42 became 0.53 in a plan and sent the next run to double a figure that was already right (source: MBghiGJ6Gso, 33032053 views)
- [camera] A back view is symmetric about its own axis: measured mirror overlap 0.72-0.94 on the source's figures against 0.29-0.57 for a three-quarter view, so symmetry is the cheapest azimuth check a 2D renderer can be held to (source: MBghiGJ6Gso, 33032053 views)
- [camera] A hanging arm is nearly straight - the shoulder-to-hand reach is 0.32-0.37 of figure height against 0.36 of arm length - so a two-bone IK's law-of-cosines elbow folds it into a right angle and reads as a broken arm; the elbow bows outward by about a tenth of the arm (source: MBghiGJ6Gso, 33032053 views)
- [camera] A long lens is a depth decision: at 85 mm a figure 220 px nearer the camera grows 9%, at 24 mm it grows 44%, so the lens is what decides whether the foreground figure separates from the one on the bar (source: MBghiGJ6Gso, 33032053 views)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **camera-angles** — Read the camera angle off a source film, write it into the plan as numbers, and refuse a shot whose rendered frame does not match it. Load it before a shot is planned, and whenever a film's figures look wrong in a way th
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
