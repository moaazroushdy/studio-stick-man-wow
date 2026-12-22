# AGENTS.md

`INDEX.json` is the source of truth for this repository's map. `INDEX.md` and `INDEX.ar.md` are generated from it by `python3 docs/build_index.py`; never hand-edit them.

This repo builds short vertical films (1080x1920, 15-60 s) and refuses to ship one that does not measure up to a source video that already worked. Read this file top to bottom before touching anything.

## 1. What a film is

One idea, one line, one source. A film is built from a measured reference video: the shape is reused, the content is ours. An invented premise, or a source the library has never measured, is refused by `build/plan.py`.

## 2. The flow, in order. Do not reorder it.

| # | stage | command | passes when |
|---|---|---|---|
| 1 | measure the source | `python3 build/deconstruct.py --mp4 <ref>.mp4 --id <id> --scaffold-spec build/specs/<film>.spec.json --film <film>` | `profiles/<id>.json` exists with `views`, `views_measured`, `length_s` |
| 2 | plan | `python3 build/plan.py --film <film> --idea "..." --hook "..." --source-video <id> --source-views <n> --source-structure "..." --cite <skill>/L<n>,...` | `build/plans/<film>.plan.json` names a measured source and the rule ids it used |
| 3 | author the spec | write `build/specs/<film>.spec.json` (see `skills/scene-description/SKILL.md`) | every shot has every number; nothing left to improvise |
| 3.5 | **start frame approval (owner gate)** | generate 3-5 start-frame candidates, show winner + alternative to the owner | owner approves; change-requested = regenerate, no generation/render before approval (`skills/pixar-grade-motion-craft/SKILL.md` §1) |
| 4 | check the spec | `python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py` | 0 errors |
| 5 | render | `python3 build/<film>.py --lang ar` | `out/<film>_ar.mp4` exists |
| 6 | audit motion | `python3 build/motion_qa.py out/<film>.mp4 --strip` | 0 knee/slip/roll/asymmetry/stall errors, and you looked at the strip |
| 7 | gate | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` | exit 0, not `REFUSED` |
| 8 | score | `python3 build/score.py --profile profiles/<id>.json --film out/<film>.mp4 --captions <n> --payoff <s> --end-card-text "..."` | the scorecard, read out loud |
| 9 | density | `python3 build/density_check.py` | edge density and palette at or above the source baseline; bright-run reported |
| 10 | package | `skills/marketing-and-distribution/SKILL.md` | title, thumbnail frame, description, tags, each citing a teardown |

A check that cannot run is not a pass. If a gate has no baseline or no input, it returns a refusal that says what it could not measure.

## 3. Mandatory defaults

These are inherited, not decided per film. They live in the kit and the rules, not in prose:

- The figure is one filled silhouette: `cmplib.solid_figure()`. `BULK = 1.35` in `stick()`. A contact shadow under the feet. Tapered limbs, one outline around the mass, arms keeping their own edge. A thicker capsule is still a capsule: do not raise BULK to make a body read.
- The set is three planes, not one wall: back, mid, ground, each able to hold or move alone.
- Type is one family, two weights (Noto Sans Arabic). Floors live in `skills/gate_rules.src.json`.
- The bright-run measure is the figure measure. `char_scale` is not: it latches onto HUD type. Do not quote `char_scale` as evidence about a figure.

Thresholds are not copied here, because a copy drifts. The authority is `skills/gate_rules.src.json`, compiled into `skills/rules.json`; `gate.py` and `build/plan.py` read only the compiled file and refuse to run when a rule they need is missing. Read the value there, not from a doc.

## 4. Who owns what

| stage | owner file |
|---|---|
| measure the source | `skills/video-deconstruction/SKILL.md`, `build/deconstruct.py` |
| the bar | `skills/studio-standard/SKILL.md` |
| idea, hook, beats, captions | `skills/story-and-hook/SKILL.md` |
| where the premise comes from | `skills/creative-script/SKILL.md` |
| the subject, and the phrase the title leads with | `skills/search-demand/SKILL.md` |
| the shot spec | `skills/scene-description/SKILL.md` |
| the frame table (one frame per sentence) | `skills/sentence-to-image/SKILL.md`, `build/frames/<film>/frames.json` |
| the frame, the cast, the set, the camera, the light | `skills/drawing-and-colour`, `character-design`, `production-design`, `cinematography`, `lighting`, `colour-and-grade` |
| motion | `skills/movement-and-animation/SKILL.md` |
| the code path | `skills/render-pipeline/SKILL.md`, `build/studio.py`, `build/cmplib.py` |
| the cut and the sound | `skills/edit-and-rhythm`, `skills/sound-and-music`, `skills/voice-and-captions-sync`, `skills/audio-synthesis-foley`, `skills/emotional-voice-storytelling` |
| the verdict | `skills/qa-gate/SKILL.md`, `gate.py`, `build/density_check.py`, `build/score.py` |
| the score | `skills/virality-score-gate/SKILL.md`, `tools/virality-analyzer/` |
| the packaging | `skills/marketing-and-distribution/SKILL.md` |
| the thumbnail, cover and Frame 0 poster | `skills/viral-thumbnail-design/SKILL.md` |
| the crew | `agents/README.md`, `workflows/studio-pipeline/PIPELINE.md`, `workflows/studio-pipeline/GATES.md` |

One artifact, one owner. Two writers on one file is the most expensive mistake in this repo.

## 5. What a change must not break

- **Never lower a rule to let a film through.** If a rule is wrong for a lane, change the rule, write down why in `skills/CHANGELOG.md`, and let it show in the library digest.
- **After any change inside `skills/`:** `python3 skills/build_rules.py` then `python3 skills/build_manifest.py`. CI runs `build_manifest.py --check` and fails on a stale manifest.
- **After anything that changes a count:** `python3 build/make_stats.py` (it writes `site/stats.json` and the README block; `--check` fails CI on drift).
- **After adding, renaming or removing a skill, workflow, script or doc:** update `INDEX.json`, then `python3 docs/build_index.py`.
- **A green run does not prove the generators were run.** On a push to `main`, ci runs `build/regen.py` before the manifest check and commits the generated files itself when they are stale, so a push that forgot them still ends green - the evidence is the warning annotation on that run and the `regen:` commit naming the commit it repaired.
- **Never edit generated files by hand:** `skills/rules.json`, `skills/MANIFEST.md`, `INDEX.md`, `INDEX.ar.md`, the README stats block, `site/stats.json`.
- **Nothing publishes.** No upload, no post, no message to a client without the owner's word.
- **No number without a measurement**, and no claim of "matches" before the measurement exists.
- **Before every push, whatever you changed:** `python3 build/stats_guard.py --base origin/main --head HEAD`.
  It is not a `skills/` check and it is not filed under any folder, which is how it gets missed: it
  refuses any commit that moves `site/stats.json` while nothing it is generated from moved, and it runs
  on every push in CI as "The generated numbers may only move with their inputs". Its inputs are
  `skills/`, `build/make_stats.py` and `build/gates/`, so a commit that records a verdict moves the
  verdict into `build/gates/` and passes honestly.
- **Before every push, on the tree CI will see:** `bash build/check_tracked_tree.sh`. It writes the
  index into a temp dir and runs the index, manifest and stats checks there, with no untracked and no
  ignored file on the disk. On 22 Dec 2026 `build_index.py --check` passed on the working tree and
  failed in ci on the same commit, because the file it named was gitignored but still on the disk here.

## 6. When something fails
Read the refusal, not the summary. `gate.py` names the check and the file it failed against. `build/motion_qa.py` names the joint. `build/density_check.py` names the axis. The gap between our films and their sources is measured in `skills/art-direction/GAP-STUDY.md`; the current guarantee is the top entry of `skills/CHANGELOG.md`.

## 7. When there is no source video: the written-spec exemption

A film built to the owner's written spec instead of a measured video has no profile, and the gate
does not invent one: a profile is a measurement of a video, and there is no video. `gate.py
--exemption <doc>` (or `<mp4>.exemption.json` beside the film) takes a named exemption document
that stands in for the missing profile, and the document has to earn it:

- `name`, `reason` (a sentence, not a label), and `derived_from`: `kind: written_spec`, the spec's
  path and its sha256. A spec edited after the exemption was written voids the exemption, and the
  gate says so instead of carrying on.
- `exempts`: one entry per check, each with `why`, `would_need` and `substitute`. A check may only
  be covered if it is asked of a source profile (`EXEMPTIBLE` in `gate.py`). Anything measurable off
  the encoded file - loudness, clipping, letterbox, freezes, contrast, the UI band, label overlaps,
  the rig audit, the spec contract - cannot be exempted, by construction.
- Every covered check is **replaced, not removed**: runtime against the spec's `duration_s`, the
  panels counted off the encoded frame, every `state_changes` entry looked for in the pixels, the
  header read from the draw log, the payoff read as a luma jump in its own panel. Those print
  `EXEMPT-PASS`.
- The verdict is `EXEMPTED (spec-derived, not a source-parity pass)` and the exit code is 3. Exit 0
  keeps one meaning: measured against a source and passed.
- A stale exemption - one naming a check the run did not produce - is a refusal.

The record of a run sits in the gate's JSON under `exemption`: the document, its name, the spec and
its sha256, what it replaced and what replaced it. First user: `build/tunnels1.py`, with
`build/exemptions/tunnels1.exemption.json` over `build/specs/tunnels1.spec.json`.

## 8. One known limit of the four-panel lane, with its number

`gate.safe_bottom_pct` is 15% and story-and-hook/L27 asks for panel labels clear of the UI bottom
15%, so in a frame cut into four equal bands the lowest bright subject has to sit above y=1632. In
`build/tunnels1.py` that puts the figures at 190 px inside a 408 px band, standing on a floor line
300 px down their panel, with the bottom 192 px of the frame a dark foreground floor. Bigger figures
in that layout need either five bands or content under the platform UI, and that is the owner's
call, not the studio's. Do not raise the figures by lowering the band rule.

## 9. Where the rest is

`INDEX.json` is the full list: every entry with what it does, its inputs, its outputs, when to use it and when not, and which one wins where two overlap. `INDEX.md` is the same map for a person, in English; `INDEX.ar.md` in Arabic. `AGENT_PLAYBOOK.md` is the engineering memory behind the rules.

## Closa Animation-Only (standing rule, added 2026-12-17)
Skill: `skills/closa-animation-only/SKILL.md` — user order: ALL Closa Studio videos are animation. Character animation in every shot, motion reset ~2s, no static slides/talking-head-only/text-card-only, style lock per series, animation QC gate (muted-readable story, longest still <=3s, no style drift). Pipeline: idea/script (seeable animated beats) -> plan/look (style+cast locks) -> render (animated lanes only) -> QC/gate (`closa.animation_required`, `closa.max_still_s`, `closa.motion_reset_s` in `skills/gate_rules.src.json`) -> publish. Never lowers existing rules.

## Fine-Arts Character Drawing wiring (2026-12-17)
Skill: `skills/fine-arts-character-drawing/SKILL.md` — user conditional order ("ولو طلعت حلوة حطها فى البايبلاين بتاع كل الفيديو ريبوز واعمل كومييت"), condition MET: v3 character art passed the beauty rubric (Sami avg ~8.8, Leila ~8.9; appeal/anatomy/silhouette/expression/color/consistency all ≥8). **Character-art QC gate — mandatory whenever a film/explainer has drawn or generated characters, before render/publish:** the character sheet is scored on the beauty rubric (appeal / anatomy / silhouette / expression / color / consistency), **avg ≥8 and no axis <7**, else regenerate/rework — no publish below the bar. **Kindergarten Figure ban:** crude code-drawn figures are banned as final art; generated/painted art at the beauty bar is mandatory (code may composite, rig and animate approved art, never originate final character drawing below the bar). Never lowers existing rules.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
candidate tournaments at every meaningful stage and again on the final whole:
diverse candidates → frozen objective + hard gates → cheap screening → diverse
beam/Pareto → one-lever refinement → keep only measured improvement above noise →
ledger → final-whole climb. Micro budget = 3 candidates/beam 2/1+1 rounds.
Standard = 5–8 screened to beam 3, max 2 refinement rounds/stage + max 3 final
rounds. Deep only by explicit owner order. Stop on target, 2 no-keep rounds,
marginal gain/noise, evaluator disagreement, or cap — never very long loops.

- **Domain:** video
- **Stage map:** Stage 0 Viral Front Gate → idea → seed/persona → packaging → hook/script → storyboard/art → voice → edit/transition → final whole → publish/measure
- **Every existing skill** carries a skill-specific Bounded Hill-Climb Contract.
- **Ledger:** `docs/hill-climb-ledger.md`.

**Stage 0 Viral Front Gate is mandatory before script/render:** seed viewer/persona,
demand evidence, one promise, packaging candidates, presentation/process opening,
hook, retention architecture, share/save/comment triggers, emotion arc, and
calibrated score/gate. No production before pass or logged owner override.

## First-Time-Right Art (owner order 2026-12-19)
Mandatory before any art/visual production in this repo: read and apply
`docs/FIRST_TIME_RIGHT_ART.md` — style bible + proof frame, 5–8 art-direction
candidates screened to beam 3, blind pairwise finalists, beauty rubric
avg>=8/no axis<7, Docker-terminal golden anchor, no full render/build before
proof frame passes, predicted-vs-owner-verdict ledger. Openings: 5–8 candidates,
muted first-2s topic+stakes+open question. Every transition declares intentional
SFX or deliberate silence with reason in the SFX ledger; QC fails missing declarations.
Stickman guard: white-figure identity kept; glossy 3D-kid thumbnails; process-first/seed/presentation-opening mandatory. NOTE: skills/ files intentionally not edited here to avoid stale generated rules/manifest; wiring lives in pipeline/gates/agents/docs.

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


## Pixar-grade motion craft + start-frame approval gate (owner order 2026-12-19)
Mandatory for every film: `skills/pixar-grade-motion-craft/SKILL.md` —
Disney/Pixar-grade drawing and excellent motion graphics learned from
reference teardown 44k7PGuYbL0 (measured style bible: 5 HEX colours, line,
shadow, head ratio, set density; character lock; one shot = one motion;
walk foot-plant physics; ease-in/settle-out; slow push-in camera; colour
isolation; contact-sheet QC before any owner view). **START_FRAME_
APPROVAL_REQUIRED:** the pipeline generates the start image first, shows it
to the owner (winner + one alternative, rubric stated), and continues only
after his approval; if he says change it, regenerate that lever and show
again — no clip generation or render before approval. States:
generated -> shown -> approved | change-requested -> regenerate.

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
## What-If Story Engine lane (owner order 2026-12-21)
Skill: `skills/notanextra-whatif-story-engine/SKILL.md` — owner ordered a
cartoon exactly like reference XsGxLAZHxaU (teardown:
`teardowns/XsGxLAZHxaU.md`, measured: 151 shots, mean 2.94s, locked
camera, 159.6wpm second-person, lavender/navy flat stage, diagonal beams,
signage jokes) and that this repo write equally gripping stories directed
the same way, or better, for any future story he asks for. This lane is
16:9 long-form (1280x720, ~2:1 letterbox, 6-8min) plus a designed
35-60s Shorts cutdown; it does not replace the vertical lane. Pipeline:
Stage 0 -> premise/hook tournament (declared hook, most-exciting-scene
cold open) -> script (160wpm, verdict lines, gag 8-10s) -> shot list
JSON (validator `scripts/validate_package.py`) -> locks -> proof frames
-> **owner start-frame approval before full render** -> deterministic
PIL render -> QC + virality BEFORE/AFTER (score report-only until
calibrated). Original story/cast/signage/music always; style grammar
only. Gate rules `whatif.*` in `skills/gate_rules.src.json` (required in
gate.py NEEDED, enforced by the lane validator). Never lowers existing
rules. One-line owner invocation: "اعمل قصة ماذا لو جديدة بنفس إخراج
notanextra-whatif-story-engine عن <الموضوع>".

## Cartoon film system — BY DEFAULT (owner orders 2026-12-21)

Every cartoon/what-if film in this studio runs these skills by default,
no per-film request needed:
- `skills/notanextra-whatif-story-engine/` — story/directing/camera/movement grammar (idea/script/plan/render).
- `skills/full-cartoon-film-rehook-system/` — full-film hook ladder + REHOOKS every 30-45s long-form / 7-10s Shorts in three channels: colour, word (dialogue), event (idea/script/plan/edit).
- `skills/palette-and-costume-casting/` — choosing video colours + clothing per character/story; **VIVID cartoon colour law** (flat fields, chroma p90>=52, L50>=52, saturated violet-indigo shadows) (plan/start-frame gate).
- `skills/character-design/` §8 + `skills/notanextra-whatif-story-engine/references/character-traits-hair.md` — per-character traits, drawing construction, hair catalogue, cast diversity (plan/start-frame gate).
- `skills/story-voice-casting/` — choosing the right voice per character; **NO NARRATOR by default** (owner law): dialogue-driven cartoon, characters speak themselves, narrator only on explicit owner order for that film (script/audio).
- `skills/cartoon-sound-layers/` — 5 stems: L1 dialogue / L2 foley (footsteps etc.) / L3 cartoon SFX (pops, breaking, stamp) / L4 ambience (rain/street/bus) / L5 Qur'an recitation (Alafasy) on its OWN stem mounted in the montage (dialogue/foley/SFX muted during verse +0.4s guards, ambience ducked -14 dB measured, paginated verse text synced to word onsets, fades on other stems only, WAV stem delivery + per-stem QC + null test, ffmpeg recipe `references/montage-mounting-ffmpeg.md`); music = L6, owner order only; licence ledger hard gate incl. recitation rights status (audio/edit/QC).
- `skills/professional-montage-editing/` — professional cartoon montage, cut on action/dialogue, pacing vs 2.94s reference mean, EDL with sound layers per cut, sync +/-80ms (edit/QC).
- `skills/character-rigging/` — cutout-puppet rig engine (walk/talk/gesture/viseme/blink, `scripts/rig_engine.py`) BY DEFAULT for every acting character; lane router + 12-15s rig proof before full render, pose plates/moving stills/Ken Burns banned as primary motion (plan/render/QC).
- `skills/hollywood-camera-movement/` — Hollywood camera movement from 100 cinematography sources: framing/lens law, numeric move catalogue (dolly/crane/orbit/whip/handheld/dolly-zoom/parallax), genre recipes epic/romantic/horror/comedy/action/intimate/wonder/sad/triumphant/villain/playful/spiritual/product, fake-3D local parallax first-class (no Flow by default), lane declaration locked vs hollywood, camera block per shot + QC (plan/render/edit). Viral-video-system advisor critique adopted/rejected in skill references.
Gate: palette lock + cast trait/hair sheet + voice profiles/separation +
rehook audit + sound ledger are checked before render/publish; narrator
track present without logged owner override = FAIL.

## Character rigging engine — BY DEFAULT (owner rejection 2026-12-21)
Skill: skills/character-rigging/SKILL.md + scripts/rig_engine.py (PIL/numpy
cutout-puppet rig: joint pivots, walk/gesture/viseme/blink/expression, props
on hand bone, painted FG/MG/BG scenes). Every cartoon/dialogue film declares
style_lane/render_engine/voice_mode/dialogue_register (egyptian_cairo default,
mismatch=veto), palette preset (vivid_3d_cartoon vs flat_pastel), mid-form
tier 90s-4min rehook 15-22s, unified safe zone. Rig proof clip before render.

## سر الإشراق lane — its own line (owner order 2026-12-21)

The dawah channel is not a Closa lane. It has its own skill and its own pipeline, and a change to it
is made there:
- Contract: `skills/sir-al-ishraq/SKILL.md` — inputs, thirteen stages, gates, outputs, which repo each
  stage comes from, and which rule wins where two repos disagree.
- Line: `workflows/sir-al-ishraq-pipeline/` — `pipeline.json`, `PIPELINE.md`, `GATES.md`, `ishraq_gate.py`.
- Gate: `python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/<film>.spec.json --mp4 out/<film>.mp4`.
  Exit 2 is "cannot check", never a pass.
- Four vetoes that outrank every repo this line is built from: the verse is the Mushaf character for
  character, no sung voice under a recitation, the glyph check on every Arabic line, a declared hijab
  on every frame with a woman in it.
- No music at all. A nasheed runs only when it is the owner's own or its rights are confirmed, and
  never under a recitation.
- The Closa line's stages and gates are not edited from here, and this line is not edited from there.

<!-- text-placement-reel-2026-12-21 -->
## Text Placement — أماكن الكتابة (owner order 2026-12-21, reel عبدالرحمن خالد)
Mandatory at plan + QC via `skills/platform-text-safe-zones/SKILL.md` (all video repos EXCEPT explainer;
reel gave positions qualitatively, pixels = measured MASTER 1080x1920):
- TEXT HOOK at TOP: pill/banner x140-760, y300-420; 2-line hook may extend
  to y560 only if pill zone insufficient — declare which; never below eye line.
- EYE-LINE LOCK: eyes y≈640 (band y600-700, face y560-900), eye y within
  ±20px across cuts AND zoom/punch-in; zoom scales around the eye line.
- CAPTIONS lower-middle: x140-760, y990-1240, word-by-word synced.
- GREEN SAFE ZONE: MASTER x120-888, y288-1248 (below y840 x120-780).
- RED ERROR ZONE = HARD VETO / QC hard fail: top y<288, bottom y1248-1920,
  right rail x780-1080 below y840 — no text, no eyes/face-critical, no
  product-critical content there under any circumstances.
Source: https://www.facebook.com/reel/1546305397326050/ (2026-12-14 as shown).
