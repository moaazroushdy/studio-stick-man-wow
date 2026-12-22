# The سر الإشراق pipeline

The dawah channel's own line: thirteen stages, thirteen gates, one owner per stage, one artifact per
stage. It is separate from the Closa line on purpose. The owner's order on 2026-12-21 was that this
channel gets its own skill and its own pipeline, and that any later change to the channel is made
here, not in `workflows/studio-pipeline/`.

- Machine-readable copy: [`pipeline.json`](pipeline.json)
- Gate detail: [`GATES.md`](GATES.md)
- The channel contract, including which repo each stage comes from and which rule wins where two
  repos disagree: [`skills/sir-al-ishraq/SKILL.md`](../../skills/sir-al-ishraq/SKILL.md)
- The gate itself: [`ishraq_gate.py`](ishraq_gate.py)
- A spec to copy per film: [`templates/film.spec.template.json`](templates/film.spec.template.json)

## Three rules that bind this line

1. **The repository is the only shared layer.** A stage that does not write its artifact into the repo
   did not happen, and the next role does not start.
2. **A check that cannot run is not a pass, and a number with nothing behind it is not a verdict.**
   `ishraq_gate.py` exits 2 and names the rule id when the library is missing a rule, and refuses the
   film when a file it has to measure is not there. IS-10 refuses on the channel's own score, checked
   against the record that scorer wrote, and records the repository analyzer's number beside it without
   letting it govern: the two instruments disagree by design (q58 is 88.0 on the channel, 35.2 on the
   analyzer), so the analyzer's floor waits for ten published films to calibrate against.
3. **The channel's four vetoes outrank every repo this line is built from**: the verse text
   character-for-character, no sung voice under a recitation, the glyph check on every Arabic line,
   and a declared hijab on every frame with a woman in it.

## The day

| | |
| --- | --- |
| films per day | 3 (owner order 2026-12-06, reaffirmed 2026-12-11) |
| slots | 12:15, 17:00, 21:00 (Africa/Cairo), from the plan recorded on 2026-12-06 |
| a slot is finished when | the film has a gate verdict, not when the render starts |
| a slot that cannot finish | is recorded as refused, with the gate and the number that stopped it |
| the day is complete when | three slots hold a verdict, or three refusals hold a number |

The slate is the record of what actually ran, and it is the honest one: the last published day
(2026-12-21) ran 07:30, 11:35 and 17:00. A slot that moves is recorded there with the number that
moved it. The pipeline does not quietly rewrite the table.

## The stages

| # | stage | owner | artifact | gate |
| --- | --- | --- | --- | --- |
| IS-0 | brief and lane declaration | development-producer | `build/ishraq/<film>.spec.json` | IS-0 |
| IS-1 | source and demand | development-producer | the same spec, `source` block | IS-1 |
| IS-2 | idea and story | screenwriter | the same spec, `idea` and `story` | IS-2 |
| IS-3 | declared hook and packaging lock | marketing-manager | the same spec, `hook` and `packaging` | IS-3 |
| IS-4 | script and captions | screenwriter | the same spec, `captions` | IS-4 |
| IS-5 | verse, hadith and recitation evidence | treatment-writer | `assets/verses/<SSSAAA>.json` + `verses`, `hadith` | IS-5 |
| IS-6 | frames, wardrobe and hijab | director | `build/frames/<film>/frames.json` + `frames` | IS-6 |
| IS-7 | render | lighting-render | `out/<film>.mp4` | IS-7 |
| IS-8 | sound | mixer | `out/<film>.mix.json`, `CREDITS.md` | IS-8 |
| IS-9 | edit and burned captions | editor | `out/<film>_contact.jpg`, `out/<film>_captions.json` | IS-9 |
| IS-10 | gate and score | assistant-editor | `out/<film>.ishraq.json` (verdict, measured score, interval, analyzer report path) | IS-10 |
| IS-11 | publish | social-content-maker | the spec, `publish` block | IS-11 |
| IS-12 | measure and learn | first-ad | `docs/CALIBRATION_LOG.md` + `measure` | IS-12 |

