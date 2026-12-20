---
name: beat-sync-editing
description: Beat-grid editing for Shorts, ads, lyric and dance videos - analyse beat/energy/onsets, lock cuts to onsets, place function-first SFX on the exact spoken word, run beat-synced lyric captions inside safe zones, match music/voice/font to emotion, and keep frame as a deterministic function of song time. Arabic text and voice vetoes unchanged; licensed or original music only.
---

# Beat-Sync Editing

Consolidated 2026-12-17 from the awesome-video-skills study
(shorts-story + editing-music, ADOPT+MERGE rows). Original writing;
no code copied.

## Attribution and licence boundary
- ZiadAbdelkarim/beat-synced-edit (ADOPT row): beat/energy/scene
  analysis to a ready beat cut - adopted as method.
- 0xpratzyy/subtle (NOASSERTION): beat-synced lyric captions, method
  only. BusyBee3333/viral-video-edit-skills: onset-locking,
  audio-reactive FX, delivery QA. TheMarco/claude-music-video:
  beat grid + own/archive footage sourcing.
- hassancs91/claude-youtube-editor (MIT): function-first SFX on the
  exact word from a growing library. Barty-Bart/motion-graphics
  (MIT): measured real SFX timed to beat, CC0-safe sourcing.
- EGSECDA/vocaloid-style-mv-pipeline (MIT): frame = pure function of
  song time t, native 16:9 and re-laid-out 9:16.
- FireRedTeam/FireRed-OpenStoryline (Apache-2.0): emotion to
  music/voice/font matching; save edit logic as a reusable style.

## 1. Music rights first
Original, licensed, or platform-library music only; record the
basis per film. A trending sound is used through the platform's own
audio route, never ripped. No rights basis = no beat edit.

## 2. Beat grid before picture
Analyse and write down: BPM, beat times, downbeats, onsets,
energy curve, lyric word times. The grid is a file beside the plan:
```json
{"bpm":0,"beats":[0.0],"downbeats":[0.0],"onsets":[0.0],
 "lyrics":[{"word":"...","t":0.0}],"energy":[{"t":0.0,"v":0.0}]}
```
Cuts land on onsets/downbeats chosen in the shot table
(agent-storyboard-gate), not wherever the clip happened to end.
Energy peaks carry payoff/reveal; energy valleys carry setup or
the budgeted silence before the peak (emotional-voice rule).

## 3. Determinism
Frame is a function of song time: same t, same frame, every render.
Lyric motion, camera, and effects read t from the grid, never from
wall-clock or accumulated deltas. 9:16 is re-laid-out (type, focal
point, safe zones), never centre-cropped from 16:9 and hoped.

## 4. SFX on word, function first
- Every SFX has a named function (impact, reveal, whoosh-as-reset,
  payoff thud/pop) and lands on the exact spoken/lyric word it
  punctuates - measured, not eyeballed.
- Library-first: reuse a measured, rights-clean SFX library before
  synthesising new sounds; log source/licence per sound. CC0 or
  owned only for commercial ads.
- Thuds/pops only on payoffs; SFX on every cut is noise and fails
  the muted/eyes-closed checks. Preserve laughs/comic pauses;
  beat-tightening never amputates an emotional breath.
- Loudness target stays the studio standard (-14 LUFS lane);
  beat energy is not an excuse to ship hot or crushed audio.

## 5. Lyric and word captions
Word-by-word lyric captions timed to the grid, inside platform
safe zones, hook text != title. Arabic lyrics/captions: RTL
word-only splitting (never character splitting), arabic-video-
typography rules, listening veto on sung/spoken Arabic. Kinetic
type serves the word being sung; type that moves on its own
schedule is decoration and is cut.

## 6. Emotion matching and style capture
Music, voice register, and font weight are chosen from the declared
emotion arc, one peak only. When a beat edit works, save its logic
(grid rules, SFX map, caption style) as a named reusable style page
with a demo - style capture, not a one-off project file.

## 7. Delivery QA
Check: cuts on grid (sampled frames), SFX on word (waveform +
transcript), captions in safe zone at phone size, loop point clean
for Shorts, muted test still reads, eyes-closed test still feels
the arc. Fail = fix that layer only, re-check. Studio gate and
viral-probability gate unchanged.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **beat-sync-editing** — Beat-grid editing for Shorts, ads, lyric and dance videos - analyse beat/energy/onsets, lock cuts to onsets, place function-first SFX on the exact spoken word, run beat-synced lyric captions inside safe zones, match musi
- **Candidates:** generate diverse edit/transition candidates differing by cut point, motion direction, sound bridge, rhythm, and information reveal; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** comprehension 25, retention/state change 25, continuity 20, emotion 15, technical cleanliness 15.
- **Hard gates:** no still/dead gap beyond format limit; cuts on meaning/beat; no confusing camera chaos; captions/audio stay synced.
- **Evidence:** frame strip around cuts, motion QA, loudness/sync checks, muted and sound-on review; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** watch the full sequence for rhythm, fatigue, and payoff timing; then run the repo final-whole climb before ship/publish.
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
