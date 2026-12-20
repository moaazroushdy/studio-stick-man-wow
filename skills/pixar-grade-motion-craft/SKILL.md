---
name: pixar-grade-motion-craft
description: Disney/Pixar-grade drawing + excellent motion graphics for stickman films — measured style bible (5 HEX colours, line, shadow, head ratio, set density), character lock, one-shot-one-motion storyboard, real walk physics (foot plant, ease in/out), slow push-in camera, colour-isolation storytelling, contact-sheet QC before any owner view, and the mandatory START-FRAME APPROVAL GATE (owner sees and approves the opening image before any generation/render continues; change-requested = regenerate). Owner order 2026-12-19 after reference teardown 44k7PGuYbL0. Use for every film in this repo, before script-to-render.
---

# Pixar-Grade Motion Craft — رسم وموشن بمستوى Disney/Pixar

Owner order 2026-12-19: learn everything from the reference lesson
(youtu.be/44k7PGuYbL0, Abdo Builds Things, 13:10, 72,219 views at fetch —
a code-animation cartoon lesson, HyperFrames + FFmpeg; forensic report in
the research folder, style/method only, no copied character/set/music) and
make this repo produce beautiful work with excellent motion graphics, with
a pipeline that **shows the owner the start image first** and continues
only after his approval; if he dislikes it, he says change it and it is
regenerated. This skill is that standard. It binds with
`fine-arts-character-drawing` (beauty rubric avg >= 8, no axis < 7),
`docs/FIRST_TIME_RIGHT_ART.md` (proof frame + tournaments),
`bounded-hill-climbing`, `captions-artistry`, and viral Stage 0.

## 1. START-FRAME APPROVAL GATE — بوابة صورة البداية (hard, owner-facing)

No film generates clips or renders motion before the owner approves its
start frame. State machine, recorded in the film plan/spec:

`START_FRAME_APPROVAL_REQUIRED: generated -> shown -> approved | change-requested -> regenerate -> shown -> approved`

1. **Generate candidates (bounded hill-climb, micro/standard):** 3–5 diverse
   start-frame candidates (vary composition/camera/palette/hero pose, one
   lever family at a time), screen with the beauty rubric + 168px +
   grayscale + safe zones, keep the winner and one diverse alternative.
2. **Show the owner** the winner large + the alternative small, with one
   line each: what Frame 0 promises silently (topic + stakes + open
   question) and the measured rubric. Ask exactly one question: approve,
   or what to change?
3. **Approved:** lock the frame as the film's visual contract — character,
   palette, set, light, camera. Every later clip/scene starts from it or
   its approved descendants (last-frame chaining where Flow is used).
4. **Change-requested:** apply the owner's named change only (one lever),
   regenerate, show again. Never argue, never silently keep the rejected
   frame, never proceed "meanwhile" with generation/render of the film.
5. **Ledger:** predicted rubric + owner verdict + change reasons in
   `docs/hill-climb-ledger.md` (predicted-vs-owner), so first-time
   accuracy measurably improves.
6. A film whose plan lacks `start_frame: {state: approved, file, rubric}`
   fails G2/G4 review — the gate is a refusal, not a reminder. Owner
   override is possible only as a logged explicit order, never assumed.

The same gate applies per new scene set/character when they first appear:
one approved still before motion (reference lesson, messages 3–5).

## 2. Measured style bible — قِس، لا تصف

Before production, measure and freeze (numbers, not adjectives):
- **5 colours with HEX** (bg, primary, secondary, accent, hero) sampled
  from approved frames; hero carries the one saturated colour, supporting
  cast/set stay muted so the eye lands on the hero in <0.5s.
- **Line:** weight as % of frame height, outline colour/absence, corner
  radius; **shadow:** direction, softness, opacity, contact-shadow rule.
- **Character construction:** head-to-body ratio in head-units, eye size/
  placement, silhouette read at 168px in black, one distinguishing mark
  per character; fine-arts rubric avg >= 8, no axis < 7, kindergarten/
  crude code-drawn figures banned as final art.
