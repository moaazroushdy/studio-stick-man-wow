# The studio pipeline

Fifteen stages, ten gates, thirty-eight roles. Every stage is owned by one role, writes one artifact
into this repository, and hands off only through a gate that measures the artifact. Written on
2026-12-11 against the studio as it actually runs: three films a day on Closa, a gate that measures
rather than asserts, and a repository that is the only place the work exists.

Machine-readable copy: [`pipeline.json`](pipeline.json). Gate detail: [`GATES.md`](GATES.md).

**A second line lives beside this one.** The dawah channel سر الإشراق has its own pipeline in
[`../sir-al-ishraq-pipeline/PIPELINE.md`](../sir-al-ishraq-pipeline/PIPELINE.md), with its own gates
`IS-0` to `IS-12`. This file describes the Closa line only. A change to the dawah channel is made
there, and neither pipeline edits the other's stages.
The crew: [`../../agents/README.md`](../../agents/README.md).

## Three rules that bind the whole pipeline

1. **The repository is the only shared layer.** If a stage does not write its artifact into the repo,
   the stage did not happen and the next role does not start. No film exists in a chat, in a screenshot
   or in someone's memory of a render.
2. **A check that cannot run is not a pass.** A gate that has no baseline, no input or no measurement
   returns a refusal that says what it could not measure. The studio's own gate learned this the hard
   way: rules present in the library but missing from the required list were passing vacuously.
3. **Never lower a rule to let a film through.** If a rule is wrong for a lane, change the rule, write
   down why, and let the change show up in the library digest.

## The day

| | |
| --- | --- |
| films per day | 3, on Closa |
| slots | 12:00, 16:00, 20:00 (Africa/Cairo) |
| a slot is finished when | the film has a gate verdict, not when the render starts |
| a slot that cannot finish | is recorded as refused, with the gate and the number that stopped it |
| the day is complete when | three slots hold a verdict, or three refusals hold a number |

The slots changed on 2026-12-11, from the channel's own Studio numbers: a film posted in the 22:00
slot did 4 views, while 17:55 and 18:47 that same evening did 84 and 109. The day moved to 12:00,
16:00 and 20:00 Cairo and the 22:00 slot was dropped. The old 4/8/10 PM times in earlier notes are
superseded; if a slot changes again, the number that changed it goes in this table with its date.

The slate file is the record of the day: `slate/<date>.json`, owned by the first AD, checked by
`check_pipeline.py --slate`. Template: [`templates/slate.json`](templates/slate.json).

## The stages

| # | stage | owner | artifact | gate |
| --- | --- | --- | --- | --- |
| S1 | source and profile | development-producer | `profiles/<id>.json` | G0 |
| S2 | plan | development-producer | `build/plans/<film>.plan.json` | G1 |
| S3 | script and captions | screenwriter | captions block in `build/specs/<film>.spec.json` | G2 |
| S3.6 | **sentence → frame table** | director | `build/frames/<film>/frames.json` and one PNG per frame | GSI |
| S4 | spec and shot list | director | `build/specs/<film>.spec.json` | G2 |
| S4.5 | **start frame approval (owner gate)** | director | `build/start-frames/<film>/` candidates + approval record in plan | G2.5 |
| S5 | set, light, wardrobe | production-designer | set and lighting blocks in the spec | G2 |
| S6 | motion | animation-director | motion curves in `build/<film>.py` | G2 |
| S6.5 | **lane router + rig proof** | animation-director | declare style_lane/render_engine/voice_mode/dialogue_register; 12-15s rig proof (walk/talk/gesture/blink per character) via `skills/character-rigging/scripts/rig_engine.py`, contact sheet ≥12 frames inspected; register egyptian_cairo default; palette preset declared | G2 |
| S7 | render | lighting-render | `out/<film>.mp4` | G3 |
| S8 | motion and strip QA | storyboard-previz | `out/<film>_motion_strip.jpg`, `out/<film>_contact.jpg` | G4 |
| S9 | cut | editor | final cut in `out/<film>.mp4` | G6 |
| S10 | mix and loudness | mixer | audio in `out/<film>.mp4` | G6 |
| S11 | density | production-designer | `workflows/studio-pipeline/density/<film>.json` | G5 |
| S12 | gate and score | assistant-editor | `out/<film>.gate.json` | G6 |
| S13 | packaging | marketing-manager | `out/<film>.packaging.json` | G7 |
| S14 | post | social-content-maker | the post, after every gate above | G8 |

