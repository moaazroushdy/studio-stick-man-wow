---
name: character-design
description: Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it before animating any person, creature or mascot, and when a character looks generic, stiff or unreadable. It does not decide wardrobe (costume-and-wardrobe) or timing (movement-and-animation).
---
# Character design
A character in a 30-second film has to be legible in one glance and expressive in one frame. Two properties, in that order.
Contributes to studio-standard: gate G4, factors P3, P4, P10, M7.
## 1. One drawing family
Every character in the film is drawn by the same hand: same line weight, same corner treatment, same fill rule, same eye construction. If the operator is a clean vector stickman and the customer is a wobbly sketch, the film reads as assembled from two projects.
Decide the family once:
- **Line**: weight in px at the design plane (e.g. 6px at 1080 wide), slightly irregular or perfectly even, but one choice.
- **Ends**: round caps, always, or square, always.
- **Fill**: outline only, or flat fill inside the outline, never both across the cast.
- **Head**: shape and how the face sits in it.
## 2. Proportions that read
For a stickman-family cast: **4 to 4.5 heads tall**, long single-line torso and limbs, small oval hands and feet. That proportion reads as an adult at any size. A 2.5-head chibi reads as a child or a mascot, which is a different film.
At 1080 wide, the head is roughly 90-120px in a full-body shot. Anything under 40px tall for a character means the face is gone: do not write an expression beat for a character that small.
## 3. Silhouette and staging
- Each character has a dominant silhouette difference (shared with costume-and-wardrobe).
- **Faces carry the beat.** Eyes plus brows plus mouth, three parts. A single worried face reused for the whole film is the most common way a drawn film feels dead.
- Expressions needed for a 30s film: neutral, alert, alarmed, defeated, satisfied. Five is enough, if the brows and the mouth both change.
- Body acts with the face: lean, shoulder direction, weight on one leg, hands doing something. A front-facing pictogram with a swapped mouth is not acting.
## 4. Drawing order for a shot
1. Block the pose as a stick skeleton: spine, shoulders, hips, limbs, head centre.
2. Place contacts first: hands on the object, feet on the ground.
3. Draw the outline over the skeleton, one line family.
4. Add the face last, at the exact beat the expression changes.
5. Check the silhouette filled black, at 40px.
## 5. Reuse and continuity
- Keep a cast sheet: one image with every character, neutral pose, labelled.
- Reuse the same drawing code for the same character in every shot. Do not redraw the operator per scene, or the proportions will drift and the audience will feel it without naming it.
- A character can be simplified further at small sizes, never elaborated.
## 6. Your check
- Silhouette test at 40px: distinguishable, black filled.
- Expression test: five expressions exist and differ in brows and mouth, not only in a caption.
- Contact test: hands touch what they hold; feet are planted.
- Family test: every character has the same line weight and fill rule.
- Proportion test: 4-4.5 heads tall, head 90-120px in a full shot.
- The face is never covered by a caption.
Hands the cast sheet and the drawing functions to movement-and-animation, and the pose set to production-design so props fit the hands.
## 7. The faceless 3D-shaded capsule mannequin (comparison-lane standard)
When a film uses the dark-stage comparison grammar (`jpj3u8o8pv0`, 13.9M views), do not draw thin 1-stroke lines or cartoon eyes/mouths:
- **Faceless spherical head**, ~5.4-5.7 heads tall (`h ~ 370-380px`, `HEAD_R ~ 0.088*h`), no eyes or mouth; posture and spine angle carry 100% of the emotion.
- **Capsule limbs & torso with directional shading**: dark outer outline, mid-grey shadow body, offset light-silver core + bright specular highlight toward the overhead spotlight, and darker tone on far limbs (`back leg -> back arm -> torso -> head -> front leg -> front arm`) for immediate 3D depth.
- **Grounded oval shoes & rounded hands**: hands and feet are solved via 2-bone IK (`solve_ik`) so palms touch the stone/marker and soles stay flat on the floor with zero gap or air-floating.

## Lessons from teardowns
- [character] Use a faceless 3D-shaded capsule mannequin (dark outline, directional highlight, darker back limbs, oval shoes, IK-pinned hands) instead of thin 1-line cartoon stick figures for dark-stage comparison films. (source: jpj3u8o8pv0, 13932201 views)
- [character] Trait-roster ensemble: recurring trait characters with known dynamics (Motivation impulsive and quits early, Discipline steady and methodical, Obsession unhinged and breaks its own body to win) so returning viewers read the cast before a word appears; keep each trait's silhouette, color and behavior consistent across films. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **character-design** — Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it before animating any person, creature or mascot, and when a character looks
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
