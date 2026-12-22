<!-- bounded-hill-climbing:v1 -->

## v1.3.2 (2026-12-22) - two instruments, one judge

**What changed.** v1.3.1 made IS-10 measure the score instead of reading it, with the repository's own
analyzer. Then a published film walked into it. q58, which is live and scored 88.0 on the channel's
scorer, reads 35.2 REJECT on the analyzer; q57 reads 86.4 and 40.3. The two are not the same
instrument and they are not on the same scale, so a floor of 78 carried from one to the other refuses
every film that works, including the ones already earning. That is a gate that cannot run, wearing a
gate's clothes, and it is fixed here.

**The score is now two fields, and only one of them judges.**
- `score.channel` governs: `{value, scorer, record}`. The floor is 78, the owner's number. The scorer
  lives with the channel's producer and is not re-run here, so the gate reads the record the scorer
  wrote and refuses when the record is missing, when no scorer is named, or when the number in the spec
  is not the number in the record. Measured, not typed, without pretending this repo can run a tool it
  does not have.
- `score.virality` is recorded: the gate runs `tools/virality-analyzer` on the encoded file, writes the
  score, the verdict, the interval and the report path into the verdict record, and never refuses on
  it. If it cannot run, that is a note, not a veto; a recorder is not a judge.
- **The analyzer is now given the transcript**, built from the film's own captions. Without it the
  analyzer says so itself ("No transcript supplied... text dimensions use title/description only,
  interval widened"), and a number measured that way is weaker than the film it describes. A test now
  asserts the report arrives with no such warning.
- `ishraq.virality_gate` is `recorded_only` and `ishraq.virality_floor_after_films` is 10: no floor is
  drawn on the analyzer's scale before ten published films carry both numbers, because a floor from two
  numbers is a guess wearing a measurement's clothes. The gate refuses to run if the mode is changed
  without a calibration behind the change.

**How it was tested.** The fixture now carries a real channel record (88.0 in a file the scorer wrote)
beside a black test clip the analyzer scores 4.0: the film passes on the channel score and the 4.0 is
written down, which is the whole point. Refusals still hold for a channel score under the floor, a
score with no record, a record path that does not exist, a record that does not carry the declared
number, no channel score at all, and no scorer named. 34 checks in all, plus the text-placement,
verse, nasheed, music, hijab, caption and reverb cases from the two earlier versions.

## v1.3.1 (2026-12-22) - what the producer's read found, and the four fixes

**What changed.** The film that will run on this line read the contract and the gate before it used
them, and found four things. All four are fixed here. The first is the one that mattered: it made
every other check in the gate a suggestion.

**1. The score was written, not measured.** IS-10 read `score.value` and `score.verdict` out of the
spec, so a number typed into a JSON passed the gate, and `GATES.md` claimed `gate.py` ran beside it
when nothing ran at all. Now the gate runs the repository's own analyzer
(`python3 -m virality analyze <film> --title ... --platform shorts` from `tools/virality-analyzer`) on
the encoded file and reads `score`, `verdict` and `score_interval` from the report it writes. A
missing film, an analyzer that produced no report, a film under the floor, or a spec whose written
score disagrees with the measured one are all refusals. The analyzer's exit code carries its verdict
(3 is REJECT), so the report decides, not the exit code. `--record` writes the verdict with the
measured number, its interval and the report's path, so the number on a publish report is traceable.
The floor stays 78, the owner's number, three points above the analyzer's own PASS line at 75.
`gate.py` is no longer named as part of this lane: its checks measure parity against a source video,
and this lane ships written-spec films.

**2. Nothing measured where the text sits.** The placement bands were written in the lane's documents
and no stage measured them: IS-9 checked only the caption's bottom edge, so a film with no hook text
at all passed. The film's text boxes are now an artifact (`typography.boxes`, one
`{name, role, x, y, w, h}` each, with the three roles `hook`, `eyes` and `caption` required by name),
and IS-9 measures them against the owner's text-placement order of 2026-12-21 (commit f6662e8, which
landed while this was being written): hook pill y300-420 and never below the eye line, a two-line hook
to y560 only when the film declares `two_line`, eyes locked on y640 within 20 px, caption in the lower
middle y990-1240, everything inside the column x140-760, and the red error zone a hard veto. The boxes
are measured by `skills/platform-text-safe-zones/qc_safe_zones.py`, which the same order extended with
a `role` field, so the lane calls the checker that owns the rule instead of restating it. Six rules
carry the numbers: `ishraq.text_column_x`, `ishraq.hook_box_y`, `ishraq.hook_box_y_two_line`,
`ishraq.eye_line_y`, `ishraq.eye_line_tolerance_px`, `ishraq.caption_box_y`.

**3. Two paths that read as if the file were somewhere it is not.** The skill pointed at
`templates/film.spec.example.json`; the file is `film.spec.template.json`. The IS-10 row named
`gate.py` without saying it is the repository root's gate and the Closa line's, not this lane's. Both
corrected.

**4. The line assumed the render lived in the repository.** It does not. The rule now states what was
always true: the spec and every artifact live in the repo, the encoded film may live outside it, and
the one condition is that the file the gate measures exists and its path is recorded in
`render.artifact_path` (or passed with `--mp4`). A path that is not recorded is a refusal, not a skip.

**How the four were tested, on a real encoded file.** 27 checks hold, including a spec that writes 95
while the file measures 4.0 (refused, both numbers named), no recorded file, a recorded path that does
not exist, a recorded path that is not a video, no hook box, no eyes box, a hook box above its band, a
hook that ends below the eye line, a two-line hook without the declaration (refused) and with it
(passed), eyes off the lock, a caption under the platform band, a caption in the eye line, a box in the
right rail, plus the verse, nasheed, music, hijab, caption and reverb refusals from v1.3.0. The pass
branch of IS-10 is proved on a throwaway copy whose analyzer reports a passing measurement, and the
same copy refuses a spec that writes 95.0 over that 90.0.

## v1.3.0 (2026-12-21) - سر الإشراق gets a contract and a line of its own

**What changed.** Owner order, voice note 2026-12-21: the dawah channel gets a skill named سر الإشراق
and its own pipeline, separate from Closa, and from now on any change to that channel is made there.
A second voice note the same evening fixed the method: the skill is not written from scratch, it is
assembled and balanced from three repos - this one, `viral-video-system` and `ai-cinema-director` -
with the owner of each stage named, what was taken from which repo, and which rule wins where two of
them disagree. Both orders are in the skill as a table, not as prose.

**Added.**
- `skills/sir-al-ishraq/`: the channel contract. Inputs (one spec per film), thirteen stages with
  owner, source repo, what was taken and what changed, the balance table of eight conflicts, the
  sound rules, the caption rule, the story shape, the verse execution, the hijab rule, and what the
  skill refuses.
- `workflows/sir-al-ishraq-pipeline/`: `pipeline.json` (13 stages, gates IS-0 to IS-12), `PIPELINE.md`,
  `GATES.md`, `ishraq_gate.py`, and a spec template.
