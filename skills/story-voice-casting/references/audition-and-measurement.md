# Audition & Measurement — الأوديشن والقياس

Companion to `../SKILL.md` §5–§6. Labels: **[measured]**,
**[rule]** inherited repo law, **[hypothesis]** prove at audition.
No audition has been run for this skill yet [untested] — this is the
protocol to run, not a report of results.

## 1. Audition pack per character

- Hardest line (verbatim script): most traps in one line — emotion
  peak, dialect traps, numbers/names, payoff word. Plus one contrast
  line (opposite emotion inside the character's range).
- Direction card per line: emotion, energy 1–5, inner state,
  body/breath, pace/pitch/volume direction, pause, ONE emphasis
  word (emotional-voice-storytelling §5) [rule].
- Treatment chain applied before judging (thought/phone/robot):
  judge what the audience hears.
- Arabic lane: display | phonetic two-column text for both lines
  [rule]; hardest line must contain dialect traps (ق/ج words,
  negation ما…ش, numbers) or it is not the hardest line.

## 2. Tournament (bounded hill-climbing micro) [rule budget]

- **3 candidates** per character, diverse by a real lever (voice/
  performer, pitch direction, pace direction, energy). Hero spoken/inner pair may
  use standard budget (5–8 screened to beam 3) — the anchor earns it.
- Same lines, same treatment, **loudness-matched to −14 LUFS**
  integrated before judging; true peak ≤−1.5 dBTP [rule]. Louder
  candidates win fake victories; matching removes the cheat.
- **Blind pairwise**: files renamed A/B/C, order randomised,
  proposer ≠ judge where feasible; owner ear breaks ties and owns
  the dialect verdict [rule].
- **Frozen objective** (declared before listening): intelligibility
  30, emotion/trait fit 25, dialect/pronunciation 20, rhythm/
  pace-fit 15, timbre-vs-profile 10 [rule weights from
  voice-casting hill-climb contract, timbre for mix at this stage].
- **Hard gates first** — fail any, out regardless of score:
  dialect veto (Gulf/fusha in Arabic lane), gender/age mismatch,
  meaning-changing pronunciation error, separation vs already-cast
  voices (§3 measured), transcribe-back failure (§4).
- **Refinement**: beam 2 → ONE lever changed (pace ±10%, pitch
  direction, energy ±1, treatment wetness) → hardest line again →
  keep only improvement above judge noise. Budget: 1 refinement +
  1 final round; stop on 2 no-keep rounds [rule].
- **Cast order**: hero spoken → hero inner → payoff characters →
  minors/reserves. Collisions move the later character (±3 st /
  ±20 wpm profile offset, or cast the runner-up); hero anchor fixed.

## 3. F0 + rate measurement method

Per candidate and again on final labelled audio:

1. **Material**: hardest line + contrast line + ≥1 more line per
   speaker (≥10s voiced total where the script allows) [hypothesis
   minimum]; final check uses all labelled lines.
2. **F0**: autocorrelation or YIN, 25 ms frames / 10 ms hop,
   voiced frames only (energy gate + periodicity/confidence gate;
   drop frames <60 Hz or >500 Hz as artefacts for adult/child cast
   [hypothesis bounds]). Convert per-frame F0 to semitones re
   100 Hz: `st = 12*log2(F0/100)`.
3. **Report per speaker**: median st (the profile number), IQR st
   (drift/flatness), plus median Hz for humans reading the ledger.
4. **Rate**: words ÷ line duration (including intra-line pauses,
   excluding leading/trailing silence), median across lines = wpm.
   Arabic lane: count spoken words in the phonetic column.
5. **Gates on measured numbers** [rule]:
   - Pairwise: |median st difference| ≥3 **or** |rate difference|
     ≥20 wpm (profile targets); measured-audio floor: median
     difference <2 st **and** rate difference <20 wpm = one voice =
     reject.
   - Flat: human voice IQR <1.5 st = flat = reject (signage/robot
     declared exception only).
   - Hero spoken pace inside declared band (~150–160 wpm); dialogue exchanges near-gapless, gag beat 8–10s [measured rhythm].
6. **Tooling honesty**: voice-casting-and-narration names
   `tools/voice_check.py`; that file was not found in this repo at
   writing time. Until it exists here, use any autocorrelation/YIN
   implementation (e.g. librosa `piptrack`/`yin`, Praat) and record
   tool + settings + version in the ledger. A check that cannot run
   is not a pass [repo law] — record "not measured" and block lock.
7. **Loudness**: integrated LUFS + true peak on audition files and
   final mix (ffmpeg `loudnorm` analysis or equivalent); final
   −14 LUFS (band −16…−12), ≤−1.5 dBTP [rule].

## 4. Transcribe-back

- ASR or a listener who has not read the script transcribes the
  hardest line cold. Pass = word-exact on names, numbers, payoff
  words; minor function-word slips logged, meaning slips = fail.
- Phone/thought/robot lines transcribe through their treatment.
- Arabic: transcribe-back checks intelligibility only; dialect
  identity (Egyptian ✓ / Gulf ✗ / fusha ✗) is a human ear verdict,
  owner final [rule]. ASR cannot pass dialect.
- Fail route: rewrite phonetic column → re-audition same candidate
  once → still failing = candidate out. Never "fix in captions".

## 5. Scoring sheet (verbatim — one per character)

```
character: ____  hardest line: "____"  contrast line: "____"
candidate | lever vs profile | intellig. /30 | trait /25 | dialect /20 |
rhythm /15 | timbre /10 | total /100 | F0 med st | F0 IQR st | rate wpm |
transcribe-back | hard gates pass? | decision keep/beam/revert
A         |                  |               |           |             |
B         |                  |               |           |             |
C         |                  |               |           |             |
refinement lever: ____  result: ____  winner: ____  judge: ____  date: ____
```

## 6. Treatment starting settings [all hypothesis — prove by ear]

| Treatment | Chain starting point | Watch-out |
|---|---|---|
| Thought/inner | HPF 80 Hz; presence +3 dB @3–5 kHz; plate reverb wet 12–18%, decay 0.5–0.8 s; +1–2 LU vs dialogue at peak | Cathedral reverb kills comedy timing; mono fold-down check |
| Phone | Band-pass 300–3400 Hz; gentle compression 2:1; light saturation | Consonants must survive transcribe-back |
| Chorus | 5–9 layers, pitch spread over grid, 30–120 ms offsets, anchor voice centred +3 dB over bed [hypothesis] | Clone-detune of one voice reads fake; anchor never buried |
| Signage/robot | Formant shift ±, band-limit 400–6000 Hz, metronomic pace, declared flat drift | Numbers digit-clear; short lines only |

Treatment never counts toward separation (SKILL §4): measure F0/rate
on the *dry* candidate for the separation gate, then judge trait fit
through the chain.
