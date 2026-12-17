---
name: own-asset-clipper
description: Clip Moaaz's OWN long assets (Rih film, documentaries, explainers, long ads, podcasts he owns) into standalone Shorts - local transcription with word timestamps, five-dimension segment scoring, human approval table, boundary snapping to word/sentence/silence, face/active-speaker aware reframing, word-exact captions in safe zones, and a genuine-addition check. Rights-owned or licensed material only; never a re-upload evasion tool.
---

# Own-Asset Clipper

Consolidated 2026-12-17 from the awesome-video-skills study
(shorts-story + editing-music, ADOPT+MERGE rows). Original writing;
no code copied.

## Attribution and licence boundary
- ghost1412/shorts-generator (MIT): long-to-Shorts lane, local
  Whisper, face tracking, active-speaker cuts, captioned 9:16.
- AgriciDaniel/claude-shorts (MIT): segment scoring, approval table,
  boundary snapping, platform encodes.
- openclaw-easy/ViralMint (AGPL-3.0) and dedup/remix evasion tools:
  rejected - no code, and evasion of originality detection is banned
  outright. Popost-style link-remake (NOASSERTION): idea only, and
  only for structure study, never footage reuse.

## 1. Rights gate (first, blocking)
Source must be owned by Moaaz or explicitly licensed for Shorts
reuse. Record source, rights basis, and original publish date.
Clipping someone else's long video into "our" Short is refused;
mining others' proven Shorts stays in the idea/teardown lane
(structure, never footage), per genuine-addition policy.

## 2. Transcribe and segment
- Local transcription with word-level timestamps (no upload of
  unreleased material to a third party without approval).
- Detect content type per segment (story beat, explanation, payoff,
  joke, claim) before scoring; a payoff without its setup scores
  low on standalone clarity no matter how strong it sounds.
- Candidate segments start at tension, not setup (legendary-viral-
  shorts shortform-clipping rule, unchanged).

## 3. Score, then approve (never auto-publish)
Five dimensions, each 0-2, written beside the candidate:
hook, coherence, emotion, value, payoff. Plus standalone clarity
as a veto: if a cold viewer cannot follow it, it does not ship.
Candidates go into an approval table (start, end, score, hook text,
title) and a human/agent reviewer approves rows before encoding.
LLM scores are hypotheses for ranking, never evidence of virality;
viral-probability gate still applies to the finished clip.

## 4. Boundary snapping
Snap in/out points to word, sentence, or silence boundaries - never
mid-word, never cutting a breath that carries emotion. Preserve
laughs and comic pauses when tightening (study merge:
louisedesadeleer pause-preservation). Re-check the first 1.5s after
snapping: the hook must survive the snap.

## 5. Reframe and captions
- Face/active-speaker aware 9:16 reframe for real footage;
  generated/animation assets reframe by focal point, not face track.
- Word-exact captions, hook text != title, captions inside platform
  safe zones; Arabic captions pass arabic-video-typography and the
  listening veto. Behind-subject type and word-triggered spotlight
  are allowed effects (study merge: claude-video-effects ideas,
  NOASSERTION - ideas only, original implementation).
- Frame 0 of the clip is its thumbnail candidate; judge at 168px.

## 6. Genuine addition and logging
Each clip must add something the long asset did not have as a Short:
new hook framing, captions, pacing, context line, or series
packaging. Log every clip (source timecodes, score, title, publish
link, result) and feed results into symptom-cause-fix diagnosis;
a clip that stalls is diagnosed, not re-uploaded unchanged.

## 7. Contract
```json
{"source":"<owned asset>","rights":"owned|licensed:<basis>",
 "in":12.40,"out":38.10,"snap":"sentence|silence|word",
 "scores":{"hook":2,"coherence":2,"emotion":1,"value":2,"payoff":2},
 "standalone":true,"hook_text":"...","title":"...","approved_by":"..."}
```