- `ishraq_gate.py`: the lane's gate. It reads `skills/rules.json`, refuses on a verse that is not the
  Mushaf character for character, a credit with no verified recitation behind it, any music, a
  nasheed under a recitation or without a licence, a frame with a woman and no declared hijab, a
  caption outside the lane's bands, a reverb on the recitation, or a master outside the lane's
  loudness. It exits 2 when it cannot measure instead of passing.
- 24 `ishraq.*` rules in `skills/gate_rules.src.json`, each with its reason and its evidence mark.
- `check_pipeline.py` validates every `workflows/*/pipeline.json`, not only the Closa one, and takes
  `--pipeline FILE`. The Closa-specific asserts stay Closa-only.

**Rules that won where the assembly touched one.** No music at all, against both source repos that
allow a score. A nasheed only when it is the owner's own or its rights are confirmed, and never under
a recitation, against a repo that treats music as an owner option. Captions of one or two sentences,
against this repo's own 6-word and 32-character ceilings and against both repos' 1-3 word groups: the
owner said sentences for this channel, so the lane carries `ishraq.caption_*` and the house numbers
stay where they were for the other lanes. A loudness band of -17.0 to -15.5 LUFS, because the studio
band (-16 to -12) would have refused q23 (-16.4) and q29 (-16.3), both of which passed every check
they were given. Most-exciting-scene cold open, against the viral repo's process-first law.

**First run of the gate, and what it caught.** A verse caption of twelve words is 62 characters, over
the lane's 60, and the honest fix was not to raise the ceiling for everything but to exempt a card
marked `is_verse`: a verse may not be split or reworded, so its only ceilings are the Mushaf text and
its own recitation window. Sixteen mutation tests hold the gate's refusals, including a verse missing
one tashkeel mark, a credit with no audio file, a nasheed overlapping the verse by six seconds, and a
frame with a woman and no hijab field.

**Open, and deliberately not decided here.** The nasheed the owner named («يا حصون فيها وجد واشتياق
لا يعد يا رسول الله») has no confirmed rights on record, so the lane's default is no nasheed and the
skill records it as pending.

