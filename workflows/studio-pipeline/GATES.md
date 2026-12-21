# The gates

Twelve gates. Each one measures an artifact and returns a number or a refusal. A gate that only asserts
- "the plan looks good", "the film feels right" - is not a gate and does not belong here.

**Gate ids are namespaced per pipeline.** This file owns `G0`-`G9` and `GSI` for the Closa line. The
dawah line's gates are `IS-0` to `IS-12` and live in
[`../sir-al-ishraq-pipeline/GATES.md`](../sir-al-ishraq-pipeline/GATES.md). Two pipelines sharing a
letter is how one gate ends up with two meanings.

| gate | stage | owner | measures | command |
| --- | --- | --- | --- | --- |
| G-1 | V0 | development-producer | the signed V0 artifact: twelve fields, none empty, score in a known band | `check_pipeline.py --v0` |
| G0 | S1 | development-producer | the source is measured, not remembered | `build/deconstruct.py` |
| G1 | S2 | development-producer | plan cites a measured source and the details law | `check_pipeline.py --plan` |
| G2 | S3-S6 | director | AST, signatures, carriers, counter sync, caption limits, dead air | `build/spec_check.py` |
| G2.5 | S4.5 | director | start frame shown to owner and approved before any generation/render | plan `start_frame.state == approved` |
| GSI | S3.6 | director | one frame per sentence, and each frame reads its sentence with the caption covered | `skills/sentence-to-image/scripts/check_frames.py --render` |
| G3 | S7 | lighting-render | the render exists, probes correctly and is reproducible | `build/<film>.py` + ffprobe |
| G4 | S8 | storyboard-previz | knees, slip, roll windows, asymmetry, panel stalls, and a human strip read | `build/motion_qa.py --strip` |
| G5 | S11 | production-designer | edge density, palette, character scale against the source baseline | `build/density_check.py` |
| G6 | S12 | assistant-editor | 31 measured checks on the encoded file, then the score | `gate.py` + `build/score.py` |
| G7 | S13 | marketing-manager | title scored, description asks, tags in both languages | `check_pipeline.py --packaging` |
| G8 | S14 | first-ad | every slot holds a verdict or a recorded refusal | `check_pipeline.py --slate` |

## G-1 - the signed V0 artifact

**New films only. No back-fill.** The gate applies to a film that starts after 2026-12-21. Films
already built keep their own record and are not given a V0 written after the fact: a V0 signed after
the film exists is a story about the film, not a gate on it.

- **Artifact:** `build/plans/<film>.v0.json`, one per film, frozen once signed. A change is a new version.
- **Contract:** [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md), "Viral Front Gate artifact and weights" - twelve fields, and an empty field is a fail:
  `seed_viewer`, `demand_evidence`, `one_promise`, `packaging_candidates`, `opening`, `hook`,
  `retention_architecture`, `share_save_comment`, `emotion_arc`, `score`, `tournament_log`,
  `hard_gate_verdicts`.
- **Command:** `python3 workflows/studio-pipeline/check_pipeline.py --v0 build/plans/<film>.v0.json`
- **Pass:** exit 0, every field non-empty and the score in a known band - >=75 publish-eligible;
  60-74 with the re-score (`rescore`/`rescore_log`) or an `owner_override` recorded; <60 only on a
  recorded `owner_override`. Exit 1 names every empty field, so the fix is a sentence and not a hunt.
- **Catches:** a film that reached a script with no signed V0, or with a V0 whose promise was never
  written down.
- **Why it exists as a definition now:** stage V0 was added on 19 Dec 2026 (commit `cba874d`, ours)
  with `"gate": "G-1"` and no gate behind it. Nothing enforced it and `check_pipeline.py` was not in
  CI, so the pipeline failed its own check for two days while CI stayed green. The gate is defined
  here, the checker is real, and CI runs it.

## G0 - the source is measured

**Measures:** that a source video has been deconstructed into numbers: length, panel layout, counter,
motion energy, first-frame content, payoff position.

**Command:** `python3 build/deconstruct.py --mp4 <ref>.mp4 --id <id> --scaffold-spec build/specs/<film>.spec.json --film <film>`

**Pass:** `profiles/<id>.json` exists with `views`, `views_measured` and `profile.length_s`.

