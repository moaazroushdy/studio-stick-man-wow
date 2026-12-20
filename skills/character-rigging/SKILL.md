---
name: character-rigging
description: Comprehensive 2D character rigging (owner order 2026-12-19 "جمع منهم كلهم سكيل ريج شاملة") — stickman skeleton underneath + illustrated character skin + professional wardrobe layers on top, synthesised in own words from the best mechanics of Rive, DragonBones, Spine, Lottie, GSAP+SVG, Live2D, Synfig/OpenToonz and the wow joint system. FULL ANIMATION ONLY: articulated joints, IK/FK, facial rig, secondary motion, walk/action cycles. BANNED as primary motion: pose plates, moving stills, Ken Burns, crossfades, parallax-only, static cutout sliding. Mandatory whenever a recurring character must act in this repo.
---

# Character Rigging — سكيل الريج الشاملة

Owner orders 2026-12-19: "انميشن كامل مش صور بتتحرك" + "ارسم الاستيك مان زي
الشخصية وحركها" + "تلبيس احترافي جدا" + "بافضل اسكيلز ريج على جيت هاب اعمله
واستخدمه" + "جمع منهم كلهم سكيل ريج شاملة وحطها في ريبو الاستيك مان".

Construction lock: **stickman skeleton rig underneath** (neck / shoulder /
elbow / wrist / hip / knee / ankle pivots, walk cycle, anticipation →
action → follow-through/settle, squash-stretch) **+ character skin on top**
(face, hair, beard, expressions) **+ wardrobe layers over the rig**
(blazer/shirt/trousers/shoes/watch for the Kafka presenter; sleeves follow
elbow/wrist, hem secondary motion). Movement quality = stickman studio
animation; appearance = the approved character illustration. Never a bare
stick figure, never a moving picture.

## Source synthesis (own words; attribution + licenses in references/sources.md)
| Source | Mechanic adopted | Not adopted / why |
|---|---|---|
| Rive (rive-wasm, MIT) | state-machine thinking: named states (idle/walk/point/celebrate) + transitions; mesh deformation concept | .riv authoring needs Rive editor GUI — not drivable headless |
| DragonBones (MIT) | bone hierarchy + IK chains + slot/attachment swapping (wardrobe, props) | armature export needs its editor |
| Spine runtimes (proprietary editor) | skins/attachments, mesh weights, IK constraints, draw-order keying | editor is proprietary/paid; runtime license restricts — concepts only, no code/assets |
| Lottie (lottie-web, MIT) | shape-layer paths, trim/morph of vector shapes, keyframe easing curves | authoring via After Effects/Bodymovin; playback ≠ rig authoring |
| GSAP (free standard license) | **chosen runtime**: deterministic paused timeline, seek(t) frame-stepped render, back/sine/power easings, stagger, transformOrigin pivots on SVG groups | — |
| Live2D Cubism (proprietary) | facial parameter rig: blink, brow, mouth shapes, head tilt/turn as named parameters | proprietary editor/format — parameter concept only |
| Synfig / OpenToonz (GPL / BSD-ish) | cutout hierarchy, warp/deform regions, onion-skin QC mindset | GUI-first authoring, heavy export path |
| wow joint system | pivot naming, walk cycle, anticipation/follow-through, squash-stretch, motion reset ~2s, still ≤3s | — |

Runtime decision (bounded hill-climbing, frozen criteria: articulation
incl. IK/FK + deformation, deterministic 1920×1080 frame-stepped render,
license, maintenance, integration cost): GSAP + layered SVG rig wins for
this house — fully programmatic (no editor GUI), seek-deterministic,
Arabic text typeset in our render layer. Beam: Rive (best state machines,
editor-locked), DragonBones (best open bones/IK, editor-export). Full
scored table + verified repo stats: references/sources.md.

## Rig architecture (templates/rig-template.html is the working starter)
1. **Skeleton**: nested groups, one per bone, pivot at the joint:
   hip → torso → neck → head; shoulder → elbow → wrist → hand(+prop slot);
   hip → knee → ankle → shoe. GSAP transformOrigin as fill-box % at the
   joint (e.g. arm '50% 0%', head '50% 92%', torso-at-hip '50% 56%').
   ⚠️ transformOrigin px in SVG = bbox-relative, NOT joint coords — the
   #1 rig bug (detached limbs/gaps). Verify on a pose sheet before render.
2. **IK/FK**: FK keyframing default (presenter gestures); two-bone IK
   (law-of-cosines solve for shoulder/elbow or hip/knee) when a hand/foot
   must hit a target (place receipt, step plant). Declare per action.