**Corrected 2026-12-21: the V0 gate failure was ours, not the owner's.** This entry first said
`workflows/studio-pipeline/pipeline.json` failed its own check "from the owner's own commits". It did
not. Stage V0 was added by `cba874d` (19 Dec 2026, "Add bounded hill climbing to pipeline and every
skill"), a commit this studio wrote, with `"gate": "G-1"` and no gate definition behind it. The check
`V0: gate G-1 is not defined` therefore fired from that commit onward, and CI stayed green for two
days because `check_pipeline.py` was never one of its steps. G-1 is now defined in
`workflows/studio-pipeline/pipeline.json`, `check_pipeline.py --v0` checks the twelve-field V0
artifact, the gate is documented in `workflows/studio-pipeline/GATES.md` as applying to new films
only (no back-fill), and CI runs the checker.
## v1.2.0 (2026-12-21) - the viral-video-system library, ported with our rules intact

**What changed.** Owner order: take https://github.com/moaazroushdy/viral-video-system,
read it, use it to tune the films, and turn what is in it into skills here. The repo
was read in full (221 files) and compared against this library before anything was
copied. Most of it is a re-derivation of skills this repo already owns, so the port
is narrow and each piece names what it does not own.

**Added.**
- `skills/virality-score-gate/` + `tools/virality-analyzer/` (MIT, vendored): the
  numeric BEFORE/AFTER score with an interval, a PASS/FIX/REJECT verdict and ranked
  one-lever fixes. AGENTS.md has declared this gate since 2026-12-19 while the tool it
  names was in another repo, so `python3 -m virality` was a dangling command until now.
  Report-only until calibrated; it never clears a film `gate.py` refused.
- `skills/viral-mechanism-router/` + two measured daily studies in `references/`: which
  mechanism fits which category, with contraindications, and the measured finding that
  stickman action/contest beats quote staging by roughly 69x in the 2026-12-21 study.
- `skills/keyword-outlier-recommendations/` + `scripts/keyword_score.py`: a published
  keyword formula and the outlier multiple/VPH math. `search-demand` keeps the pull and
  the title phrase; this ranks candidates and says so.
- `skills/emotion-prompt-library/` + 14 per-emotion sheets and a prompt template: the
  lighting, face, body, voice, camera and colour of each emotion as a generation prompt.
- `skills/viral-skill-taxonomy/` + `references/110-mechanisms.md`: all 110 mechanisms in
  one table with the owner of each here, and the 19 that have no owner (the honest gap
  list). It routes; it owns no threshold, and it did not become 110 duplicate skills.
- `docs/PRE_PUBLISH_CHECKLIST.md`, `docs/VIDEO_BRIEF.md`, `docs/CALIBRATION_LOG.md`.
- `skills/arabic-video-typography/scripts/check_glyphs.py`: the tofu gate that skill
  already described but could not run. First measurement with it: Noto Sans Arabic (both
  weights) has no `%` (U+0025) and no Latin letters, so `2x` or `50%` burned in Noto is a
  tofu box; DejaVuSans-Bold covers them. Write it in words or set that run in DejaVu.

**Rules that won where the port touched one.** No music unless the owner orders a score
(every emotion sheet's sound line is marked, the checklist carries it). Any woman on the
سر الإشراق lane is veiled in every frame, rejected rather than fixed afterwards, and the
Closa lane is exempt (stated in `emotion-prompt-library` and the checklist). The
thumbnail is made from the film's own promise and script. The bright-background rule the
source repo sets for explainers was **not** imported: it says itself that it must not
travel to stickman's dark identity. Safe-zone and rhythm numbers in the source library
conflict with `skills/gate_rules.src.json` and were not imported; the rules file stays the
authority.

**Not ported, and why.** The 129 numbered skill stubs (generated one-pagers; folded into
one taxonomy page with owners). The cinema and cinematography set 111-128, the Abdo Builds
Things set and `motion-graphics-style-clone`, all of which duplicate skills this repo
already owns. The research catalogues of 200 videos, 200 books and 200 courses
(catalogue-level by their own label; this repo's standard is a number read off an encoded
file). The Gemini/Flow paste-once template, which belongs to the AI lane, not this one.

**Gate.** No existing rule lowered, no threshold copied in. `build_manifest.py --check`
and `docs/build_index.py --check` green on the final tree.

## 2026-12-21 — character-rigging v2 + rig engine (owner rejection)
What changed: owner rejected film v1 (~3 images, no rigging, no full directing); character-rigging upgraded to v2 cutout-puppet rig with runnable PIL/numpy engine `skills/character-rigging/scripts/rig_engine.py` (joint pivots, walk/gesture/Arabic viseme/blink/expression, props on hand bone, painted FG/MG/BG) + proof clip/sheet. Lane router, egyptian_cairo register gate (mismatch=veto), palette presets, mid-form 90s-4min rehook 15-22s, unified safe zone. Wired BY DEFAULT: PIPELINE S6.5 lane router + rig proof stage, GATES rig gate, AGENTS/README/AGENT_PLAYBOOK cartoon lists, INDEX, gate rules `rig.*` (required in gate.py NEEDED). No existing rule lowered; pose plates/moving stills/Ken Burns banned as primary motion.

## 2026-12-21 (what-if story engine)

## 2026-12-21 — hollywood-camera-movement (owner order)
What changed: new skill from 100 cinematography sources (35 DPs, 30 directors, 20 books, 15 institutions/channels; essence-indexed 85, verified-exists 15, deep 0 honest) — framing/lens law, numeric movement catalogue, genre recipes all types, fake-3D local parallax, lane declaration, demo reel. Wired by default pipeline/gates/playbook/README/INDEX + gate rules camera_move.*. Viral-video-system consulted as advisor, adopted/rejected documented. Gate: camera block per shot, lane budget, static cap. No existing rule lowered.

**What changed.** Owner order: cartoon exactly like reference XsGxLAZHxaU,
repo upgraded to write equally gripping stories with the same camera/
directing/movements, or better, for any future story. Forensic teardown
teardowns/XsGxLAZHxaU.md (+metrics/scenes data): 151 shots, mean 2.94s,
locked camera 90.1%, 159.6wpm second-person, lavender/navy palette HEX,
signage-joke system, beat map. New skill
skills/notanextra-whatif-story-engine/ (story engine, directing/camera,
movement library, locks/palette, production QC, validate_package.py,
render_proof.py, worked original example thoughts-city with Stage 0, hook
tournament, 1062-word script, 149-shot list, locks, 3 proof frames, QC).
Wired: AGENTS.md, AGENT_PLAYBOOK.md section 9, README, INDEX.json,
workflows PIPELINE/GATES, sibling cross-refs.
**Gate.** Six whatif.* rules in gate_rules.src.json, required in gate.py
NEEDED so they cannot vanish; lane enforcement by validate_package.py
(mean shot, locked %, size mix, second-person, sentence mean, hook,
start-frame approval, SFX ledger). Virality BEFORE 58.0 report-only
(reference script itself scores 52.8 same mode; uncalibrated long-form).
No existing rule lowered; original content only, grammar cloned.

## 2026-12-19 (bounded hill climbing + Viral Front Gate)

**What changed.** Owner order: bounded hill climbing in every stage and every existing skill, plus viral-video-system Stage 0 before script/render. Added skills/bounded-hill-climbing/SKILL.md, skill-specific contracts across the library, pipeline/gate wiring, explicit micro/standard budgets and stop rules. No existing rule lowered.

## 2026-12-14 (emotional voice storytelling) - voice that feels the story

**What changed.** User order: add a very important skill so the voice
interacts emotionally with storytelling, with tips from the best 20
storytellers and best 20 storytelling books, character-emotion
description while speaking, and total listener immersion first second
to last, on all video repos. New mandatory skill
skills/emotional-voice-storytelling/SKILL.md (+ EXAMPLE.md worked
Diamonds sheet): 20 storytellers and 20 books tables with citations
and evidence grades, brain-immersion mechanics (curiosity gap,
prediction error, neural coupling, transportation with the oxytocin
claim labelled contested, peak-end, Zeigarnik caution, re-hooks,
silence), emotion-arc mapping, emotion-to-voice defaults, Arabic VO
note, voice-direction sheet format for TTS/VO/synth and its silent-lane
translation, full-immersion checklist and 7/7 QC. Cross-refs appended
to creative-script, sound-and-music, voice-and-captions-sync,
voice-casting-and-narration, audio-synthesis-foley,
performance-and-emotion and hollywood-story-craft; AGENT_PLAYBOOK.md
section 8 wires it at script, plan, audio and gate stages.

**Gate.** Three new plan-declared checks, thresholds in
gate_rules.src.json (gate.voice_peak_min_intensity 8,
gate.voice_arc_min_range 3, gate.voice_sheet_min_bytes 400), all
required in gate.py NEEDED so none can pass vacuously: voice lane
(vo/silent/mixed) plus emotion arc with at least 3 beats, exactly one
peak and real contrast; voice-direction sheet file exists and is
non-trivial; peak emotion declared and matching the arc maximum.
build/plan.py flags --voice-lane/--emotion-arc/--voice-sheet/
--peak-emotion/--peak-at-s; emotional-voice-storytelling joins
REQUIRED_SKILLS citations. Old plans without voice declarations refuse
the new checks, recorded not faked. No existing rule lowered.

## 2026-12-14 (legendary ads merger) - ads-legendary x stickman

**What changed.** User order: merge ads-legendary with all 20 of its
legendary sub-skills into the stickman system. New mandatory skill
skills/legendary-viral-shorts/SKILL.md maps every sub-skill to its
pipeline stage, distils hook law, desire ladder, offer/CTA
architecture, visual direction, directing beats, competitor teardown,
SEO packaging, distribution cadence, campaign analysis and
cross-upload A/B measurement, and names what does not transfer
(paid budgets/CPM/CPA/pixel, lead scraping, pressure closes).
Cross-refs appended to story-and-hook, attention-and-curiosity and
shorts-playbook; AGENT_PLAYBOOK.md section 7 wires it at idea,
packaging, plan and gate stages. Worked packaging example in
skills/legendary-viral-shorts/EXAMPLE.md (example only, not a build).

**Gate.** Five new plan-declared checks, thresholds in
gate_rules.src.json (gate.hook_max_s 1.5, gate.title_min_chars 35,
gate.title_max_chars 50, gate.thumbnail_hook_max_words 4), all
required in gate.py NEEDED so none can pass vacuously: legendary
hook declared and lands by 1.5s with a named mechanism; curiosity
gap declared (question visible, answer withheld); packaging trio
declared with title/thumbnail bounds and zero duplication; CTA and
entry offer declared; competitor reference logged with mechanism and
gap. Plans must now cite at least one legendary-viral-shorts lesson
(build/plan.py + gate.py). No existing rule lowered; older films
refuse the new checks until re-planned, recorded not faked.

## 2026-12-12 (MindFrame playbook) - case-study lessons into pipeline, skills and gate

**What changed.** A user-pasted case study of MindFrame Animation
(@mindframeanim) was distilled into 28 compiled lessons across
story-and-hook (7), shorts-playbook (6), marketing-and-distribution
(3), frame-layout (2), sound-and-music (2), virality-and-algorithm
(2), creative-script (2), depth-texture-3d (1), character-design (1),
edit-and-rhythm (1) and video-deconstruction (1, plus a
creator-playbook lens section), one lesson in the custom
viral-thumbnails skill, and a new AGENT_PLAYBOOK.md section 5
(packaging first, three-promises check before render, format
rotation, precision cadence, funnel-not-orphans, trait roster).
Evidence is labelled (b) creator-reported throughout: the case
study's subscriber/view numbers are its claims, not our measurements,
and no lesson presents them as verified.

**Gate.** Four new checks, thresholds in gate_rules.src.json
(gate.first_payoff_max_s 5.0, gate.first_payoff_max_pct 15.0,
gate.caption_max_words 6, gate.frame1_text_max_s 0.5), all required
in gate.py NEEDED so none can pass vacuously:
- first payoff lands early - plan-declared first_payoff {t_s, what},
  t_s <= max(5s, 15% of runtime); undeclared refuses.
- captions are thoughts, not sentences - measured word count over the
  caption schedule parsed from the build source.
- closing comment-bait question declared - plan-declared
  closing_question {where: verdict|description|pinned_comment, text}.
- counters/labels live from frame 1 - measured first text in the
  labels draw log when one exists, else plan-declared frame1; the
  detail names which evidence decided.
build/plan.py gained optional --first-payoff-s/--first-payoff-what,
--closing-question/--closing-question-where and --frame1-counters so
new films declare these at plan time.

**What did not move.** No existing threshold was lowered or removed.
Every pre-existing plan lacks first_payoff and closing_question
declarations, so every existing film newly refuses those two checks
until its plan declares them - that is the honest state, recorded
here rather than grandfathered. The case study's blood-drop stakes
signal is rejected for this channel (stakes are physical cost plus
the balance philosophy, not gore decoration), and its flat-black
stage is reconciled with depth-texture-3d as a readability floor:
depth serves the white-on-black silhouette or it comes out.

**Why.** The lessons are the operating system behind the references
this studio already replicates; leaving them in a pasted document
would make them taste. Compiled into skills and gated where
measurable, they bind the next film - starting with the cart film -
the same way every other rule here binds.

## 2026-12-12 (thumbnail v2) - viral-thumbnail-design skill: priority order, contradictions resolved, elite workflow

**What changed.** New skill `skills/viral-thumbnail-design/SKILL.md`, registered in
`INDEX.json` (stage: after; overlaps marketing-and-distribution, image vs words split
declared). Built from deep research plus the owner's playbook, then restructured after
two external reviews: order of work up front (hook + Frame 0, title, custom thumbnail,
beauty polish), a core 10 rules before the reference sections, one governing safe-zone
definition (the pixel box; the center 4:5 window is an approximation, not identical),
one headline-placement rule (phi-anchored; top-center is for lane labels/counters), the
lane exception to the golden-ratio rule stated once, and element counting that treats
lane labels/counters as a quiet data layer. VVSA >=70% is relabelled an internal
target, not evidence. Added: minimum-sample rule for performance conclusions, niche
variants (motivation vs sales psychology), competitor intelligence, audience
psychology, a pre-production scoring rubric, and a lessons bloat guard. Every rule
keeps its evidence label (a/b/c/internal target); Test & Compare stays long-form only,
Shorts excluded. Seven teardown lessons compile as `viral-thumbnail-design/L1..L7`.

## 2026-12-12 (later) - the written-spec exemption: a missing source profile is named, not faked

**What changed.** `gate.py` gained `--exemption <doc>` (auto-found as `<mp4>.exemption.json`). A
film whose reference is the owner's written spec instead of a measured video now runs a named
exemption document instead of a profile nobody has. The document must state the reason, name the
spec it derives from with a sha256, and may only cover the checks that are asked of a source
profile (`EXEMPTIBLE`). Every covered check is **re-asked of the spec and measured on the encoded
file**: runtime against the spec's duration, the panels counted off the frame (four lit faces,
heights 296/296/296/296, pitch 408/408/408), each declared state change looked for in the pixels,
the header read from the draw log, the payoff read as a luma jump in its own panel.

**What did not move.** No threshold. No rule. The exempted checks print `EXEMPT-PASS`, the verdict
reads `EXEMPTED (spec-derived, not a source-parity pass)`, and the gate exits **3**, so 0 still
means "measured against a source and passed". A stale exemption (one naming a check the run did
not produce), a spec edited after the exemption was written, and any attempt to exempt a check
that can be measured off the file are all refusals.

**Why.** The alternative was to invent a profile: a number nobody measured, compared against a
film nobody shot. That is the exact failure this repo exists to refuse. The exemption keeps the
question and swaps the authority, in writing, where a reviewer can check it.

**First user.** `build/tunnels1.py` (WHO REACHES THE DIAMONDS?), four equal stacked tunnel panels
in one locked-off shot, 32.0 s, no source video: 31/31 checks, 6 of them spec-derived, verdict
EXEMPTED, exit 3. Render cost on this machine: 960 frames at 1080x1920 from Pillow plus the numpy
mix in 72 s including the mix, the gate in 19 s.

## 2026-12-12 - plan.md integrated, diff-first: two new skills, two new rules, twelve engine methods

**What changed.** The `plan.md` bundle was diffed file by file against the tree
and only what is genuinely better went in. Everything else was rejected with
the reason (see the integration report, not this file).

- **New skills:** `voice-and-captions-sync` (edge-tts voiceover + word-timed
  RTL captions, 1.08x ceiling) and `audio-synthesis-foley` (deterministic
  NumPy beds + foley, no external assets). Both registered in `INDEX.json`.
  Two wrong paths in the plan's voice skill were fixed
  (`skills/studio-standard/references/brand-context.md`,
  `skills/creative-script/references/ar-ai-tells.md`); the foley lesson's
  view count was corrected to the measured 36,485,928.
- **New rules (49 total):** `gate.max_gravel_radius_px` 6.0 px and
  `gate.max_vo_speed_ratio` 1.08x. Nothing else in the gate moved: the plan's
  `gate.length_s` 12 s would have loosened the 15 s push floor, and its file
  lacked 24 thresholds the tree already enforces.
- **New engine methods in `build/studio.py`:** the 10 five-layer
  depth-texture-3d primitives (`sky_gradient` … `rolling_wheel`) plus
  facing-aware `character_25d` and `lerp_pt`. The plan's `character_25d`
  needs `capsule(body_col, rim_col)`, which the tree's capsule lacked, so
  `capsule`/`shoe` gained those two optional parameters (defaults `None`,
  so existing films render byte-identically). Smoke-tested: all 12 methods
  run, old `mannequin`/`morph_stone` paths unchanged.
- **New tools:** `build/voice.py` (edge-tts, 1.08x cap enforced in code) and
  `build/synth_audio.py` (seeded, deterministic — identical sha256 across
  runs). Two bugs found while verifying: `voice.py --help` crashed on a bare
  `%` in its help text (fixed with `%%`), and its temp-MP3 path could reuse
  the output path for a non-`.wav` out (fixed).
- **Rejected, with reasons:** plan's `spec_check.py` (flat 12 s floor, looser
  cuts ±2 and payoff ±5.0, conditional lamp dim — the tree's lane-aware
  version is stricter); plan's `motion_qa.py` (would reintroduce the tuple
  crash and drop the travel-gated roll + no-slip test; its squat/pull knee
  modes are used by no film); plan's `gate_rules.src.json` as a whole;
  plan's `film9.py`/`film9.spec.json`/profile (older, contradicted by the
  tree's measured profile: hard cuts 2 vs 0, views 233,974 vs 345,169,
  payoff 75% vs 80%); plan's `depth-texture-3d` (2 lessons, wrong views
  32,910 vs 323,054), `youtube-shorts-2026` and `video-deconstruct-architect`
  (both duplicate tree skills that already hold the same content, better
  sourced).

