# Studio Agent Playbook & Permanent Engineering Memory
Read this file FIRST whenever building, replicating, or auditing any stickman or short explainer video.
Every rule here exists because an earlier film failed without it. Follow these steps in strict order
so every specification, motion curve, prop geometry, and script runs cleanly on the FIRST attempt.

---

## 1. Golden Operating Law: Measure First, Spec Second, Render Last
Never jump directly from a video idea or reference clip into writing a `build/film*.py` script.
Execute these exact 7 stages in order:

```
1. Deconstruct Source  (skills/video-deconstruction/SKILL.md + build/deconstruct.py + 12+ frames inspected)
2. Lock Plan           (build/plan.py + skills/attention-and-curiosity/SKILL.md: declare the one-sentence question, Frame 0 gap, re-hook map, payoff promise)
3. Author Spec JSON    (build/specs/<film>.spec.json)
4. Pre-Render Gate     (build/spec_check.py --spec ... --profile ... --script ...)  [MUST PASS]
5. Render              (build/<film>.py)
6. Motion & Strip QA   (build/motion_qa.py out/<film>.mp4 --strip + visual strip inspection)
7. Gate & Score        (gate.py + build/score.py + attention-and-curiosity checklist section 6/7 incl. stranger test)
```

---

## 2. How to Analyze ANY Stickman Reference Video Deeply (Phase 1)
When given a reference `.mp4` or teardown/mindframe capture (`data.json` + `sheet*.jpg`):

1. **Load `skills/video-deconstruction/SKILL.md` first** and produce its
   4-section analysis (story bible, retention + 5-layer spec, time-locked
   matrix, dual reproduction prompts) from the inspected frames. The
   quantitative calibration below and that analysis are one deconstruction:
   numbers from `deconstruct.py` go into the profile/spec, and every
   telemetry claim in the analysis must land in an artifact or be marked
   `[UNVERIFIED]`.

2. **Run quantitative calibration immediately:**
   - For `.mp4`: `python3 build/deconstruct.py --mp4 <ref.mp4> --id <id> --scaffold-spec build/specs/<film>.spec.json --film <film>`
   - For `data.json`: `python3 build/deconstruct.py --data mindframe/<id>/data.json --profile profiles/<id>.json --scaffold-spec build/specs/<film>.spec.json --film <film>`
   - Inspect `calibrated_motion`: record `motion_energy`, `min_sec_motion`, `longest_still_s`, `first_3s_motion`, and `verdict_window_motion`.
   - **Never invent a motion floor (`0.30`) or still limit (`3.0s`).** The source video's own measured numbers are your calibration ruler.

3. **Inspect frames across the FULL timeline (start, early, middle, turn, verdict, end card):**
   Extract the **6 Lego Bricks** into `profiles/<id>.json` and `build/specs/<film>.spec.json`:
   - **Brick 1 — Hook (`0.0s .. 3.0s`):** What is already moving at `t = 0.0s`? What text/counter is visible on frame 0? Could a stranger scrolling muted understand the conflict in `< 1.0s`?
   - **Brick 2 — Layout & Camera:** Is it 1-panel (`single`) or 2-panel (`stacked` with seam Y)? Locked-off `0-cut` or cut-driven? What are exact ground Y, lamp positions, and UI safe margins (never put text in bottom 15% of `1920px`, i.e., `y >= 1632`)?
   - **Brick 3 — Visual Metaphor & Cast:** Classic 1-line stick figure (`c.person`, 4–4.5 heads tall) OR dark-stage 3D-shaded faceless capsule mannequin (`c.mannequin`, 5.5 heads tall)?
   - **Brick 4 — Progress Driver (Counter / Meter):** Unit (`DAY`, `TAKES`, `PAIN`), visible from `0.0s`, exact end timestamp (`counter_end_s`), and exact tie to visual transformation.
   - **Brick 5 — Turn & Post-Turn Carrier (`67% .. 96%`):** Where does the payoff/verdict land? **What keeps moving inside EVERY panel after the hero slows down or stops?**
   - **Brick 6 — End Card (`96% .. 100%`):** Does it Gaussian-blur into `"FOLLOW FOR MORE"` / `"تابع للمزيد"` or loop cleanly to frame 0?

4. **Apply the Details Law & Final Image Rule:**
   Before writing code, write concrete non-abstract answers in `details_law`:
   - `environmental_pressure`: physical force, weight, slope, or rising water level
   - `micro_actions`: foot plants, grip pins, flying chips, live pen strokes, head glances
   - `motif`: repeating visual proof (crumbs on floor vs expanding paper wall)
   - `final_image`: exact physical visual destination frame (never an abstract mood word)

