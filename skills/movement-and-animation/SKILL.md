---
name: movement-and-animation
description: Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy or surprised. Load it whenever something moves in the film, and when animation looks floaty, sliding or robotic.
---
# Movement and animation
The test for every movement: could a person do that, in that time, with that weight? If not, the audience feels "cheap" without being able to say why.
Contributes to studio-standard: gate G4, factors M1-M11 and P1.
## 1. The four laws
1. **Nothing moves at constant speed.** Every travel has an ease-in, an ease-out, or both. Linear motion reads as a slide deck.
2. **Anticipation before, follow-through after.** 2-3 frames opposite to the action before it starts (a body dips before it jumps), 3-5 frames of settle or overshoot after it ends.
3. **Weight is a time.** Heavy things accelerate slowly and stop hard. Light things snap and keep moving. A 20kg box does not start in 3 frames.
4. **One thing moves at a time.** At phone size the eye follows one motion. Two simultaneous motions cancel.
## 2. Pose to pose, not tween to tween
Draw the key poses first, as states, and only then interpolate:
``
P0  neutral, weight on both feet
P1  anticipation: dips, shoulder drops, hand moves back
P2  action: body rises, hand forward, object leaves the hand
P3  consequence: object lands, body overshoots forward
P4  recovery: settles, hand returns, breath
``
Rules:
- **Never switch pose inside a conditional.** Interpolate between poses with an ease. A jump between two states in one frame is a teleport, and the eye catches it instantly.
- **Joints move less than 8% of body height per frame.** More than that and it is a pop, not a move.
- **Contacts hold.** A hand that grabs a box keeps the same offset to that box for as long as it holds it. Interpolate the hand from palm to palm during a hand-over; never let it float.
- **Feet are planted.** If a character stays in place, the feet do not slide. If they walk, the planted foot stays fixed in world space while the body passes over it.
## 3. Timing table (30fps)
| Action | Frames | Note |
|---|---|---|
| Blink | 3-4 | one per 3-4s if the face is on screen long |
| Head turn | 6-10 | with 2 frames of anticipation |
| Reach and grab | 10-14 | reach fast, grab slow |
| Stand up | 14-20 | weight shifts to feet first |
| Fall / drop | 8-12 accelerating | gravity: distance grows quadratically |
| Impact reaction | 4-6 | then 6-10 of recovery |
| Element entrance | 8-12 | ease-out-back for a pop |
| Element exit | 6-8 | ease-in, faster than entry |
## 4. Easing, concretely
- Entering: `easeOutCubic` or `easeOutBack` for a playful pop.
- Leaving: `easeInCubic`.
- Moving within the scene: `easeInOutCubic`.
- Never: linear, except for opacity, rotation at constant rate, or a deliberate mechanical gag.
- Stagger grouped entrances by 3-6 frames, same direction, and let the last one settle.
## 5. The physical checklist for a scene
Before rendering, answer for each action: what starts it, what it contacts, what it pushes, what it costs the character, and what happens to the object after. If an action has no consequence, it is decoration.
Common failures to hunt for, in this order:
1. Subject too small or pushed to the frame edge.
2. Object moves without the hand that holds it.
3. Foot slide on a planted stance.
4. An action faster than it can be understood (a gag under 0.4s is invisible).
5. Motion that continues after the cut with nothing to receive it.
## 6. Your check
- Step through every action at 0.2s intervals: no joint jumps, contacts hold, feet planted.
- Sample velocity on every travel: it changes over time.
- Every big action has anticipation frames and a settle.
- Nothing moves at the same time as the main action unless it is the reaction to it.
- The action reads muted, with no caption.
Hands the animated shots to edit-and-rhythm with their exact action timestamps, which become the sound cue points.
## 7. The rig: channels, not vibes
The studio rig is 11 pose channels plus a root. Motion is keyed per channel, never by re-running a formula each frame with a sine:
| Channel | What it is | Typical range |
| --- | --- | --- |
| `root` | world (x, ground y) of the figure | the travel |
| `lean` | spine tilt in degrees from vertical, signed into travel | run 8-14, hit -6..+2 |
| `head` | head tilt relative to the spine | lag channel, 2 frames behind |
| `handL/handR` | world target the wrist must reach | IK target |
| `footL/footR` | world target the ankle must reach | IK target |
| `squash` | (sx, sy) scale about the ground point | impact 1.16/0.84 |
| `brow`, `mouth`, `eye` | face state | snap in 1-2 frames |
Legs and arms are solved with two-bone IK to the foot/hand targets (law of cosines on thigh 0.24H + shin 0.22H). Keying angles instead of targets is what makes a run read as lines sliding: the foot then travels on whatever curve the sine gives, and it never plants.
## 8. Keyframe spacing (30 fps)
| Move | Cycle | Keys per step | Frames between keys |
| --- | --- | --- | --- |
| Run | 12 frames (0.40 s) | contact, down, pass, up | 3 |
| Walk | 16-20 frames | contact, down, pass, up | 4-5 |
| Turn | 6-10 frames | start, anticipate, turn, settle | 2-3 |
| Reach and grab | 10-14 | start, anticipate, reach, grab, settle | 2-3 |
| Fall | 8-12 | release, accelerate, contact, squash | 2-4 |
| Impact reaction | 4-6 then 6-10 recovery | contact, squash, overshoot, settle | 1-3 |
A key every 3 frames at 30 fps is one pose every 0.1 s: fast enough to read as a step, slow enough that the eye sees the pose.
## 9. The twelve principles as rules the rig can obey
Each row is checkable. The left column is canonical animation craft (Johnston and Thomas, *The Illusion of Life*); the right column is the number this studio uses at 30 fps with a 430 px figure.
| Principle | Rule | Check |
| --- | --- | --- |
| Squash and stretch | On impact: `sy` 0.80-0.88, `sx` 1.12-1.20, held 2 frames, recovered in 4-6 with overshoot <=5% | frame-by-frame silhouette |
| Anticipation | 3-5 frames of counter-motion before a hit or a launch, magnitude >=15% of the main move | the 5 frames before contact show the opposite direction |
| Staging | at every key pose no two limbs sit within 12 px of each other at 1080 wide, and the acting line (spine) tilts into the direction of travel | freeze each key, look at the silhouette |
| Straight ahead / pose to pose | key poses first, then interpolate; never switch pose inside a branch | a pose that changes in one frame is a teleport |
| Follow-through | the part that stops last keeps going 3-5 frames after the root stops | the trailing hand and the head still move after the body halts |
| Overlapping action | head lags root by 2 frames, hands lag shoulders by 1-2, trailing foot by 1-2 | offset the channels, never the same curve |
| Slow in / slow out | every channel uses an eased curve except constant-velocity travel | see section 10 |
| Arcs | feet swing on a parabola between contacts, hands on a quadratic; no limb moves in a straight line | sample the joint positions over the swing |
| Secondary action | one small secondary move per held pose (breath, brow, blink), amplitude 2-4 px or 2-3 degrees | a pose held over 4 frames without it is dead |
| Timing | the impact happens on a single frame; the hold is 2 frames; the recovery is longer than the strike | count the frames |
| Exaggeration | the extreme pose goes 20-30% further than the physically correct one, the settle returns exactly | the peak pose is unmistakably a peak |
| Appeal | the figure's face changes on the same frame as the impact, not after it | face and body land together |
## 10. Easing, as functions
These are the studio's easing curves, taken from 3b1b/manim `manimlib/utils/rate_functions.py` (same names, same formulas) so the name in a spec means one curve:
| Name | Formula | Use |
| --- | --- | --- |
| `smooth` | `t^3 (10 - 15t + 6t^2)` | default for any move between two poses |
| `rush_into` | `2*smooth(t/2)` | gravity, falls, anything accelerating into a hit |
| `rush_from` | `2*smooth((t+1)/2) - 1` | a snap out of a pose, launches |
| `slow_into` | `sqrt(1-(1-t)^2)` | a slide that decelerates into a stop |
| `there_and_back` | `smooth(2t)` for t<0.5, mirrored | a nod, a flinch, a recoil that returns |
| `overshoot` | bezier `[0,0,1.5,1.5,1,1]` | settle after a big move, never past 5% |
| `squish(a,b)` | hold the curve inside a window | a held pose with the same curve on both sides |
Never linear on a limb. Linear is allowed only for constant-velocity travel (a slide, a conveyor) and for opacity.
## 11. Smear frames and motion blur
The frames that make a stick figure feel alive are the ones where it is a blur, not a drawing:
- **When:** any limb whose joint angle changes more than 18 degrees between two frames, and the root when it moves more than 12 px per frame.
- **What:** on that frame, do not draw the normal limb. Draw the swept shape: a filled quad from the limb's previous position to its next, in the figure's ink at 55-70% opacity, with the limb's normal line on top at full opacity only for the leading edge.
- **How many:** 1 frame, at most 2 in a row. Three frames of smear reads as a mistake.
- **Impact blur:** 2-3 ghost copies of the whole figure at 15-25% opacity, spaced 1 frame apart behind the current position, only while the root is above 12 px/frame. Cut the ghosts the frame the figure stops.
- **On the hit itself:** 1-2 frames of near-black with one white slash (teardown `edit-and-rhythm/L10`, source nh37LqGWfwU), then the squash.
## 12. The two-frame test
A held pose is alive if something in it changes every 2-3 frames:
- locomotion: at least one channel changes every 2 frames (15 changes per second);
- a pose held longer than 4 frames needs a secondary move: breath (2-4 px of root or head), a blink (3-4 frames, one per 40-70 frames), a brow or a hand settle;
- nothing may hold 8 frames or more with zero channel change. If the film needs a pause, move the camera, not the figure.
## 13. The failure this section exists for
The rejected first stick film (`out/stick1.mp4`, 2026-12-10) drove every limb from a sine of time:
- the feet travelled on the sine's curve, so nothing was planted and the figure slid instead of ran;
- every joint moved at a constant angular rate, so there was no slow-in, no slow-out and no pose;
- the impact had no anticipation, no smear and no squash, only a squash drawn as a shorter figure;
- the head, hands and feet shared one clock, so there was no overlap.
The fix is not more frames. It is: targets instead of angles, IK so feet plant, key poses every 3 frames, easing per channel, smear on the fastest frame, squash with a 2-frame hold, and the head on a 2-frame lag.
## 14. Verification numbers
Before a motion shot is shown, measure it:
1. per-frame root speed: it must vary (min < 0.5 x max on any travel with a start or a stop);
2. planted-foot slip: the stance foot's world x must not move more than 3 px during its contact frames;
3. hold lengths: the longest run of frames with no channel change must be <= 7;
4. impact: exactly 1-2 flash frames, a squash of 2 frames, recovery 4-6;
5. smears: present on the fastest frame of every swing, absent everywhere else.
## 15. Anatomical IK constraints, rolling physics & multi-frame QA (updated after film7 review)
Never judge motion from a single still (`frame_20s.png`), never leave a pushing character with a low hip or downward-bent knee, and never leave a panel without a live motion carrier during opening or verdict beats:
1. **Anti-kneeling knee law (`solve_knee_ik`):** In `push`/`walk`/`stand`/`think`/`react` modes, keep hip height `>= 110px` above `ground_y` (`h ~ 375`) and enforce `knee_y <= ground_y - 22px` (`motion_qa` refuses any unintentional kneeling on the floor).
2. **Unified ground-scroll locomotion & clean release:** Drive stride cycle phase (`sc / stride_len`), ground reference markers/chips, and push-rolling angle from ONE integrated `scroll_at(t)` curve so stance feet move backward at `-scroll` (`0px` ground slip). When the character plants feet at payoff (`push_release_t`), stop `ground_scroll_x` cleanly so shoes never slide on moving pebbles, while freeing the sphere to keep rolling across the floor.
3. **Asymmetric rolling props + every-3s sliding-window audit:** Never draw 90°-symmetric cracks or mirrored facets on a rotating prop (`90°` turns look stationary!). Draw bold asymmetric geological strata, pale mineral bands, off-center cavities, and single-hemisphere fractures while keeping top spotlight shading fixed in world space. `motion_qa.py` enforces `>= 45°` in **every** 3-second sliding window of rolling plus an encoded-MP4 `~90°` rotational pixel difference test (`mean_diff >= 8.0`, `changed_pct >= 10%`).
4. **Post-counter reaction carriers & continuous strokes:** Animate whiteboard/diagram strokes continuously (`frac = clamp(prog - k)`), finish diagram progression cleanly alongside the counter (`counter.end_s == diagram.end_s`), and drive `20..24s` verdict windows with explicit reaction acting (`react` mode) + continued prop motion so neither panel stalls `>= 2.0s`.
5. **Mandatory multi-frame motion strip:** Always generate and inspect `<film>_motion_strip.jpg` (12 frames across `0..dur`) alongside `python3 build/motion_qa.py <film>.mp4 --strip` and `gate.py`.
## Lessons from teardowns
- [motion] No cut inside a comparison panel: 2 cuts in 14.0 s and 2 cuts in 33.1 s, so all motion happens inside one continuous shot and both sides of the comparison stay in one glance. (source: EmFCKBm33CU, 32910 views)
- [motion] Dense cutting does not break the action: 63 cuts in 35.0 s at 0.55 s per cut, with one continuous body action per scene and no pose reset across a cut. (source: 7owqvI9foy4, 471635 views)
- [motion] Tie stride cycle, rolling rotation (>360 deg with fixed top spotlight shading), and ground markers to one scroll integral, keep knees >=24px off floor via solve_knee_ik, and audit a 12-frame strip via motion_qa.py. (source: jpj3u8o8pv0, 13932201 views)
- [motion] Enforce >= 45 deg rotation across every 3-second sliding window of rolling motion, require bold asymmetric prop strata/cracks verified via ~90-deg pixel diff on the encoded MP4, and bridge post-counter verdict windows with continuous prop roll plus actor reaction acting. (source: jpj3u8o8pv0, 13932201 views)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **movement-and-animation** — Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy or surprised. Load it whenever something moves in the film, and when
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
## What-If Story Engine cross-ref (2026-12-21)
For 16:9 what-if long-form in the measured XsGxLAZHxaU grammar, load
skills/notanextra-whatif-story-engine/SKILL.md alongside this skill; it
owns premise/script/directing for that lane and cites this skill for its
domain. Vertical Shorts law here is unchanged.