## 2026-12-12 - the thin figure, the scoreboard, and a check that was measuring the wrong ground

**What changed.** He asked twice for the thin line figure, so film10 draws it again: thin capsule
limbs, no filled torso, no bulk. The solid silhouette was our idea and it was wrong for him.

- The HUD is the source's scoreboard: three columns in one row across the upper third, label on
  top, value directly beneath, unit under it, each column centred on its own axis, sizes derived
  from the column width and from the WIDEST value the counter will ever show. Source reference:
  MBghiGJ6Gso at 20.0 s - pitch 313 px, column centres 227/540/853, label 41 px, value 74 px.
- The style floors are measured from the style he chose and declared in the plan: bright run
  0.1198 (the solid version measured 0.282), silhouette width 0.088 of figure height, back-view
  symmetry 0.534. evaluate.py holds the film to its own style, so a number can never inflate the
  cast again. The label floor moved from 1/48 to the source's own 1/70 for the same reason.
- The wall is near-black (sky 6-22, brick 11-15) so the cast is the only bright thing in frame;
  the density the thin cast gives up comes from the set and the contrast, not from the body.

**The finding worth keeping: a check that mis-measures is worse than no check.** motion_qa's
foot_slip test asks whether a foot is at ground level, using the ground_y the renderer logs. The
quitter walks and sits 209 px BELOW the wall base, and the renderer kept logging the wall base as
his ground, so every foot he owned counted as planted and a foot in mid-swing read as a slip. The
same test also ran a gait cycle backwards because he walks left and the phase was unsigned. Both
are fixed, and foot_slip fell from 55 px to 7.1 px against a 6.5 px line.

