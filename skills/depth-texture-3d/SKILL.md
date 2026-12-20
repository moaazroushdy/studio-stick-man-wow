---
name: depth-texture-3d
description: Make a code-drawn frame read as deep, textured 3D instead of flat vector art. Load it when a frame looks flat, when the background is one gradient, when props read as symbols, or when the source reference has sunset, desert, water or any layered environment. It owns the five depth layers, sunset light, ground texture, figure rim/shadow, faceted props and the depth QC tests. It does not choose the palette (colour-and-grade), the key direction (lighting), or the story (story-and-hook).
---
# Depth, texture and 3D

A flat drawing is not a style choice, it is a missing layer. Depth is built, layer by layer, in numbers: every layer has its own value, saturation and blur, every prop has facets, every figure has a lit side and a shadow on the ground. If a layer cannot be told apart from its neighbour in grayscale, it does not exist.

Contributes to studio-standard: gate G4, factors L1, L2, L3, L6, L7. Source reference for every number below: MindFrame `EmFCKBm33CU` (Boss vs Leader, 14s, 323,054 views) — sunset desert, faceted gold rock, textured ground, thick-outlined figures.

## 1. Five depth layers, always, at 1080x1920

Every exterior frame has exactly five layers, back to front, each distinguishable in grayscale:

| Layer | What lives there | Value / saturation / blur |
|---|---|---|
| 1. Sky | gradient + sun glow + haze band | brightest warm, most saturated, blur 0 (it is the light source) |
| 2. Far | layered mesas, distant tents | 15-25% darker than sky at the horizon, desaturated 30-40% vs sky, soft edges |
| 3. Mid | fence, cactus, crates, near mesas | mid value, mid saturation, hard edges |
| 4. Action | figures, load, wheels, rope | highest contrast in frame, full saturation on accents only |
| 5. Foreground | dark rocks at the bottom corners | darkest layer, 20-35% darker than the action ground, slightly soft (blur 2-4px) |

Rules:
- **No two adjacent layers share a value.** If layer 2 and layer 3 measure within 10% value of each other in grayscale, darken or lighten one by at least 15%.
- **Foreground never covers action.** Foreground rocks sit in the near ground band, 180px or more below the figures' feet line, at the left/right frame edges only, and never above the ground line the figures stand on.
- **Foreground moves fastest, far moves slowest.** Foreground scrolls at 1.4-1.5x the ground scroll rate; far silhouettes are locked (parallax, not drift).
- **One horizon per panel.** Two stacked panels share the same horizon height relative to their own panel; a second horizon inside a panel is a drawing error.

## 2. Sunset sky: gradient + glow + haze, never a flat disc

- **Vertical gradient in three stops, at 1080x1920:** top warm orange `(214, 110, 58)`, mid `(238, 150, 74)`, horizon pale gold `(255, 198, 118)`. A two-colour brown gradient is refused: the source sky reads orange-to-gold, not brown-to-brown.
- **Sun glow, not a sun disc:** the sun is a bright core (radius 50-55px) inside a Gaussian-blurred glow (radius 140-160px, blur 34-40px, warm `(250, 220, 150)`), plus a mid glow (radius 85-95px). A flat disc with a hard outline reads as a sticker.
- **Haze band at the horizon:** a pale warm band 40-70px tall sitting on the horizon line, 20-30% lighter than the sky just above it. It is what separates sky from far mesas.
- **Sun position is locked per film:** upper-right quadrant, 20-25% down the sky band, same x/y in both panels (relative). It never sits on top of verdict text or a counter.
- **Key light follows the sun:** rim light and cast shadows point away from the sun side, consistently, in both panels. Sun on the right means shadows stretch to the left.

## 3. Ground texture: brush strokes and speckle, pebbles <= 12px

- **Pebbles are texture, not props:** radius **3-10px, never over 12px**, low contrast (neighbouring pebble colours within 25% value of the ground), count 140-220 per panel. The old failure was pebbles of radius 8-18px in bright cream `(210, 170, 110)` — they were the loudest thing in the frame.
- **Brush-stroke ground:** 30-50 short horizontal streaks per panel, length 30-70px, width 3-4px, low contrast (within 20% value of the local ground), scrolling with the ground. Streaks are the ground's grain; without them the ground is a flat fill.
- **Speckle:** 80-150 dots of radius 2-4px, darker and lighter than the ground by 10-20%, density increasing toward the camera (bottom of the panel) by 1.5-2x.
- **No bright dots on dark ground.** A light pebble on a dark ground reads as a hole punched in the picture. Light specks sit only on light ground.
- **Ground gradient:** top of the ground band `(122, 84, 48)` to bottom `(88, 58, 34)`, warm, never grey-brown flat.

## 4. Figures: rim light, cast shadow, darker back limbs

- **Back limbs are darker than front limbs by 35-40% value.** A figure drawn with front and back limbs in the same colour is flat by construction.
- **Rim light on the sun side:** a warm line `(255, 208, 140)`, width 3px, offset 2-3px toward the sun along the torso's sun-side edge and the head's sun-side arc. One rim per figure, on the sun side only — a rim on both sides is a neon outline.
- **Head highlight:** a small pale patch on the head toward the sun, 35-40% of head radius, offset toward the light. The head is a sphere, not a disc.
- **Elongated cast shadow + contact shadow, both:** a long soft shadow stretching away from the sun (length 90-110px, height 7px, alpha 80-100, blurred 4px) plus a short dark contact shadow directly under the feet (length 45-55px, height 8px, alpha 140-160). A single round blob under the feet is not a cast shadow.
- **Outline weight is consistent:** 8px outline on limbs, 4px on the head circle, same in both panels and both languages. A figure whose outline changes weight between panels looks pasted.
- **Grey vs white hierarchy is kept:** workers stay grey, Boss/Leader stay white. A 3D rig that forces every figure to the same white erases the hierarchy and is refused.