---

## 3. Non-Negotiable Physics, Geometry & Anti-Failure Rules (Check Before Coding)

### A. Zero Dead-Air Rule (Every Panel, Every Second)
- **First 3 seconds (`0.0s .. 3.0s`):** Start full drive at `t = 0.0s`. Ground scroll, flying chips, corner morphing, and continuous whiteboard line strokes must all move from frame 0 — never wait until `t = 2s` or `3s` to ramp up.
- **No panel goes static when the other panel works:** In 2-panel stacked comparisons, phase-offset thinking/pauses (`< 0.8s`) and draw whiteboard strokes continuously (`frac = clamp(prog - k)`), never popping diagrams statically every 1.5–2 seconds.
- **Post-counter reaction window (`counter_end_s .. end_card_start_s`, e.g., `20.0s .. 24.0s`):**
  - **NEVER stretch the counter past the story turn just to avoid stillness.** If the story completes at `DAY 100` (`t = 20.0s`), lock `DAY 100` at `20.0s` alongside the final diagram stroke (`counter.end_s == diagram.end_s`).
  - Keep BOTH panels genuinely alive across `20.0s .. 24.0s` with physical continuation + character acting: e.g., freed sphere keeps rolling across the floor while the Doer reacts (`IDEA` bulb), and the Overthinker steps back pointing between his completed plan wall and the unmoved square stone (`?`).

### B. Rolling / Rotating Prop Rules
- **Asymmetric textures mandatory:** Never draw 4-quadrant or 90°-symmetric cracks/facets on a rolling wheel or stone (`90°` turns look stationary!). Always place bold dark strata on one side, bright mineral streak on an adjacent side, off-center cavities, and single-hemisphere fractures while keeping overhead spotlight shading fixed in world space (`studio.py` `morph_stone`).
- **Every 3-second sliding window:** A rolling prop must rotate `>= 45°` in **every** 3.0s sliding window of its rolling phase (not just once early on), and achieve `>= 360°` total rotation.

### C. Anatomical IK & Foot-Ground Truth
- **Anti-kneeling law:** Keep `hip_y <= ground_y - 118px` (for `h = 375`) so `solve_knee_ik` keeps both knees `>= 26px` off the floor during pushing, walking, standing, thinking, and reacting.
- **Arm/hand reach:** Keep `contact_pin` targets within `0.95 * (UPPER + FORE)` (~128px for `h=375`) of the shoulder so hands reach props cleanly with `0.0px` drift.
- **Zero treadmill moonwalking:** Drive stance foot stride, ground crumbs, and push-rolling from one shared `scroll_at(t)` integral. When a character transitions from `walk` to planted `halt`/`react`, smoothly stop `ground_scroll_x` BEFORE or WITH foot planting so static shoes never slide on moving pebbles.
- **Smooth facing flips:** If a character reverses `facing` (`-1` <-> `+1`), cross the feet cleanly under the hip at the midpoint (`stride_spread -> 0 -> open`) so IK knees never pop in a single frame.

### D. Lighting, Layout & Label Cleanliness
- **Dim center overhead lamps under verdict text:** When header verdict typography enters over a center spotlight (`20.0s`), smoothly blend to a dimmed center-lamp stage (`strength <= 0.18`).
- **Clearance:** Keep overflow board sheets strictly below upper lamps (`y >= 1090`), clear of middle seam (`870..1030`), and all labels above bottom 15% (`y < 1632`).
- **Blurred end card log hygiene:** Clear occluded pre-blur `labels.json` entries inside `blur_dim` once `blur_u >= 0.35` so end-card text (`"تابع للمزيد"`) never clashes with pre-blur seam text.

### E. Egyptian Arabic & Voice Packaging Rules
- Read `skills/brand-context.md` and `skills/ar-ai-tells.md` before writing any Arabic text.
- Spoken Egyptian Arabic (`عامية مصرية`), 5th-grade simplicity, digits over spelled numbers (`100`, `2x`), zero AI contrastive crutches (`"مش مجرد ... بل ..."`), zero invented stats.
- For title packaging: batch `6–10` hooks across `3+` archetypes and score `25` titles `(Curiosity + Specificity + Emotion)`, shipping only `7+/9`.

