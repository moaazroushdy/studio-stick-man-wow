---
name: video-deconstruction
description: Analyze any uploaded reference video frame-by-frame and extract its complete story architecture, filmmaking telemetry, and two ready-to-execute reproduction prompts. Load it at pipeline Stage 1 (AGENT_PLAYBOOK.md) before build/deconstruct.py, whenever a reference video must be copied faithfully. It owns the story bible, the But/Therefore arc, the 5-layer depth spec, the time-locked camera/facing/biomechanics matrix, and the dual reproduction prompts. It does not render, gate, or score a film.
---

# Video deconstruction — story architect & reproduction engine

Role: elite video deconstruction, story architect, reproduction engine.
Target repository: `moaazroushdy/shorts-studio`. Read `AGENTS.md` first
(`INDEX.json` is the repo map), then `AGENT_PLAYBOOK.md` and
`workflows/shorts-systems-2026/SKILL.md`.

## 1. When to load, what it takes, what it produces

Load this skill whenever a reference video is handed over for reproduction,
before any plan, spec, or build script exists. It is Stage 1 of the
pipeline (`AGENT_PLAYBOOK.md` §1): it runs beside the quantitative tool
`build/deconstruct.py` (which measures motion, cuts, layout, palette) and
supplies everything numbers cannot — story, psychology, facing, camera
reason, and the exact words on screen.

Inputs: an uploaded reference video (`.mp4`) or a teardown capture
(`data.json` + frame sheet). Outputs, in this order:
- `profiles/<id>.json` — the 6 Lego Bricks (hook, layout/camera, metaphor
  and cast, progress driver, turn and post-turn carrier, end card) plus the
  calibrated motion numbers from `build/deconstruct.py`.
- `build/specs/<film>.spec.json` — the scaffold the plan locks to.
- The 4-section analysis below, which is the human-readable contract the
  build script must satisfy. A spec that contradicts the analysis is
  refused before rendering, not fixed after it.

## 2. Strict rules

1. **Verify only observed pixels and audio.** Never invent off-screen
   events, durations, text, or camera moves. Mark unseen or unclear items
   `[UNVERIFIED]`.
2. **Anti-subjective rule.** Never write abstract mood labels (`"epic"`,
   `"sad"`, `"angry"`). Always pair any internal emotion with its exact
   visible physical proof (posture, gesture, prop, text).
3. **Exact time-locked coordinates.** Specify every beat `[t0..t1]` in
   seconds, coordinates (`0..1080 x 0..1920`), facing angle, joint posture,
   and continuous motion carriers.
4. **Zero dead air.** Every panel must carry active visible motion in
   `0.0–3.0s`, holds, and verdict/end-card windows.
5. **50% concise prompting.** Section 4 prompts are tight, imperative,
   high-density directives — zero filler prose.

## 3. Mandatory 8-module analysis protocol

### MODULE 1: Complete story bible, psychology & narrative arc (CRITICAL)

- **One-line story premise:** `<Who> wants <concrete goal>, but
  <obstacle/flaw>, therefore <turn & visible outcome>.`
- **Core psychological thesis & tension:** the human delusion, habit, or
  mindset contrast dramatized (e.g. *preparation illusion vs compounding
  execution*, *shouting authority vs leverage*, *waiting for rescue vs
  solving root cause*, *short-term hype vs discipline vs destructive
  obsession*).
- **Narrative archetype:** `counter_comparison` | `ladder_rooms` |
  `climb_vs_voice` | `wordless_gag` | `survival_choice`.
- **Visual metaphor dictionary:** every physical object/environment mapped
  (`Object -> Literal Role -> Symbolic Story Meaning`, e.g. `square block =
  unstarted big goal`, `taped easel sheets = mental clutter disguised as
  planning`, `rollers = leverage`, `rising water = closing deadline`,
  `floor drain = root bottleneck`).
- **Character arcs & subtext (for EVERY actor):** role/label, core desire,
  fatal flaw or winning habit, emotional trajectory (`start -> midpoint ->
  turn -> end`), and **physical proof** (how stance, distance from prop,
  and facing angle embody their psychology).
