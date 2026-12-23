---
name: professional-rig-anatomy
description: Professional character rig anatomy and natural movement — declared head-unit proportions, true joint pivots, palm/thumb orientation, feet grounding with contact shadow, zero detached parts, Disney 12 principles applied as measurable motion (arcs, anticipation, overshoot, follow-through, secondary, weight, acting). Mandatory before any character render/generation; owner v3 rejection 2026-12-21 (movement wrong) is the golden negative. Sisters: character-rigging (runtime), anti-robotic-natural-motion, drawing-beauty-proof-gate, camera-framing-distribution.
---

# Professional Rig Anatomy — تشريح وريج احترافي وحركة طبيعية

Owner rejection 2026-12-21 (v3): movement wrong, camera always tight.
Demand: professional drawing/rig, anatomy, natural body, every part in
its place, palm correct, natural movement, from the best world sources.
This skill is the measurable answer. A pose/motion violating a VETO is
not shown to the owner and does not render/generate further.

## Honest source coverage (2026-12-21)
Web-verified by search snippets only — 6 searches, 31 results inspected
at snippet level, 0 books read in full, 0 videos watched. Essence in own
words; numbers below are canon/practitioner conventions, labelled.
Disney 12 principles (Thomas & Johnston, *The Illusion of Life*, 1981):
en.wikipedia.org/wiki/12_basic_principles_of_animation ·
pluralsight.com/resources/blog/software-development/understanding-12-principles-animation ·
adobe.com/in/creativecloud/roc/blog/video/animation-principles.html
Proportions (Loomis): en.wikipedia.org/wiki/Artistic_canons_of_body_proportions ·
bodyproportion.com/head-to-body-ratio/ · scienceinsights.org/how-to-proportion-a-body-for-figure-drawing/
Hands/palm: charagacha.com/blog/how-to-draw-hands ·
eulore.ai/articles/how-to-draw-hands-64edc027 ·
graphiteandink.ink/figure-portrait-drawing/how-to-draw-hands-in-pencil-a-beginner/ ·
tips.clip-studio.com/en-us/articles/8230
Rigging IK/FK: mimicproductions.com/post/inverse-kinematics-explained ·
semenklenov.com/journal/rigging-in-cgi/ · cgiacademyhub.com/blog/ik-vs-fk-piernas-brazos
Weight/balance: blog.rocketsky.ca/tag/weight-shift/ ·
cursa.app/en/page/character-animation-starter-kit-balance-center-of-gravity-and-ground-contact ·
semenklenov.com/journal/character-animation/

## 1. Proportion chart — declare BEFORE drawing, measure on proof
Pick ONE system per character and write it in the cast sheet; mixing
systems mid-film = identity drift = FAIL.
| System | Heads tall (crown→chin = 1H) | Use |
|---|---|---|
| Natural adult | 7–7.5H | realistic presenter |
| Classical/ideal | 8H | elegant Disney/Pixar adult |
| Heroic | 8.5H | hero/god only, declared |
| Stylised cartoon adult | 5.5–6.5H | house cartoon (declare exact) |
| Child | 4–5.5H by age | declare age + H |
Landmarks (8H canon; scale proportionally for other H): chin 1H,
nipples/chest ~2H, navel ~3H, crotch/pelvis ~4H (half height), knee
~6H, sole 8H. Shoulder width ≈2 head-widths (classical male; narrower
declared for female/child). Elbow ≈ waist/navel line, wrist ≈ crotch
line, fingertips ≈ mid-thigh with arm hanging. Upper arm ≈ forearm
≈1.5H (8H system); hand ≈ face length (chin→hairline) ≈0.75H; foot
≈ forearm length. Eyes at vertical midpoint of head. Measure proof
landmarks ±5%; outside = redraw, never "close enough".

## 2. Joint pivots — rotation centres, not surface points
- Every bone rotates about the REAL joint centre inside the limb:
  shoulder ball inside deltoid, elbow at humerus end, wrist at carpal
  row, hip inside pelvis, knee centre, ankle between malleoli, neck
  pivot inside neck mass at jaw level (atlanto-occipital).
- Explicit joint coordinates only (nested group translate→joint,
  children relative, rotate about origin). Bbox-% transformOrigin for
  character bones is BANNED (bbox includes children → detached limbs).