## 5. Props: faceted gold, faceted rock, wood grain

- **Gold is faceted crystals, never balls or coins:** each crystal is a 5-6 sided polygon (12-20px) with at least two facets — a light facet `(255, 226, 120)` and a mid facet `(232, 184, 60)` — plus a dark outline `(120, 90, 20)`. Gold balls read as a pile of coins; faceted crystals read as treasure.
- **Sparkle glints:** 2-3 four-point star glints per gold load, white-yellow, length pulsing 6-14px on a 1-2s cycle, never all glinting at once. A static sparkle is a sticker.
- **Faceted rock:** the load is a faceted rock, not a box: an irregular polygon (5-7 vertices) with facet lines from a centre point to the vertices, alternating light `(150, 140, 126)` and dark `(78, 70, 60)` facets, dark outline `(34, 30, 26)`. One flat fill with no facet lines is refused.
- **Wood grain on the cart/sled:** at least two horizontal grain lines per plank plus two vertical joints, dark `(70, 46, 28)` on wood `(122, 82, 46)`. Un-grained wood is a brown rectangle.
- **Gold is the only saturated accent besides BOSS red and LEADER amber.** No other prop gets a saturated colour. If a crate or a tent is saturated, it is competing with the gold.

## 6. Grade: warm sunset, blacks 6-14, whites 240-250

- **Warm sunset grade, one grade for the whole film:** warm lift in the highlights, blacks **6-14**, whites **240-250**, never 0 and never 255.
- **Vignette only if it focuses:** a vignette that darkens the corners by more than 15% and does not point at the action is removed.
- **Grain in ffmpeg, not in the frame loop.** Grain drawn per frame kills compression and slows the render (colour-and-grade §4).

## 7. Your check (run on the encoded frame, not the script)

- **Grayscale separation test:** convert a frame to grayscale; all five layers are distinguishable by value, and the figure separates from the ground by at least 25% value.
- **360px phone test:** downscale the frame to 360px wide; the load, the figures and the counter are still readable, and no pebble or speckle is individually visible.
- **Depth-layer test:** cover each layer in turn; removing any one layer changes the frame visibly. A layer whose removal changes nothing is deleted.
- **Muted test:** with sound off, the story (who rides, who pulls, who thinks at 3s) is readable in under 1s from Frame 0.
- **Pebble test:** measure the largest pebble in the encoded frame; over 12px radius is a fail.
- **Sun test:** the sun has a blurred glow halo at least 2.5x its core radius; a hard-edged disc is a fail.

Hands the layer table, the sunset palette and the prop facet rules to render-pipeline as constants in the frame function, and the QC tests to qa-gate as frame measurements.

## Lessons from teardowns
- [depth] Five depth layers at 1080x1920 — sky, far, mid, action, foreground — each 15% or more apart in grayscale value, foreground darkest and 180px below the feet line, never covering action. (source: EmFCKBm33CU, 323054 views)
- [sky] Sunset sky is a three-stop orange-to-gold gradient with a Gaussian-blurred sun glow 2.5x the core radius and a pale haze band at the horizon, never a flat disc with a hard outline. (source: EmFCKBm33CU, 323054 views)
- [texture] Ground pebbles are texture at radius 3-10px, never over 12px, low contrast and denser toward the camera, plus 30-50 low-contrast brush strokes; big bright dots are the loudest thing in the frame and are refused. (source: EmFCKBm33CU, 323054 views)
- [figure] Back limbs 35-40% darker than front limbs, a warm 3px rim light on the sun side only, and an elongated cast shadow plus a dark contact shadow under the feet. (source: EmFCKBm33CU, 323054 views)
- [prop] Gold is faceted crystals with light and mid facets and pulsing sparkle glints, and the load is a faceted rock with alternating light and dark facets, never gold balls or a flat box. (source: EmFCKBm33CU, 323054 views)
- [grade] Warm sunset grade with blacks 6-14 and whites 240-250, grain in ffmpeg not in the frame loop, vignette only if it focuses the action. (source: EmFCKBm33CU, 323054 views)
- [qc] Depth is checked on the encoded frame: grayscale separation of all five layers, a 360px phone test where no pebble is individually visible, and a layer-removal test where every layer matters. (source: EmFCKBm33CU, 323054 views)
- [hierarchy] Grey workers stay grey and Boss and Leader stay white: a 3D rig that forces every figure to the same white erases the hierarchy and is refused. (source: EmFCKBm33CU, 323054 views)
- [prop] Faceted cyan diamonds are the only saturated accent in a near-black mine: buried diamond veins glow cyan-white behind the rock wall and the giant payoff diamond is a faceted crystal with a radial halo, while the tunnel void stays obsidian, the rock strata hold under 15% contrast, and the figures stay white with red strain glow only on the overheating limbs. (source: bcJZ7HANeNY, 26152308 views)
- [hierarchy] Depth serves readability or it comes out: the white-on-black silhouette contrast is the floor the five layers must never break, and any texture, glow or foreground element that adds noise at phone size is removed, because the reference lane wins on zero visual noise, not on richness. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **depth-texture-3d** — Make a code-drawn frame read as deep, textured 3D instead of flat vector art. Load it when a frame looks flat, when the background is one gradient, when props read as symbols, or when the source reference has sunset, des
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
