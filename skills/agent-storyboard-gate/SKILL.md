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
