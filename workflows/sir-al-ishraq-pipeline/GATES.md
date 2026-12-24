# The gates: سر الإشراق

Thirteen gates, `IS-0` to `IS-12`. Each one measures an artifact and returns a number or a refusal.
None of them asserts. The prefix is deliberate: the studio's Closa gates are `G0`-`G8`, and a second
pipeline reusing those letters is how two gates end up sharing one name (see the gate-letter-collision
entry in `INDEX.json`).

The command for every gate is one call to [`ishraq_gate.py`](ishraq_gate.py) with a `--stage`. Exit 0
is a pass, 1 is a refusal with the reason on the line, 2 is "I cannot check this", which is not a pass.

**Where the film lives.** The spec and every artifact live in the repository; the encoded film may
live outside it, on the machine that rendered it. That is allowed on one condition: the file the gate
measures exists and its path is recorded in `render.artifact_path`, or passed with `--mp4`. A path
that is not recorded is a film the gate cannot measure, and that is a refusal, not a skip.

| gate | stage | owner | measures | command |
| --- | --- | --- | --- | --- |
| IS-0 | IS-0 | development-producer | lane, channel, film, date, slot, engine | `ishraq_gate.py <spec> --stage brief` |
| IS-1 | IS-1 | development-producer | the post, the time it was read, one meaning | `... --stage source` |
| IS-2 | IS-2 | screenwriter | one idea, a labelled story, beats that change something | `... --stage story` |
| IS-3 | IS-3 | marketing-manager | the declared hook, the cold open, the payoff order | `... --stage hook` |
| IS-4 | IS-4 | screenwriter | sentences, words, characters, dwell, card windows | `... --stage script` |
| IS-5 | IS-5 | treatment-writer | the Mushaf text, the recitation, the credit, the duck | `... --stage verse` |
| IS-6 | IS-6 | director | one frame per caption, a declared hijab on every frame with a woman | `... --stage frames` |
| IS-7 | IS-7 | lighting-render | the encoded file's duration, shape and rate | `... --stage render --mp4 out/<film>.mp4` |
| IS-8 | IS-8 | mixer | no music, the reverb bands, the nasheed conditions, loudness and peak | `... --stage sound` |
| IS-8 (vo) | IS-8 | mixer | every voiced line transcribed and matched against its text, negation included | `... --stage vo` |
| IS-9 | IS-9 | editor | the glyph check, the three text boxes against the lane bands and the platform box, the sync tolerance | `... --stage edit` |
| IS-10 | IS-10 | assistant-editor | every earlier gate, the channel score against its own record, and the analyzer's number recorded beside it | `... --stage verdict --mp4 <film> --record out/<film>.ishraq.json` |
| IS-11 | IS-11 | social-content-maker | one attempt, the right channel, the URL read back | `... --stage publish` |
| IS-12 | IS-12 | first-ad | the 24 h and 48 h reads, the decision, the lesson's home | `... --stage measure` |

## IS-0 - the brief exists before the film does

**Measures:** `lane.lane`, `lane.channel`, `lane.film`, `lane.date`, `lane.slot`, and
`engine.kind` in `local-render` or `flow`. A `flow` engine must carry a credits plan.

**Pass:** every field present, the lane id is `ishraq`, the engine is one of the two.

**Catches:** a film that starts before anyone wrote down what it is, and a render lane chosen after
the credits were already spent.

## IS-1 - the source is a post, not a memory

**Measures:** `source.site_post_url` (must be a URL), `source.fetched_at`, `source.meaning`.

**Pass:** all three present.

**Catches:** the film built on a topic somebody remembered. The owner's rule is that the source is
always the site; a film whose source is a feeling is a film with no source.

## IS-2 - one idea, and a story that is labelled

**Measures:** `idea.count == 1`, a one-line idea, `story.kind` in `true` / `illustrative`,
`story.source_url` when the story is true, at least three beats, every beat declaring what changes,
an `emotion_sheet`, and `rehook_pct` between 40 and 60.

**Pass:** all of the above.

**Catches:** two half-ideas in one film, an invented story presented as real, a story with no turn,
and a beat that changes nothing, which is the beat a viewer leaves on.

## IS-3 - the hook is declared before the script

**Measures:** hook types, source scene, `cold_open: true`, frame-0 text against the four-word
ceiling, first line, first sound, open question, stakes, and the two payoff times in order inside the
film's duration.

**Pass:** every field, four words or fewer on frame 0, partial payoff before full payoff, full payoff
inside the film.

**Catches:** a film that opens on a definition, a greeting or a title, and a promise the film never
pays.

## IS-4 - captions are sentences, and they fit