**Catches:** a film built on a source somebody remembers rather than measured - the origin of invented
premises and invented view counts.

## G1 - the plan cites the library

**Measures:** source id and views against the profile; the four `details` fields; the cited rule ids.

**Command:** `python3 workflows/studio-pipeline/check_pipeline.py --plan build/plans/<film>.plan.json`

**Pass:** the profile exists, the view count agrees with it, `details` carries pressure, micro-action,
motif and a final image, and `cited` is not empty.

**Catches:** a plan built on taste with no rule behind it, and a promise with no measured source.

## G2 - the pre-render spec

**Measures:** Python AST and studio API signatures, motion carriers per panel, counter-to-diagram sync,
caption length and dwell, dead-air windows including the first three seconds.

**Command:** `python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py`

**Pass:** zero errors, before a single frame is rendered.

**Catches:** the film that renders cleanly and is empty, or desynced, or silent in its first three
seconds.

## G3 - the render

**Measures:** the file exists, probes to the delivery spec, and re-renders identically.

**Command:** `python3 build/<film>.py` then `ffprobe`.

**Pass:** `out/<film>.mp4` at 1080x1920, yuv420p, sha256 recorded with the verdict.

**Catches:** a file that cannot be reproduced, so no verdict can be trusted against a shipped file.

## G4 - motion and strip

**Measures:** knee clearance, hip height, trailing leg, foot slip, roll per 3s window, encoded-MP4
asymmetry, per-panel stalls - plus twelve strip frames a human reads.

**Command:** `python3 build/motion_qa.py out/<film>.mp4 --strip`

**Pass:** zero kinematic errors and a written read of the strip's first, turn and end frames.

**Catches:** the kneeling pusher, the skating foot, the prop that will not turn, the panel that dies
while the other works.

## G5 - density

**Measures:** `edge_density`, `palette_bins`, `char_scale` against the source's measured baseline;
`label_scale` and `text_rate` from the draw log when one exists.

**Command:** `python3 build/density_check.py --film out/<film>.mp4 --source <id> --log out/<film>_labels.json`

**Pass:** each contract metric at or above its floor (85%, 85%, 90%). An unmeasured contract metric is
a refusal, never a pass.

**Catches:** the 2026-12-11 finding - structure matched the source, density did not - which passed
31/31 on the old gate and cost a design pass on three films.

## G6 - the gate and the score

**Measures:** 31 checks on the encoded file: length, first motion, stills, gaps, caption dwell and
length, safe areas, poster ink, subject and text contrast, loudness and true peak, clipped share,
accent ratio and share, letterbox, freeze, plan citation, details law, AI tells, LISTEN.md timestamps,
and the kinematic suite.

**Command:** `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` then `python3 build/score.py ...`

**Pass:** 100% of checks and `CLEAN` from the scorer.

**Catches:** a film that looks finished and measures wrong. This is the gate the studio trusts least and
checks most.

## G7 - packaging

**Measures:** titles scored, the shipped title's score, whether the description asks a question, tags in
both languages, category, poster frame.

**Command:** `python3 workflows/studio-pipeline/check_pipeline.py --packaging out/<film>.packaging.json`

**Pass:** at least 25 titles scored, the shipped one at 7/9 or better, every field filled.

**Catches:** a film that passes every gate and dies on a dead title - the cheapest failure to prevent.

## G8 - slate integrity

**Measures:** every slot in the day against its five verdicts, its approval, its wall time and its
window.

**Command:** `python3 workflows/studio-pipeline/check_pipeline.py --slate workflows/studio-pipeline/slate/<date>.json --capacity`

**Pass:** three slots each complete, or each holding a refusal with a gate and a number.

**Catches:** a day that looks busy and posts nothing.

## Adding a gate

1. It must measure something on an artifact, not on an intention.
2. It must fail with the number, not with an opinion.
3. It must refuse when it cannot measure.
4. Add it to `pipeline.json`, to this file, and to the stage it guards.
5. Run `python3 workflows/studio-pipeline/check_pipeline.py` - the pipeline validates itself against the
   repository, so a gate citing a script that does not exist fails the check.

## G9 - Self-evaluation against the source

