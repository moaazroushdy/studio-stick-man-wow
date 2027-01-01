---
name: hollywood-camera-movement
description: Hollywood Camera Movement — تحريك الكاميرا زي أفلام 3D هوليوود. Framing/composition law, numeric movement catalogue (dolly, crane, orbit, tracking, whip, handheld, dolly-zoom, parallax), genre/mood recipes (epic, romantic, horror, comedy, action, intimate, wonder, sad, triumphant, villain, playful, spiritual, product), fake-3D parallax in 2D/stickman/code render, Flow/AI prompt language per move, camera choreography + QC gate. Compiled from 100 cinematography sources (see references/sources-100.md). Load at plan/render/edit for EVERY cartoon film by default.
---

# Hollywood Camera Movement — الكاميرا بتتحرك زي فيلم 3D هوليوود

Owner order 2026-12-21: teach studio-stick-man-wow the best camera skill so
the camera moves like a 3D Hollywood film, gathered from the best 100
sources on shooting, framing and camera movement, with movement types by
genre/mood — epic, romantic, and all types.

**One sentence:** the camera is an invisible character with a body, a lens
and an emotion; every shot declares size, angle, lens feel, ONE sealed
move with numeric speed/easing, and a hold — or it is not planned.

Sisters (build on, never lower): `cinematography` (six layers of a shot,
sealed move), `camera-angles` (azimuth/elevation/lens/height as numbers),
`movement-and-animation`, `depth-texture-3d`, `pixar-grade-motion-craft`,
`full-cartoon-film-rehook-system` (camera move = rehook channel),
`professional-montage-editing` (cut on move), `cartoon-sound-layers`
(whoosh/foley sync per move). House laws still apply: vivid colours, no
narrator dialogue cartoon, start-frame approval, bounded hill-climbing.

## 1. Framing & composition law

- **Shot sizes:** EWS (world/scale) → WS (place+body) → FS → MS (decision)
  → MCU/CU (reaction) → ECU/insert (detail that changes meaning).
  Establish wide, then move in; neighbouring shots never same size+framing.
- **Composition:** rule of thirds default; golden-ratio spiral for epic
  landscapes; center-frame only for power/symmetry/direct address.
  Headroom 6-10% frame height; look room 60/40 toward gaze direction;
  lead room 65/35 toward movement direction. Leading lines/diagonals point
  at the subject; frame-within-frame (door, window, arch) for depth.
- **Depth layers always:** FG (passes lens, slight blur, 1.4x parallax),
  MG subject (1.0x, sharp), BG set (0.4x, softer). A shot with one plane
  reads flat no matter how it moves.
- **Lens feel (FOV equivalent):** 18-24mm epic/wide distortion, space
  expands, comedy + vertigo; 35mm natural storytelling; 50mm honest
  portrait; 85mm romantic compression, background melts; 135mm+
  telephoto flatten, isolation, surveillance. In 2D: lens = scale +
  parallax factor + BG blur (see references/fake-3d-parallax.md).
- **Angle psychology:** low angle = power/hero/villain; eye level =
  equality/truth; high angle = vulnerable/small; overhead = fate/map;
  dutch tilt 5-15° = unease (rare, declared); over-shoulder = relationship.
- **9:16 vertical:** width scarce, height free — stack layers vertically,
  tilt/reveal instead of lateral pan, subject >=1/3 frame height at beats,
  keep faces in upper-middle third, nothing critical bottom-third/right
  rail. **16:9:** lateral tracking/orbit shine, thirds + leading lines.

## 2. Movement catalogue (numeric — full table in references/movement-catalogue.md)

Every move is sealed: start → end, duration, speed curve, distance %,
what stays fixed. One main move per shot; two only joined by a trigger.