**Measures:** sentences per card (one or two, the owner's words), words, characters, dwell time, and
that no card starts inside the card before it. A card marked `is_verse` is exempt from the sentence,
word and character ceilings and instead must cover its recitation window, because a verse may not be
split or reworded.

**Pass:** inside the `ishraq.caption_*` bands, or a verse card that covers its recitation.

**Catches:** a card that is a paragraph, a card that leaves before it can be read, a card written as
a word-group when the owner asked for sentences, and a verse chopped to fit a caption limit.

## IS-5 - the verse is the Mushaf, and the credit is earned

**Measures:** the caption text against `verse.json`'s `text_uthmani`, character for character; the
evidence file's reference, source URL and fetch time; the recitation file's sha256 against the file on
disk; the credit string against `ishraq.verse_credit`; the duck depth; the absence of any filter on
the recitation; a window for every verse; and, for a hadith, text, source, URL and grading.

**Pass:** all of the above, with no filter keys and a duck of at least 12 dB.

**Catches:** an ayah shown in ordinary spelling, a credit for a recitation that is not in the film, a
recitation that was stretched or looped to fit a slot, and a hadith with no source.

**Refusal this gate exists for:** a credit line is a claim that a specific reciter's voice is in the
film. With no verified file behind it, the claim is false, and the gate refuses it as false rather
than as a style problem.

## IS-6 - every frame with a woman is veiled, and every sentence has a frame

**Measures:** every caption id appears in at least one frame; every frame declares `women`; a frame
with `women > 0` declares `hijab: "verified"` and `modest_clothing: true`.

**Pass:** all of the above.

**Catches:** the frame the contact sheet was too small to catch, and a sentence left with no picture.
The gate reads the declaration; the eye reads the contact sheet. Both are required, and the gate says
so rather than pretending it saw the pixels.

## IS-7 - the render probes correctly

**Measures:** with `--mp4`, ffprobe: duration against `ishraq.duration_s`, width and height against
the delivery rule, fps against the delivery rule, and the file's duration against the spec's own.

**Pass:** 1080x1920, 30 fps, duration inside 15 to 59 seconds, agreeing with the spec.

**Catches:** a film that ships at the wrong shape, and a re-render that quietly changed the length
after the sound was mixed against it.

## IS-8 - no music, light reverb, and the nasheed's two conditions

**Measures:** `audio.music` empty; a reverb block inside the wet, decay and pre-delay bands and
applied to narration only; no nasheed window overlapping a recitation window; a nasheed's licence
owner in `moaz` / `licensed` with proof and, when licensed, a source URL; no narration window over a
recitation; integrated loudness and true peak inside the lane's band.

**Pass:** all of the above.

**Catches:** a bed under a recitation, a reverb that turns the narrator into a room, a nasheed with no
rights behind it, and a master louder than the lane actually ships.

## IS-8 (vo) - the transcript is the judge, not how the audio sounds

**Measures:** every entry in `audio.lines[]` for `text`, `wav`, `transcript` and `transcribed_at`.
Narration lines are compared word by word after normalisation (diacritics, punctuation and the
alef/hamza/ya forms out of the way): a missing intended word, an extra word, or a flipped negation
refuses the line. A `verse` or `hadith` line is compared letter for letter and any difference stops
the film for the owner.

**Pass:** every line transcribed and matched, with the verse and hadith lines exact.

**Catches:** a line the model mispronounced while it sounded fine, and the specific case this gate
exists for - «قال آه» recorded as «قال لا», where the meaning is inverted and nothing mechanical in
the film would have noticed.

### The archive was migrated on 2026-12-22, on a local archive that is not in this repo

`migrate_audio_lines.py` gave the old specs an `audio.lines[]` block from transcripts that were actually
produced (`tools read` on each wav), never from memory. It was run once against the producer's local
archive of 59 specs, which lives outside this repo, so no count from that run is recorded here: a number
nobody can open is not documentation.

- The migration never edits a film's text. A line that does not match is marked and left refused.
- `legacy_matched` and `legacy_mismatch` are REPORT LABELS. They print in the log and they decide nothing:
  the `vo` gate compares every line it is given, and a line it cannot compare - no text, no transcript -
  is refused with "فرّغ السطر أو صلّح السكربت". No field in a spec buys a pass.
- The archive has no per-line mapping between a wav and a line of a script, and most per-line wavs are
  gone - only the assembled track survives - so the migration compares the film's whole narration against
  the film's whole script, spaces out, because a word-level comparison of a machine transcript against a
  written script drowns in tokenisation noise («وما فيش» against «ومفيش»).

## IS-9 - the Arabic survives its own font, and the text sits where it was placed

**Measures:** three things about the text, and one about time.

1. `typography.glyph_check.pass` true, with the command and the time it ran, and the font named.
2. `typography.boxes`: the film's own text boxes as an artifact, one `{name, x, y, w, h}` each, with
   `hook`, `face` and `caption` all present. A film with no hook box is refused by name, because the
   hook is a box that can be measured and a hook that was never placed cannot be.
3. Those boxes against the lane's three bands (`ishraq.hook_box_y` 300-560, `ishraq.face_box_y`
   560-900, `ishraq.caption_box_y` 990-1240), against the text column (`ishraq.text_column_x`
   140-760), against `ishraq.caption_bottom_max_px`, against each other (the caption may not climb
   into the eye line), and against the platform safe zone by running
   `skills/platform-text-safe-zones/qc_safe_zones.py` on the same boxes.