**Accepted deviation, recorded in build/plans/film10.plan.json:** foot_slip 7.1 px at 10.4 s,
against 6.5 px. Four causes eliminated; the remaining lever is the stance/swing boundary (log the
foot target rather than the IK end, or hold a foot at ground level only strictly inside stance).
That is the first item for the next run.

## 2026-12-11 - the camera becomes a measurement, and the layout a solver

**What changed and why.** film10 was side-on where its source is behind, drew its cast at 0.28 of
frame height where the source's cast block is 0.42, and had three HUD columns that could not hold
the label floor without colliding. The plan carried a framing number read off a cropped page
screenshot, which inflated every vertical share by 1.265 and conflated the cast block with one
figure; the next run was briefed to double a figure that was already the right size.

- `build/camera.py` is now the one camera model. A plan's `camera.shots[]` block is read into rows
  (bar, wall base, cast bottom, figure height, horizon) and a depth scale per lens, and the same
  cues are measured back out of a finished frame. The renderer holds no camera numbers of its own.
- `skills/camera-angles` carries the read-off method and the refusal: `evaluate.py` axis
  `camera_angle` compares the measured cast top, cast bottom, figure height and back-view symmetry
  against the plan and refuses a shot that does not match.
- `skills/frame-layout` carries the placement rules and `build/frame_layout.py` the solver. The
  three counter columns became a stacked leaderboard, because MOTIVATION at the 52 px label floor
  measures 366 px and three of them are 1098 px across a 1080 px frame. Labels rose from a 30 px
  glyph to 40 px (the 1/48 floor) and the numerals settled at 107 px, and `evaluate.py` axis
  `layout_collision` now reads the draw log frame by frame and refuses text drawn over text.
- `evaluate.py` axis `proportions` measures the body's silhouette width against the source's
  (0.09-0.22 of figure height), so no bulk number can push the look heavier or thinner again.
- `evaluate.py` axis `loop_closure` measures the last frame against the first. film10 now rewinds
  over its last 2.2 s and lands exactly on frame 0: measured difference 0.0008, against a 0.020
  tolerance. The call to action rides over the payoff in the film's own language and leaves before
  the rewind, so the loop survives it.

**film10_en, all ten axes clean**: figure_weight 0.282, set_density 0.117, palette 351,
type_scale 0.0214, cut_rhythm 0, motion_energy 0.543, camera_angle (cast_top 0.425 = the plan's
bar row, cast_bottom 0.827 against 0.825, figure 0.292 against 0.28, symmetry 0.724),
proportions 0.108, loop_closure 0.0008, layout_collision 0.

**Still short, said plainly.** The figures are the right size and the right angle now, but they
are still drawn as outlined mannequins against a lit brick wall, where the source draws soft
glowing silhouettes against near-black. The camera and the layout are measured; the look is not
there yet.

## v1.1.12 (2026-12-11, 23:08) - all three films on the solid body, and the floors moved into the tools

- film12 moved to the solid body too: three films on one drawing engine. All three gate 31/31.
- Contrast, measured not asserted: the bodies went up (film10 (251,249,246) and (229,225,217), film11 crew (228,224,216), film12 heads (250,252,254)) and a soft dark plate is composited behind each figure (`cmplib.scrim_behind`, cached per figure height) instead of washing the whole set. film11's cast is also 34% larger in frame (h 336 -> 450, boss 322 -> 418), which is what its short bright-run needed.
- bright-run on the encoded films, panel-normalised: film10 0.3085, film11 0.2847, film12 0.3250, all above the 0.24 floor. As a share of the whole frame: 0.283, 0.142, 0.163.
- The figure floor is now enforced rather than described: `density_check.BRIGHT_FLOOR = 0.24` on `bright_run_panel`, refused in `density_check` like the other density floors, and written into `skills/drawing-and-colour/SKILL.md` as a default a new film inherits.
- Two stranger bugs found by running the pipeline from a fresh clone: `plan.py` rewrote a committed plan and dropped the `lane` it does not own, so a 14 s comparison film was then refused by the push floor; and `spec_check.py` had no lane fallback to the plan. Both fixed. `density_check` also finds the draw log beside the render now instead of reporting label_scale as None.
- One version number: `build_manifest.py` reads the top entry of this file instead of keeping its own counter, which had drifted to 1.1.2 against a changelog at v1.1.12.
- `density_check` says which kind of refusal it is. `ART NOT THERE YET` means the film rendered and the picture is below its source; `BROKEN` means a check could not run. A newcomer was reading both as "my render broke".
- `skills/studio-standard/SKILL.md` renamed its five gates C1-C5, because the pipeline's `workflows/studio-pipeline/GATES.md` already uses G1-G4 for a different list.

## v1.1.11 (2026-12-11, 22:56) - the figure is a filled shape, and it now reads as long as the source

- `cmplib.solid_figure()` replaces the capsule stack as the default body: a filled torso polygon, tapered limbs, a head circle, one outline drawn around the whole mass (all ink first, then all fills), the far side a shade darker, the arms keeping their own edge so a limb still reads against the mass, and a contact shadow under the feet. `stick(..., solid=True)` is the switch; `BULK` stays at 1.35 and is not the lever any more - a thicker capsule is still a capsule.
- The figure measure the gap study named is now met on film10: longest continuous bright run through a figure 0.267-0.300 of frame height at 8.0 s, 20.0 s and 43.0 s, against the source's 0.235-0.269 and our own 0.069-0.071 before this change. This is the guarantee the engine now makes: a drawn figure is one filled silhouette whose height reads as a figure height, not a row of discs.
- film10 and film11 rebuilt on it: both 31/31. film11 reads 0.104-0.119 against its source's 0.113-0.200, because its cast is drawn smaller in frame than the source's; closing that is a matter of figure scale in that film, not of the drawing engine.
- film10's framing fixed while rebuilding: the sitter walks to x=900 instead of 960 and sits there, so no figure is clipped by the frame edge. The opening motion check also needed the alley's drift restored to full strength (dust 155 -> 195 lines at 700 px/s, motes 34 -> 58): with the smoother solid fills the first motion was landing at 0.63 s against a 0.5 s limit. Now 0.03 s.
- Contact sheets: `out/gap_film10.jpg`, `out/gap_film11.jpg`, source on top, ours below, the bright-run number under every frame.

