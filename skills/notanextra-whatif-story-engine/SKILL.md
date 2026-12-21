---
name: notanextra-whatif-story-engine
description: What-If Story Engine (owner order 2026-12-21) — write and direct 6-8min second-person what-if cartoon stories (and 35-60s Shorts cutdowns) in the measured flat-vector grammar of reference XsGxLAZHxaU (Not an Extra, 584,901 views at capture): black round-head suit characters, lavender/navy flat sets, diagonal beams, signage jokes, locked camera, 2.9s shots, 160wpm second-person narration. Original stories/characters only, same construction grammar, deliberately better levers labelled as hypotheses.
---

# What-If Story Engine — محرك قصص «ماذا لو»

Owner order 2026-12-21: "اعمل كارتون زي دا بالظبط… تظبط stickman wow انها
تقدر تكتبلي قصص زي دي شيقة وبالكاميرا والاخراج والحركات دي… ولو طلبت بعد
قصة تانية هتخرجها زي دي بالظبط ويمكن احسن كمان."
Reference measured in `teardowns/XsGxLAZHxaU.md` (444.07s, 1280x720 with
~2.0:1 letterboxed picture, 60fps). Style/construction grammar only —
never the reference's story, characters, dialogue, signage text, or music.
Every new film is an original premise, cast, props and jokes.

## The measured grammar (law, from the teardown)
- **Format:** 1280x720, picture ~2.0:1 letterboxed (bars ~5.6% top/bottom),
  30fps render default (reference file is 60fps; motion is pose-to-pose, so
  30fps carries it — declare if owner wants 60).
- **Pacing:** 151 shots / 444s = mean shot 2.94s, median 2.6s, 20.3 cuts/min,
  p90 4.6s, only 8 shots >=6s. One shot ≈ one short sentence (~7.8 words).
- **Camera:** locked-off is the default (90.1% of in-shot steps show no
  global translation). Movement lives inside the stage: character/prop
  animation, occasional slow push-in on inserts/signs, lateral pan across a
  wide set. No handheld, no whip pans, no facial close-ups.
- **Shot sizes (sampled ±5pts):** wide stage ~43%, waist-up medium ~21%,
  insert/title/label card ~36%. Emotion = eye-shape swap + narration.
- **Narration:** 1,181 words, 159.6 wpm, mean sentence 6.63 words (57.3%
  <=6 words), second person 6.0/100 words, near-gapless (mean gap 0.07s),
  one gag every ~8-10s (inferred ±20%). Setup line → 1-4 word verdict line.
- **Audio:** -14.10 LUFS integrated, -1.31 dBTP, zero silences >=0.5s:
  continuous bed under voice. Our law stays -14 LUFS / <=-1.5 dBTP.
- **Palette (measured bins):** lavender wall `#B8A7D7`, night navy `#353556`,
  pale lilac `#E8D6EF`, near-white `#EEF3F6`, mint `#D1E8EC`, shutter
  grey-blue `#B9C5CB`, deep navy `#18162B`, muted violet `#4C4C6D`,
  near-black heads `#0C0E11`, purple furniture `#6F5293`. Accents <1.5%
  each: window blue, suit colours, poster red/yellow, glow green.
  Day/night = palette swap of identical geometry.
- **Conflict resolution (ricksclips colour/light):** measured reference
  palette wins for this lane. RicksClips saturation targets apply only to
  accent/glow moments (lamps, orbs, stamps) — never re-grade the lavender
  world into violet-indigo. Declared here so the two laws do not fight.
- **Character:** solid-black round head 22-28% of figure height
  (3.6-4.5 heads tall), no nose/ears/neck; one-piece suit, tapered torso,
  thin tapered limbs, black dot hands, tiny coloured shoes, darker zipper
  line only. Face = two white eye marks + tiny white mouth; expression by
  eye-shape swap (dot / half-lid slit / closed arc / O-mouth / arc smile).
  Identity = suit colour + hair silhouette + one accessory.
- **Set:** one hero set reused, flat side-on stage, furniture never moves;
  3-5 translucent diagonal beams (~60-70°) over everything incl. characters;
  secondary sets palette-coded flats; inserts = object on pedestal + glow
  halo; title cards centred type. Depth by layering only, no perspective.
- **Signage jokes:** museum-placard mislabelling is structural (see
  references/story-engine.md). Bold geometric sans, ALL CAPS, kicker line
  over a huge word/numeral, white rounded placards + one red accent, green
  pills for machine/translator output. No burned subtitles in long-form.

## Pipeline (every film, in order — do not reorder)
1. **Stage 0 viral front gate** (bounded-hill-climbing): seed viewer,
   demand evidence, one promise, packaging candidates, hook, retention
   architecture, share/save/comment trigger, emotion arc, score. No script
   before Stage 0 passes or owner override is logged.