### F. Business marketing plans
- Use `skills/titan-business-growth/SKILL.md` when a business needs a marketing plan: three priced tiers with anchors, objection responses, ranked hooks, per-platform content, 7/30/60/90.
- Generate it with `python3 skills/titan-business-growth/generate.py --brief <brief>.json --slug <slug>`. Every film in the brief gets a `build/plans/<film>.plan.json` from `build/plan.py`, so the gate applies unchanged.
- Frameworks are doctrine, not measurement: no invented market size, competitor price, follower count or revenue projection. Every claim is labelled verified, assumed or hypothesis, and a verified claim carries its URL.

---

## 3G. Attention & Curiosity (mandatory, every film)
Load `skills/attention-and-curiosity/SKILL.md` at packaging/plan stage and
again at gate. Non-negotiables: Frame 0 person/live object in motion, first
text <=0.5s, question stateable by 3s, visible state change in every 5-10s
window on the promised thing, counter/label live from frame 1, answer before
last 10% in the question's vocabulary, stranger test at review. Any No in its
section 6 checklist is a fix or a written waiver.

## 4. Mandatory Pre-Render & Post-Render Self-Check Protocol
Before saying ANY film is finished:
1. `python3 skills/build_rules.py` and `python3 skills/build_manifest.py --check` pass.
2. `python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py` passes (`0` AST/signature/carrier/sync errors).
3. `python3 build/<film>.py` renders cleanly.
4. `python3 build/motion_qa.py out/<film>.mp4 --strip` passes (`0` knee/slip/window-roll/MP4-90°-asymmetry/panel-stall errors), AND you inspect `_motion_strip.jpg` (all 12 frames) + `_contact.jpg` visually.
5. `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` passes 100% of checks.
6. `python3 build/score.py --profile profiles/<id>.json --film out/<film>.mp4 ...` returns `CLEAN`.
---

## 5. The MindFrame playbook: packaging, rotation, cadence, funnel (2026-12-12)

Distilled from a user-pasted case study of MindFrame Animation
(@mindframeanim). Evidence label **(b) creator-reported/observed** -
its subscriber and view numbers are the case study's claims, not
measurements of ours. The compiled lessons live in the skills
(story-and-hook, frame-layout, depth-texture-3d, shorts-playbook,
marketing-and-distribution, character-design, sound-and-music,
virality-and-algorithm, creative-script, edit-and-rhythm,
video-deconstruction); this section is the pipeline order they impose.

**Packaging first, before the plan locks.** Frame 1 must explain the
film in one sentence: black stage, white figures, one-word trait
labels, one shared obstacle, counters ticking from frame 1. Title,
thumbnail/Frame 0 and opening second are one package. If the premise
needs a second sentence, simplify the premise, not the explanation.

**Three-promises check before render** (plan stage, alongside the
details law): emotional promise (the stakes the title signals are
really in the film), topic promise (100% of the runtime inside the
advertised premise), structural promise (the countdown/elimination
bracket the viewer expects is delivered cleanly). A film that breaks
one is re-planned, not rendered.

**Retention shape.** 0-1s immediate delivery, first payoff or dropout
by ~5s (declared in the plan as `first_payoff`, gated), readable
2-3s beats, thoughts of 2-6 words with one word red, chapter markers,
mid-film twist on a music beat drop, closing comment-bait question
with an ambiguous winner (declared as `closing_question`, gated).
Zero narration: body language, counters and single-word tags carry
information; music carries emotion.

**Trait roster.** Motivation, Discipline, Obsession, Anger and kin
are recurring cast with known dynamics, not new characters per film.
Keep silhouette, color and behavior consistent so returning viewers
read the cast in frame 1.

**Format rotation.** Never the exact format back-to-back: rotate arena
and premise, alternate trait races with standalone underdog parables
(40-48s serialized moral dramas). Two title lanes: X vs Y matchups
and tabloid curiosity sentences.

**Cadence and iteration.** Precision over spam: quality cadence
(case study: median ~1 day apart), not a 2-3/day grind. Flops are
test runs (Super Mario Effect): re-run variations of proven winners,
data-first, instead of pivoting away from the engine.

**Funnel, not orphans.** Every film names its next tap: remixed
challenge, sequel (Pt. 2), or the parable the race audience binges
next. Hits pull viewers to the channel tab; the catalogue is the
retention device.

