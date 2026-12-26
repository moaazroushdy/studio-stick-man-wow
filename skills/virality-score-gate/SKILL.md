---
name: virality-score-gate
description: The numeric score on a film, before and after render, one 0-100 score with an interval, a PASS/FIX/REJECT verdict, and ranked one-lever fixes, from the analyzer vendored in tools/virality-analyzer/. Load it at the script/packaging lock (BEFORE) and on the final mp4 (AFTER), and again after publish to calibrate. It measures execution as a proxy; it does not replace gate.py's source-parity gate, and it never lowers a rule.
---

# Virality score gate (بوابة الدرجة)

The studio already refuses a film that does not measure up to its source (`gate.py`, `build/score.py`).
This gate asks a different question, on a different axis: **would a stranger in the feed stop, stay and
pass it on?** It answers with one number, an interval around it, a verdict, and the one lever to change
next. It is a proxy built from the encoded file, not a promise, and not a substitute for the gate.

**What it is not.** It cannot see the source profile, the figure, the bright-run rule, the palette lock,
the Arabic, the wardrobe, or whether the film is music-free. Those are the repo's rules and they outrank
any score. A film at 88 that breaks a lane rule is still refused; a film at 61 that clears every rule is
still the film we ship, with the score recorded.

## Run it

From the repo root:

```bash
cd tools/virality-analyzer

# BEFORE: after the title, thumbnail concept and script exist, before any render or generation spend
python3 -m virality analyze --script <script.txt> --title "<title>" \
  --thumb-text "<=4 words>" --platform shorts --out <package>/before/

# AFTER: on the final mp4, with the real title, thumbnail and transcript
python3 -m virality analyze out/<film>_ar.mp4 --title "<title>" \
  --thumbnail <thumb.png> --thumb-text "<hook>" --transcript <captions.srt> \
  --platform shorts --out <package>/after/

# variant tournament: rank the candidates instead of arguing about them
python3 -m virality analyze a.mp4 b.mp4 c.mp4 --title "<title>"

# real retention from a Studio export
python3 -m virality analyze out/<film>.mp4 --title "<title>" --retention-csv retention.csv
```

Stdlib plus ffmpeg/ffprobe. No API key, no upload, no network. `--out` writes `report.md`,
`report.json`, `dashboard.html` and a contact sheet beside the film package.

**Exit code is the verdict:** `0` pass (>=75), `2` fix (60–74), `3` reject (<60). Garbled Arabic
(`--arabic-garbled`) forces a reject at any score.

## What it measures

Eleven dimensions, frozen weights summing to 100, minus stacked penalties:

| dimension | weight | read from |
|---|---:|---|
| first_frame | 10 | Frame 0 brightness, contrast, black fraction |
| hook_text_0_3s | 15 | the **written** hook: a feeling named in it, a question or a number, plus first-3s contrast. The film's visual hook is measured beside it and scores nothing |
| retention_architecture | 15 | how much of the film the script covers, and the questions it asks. Resets, sustain and peak are printed for the record and score nothing |
| emotion_words | 0 | **a word list, not a feeling.** Prints the words it matched. Weight 0 in every lane: nothing in this program reads a script's feeling |
| story_clarity_density | 10 | words/sec band, questions, numbers, filler |
| shareability | 10 | emotion + direct address + curiosity |
| comment_worthiness | 5 | spoken questions, closing question |
| packaging_title_thumbnail | 10 | title length 35–50, curiosity, number, thumbnail contrast, title/thumb duplication |
| pacing_sound | 5 | loudness, clipping, longest silence |
| platform_fit | 5 | aspect, duration against the platform |
| originality_context | 5 | **proxy default 6/10, you judge it, and say so** |

Penalties stack: near-black first frame, weak hook, dead zone, late peak, filler opening, long silence,
thumbnail text duplicating the title. There is no penalty for a word list finding nothing: that penalty
charged a script 10 points of 100 for not containing one of thirty words (removed 2026-12-26). Output
also carries a `hook_text_0_100`, a `visual_hook` block (cuts in the first 3s, first cut, mean frame
change - measured, not scored), a `sustain_0_100`, an RSC sub-score, and a viral-probability interval
capped at 35%.

