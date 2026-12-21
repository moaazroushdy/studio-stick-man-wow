---
name: character-rigging
description: Cutout-puppet character rigging for studio-stick-man-wow — painted articulated parts on explicit joint pivots (head/torso/upper+lower arms/hands/upper+lower legs/feet/hair/eyelid blink/brows/Arabic lip-sync visemes), FK pose dict + two-bone IK, walk cycle, gesture presets (point/hold lantern-map-compass-boat-plank/step/kneel/build/talk/think/wave/celebrate), idle breathing, head turns, expressions, props riding the hand bone, painted FG/MG/BG parallax scenes. Runnable engine scripts/rig_engine.py (PIL/numpy). FULL ANIMATION ONLY — banned as primary motion: pose plates, moving stills, Ken Burns, crossfades, parallax-only, static cutout sliding. Mandatory BY DEFAULT whenever a recurring character acts in this repo.
---

# Character Rigging — سكيل الريج الشاملة (v2, owner rejection 2026-12-21)

Owner rejected film v1: «~3 images, no rigging, no full directing». This
skill is the fix and it is **wired BY DEFAULT**: no cartoon/dialogue film in
studio-stick-man-wow renders characters any other way. It builds on the
2026-12-19 rig skill (GSAP/SVG synthesis of Rive/DragonBones/Spine/Lottie/
Live2D mechanics, anatomy invariants below — none lowered) and adds the
missing piece: a **runnable local engine** (`scripts/rig_engine.py`,
PIL/numpy only, deterministic seek(t)) so rigging is code the film renderer
imports, not advice. GSAP/SVG template remains for explainer presenters;
PIL engine is the cartoon-film lane.

## Lane router (Gemini P0 — declare before script/render)
Every film declares in its plan: `style_lane` (`vivid_3d_cartoon` |
`flat_vector` | `stickman_identity`), `render_engine` (`rig_engine` |
`gsap_svg` | `flow`), `voice_mode` (`dialogue_no_narrator` default),
`dialogue_register` (see gate below). Locked-camera + second-person
narration belong ONLY to `flat_vector` (what-if lane); `vivid_3d_cartoon`
uses hollywood-camera-movement blocks per shot and skips black-head rules.
Mixing lanes inside one film without a declared transition = FAIL.

## Dialogue register gate (Gemini P0)
`dialogue_register: egyptian_cairo` is the DEFAULT for owner films
(Egyptian/Cairene as spoken, selective tashkeel, golden-announcer control
for announcer lines; Gulf/fusha drift = veto). A film may declare
`msa_warm` (e.g. Quran-adjacent dialogue) only explicitly in its plan;
register mismatch between plan, script and voice = VETO regardless of
score. No narrator by default (story-voice-casting); each character speaks
with their own distinct voice, separation ≥3 semitones / 20wpm.

## Palette presets (Gemini P0)
- `vivid_3d_cartoon`: flat vivid fields, chroma p90 ≥52, L50 ≥52,
  highlight 2–5% >L90, warmth b*≈+16, saturated violet-indigo shadows
  (never grey), lamps are real light (core L≥85 + halo + warm pool).
  Cast locks: Youssef teal #0E7C86, Salem amber #E08A1E + burgundy scarf,
  Layan coral #FF6B4A (CAST_AND_PLACES.md).
