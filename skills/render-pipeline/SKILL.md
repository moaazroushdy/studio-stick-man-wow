---
name: render-pipeline
description: Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing or fixing the build code, when the render is slow, or when a frame does not match the plan. It owns the code path from timeline.json to film.mp4.
---

# Render pipeline

The picture is a function of time. Any frame renders alone, in any order, and the same timeline always produces the same file. Everything else is built around that property.

Contributes to studio-standard: gate G5, factors D1-D4, T1-T7.

## 1. What this machine can do

No GPU, one core, ~2GB RAM. That rules out model-generated video and rules in:

- **Python + Pillow** for frames. PIL 12 with libraqm renders Arabic correctly (shaping and RTL). numpy for anything numeric.
- **ffmpeg 8** for encode, audio mix, loudness normalisation, contact sheets.
- **Noto Sans Arabic** (Black/Bold/Regular) for type. One family, two weights.

A 30-second 1080x1920 film at 30fps is 900 frames; PIL draws them in well under a minute if the scenes are vector-ish.

## 2. The frame function

```python
def frame(t: float) -> Image.Image:
    # pure function of t: no wall clock, no unseeded random, no state from the last frame
    img = base()
    for layer in layers_at(t):
        layer.draw(img, t)
    return img
```

Rules:

- No `time.time()`, no `random.random()` without a seed derived from `t`.
- Every element's position is a function of `t`, not of a delta applied last frame. That is what makes it deterministic and re-renderable.
- One `ease()` helper, used everywhere: cubic in/out, out-back, in-cubic. No linear travel.
- Draw order is the layer list. Painter's algorithm, explicit.

## 3. The timeline

One JSON drives everything:

```json
{
  "duration": 32.0, "fps": 30, "size": [1080, 1920],
  "shots": [{"id": "hook", "t0": 0.0, "t1": 2.4, "camera": {"from": [1.0, 0, 0], "to": [1.08, -20, -10]}}],
  "captions": [{"t0": 0.3, "t1": 2.2, "text": "حدث واحد بايظ", "em": "بايظ"}],
  "cues": [{"t": 0.85, "id": "clank", "gain": -8}],
  "music": {"id": "bgm-x", "gain": -20}
}
```

The captions and the cues are read by the picture, the audio mix and the QA checks. Nothing is timed twice by hand.

## 4. Captions, in Arabic

- Draw with `ImageDraw.text(..., direction="rtl", language="ar", features=["kern","liga"])` and a Noto Sans Arabic weight.
- One semantic line at a time; wrap on meaning, never on character count.
- Size: 58-72px at 1080 wide for a two-line caption; 42px is the floor, not the target.
- Backing: a solid plate or a strong scrim, so contrast is measurable and stable over any picture.
- Emphasis: one word in the accent colour, chosen in the script, never randomly.
- Keep captions out of the bottom 300px only if platform UI needs it; in a vertical explainer the caption band at y=1450-1650 is safe and readable.

## 5. Encode and mux

```bash
ffmpeg -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - \
  -i mix.wav \
  -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -movflags +faststart \
  -c:a aac -b:a 192k -shortest out/film.mp4
```

- Frames piped as raw video: no PNG sequence on disk, no disk churn.
- Audio normalised in the mix step, not here: two-pass `loudnorm` to -14 LUFS, true peak -1.5.
- Grain, if any, added in ffmpeg (`noise=alls=6:allf=t`), never drawn per frame.
- `-shortest` so picture and sound end together; verify with ffprobe afterwards.

## 6. Review artifacts

- `out/contact.jpg`: every 0.5s tiled into one sheet, plus the first 12 frames at 0.1s for the hook.
- Frame hashes for determinism: render frame 240 twice, compare.
- A `build.log` with duration, frame count, encode time, and the loudnorm numbers.

## 7. Your check

- Same timeline renders identical frames (hash check).
- No black frame, no frozen tail (blackdetect, freezedetect).
- Arabic shapes correctly: no disconnected letters, no reversed punctuation.
- Caption contrast measured on the encoded frame, ≥4.5:1.
- Duration matches the timeline within one frame; audio and video end together.
- File plays on a phone: H.264, yuv420p, faststart, 1080x1920.

Hands film.mp4, contact.jpg and the build log to qa-gate.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **render-pipeline** — Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing or fixing the build code, when the render is slow, or when a frame doe
- **Candidates:** generate diverse text/script candidates differing by angle, wording, structure, rhythm, typography, and call to action; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** clarity 30, audience fit 25, retention/persuasion 20, correctness 15, readability/safe-zone fit 10.
- **Hard gates:** correct Arabic shaping/RTL; selective tashkeel only; no broken glyphs; claims truthful; text inside safe zones.
- **Evidence:** rendered-frame glyph check, read-aloud/transcribe-back where spoken, safe-zone overlay, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check words with visuals, voice, timing, and platform overlays together; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.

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
