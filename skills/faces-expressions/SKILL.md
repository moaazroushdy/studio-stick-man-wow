---
name: faces-expressions
description: Faces & Expressions — الوشوش (owner order 2026-12-19, classroom reference + Kafka proof critique). Two systems: black round-head stickman face (white eyes, brows, mouth library, blink, gaze/saccades) and illustrated hero facial rig (brows/eyes/mouth/cheeks tied to narration emotion). Mandates pupil gaze before head turn, blink 120–180ms every ~2–4s, and the head-neck attachment invariant. Pairs with character-rigging, scene-composition, background-motion (crowd faces).
---

# Faces & Expressions — الوشوش

Owner reference: black round heads, big white eyes, tiny mouths — emotion
reads at 168px from eyes+brows alone. Owner critique of the Kafka proof
(2026-12-19, golden negative example — frame-strip in
your_files/kafka-explainer-v3/proof-motion/): head detached from body,
posture wrong, legs wrong, drawing wrong; explicit demand: **eye movement
and blinking**. This skill exists so that never ships again.

## HARD INVARIANTS (veto, no score overrides)
1. **Head–neck attachment:** neck overlaps torso by ≥18% of head height;
   collar/hoodie rim covers the joint; ZERO gap, zero floating, zero
   sliding at every frame, every head tilt/turn. QC: zoom crop on the neck
   at extreme poses in the contact sheet; any visible separation = reject.
2. **Eyes move before the head:** gaze saccade to the target first
   (80–140ms), head follows 100–200ms later, body last. A head that turns
   with dead centred pupils reads as a doll — reject.
3. **Blink always:** eyelid close+open 120–180ms total, every ~2–4s per
   character (staggered across crowd), plus a blink on every big emotion
   change and head turn. No character stares unblinking >4s.
4. **Emotion in body before face:** posture/weight/hands change first or
   together; face alone on a neutral body is a mask, not acting
   (performance-and-emotion cross-ref).

## System A — black round-head stickman face
Construction: solid black circle head; white oval eyes (pupil = black dot
that travels inside the oval); brows = short white/black arcs above eyes;
mouth = small white shape, friendly by default (appeal rules below). Expression library (eyes/brows/mouth):
| Emotion | Eyes | Brows | Mouth |
|---|---|---|---|
| happy | round, pupils centre-up | soft raised arcs | small smile arc, NO teeth |
| worried | pupils side/down, lids half | inner ends up | small wavy line |
| angry | lids slanted down-in | steep V | flat tight line |
| surprised | huge round, pupils tiny centre | high flat | small O |
| thinking | pupils up-side, one lid lower | one raised | side small line |
| proud | lids relaxed half, pupils centre | level | closed smile |
| sad | lids droop outer-down | inner up | downturned arc |
| sleepy | lids 70% closed | flat low | tiny yawn O |
Transitions: 150–250ms ease, blink masks the switch. Gaze targets declared
per beat (hero / prop / crowd / camera). Head tilt ±8° max for emotion,
nod = 2 beats 300ms. Crowd faces use the same library at lower amplitude.

## System B — illustrated hero facial rig (Kafka C character)
Layered parts: brow L/R (raise/angle), eyelids (blink + emotion lids),
pupils (gaze x/y), mouth set (closed smile / open talk / O / grimace /
teeth), cheek blush/shadow opacity, head tilt/turn on the neck pivot.
- Emotion arc tied to narration: storyboard declares face state per line;
  transitions land ON the emphasis word, anticipation brow move 120ms before.
- Lip-sync: narration-over-action = mouth mostly closed/smiling (he is not
  the speaker); dialogue = viseme set A–H/X driven by audio analysis
  (Rhubarb-style cue sheet), mouth swaps on cue frames, jaw follows.
- Blink/gaze invariants above apply unchanged; illustrated eyes blink with
  lid shapes, never scale-squash the whole eye to a line unless style-locked.

## Expression sheet gate
Before render: one sheet, both systems if used — 8 emotions × (face +
head tilt + body posture), judged at 168px: emotion named correctly by a
fresh viewer or redrawn. Sheet + neck-attachment crops + blink/gaze test
clip (3s: look left, blink, look at prop, smile) are proof artifacts.

## Bounded Hill-Climb Contract
- Candidates: 3–5 face constructions/expression sets at sheet fidelity.
- Objective: emotion read at 168px 35, gaze/blink life 25, identity kept 20,
  transition smoothness 20.
- Hard gates: neck invariant; saccade-before-head; blink cadence; body-first
  emotion. Any gate fail = reject regardless of beauty score.
- Evidence: expression sheet, neck crops, 3s gaze/blink clip, contact sheet.
- Budget: standard (beam 3, max 2 rounds/stage, 3 final-whole).
- Ledger: film hill-climb ledger; owner vetoes recorded as golden pairs
  (Kafka proof critique is entry #1).

## Sources
Synthesised in own words from Live2D facial-parameter concepts (proprietary
editor — concept only), Rive state machines, DragonBones slots, Rhubarb
Lip Sync cue mechanics, OpenToonz mouth-chart practice. Verified numbers in
references/sources.md. Nothing proprietary copied.

## Friendly appeal rules (owner order 2026-12-19 — scary-face veto)
Golden negative: scene-bg-faces proof v1 — kids looked scary, mouths were
big teeth grids with harsh brows ("ليه اشكال العيال تخوف وبقوهم يخوف كده").
- Mouths SMALL and simple: smile arc, tiny open O, flat line, small wavy.
  Mouth width <= 0.45 head radius for crowd/kids. NO teeth grids, NO wide
  grin bars, NO sharp zigzag mouths — unless villain/horror is declared
  in the brief for that character only.
- Brows soft arcs, thin, high; steep V brows only for declared anger beat,
  never resting face. Eyes round with highlight, spaced wide; cheeks/
  blush optional for kids. Head round, no sharp chin/jaw on kids.
- Resting crowd face = calm friendly; emotion amplitude lower than hero.
- Expression sheet judged for APPEAL as well as read: a fresh viewer must
  call kids cute/friendly, not scary, at 168px — else redraw.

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