## v1.1.10 (2026-12-11, 22:41) - the colour pass on film11, and three films rebuilt on the heavier cast

- film11 gets the colour pass the gap study asked for: 220 warm/cool patches across the sand, a cool band in the sky and over the lower panel, and varied coin tones. Palette bins 278 -> 334, char_scale 0.87 -> 0.9042 (now over the floor), gate 31/31. Still short of the desert source's 594 bins and its 0.2804 edge density: 334/594 and 0.1722/0.2804.
- film12 rebuilt on the new `cmplib` default (bulk 1.35): 31/31.
- film10 rebuilt with the heavier cast and the 1/6 s lag on the feet: 31/31.
- All three films now inherit the gap study's rules without anyone remembering them: BULK in `stick()`, the three-plane set, type at 1/18 and 1/48 of the frame height, the warm key with a cool fill, secondary motion at the extremities.

## v1.1.9 (2026-12-11, 22:35) - the gap study, and the drawing made heavier

- `skills/art-direction/GAP-STUDY.md`: three matched timestamps per film, the measured numbers beside each, and a diagnosis of eight things the sources do that we did not - figure weight, three-plane sets, type scale, warm key and cool fill, a continuous camera move, secondary motion on the extremities, and the 0-cut rhythm we already had. Every claim carries a number measured on the frames in `ref/` and `out/gap/`.
- The figure measure that mattered: the longest continuous bright run in a column, per frame. Source 0.24-0.27 of the frame height, ours 0.05-0.07. The gate's own `char_scale` reads 0.76 for us whatever we do to the limbs, because it latches onto the HUD type; that is recorded rather than quoted as a figure number.
- `cmplib.stick()` gains `bulk` (default `BULK = 1.35`, every limb radius multiplied) and `shadow` (a contact shadow under the figure). 1.7 was tried and merged the bodies; 1.35 is the default a future film inherits.
- film10 rebuilt with the heavier cast and secondary motion on the feet (a 1/6 s lag at 35% weight): 31/31, edge density 0.1522 vs the source's 0.126, palette 327 vs 224.
- `build/density_check.py`: `text_metrics()` no longer crashes on a list-shaped draw log (the eager default argument), and it now reads the `items` the draw log actually writes instead of a `labels` key that never existed, so label_scale and text_rate measure instead of returning None. film10 label_scale 0.0156.

## v1.1.8 (2026-12-11, 21:55) - the density pass, and the density gate's first numbers

- film10 rebuilt with a set that carries detail: brick courses with tonal variation, two soil pipes with collars, a doorway, a fire escape, a hanging bulb, a drain, puddles, crates and a barrel, plus stronger lamp pools and haze. Cast raised from 380 to 470 px and type from 76 to 104 px. Gate 31/31.
- film11 and film12 raised to the same language: bigger cast and furniture, bigger labels and counters, tiled walls and scattered crates in the room, a denser desert floor. Both 31/31.
- First density numbers, measured with build/density_check.py:
  film10 vs MBghiGJ6Gso: edge_density 0.1513 vs 0.126 (pass), palette 329 vs 224 (pass), char_scale 0.758 vs 0.9896 (refused).
  film11 vs EmFCKBm33CU: 0.1736 vs 0.2804, 329 vs 594, 0.8667 vs 1.0 (all refused).
  film12 vs fCuHLv8N8LM: 0.0946 vs 0.1445 (refused), 275 vs 346 (refused), char_scale 0.8583 vs 0.7958 (pass).
- Two caveats on the baselines, both recorded in density-baseline.json: the MBghiGJ6Gso frame carries the source's own DAY 365 type and counters, and the silhouette measure reads that type as figure, so its char_scale 0.9896 is contaminated; the EmFCKBm33CU figure legitimately spans the frame because the source is two stacked panels.
- build/density_check.py crashes on a draw log: text_metrics() calls data.get("frames", ...) where the default argument is evaluated eagerly, so a list-shaped labels.json raises AttributeError. The check runs with no --log; label_scale and text_rate are then reported as None rather than enforced.

## v1.1.7 (2026-12-11, 19:53) - film10, and the three sources measured for the first time

- `build/film10.py`: the third comparison film, MOTIVATION / DISCIPLINE / OBSESSION, 50.0 s, one alley stage, 0 cuts, no voice. Gate 31/31, spec_check PASS. Three counters (days to 8, days to 365, reps to 1000), dry then rain at 24 s then snow at 35 s, the third figure losing an arm at 39 s, payoff at 43.0 s = 86%.
- `cmplib.py`: rain lines and snowflakes enlarged. At measurement scale the thin fast particles flickered, so the encoded per-frame diff was noisy and one state change read as twenty change points. Same carriers, only their size changed; this affects any film that reuses them.
- The three source profiles now carry `measured_capture`: frames read from the live watch page through a cloud browser (pause, seek, draw to a 90x160 canvas, read back), with the mean absolute grey difference between samples, the mean luma per sample, and the dark windows. MBghiGJ6Gso shows three near-black windows (15.0-16.2, 23.6-24.8, 35.6-36.4 s) at 0.2 s resolution; fCuHLv8N8LM and EmFCKBm33CU show none.
- `calibrated_motion` stays null in all three, with the reason stated: the gate's parity number is a 10 fps per-frame diff on the encoded file, and a seek-based capture cannot produce it. A curve at 0.5-2 s intervals entered into that comparison would be a number that means nothing.
- `ref/compare/`: one comparison frame per film, the source beside ours at the same timestamp.

## v1.1.6 (2026-12-11, 17:45) - the TITAN business-growth skill

- New skill `titan-business-growth`: an orchestrator, not an encyclopedia. Five phases in order (market and business model, offer architecture, value and pricing, objections, sales narrative and landing page), then the attention and distribution layer, then one 5W+H answer with emoji signposts and a 7/30/60/90 roadmap.
- Eight references carry the weight: offer construction, pricing and guarantees, objection handling, hooks and angles, landing-page copy, attention and content, market and competitor audit, output format. The frameworks are written out as working documents, not summarised.
- New generator `skills/titan-business-growth/generate.py`: brief in, `<slug>.marketing.md`, `<slug>.marketing.json` and one `<film>.plan.json` out, the film plan written by `build/plan.py` itself. It refuses a verified claim with no URL, a price with no anchor, a non-EGP price on an Egyptian business, a cite id outside the library, and a source video the library has not measured. At most five questions, each with a suggested answer.
- `film_handoff.py` is the only file in the skill that knows a film pipeline exists: one documented command-line contract, and a portable `<film>.filmbrief.json` when no pipeline is present, so the skill can be lifted into its own repository whole.
- Worked example `briefs/shorts-studio.brief.json`, executed end to end: two Egyptian editing studios' published prices read from their own pages on 2026-12-11, the studio's own gate output, and three films planned against measured sources 8TRNiaYDchM, ipxkqTZj6P8 and nh37LqGWfwU.
- rules.json rebuilt: 160 rules (44 gate thresholds, 116 lessons from 21 skills). Manifest rebuilt: 83 files, 22 skills.