Every dimension also carries `reads` and `does_not_read`, and the report prints both under the table.
A number whose label is wider than its input is a number that gets trusted for the wrong thing.

## How to use a verdict

1. **BEFORE, at the script and packaging lock.** Read the ranked fixes, change the top lever only,
   re-score, keep the change only if the gain beats noise (~3 points) and no hard gate regresses.
   Record the score and the levers in the film's brief. Target >=75; 60–74 is the fix loop; below 60
   redesign the premise or the packaging instead of rendering it.
2. **AFTER, on the final file.** Same levers, max three final-whole rounds. Look at the contact sheet
   yourself: the score does not replace the cold read, and `originality_context` is yours to judge.
3. **Never a point promise.** Report the interval, e.g. "74 (68–80), viral probability 12–20%".

## Owner decision this gate runs under

The AFTER score is **reported, not a stop**, until the analyzer is calibrated on published films in this
repo. It stops an upload only for garbled Arabic / tofu text or a real error (corrupt file, wrong
channel, duplicate, unfixable package). That decision is the owner's, from 2026-12-20, and it is recorded
in `docs/PRE_PUBLISH_CHECKLIST.md`. A score is never a reason to overrule a rule; a low score is a reason
to look.

## Calibration: the gate earns its weights

One row per published film in `docs/CALIBRATION_LOG.md`: BEFORE score, AFTER score, interval, then 48 h
and 7 d reality (views, stayed/VVSA, APV, subs, shares). Weights move only on measured evidence above
the sample floor (>=500 views), one lever at a time. Below the floor, write "below sample floor, no
conclusion" and leave the weights alone.

## What the score cannot see, stated plainly

- It reads pixels and words. It cannot see a hijab rule, a music rule, a wardrobe lock, a lane identity,
  or whether the promise the title makes is the promise the film pays. Those are checked by the skills
  that own them and by `gate.py`.
- With no transcript the text dimensions fall back to title and description, and the interval widens.
  Say so when reporting.
- Script mode has no frames: visual dimensions are declared-plan proxies, measured for real only at the
  AFTER gate.
- **The title is an input, so the score moves when the title moves.** Record the exact title scored.
- `originality_context` is a fixed 6/10 unless you judge it. Judging it silently as 9 is how a weak film
  passes.
- The analyzer's own `SKILL.md` routes adjacent jobs to `vendor/*` trees that are **not in this repo**.
  Treat those paths as absent; use this repo's skills instead (`search-demand`, `hook-taxonomy-mandatory`,
  `viral-thumbnail-design`).

## Overlaps, and who wins

- `skills/viral-video-analyzer/`, reverse-engineers a *reference* video into frames, transcript and
  evidence. Different job: it takes a film apart, this one scores ours. It wins on teardown.
- `skills/viral-probability-gate/`, the discipline of never promising virality, and the interval
  language. It wins on wording and on any claim about odds.
- `gate.py`, `build/score.py`, `skills/qa-gate/`, the source-parity gate on the encoded file. They win,
  always. This gate adds a reading; it does not clear a film.
- `skills/pairwise-qa-gate/`, blind pairwise judgement between two candidates. Use it for the choice;
  use this gate for the number.

## Bounded Hill-Climb Contract

- **Candidates:** score the same film only after one declared lever changed, hook, packaging, retention
  architecture, audio, platform fit. Never several at once.
- **Objective (frozen before scoring):** the analyzer's own score, with its interval, on a fixed title
  and platform. Hard gates: Arabic/tofu, lane rules, `gate.py`.
- **Budget:** micro = 3 candidates, 1 refinement + 1 final round; standard = 5–8 screened, max 2 rounds
  per stage and max 3 final-whole; deep only by explicit owner order.
- **Evidence:** `report.md`/`report.json` per round, the contact sheet looked at, the title recorded.
- **Stop:** target reached, two no-keep rounds, gain inside the interval's noise, or budget spent.
- **Ledger:** the round, the lever, both scores, the keep/revert decision, and the next hypothesis go in
  `docs/hill-climb-ledger.md`; the published outcome goes in `docs/CALIBRATION_LOG.md`.
