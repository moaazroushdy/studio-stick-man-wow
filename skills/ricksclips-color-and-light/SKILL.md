---
name: ricksclips-color-and-light
description: RicksClips measured colour/light/acting/camera system merged into studio-stick-man-wow (owner order 2026-12-20, colours especially). Load at art/style-bible, start-frame, render and QC stages of any film that wants the warm painted-world look; owns measured Lab targets, lamp/shadow craft, bean-card character, bell camera, still-frame/smooth-camera/collision checks. Stricter rule wins against colour-and-grade, lighting, qa-gate.
---

# RicksClips colour, light and craft (merged 2026-12-20)

Source: https://github.com/WinkLore/ricksclips-style-shorts — MIT, Copyright (c) 2026 WinkLore.
Full licence text preserved in `LICENSE-WinkLore.txt` beside this file. Method/numbers merged;
source code was NOT run (execution-risk flag on clone) and is not copied here — reimplemented
in our own pipeline. Coverage matrix: `COVERAGE.md`. Colour proof: `color-proof-before-after.png`.

**The one idea:** every mistake becomes a check that runs before a human sees the video.
A passing number is NOT approval: look at frames next to the reference at the same size.

## 1. Colour system (owner emphasis: "الألوان هنا طالعة احسن")
Measured CIELAB targets (30fps reference frames, 320x180 measure):
- Brightness L50 >= 52; darkest 5% L5 3-18; L95 >= 88.
- Colourfulness chroma p90 >= 52 (best grade 68). Highlights 2-5% pixels L>90 (glossy shine).
- Warmth mean b* ~+16 warm interiors; skin b* ~+22. Saturation ~0.65 outdoors, ~0.38 indoors.
- **Shadows violet-indigo, saturated, never grey/blue-black** (shadow b* ~-2, never < -10).
- **Lamps are REAL lights**: core L>=85, halo, warm pool on floor (b* +15..+25 vs surroundings).
- Depth: dark framing foreground (only if really there), lit figure, lighter cooler background;
  haze ONLY by distance. 6-10 small details/shot; painted textures 3-5 tones; bevelled edges.
- Faces white/luminous, <=3 skin tones, cheeks, fixed glossy shine every frame.
- Best grade: contrast up (L p5 10->3, p95 83->88), chroma p90 38->68, warm b +3.5->+16,
  shadows without blue; saturation ~x1.3. Never fit LUT to one frame (breaks greens):
  global grade only (black point, warm gain, gamma, saturation, shadows without blue).
- Neutral tone mapping; ACES greys painted colours. No single tint over whole scene.
- Purple-room trap: orange lamps + blue fill both weak in green = purple walls;
  push lamps toward yellow, fill toward cyan, re-measure wall colour.
- Hands never change colour. Material colour vs reference: +-5 L, +-6 a/b; no purple/dirty pink.
- Palette hexes from source code (read, not run): lamp glass #FFD27A, emissive #FF9A2A,
  point light #FFB066, halo rgba(255,200,130)->rgba(255,150,70)->transparent,
  face #FBF7F2, face shadow rgba(214,170,150,.35), hair/ink #2A2230/#24120A,
  robe green #1F7A4C, gold #F7C531, red #E3352B, cool sky #9FD8FF, wood #7A4A2A, iron #3B3A40.
- **Merge with channel identity:** keep #0B0B10/white/#FF3B30/#FFAA3C for the dark stickman
  lane (measured brand); adopt this warm/violet/lamp craft for story-world lane and as the
  grade/light layer over both. Proof 2026-12-20: old L50 4.5 chroma p90 11.8 warmth 0.8 ->
  merged L50 47.1 chroma p90 72.9 warmth 34.1 highlights 3.38% (targets: L50>=52, chroma>=52,
  highlights 2-5% — chroma/highlights pass, L50 near; brighten set, never fake the number).

## 2. World built once
Every pillar/lamp/tile is a small reusable function; next video reuses every piece.
Closed sets: no wall ends inside camera path. One finishing pass: distance fog, dust in light,
painted 3-5 tone textures, worn edges, dirt in corners. Nothing flat/plastic.
Key story objects checked against real photos. Crowds: measure how reference really repeats
(40 servants = 3 characters, one uniform copied; neighbours never identical faces).

## 3. Card characters that feel 3D
Bean head ALWAYS faces camera; body turns like a door. Clothes wrapped around a cylinder so
pattern slides on turn. Face shadow side from real scene lights, moves passing a lamp
(emissive 0.42 face / 0.3 art clothes in source). Fixed shine head/hair/clothes every frame.
Faces swap in 1 frame and hold, never in-between. Irregular ink outline. Card-shaped cast
shadow + contact shadow; feet planted; hands that hold, hold. Movement wrong -> check POSES
(swapped/crossed/backwards) before tuning motion.