## v1.1.5 (2026-12-11, 16:18) - end card out of the seam labels, and an honest handover

- End card: the seam labels ("SAME STONE", "DAY 100") are no longer drawn under the end card. "FOLLOW / FOR MORE" sat on top of them at 24 s, which the strip showed and the overlap check did not, because the end card was not in the label log.
- The trailing-leg rule is measured while the ground is still. Averaging it across travelling frames mixed a walk into a push and reported 0.827 for a stance that only exists while chipping; the honest number in the braced window is 0.827 and it is still under 0.90, so the pose itself is short, not the measurement.
- Tried and reverted: releasing the brace while the ground is still (days 46-50). It skated him 27.9 px, worse than the 14.3 px speed-based handover, so the speed-based release stays until the handover is solved properly.
- State carried forward, unchanged from v1.1.4 except where named: gate 21/31, rig geometry 4 of 7, slip 14.3 px in the 1.4 s handover at 10.8-12.2 s.

## v1.1.4 (2026-12-11, 15:59) - the rig-geometry gate and the counter-comparison workflow

- New workflow, saved as an asset rather than used once: `workflows/counter-comparison-30m/WORKFLOW.md`. Capture, rig numbers, one scroll integral, world-space stage, gate table, choreography to the second, and the four rules that protect the workflow.
- New instrument `build/pose_audit.py`: reads the builder's own joint log (`<film>.kinematics.json`) and measures knee clearance, push hip height, trailing-leg extension and its knee clearance, planted-foot slip against the ground scroll, stride alternation, and cumulative stone rotation. Declared geometry only, nothing inferred from pixels.
- Six new gate thresholds, wired as seven checks: knee 24 px, push hip 115 px, trailing leg 0.90-0.95 of reach, trailing knee 35 px, foot slip 6 px, stone rotation 360 deg (the user's look bar is 1000 deg; the gate refuses below one full turn).
- `build_rules.py` now refuses a lesson line that already carries a bracketed discipline and a parenthetical source, or a doubled prefix. It found 22 such lines across 7 skills that had been double-parsed; all cleaned. 128 rules, 32 thresholds, 102 lessons.
- `teardowns/cap2.js` captures unmuted through an AudioContext into a 0.0001 gain sink, and reports `audio_mode`, `audio_ok`, `silent_share` and `views_read_at`. A blocked autoplay marks the audio absent and empties the sample array, so no loudness, bed or accent metric can be invented from a track we muted ourselves.
- Film: ground speed is zero while he chips (days 1-52), the braced stance hands over to the stride as the stone breaks loose, and the halt is the ground stopping rather than a blend overriding his feet. The stone's 1.18 rotation fudge is gone: it now turns at exactly the rate its ground travel implies, 709.8 deg against 709.9 implied.
- Honest state on the film: 21/31 gate checks, rig geometry 4 of 7. Still failing: trailing-leg extension 0.827 of reach, trailing knee clearance 31.7 px, planted-foot slip 14.3 px in the 1.4 s handover at 10.8-12.2 s. motion_qa: 3 defects (overthinker handF 32.2 px at t=0, doer handF 14.7 px at 2.8 s, doer footB 8.2 px at 10.8 s).

## v1.1.3 (2026-12-11, 15:16) - merge of the parent's v2 handoff

- The parent's v2 archive (`v2-handoff-5f9bdc0c.zip`, 102 files) is the new master. `build/motion_qa.py` is now part of the tree and `gate.py` calls `motion_qa.audit(kframes)`, so the kinematic checks (hand and foot drift at contact) run on every gate. His patch is not re-applied.
- The library hash is no longer a blocker, per the user's cancel instruction: `gate.py` prints "note: plan built against library X, current Y" instead of refusing, and `build/plan.py` prints a note when a SKILL.md changed since rules.json instead of exiting. Checks that measure the film are untouched.
- Six lessons in `studio-standard/SKILL.md` arrived from v2 with a doubled prefix and a doubled source ("- [caption] - [caption] ... (source: A, N views) (source: A, N views)"). The duplicate prefix and the first parenthetical were removed, leaving one title and the numeric source.
- New lesson (studio-standard): an instrument declares its regions from geometry the builder already knows, never from a heuristic over the pixels being measured. Written from today's two failures: the silhouette mask that counted the stone as figure and reported 0.175 -> 0.264 from a broken mask, and the hand-tracked rotation check that read 102 and 147 deg/s where the frames show 4 to 5.
- rules.json rebuilt: 122 rules (20 gate thresholds, 102 lessons from 20 skills), content sha256 6edf9b2a2b4310eb91ef38782e2b37b1083bb2b07d004261d116d0eca3500fba. Manifest rebuilt: 70 files, 21 skills, digest 56fc2cd39ce803eb35eb6af92bd29e0dcc55d67894b041a0add3bba3802619d7.

## v1.1.2 (2026-12-11, noon)

- New rule recorded from a real failure: a video's channel is read from its own watch page, never inferred from the listing it appeared in. A 56-row table captured off one shorts page resolved to 51 STICK TO IT videos and 5 MindFrame Animation videos, and the mix produced a false claim that a 13.9M film belonged to the smaller channel. Tables are now grouped by channel and every view count carries the read time.
- `build/score.py` added: the scorecard that compares a finished film against a measured source profile, element by element, with tolerances.
- `gate.py` caption-band check changed from "lowest dark row" to text detection by two-axis gradient. Reason: on a near-black stage every row is dark, so the old check reported the stage floor, and a white slab edge read as text. Thresholds unchanged; verified on a light film (15.0%) and a dark film (28.1%).
- rules.json rebuilt; the exact count and content hash are printed by `skills/build_rules.py`.

## v1.1.1 (2026-12-11, morning)

- MANIFEST.md regenerated by the new `build_manifest.py`: every file inside every skill directory is hashed (`qa-gate/check.py` included), plus `rules.json`, `gate_rules.src.json`, `build_rules.py`, `build_manifest.py` and `CHANGELOG.md`. 26 files, 20 skills. Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped and the skip is stated in the manifest.
- The manifest now carries a single **library digest**: sha256 over the sorted `<path> <sha256>` lines. `python3 build_manifest.py --check` recomputes every hash and the digest and exits non-zero on any difference.
- rules.json rebuilt: 107 rules (20 gate thresholds, 87 lessons from 20 skills), content sha256 e0d0485023faacb2805a6918acf6ea6af8a6b54d82646401470a9fa479b3f126.
- Lane split recorded in the skills: the sales and talking-head lane (UwMS0J2eTXE) and the live-action Arabic sales lane (V-yHcgYqV_w, SlqWlvhWYNw, xa7lBpE4elU) each carry their own measured numbers, labelled as hypotheses, and neither is drawing-lane evidence.

## 2026-12-10 (night, mindframe batch)

- New skill `drawing-and-colour`: layer stack, one ground band, cast colour budget (neutral plus one accent), staging sizes at 1080/360, contrast floors, colour's two jobs, the muted test.
- `story-and-hook` sections 9 and 10: the three structures measured in @mindframeanim (comparison, ladder, climb against the voice), the end-verdict rule, payoff timing 67-97% (median 81%), and how to reuse a source structure without copying its surface.
- Lessons added from five measured films: story-and-hook 5, movement-and-animation 2, edit-and-rhythm 2, studio-standard 2, colour-and-grade 2, success-factors 1, drawing-and-colour 3.
- rules.json regenerated: 91 rules (20 gate thresholds, 71 lessons from 19 skills), content sha256 5d1a93862883.
- stick1 still REFUSED by the gate: it cites the old library hash and it has no measured source video.

# Studio skills library changelog

## 1.1.0 - 2026-12-10
- Clarified the series-distribution lesson: preserve a recognizable grammar, never repeat the content or idea; the anti-interchangeable rule takes precedence. Source nh37LqGWfwU supports the recurring visual grammar, not repeated content.

The supplied baseline had no declared library version; 1.1.0 is the first explicit version label for this updated release.

## 2026-12-11 - Shorts algorithm patch (seven rules in, eight refused)

Content sha256 before: a898b8f9484ffa34fb0cad761dbc41e9ec4c757c5e6847e29f773ae569d6486f (153 rules,
44 thresholds and 109 lessons). After: 7bf78089628f83a0b0c213c79f6045eb4893211d33539661f28254a31da6721a
(160 rules, 44 thresholds and 116 lessons).

Applied from the research patch of 11 Dec, mapped onto this tree's skill names: marketing-distribution
to marketing-and-distribution, virality to virality-and-algorithm, hook to story-and-hook, packaging to
marketing-and-distribution because there is no packaging skill here.
- Originality from 1 Oct 2026: a measured source supplies the shape, never the content. This one changes
  behaviour, and the plan template now carries the line naming what is ours.
- The seed test: a new Short is shown to a seed audience first and widens or tapers from the response.
- Every number names its metric and its read date, because a public view counts from the first frame
  since 24 Aug 2026 and is not comparable with a count read before that.
- Loops do not count as engaged views, so nothing is designed for replays.
- A Short now has a separate cover, cropped toward 3:2, so text stays off the edges.
- The hook window stays 0.0-0.5 s: 1.5 s is ad research, not a YouTube number.
- No cut-cadence rule: the one controlled experiment found higher pacing reduced completion.

Eight claims refused, each with its reason, in skills/virality-and-algorithm/references/shorts-algorithm-2026-12.md. They stay
refused. The corrected reason sentence is recorded there too: the marketing sources do not agree with
each other, they contradict each other - four windows, no sample, no date, no method.

Note on format: six of the seven arrived with a prose source parenthetical that the library parser does
not accept (it wants a short source token and a second field). They were normalised to
(source: Publisher, date) with the rule text unchanged, which is why the count moved by exactly seven.

## 2026-12-11 - two gate rules that were wrong for the comparison lane

**Length (gate + spec_check).** The gate refused any film under 15 s. Every source in the
comparison lane is shorter than that (EmFCKBm33CU is 14 s, fCuHLv8N8LM is 33 s), so the
lane could not replicate its own sources: film11 was built at 15 s to satisfy the gate and
then failed the length-parity check against its 14 s source. The 15 s floor is a general
distribution rule and it does not belong on a lane whose job is to match an original.
The comparison lane may now run down to `gate.comparison_min_length_s` = 10 s, and only
when the plan declares the source's measured length; the runtime is then checked against
that number (`gate.comparison_length_tolerance_s` = 0.6 s) instead of a fixed band.

**Picture-change points (gate).** The lane compared measured picture-change points to the
declared hard cuts. A 0-cut film has no cuts, so any film with a turn in it failed by
construction (film11: 3 change points, 0 cuts, refused). Where a film declares 0 cuts the
change points are now measured against `state_changes` declared in the plan; where it
declares cuts, the old comparison stands.


## 2026-12-11 (later) - the comparison lane's three open ends, closed

**The source length comes from the profile.** The lane read the source's runtime from the plan,
which `build/plan.py` never writes, and fell back to the general 15-60 s band when it was
missing. A comparison film whose plan declared no length therefore had its parity check silently
skipped and was told PASS on a different question. The gate now reads `profiles/<id>.json`, the
same record the motion ratio is measured against, and a profile with no length is a failed check
rather than a fallback. A plan value that disagrees with the profile by more than 0.1 s fails and
names both numbers. `gate.comparison_min_length_s` = 10 is a **loosening** from 15, taken because
the lane's sources are shorter, not because the films are better, and the rule's `why` says so.

**The pre-render contract takes the lane, it does not guess it.** `build/spec_check.py` inferred
the lane from the panel count, so film7, a push film with two stacked panels, was given the
comparison floor of 10 s while the gate still refused anything under 15 s. The two now agree
because the lane is passed in (the gate passes its own), then read from the spec, then push.

**A self-consistency check is named as one.** Where a film declares 0 cuts, the picture-change
check compares its measured change points to the `state_changes` the plan declares. That is a
self-consistency check, not a parity check: the source's own change points have not been measured
for any of films 10 to 12, whose profiles carry `calibrated_motion: null` because no frames of
those sources were captured. It catches a film that drifts from its own claim; it cannot catch a
claim that is wrong about the source. The tolerance is now
`gate.comparison_state_change_tolerance` = 1 and the rule says this in its own words, so nobody
has to discover it from a green tick. The same three profiles mean films 10, 11 and 12 have **no
motion-parity measurement at all**, and their verdicts are silent on the one check film7 is
refused on.

**The library is a function of its inputs.** `rules.json` embedded the builder's absolute path
and a wall-clock stamp, so the same library produced a different file, and a different file
digest, on every machine; three different build paths are baked into the committed plans today.
Paths are repository-relative now and `generated_at` is replaced by `inputs_sha256`, the digest of
`gate_rules.src.json` and every `SKILL.md`. Built twice from two different paths, `rules.json` is
byte-identical.

**One guard.** The gate raised a TypeError instead of returning a verdict when it was run without
`--source` and the Arabic-tell list existed. It now fails that check.

## v1.1.13

- **New lane: `skills/2d-documentary`.** The 16:9 stick-figure documentary: five steps, seven gates,
  the script DNA, 2D cut-out characters inside real Three.js sets, the floating camera and the
  approved angle list, the staging clearances, the effects budgets, the delivery QA. Split into four
  references by concern. Two of its systems are marked in the skill as written but not yet tuned on a
  finished video: the environmental effects system and the Fast pace toolkit.
- **New engine: `engine/2d-documentary/`.** Remotion plus `@remotion/three`, one set, one rig, one
  beat, and a stage-clearance calculator that checks every character's distance to a wall and to its
  neighbours by calculation rather than by eye. It renders a 6 s proof beat; it does not gate a film.
- The vertical lane is unchanged: this adds a lane beside it, and nothing in the gate moved.


## RicksClips merge (2026-12-20, owner order)
New skill `skills/ricksclips-color-and-light/` merging 100% of WinkLore/ricksclips-style-shorts capabilities (MIT, code not run — execution-risk; essence/numbers merged, coverage matrix + colour before/after proof in skill folder). Cross-refs in colour-and-grade, lighting, qa-gate, AGENT_PLAYBOOK. No existing rule lowered.