- Joint caps/overlaps: shoulder ball/sleeve, elbow/knee rounded caps
  (true arc, never square polygon corner), hip covered by pelvis/
  trouser seat, wrist cuff. Limb tapered capsule centred on bone line,
  extended ≥40% of limb width past each joint.
- Joint limits (declare per rig, clamp in code/prompt): knee 0–130°
  flexion, NO hyperextension/backward bend; elbow 0–145°, no reverse;
  wrist ±70° flex/extend, ±25° deviation in acting unless declared;
  neck yaw ±70°, pitch −30/+45°; shoulder/elbow/knee pole direction
  fixed (knees point with toes, elbows point back/down).
- IK/FK law: FK for free swinging/gesture arcs (body-outward); IK when
  hand/foot must stay planted/gripping (feet on ground, hand on prop/
  wall). Production rigs offer both + pole vector (in front of knee,
  behind elbow) + IK/FK match so switching never pops. Declare per
  action in shot list: `limb: FK|IK, target, pole`.

## 3. Palm / hand correctness — VETO axis (owner: «الكف صح»)
Construction: palm = flattened tapered box (wider at knuckles than
wrist, real thickness/side plane), length wrist→middle knuckle ≈
middle finger length ≈ half total hand. Knuckle/fingertip rows on
ARCS (middle highest), never straight ruler line. Fingers: 3 segments
each, shortening toward tip, taper, joint slightly wider; middle
longest, index≈ring, little shortest (tip ≈ ring top joint). Thumb:
2 segments, thenar wedge muscle low near wrist (NOT a 5th finger on
knuckle line), tip ≈ middle of index base segment, angled out,
nail plane rotated ~90° vs finger nails, opposes fingers for grip.
Orientation table (check every proof frame — wrong thumb side = FAIL):
| View | Right hand thumb | Left hand thumb |
|---|---|---|
| Palm facing camera | viewer's LEFT | viewer's RIGHT |
| Back of hand to camera | viewer's RIGHT | viewer's LEFT |
| Palm down on table (fingers away) | thumb toward body midline side declared in pose sheet | mirrored |
Pronation (palm down) / supination (palm up) rotates forearm, not
just wrist — hand axis always derived from elbow→wrist direction;
independent hand rotation = broken wrist = FAIL. Palm side: pads
(thenar, hypothenar, finger pads), fingers look shorter (webbing
higher); back side: knuckles/tendons, nails. Grip: fingers curl over
prop edge, thumb opposes on near side, contact points touch prop
surface (no floating/intersecting). Fist-circle/mitten hands banned
for hero characters; simplified 4-finger cartoon only if style bible
declares it for ALL characters consistently.

## 4. Feet grounding + weight — no floating, no skating
- Foot = heel block + forefoot wedge + toes; ankle visible above shoe;
  sole flat in stance, heel-strike → flat → toe-off roll in walk.
- Contact shadow under EVERY planted foot/hand/knee: soft dark ellipse
  at contact patch, darkest at contact, scaled/faded with height when
  airborne (shadow stays on ground plane, shrinks+lightens with jump).
  No contact shadow = pasted-on = FAIL. Ambient tint + rim light tie
  figure to scene light (never flat cutout).
- Centre of mass ≈ pelvis; plumb line must fall INSIDE base of support
  (polygon of planted contacts) in held poses, or pose must show the
  catch (step/grab/fall). Before lifting a foot, hips shift over the
  planted foot; torso counter-tilts. Weight shift ≠ hips sliding on a
  rail: compression into support leg → pelvis transfer → settle.
- Stance foot locked in world space (slide ≤2px/frame measured);
  walk phase from distance travelled, never time alone. Swing foot
  arcs with knee flexion + toe clearance; thighs offset ±hip width,
  never one centre column, never crossing through each other.

## 5. Natural movement — Disney 12 as measurable checks
1. Squash & stretch: volume preserved; on landings/emphasis, never
   whole-torso scaleY instead of joint motion.
2. Anticipation: opposite pre-move before every major action (crouch
   before jump, wind-back before throw, gaze before reach) 80–250ms.
3. Staging: one idea/pose readable in silhouette at 168px.
4. Pose-to-pose blocking first (stepped keys), then in-betweens.
5. Follow-through/overlap: hair/cloth/sleeves/lantern lag, overshoot,
   settle AFTER body stops; parts never all stop same frame.