## 4. Acting numbers (30fps)
Fast action: anticipation 4-6f -> top 1f -> smear arc 1f -> impact -> hold 4-7f, debris ~10f.
Cyclic hook work: swing ~17f, shovel 8-10f. Gesture: eyes 1f before, ~6f ease-out,
overshoot/settle 8-10f, expression under blink. Reactions +6-9f; chains +3/+5-7/+26f.
>=2 characters change pose/second; no statue, no tremble, no breathing loops;
pop-then-settle 1f snap + 6-8f spring. Face change every 6-10f in hook, look at lens.
Props U-arc 25-30% overshoot; flying hat 3-4x its fall. Something new every ~17f (0.5-0.6s),
every 1-1.5s at latest; key action within +-2f of its word. Mouths only on dialogue, 1f ahead;
under narrator hold expression. Impacts 3 tiers: puff+strokes; 1f starburst + 5f OBJECT shake;
one white frame per video at climax. Walk cycle 0.53s, phase=distance/0.6m, bent knee+bounce.
Every gesture/turn needs a reason in scene; no reason = out.

## 5. Camera numbers
One smooth bell per move (ease, ONE peak, ease; 22-74f), wide->close, reveal consequence on
key word/noun. Never shake; max 1-frame +1.7-2.7% accent zoom on real impact.
Hard cuts first 8s: 0-1; transitions THROUGH world or 3-4f dissolves.
Still frames (<1.5px/f) 9-17%; rest never dead: slow push +0.07..+0.13% zoom/frame,
longest dead rest 13f. Far->close figure 15%->45% height in 22f or 25%->60% in 48f.
High angle = situation in place; low = physical feat; eye height = reactions.
Framing: story figure 25-50% height; dialogue 34-44%, head 15-28% width;
hook protagonist 25-60% height frame 0 mid-action, one thing to look at, caption band clear.

## 6. Workflow (8 steps, never skip checks)
1 Measure reference (10-30 shorts on disk, full frames, Lab numbers, still-frame thresholds;
   judge next to theirs same size; copy HOW, never characters/scripts/gags).
2 One sheet per short: shot table, gag lands on WORD not second; voice speed-up <=2-3%;
   NOTES.md numbered every owner note forever, checked whole-list before showing;
   split director/reviewer roles, reviewer sees render+reference only.
3 Build world once (above). Flat light -> ask "what do they do that we don't?" with numbers.
4 Characters (above). 5 Acting/camera (above); write gag direction BEFORE building.
6 Checks: collisions every frame (no render), smooth-camera PASS, still-frame FAILS 0
   (windows >=p10: 1s 5.27, 0.5s 4.17; first 3s >=median 12.23/12.04).
   NEVER fake motion with shakes/zooms — add acting. Every owner-found mistake -> NOTES rule
   + measurable check where possible.
7 Sound/colour: SFX pinned to frame ~3/s; music ~20 LU under voice; word-by-word captions
   always on (our captions-artistry stricter rules still win); save liked graded frame as LUT start.
8 Gate: 27-row evidence gate (characters 1-6, animation 7-12, camera 13-15, set/colour/light
   16-23, voice/story 24-25, judgement 26-27) filled with numbers/crops/strips before showing;
   one failed row = not shown; name where reference still wins; loop last frame = frame 0.
Deterministic frames: no Math.random, hash() only, everything a function of frame.
Progress shown as ~800px contact sheets with failures named.

## 7. Blender pro route (documented, not adopted yet)
Same direction file -> Cycles: bounced light, soft shadows, glossy lacquer, polished floor
reflecting lamps, warm depth haze + AO + fog glow, saturation, edge blur/darken.
Needs Blender 5.0+ and GPU (RTX 3060 Ti: 0.6-1s/f 540x960, 2.5s/f 1080x1920, 20spp OIDN).
Our VM has no GPU and source code is execution-risk flagged: route stays documented here,
adopt only with owner approval + Blender 5/GPU. Remotion+three.js starter likewise documented,
not run; our PIL/ffmpeg 2.5D implementation carries the essence today.

## 8. Wiring in this repo
- Art/style bible + start-frame candidates: sections 1-3 are the colour/light lock.
- Render: sections 4-5 timing/camera numbers are defaults unless measured source says stricter.
- QC gate: section 6 checks + 27-row evidence join qa-gate; virality BEFORE/AFTER unchanged.
- Cross-refs appended in colour-and-grade, lighting, qa-gate, AGENT_PLAYBOOK (2026-12-20).