| Move | Signature numbers | Emotion / job |
|---|---|---|
| Slow push-in | scale 1.00→1.12-1.25, 4-8s, ease-in-out | decision, dawning truth |
| Fast push / snap zoom | 1.00→1.40, 0.4-0.8s | shock, comedy punch |
| Pull-back reveal | 1.25→1.00, 3-6s | consequence, scale, isolation |
| Dolly/track lateral | parallax FG 1.4/MG 1.0/BG 0.4, steady | journey, energy |
| Truck with subject | subject locked 40% frame, BG flows | walking-and-talking |
| Pedestal / crane up | rise 15-40% frame, tilt down comp | epic reveal, triumph |
| Crane down | descend to eye level | intimacy arrival, humility |
| Orbit/arc | 15-45° arc, 4-10s, subject center | romantic, hero, wonder |
| Whip pan | 180° in 0.25-0.4s + motion blur | transition, comic shock |
| Handheld breathing | noise amp 0.3-0.8% frame, 0.2-0.5Hz | alive, intimate, real |
| Handheld chaos | amp 2-4%, 1-3Hz + roll ±2° | panic, action, horror |
| Gimbal float | smooth drift 1-2%/s, no steps | dream, spiritual, luxury |
| Drone rise/orbit | scale 1→0.55 + arc, 6-12s | epic scale, freedom |
| Rack focus | FG↔BG blur swap 0.8-1.5s | attention transfer |
| Dolly-zoom (vertigo) | subject scale fixed, BG scale ±30% | dread, realization |
| FPV dive | accelerate scale + roll, 2-4s | thrill, chase, reveal |
| Parallax multiplane | layers at 1.4/1.0/0.6/0.3 speeds | fake-3D depth in 2D |
| Static hold | locked, declared, <=3s unless beat earns it | let it land, dread |

Speed curves: ease-in-out (cubic) default; linear = mechanical/drone;
ease-out = arrival/settle; overshoot spring = cartoon/comedy only.
Never zoom+dolly together except declared dolly-zoom. Camera does not
move during a hold. Cut on movement (match direction/speed across cut).

## 3. Genre / mood recipes (all types — full in references/genre-recipes.md)

- **Epic:** crane-up + orbit 30°, 21mm, low angle, slow 6-10s, FG rocks/
  banners pass lens. **Romantic:** arc 20° around couple, 85mm, warm
  backlight, push 1.00→1.10 over 8s, shallow BG. **Horror:** slow push
  1.00→1.08 in 10s or static too long, dutch 8°, handheld breathing.
  **Comedy:** snap zoom, whip pan, static wide for gag geography.
  **Action/chase:** tracking + handheld chaos + FPV dive, 24mm.
  **Intimate/drama:** 50-85mm, micro push, rack focus between faces.
  **Wonder/discovery:** crane-down into world + orbit, FG reveal wipe.
  **Sad/loss:** pull-back to EWS, subject shrinks, static hold.
  **Triumphant:** low crane-up past subject to sky, orbit finish.
  **Villain/power:** low angle push, center frame, others high angle.
  **Playful/childlike:** gimbal float, bounce ease, bright FG passes.
  **Spiritual/peaceful:** gimbal drift, slow tilt to light, long holds.
  **Product/hero:** orbit 45° + rack focus + light sweep, 85mm.

## 4. Fake-3D in 2D / stickman / code render

Parallax speeds FG 1.4x / MG 1.0x / BG 0.4x of camera translation;
depth scale + blur: FG blur 2-4px, BG blur 1-3px, MG sharp; atmospheric
haze on BG (lift blacks, desaturate 10-20% — vivid law: keep chroma).
Camera transform per frame: translate + scale + rotate(roll) + skew for
arc simulation; orbit = subject counter-translate + BG slide + FG sweep.
Runnable PIL/ffmpeg + HTML/GSAP snippets: references/fake-3d-parallax.md
and scripts/camera_moves.py. Flow/AI-video: exact prompt phrasing per
move + last-frame chaining + anti-morph guards in same reference.

## 5. Choreography, tournament, QC gate