Owner: production-designer. Runs inside `studio.render()` whenever a film names its `source=`, so
every render is measured against the film it copies without anyone remembering to run it.

`build/evaluate.py` compares the encoded film to its source on the six axes the gap study uses,
with the same code that produced the study's numbers:

| axis | how it is measured | threshold |
|---|---|---|
| figure_weight | longest continuous bright column run / frame height | at or above 0.90 of the source's lowest measured value |
| set_density | edge density, `build/density_check.py` | at or above 0.85 of the source's |
| palette | occupied 4x4x4-bit colour bins | at or above 0.85 of the source's |
| type_scale | median label height / frame height, from the draw log | at or above 1/48 |
| cut_rhythm | measured change points against the plan's declared hard cuts | equal counts |
| motion_energy | mean absolute change between frames 2 s apart, exactly as the source was read | within 0.5x to 2x the source's mean |

Rules of the loop, not advice:

1. An unmeasured axis is a miss. No draw log, no motion curve, no baseline: the axis reports
   `UNRESOLVED`, never `pass`.
2. A miss is never a verdict word. It is either inside the threshold, or it carries an entry in
   `out/records/<film>.deviations.json` with a `reason` and a `rule` id. Anything else exits 1 and
   the film is not finished.
3. The record is written per film: `out/records/<film>.json` (measures, axes, misses, accepted
   deviations, verdict, film sha) so a later run can be compared to this one instead of remembered.
4. Baselines live in `workflows/studio-pipeline/source-measures.json` with their provenance. A
   source with no measured baseline cannot be evaluated and its film must not be called finished.

First run, film10 (11 Dec 2026, sha 2e95c4936eb2503d): figure_weight 0.302 against 0.235-0.269,
set_density 0.136 against 0.075-0.126, palette 331 against 224-240, cut_rhythm 0 against 0. Two
misses, both named: type_scale 0.0156 (30 px captions) against the 1/48 floor of 0.0208, and
motion_energy at 0.455 of the source's mean change. Neither is accepted yet; the film is not clean.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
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


## G2.5 - start-frame approval (owner order 2026-12-19)

**Measures:** that the film's start image was generated (3-5 candidates,
bounded hill-climb, beauty rubric avg>=8/no axis<7, 168px/grayscale/safe
zones), shown to the owner with one alternative, and explicitly approved
before any clip generation or render. Change-requested loops back to
regeneration of the named lever only.

**Pass:** plan/spec records `start_frame: {state: approved, file, rubric,
owner_verdict}`. **Refusal:** state missing, `shown`/`change-requested`
without later approval, or generation/render artifacts predating approval.
Skill: `skills/pixar-grade-motion-craft/SKILL.md` §1.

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
## What-If lane gate (owner order 2026-12-21)
**Measures:** declared hook complete; shot-list schema valid via
`skills/notanextra-whatif-story-engine/scripts/validate_package.py`
(mean shot 2.6-3.2s, locked camera >=80%, size-mix bands, second-person
>=5/100 words, sentence mean <=7.5, SFX-or-silence per shot); palette
lock; start-frame approval recorded before full render (`whatif.*`
rules in gate_rules.src.json, required in gate.py NEEDED).
**Refusal:** validator exit 1, missing hook/approval, copied reference
story/cast/signage, garbled text.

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

## Rig gate — character-rigging v2 BY DEFAULT (owner rejection 2026-12-21)
Rig gate (character-rigging v2): rig proof clip + pose sheet + head-neck gap 0px
+ foot slide ≤2px/frame + still ≤3s + register/palette/safe-zone declared.
No rig proof = no full render. Banned: pose plates / moving stills / Ken Burns
as primary character motion. Rules `rig.*` in `skills/gate_rules.src.json`
(required in gate.py NEEDED); engine `skills/character-rigging/scripts/rig_engine.py`,
proof `skills/character-rigging/proof/rig_test.mp4` + `rig_sheet.jpg`.

## Gemini round-2 rig/camera/sound upgrades (2026-12-21)

