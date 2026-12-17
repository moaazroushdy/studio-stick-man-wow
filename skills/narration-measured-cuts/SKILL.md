---
name: narration-measured-cuts
description: Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repeats picture or dialogue, 10-25s narration blocks against 5-15s original-audio peaks, reaction/empty-shot B-roll under voiceover, channel isolation, whole-script continuous TTS with a separate spoken_text pronunciation layer, cuts on measured voice duration never time-stretch, and hard-error vs review-hint QC.
---

# Narration Measured Cuts

Consolidated 2026-12-17 from the awesome-video-skills study
(editing-music MERGE row zenstory-ai/video-recap-skills, MIT;
shorts-story voice merges). Original writing; rules re-expressed,
no code or text copied.

## Attribution and licence boundary
- zenstory-ai/video-recap-skills (MIT): watch-first narration,
  voice/picture division, spoken_text layer, measured-duration cuts,
  tiered QC, reference teardown.
- DeaglePC/Aria merge: emotion-tagged narration, export checks.
- louisedesadeleer/cut-video merge: preserve laughs/comic pauses.
- NOASSERTION/AGPL sources in the study contribute no code here.

## 1. Watch before writing
Build timestamped frame contact-sheets of the source/material and
read them before drafting narration. Write against what the picture
already says: narration adds inner state, cause, stakes, or the
fact the frame cannot show. If a line merely describes the visible
action, delete it or replace it with subtext (emotional-voice
Gaiman rule, unchanged).

## 2. Block structure
- Narration blocks of roughly 10-25s, alternating with 5-15s
  original-audio peaks (dialogue, ambient, music) that are allowed
  to play without voiceover. Ranges are planning defaults labelled
  [ASSUMPTION] per format, tuned by retention data, never presented
  as measured law.
- Under voiceover, prefer reaction shots and empty/establishing
  shots over busy action the viewer must also parse.
- One emotion turn per block; arc declared in the shot table
  (agent-storyboard-gate) with one peak.

## 3. spoken_text layer (pronunciation contract)
Every line carries two strings:
```json
{"display_text":"<what captions show>","spoken_text":"<what TTS says>",
 "emotion":"defiance:9","emphasis":"<one word>"}
```
spoken_text carries selective tashkeel / phonetic respelling,
separated numbers, and pause marks; display_text stays clean.
Arabic: egyptian-golden-announcer + arabic-ai-voice-pronunciation
rules govern spoken_text; garbled pronunciation vetoes the film.
Emotion tags travel with the line into TTS direction, never as
visible caption text.

## 4. Record whole, cut on measured duration
- Synthesise/record the whole script continuously so prosody flows
  across lines; do not stitch isolated sentences and hope.
- Measure the real duration of each voiced block, then cut picture
  to the measured voice. Never time-stretch voice to fit a
  pre-decided picture length; re-plan the shot or re-voice the line.
- Channel isolation: original dialogue/ambient and narration live
  on separate stems so original voice never bleeds under narration;
  ducking is measured, not guessed.
- Tightening removes silences/ums/dead air but preserves laughs,
  comic pauses, and the budgeted silence before the peak.

## 5. Tiered QC (hard error vs review hint)
Hard errors (block ship): narration repeats picture/dialogue,
spoken line missing or garbled, voice stretched, bleed under
narration, caption outside safe zone, Arabic veto failures.
Review hints (human judges): block slightly long, B-roll busier
than ideal, emphasis choice debatable. Hints never silently become
passes, and hard errors never downgrade to hints to ship on time.

## 6. Reference teardown
When imitating a proven narration format: extract block lengths,
voice/picture division, and peak placement as structure; write
original lines for our subject. Structure-not-footage and
genuine-addition rules unchanged.

## 7. Gate
Shot table + spoken_text sheet + measured durations are declared
before render. Studio gate, emotional-voice 7/7, Arabic veto,
persona, and viral-probability gates unchanged.