2. **Premise + hook tournament:** 5-8 premise/hook candidates (diverse
   mechanisms, hook-taxonomy types) → beam 3 → blind pairwise → winner.
   Declared hook: types, source scene, Frame 0, 0-4 word text, first line,
   first sound, open question, stakes, partial/full payoff times.
   STORY LAW: open at the most exciting scene, withhold outcome, rewind,
   return for payoff. Reference exception declared: it opens in medias res
   with a small action + huge reaction (yawn → forty kids scream), thesis
   by 0:31 — that IS its most-exciting-scene cold open; copy the function.
3. **Script:** beat template in references/story-engine.md. 6-8min =
   960-1,280 words at ~160wpm; sentences mean <=7 words; second person
   >=5/100 words; gag every 8-10s; plants in first third, every plant
   paid; emotional low undercut by a gag within ~10s; question CTA ending
   (adapt to channel law: wisdom line + slogan + SUBSCRIBE/LIKE/REMEMBER).
   Virality-analyzer BEFORE on script+title (report + ranked fixes, one
   lever at a time; scheduled-upload score is report-only until calibrated,
   garbled Arabic/text vetoes always).
4. **Shot list:** JSON schema in references/production-qc.md — every shot:
   id, t0/t1, size, camera, action/pose, narration, signage, transition,
   sfx (or declared silence + reason). Mean shot 2.6-3.2s, no still >3s
   unless a declared reference-measured exception (insert hold).
5. **Locks:** character/set/palette lock sheets copied verbatim into every
   scene spec (references/locks-and-palette.md). Original cast per film.
6. **Start-frame approval gate (owner):** render 3 proof frames
   (start + 2 key beats) with scripts/render_proof.py route, judge rubric
   avg>=8/no axis<7 + 168px + grayscale, show winner + alternative.
   NO full render before owner approval.
7. **Render:** deterministic Python+Pillow frame(t) (repo render-pipeline
   law), 1280x720, letterbox 2:1, supersample 2x, ffmpeg encode H.264/AAC,
   -14 LUFS / <=-1.5 dBTP. Voice first, picture timed to voice; captions
   per captions-artistry for Shorts cutdown (1-3 word groups, word sync).
8. **QC gate:** scripts/validate_package.py + references/production-qc.md
   numeric pass/fail + contact sheet + side-by-side vs reference frames +
   virality-analyzer AFTER report. Nothing publishes without owner word.

## Bounded hill-climb contract
- Candidates: premise, hook, title, proof frame (5-8 cheap → beam 3).
- Objective: stop/completion 35, promise-payoff 20, gag density 15,
  share/save/comment 15, craft/beauty 15 (frozen before generating).
- Hard gates: originality (no copied story/cast/signage), declared hook,
  shot-list schema valid, palette lock, SFX ledger complete, start-frame
  approval recorded, no garbled text/Arabic.
- Evidence: tournament ledger, proof frames, validator output, analyzer
  BEFORE/AFTER reports. Budget: standard (max 2 rounds/stage, 3 final).
- Ledger: examples/<film>/STAGE0_AND_HOOKS.md + QC.md per film.

## "Better than reference" levers (hypotheses to measure, never claimed)
1. Retention reset every ~45s (new signage gag or status flip) — reference
   pacing is even (17-25 cuts/min); test completion vs even pacing.
2. Partial payoff at ~25% + re-hook at 40-60% (hook-taxonomy law) — the
   reference withholds its thesis payoff to the climax; test stayed/APV.
3. Incomplete-list placard that fills across the film (rows = rules/skills)
   as a visual progress bar — test rewatch/share.
4. Shorts cutdown designed at script stage (hook scene + 3 gags + payoff
   + loop line, 35-60s) instead of cut after — test VVSA.
Each lever: one variable, 24/48h measure, keep/kill by numbers.

## References
- references/story-engine.md — premise generator, narrator, escalation,
  signage-joke system, archetypes, beat templates (long + Shorts), titles.
- references/directing-camera.md — shot grammar, cut rules, camera moves
  with durations/easing, staging, beams, set layers.
- references/movement-library.md — pose/action catalogue with timing,
  walk cycle, gestures, expression sheet.
- references/locks-and-palette.md — verbatim lock templates, palette law,
  typography.
- references/production-qc.md — shot-list JSON schema, render route,
  voice/captions/SFX, numeric QC gates.
- examples/thoughts-city/ — worked original example (Stage 0, hook
  tournament, full script, shot list, locks, proof frames, QC).

## Lessons from teardowns
- [story] Open with a tiny ordinary action that triggers an absurdly large reaction, then state the thesis as a verdict line inside 31s (source: XsGxLAZHxaU, 584901)
- [directing] Locked camera, 2.94s mean shot, wide/medium/insert rotation near 43/21/36 carries a 7-minute story without a single facial close-up (source: XsGxLAZHxaU, 584901)
- [script] 160wpm second-person narration with 6.6-word mean sentences and a gag every 8-10s keeps a fable moving with near-zero gaps (source: XsGxLAZHxaU, 584901)
- [art] One reused flat stage plus diagonal beams and a day/night palette swap reads as a whole world at near-zero set cost (source: XsGxLAZHxaU, 584901)
- [marketing] Museum-placard mislabelling of ordinary objects is a repeatable joke engine and thumbnail language in one device (source: XsGxLAZHxaU, 584901)