Stages IS-2 to IS-6 run in order, not in parallel: the verse evidence decides what the frames may
show, and the frames decide what the sound is mixed against. Nothing skips: a film that arrives at
IS-10 without a passed IS-5 is sent back, not scored.

## Running a film

```bash
# one stage at a time, which is how the gates are written
python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/q70.spec.json --stage brief
python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/q70.spec.json --stage verse
python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/q70.spec.json --stage frames

# the whole film, which needs the encoded file because the render gate is not optional.
# --mp4 wins; without it the gate reads render.artifact_path from the spec. A film it cannot find is
# a refusal, not a skip.
python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/q70.spec.json --mp4 /path/to/q70.mp4

# the verdict, with the measured score written down beside the film
python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/q70.spec.json \
    --stage verdict --mp4 /path/to/q70.mp4 --record out/q70.ishraq.json

# the line's own definition, checked against the repo
python3 workflows/studio-pipeline/check_pipeline.py --pipeline workflows/sir-al-ishraq-pipeline/pipeline.json
```

## Where the film lives

The spec and every artifact live in the repository, because the repository is the only shared layer.
The encoded film does not have to: it is often rendered on another machine or in a directory that is
not tracked. The line allows that on one condition, and it is the condition that matters: the file the
gate measures exists, and its path is in `render.artifact_path` in the spec or passed with `--mp4`.

## What this line does not do

- It does not publish a film the owner has not been told about, and it does not publish a film under
  the floor of 78 to fill a slot.
- It does not lower a rule to let a film through. If a rule is wrong for this lane, it changes in
  `skills/gate_rules.src.json` with its reason and its date, and the change shows up in the library
  digest.
- It does not run music, and it does not run a nasheed whose rights are unconfirmed.
- It does not fix a wardrobe problem after the render.
- It does not touch the Closa line. A change to `workflows/studio-pipeline/pipeline.json` is a change
  to another channel's contract.

## Where the numbers live

Every threshold this line reads is in `skills/gate_rules.src.json` under the `ishraq.` prefix and is
compiled into `skills/rules.json`. The gate refuses to run when one is missing, so a lane rule that
was deleted shows up as a hard stop rather than a quiet default.

| rule | value | who set it |
| --- | --- | --- |
| `ishraq.caption_max_sentences` | 2 | owner, voice note 2026-12-21 |
| `ishraq.music_allowed` | false | owner, 2026-12-05 |
| `ishraq.nasheed_allowed` | licence_only | owner, voice note 2026-12-21 |
| `ishraq.nasheed_under_recitation` | false | owner, voice note 2026-12-21 |
| `ishraq.hijab_every_frame` | true | standing channel rule since 2026-12-11 |
| `ishraq.verse_duck_db_min` | 12 dB | `skills/quran-and-hadith` §4 |
| `ishraq.reverb_wet_db` | -24 to -14 dB | the owner's "light reverb", made measurable |
| `ishraq.lufs` | -17.0 to -15.5 LUFS | measured on q23 (-16.4) and q29 (-16.3) |
| `ishraq.score_floor` | 78 | the producer's publish floor, applied to the channel scorer only |
| `ishraq.virality_gate` | recorded_only | the analyzer's number is written down, not refused on, until calibrated |
| `ishraq.virality_floor_after_films` | 10 | no floor on the analyzer's scale before ten published films carry both numbers |
| `ishraq.text_column_x` | 140 to 760 | the same order, the lane's text column |
| `ishraq.hook_box_y` | 300 to 420 | owner order 2026-12-21, the hook pill at the top |
| `ishraq.hook_box_y_two_line` | 300 to 560 | the same order, when a film declares `two_line` |
| `ishraq.eye_line_y` | 640 | the same order, the eye-line lock |
| `ishraq.eye_line_tolerance_px` | 20 | the same order, the lock's tolerance |
| `ishraq.caption_box_y` | 990 to 1240 | the same order, the caption in the lower middle |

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