Stages S3-S6 run in parallel once the plan is locked; S9-S10 run in parallel on the cut. Nothing
skips: a film that arrives at S11 without a passed G2 is sent back, not measured.

## The density gate, and why it exists

On 2026-12-11 three character films passed 31 of 31 gate checks. A side-by-side comparison frame then
showed the thing the gate could not: the structure matched the source and the density did not. The
alley was emptier, the characters smaller, the type smaller, the atmosphere thinner. That finding cost
a design pass on all three films and it was only visible to a human looking at two frames.

`build/density_check.py` puts a number on it:

| metric | what it measures | floor |
| --- | --- | --- |
| `edge_density` | share of pixels with a strong gradient - set dressing, texture, atmosphere | 85% of the source |
| `palette_bins` | occupied 4-bit colour bins per frame - how rich the frame is | 85% of the source |
| `char_scale` | tallest figure silhouette height / frame height - do characters fill the frame | 90% of the source |
| `label_scale` | median label height / frame height, from the draw log | enforced once a source baseline carries it |
| `text_rate` | caption characters per second, from the draw log | enforced once a source baseline carries it |

The three contract metrics can be baselined from a still frame, so every source can carry a baseline:
`python3 build/density_check.py --write-baseline ref/<id>-t28.9.png --source <id>`. The two log-based
metrics are measured and reported from the moment a film has a draw log, and become enforced the moment
a source baseline carries them. A source with no baseline is refused, not passed.

## Loudness

Audio ships at **-14 LUFS integrated, true peak -1.0 dBTP**, measured on the encoded file. That number
lives in three places and all three agree: `skills/rules.json` (`gate.lufs`, `gate.peak_dbfs`),
`build/audio.py` (the mixer normalises to -14 and prints the input and output LUFS), and `gate.py`
(it measures the delivered file and fails the film, not the mix). Clipped share is capped by
`gate.clipped_share_max`. A silent film is not exempt: it carries a music bed or it ships with a
measured silence, and the loudness check still runs.

## When a gate refuses

1. The film stops at that gate. Nothing downstream starts.
2. The refusal is written into the slate with the gate id and the failing number.
3. The owner fixes the artifact, not the rule, and re-runs the same gate.
4. If the slot cannot be recovered, the AD records the refusal and the day ends with two films and one
   refusal rather than three films and a lie.
5. If the same gate refuses three films in a row, the gate itself goes to review with the numbers.

## Running a day

```bash
python3 studio doctor                                              # the room is ready
python3 build/deconstruct.py --mp4 <ref>.mp4 --id <id> ...         # S1, if the source is new
python3 build/plan.py --film <film> --source <id> ...              # S2
python3 build/spec_check.py --spec build/specs/<film>.spec.json \
    --profile profiles/<id>.json --script build/<film>.py          # S4-S6 gate, before any render
python3 build/<film>.py                                            # S7
python3 build/motion_qa.py out/<film>.mp4 --strip                  # S8
python3 build/density_check.py --film out/<film>.mp4 --source <id> # S11
python3 gate.py out/<film>.mp4 --source build/<film>.py \
    --plan build/plans/<film>.plan.json                            # S12
python3 build/score.py --profile profiles/<id>.json --film out/<film>.mp4 ...
python3 workflows/studio-pipeline/check_pipeline.py --slate workflows/studio-pipeline/slate/<date>.json
```

## What this pipeline does not do

- It does not write the idea. The plan stage chooses among measured sources; it does not invent a
  subject out of nothing.