3. **Skin + deformation**: vector shapes per bone; squash-stretch on torso
   scaleY around hip pivot; cloth = separate paths (blazer panels, lapels,
   hem) with lagged rotation = secondary motion; hair cluster bounce;
   shirt cuff + watch ride the wrist bone. Mesh-weight idea simplified:
   overlapping tapered limb shapes hide joint seams at all angles.
4. **Facial rig (Live2D-style parameters)**: blink (eye scaleY), brow
   raise/angle, mouth shapes (worry/smile/open — opacity swap), pupil
   look-at, head tilt/turn. Expression change is mandatory in proof strip.
5. **Wardrobe lock (Kafka presenter, all scenes)**: tailored deep-teal
   blazer open, clean lapels, cream shirt, no tie, tailored trousers with
   crease, brown shoes, wristwatch, gold buttons accent. Fabric shading,
   seams, collar — professional read at 168px. Identity unchanged:
   short curly hair, trimmed beard, same face.
6. **Cycles**: walk = thigh/shin swing ±30°/38° sine, arm counter-swing,
   body bob, weight shift; action = anticipation (crouch/wind-up) →
   action (back.out overshoot) → follow-through/settle. Breathing idle:
   torso scale ±0.8% sine. No still >3s; reset ~2s; beat-sync to words.
7. **Elements animate internally**: rollers rotate, receipts flow, stamp
   squash-down, phone buzz, alarm rotate, bookmark slide. Camera
   (push/pan/parallax) is seasoning, never the motion itself.
8. **Deterministic render**: paused GSAP timeline + window.seek(t);
   continuous systems (rollers, flow, breathing, secondary) computed from
   t inside seek() so any frame is reproducible. Headless Chromium
   (playwright-core) screenshots → FFmpeg H.264/AAC. Arabic RTL: svg
   dir=ltr, text direction:rtl, text-anchor:start = right edge.

## QC gates (all must pass; evidence saved with package)
- [ ] Rig diagram frame: skeleton/joints visible under skin, labelled
- [ ] Pose sheet ≥5 poses + frame strip ≥12 frames proving articulation
      + expression change (not just translation)
- [ ] Motion QA: mean frame change measured, zero still steps
- [ ] No banned motion (plates/Ken Burns/crossfade/parallax-only/cutout)
- [ ] Wardrobe follows joints (sleeves/hem/watch), 168px + grayscale read
- [ ] Owner MOTION approval on 8–12s proof clip before full-scene render

## Proven use
Kafka explainer v3 proof (2026-12-19): ~/workspace/your_files/kafka-explainer-v3/
proof-motion/ — 11s clip, rig diagram, pose sheet, frame strip; rig source
work2/rig.html (GSAP timeline + seek render). Owner chose illustration
direction C + full animation + professional wardrobe; motion approval gate
before the 14-scene render.

## ANATOMY / RIG INVARIANTS — HARD GATES (owner rejection 2026-12-19)
Golden negative example: Kafka proof v1 — owner: «راسه بتنفصل، وضع جسمه مش
مظبوط، رجليه مش مظبوطة، الرسمة كلها مش مظبوطة خالص». Motion approved,
drawing vetoed. Maker had predicted pass → predicted-vs-owner ledger entry:
anatomy axes are MEASURED, never vibe-scored. Full defect list:
kafka-explainer-v3/proof-motion-v2/FAILURE_LEDGER.md. These invariants are
vetoes; a clip violating any one is not shown to the owner.

### Attachment integrity (gap = 0px, every frame)
- Head-neck: neck is a TRAPEZOID (wide at shoulders, narrower at jaw),
  drawn UNDER head and OVER torso; shirt collar + blazer lapels overlap
  the neck base; beard/jaw overlaps neck top. Head pivot sits INSIDE the
  neck mass (atlanto-occipital point, ~jaw level), never at chin edge.
  Measured check: sample the neck column in rendered frames — skin/collar
  pixels continuous from jaw to shoulder line, gap 0px at all head angles.
- Every joint gets a CAP: shoulder ball (sleeve), elbow/knee overlap
  discs, hip covered by trouser seat/pelvis piece, wrist cuff+watch.
  Limb shapes are tapered capsules centred on the bone line, extended
  ≥40% of limb width past each joint so rotation can never open a notch.
- Pivots are EXPLICIT joint coordinates (nested group translate to joint,
  children drawn relative, rotate about origin). GSAP bbox-% transformOrigin
  is BANNED for character bones (bbox includes children → wrong pivot =
  detached limbs, the v1 root cause). svgOrigin with measured joint coords
  or analytic seek() kinematics only.