BY DEFAULT in every rigged cartoon film (Gemini Helium Extra High
round-2, «خطوة واحدة تكفي»: camera 6, colour 5.5, voice 5, sound 6.5,
montage 6, rig 5.5; full list tawakkul-step-film/GEMINI_REVIEW_V3.md;
detail: `skills/character-rigging/SKILL.md` same heading). Deviations
declared in the film package with a reason. Owner laws unchanged:
Egyptian dialect when declared, no narrator, no music unless ordered,
vivid colour, Quran recitation Alafasy only never TTS, no false
attribution.

Default checklist (plan -> render -> QC evidence):
- Rig ROI: ambient tint + rim light + contact shadow; unified outline;
  walk phase from world_x (no foot skate); spring/back easing +
  anticipation; eye-leads-head; secondary motion (scarf/lantern/hair);
  squash-and-stretch (volume preserved); on-twos option declared.
- Camera depth: FG occlusion wipes; DOF rack focus; god rays/dust;
  impact-only shake (no constant handheld noise).
- Verse-page law: NO reciter credit without recitation audio (false
  attribution = veto); surah/ayah label only; verse text verified vs
  mushaf; Amiri/Scheherazade font, never Kufi; pages total 8-12s,
  4-6s/page max, live animated bg under translucent layer, J-cut.
- Text/render: native 1080 text (never upscaled); subtle grain;
  multiprocessing render; hook A/B variant as separate file only.
- Sound mastering: loudnorm -14 LUFS / TP -1.5 dBTP measured on final;
  wider LRA; J/L cuts; strategic silence (ledger reason); EQ carving
  for dialogue; mono fold-down check.
- Egyptian register gate: dialect leaks fixed before voice/render
  (e.g. «مش عارف... بس هسعى», «هقدر على النجاح؟»,
  «ده علّمنا، مش نهاية السكة»); minimal tashkeel only.

## GSI - the frame table says each sentence without its caption

**Measures:** that every sentence has its own frame (split at the hinge when the sentence runs past
4.5 s), that every frame declares pose, face, gaze, object and camera, that frame lengths sit in
1.8-4.5 s and tile their sentence window, that adjacent frames change at least two channels, and that
an independent reader recovered the sentence from the frame with the caption band masked.

**Command:** `python3 skills/sentence-to-image/scripts/check_frames.py build/frames/<film>/frames.json --render`

**Pass:** exit 0. The mute-read verdict is recorded per frame in `mute_test`, and `--render` refuses a
table whose reads were self-assessed.

**Catches:** a caption sitting over a picture that says something else, a sentence that got one slow
frame, and a second frame that is only a zoom of the first.

## Anti-robotic motion + facial-hair gate (owner law 2026-12-21)
- Anti-robotic (`skills/anti-robotic-natural-motion/SKILL.md` standalone; section in skills/character-rigging/SKILL.md): ease in/out
  everywhere, no linear/constant-velocity joints, anticipation/
  overshoot/settle, arcs, overlapping + follow-through, secondary
  motion, weight shift + breathing idle (no frozen idle >0.5s),
  varied timing, eye/head leads, on-twos only when declared.
  Sampled-frame spacing check in QC evidence; even spacing = FAIL.
- Facial hair (skills/character-design/SKILL.md §9): declared trait
  per character on the cast sheet; young hero clean-shaven unless
  owner orders otherwise (Youssef clean-shaven, Salem white elder
  beard). Undeclared beard = FAIL.

<!-- owner-wiring-2026-12-21-beauty-palettes-camera-tashkeel -->
## GBEAUTY / GPALETTE / GCAMVAR / GTASHKEEL-CONT (owner order 2026-12-21)

**GBEAUTY** (`skills/character-beauty-law/SKILL.md` standalone; sections in character-design + character-rigging) **measures:** proof frames (lineup + face close-up + full body)
scored face / proportions / silhouette / hair / costume / colour.
**Pass:** average >= 8 AND no axis < 7, facial hair declared on cast
sheet (young hero clean-shaven default), silhouette readable at 168px.
**Catches:** crude/kindergarten drawing, scary or mismatched eyes,
ungroomed hair, placeholder costume, accidental beard shading.