4. `edit.sync_tolerance_ms` declared.

**Pass:** every box inside its band, every box inside the platform box, the glyph check green.

**Catches:** a tofu box, a caption under the platform UI, a caption that climbs into the face, a box
that drifts into the right rail, and the film that shipped with no hook text at all.

**Why it runs here and not at the plan:** the boxes are recorded by the stage that drew them, and this
gate measures the artifact, not the intention. The bands are the wider, documented ones from
`skills/platform-text-safe-zones`; a hook built to the tighter 300-420 chip band sits inside 300-560
and still passes.

## IS-10 - the film clears the lane, on the channel's own number

**Two scores, because the channel and this repository do not measure with the same instrument.** The
proof is in the channel's own published films: q58 reads 88.0 on the channel scorer and 35.2 REJECT on
`tools/virality-analyzer`; q57 reads 86.4 and 40.3. One floor copied across those two scales refuses
every film that works, which is exactly what happened on 2026-12-22 before this split.

**`score.channel` governs.** `{value, scorer, record}`: the number, the scorer that produced it, and
the path to the file that scorer wrote. The scorer lives with the channel's producer, not in this
repo, so the gate does not re-run it; it reads the record and refuses when the number in the spec is
not the number in the record, when the record is missing, or when the scorer is not named. The floor
is `ishraq.score_floor`, 78.

**The lane is named, never defaulted.** The analyzer's own default lane is `general`, and a film scored
on a rubric nobody chose is not a record of anything: on 2026-12-24 the same input read 75.5 PASS in the
`sales` lane and 73.3 FIX in `general`. This lane asks for `motivation` (feeling is the point, so emotion
stays a gate), sends it on every call, and refuses a report that comes back scored under another lane.

**`score.virality` is recorded, never governing.** The gate runs
`python3 -m virality analyze <film> --title <title> --platform shorts --lane motivation --transcript <srt>` from
`tools/virality-analyzer` on the encoded file, and writes the score, its verdict, its interval and the
report's path into the verdict record. The transcript is built from the film's own captions, because
the analyzer says plainly that without one the text dimensions fall back to the title and the interval
widens, and a number measured that way is weaker than the film it describes. If the analyzer cannot run,
that is recorded as a note and the channel score still governs; the number is not a veto, so its
absence is not a veto either.

**The analyzer's floor is not set yet.** `ishraq.virality_floor_after_films` is 10: no floor is drawn
on that scale before ten published films carry both numbers, because a floor from two numbers is a
guess wearing a measurement's clothes. `ishraq.virality_gate` is `recorded_only`, and the gate refuses
to run if anyone flips it without a calibration behind the flip.

**Pass:** every gate from IS-0 to IS-9 again; `score.channel` present, its scorer named, its record
present and carrying the same number; that number at or above 78. The analyzer's number is written
down whatever it says.

**Refuses:** a missing film file, a channel score with no record behind it, a record that does not
carry the declared number, a channel score under the floor, and a virality gate set to anything but
recorded-only.

`--record out/<film>.ishraq.json` writes the verdict with both numbers, the analyzer's interval and its
report path, so the publish report can show which instrument said what.

## IS-11 - one attempt, on the right channel

**Measures:** `publish.url`, `publish.video_id` (read from that URL and refused when it does not match
it - it is the one key a film's score and its 24-hour reading can be joined on, because a title is
retyped, a file name is local and the publish order moves), `publish.visibility`, `publish.checked_on_screen`, and
`publish.attempts == 1`.

**Pass:** all four.

**Catches:** a second upload attempt on a file that stalled (which is how a duplicate is born), a
publish forced past the content check, and a film posted to the wrong channel.

## IS-12 - measured, and the lesson has a home

**Measures:** the 24 h and 48 h reads, a decision in `SEQUEL` / `REWORK` / `KILL` / `INCONCLUSIVE`,
and a `lesson_home` that is a file in this repo.

**Pass:** all of the above.

**Catches:** a film that shipped and taught nobody anything, and a lesson filed in a skill that does
not own this channel.

<!-- text-placement-reel-2026-12-21 -->
**Known false positive (2026-12-22):** the local scorer's frame text detector reads a bright sky in the top band as text; the highest drawn element sits at y822, 534px below it.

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