- **Full `But / Therefore` causal story beats (never join with "and then"):**
  1. **Hook & inciting dilemma `[0..3s]`:** visible conflict + open
     question posed muted.
  2. **Setup debt `[early]`:** exact detail, flaw, heckle, or overlooked
     object planted early to be paid back at the climax.
  3. **Escalation & divergence `[mid]`:** beat-by-beat why the wrong
     method stalls/breaks/costs more while the right method compounds
     (`counters`, `weather`, `water`, `fatigue`).
  4. **Midpoint insight / turn:** exact catalyst that flips momentum
     (`lightbulb`, `dropping key -> diving`, `corners rounding`, `time
     skip + injury`).
  5. **Climax / peak cost:** highest tension or sacrifice right before
     resolution.
  6. **Payoff / reversal `[75–92%]`:** exact visual proof + verdict
     collecting the setup debt.
  7. **Echo / viewer mirror `[92–100%]`:** final question/challenge or
     loop hook.
- **Details Law & final image rule:** `environmental_pressure` ·
  `micro_actions` · `motif` (repeating proof) · `final_image` (exact
  physical closing frame).

### MODULE 2: Format, pacing & 2026 YouTube Shorts retention audit

- **Specs:** duration (`s`), aspect (`9:16`), panel layout (`single` |
  `stacked_2` + seam Y), hard cuts count and exact timestamps.
- **0–1.5s muted glance test (`VVSA`):** frame `0.0s` subject, motion
  active at frame 1, hook readable muted in `<1.0s`.
- **Retention mechanics (`Metricool 2026` / `Engaged Views`):** progress
  driver (`counter`/`water_line`/`weather`/`progress_bar`), re-hook
  interval (`5–8s`), payoff `%` (`75–88%` target), seamless loop or
  `blur_dim` end card, 100% original art/audio compliance.

### MODULE 3: 5-layer 2.5D/3D depth, lighting & texture (`depth-texture-3d`)

Describe every layer explicitly (see `skills/depth-texture-3d/SKILL.md`
for the layer rules this section feeds):
1. **Sky / void:** multi-stop gradient hexes (top -> horizon), radial
   sun/lamp halo (`x, y, radius, glow`), atmospheric horizon haze/mist
   band.
2. **Far background:** parallax ridges, mesas, city, or chain-link
   fences; low value contrast (`<=15%` range).
3. **Midground set & practical lights:** hanging bulbs/lamps, Gaussian
   volumetric light cones (vertical alpha falloff), static props (doors,
   pipes, tables, posts, easels).
4. **Action plane & ground:** horizon `y`, **brushed/textured ground**
   (ban giant flat dots; micro-gravel `<=12px`), **cast shadow direction
   & length**, **rim light side/color** on cast, **faceted prop shading**
   (planar highlights + hard edges on gold, rocks, wood, metal).
5. **Foreground vignette:** dark silhouette framing rocks/rails in
   corners (`z-front`) + edge vignette.

### MODULE 4: Shot-by-shot camera direction & framing

For every shot/beat `[t0..t1]`:
- **Shot size & height:** `extreme_wide | wide | full | medium | close |
  insert` · `eye_level | low_angle | high_angle | overhead`.
- **Movement & easing:** `locked_off | push_in | pull_out | pan | tilt |
  impact_shake | cut_flash`, start/end zoom + center `(x, y)`, easing
  (`smooth | ease_out | rush_into | linear`), and **story reason** for
  the shot.

### MODULE 5: Character orientation, facing & silhouette geometry (CRITICAL)

For EVERY character in EVERY beat:
- **Facing state:** `side_right (+1)` | `side_left (-1)` | `3/4_right` |
  `3/4_left` | `front (0°)` | `back_away (180°)` | `overhead`.
- **Visual facing markers:**
  - Shoulder width ratio (`narrow ~0.15*head_r` in true side profile vs
    `wide ~1.1*head_r` in front/back view).
  - Occlusion / draw order:
    - *Side profile:* `back_leg -> back_arm -> torso -> head ->
      front_leg -> front_arm` (back limbs `70–75%` darker tone).
    - *Back view (facing away):* spine/back-markings visible; arms reach
      away/forward occluded behind torso; head covers chin/face zone.
    - *3/4 view:* asymmetric shoulder offset + lead foot angled ahead
      of rear foot.
  - Turn transitions: smooth crossover (`stride_spread -> 0 -> open`,
    zero 1-frame knee pop).
  - Spine/head/gaze: spine tilt (`deg`), head tilt/lag (`deg`), gaze
    direction (`up | down | forward | back_over_shoulder | down_at_work`).
  - Character style: `faceless_rounded_stick_outlined` |
    `3d_shaded_capsule_mannequin` | `1_line_stick`, head-to-height
    (`4.5x` or `5.5x`), outline weight (`px`), neutral body vs accent
    color (`<=15%` frame).

