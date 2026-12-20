---
name: background-art
description: Background Art — الخلفية (owner order 2026-12-19, classroom reference). Environment design that tells the story — perspective walls/floor, story props (clock, board, posters, trophies), warm light palette system, texture/grain, L0/L1 parallax separation, Arabic signage typeset in the render layer, background never stealing focus from the hero. Pairs with scene-composition, background-motion, faces-expressions.
---

# Background Art — الخلفية

Owner reference (2026-12-19): cream walls, teal wainscot, terracotta floor,
wall clock, bulletin board, Arabic sign «هدوء، امتحان», posters, trophies,
bunting, ceiling fan. Rich but calm: the hero still owns the frame.

## Build order (back to front, each its own layer)
1. **L0 architecture:** back wall + side wall + floor as three value planes
   (floor darkest/warmest, back wall lightest, side wall between). One-point
   or two-point perspective declared; horizon at hero eye level ±10% frame
   height. Floor boards/tiles converge to the vanishing point — they are
   leading lines, not decoration.
2. **L0.5 wall dressing:** clock, board, posters, sign, shelves — placed on
   the thirds grid, sized by perspective (farther = smaller + lighter).
   Every prop must earn its place: story (exam clock), place (trophies =
   school), or motion host (fan, bunting for background-motion). No random
   clip-art scatter.
3. **L1 midground set:** desks/tables/shelves in depth rows, each row a
   scale step, contact shadows, props on surfaces (bottles, papers, pencils)
   with the same light direction as the characters.
4. **Light:** one declared light source; warm key (cream/amber) + soft
   shadows falling one way; window glow shapes on wall/floor. Light
   direction is a continuity lock across scenes.

## Palette system (warm light, measured)
- Base: cream `#FFF3DC`-family walls, one saturated band colour (teal
  `#1F7A72`-family wainscot), warm floor (terracotta/brown).
- Background saturation ≤ 60% of hero saturation; background value contrast
  compressed (no pure black/white in BG except the clock face/sign text).
- Hero hue reserved: if hero wears red, no red poster at full strength.
- Palette declared as HEX in the style bible, sampled from the approved
  proof frame, reused verbatim every scene (motion-graphics-style-clone law).

## Texture without noise
Flat shapes + one grain pass (2–4% opacity) + soft vignette ≤8%. Paper/
board surfaces get 1–2 tone steps, never photographic texture. Line weight:
architecture lines thinner and lighter than character outlines, so figures
pop by line hierarchy as well as colour.

## Arabic signage law
All signage text («هدوء، امتحان», board notes, poster words) is typeset in
the render layer with a real Arabic font, words only, never baked into
generated imagery, never split by characters. Sign text must be legible at
168px or deliberately abstract (coloured note rectangles with 2–3 fake text
lines — honest abstraction beats garbled glyphs; garbled Arabic = veto).

## Focus discipline (hard gates)
- Squint test: blurred frame, hero is still the first read.
- Background detail density decreases with distance from hero.
- No BG element moves faster or brighter than the hero action
  (background-motion subtlety budget).
- Proof frame judged avg ≥8, no axis <7 (focal clarity, beauty, suitability,
  hierarchy, colour/light, consistency, craft, motion readiness).

## Bounded Hill-Climb Contract
- Candidates: 5–8 background directions (palette, prop set, perspective,
  density) at proof-frame fidelity.
- Objective: story/place read 25, hero focus kept 25, beauty 20, parallax
  separation 15, continuity reusability 15.
- Hard gates: L0/L1 separable layers; Arabic signage clean or abstract;
  squint test passes; palette HEX locked.
- Evidence: proof frame, 168px/grayscale, layer-separation screenshot.
- Budget: standard (beam 3, max 2 rounds/stage, 3 final-whole).
- Ledger: film hill-climb ledger with rejected directions + reasons.

## Sources
Synthesised in own words from OpenToonz/Tahoma2D background levels, Synfig
group/layer hierarchy, Motion Canvas node tree, PixiJS display list.
Verified numbers in references/sources.md. Nothing proprietary copied.

## Element distribution (2026-12-19)
Set elements placed by element-distribution rules: real layout research, grid/aisle logic, sightlines to board/clock, props never collide with hero head/faces/text. Layout sketch precedes set art.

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
