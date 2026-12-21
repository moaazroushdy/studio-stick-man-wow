# Pre-publish checklist (قائمة ما قبل النشر)

Every item routes to the file that owns it. **An unchecked item means do not upload**, report the
blocker in one line instead. Nothing publishes without the owner's word; this list is what makes the
ask short.

Thresholds are not copied into this page. Where a number matters, read it from
`skills/gate_rules.src.json` (compiled into `skills/rules.json`), which is the authority, and from
`gate.py`'s refusal, which names the check and the file.

## 1. The film clears its own gate

- [ ] `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json`
      exits 0, not `REFUSED`. A `REFUSED` is not a warning.
- [ ] `python3 build/motion_qa.py out/<film>.mp4 --strip` reports no knee/slip/roll/asymmetry/stall
      errors, and the strip was looked at.
- [ ] `python3 build/density_check.py` is at or above the source baseline.
- [ ] `python3 build/score.py ...` scorecard read out loud, not skimmed.
- [ ] Written-spec film (no source video): the exemption document is present, current, and the verdict
      is `EXEMPTED`, never quoted as a parity pass.
  → `skills/qa-gate/`, `AGENTS.md` §2 and §7
- [ ] On the سر الإشراق lane, `python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py
      build/ishraq/<film>.spec.json --mp4 out/<film>.mp4` exits 0. Its refusal names the check and the
      rule id; a refusal is not a warning.
  → `skills/sir-al-ishraq/`, `workflows/sir-al-ishraq-pipeline/GATES.md`

## 2. The idea had demand behind it

- [ ] A `## Demand` block in the plan with a pull file no older than 7 days and a `check: PASS`, or one
      written line saying why this film ships without it.
  → `skills/search-demand/`

## 3. The hook was declared before the script

- [ ] Hook declared: types, source scene, Frame 0, on-screen text (0–4 words), first line, first sound,
      open question, stakes, partial and full payoff times. Most-exciting-scene cold open; no title,
      logo, agenda or definition first.
  → `skills/hook-taxonomy-mandatory/`, `skills/presentation-opening-video/`

## 4. Frame 0 and the thumbnail are one promise

- [ ] Frame 0 is composed as the cover; 0–4 word hook; zero duplication with the title; <=3 elements;
      the 168 px, 120 px and grayscale stamp tests pass.
- [ ] Thumbnail made from the film's own promise and script, not from a look-alike of someone else's.
- [ ] Start frame / proof frame was shown to the owner and approved before generation or render.
  → `skills/viral-thumbnail-design/`, `skills/pixar-grade-motion-craft/`,
  `docs/FIRST_TIME_RIGHT_ART.md`

## 5. The look holds

- [ ] Figure and set rules as the kit defines them (one filled silhouette, three planes); nothing raised
      or lowered to let this film through.
- [ ] Palette and cast locks respected; on the سر الإشراق lane, any woman in any frame is veiled, in
      modest loose clothing, a frame without it is rejected, not fixed afterwards.
- [ ] Closa lane: animation in every shot, longest still inside `closa.max_still_s`, motion reset as the
      rules say.
  → `skills/character-design/`, `skills/costume-and-wardrobe/`, `skills/closa-animation-only/`

## 6. Arabic on screen, and Arabic spoken

- [ ] Every caption string checked against the font it will render in: no missing glyph, no tofu box, no
      presentation-form codepoints, RTL words-only, nothing split by letters.
      `python3 skills/arabic-video-typography/scripts/check_glyphs.py <font.ttf> --file <captions.txt>`
- [ ] Text inside the safe zone the rules declare; caption block clear of the platform UI band.
- [ ] Voice: Egyptian, natural, no pitch-shift; transcribe-back read against the script; the Arabic gate
      is a veto, not a deduction.
  → `skills/arabic-video-typography/`, `skills/platform-text-safe-zones/`,
  `skills/arabic-ai-voice-pronunciation/`, `skills/egyptian-golden-announcer-voice/`

## 7. Sound

- [ ] The lane's music rule honoured: Closa stickman and the values lane are music-free unless the owner
      ordered a score for this film.
      The سر الإشراق lane runs **no music at all**, and a nasheed there runs only when it is the
      owner's own or its rights are confirmed, never under a recitation.
- [ ] Loudness and true peak inside the floor `skills/gate_rules.src.json` declares; measured, not assumed.
- [ ] SFX ledger complete with licences; every transition declares an intentional SFX or a deliberate
      silence with a reason. A missing declaration is a QC fail.
  → `skills/sound-library-sfx/`, `skills/sound-and-music/`, `skills/audio-synthesis-foley/`

## 8. The score is recorded

- [ ] Analyzer AFTER run on the final file; score, interval and verdict in the publish report. BEFORE
      score from the script/packaging stage on record beside it.
- [ ] **Report-only until calibrated.** The AFTER score does not stop an upload. It stops one only for
      garbled Arabic/tofu or a real error (corrupt file, wrong channel, duplicate, unfixable package).
      That is the owner's decision of 2026-12-20 and it changes only when he changes it.
  → `skills/virality-score-gate/`, `tools/virality-analyzer/`

## 9. Upload integrity

- [ ] The right channel and account, verified on screen before the file is attached.
- [ ] Duplicate check done; AI-content disclosure set where the platform asks; visibility and schedule as
      ordered.
- [ ] The file plays fully: duration, resolution, fps, audio present; a plain path for browser attach (no
      symlink); size inside the attach limit.
  → `skills/marketing-and-distribution/`

## 10. The report

- [ ] Publish report names the link, the channel, the score with its interval, the skills used by name,
      the thumbnail and pinned-comment outcome, and any blocker verbatim. **No link means not published.**
- [ ] One row added to `docs/CALIBRATION_LOG.md`, with 48 h and 7 d to be filled from analytics, never
      from memory.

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