- Beat → move mapping declared in shot list: every shot carries
  `camera: {size, angle, lens_mm, move, duration_s, scale_from, scale_to,
  arc_deg, easing, hold_s}`. Missing camera block = the reviewer refuses the plan.
  `camera_move.declared_per_shot` is `[declared, QC-enforced]`: no code reads it, the reviewer
  does. (The mg lane's lint asks the same question of mg scenes only.)
- Rehook camera moves: a new move family at each rehook (colour/word/
  event) — camera change itself is a pattern interrupt.
- Continuity: 180° rule, screen direction locked per journey, cut on
  action/move, eyeline match.
- Tournament (bounded hill-climbing, standard): 5-8 camera plans for the
  key scene on storyboard/proof frames → beam 3 → blind pairwise →
  refine one lever (move family OR speed OR lens) max 2 rounds.
- QC: move declared per shot; no accidental static >3s (declared holds
  exempt with reason); no move during hold; sync whoosh/foley on whip/
  crane/FPV within ±80ms; subject readable at 168px during move;
  neighbouring shots differ in size or move family.

## 6. Worked examples

references/worked-examples.md: tawakkul-step-film (epic summit crane,
warm lantern romantic arc, spiritual slow push) + thoughts-city 3 shots.

## Bounded Hill-Climb Contract
- Candidates: 5-8 camera plans (move family/lens/speed) per key scene.
- Objective: emotion fit 30, story clarity 25, depth/3D feel 20,
  continuity 15, craft/readability 10.
- Hard gates: sealed move per shot, no narrator, vivid, start-frame
  approval, sync ±80ms, Arabic/text integrity.
- Evidence: storyboard/proof frames, demo strip, shot-list camera blocks.
- Budget: standard (beam 3, max 2 refine rounds/stage, 3 final).
- Ledger: candidates/scores/decisions in film package.

Sources: references/sources-100.md (100 sources, honest coverage depth).
Demo: scripts/camera_moves.py renders labelled move reel.

## 7. Lane declaration (conflict resolution — hard rule)
Two camera lanes exist; every film declares ONE in its plan:
- **Locked lane** (what-if reference grammar): locked >=80% shots
  (`whatif.locked_camera_min_pct`), fast cuts carry energy. This skill's
  moves are rationed: max 1 moving shot per scene, declared rehook only.
- **Hollywood lane** (Disney/Pixar cartoon film, owner order 2026-12-21):
  camera moves like 3D film; locked only as declared holds. Move budget:
  >=60% shots carry a sealed move, no two neighbouring shots same move
  family, max 3 whip/FPV per film, camera rehook at least every rehook
  point (30-45s long / 7-10s Shorts).
Never silently break the locked grammar; lane switch = owner decision
logged in plan. Dialogue coverage: OTS/reverse/two-shot, punch-in lands
on punch word ±80ms, reaction push starts on listener's realization,
camera favours the character whose emotion turns.

## 8. Local-first production (owner correction 2026-12-21)
Tawakkul film and this studio's cartoon films are produced LOCALLY with
stickman-wow — NO Flow credits by default. Camera skill serves local
parallax/code render first-class (scripts/camera_moves.py, PIL/GSAP layer
model); Flow/AI prompt language in references is a secondary appendix for
films the owner explicitly routes to generation.
Viral-video-system advisor critique: references/viral-advisor-critique.md
(adopted: emotion-motivation, muted silhouette, depth/parallax, reset
cadence; rejected: essence-only spec, unmotivated travel, generation-first).

<!-- camera-angle-variety:v1 -->
## Camera Angle Variety — MANDATORY (owner order 2026-12-21, BY DEFAULT)

Movement is not variety. Every scene is covered, every shot changes
angle. This applies in BOTH lanes: locked lane = locked *within* the
shot, cut to a NEW angle next shot; hollywood lane = move + new angle.

### 4-camera coverage per scene (adapted, declared in shot list)
- **A master wide:** geography, who is where, entrance/exit logic.
- **B hero medium / medium-close:** the speaking/acting character,
  emotion readable.
- **C reaction:** listener's face on the line that lands (cut on
  realization, not after it).
- **D detail insert:** hands, prop, letter, feet, mechanism — the
  story object in close-up.
A scene missing reaction or insert declares why in the plan; dialogue
scenes without C are presumed broken. Shorts compress (A may be 0.5s)
but never delete coverage silently.

### Angle-change law
- **Every shot changes angle:** at least 2 of {shot size, camera
  height, side/axis position} differ from the previous shot.
- **No repeated framing consecutively** — same size+height+side twice
  in a row = gate failure, even with different dialogue. A return to
  an earlier angle needs an intervening different angle (A-B-A ok).
- Angle vocabulary, used with meaning: low angle = power/heroism,
  high angle = vulnerability/smallness, OTS = confrontation/intimacy,
  profile = journey/decision, close-up = emotion turn, extreme
  close-up = revelation, top-down = fate/map, Dutch = instability
  (rationed, declared).
- Focus is directed: subject sharp, rack focus on the realization or
  reveal beat, background softness never hides story information;
  eyelines match across cuts, 180-degree axis held or crossed on a
  declared master/insert.
- Shot list declares per shot: camera (A/B/C/D), size, height, side,
  move (or locked), focus subject. Gate checks the list before render
  and the strip after: duplicate consecutive framing, missing
  coverage, or all-eye-level scenes fail.