### Proportion chart (declare before drawing; measure on pose sheet)
- Hero presenter: 6 head-units total. Landmarks: chin→shoulder 0.35H,
  shoulder width ≈1.15 head-widths, elbow at waist, wrist at hip,
  fingertips mid-thigh, pelvis at 3.1H from crown, knee at 4.55H,
  ankle 5.85H. Neck width ≈0.45 head-width. Hands ≈0.75 face height,
  with palm + 4 fingers + thumb (fist-circle hands banned).
- Silhouette check at 168px + grayscale: head/neck/shoulder mass reads
  as ONE connected shape; legs separate with negative space between.

### Posture + legs (foot planting is physics, not swing decoration)
- Spine curve + pelvis tilt declared per pose; centre of mass over the
  support foot (drop a plumb line in QC frame); crouch = hip hinge +
  knee bend, never whole-torso scaleY.
- Walk = foot TARGETS planted in world space + two-bone IK: stance foot
  locked (slide ≤2px/frame measured), heel-strike → flat → toe-off roll,
  swing foot arcs with knee flexion, knee angle limits 0–120°, no
  hyperextension, thighs offset ±hip-width (never one centre column,
  never crossing through each other).
- Shoes stay flat in stance; ankle joint visible between shin and shoe.

### Eye system — mandatory (owner: «حركة العين كمان وهي بترمش»)
Eyes are animated organs, not painted dots:
- Gaze: pupils + iris move to look-targets (receipt → lanes → camera);
  saccade (80–120ms) BEFORE head turn; head follows gaze, not vice versa.
- Blink: EYELIDS (upper lid path descends, lash line), 120–180ms total,
  every 2–4s, double-blink on emotion beat, blink on head-turn settle.
  Whole-eye scaleY squash is banned (reads as eye shrinking, v1 defect).
- Brows + mouth transition with emotion arc; eye white, iris, pupil,
  catchlight all present at proof resolution.

### Automated QC before owner view (evidence in package)
- [ ] Head-neck gap = 0px sampled across ≥14 strip frames
- [ ] Foot-slide ≤2px/frame during stance; plumb-line posture frame
- [ ] Proportion landmarks measured vs chart (±5%)
- [ ] Frame strip ≥14 frames INSPECTED by maker, defects named honestly
- [ ] Eye proof: gaze targets + ≥2 blinks visible in strip/clip
- [ ] Old-vs-new side-by-side when redoing a rejected proof

## Faces cross-reference (2026-12-19 owner critique)
Kafka proof rejected: head detached, posture/legs/drawing wrong, no eye
movement/blinking. Binding fix lives in skills/faces-expressions/SKILL.md:
neck overlap + collar covers joint (zero gap every frame, QC neck crops at
extreme poses), pupil saccade 80-140ms before head turn, blink 120-180ms
every ~2-4s. Rig QC must include the gaze/blink test clip; a rig that
cannot pass it does not render.

## Square-knee + broken-hand fix (owner rejection 2026-12-19 20:31)
Owner on proof v2 screenshot: «ليه ركبه عاملة مربع كده وليه ايده مكسورة كده».
Golden negatives — these constructions are BANNED:
- **Square knee/elbow:** limb drawn as straight quad/polygon capsule.
  Polygon corners protrude past the joint circle when bent and read as a
  square joint. LAW: limbs are tapered shapes with true semicircular arc
  caps (arc outline, correct sweep) or round-cap strokes; silhouette must
  stay continuous and rounded through the bend at every angle; add a soft
  trouser/sleeve crease across the inside of knee/elbow. QC: zoom crops
  of knee + elbow at max bend in every proof package — any corner/square
  silhouette = fail, no owner view.
- **Broken hand:** hand rotated independently of the forearm (fixed pose
  angle) so wrist bends unnaturally and fingers point against the arm.
  LAW: hand is built ON the forearm axis (local +x = wrist→fingertips,
  angle derived from elbow→wrist direction every frame); wrist deviation
  only within natural limits (±25° unless acting beat declares more);
  palm elongated along axis, 4 fingers continue axis with spread/curl,
  thumb on inner side, grip fingers curl over prop edge; hand ≈0.75 face
  height. QC: zoom crops of both hands (open + grip) in proof package.
- **Prop/head/title collision:** background props (wall clock) must keep
  safe separation from hero head path and title block in ALL frames
  (scene-composition cross-ref); check strip frames, not one still.
- **Voice+SFX together:** narration and element/transition/ambience layers
  are mixed TOGETHER, ducked — never cancel the speaker to show SFX or
  vice versa (owner: «فين صوت الشخص اللي بيتكلم مع الاصوات التانية ليه
  بتلغي واحد»). Egyptian-dialect voice gate still applies to the speaker.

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