6. Slow-in/out: ease every acting move; linear interpolation banned.
7. Arcs: wrist/nose/toe paths are curves; straight-line limb paths =
   robotic = FAIL. Track arc on strip frames.
8. Secondary action supports main (breathing, blink, cloth) — never
   competes. Breathing idle ±0.8% torso, blink 120–180ms every 2–4s,
   gaze saccade 80–140ms BEFORE head turn (eyes lead).
9. Timing/spacing = weight: heavy = slower accel + longer settle;
   light = quick. Declare frames per action.
10. Exaggeration within anatomy limits above — push pose, never break
    joint/palm/proportion vetoes.
11. Solid drawing: form turns in space (side planes on palm/head/
    torso), no flat symbols rotating.
12. Appeal: beauty gate (drawing-beauty-proof-gate) avg≥8, no axis<7.
Acting: intention sentence per beat (want → obstacle → decision);
notice→react→decide→act; body first, face second, details last;
asymmetry (shoulders/hips counter-tilt, contrapposto S/C line of
action) — mirrored T-pose acting = FAIL.

## 6. Detached-parts VETO (gap = 0px, every frame)
Head-neck skin/collar continuous jaw→shoulders; shoulder/elbow/wrist/
hip/knee/ankle overlaps continuous at extreme angles; hair attached
to skull mass; clothing follows joints (sleeve→elbow/wrist, hem lag);
prop in hand contact-locked. Sample neck + both hands + knees +
feet crops at max bend in proof package; any gap/notch/square joint/
wrong thumb = FAIL, no owner view.

## 7. Proof package before render/generation spend
- [ ] Cast sheet: H system + landmarks measured ±5%, turnaround
- [ ] Pose sheet ≥5 poses (stand contrapposto, walk contact/passing,
      reach/grip palm-to-camera, sit/crouch, emotion peak) silhouette
- [ ] Hand sheet: palm + back, both hands, grip — thumb side checked
- [ ] Rig diagram: pivots/poles/IK-FK declared; joint limits listed
- [ ] Motion strip ≥14 frames: anticipation→action→overshoot→settle,
      arcs, contact shadow, stance slide ≤2px, blink+gaze visible
- [ ] 8–12s motion proof approved before full film (owner/council
      per repo law); predicted-vs-owner verdict logged

## Bounded hill-climb contract
Candidates 3 pose/motion variants on same beat; frozen rubric:
anatomy/palm 30, weight/grounding 25, arcs/timing 20, acting/
silhouette 15, appeal 10. Hard gates = §§2–6 vetoes. One lever per
refinement (pose OR timing OR secondary), max 2 rounds/stage.

## Professional movement + clarity addendum (owner v4, 2026-12-21)
Movement must be professional AND explain the story
(`../visual-story-clarity/`): anticipation→arc action→overshoot→
follow-through→settle on every acting beat; weight shift before
steps/reaches; grip/reaction hands; eye-leads-head with blink law;
foot planting slide ≤2px/frame; hair (arabic-character-hair styles:
braids/ponytail/curls/hijab drape) secondary lag without covering
acting eyes; readable hold on the visible change moment. Proof
strip + mute-test retell before full render; confusion or robotic/
weightless motion = FAIL, fix one lever and re-proof.

## Professional Stickman Body Law (owner rejection 2026-12-23)
- Proportions (heroic chibi-pro): head 1/4.2 body height, neck short, torso 1.15 head, thigh=shin=0.95 head, upper arm=0.75 head, forearm+hand=0.75 head. Joints visible as smooth bends, never single straight scissor legs.
- Every limb = 2 segments + end effector: thigh→knee→shin→ankle→foot (toe forward), upper arm→elbow→forearm→wrist→hand (fingers hinted). Far-side limbs darker/desaturated 70% value for depth.
- Torso is a tapered clothed volume (shirt/vest/jacket silhouette, collar, tie/scarf secondary motion), pelvis block, shoulder line. Head profile has nose, brow, ear, hair mass at back/top.
- QC FAIL: front-facing head on side-running body, both eyes visible in profile run, legs as straight split sticks, arms straight down while running, no feet/hands.
