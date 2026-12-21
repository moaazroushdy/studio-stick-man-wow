---
name: anti-robotic-natural-motion
description: "قانون الحركة الطبيعية ضد الروبوتية — ease/anticipation/overshoot/arcs/overlap/breathing idle وتوقيت متنوع، نسخة standalone صريحة من قسم Anti-robotic natural motion في character-rigging (studio-stick-man-wow)، متوافقة مع نسخة ai-cinema-director ومهيأة للريج/الرندر المحلي (منحنيات easing في rig_engine وبوابة QC على فريمات متعينة). بوابة plan/render/QC، قسم Anti-robotic في GATES."
---

# Anti-Robotic Natural Motion — الحركة الطبيعية مش روبوتية (local-render lane)

> Standalone note (owner order 2026-12-21: wow has ALL new skills too):
> this explicit skill extracts, without contradiction, the
> Anti-robotic natural motion section of
> `skills/character-rigging/SKILL.md` in this repo, matching the
> standalone `skills/anti-robotic-natural-motion/` in
> ai-cinema-director (where the same law is written into Flow prompt
> motion language). Here there IS a rig: the easing, anticipation,
> overlap and idle life are built into the rig curves / keyframes
> (`skills/character-rigging/scripts/rig_engine.py`) and verified on
> sampled rendered frames. A shot whose motion reads robotic is a QC
> failure: re-ease that shot (one lever, bounded rounds per
> `skills/bounded-hill-climbing/`), never accept and move on. Beauty
> preservation stays owned by `skills/character-beauty-law/`; camera
> motion by `skills/hollywood-camera-movement/`.

## Anti-robotic natural motion (owner law 2026-12-21)

Owner correction on «خطوة واحدة تكفي»: «خليه يتحرك حركات احسن شوية
ماتخليش حركته روبوتية وضيف دا للاسكيلات» — movement must read human,
never robotic. This is a hard law for every rigged character in this
studio, on top of the character-rigging defaults (which it sharpens,
never replaces):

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

## Local rig implementation (this repo)
- Declare per action in the plan/rig spec: easing curve per joint
  group, anticipation frames, overshoot amount, overlap lags
  (arms 2-4 frames behind torso; hair/clothes later), idle loop
  (breath ±0.8%, weight shift, blink 2-4s staggered), on-twos if used.
- Dialogue shots: gestures land on dialogue beats with varied timing;
  blinks natural and staggered per character, never metronome-identical;
  viseme/blink/gesture rig proof (12-15s per character) passes this
  gate before full render (character-rigging v2 rig gate).
- QC evidence per accepted shot: sampled frames across the action show
  uneven spacing (ease), overlap in the strip, no frozen hold >0.5s —
  filed in the film package with the motion strip.
- Negative checklist for review: no robotic movement, no constant-speed
  motion, no rigid synchronized limbs, no frozen idle, no sliding feet.