**GPALETTE** (`skills/natural-colour-palettes/SKILL.md` standalone + `references/palette-families.md`; sections in palette-and-costume-casting) **measures:** declared natural palette family with HEX lock
sheet (60/30/10), tournament record, graded proof/final strip numbers.
**Pass:** palette chosen 5-8 -> beam 3 blind pairwise; L50 >= 52,
chroma p90 >= 52, highlight 2-5% > L90; vivid-but-natural (accent-only
max chroma, one complementary accent, skin hues uncast); one cohesive
grade, scene shifts declared as ramps. **Catches:** garish complementary
clash, muddy/grey frames, per-shot random colour, green/magenta faces.

**GCAMVAR measures:** shot list camera coverage + angle sequence, and
the rendered strip. **Pass:** every scene declares A master wide /
B hero medium-close / C reaction / D detail insert (omission justified);
every shot changes >= 2 of {size, height, side}; zero repeated framing
consecutively; focus/rack focus declared on emotion/reveal beats;
eyelines + 180-degree axis held. Applies in locked and hollywood lanes.
**Catches:** talking-head monotony, missing reaction/insert, all
eye-level scenes, zoom-only pseudo-variety.

**GTASHKEEL-CONT measures:** TTS/prompt script text, transcribe-back
diff, continuity ledger, muted strip. **Pass:** sukun/shadda only on
ambiguous words, zero ellipsis in TTS/prompts, transcribe-back matches
content words + Egyptian register; screen direction/eyeline/pose/props/
costume continuous, last-frame match on continuing action, one-flow
with no glitch cuts. **Catches:** fusha/robotic full tashkeel, dotted
mumble pauses, mispronounced lines shipped unheard, teleporting
characters, props changing hands, flipped axis.

## Story excitement gate — القصة الشيقة (owner order 2026-12-21)
Skill: `skills/story-excitement/SKILL.md` (+ `references/quranic-devices.md`,
`references/true-story-inspiration.md`; mirror
`~/workspace/custom-skills/story-excitement/`). Every story film, at
Stage 0/story/script before shot list/render: declare the 8 elements
(stakes sentence, visible ticking clock, danger from first beat,
planted reversal, cliffhanger act breaks, curiosity-gap ledger,
timestamped emotional peaks, earned payoff), hook tournament, rehook
ladder (Shorts 7-10s / mid-form 15-22s / long 30-45s), and pass the
timestamped excitement audit — **boring = FAIL**, no render spend on a
story that cannot fill the audit table. Devices may be extracted from
Quranic storytelling (أحسن القصص, Yusuf 12:3) and famous verified true
stories as structure inspiration only, carried by original characters.
RESPECT VETO: never invent/alter Quran text; verses only verified
text/recitation per quran skill with attribution; NO depicting prophets
in cartoon by default (explicit owner order + policy only, logged); no
mockery; true stories verified in 2 sources, originalized, never
fabricated. Audit re-run on final cut with dead-zone scan.

## Story idea generation gate — بوابة توليد الأفكار (owner order 2026-12-21)
**Measures:** Stage 0 idea declaration per
`skills/story-idea-generation/SKILL.md` §8: 20-30 candidates by named
methods (>=5 groups, >=3 inversions; realistic-but-curiosity rule — the
ice comes to me), veto screen, frozen rubric scores with evidence lines,
diverse beam 3, blind pairwise log (both orders), declared winner with
premise/methods/engine/want-vs-need/cost/timeline+beat map/Frame-0/
stranger's question, Vonnegut line not flat.
**Pass:** declaration complete and winner survives story-excitement audit
+ hook declaration. **Refusal:** missing/empty declaration fields, <20
candidates, no inversion tried, non-diverse beam, no pairwise log,
undeclared timeline, any hard veto unaddressed — no script/render spend
until fixed or owner override logged with reason.

## Rig/camera/drawing gate (owner v3 rejection 2026-12-21)
**Measures:** H landmarks ±5%; palm thumb-side table; neck/hand/knee/foot gap=0px crops; stance slide <=2px/frame; contact shadow present; shot-size distribution (wide>=25%, medium>=35%, MCU<=25%, close<=15%, tight streak<=2); beauty proof avg>=8/no axis<7/anatomy+palm>=8.
**Refusal:** any veto in `skills/professional-rig-anatomy/`, distribution fail in `skills/camera-framing-distribution/`, or proof fail in `skills/drawing-beauty-proof-gate/` — numbers/crops recorded, no owner view of a vetoed proof.
