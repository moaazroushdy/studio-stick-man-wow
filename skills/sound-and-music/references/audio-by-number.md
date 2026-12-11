# Audio by number

The relationship between voice and bed, stated as technique first and numbers second, because our
own numbers do not exist yet.

## 1. What we have measured

- Every film this studio has shipped mixes to -14.0 LUFS integrated with peak at or below -1.5 dBFS,
  and the gate refuses clipping above 0.0 clipped share. That is measured on our own encodes.
- The reference film for the drawing lane (`jpj3u8o8pv0`) measures `silent_share 1.0`: its own
  audio track is silent. A music-only film is inside the lane, not a defect.

## 2. What we have not measured

We have no measured relationship between voice and bed, because no film of ours has shipped with a
voice-over yet. The figures commonly quoted for this (voice a fixed number of dB above the bed, a
bed band in dBFS, a carve around 2.5 kHz, a voice level ceiling) are **borrowed and unverified**.
They are recorded here as hypotheses to test, not as rules, and no gate threshold is derived from
them until we measure our own.

## 3. The technique (no numbers needed)

1. **Carve the bed where the voice lives.** Cut the bed in the voice's intelligibility band rather
   than turning the whole bed down. The bed keeps its weight, the words stay legible.
2. **The voice sits above the bed, always.** Check on the encoded mix, not on the timeline: solo
   each for the measurement, then listen to the sum.
3. **One bed, foley on visible actions, one deliberate silence before the turn.** Silence is the
   cheapest emphasis there is and it costs nothing.
4. **Voice never clips and never pumps.** A compressor that breathes on every word is worse than a
   quiet voice.
5. **Loudness target is the platform's, not the mix engineer's taste:** -14 LUFS integrated for
   phone playback.

## 4. How to measure it, once we have a VO film

1. Export the voice stem and the bed stem separately from `build/audio.py` (it already builds the
   mix from `music_points()` and `cues()`; add a `stems=True` path that writes both).
2. `ffmpeg -i voice.wav -af ebur128 -f null -` and the same for the bed, over the same window.
3. Record both numbers in `LISTEN.md` next to the timestamps.
4. Only then set a gate threshold, and set it from our own film, not from a survey.

## 5. LISTEN.md

Every film with sound ships a `LISTEN.md` beside the mp4. Three timestamps, minimum, each with what
to listen for and what was heard:

```markdown
# LISTEN - <film>

| Time | What to listen for | What was heard |
|---|---|---|
| 0.0-2.0 | the hook: does the first sound land with the first picture change | |
| <turn> | the silence before the turn: is it silent, or just quiet | |
| <payoff> | the accent on the payoff: does it hit the cut or lag it | |

Measured: integrated -14.0 LUFS, peak -1.5 dBFS, clipped share 0.0.
Voice/bed: not measured (no VO film yet).
```

A film with sound and no LISTEN.md is not finished, whatever the gate says.
