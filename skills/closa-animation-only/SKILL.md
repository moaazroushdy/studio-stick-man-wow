# Closa Animation-Only — كل فيديوهات Closa Studio أنيميشن

Standing user order 2026-12-17: **ALL Closa Studio videos must be animation.**
Applies to every Closa surface (@ClosaSales, @ClosaEG, TikTok @closa539) and
every future Closa queue item, in both studio trees.

## The rule (hard gate, never lowered)
1. Every Closa video is character animation: animated characters act the
   story on screen from Frame 0 to the last frame.
2. Motion reset every ~2s; no static shot >3s; no slide decks, no
   talking-head-only, no text-card-only, no static-image-with-voiceover.
3. Style lock per series, declared before production and held word-for-word
   in every prompt/shot: character design, palette, line/render style,
   background world. One series = one look; changing style mid-series
   requires a new series name.
4. Voice/captions support the animation, never replace it: if the story
   cannot be understood muted from the animated action, rework the shots.
5. Existing non-animated Closa assets are not re-published as new Closa
   videos; remake them animated first.

## Pipeline wiring
- Idea/script: beats must be seeable animated actions (who moves, what
  changes on screen every ~2s), declared in the plan.
- Plan/look: style lock + cast/place locks written before render.
- Render: animated shots only (studio engine, Flow, Blender, or 2D/3D
  animation lanes); last-frame chaining where Flow is used.
- QC gate (animation QC, all must pass):
  - [ ] Characters animated in every shot; no static/talking-head-only shot
  - [ ] Motion/state change at least every ~2s; longest still <=3s
  - [ ] Style lock held across all shots (no style drift)
  - [ ] Story readable muted from action alone
  - [ ] Frame 0 shows the animated contest/stake, hook <=1.5-3s
- Publish: packaging states the animated format honestly; AI disclosure
  where generation was used.

## Gate rules (source: skills/gate_rules.src.json)
- `closa.animation_required` = true
- `closa.max_still_s` = 3.0
- `closa.motion_reset_s` = 2.0

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **Closa Animation-Only — كل فيديوهات Closa Studio أنيميشن** — Closa Animation-Only — كل فيديوهات Closa Studio أنيميشن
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