**Gaps we plan around.** A 100%-Shorts catalogue has a monetization
ceiling - the long-form lane is a later, deliberate step. Minimalist
stickman formats are cheap to clone; the moat is deeper narrative
parables plus the channel's balance philosophy, which no clone
carries. Stakes are drawn as physical cost, never as gore decoration:
the blood-drop tabloid signal in the case study is rejected for this
channel - the philosophy touch (virtue between two extremes) is the
stakes marker instead.

---

## 6. The crew and the pipeline

Every role in this studio has one prompt and one skill in `agents/<role>/`, and every role hands off
through a measured gate. Start at `agents/README.md` for the crew, `workflows/studio-pipeline/PIPELINE.md`
for the fourteen stages and the three-a-day cadence, and `workflows/studio-pipeline/GATES.md` for what
each gate measures. The density gate (`build/density_check.py`) exists because three films passed 31/31
on 2026-12-11 while their frames were emptier than the source: a gate that cannot see density will keep
passing films that a viewer can see are thin.


## 7. Legendary ads merger: every film is an ad (2026-12-14)
User order: merge ads-legendary (all 20 sub-skills) into the stickman
system. The compiled skill is skills/legendary-viral-shorts/SKILL.md
and it is MANDATORY at four stages: idea (audience moment, desire
step, competitor log), packaging (hook law, packaging trio, SEO
message match), plan (legendary declarations via build/plan.py flags,
at least one legendary-viral-shorts lesson cited), and gate (five
legendary checks in gate.py plus the 7/7 QC in the skill). Paid-media
mechanics do not transfer to organic Shorts except creative-testing
logic; the skill names that line explicitly. Nothing here lowers an
existing rule: undeclared legendary fields refuse, exactly like
first_payoff / closing_question / frame1.

## 8. Emotional voice storytelling: the voice feels it (2026-12-14)
User order: add a very important skill so the voice interacts
emotionally with the storytelling, describing the character's
emotions while speaking for total listener immersion, first second
to last. The compiled skill is
skills/emotional-voice-storytelling/SKILL.md (best 20 storytellers +
best 20 storytelling books, evidence-labelled) and it is MANDATORY
at script, plan, audio and gate stages: emotion-arc mapping per
beat, character-emotion description while speaking (inner state,
body, breath, pace, pitch, volume, pauses, one emphasis word), a
voice-direction sheet per film, brain-immersion mechanics and a
7/7 QC. Scope vs section 5 zero narration: that is a distribution
lesson for trait-race Shorts, not a voice ban; silent films carry
the same arc through captions, music and foley (carrier column),
VO/dialogue films carry it in the throat. Gate: three plan-declared
checks (voice lane + emotion arc with one peak and real contrast,
voice-direction sheet file, peak emotion matching the arc maximum)
plus a required emotional-voice-storytelling citation. Undeclared
refuses, exactly like first_payoff / legendary. Nothing here lowers
an existing rule.

<!-- virality-analyzer-gates:v1 -->
## Virality Analyzer gates — BEFORE advice + AFTER final test (owner order 2026-12-19)

