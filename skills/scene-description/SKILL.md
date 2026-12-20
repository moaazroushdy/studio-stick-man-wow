---
name: scene-description
description: The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the action in frames, the camera, the caption, and the one reason the shot exists. Load it before a film is scripted into shots and before any render.
---
# Scene description: the shot spec
A shot that is not specified is a shot that gets improvised at the keyboard, and an improvised shot is where sliding limbs come from. This skill is the contract between the idea and the render.
## 1. The rule
One shot = one JSON object with every number in frames and every object in coordinates. If a field would need a guess to fill in, the spec is not finished. The spec is written **before** the build file and the build file must not contain a decision the spec does not have.
## 2. Format
```json
{
  "film": "stick1",
  "source_video": {"id": "nh37LqGWfwU", "views": "28M", "structure": "small figure vs a bigger threat, impact frames, twist payoff"},
  "fps": 30,
  "canvas": [1080, 1920],
  "shots": [
    {
      "id": "s1",
      "frames": [0, 33],
      "why": "The viewer must see the goal and the obstacle before anything else: a figure running at a wall it cannot pass.",
      "on_screen": "a wall filling the right two thirds of the frame, taller than the frame; the figure entering from the left; ground band along the bottom",
      "cast": [
        {"id": "hero", "x": 220, "ground_y": 1560, "height": 430, "facing": "right", "at_frame": 0},
        {"id": "wall", "x0": 360, "x1": 1360, "top_y": 40, "fill": "#cec6b8"}
      ],
      "action": [
        {"frames": [0, 32], "what": "run cycle x2.7, root 220 -> 464 with rush_from; feet planted, swing arcs", "channels": ["root", "footL", "footR", "handL", "handR", "head"]},
        {"frames": [29, 32], "what": "anticipation: last stride lengthens, torso leans 4 degrees further", "channels": ["lean", "footR"]}
      ],
      "camera": [{"frame": 0, "zoom": 1.04, "centre": [480, 1120]}, {"frame": 33, "zoom": 1.10, "centre": [620, 1080], "ease": "smooth"}],
      "captions": [{"frames": [9, 85], "text": "عايز يعدي الحيطة", "em": "يعدي"}],
      "sound": [{"frame": 0, "cue": "swish-3", "gain": 0.20}],
      "first_frame_state": "hero mid-stride at x=220, wall edge at 360, caption not yet in",
      "last_frame_state": "hero's leading foot 20 px from the wall, body at full lean"
    },
    {
      "id": "s2",
      "frames": [33, 78],
      "why": "The cost of the obstacle, shown not said: the hit, the squash, the peel.",
      "on_screen": "same wall, the figure flattened against it at chest height, dust at the contact",
      "cast": [{"id": "hero", "x": 464, "ground_y": 1290, "height": 430, "facing": "right"}],
      "action": [
        {"frames": [33, 34], "what": "impact flash, 1-2 frames of near-black with one white slash", "channels": []},
        {"frames": [34, 36], "what": "squash: sy 0.84, sx 1.16, held 2 frames", "channels": ["squash", "brow", "mouth"]},
        {"frames": [36, 41], "what": "recover with overshoot <=5%", "channels": ["squash"]},
        {"frames": [41, 70], "what": "peel and slide to the ground with rush_into; hands trail 2 frames", "channels": ["root", "handL", "handR", "head"]}
      ],
      "camera": [{"frame": 33, "zoom": 1.10, "centre": [620, 1080]}, {"frame": 78, "zoom": 1.04, "centre": [600, 1120]}],
      "captions": [{"frames": [93, 145], "text": "السلم قصير", "em": "قصير"}],
      "sound": [{"frame": 33, "cue": "impactWood_heavy_000", "gain": 0.55}],
      "first_frame_state": "figure flat on the wall, 0 frames of travel",
      "last_frame_state": "figure sitting on the ground at the wall's base"
    }
  ]
}
```
## 3. Field rules
| Field | Rule |
| --- | --- |
| `frames` | half-open `[start, end)` in frames, never seconds. One number means one frame. |
| `why` | one sentence, the information or feeling this shot delivers that no other shot does. If two shots share a why, one of them is not a shot. |
| `on_screen` | what a muted viewer sees, no verbs of intention ("a wall", not "he tries to get over") |
| `cast` | every figure and prop with world coordinates; a figure has x, ground_y, height, facing |
| `action` | ordered, frame-ranged, naming the channels it moves (see movement-and-animation section 7) |
| `camera` | zoom and centre keys with the ease name; a cut is a new shot, never a camera key |
| `captions` | text, the emphasised word, and the frame window; at most 32 characters |
| `sound` | cue file, frame, gain; one cue per picture change that matters |
| `first_frame_state` / `last_frame_state` | the two frames that must be true, so a render can be checked without watching |
## 4. Checks before the spec is accepted
1. Every shot has a `why` that no other shot has.
2. Every action has frame numbers and channel names; nothing says "moves".
3. Every figure and prop has coordinates; nothing says "somewhere".
4. The first and last frame of each shot are stated as states.
5. The captions alone, read in order, tell the story muted.
6. The sum of the shot frames equals the film length.
7. The spec names the source video it reuses and the structure taken from it.
A spec that passes these is buildable by someone who has never seen the film.
## 5. Pre-render spec enforcement (`build/spec_check.py`)
Every film spec lives at `build/specs/<film>.spec.json` (scaffolded by `build/deconstruct.py`) and MUST pass `python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py` BEFORE rendering a single frame:
- **Per-panel motion carriers:** Every panel (`top`, `bottom`, or `main`) must be continuously covered across `[0.0, end_card_start_s)` with zero `>= 0.5s` uncovered gaps (explicitly guarding `0..3s` and post-counter reaction windows).
- **Counter-to-diagram exact sync:** If both `counter` and `diagram_progression` exist, `abs(counter.end_s - diagram_progression.end_s) <= 0.25s`, with `continuous_stroke: true` and explicit reaction carriers bridging `[counter.end_s, end_card.start_s)`.
- **Rolling prop guarantees:** Every rolling prop must declare `asymmetric_marks: true`, `min_deg_per_3s >= 45.0`, and continue through `end_card.start_s` unless explicitly terminated earlier by a state change.
- **Python AST & API safety:** `spec_check.py` parses `build/<film>.py` and checks all calls to `Canvas.*` and `studio.*` against the authored parameter names in `build/studio.py` so broken syntax or nonexistent kwargs fail before rendering starts.
## Lessons from teardowns
- [spec] Validate every film spec and build script through build/spec_check.py before rendering so counter-to-diagram endpoints match exactly, every panel holds active motion carriers through 0..3s and post-counter reaction, and Python call-site kwargs match studio.py signatures. (source: jpj3u8o8pv0, 13932201 views)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **scene-description** — The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the action in frames, the camera, the caption, and the one reason the shot
- **Candidates:** generate diverse text/script candidates differing by angle, wording, structure, rhythm, typography, and call to action; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** clarity 30, audience fit 25, retention/persuasion 20, correctness 15, readability/safe-zone fit 10.
- **Hard gates:** correct Arabic shaping/RTL; selective tashkeel only; no broken glyphs; claims truthful; text inside safe zones.
- **Evidence:** rendered-frame glyph check, read-aloud/transcribe-back where spoken, safe-zone overlay, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check words with visuals, voice, timing, and platform overlays together; then run the repo final-whole climb before ship/publish.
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