- It does not judge taste. It judges whether a film measures up to a source and to the house rules.
- It does not publish. Posting is a separate, explicit act with its own authority.
- It does not replace the strip inspection at S8. The strip is a human read of twelve frames; the
  pipeline schedules it and records that it happened.

## Symptom→Cause→Fix wiring (2026-12-16)
Mandatory skill: `skills/symptom-cause-fix-diagnostics/SKILL.md`. Before render/upload: declare primary intended response and score Promise/Tension/Know/Teach/Feel Seen/Yourself/Past Results 0/1/2; primary row must be 2, zeroes justified or fixed. After publish: denominator + comparable median, earliest broken funnel stage, rival causes, one-variable SEQUEL/REWORK/KILL/INCONCLUSIVE-SAMPLE. Winner/loser analysis is matched by channel/platform/format/period/traffic; median and hit rate beat outlier worship.

## Fine-Arts Character Drawing wiring (2026-12-17)
Skill: `skills/fine-arts-character-drawing/SKILL.md` — user conditional order ("ولو طلعت حلوة حطها فى البايبلاين بتاع كل الفيديو ريبوز واعمل كومييت"), condition MET: v3 character art passed the beauty rubric (Sami avg ~8.8, Leila ~8.9; appeal/anatomy/silhouette/expression/color/consistency all ≥8). **Character-art QC gate — mandatory whenever a film/explainer has drawn or generated characters, before render/publish:** the character sheet is scored on the beauty rubric (appeal / anatomy / silhouette / expression / color / consistency), **avg ≥8 and no axis <7**, else regenerate/rework — no publish below the bar. **Kindergarten Figure ban:** crude code-drawn figures are banned as final art; generated/painted art at the beauty bar is mandatory (code may composite, rig and animate approved art, never originate final character drawing below the bar). Never lowers existing rules.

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

<!-- sound-library-sfx:v1 -->
## Sound Library SFX — مكتبة الأصوات (owner order 2026-12-19)
Audio stage MUST load `skills/sound-library-sfx/SKILL.md`: any sound
(خطوات footsteps, دقة ساعة clock tick, whoosh, paper/printer, conveyor,
stamp, SMS, ambience, cartoon movement) resolved core-library (96 CC0) →
synthesise → approved external (Kenney CC0 / Openverse cc0,by / Freesound
CC0-BY / Pixabay manual / Sonniss local; BBC + CC BY-NC banned), mixed as
separate layers beside narration (A voice / B element foley / C transition /
D ambience / E music only when ordered), peak-aligned to event frames,
ducked under voice, -14 LUFS / <=-1.5 dBTP measured, SFX ledger with
deliberate-silence reasons. QC hard-fails missing ledger/licence rows.
Central library: ~/workspace/custom-skills/sound-library-sfx/library/
(regenerate: scripts/synth_library.py; search Arabic/English:
scripts/search_sounds.py خطوات).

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
For 16:9 what-if long-form stories in the measured XsGxLAZHxaU grammar,
`skills/notanextra-whatif-story-engine/SKILL.md` owns idea/script/plan/
look stages: Stage 0, premise/hook tournaments, 160wpm second-person
script, shot-list JSON, locks, proof frames, owner start-frame approval
before render, deterministic PIL render, lane validator + QC. Vertical
pipeline stages unchanged for Shorts.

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
- Anti-robotic + facial-hair (owner 2026-12-21): no linear motion,
  anticipation/overshoot/settle, arcs, overlap/follow-through,
  breathing idle (no frozen idle >0.5s), varied timing, eye/head
  leads — sampled-frame QC (character-rigging); facial hair is a
  declared cast trait, young hero clean-shaven unless owner orders
  (character-design §9).

<!-- owner-wiring-2026-12-21-beauty-palettes-camera-tashkeel -->
## Owner wiring 2026-12-21: beauty / palettes / camera variety / tashkeel+continuity (BY DEFAULT)

Four laws wired into every film, no opt-in needed; deviations declared
in the film package with a reason:

