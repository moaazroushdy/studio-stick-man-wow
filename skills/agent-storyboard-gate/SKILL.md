---
name: agent-storyboard-gate
description: Storyboard-as-contract gate before any render or Flow spend - one shot table binding VO line, visual, camera, sound, duration and acceptance state per shot; script/preview approval, contact-sheet self-check, cover workbench, circle-to-comment review, and an editable-project handoff contract. Use at plan stage for stickman, documentary, explainer, ad, and Flow films. Renderer-agnostic; never lowers existing gates.
---

# Agent Storyboard Gate

Consolidated 2026-12-17 from the awesome-video-skills study
(shorts-story + editing-music, ADOPT+MERGE rows). Original writing;
no code copied.

## Attribution and licence boundary
- Yuuhann1999/agent-storyboard (MIT): local-first storyboard table,
  VO alignment, asset overview, cover workbench, style library.
- whystrohm/shotkit and Jadouminou/final-phase-lite (ADOPT rows):
  shot-by-shot plan/review board; circle-anything review without
  rendering.
- doorlessai/stickman-video-director (MIT): approve-script-and-preview
  step, mined as a gate, not adopted as an engine or style set.
- 0xsline/OpenChatCut (AGPL-3.0): editable-project handoff *contract
  idea only* - no code, no fork, no embedding.
- NOASSERTION sources: method only.

## 1. The shot table is the contract
One row per shot, frozen before render/generation:
```json
{"shot":"s03","t_in":4.0,"t_out":6.5,"vo_line":"...","spoken_text":"...",
 "visual":"<what moves, one focal point>","camera":"<one move>",
 "sound":"<music/SFX/foley cue>","emotion":"defiance:9",
 "refs":["character-sheet.png"],"accept":"pending|accepted|rejected",
 "note":"<reviewer note, circle coordinates if any>"}
```
Rules: every VO line maps to exactly one shot; every shot has a
sound cue or an explicit silence budget; durations sum to the film
length; Frame 0 row carries hook text, title, and thumbnail concept
with zero duplication between the three surfaces.

## 2. Approval order (cheapest rejection first)
1. **Interview-first brief:** audience moment, one promise, proof,
   persona, ending - answered before scripting (study merge:
   Matteoikarieth96 interview-first; persona-per-video unchanged).
2. **Script approval:** read aloud / transcribed; emotion arc and
   voice-direction sheet attached (emotional-voice-storytelling).
3. **Storyboard approval:** stills/contact sheet judged per shot;
   accept/reject per row, not one global yes. A rejected row is
   re-planned, not rendered hopefully.
4. **Sound-first treatment for music-led films:** track, beat grid,
   and lyric moments locked before picture (study merge:
   klsoen sound-first treatment; see beat-sync-editing).
5. Only then render / Flow spend (flow-automation-guardrails).

## 3. Review mechanics
- **Contact sheet:** all shots as labelled stills on one sheet;
  check character consistency, palette/fingerprint lock, text safe
  zones, and that adjacent shots differ in valence or arousal
  (study merges: ClaudeAnimationBase contact-sheet self-check,
  buildwithhanif frame-matched recreation loop).
- **Circle-to-comment:** reviewer circles a region on a still/frame
  and says what changes; the note lands on that shot row with
  coordinates. No re-render is needed to give the note.
- **Workbench edit vocabulary:** locate phrase, cover/remove region,
  split/trim/move, canvas-fit, then read-back verify the result
  (study merge: chengfeng-videocut ops vocabulary). Every edit op
  ends with a read-back, never an assumption.
- **Cover workbench:** thumbnail/cover candidates judged beside
  Frame 0 at 168px + grayscale + 120px stamp tests
  (viral-thumbnails, unchanged).

## 4. Style library discipline
Each reusable style is one page: palette, type, motion grammar,
sound grammar, one demo film, and where it must NOT be used
(study merges: opuscar STYLE.md+demo+gallery taxonomy, idea-only
NOASSERTION; huashu explainer grammars; agent-storyboard DESIGN.md).
Game-IP and likeness styles are excluded from channel use.
A style page without a demo film is a claim, not a style.

## 5. Editable handoff contract
A film is handed off as: shot table + assets + captions + audio stems
+ gate report, in formats another agent/human can edit - never only
a flattened MP4 when further iteration is expected. Version every
handoff; undo means returning to a named version, not re-creating.

## 6. Gate
Undeclared shot rows, unmapped VO lines, or unaccepted Frame 0 =
refusal before spend. This gate adds a pre-render contract; studio
gate, motion_qa, Arabic veto, persona, and viral-probability gates
still run after render, unchanged.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **agent-storyboard-gate** — Storyboard-as-contract gate before any render or Flow spend - one shot table binding VO line, visual, camera, sound, duration and acceptance state per shot; script/preview approval, contact-sheet self-check, cover workbe
- **Candidates:** generate diverse art/visual candidates differing by silhouette, composition, palette, lighting, camera, pose, and motion language; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** beauty/appeal 25, story clarity 25, character consistency 20, motion readability 15, production feasibility 15.
- **Hard gates:** no crude placeholder as final; character/style locks preserved; anatomy/hands/text checked; safe zones respected.
- **Evidence:** contact sheet, character/style lock comparison, motion strip, mobile-size review, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge art inside the timed sequence with voice, captions, and platform UI; then run the repo final-whole climb before ship/publish.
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