- **Set density:** the reference classroom lesson — a filled, believable
  place (props that name the location, background cast with varied hair/
  clothes, wall dressing, one readable sign) with zero dead space and
  zero clutter over the hero. Density is measured (repo density gate),
  not vibes: edge density / palette bins / character scale vs baseline.
- **Light:** one warm key + soft fill, gentle gradients, contact shadows
  grounding every figure; no flat pasted-on look, no black explainer bg.

## 3. Storyboard: one shot = one motion

- Write the shot list first; each shot carries exactly one primary motion
  and one story beat, mapped to the narration line and SFX/silence.
- One approved still per shot before animating it (start-frame gate §1
  applied at shot level for new sets/angles).
- Character lock: filling the set or changing angle never changes the
  hero's face, outfit, proportions, or palette.

## 4. Motion physics — حركة حقيقية لا انزلاق

- **Walk:** raise the hips so legs straighten; the planted foot stays
  fixed in world space until the body passes over it, then lifts
  (foot plant, zero foot-slide); counter-swing arms; slight bob synced
  to steps. Crossed-leg or floating-foot frames are QC failures.
- **Easing law:** every move starts gently and settles before stopping
  (ease-in-out; pops use a declared overshoot, e.g. scale 1.07->1.0 in
  120ms, cubic-bezier(0.34,1.56,0.64,1)); linear motion is banned except
  declared mechanical moves (clock hands, counters).
- **Anticipation/follow-through** on hero actions; idle life (breathing,
  blink, micro-sway) on held characters — frozen cast only when the story
  freezes them, declared as such.
- **Camera:** slow push-in as the default in every shot (declared %/s),
  cuts on narration beats: wide -> close detail -> close hero -> over-
  shoulder payoff. No random zooms, no shake without story cause.
- **Colour as story:** one declared colour rule per film (reference:
  time stops = desaturate everything except the hero). Grade changes are
  beats with SFX/silence, not decoration.

## 5. Sound as a layer (with transition-sounds law)

- Ambience/foley establishes place (clock ticks, room tone); a dramatic
  beat may cut ALL sound at once (declared silence with reason), leaving
  one hero sound synced to picture (footsteps on foot plants).
- Every transition declares SFX or deliberate silence in the SFX ledger,
  frame-synced, ducked under narration; loudness/true-peak measured.

## 6. Contact-sheet QC before the owner sees anything

Before showing any version: extract one frame per second into one page
and inspect it yourself — floating feet, occluded hero/props, wrongly
crossed legs, text outside its zone, garbled Arabic, face drift, palette
drift. Fix first, show after. Then draft at 720p; final render only
after owner approval of the draft (reference lesson, messages 7+10).

## 7. Save the style, then reuse

After each film, update this skill/style bible with the measured palette,
character lock, walk/camera/sound rules, and every fixed mistake, and
read it before the next scene (reference lesson, message 11). A style
that lives in chat does not exist.

## Lessons from teardowns
- [pixar-grade] Show the owner the start frame and continue only after approval; change-requested means regenerate before any generation/render (source: 44k7PGuYbL0, 72219 views, owner order 2026-12-19)
- [pixar-grade] Measure the style in numbers — 5 HEX colours, line weight, shadow shape, head-to-body ratio, set density — never describe it with adjectives (source: 44k7PGuYbL0, 72219 views)
- [pixar-grade] One shot carries one motion; write the shot list and approve one still per shot before animating (source: 44k7PGuYbL0, 72219 views)
- [pixar-grade] Walk physics: planted foot fixed until the body passes over it, hips raised, every move eases in and settles out — no foot-slide, no linear motion (source: 44k7PGuYbL0, 72219 views)
- [pixar-grade] Contact-sheet QC (one frame per second, one page) before the owner sees any version; fix floating feet, occlusions, crossed legs, stray text first (source: 44k7PGuYbL0, 72219 views)
- [pixar-grade] Colour isolation tells the story: desaturate the world, keep the hero saturated, cut all sound except the hero's synced foley (source: 44k7PGuYbL0, 72219 views)
- [pixar-grade] Hero wears the one saturated colour while cast and set stay muted, in a filled believable set with zero dead space (source: 44k7PGuYbL0, 72219 views)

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
