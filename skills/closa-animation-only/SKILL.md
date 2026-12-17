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