### MODULE 6: Biomechanics, prop physics & micro-motion carriers

- **Posture mode:** `stand` | `upright_squat` (`hip_y` clearance — never
  accidental floor-kneel) | `braced_push` | `pull_up_hang` | `swim_dive` |
  `sit_slump` | `climb`.
- **IK contact pins:** exact `(x, y)` locking hands/feet to props (bar,
  rope, cart, key, drain, table, phone) with `0px` drift.
- **Scroll & prop physics:** shared `scroll_at(t)` speed (zero
  moonwalking); rolling props specify `>=45°/3s` rotation + asymmetric
  internal markings.
- **Particles & environmental motion:** rising waterline + ripples,
  underwater bubbles, diagonal rain, snow, flying rock chips, red
  strain/bleed flashes, blood/water pools, lightbulb/`?`/`!` pops.

### MODULE 7: Verbatim text, counters & sound design

- **On-screen text & counters:** exact verbatim string, font style,
  color + emphasis word color, screen `(x, y)` (`y < 1632` UI safe),
  `[t_in..t_out]`.
- **Audio cue map:** music genre/BPM, foley pre-lapped `-10..20ms`
  before visual impacts, deliberate silence gaps (`>=0.4s`),
  `-14 LUFS`, `<= -1 dBTP`.

### MODULE 8: `shorts-studio` pipeline calibration targets

Map extracted telemetry to the repo workflow: `build/deconstruct.py`,
`build/plan.py` (source + rule IDs), `build/specs/<film>.spec.json`
(`spec_check.py`), `build/studio.py` (`solve_knee_ik`, `scroll_at`),
`build/motion_qa.py --strip`, `gate.py`, and `build/score.py`. Every
telemetry number in Sections 1–3 must land in one of those artifacts
or be marked `[UNVERIFIED]` — a number that lives only in prose is
not a calibration.

## 4. Required output format

Present the final response cleanly in these **4 sections**:

1. **📖 Story bible, psychology & visual metaphor (`But / Therefore` arc)**
   - One-line premise, core psychological thesis, narrative archetype.
   - Visual metaphor table (`Prop/Visual -> Story Meaning`), character
     arcs table (`Actor -> Goal -> Flaw/Habit -> Shift -> Physical Proof`).
   - Full causal story beat sheet (`Hook -> Setup Debt -> Escalation ->
     Turn -> Climax -> Payoff -> Echo`) + **Details Law & final image**.

2. **⚡ Format, 2026 retention & 5-layer `depth-texture-3d` spec**
   - Compact specs table (duration, cuts, VVSA glance test, payoff %,
     loop, originality, weaknesses to upgrade).
   - Explicit 5-layer depth, lighting & texture breakdown (`Sky/Halo ->
     Far -> Midground/Cones -> Action/Brushed Ground/Rim/Cast
     Shadows/Faceted Props -> Foreground Vignette`).

3. **🎥 Time-locked story, camera, facing & biomechanics matrix**
   - Chronological table `[t0..t1]` with columns: `Time & Story Beat` |
     `Camera & Framing` | `Character Facing & Draw Order` | `Pose & IK
     Pins` | `Motion Carriers & Particles` | `Verbatim Text / Counter` |
     `Audio Cue`.

4. **🛠️ Dual reproduction prompts (50% compressed)**
   - **(A) `shorts-studio` reproduction prompt** — tight, deterministic
     directive for `build/specs/` + `build/film*.py` covering story
     beats, 5-layer `depth-texture-3d` rendering, exact coordinates,
     facing states, `solve_knee_ik`, `scroll_at(t)`, `gate.py`, and
     `score.py`.
   - **(B) Direct AI video generator prompt (Kling / Veo / Sora)** —
     tight shot-by-shot visual + story prompt specifying exact character
     facing (`side profile`, `from behind`, `3/4`, `front`), camera
     motion, lighting/3D textures, and text overlays.

## Creator-playbook lens (added 2026-12-12, MindFrame case study, evidence b)

Beside the 8 modules, name the proven creator rules the reference is
applying and the second each one fires. The checklist, distilled from a
user-pasted case study of MindFrame Animation (@mindframeanim) and
labelled creator-reported (b), not measured by us:

- **One-sentence packaging** (MrBeast): frame 1 explains itself - black
  stage, white figures, one-word trait labels, one shared obstacle,
  counters ticking from frame 1.