- `flat_pastel`: what-if lane only (lavender #B8A7D7 / navy #353556).
Per-scene CIELAB day/night check at QC; grade contrast+sat×1.3+warmth,
no ACES on painted colour (ricksclips-color-and-light).

## Mid-form tier (Gemini P0)
90s–4min films: rehook every 15–22s (colour/word/event channels,
full-cartoon-film-rehook-system), mean shot 3.0–4.5s, camera block per
shot (hollywood-camera-movement), visual state change inside the shot
every ~2–3s (fog drift, lantern sway, expression, step lighting) — a
living shot is never a held plate. Shorts tier keeps 7–10s rehooks.

## Safe zone (unified)
Vertical 720×1280 (scale ×1.5 for 1080×1920): text/captions x 80–640,
captions end ≤ y1240/1280-scaled equivalent (≤97% height minus platform
UI band 15% for Shorts), faces/hands/props clear of bottom-third +
right rail, Frame-0 hook text 0–4 words, zero title duplication.
Arabic shaping words-only, glyph-check PASS before render (anti-tofu).

## The rig (engine contract)
Parts, each a separate painted shape on an explicit joint pivot:
head, neck trapezoid, torso garment (coat/jacket/dress panels), upper
arm (sleeve), forearm, hand (palm+4 fingers+thumb ON the forearm axis),
thigh, shin, shoe, hair mass (style per character), beard, scarf/backpack
(secondary lag), eyes (white/iris/pupil/catchlight + EYELID blink),
brows, nose, cheeks, mouth viseme. Draw order: back arm → back leg →
backpack → front leg → torso → neck/scarf → head/face/hair → front arm →
hand → prop. Back limbs darker (depth), warm rim light on light side,
violet-indigo shadow side, contact shadow under feet.

Pose dict (degrees; limbs from straight down, + = forward; torso/head
from straight up): `torso_lean, head_tilt, head_turn(-1..1), shoulder_f,
elbow_f, shoulder_b, elbow_b, hip_f, knee_f, hip_b, knee_b, root_drop,
squash`. FK keyframing default; `two_bone_ik(root,target,l1,l2)` when a
hand/foot must hit a world target (plant foot, grip prop, step stone).
Interpolate poses with `interpolate_pose` (eased, never branch-switch).

Cycles & gestures (presets in engine, all with anticipation/settle and
micro-motion so no frame is dead):
- `walk_phase`: hip swing ±25°, knee flex on swing, arm counter-swing,
  double bob; stance foot planted, ground scroll tied to stride phase.
- Gestures: `idle` (breathing ±0.6% torso), `talk` (hand beats on words),
  `point`, `hold_lantern` (sway + real light), `hold_map`,
  `hold_compass`, `hold_boat`, `hold_plank`, `step` (foot raised to
  stone, balance arms), `kneel`, `build` (kneel + hammer cycle),
  `think`, `wave`, `celebrate`.
- Face: `blink_amount(t)` eyelid blink 150ms every ~3s (+double blink),
  gaze saccade before head turn, expressions neutral/happy/worried/wow/
  sad/determined (brows+mouth corners+eye aperture move together).
- Mouth visemes `closed/small/open/wide/round`; Arabic phoneme map
  `VISEMES_AR` (بم=closed, فتث=small, اأعه=open, ي=wide, وو=round) —
  drive from real voice timing when the track exists, `talk_viseme(t)`
  is rehearsal only. Verse/recitation: mouth stills, no lip-sync theatre.

## Part-asset rules (beauty bar, never lowered)
Painted, vivid, identity-locked: same silhouette/hair/costume/prop every
shot (cast lock word-for-word). Gradients/shading/rim light on every
part; flat single-colour limbs = kindergarten = banned as final art.
Character sheet scored avg ≥8, no axis <7 (fine-arts-character-drawing)
before full render; owner start-frame approval before generation/render.
Engine characters are the directing/proof rig; if a film's beauty gate
demands generated/painted part assets, the SAME skeleton/pose/gesture
contract drives those parts — rig first, skin second, never plates.

## Anatomy invariants (hard gates, from 2026-12-19 rejections)
- Attachment gap = 0px every frame: neck trapezoid under head over torso,
  collar/scarf overlaps neck base, joint caps + tapered capsules extended
  past joints, pivots are explicit joint coordinates (bbox-% origins banned).
- Proportions declared + measured on pose sheet (±5%): hero ≈5.7 head
  units in engine cast, child bigger head; elbow at waist, wrist at hip.
- Square-knee/elbow banned: round-cap tapered limbs, silhouette rounded
  through the bend; zoom crops of knee/elbow/hands in proof package.
- Broken-hand banned: hand on forearm axis, wrist deviation ≤±25° unless
  acting beat declares more, grip fingers curl over prop edge.
- Foot planting is physics: stance slide ≤2px/frame, heel→flat→toe roll,
  knee 0–120°, no hyperextension, centre of mass over support foot.
- Eyes are organs: gaze targets, saccade 80–140ms before head turn,
  eyelid blink (whole-eye scaleY banned), brow/mouth with emotion arc.
- Motion: anticipation → action → follow-through, nothing linear, joint
  travel <8% body height/frame, still ≤3s, reset ~2s, beat-sync to words.

## Scenes (painted, parallax FG/MG/BG)
`draw_scene(name,w,h,t,camera_x)`: fog_path, workshop, lighthouse_dock,
dawn_summit, village_lane, sea. Layers travel 0.25/0.55/1.0; fog/light/
water drift with t; camera moves are seasoning (hollywood blocks), never
the motion itself. One idea per place, colour script per CAST_AND_PLACES.

## API (film renderer import)
```python
from rig_engine import draw_scene, draw_character, blink_amount, talk_viseme
frame = draw_scene("fog_path", 720, 1280, t=2.0, camera_x=40)
joints = draw_character(frame, "youssef", x=360, ground_y=1080, height=620,
                        gesture="point", walk_phase=t*5.2, t=t,
                        blink=blink_amount(t), mouth=talk_viseme(t),
                        expression="worried")   # flip=, pose=, prop=, gaze=
```

## QC gates (evidence in package, all must pass)
- [ ] Rig proof clip 12–15s: each character walks, talks (mouth moves),
      gestures (point/hold/step/kneel/build), blinks — contact sheet ≥12
- [ ] Pose sheet ≥5 poses/character + knee/elbow/hand zoom crops
- [ ] Head-neck gap 0px sampled ≥14 frames; foot slide ≤2px/frame
- [ ] Motion measured: mean frame change >0 every 0.5s, no still >3s
- [ ] 168px + grayscale silhouette read; palette preset measured
- [ ] Register gate: plan = script = voice; garbled Arabic = veto
- [ ] Owner start-frame + motion approval before full render

## Viral-repo advisor critique (adopted / rejected)
Adopted: packaging-before-render + Frame0=thumbnail unity, declared hook
+ payoff contract, visual reset inside shot ~2–3s, retention-by-action
(boat-building B-story), diegetic progress (lit steps, not counters),
clean caption safe-zone/anti-tofu, virality BEFORE/AFTER report-only.
Rejected: score/keyword gates blocking owner-ordered films, music beds
(owner law: none unless ordered), golden-announcer template over
dialogue cast, incomplete-list table inside a dialogue film, progress
counters/points, Beast-pop captions over verse, borrowed publish times.
Full table: tawakkul-step-film/VIRAL_ADVISOR_CRITIQUE.md.

## Wiring BY DEFAULT
PIPELINE: lane router + rig proof stage before render. GATES: rig.*
rules (below). AGENTS/README/INDEX: this skill named in cartoon system.
Gate rules: `rig.engine_required`, `rig.proof_clip_required`,
`rig.max_still_s=3`, `rig.head_neck_gap_px=0`, `rig.foot_slide_px=2`,
`rig.register_gate`, `rig.palette_preset_required`,
`rig.safe_zone_unified`, `rig.midform_rehook_s=[15,22]`.
After skills/ change: build_rules.py + build_manifest.py + build_index.py
+ stats_guard.py before push (repo AGENTS.md §5).

## Gemini round-2 rig/camera/sound upgrades (2026-12-21)

Source: Gemini Helium Extra High round-2 review of «خطوة واحدة تكفي»
(scores camera 6, colour 5.5, voice 5, sound 6.5, montage 6, rig 5.5;
full list: tawakkul-step-film/GEMINI_REVIEW_V3.md). These are DEFAULTS
for every rigged cartoon film in this studio — apply without per-film
request; deviations declared in the film package with a reason.
Owner laws unchanged: Egyptian dialect when declared, no narrator,
no music unless ordered, vivid colour, Quran recitation Alafasy only
never TTS, no false attribution.

### Rig ROI (in return order)
- [ ] Ambient tint + rim light + contact shadow on every character
      (figure lit by scene light, grounded — never pasted-on flat).
- [ ] Unified outline: one outline weight/colour law across body,
      limbs, hair, props.
- [ ] Walk phase derived from world_x (phase = f(distance travelled));
      speed changes never cause foot skate/slide.
- [ ] Spring/back easing + anticipation on gestures, steps, landings;
      linear interpolation banned for acting motion.
- [ ] Eye-leads-head everywhere: gaze saccade first, head follows
      (dialogue, walk, reactions — not dialogue only).
- [ ] Secondary motion: scarf/sleeves/hair/lantern lag, overshoot,
      settle after the body stops.
- [ ] Squash-and-stretch on steps/landings/emphasis, volume preserved;
      never whole-torso scaleY instead of joint motion.
- [ ] On-twos option declared per film (2-frame holds for hand-drawn
      cadence) — deliberate, never accidental judder.

### Camera depth
- [ ] Foreground occlusion wipes for transitions where staging allows.
- [ ] DOF rack focus between planes on story beats.
- [ ] God rays / dust motes in light shafts for atmosphere depth.
- [ ] Impact-only camera shake (landings/impacts); no constant
      handheld noise.

### Verse-page law (Quran/hadith cards)
- [ ] NO reciter credit without recitation audio in the film (false
      attribution = veto). Recitation, when present, is Alafasy only,
      never TTS. Label = surah/ayah only.
- [ ] Verse text verified character-by-character against the mushaf
      before render; mismatch = veto (garbled-Arabic class).
- [ ] Verse font Amiri/Scheherazade (naskh), never Kufi.
- [ ] Verse pages total 8-12s, 4-6s per page max, live animated
      background under a translucent layer (never a frozen dead card),
      J-cut in/out.

### Text & render
- [ ] Native 1080 text: captions/verse/title rendered at final 1080
      resolution, never upscaled.
- [ ] Subtle film grain (kill flat banding); multiprocessing frame
      render by default.
- [ ] Hook A/B variant = separate file only, one variable, measured
      keep/kill; never silently replaces the master.

### Sound mastering defaults
- [ ] loudnorm -14 LUFS integrated, true-peak ceiling -1.5 dBTP,
      measured on the final file (not assumed).
- [ ] Wider LRA: dynamics preserved, no crushed flat wall.
- [ ] J/L cuts as default dialogue/verse edit grammar; strategic
      silence before verdicts/payoffs (ledger reason required).
- [ ] EQ carving for dialogue (SFX/ambience yield in voice band,
      not volume-duck only); mono fold-down check passed.

## Anti-robotic natural motion (owner law 2026-12-21)

Owner correction on «خطوة واحدة تكفي»: «خليه يتحرك حركات احسن شوية
ماتخليش حركته روبوتية وضيف دا للاسكيلات» — movement must read human,
never robotic. This is a hard law for every rigged character in this
studio, on top of the Gemini round-2 rig defaults above (which it
sharpens, never replaces):

- **Ease in/out EVERYWHERE — no linear motion.** Every joint, prop and
  camera move accelerates and decelerates (sine/power/back/spring
  curves). Constant velocity = robotic = reject. Linear interpolation
  is banned for acting motion; the only exception is a declared
  mechanical object (conveyor, clock hand) whose story IS mechanical.
- **Anticipation / overshoot / settle on every action.** Wind up
  opposite the move first (crouch before jump, pull back before reach),
  pass the target slightly, then settle into the pose. A gesture that
  starts at full speed and stops dead is a robot gesture.
- **Arcs, not straight lines.** Hands, head, hips and props travel on
  curved paths; straight-line joint paths read as machine slides.
  Check the path, not just the endpoints.
- **Overlapping action + follow-through.** Body parts do not start or
  stop together: torso leads, arms lag 2-4 frames, head/hair/clothes
  trail further; after the body stops, loose parts keep moving and
  settle (follow-through). Synchronised start/stop of all joints is
  the #1 robotic tell.
- **Secondary motion always on:** hair, scarf/sleeves/hem, beard (when
  the cast sheet declares one), held props lag, overshoot and settle
  after the primary move — never glued rigidly to the body.
- **Weight shift + breathing idle.** Standing is never frozen: weight
  shifts foot to foot, hips sway slightly, shoulders rise/fall with
  breath (torso scale ±0.8% sine or equivalent), small head drift.
  Idle is a living loop, not a held pose.
- **Varied timing.** No metronome: gesture durations, blink intervals
  (2-4s, staggered per character), step cadence and reaction delays
  vary by beat and character. Identical repeated cycles (same walk
  loop, same blink period) read as a machine — add per-cycle variation.
- **Eye/head leads.** Gaze saccade (80-140ms) fires BEFORE the head
  turns, head before shoulders, shoulders before hips — the body
  follows the intention, never rotates as one rigid block.
- **On-twos option, declared per film:** 2-frame holds for a
  hand-drawn cadence where the lane wants it — deliberate and even,
  never accidental judder mixed with smooth motion.

### Anti-robotic QC gate (all must pass; evidence in package)
- [ ] No constant-velocity joints: sampled-frame check — extract
      frames every 3-4 frames across each action (or read joint angles
      from the rig at equal time steps) and verify spacing is uneven:
      small steps at start/end (ease), large in the middle, overshoot
      visible past the target before settle. Even spacing = linear =
      FAIL, re-ease before owner view.
- [ ] No frozen idle >0.5s: any character on screen keeps breathing /
      weight shift / micro head drift; a pixel-identical hold longer
      than 0.5s (outside a declared freeze gag) = FAIL.
- [ ] Overlap visible in strip: arms/head/hair/clothes start and stop
      on different frames than the torso in the ≥14-frame strip.
- [ ] Arcs checked on the biggest gesture per shot (hand path curved,
      not a straight slide between poses).
- [ ] Timing varied: no two consecutive gestures/blinks/steps share
      identical duration by construction.

<!-- character-beauty-law:v1 -->
## Character Beauty Law — rigging duties (owner order 2026-12-21, BY DEFAULT)

The rig must **preserve** the approved beauty (character-design beauty
law: appealing proportions, harmonious features, big expressive eyes,
clean silhouette, groomed hair, elegant costume, facial hair only as a
declared trait — young hero clean-shaven by default), never deform it:
- Joints at anatomical pivots; bending never collapses silhouette,
  stretches the face, or detaches head/hands/feet at any pose extreme.
- Squash-and-stretch is volume-preserved and returns to the approved
  proportions; eye size/highlight and hair mass survive every pose.
- Costume follows the body with cloth logic (hem, sleeve, hijab drape),
  no clipping through limbs, no rigid-board clothing.
- Proof gate before render: lineup + face close-up + full-body proof
  frames scored on face / proportions / silhouette / hair / costume /
  colour — **average >= 8, no axis < 7** — plus a pose-extreme strip
  (reach, crouch, turn, run) re-checked for silhouette/face damage.
  Fail = fix rig/design one lever at a time, re-proof; no full render.
