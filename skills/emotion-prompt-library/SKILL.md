---
name: emotion-prompt-library
description: One sheet per emotion, lighting, sound bed, face, body, voice, camera and colour, plus a fill-in template that turns a declared emotion and intensity into a generation prompt. Load at the script and plan stage when a beat's emotion is declared, and again at generation time for any AI image or clip lane. It does not own the voice arc, the performance timing or the music policy.
---

# Emotion prompt library (مكتبة الإحساس)

A beat says "he realises". That is not a prompt. This library turns the declaration into the seven
things a generator needs to render that realisation, so two shots of the same emotion look like the same
emotion and a different emotion looks different.

## Use it in this order

1. **Declare the emotion and its intensity per beat**, in the script or the plan, next to the beat it
   belongs to. An undeclared beat has no sheet to load and no way to fail.
2. **Load the sheet** from `references/emotions/<emotion>.md`. Fourteen: joy, fear, anger, sadness,
   surprise, disgust, love, hope, shame, pride, awe, tension, calm, determination.
3. **Fill the template** (`references/emotion-prompt-template.md`) with the character reference, the
   action and the location plate, and let the sheet fill face, body, voice, lighting, colour, camera and
   sound. The prompt is assembled, never improvised.
4. **Two tests before the shot is accepted:** the muted still reads the emotion without sound, and the
   voice-only pass carries it without the picture. Then check the peak and the end of the film, not just
   the middle.
5. **Check the emotion against the story**, not against taste: the arc is what the beats declared. A
   brighter, prettier emotion than the beat asked for is a wrong shot.

## The lane rules that outrank any sheet

- **Music.** This repo's films are music-free unless the owner orders a score for a specific film. The
  sheets' sound lines are therefore marked: the foley and ambience part applies, the musical part applies
  only when a score is ordered. Never let an emotion sheet smuggle a music bed into a lane that bans it.
- **Wardrobe and modesty are lane rules, not emotion rules.** On the سر الإشراق (dawah) lane any woman in
  any image is veiled, in modest loose clothing, in every shot, without exception; a still with a woman
  without a hijab is rejected before anything is built on it, not fixed afterwards. The Closa lane is
  exempt from that rule and keeps its own character and wardrobe locks.
- **Character and location locks win.** If the sheet's camera or lighting would break a character sheet
  or a location plate already approved, the lock wins and the sheet is adapted, not the other way round.
- **No face change, no outfit change, no text, no watermark** in a generated still: those go in the
  prompt's negative line, always.

## Where it plugs in

- **Script/plan:** the emotion declaration beside each beat, feeding `skills/scene-description/`.
- **Generation lanes:** `skills/3d-to-ai-pipeline/`, `skills/flow-automation-guardrails/`, and the
  paste-once Gemini template when that lane is in use, the assembled prompt is what gets pasted.
- **Voice:** the sheet's voice line is a direction, not a casting decision; casting is
  `skills/voice-casting-and-narration/` and the arc is `skills/emotional-voice-storytelling/`.

## Overlaps, and who wins

- `skills/emotional-voice-storytelling/`, owns the voice arc, the voice-direction sheet and its
  7/7 QC. **It wins** on anything spoken. This library only supplies the per-emotion colour of a line.
- `skills/performance-and-emotion/`, owns how the body performs a beat in motion. It wins on
  performance; this library wins on the still-frame and prompt description.
- `skills/cartoon-sound-layers/`, `skills/sound-and-music/`, own the sound bed and its ledger. They win
  on sound; the sheet's sound line is a hint for them, never a licence.
- `skills/character-design/`, `skills/costume-and-wardrobe/`, `skills/production-design/`, own the locks.
  They win.
- `skills/faces-expressions/`, owns the face's construction and expression sheet. It wins on drawing;
  this library wins on the emotion-to-prompt mapping.

## Bounded Hill-Climb Contract

- **Candidates:** 3–5 prompt variants per hero beat, differing by one element of the sheet (camera, light
  or body), never by several.
- **Objective (frozen first):** the emotion reads muted; the character and location locks hold; the
  beauty bar if the beat shows a drawn character.
- **Budget:** micro = 3 candidates, 1 refinement; standard = 5–8 screened to beam 3, max 2 rounds.
- **Evidence:** the still, the muted read, the voice-only pass, and the prompt that produced it, saved
  with the beat.
- **Stop:** the beat reads, the locks hold, or the budget is spent.
- **Ledger:** the beat, the emotion and intensity declared, the prompt used, the keep/revert.