| Stage | Law | Skill | Evidence before next stage |
|---|---|---|---|
| Cast/design | Character beauty law: appealing proportions, big expressive eyes, clean silhouette, groomed hair, elegant costume, facial hair declared (young hero clean-shaven default) | `skills/character-beauty-law/SKILL.md` (standalone; sections in `skills/character-design/SKILL.md` + `skills/character-rigging/SKILL.md`) | lineup + close-up + full-body proof, rubric avg >= 8, no axis < 7 |
| Art direction | Natural colour palettes library (8 families, HEX, 60/30/10), vivid-but-natural, cohesive grade | `skills/natural-colour-palettes/SKILL.md` (+ `references/palette-families.md`; standalone, sections in `skills/palette-and-costume-casting/SKILL.md`) | palette tournament 5-8 -> beam 3 on proof frame, HEX lock sheet, L50/chroma measured |
| Plan / render / QC | Anti-robotic natural motion: ease everywhere, anticipation/overshoot/settle, arcs, overlap/follow-through, breathing idle, varied timing, eye/head leads | `skills/anti-robotic-natural-motion/SKILL.md` (standalone; section in `skills/character-rigging/SKILL.md`) | sampled-frame spacing uneven, no frozen idle >0.5s, overlap in strip |
| Shot list / plan | Camera angle variety: 4-camera coverage (master wide / hero medium-close / reaction / detail insert), angle change every shot, no repeated framing consecutively, directed focus/rack focus | `skills/hollywood-camera-movement/SKILL.md` | shot list declares camera/size/height/side/move/focus per shot |
| Script / voice / edit | Selective tashkeel (sukun/shadda only ambiguous), no ellipsis in TTS/prompts, transcribe-back gate; continuity law (screen direction/pose/props, last-frame match cuts, one-flow no glitch cuts) | `skills/arabic-ai-voice-pronunciation/SKILL.md` | transcribe-back diff clean; continuity ledger + muted strip check |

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

## Story idea generation — توليد أفكار القصص (owner order 2026-12-21)
Skill: `skills/story-idea-generation/SKILL.md` (mirror
`~/workspace/custom-skills/story-idea-generation/`). Stage 0, before
hook/script/shot-list/render for every story film: generate 20-30 premise
candidates by named methods from the 100-method catalogue (>=5 method
groups, >=3 inversion variants — owner's law: «بدل ما أجيب التلج من
التلاجة، التلج هو اللي جالي» — realistic twist, brain asks what happens
next), hard-veto screen (plausibility/desire/obstacle/cost/originality/
RESPECT), score curiosity 30/stakes 20/novelty 20/truth 15/emotion 15,
diverse beam 3, blind pairwise both orders, max 2 one-lever refinement
rounds, winner declared in Stage 0 with premise sentence, method numbers,
engine, want vs need, cost, timeline structure + beat map (three-act,
hero journey/Harmon circle, Save the Cat, Story Grid, kishotenketsu,
in medias res+flashback, parallel, countdown, loop, frame, episodic,
mystery-reveal; Vonnegut shape diagnostic), Frame-0 image and the
stranger's question. No declared winner = no script/render spend (logged
owner override only). Feeds story-excitement audit + declared hook;
rejected candidates banked with method numbers and reasons.

## Professional rig/camera/drawing gates (owner v3 rejection 2026-12-21)
Movement wrong + camera always tight = golden negative. Mandatory by default:
- `skills/professional-rig-anatomy/` — declared H proportions, true pivots, palm/thumb orientation veto, feet grounding/contact shadow, gap=0px, Disney-12 measurable motion (plan S4/S6, QC S8).
- `skills/camera-framing-distribution/` — wide/full >=25% runtime, medium >=35%, MCU <=25%, CU/ECU <=15%, no >2 tight streak, establishing per location, eye-line y640 close, hook pill y300-420, captions y990-1240 (shot list S4, final audit S9/S12).
- `skills/drawing-beauty-proof-gate/` — lineup/turnaround/hand/pose/expression/start-frame proof, avg>=8/no axis<7, anatomy+palm >=8, owner start-frame approval before render (S4.5).
No render spend before proof + distribution table pass; final cut re-audited.