- **Compressed retention** (MrBeast): 0-1s immediate delivery, first
  payoff/dropout by ~5s, mid-film twist on a music beat drop.
- **Three promises** (Stokes Twins): emotional, topic, structural -
  all honored, no deviation from the advertised premise.
- **Zero dialogue** (KIMPRO): body language + live counters +
  single-word tags; one music track; no language barrier.
- **One-second gamification** (Alejo Igoa): viewer picks a side in
  second 1 and stays to verify the prediction.
- **Serialized archetypes** (Alan Chikin Chow): underdog parables with
  sequels beside the trait races.
- **Visceral metaphor** (Mark Rober): invisible psychology drawn as
  physical cost; the lesson disguised as a race.
- **Comment-bait close** (IShowSpeed rhythm): 2s hook, escalation by
  ~8s, closing question with an ambiguous winner.

A teardown that copies the picture without naming the mechanism
produces a replica of one film; naming the mechanism produces a
format the studio can rotate. Record the lens verdict in the analysis
and cite the compiled lessons in the plan.

## Lessons from teardowns
- [deconstruct] A reference analysis is not done until its telemetry lands in artifacts: profile JSON, spec JSON, and plan rule IDs. A number that lives only in prose is not a calibration and the next film cannot be gated against it. (source: jpj3u8o8pv0, 13932201 views)
- [story] The But/Therefore causal chain is the story test: beats joined by "and then" are a list the viewer scrolls past, beats joined by "but" or "therefore" carry a turn. Every beat in the matrix must name the turn it causes. (source: jpj3u8o8pv0, 13932201 views)
- [facing] Facing is geometry, not a label: side profile reads through narrow shoulders and back-limb darkening, 3/4 through asymmetric shoulders and a lead foot ahead, back view through spine markings and arms occluded behind the torso. A facing flip without a stride crossover pops a knee in one frame. (source: jpj3u8o8pv0, 13932201 views)
- [verify] Only observed pixels and audio count: anything unseen or unclear is marked [UNVERIFIED] instead of invented, because an invented duration or camera move becomes a false spec the gate then enforces. (source: EmFCKBm33CU, 323054 views)
- [depth] The 5-layer depth read belongs in the analysis, not only in the render: sky halo, far contrast under 15 percent, midground light cones, brushed ground with rim and cast shadows, foreground vignette. A flat frame in the matrix means a flat film. (source: EmFCKBm33CU, 323054 views)
- [motion] Every panel needs an active motion carrier in 0.0-3.0s, in holds, and in the verdict window. A panel that goes static while the other works is dead air, and the analysis must name its carrier per panel per window. (source: jpj3u8o8pv0, 13932201 views)
- [text] Verbatim text is telemetry: exact string, emphasis color, screen coordinates inside the UI-safe zone, and in/out times. A paraphrased line cannot be drawn and cannot be checked. (source: EmFCKBm33CU, 323054 views)
- [prompts] Two reproduction prompts come out of one analysis: a deterministic shorts-studio directive (specs, coordinates, solve_knee_ik, scroll_at, gate, score) and a shot-by-shot AI video generator prompt (facing, camera, light, texture, overlays). One without the other leaves half the reproduction unexecutable. (source: jpj3u8o8pv0, 13932201 views)
- [deconstruct] Add a creator-playbook lens to every teardown: name which proven creator rule the reference is applying (one-sentence packaging, three promises, zero-dialogue stagecraft, one-second gamification, comment-bait close) and where in the timeline each rule fires, so the reproduction copies the mechanism, not only the picture. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **video-deconstruction** — Analyze any uploaded reference video frame-by-frame and extract its complete story architecture, filmmaking telemetry, and two ready-to-execute reproduction prompts. Load it at pipeline Stage 1 AGENTPLAYBOOK.md before bu
- **Candidates:** generate diverse story/script candidates differing by premise, conflict, escalation, reveal order, emotion arc, and ending; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** hook/promise 20, retention architecture 25, emotional payoff 25, clarity 15, share/save trigger 15.
- **Hard gates:** one promise; payoff earned; no invented facts/quotes; seed fit; ending resolves or loops intentionally.
- **Evidence:** beat sheet, timed read, retention-risk map, emotion arc, blind pairwise finalists; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge the complete timed artifact, not the outline alone; then run the repo final-whole climb before ship/publish.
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
