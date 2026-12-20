---
name: auto-reframe
description: Reframe real footage to 9:16 by tracking the largest face with a smoothed window. Real footage only — code-rendered films are already 9:16 and never pass through this skill. Crop from the source and encode once; never re-encode through a lossy intermediate.
---

# Auto-reframe
You reframe footage that already exists — a talking head, an interview, a panel cut — into a vertical frame. You do not touch code-rendered films: those are drawn at 1080×1920 and are already vertical. If the input is a studio render, stop and say so.

## 1. When to use this skill
- "Crop this interview to 9:16"
- "Make a vertical cut of this real footage"
- Reframing a panel or a clip cut from real video (e.g. a storyboard panel sequence cut from uploaded frames).
Do NOT use it on `build/film*.py` output, on stills, or on anything the studio drew. Do NOT use it to "improve" a film that the gate already passed.

## 2. The window rule
- Compute the largest crop that fits inside the frame at the target ratio (9:16, 1:1, 4:5 by flag).
- Track the **largest face** in frame — usually the speaker.
- Smooth the window: new centre = old centre + 0.15 × (face centre − old centre) per frame. The window chases, it never jumps.
- **No face detected → hold the frame centre.** Do not hunt, do not snap to the last face, do not drift.
- Clamp the window inside the frame at all times; even crop dimensions (x264 requirement).

## 3. Implementation (two passes, one encode)
The reference implementation (AI-Youtube-Shorts-Generator, `local/clipper.py`) re-encodes through an OpenCV `mp4v` intermediate and then muxes the audio back — that is a lossy generation you do not need. Do this instead:
1. **Pass 1 — track.** Sample the source (every 2nd–3rd frame is enough), detect faces, apply the §2 smoothing, and write a track file: `t, cx, cy` per sample.
2. **Pass 2 — crop once.** Run a single ffmpeg pass with `crop` driven by the track (interpolate centres between samples), encoding once to libx264 with the original audio.
- If no face is found in a stretch longer than 2 s, hold the last smoothed centre — do not re-centre on the frame middle mid-shot.

## 4. What the reference got wrong (do not copy)
- Its own skill doc says "no Haar cascades" while its local clipper uses a Haar cascade (`haarcascade_frontalface_default.xml`). Haar is a weak detector: it misses profile faces, mis-detects objects, and fails in low light. Treat Haar as a fallback only; prefer a modern detector when one is available, and always keep the §2 centre-hold as the safety net.
- Its `mp4v` intermediate re-encode loses quality for nothing. See §3.
- Its local clipper is CPU-bound OpenCV frame-by-frame; on long clips this is slow. Budget accordingly and say so before running.

## 5. Failure modes — handle, don't paper over
- **No face in the whole clip** — reframe centred, say so, and let the user judge; do not pretend tracking happened.
- **Two faces, similar size** — track the larger; if they swap, the smoothing (§2) hides the swap. If the swap is visible, widen the window or hold centre.
- **Fast camera movement** — the 0.15 smoothing lags a whip-pan; that lag is correct (a lagging window is watchable, a snapping window is not).
- **Vertical video as input** — if the source is already 9:16, do nothing and say so.

## 6. Done criteria
1. The output is the target aspect ratio at the source frame rate, audio intact.
2. The subject's face stays inside the frame for the whole clip (check the strip, not the code).
3. No visible window jumps: the track file shows no centre step larger than the smoothing allows.

## Lessons from teardowns
- [auto-reframe] For a 9:16 reframe of real footage, track the largest face and smooth the window with factor 0.15; with no face detected, hold the frame centre; never let the window jump. (source: ai-shorts-gen, 2026-12-11)
- [auto-reframe] Reframe by cropping from the source and encoding once; never re-encode through an intermediate lossy pass. (source: ai-shorts-gen, 2026-12-11)
- [auto-reframe] Real footage only; code-rendered films are already 9:16 and never pass through reframe. (source: ai-shorts-gen, 2026-12-11)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **auto-reframe** — Reframe real footage to 9:16 by tracking the largest face with a smoothed window. Real footage only — code-rendered films are already 9:16 and never pass through this skill. Crop from the source and encode once; never re
- **Candidates:** generate diverse production/QC candidates differing by workflow, check order, evidence capture, threshold, and repair lever; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** defect detection 35, false-alarm control 20, speed/cost 15, evidence quality 15, learning value 15.
- **Hard gates:** hard gates cannot be averaged away; no fake scores; calibrated probability only; final artifact verified in real environment.
- **Evidence:** frame/evidence strip, gate ledger, before/after metrics, calibration log; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify the shipped/published whole and feed measured outcomes into the next climb; then run the repo final-whole climb before ship/publish.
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