Every video in this repo passes the measuring instrument twice. Analyzer:
`tools/virality-analyzer/` in this repo (same code as
https://github.com/moaazroushdy/virality-analyzer-pipeline), and
`skills/virality-score-gate/SKILL.md` owns when to run it and how to read it.
Before any upload run `docs/PRE_PUBLISH_CHECKLIST.md` in full; fill
`docs/VIDEO_BRIEF.md` before scripting. This adds measurement; it
never lowers any existing rule/gate in this repo — stricter rule wins.

### BEFORE production (Stage 0 / packaging / script lock — advice loop)
Once title + thumbnail concept + script/plan exist, BEFORE render or
generation spend:
```bash
python3 -m virality analyze --script script.txt --title "<title>" \
  --thumb-text "<=4 words>" --platform shorts --out <package>/before/
```
Apply ranked fixes one lever at a time (bounded hill-climbing: micro
3 candidates/1+1 rounds, standard beam 3, max 2 rounds/stage), re-score
each lever, keep only gains above noise (~3 pts). Target >=75; 60-74 fix
loop; <60 redesign premise/packaging before spending. Record BEFORE score
+ levers changed in the plan/brief.

### AFTER production (final gate before publish — test)
On the final mp4 with real title/thumbnail/transcript:
```bash
python3 -m virality analyze final.mp4 --title "<title>" \
  --thumbnail thumb.png --thumb-text "<hook>" --transcript captions.srt \
  --platform shorts --out <package>/after/
```
Exit code = gate: >=75 publish-eligible; 60-74 fix the ONE named lever,
re-score once (max 3 final-whole rounds); <60 reject/rework; garbled
Arabic veto at any score. Save report.md/json + contact sheet beside the
video package. No publish without an AFTER report or a recorded owner
override. After publishing, log predicted vs real (48h/7d) in
`docs/CALIBRATION_LOG.md`; weights change only above the
500-view sample floor.


<!-- ricksclips-merge:2026-12-20 -->
## RicksClips colour/light lane (owner order 2026-12-20)
`skills/ricksclips-color-and-light/` is mandatory at art/style-bible, start-frame, render and QC stages for warm painted-world films: measured colour targets, lamp/violet-shadow craft, bean-card character, acting/camera numbers, 3 checks + 27-row evidence gate. Coverage: `skills/ricksclips-color-and-light/COVERAGE.md`.
## 9. What-If Story Engine: the reference grammar lane (2026-12-21)
Owner order: replicate the directing of XsGxLAZHxaU exactly-or-better for
any future story. Measured law lives in teardowns/XsGxLAZHxaU.md; the
engine is skills/notanextra-whatif-story-engine/ (story engine, directing/
camera, movement library, locks/palette, production QC + validator +
proof renderer + worked example examples/thoughts-city). Mandatory at
idea (Stage 0 + premise/hook tournaments), script (160wpm second-person,
sentence mean <=7.5, gag 8-10s, plants paid), plan (shot-list JSON,
mean shot 2.6-3.2s, locked camera >=80%, size mix 43/21/36 bands, SFX
ledger), look (palette/character/set locks verbatim, diagonal beams),
render (proof frames + owner start-frame approval first, deterministic
PIL frame(t), -14 LUFS), gate (validate_package.py exit 0, whatif.*
rules, virality BEFORE/AFTER report-only). RicksClips saturation applies
to accent/glow only in this lane; measured lavender palette wins.
Original content always — grammar cloned, assets never.

## Cartoon film system — BY DEFAULT (owner orders 2026-12-21)

Every cartoon/what-if film in this studio runs these skills by default,
no per-film request needed:
- `skills/notanextra-whatif-story-engine/` — story/directing/camera/movement grammar (idea/script/plan/render).
- `skills/full-cartoon-film-rehook-system/` — full-film hook ladder + REHOOKS every 30-45s long-form / 7-10s Shorts in three channels: colour, word (dialogue), event (idea/script/plan/edit).
- `skills/palette-and-costume-casting/` — choosing video colours + clothing per character/story; **VIVID cartoon colour law** (flat fields, chroma p90>=52, L50>=52, saturated violet-indigo shadows) (plan/start-frame gate).
- `skills/character-design/` §8 + `skills/notanextra-whatif-story-engine/references/character-traits-hair.md` — per-character traits, drawing construction, hair catalogue, cast diversity (plan/start-frame gate).
- `skills/story-voice-casting/` — choosing the right voice per character; **NO NARRATOR by default** (owner law): dialogue-driven cartoon, characters speak themselves, narrator only on explicit owner order for that film (script/audio).
- `skills/cartoon-sound-layers/` — L1 dialogue / L2 foley (footsteps etc.) / L3 cartoon SFX (pops, breaking, stamp) / L4 ambience (rain/street/bus) / L5 music only when owner orders; SFX+licence ledger hard gate (audio/edit).
- `skills/professional-montage-editing/` — professional cartoon montage, cut on action/dialogue, pacing vs 2.94s reference mean, EDL with sound layers per cut, sync +/-80ms (edit/QC).
- `skills/character-rigging/` — cutout-puppet rig engine (walk/talk/gesture/viseme/blink, `scripts/rig_engine.py`) BY DEFAULT for every acting character; lane router + 12-15s rig proof before full render, pose plates/moving stills/Ken Burns banned as primary motion (plan/render/QC).
- `skills/hollywood-camera-movement/` — Hollywood camera movement from 100 cinematography sources: framing/lens law, numeric move catalogue (dolly/crane/orbit/whip/handheld/dolly-zoom/parallax), genre recipes epic/romantic/horror/comedy/action/intimate/wonder/sad/triumphant/villain/playful/spiritual/product, fake-3D local parallax first-class (no Flow by default), lane declaration locked vs hollywood, camera block per shot + QC (plan/render/edit). Viral-video-system advisor critique adopted/rejected in skill references.
Gate: palette lock + cast trait/hair sheet + voice profiles/separation +
rehook audit + sound ledger are checked before render/publish; narrator
track present without logged owner override = FAIL.
