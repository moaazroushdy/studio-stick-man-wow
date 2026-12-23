---
name: rich-scenic-backgrounds
description: Rich Scenic Backgrounds — خلفيات جامدة مش سودة (owner order 2026-12-23 «الخلفية عايزها جامدة زي الفيديو مش عايز خلفيات سودة اعمل مهارات لدي»). Layered scenic environments like reference films (night track, mountain dawn, storm sea): sky gradient, distant/mid/foreground parallax, environment storytelling, lighting/glow, weather, ground detail. Black/flat background BANNED as final. Pairs background-art, background-motion, hollywood-camera-movement, ricksclips colour/light, reference-match-quality-gate.
---

# Rich Scenic Backgrounds — خلفيات جامدة، مفيش أسود

Owner law 2026-12-23, after rejecting flat/black staging: the background is
half the film's beauty. Reference-grade means a PLACE you can feel —
sky, depth, light, weather, ground — never a black void with characters
floating on it.

## Hard ban
- **No black background. No flat single-colour background.** As final art
  both are QC FAIL, regardless of score.
- Night is allowed ONLY as a layered night: gradient sky (never #000),
  stars/moon/glow, distant silhouettes, lit foreground. Declared in the
  style bible as "layered night" with its HEX ladder.
- Channel identity dark `#0B0B10` is a character/grade accent, NOT a
  background fill. If a frame is >40% near-black pixels, it fails the
  background rubric automatically.

## The 5-layer scenic stack (every scene, back to front)
1. **Sky/atmosphere:** vertical gradient ≥3 stops declared HEX (e.g. night
   race indigo `#2B2350` → purple `#7A5C8F` → peach horizon `#E8A06A`;
   dawn, storm, desert, sea variants in palette lock). Stars, moon/sun
   disc with halo, clouds as layered shapes, birds/particles optional.
2. **Distant layer (parallax 0.15–0.3×):** mountain/city/forest
   silhouettes, 2 value steps, atmospheric haze (lighter + desaturated
   with distance). Landmark that tells place (stadium lights, peak, tower).
3. **Mid layer (0.45–0.65×):** trees, stands, buildings, dunes, waves —
   story props live here (scoreboard structure, banners, lamps as REAL
   light: core L≥85 + halo + warm pool, RicksClips law).
4. **Ground/track (1.0× with hero):** textured surface with perspective —
   track lanes converging, slope crest with rim light, stones/grass/water
   detail, contact shadows under every character/prop, reflections on
   wet/night ground. Ground is never a flat strip.
5. **Foreground accents (1.2–1.5×, sparse):** blurred grass blades, rain
   streaks, confetti, dust, vignette ≤8% — depth cue, never covering
   hero/text safe zones.

## Light & colour (measured, RicksClips targets)
- CIELAB: L50 ≥52 overall frame feel, chroma p90 ≥52, highlight 2–5%
  pixels >L90, warmth b* +16. Saturated violet-indigo shadows, never grey.
- One declared key light + rim/glow accents; light direction continuity
  lock across scenes; hero hue reserved (background saturation ≤60% hero).
- Weather is storytelling: rain = struggle, dawn = hope, storm = danger;
  weather layer declared with motion (background-motion budget ≤25%).

## Environment storytelling checklist (declare per scene)
Place readable muted at 168px? Time of day? Weather/emotion? One landmark?
Ground the hero physically stands on (contact shadow + scale)? Light source
visible or implied? If any answer is no, background is not done.

## Camera movement upgrade (with hollywood-camera-movement)
Background layers exist TO MOVE against: every shot declares camera move
+ parallax speeds per layer (above), or locked-with-reason.
- Track/pan following action: ground 1.0×, mid 0.55×, distant 0.25×, sky 0.1×.
- Push-in on emotion: scale around eye-line (y≈640 lock), layers scale
  differentially (FG most, sky least) for fake-3D depth.
- Crane/tilt reveal: horizon moves, distant layer reveals landmark.
- Whip/zoom punch on rehook beats only, sync ±80ms with SFX.
- No static background behind moving hero for >3s: parallax drift, weather,
  or ambient loop must be alive (background-motion).

## Proof-frame background rubric (gate before render)
Score each axis /10, avg ≥8, no axis <7: depth layers visible, sky
gradient beauty, ground detail/contact, light/glow, colour richness
(chroma), place readability 168px, hero separation, motion readiness.
Black/flat check: near-black pixel share ≤40%, gradient stops ≥3 present.
Fail = repaint background, never ship and hope.

## Bounded Hill-Climb Contract
3 background candidates per key scene (different sky/light/landmark lever),
score vs rubric + reference match, beam 1, one lever refinement, keep only
measured improvement. Reference remake: sample HEX ladder from reference
frames first (reference-match-quality-gate), match before inventing.

## First application
Weight of Being Last (Tito Stimo reference): night stadium track —
indigo sky, floodlight glow pools, distant stands silhouette, lane-marked
track with wet sheen, rain beat, dawn/confetti final. No black void.

## Clarity & Separation Law (owner rejection 2026-12-23: «الخلفية وحشة مش واضحة»)
- Rich ≠ noisy. Background hierarchy: sky gradient (quiet) → distant silhouette (low contrast) → stands/architecture (muted, sparse detail, slight blur/low alpha) → hoarding band (clean, few words) → track/ground (3 lanes max, subtle). Crowd = soft bokeh rows at ≤35% contrast, never confetti noise competing with characters.
- Character separation: characters ≥45% frame height in action shots, rim/back light or soft halo, contact shadow, background behind characters desaturated/darker than character palette. Squint test: silhouette + action readable at 168px and grayscale.
- No clutter: ≤3 text elements in bg, no dash-noise fields, no star confetti. Background clarity rubric: separation, hierarchy, readability, depth, colour = avg ≥8, none <7, scored on proof frame BEFORE render.
