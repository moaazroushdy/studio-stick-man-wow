---
name: colour-and-grade
description: Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks muddy or garish, or when text contrast fails. It owns the five-colour limit, the accent rule, text contrast and the per-act grade. It does not decide what is lit (lighting) or how big the type is (edit-and-rhythm).
---

# Colour and grade

Colour is a labelling system that the viewer reads without being told. Five colours is a language. Fifteen is noise.

Contributes to studio-standard: gate G4, factors L3, L4, L5, L7, L8, L9, T6.

## 1. Build the palette before the first frame

Write it as five roles, not five hex codes:

| Role | Job | Example (this studio's default) |
|---|---|---|
| Paper / ground | the world, the least saturated colour | warm off-white #F6F1E7 |
| Ink | everything structural: lines, bodies, type | near-black #14161A |
| Support | secondary objects, inactive states | slate #3E4A5A |
| Accent | the one thing that matters in this film | amber #E4A11B |
| Alarm | failure, poison, the thing that breaks | red #C4442E |

Rules:

- **One accent per film.** It marks the idea. If two things are accented, the viewer has two ideas.
- **The accent covers ≤15% of the frame.** An accent everywhere is a background.
- **One colour, one meaning, held to the end.** If red means poison at 3s, red cannot mean "important" at 20s.
- **Backgrounds are the least saturated thing in frame.** Saturation is attention.
- **Never two similar mid-tones adjacent** (a mid-blue shape on a mid-grey wall). Change value, not just hue.

## 2. Colour as the story's spine

A three-act colour move, decided before drawing:

- **Problem**: palette is correct but cool or dulled. The accent is absent.
- **Turn**: the accent enters, on the thing that changes.
- **Payoff**: the accent is now normal in the frame, and the frame is warmer or clearer.

That single arc does more for "I understood it" than any single beautiful frame.

## 3. Text contrast, measured not eyeballed

- Body and caption text: **≥4.5:1** against its backing; 7:1 for small text.
- If the text sits on the picture, give it a backing: a solid plate, a scrim, or a 3px stroke. Do not rely on luck.
- Measure it: sample the text pixels and the backing pixels from the encoded frame, compute the ratio. Two decimals. If you cannot measure it, you cannot claim it.
- On a phone in daylight, 4.5:1 is the floor, not the target.

## 4. Grade rules for a drawn film

- Keep **black at 6-14** and **white at 240-250**, never 0 and 255. Pure black and pure white look like a template.
- **One grade for the whole film.** A per-shot grade drift is the second most common amateur tell after inconsistent lighting.
- **Slight warm lift in the highlights** reads as film; a neutral digital look reads as a slide deck.
- **Add grain sparingly, in ffmpeg not in the frame loop.** Grain drawn per frame kills compression and slows the render.
- **Vignette only if it does a job**: focus, or a scene that closes in. One value for the film.

## 5. Your check

- Palette has exactly five roles; the accent appears only on the idea.
- Grayscale test passes (this is shared with lighting).
- Every text run measures ≥4.5:1 on the encoded frame, with the number recorded.
- Blacks are not 0, whites are not 255.
- Contact sheet shows no shot that drifts in temperature from its neighbours.
- The colour arc matches the three acts: accent absent, accent entering, accent normal.

Hands the final palette and the per-act grade to render-pipeline as constants in the frame function, so no shot can drift.

## Lessons from teardowns
- [colour] One hue per film with the cast in white against it: 22 deg amber (EmFCKBm33CU, 32,910), 200 deg blue (fCuHLv8N8LM, 747,520), 124 deg green (7owqvI9foy4, 471,635), 353 deg red on a 74-97% near-black stage (FGbp4MGzWuE, 328,746). (source: 7owqvI9foy4, 471635 views)
- [grade] Bright elements against the frame median measure 5.1 to 14.3 in contrast across the five films, so all of them read muted; the darkest stage (74-97% near-black) still holds 5.2. (source: FGbp4MGzWuE, 328746 views)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **colour-and-grade** — Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks muddy or garish, or when text contrast fails. It owns the five-colour lim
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
## RicksClips colour merge (owner order 2026-12-20)
Measured Lab targets, violet shadows, real lamp pools, warm grade and palette hexes live in `skills/ricksclips-color-and-light/SKILL.md` §1 with before/after proof. Stricter rule wins; channel dark identity (#0B0B10/white/#FF3B30/#FFAA3C) stays for stickman lane, warm painted-world craft adopted for story lane + grade layer.
## VIVID CARTOON DEFAULT (owner order 2026-12-21)

For cartoon films in this studio, vivid is the default, not an option:
flat colour fields with pushed saturation/chroma (CIELAB L50 ≥ 52,
chroma p90 ≥ 52, highlight 2–5% > L90, warmth b* ≈ +16), saturated
violet-indigo shadows never grey, lamps as real light, grade =
contrast + saturation ×1.3 + warmth, no ACES on painted colour.
Muted/desaturated is allowed only as a declared story beat (problem act)
that the payoff act visibly out-vivids. Full system:
skills/palette-and-costume-casting/SKILL.md (VIVID CARTOON COLOUR LAW).
