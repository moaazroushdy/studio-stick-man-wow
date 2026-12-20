---
name: montage-editing
description: Montage / video editing mastery — story-first edit decision list, Murch Rule of Six, Eisenstein montage types, cut on action, J/L cuts, match/eyeline/180 continuity, pacing curves per format, transitions with meaning + SFX sync, ALL audio layers together (narration + element foley + transitions + ambience, never drop one to save another), captions timing, grade consistency, measured QC, platform export. Mandatory at the edit/cut stage of every video pipeline.
---

# Montage Editing — سكيل المونتاج الشاملة

Owner order 2026-12-19: «ظبط سكيلز المونتاج، تمنتج بأحسن أساليب من أفضل
ريبوز مونتاج سكيلز في العالم وأفضل نصايح» — after the Kafka proof sample
shipped element sounds **without** the speaker's voice: «فين صوت الشخص اللي
بيتكلم مع الأصوات التانية؟ ليه بتلغي واحد؟»

## The law that came from that failure (hard gate, never lowered)

**Layers are added, never traded.** Narration, element foley, transition
SFX and ambience are mixed **together**, ducked under the voice — a mix
that drops the speaker to keep the sounds, or drops the sounds to keep
the speaker, FAILS the edit gate. If a layer is genuinely unavailable
(e.g. voice router blocked), the deliverable is labelled a *partial
sample with the missing layer named*, never presented as the finished
edit, and the missing layer stays an open item with an owner decision —
it is never silently cancelled. Same law for picture: no scene, caption
or payoff is deleted to make another part easier.

## Companions — merge, never duplicate, never lower

This skill is the **edit-stage conductor**. It owns the cut list and the
assembly; specialists keep their jobs:

| Specialist | Owns |
|---|---|
| `narration-measured-cuts` | watch-first, narration blocks, spoken_text, cut picture to measured voice |
| `beat-sync-editing` | beat grid, onset-locked cuts, SFX on exact word |
| `closa-sync` | camera/voice/caption on same beat, shot-length floors, whip rationing |
| `edit-and-rhythm` (wow) | shot length by style, transition meanings, breathing |
| `sound-library-sfx` | fetching sounds, layer levels, licence ledger |
| `transition-sounds-sound-design` | every transition declares SFX or deliberate silence |
| `captions-artistry` + `arabic-video-typography` | caption style, RTL words-only, safe zones |
| `bounded-hill-climbing` | candidate cuts scored, one lever per round, final whole climb |

## 1. Story first — the Edit Decision List (EDL) before touching footage

No timeline work before a written EDL (`templates/edl-template.md`):
every shot with in/out, duration, story job, emotion, cut reason,
transition + meaning, audio cues per layer, caption words. If a shot has
no story job, it is cut on paper — cheap — not after render.

Assembly order (professional standard):
1. **Radio edit / paper edit** — narration + dialogue only, in order,
   pauses trimmed to breath. If it does not work as audio alone, picture
   will not save it.
2. **Rough cut** — picture to the radio edit, cut on action (below).
3. **Fine cut** — rhythm pass: shot-length curve, holds, J/L trims.
4. **Sound pass** — all layers together (section 6).
5. **Captions + grade pass** — timing, safe zones, shot matching.
6. **QC pass** — measured gates (section 8), frame strip + loudness.

## 2. Where to cut — Murch Rule of Six (priority stack)

Walter Murch, *In the Blink of an Eye*: judge every cut top-down;
sacrifice from the bottom, never the top.

| # | Criterion | Weight | Question |
|---|---|---|---|
| 1 | Emotion | 51% | Is the cut true to what the viewer should feel now? |
| 2 | Story | 23% | Does it advance the story / deliver needed info now? |
| 3 | Rhythm | 10% | Is this the rhythmically right frame (blink point)? |
| 4 | Eye-trace | 7% | Is the viewer's eye already where the next shot needs it? |
| 5 | Screen plane | 5% | Screen direction / 180° grammar respected? |
| 6 | 3D space | 4% | Real spatial continuity preserved? |

Cut at the **blink**: the moment a thought completes. Cutting mid-thought
feels like an interruption; cutting after the thought dies feels slow.

## 3. Cut mechanics

- **Cut on action**: leave the outgoing shot mid-movement, enter the
  incoming shot with the movement already continuing — the eye follows
  motion across the cut and never notices it. Never cut on a static
  pose when an action version exists.
- **J-cut**: next scene's audio starts 0.3–1.0s before its picture —
  pulls the viewer forward; default for narration-led explainers (the
  voice leads, picture follows the word).
- **L-cut**: outgoing audio continues over the next picture — reaction
  shots, payoff holds, emotional carry.
- **Match cut**: shape/movement/idea rhymes across the cut (receipt
  placed → receipt travelling; clock hand → conveyor). One per sequence
  is craft; five is a gimmick.
- **Eyeline + 180°**: who looks where stays consistent; crossing the
  line needs a neutral shot or a declared reason.
- **Cutaway / insert**: hands, props, clock, screen — buys time
  compression and hides joins honestly.
- **Jump cut**: only as declared style (talking-head energy, time skip
  with caption/SFX punctuation); accidental jump cuts = QC fail.
- **No twitch cuts**: a cut must change subject, viewpoint, action or
  information (edit-and-rhythm). Changing none = delete; all four =
  viewer lost, add a bridge.

## 4. Montage sequences — Eisenstein, applied practically

Full reference: `references/montage-types.md`. Choose per sequence,
declare in EDL:

- **Metric** — fixed-length shots, tempo itself creates tension
  (countdown, ticking clock, accelerating receipts). Shorts hook stacks.
- **Rhythmic** — cut lengths follow movement inside the frame (walk
  steps, conveyor beats, hammer/stamp hits). Default for our animation.
- **Tonal** — shots grouped by emotional tone/light/colour (dark worry
  → bright relief). Explainer problem→solution turns.
- **Overtonal** — metric+rhythmic+tonal synthesized; the whole sequence
  lands as one sensation (payoff montage before verdict).
- **Intellectual** — collision of two ideas creates a third meaning
  neither shot has alone (spaghetti wires + receipt = why Kafka exists).
  The explainer's analogy engine; use at concept turns, not everywhere.

## 5. Pacing curves per format

Shot length is a curve, not a constant: build (shortening) → turn
(shortest / hard stop) → rest (longest hold) → payoff. Never three
equal shots in a row. Hold 0.5–1.5s after every reveal.

| Format | Shot / reset | Notes |
|---|---|---|
| Shorts / Closa 9:16 | visual reset ~every 2s, still ≤3s | hook ≤1.5–3s, open loops, loop ending |
| Explainer 16:9 | shot 1.5–3s energetic, 3–5s calm | one idea per scene, definition last, recap hold |
| Documentary / story | 4–8s cinematic, narration blocks 10–25s | original-audio peaks breathe between blocks |
| Ad | hook frame 0, proof by 5s, CTA hold ≥1.5s | no spend below virality gate |

Measure a reference's pacing before imitating it (PySceneDetect-style
scene list → shot-length histogram); never eyeball rhythm.

## 6. Audio editing — all layers, together, always

Layer stack and levels: `sound-library-sfx` (A narration loudest;
B element foley −10…−14 dB under voice on the event frame;
C transition peak on cut frame; D ambience −18…−24 dB crossfaded;
E music only when ordered, ducked 12–16 dB).

Editing rules:
- **Voice first in the timeline, sounds fitted around it** — J/L the
  narration across picture cuts; never chop a word, breath or laugh to
  fit a shot (narration-measured-cuts: cut picture to measured voice).
- **Duck, don't delete**: sidechain/manual ducking −6…−12 dB under
  speech with 80–150ms attack, 250–500ms release; ambience continues
  under cuts (audio glue) — an ambience hole reads as a mistake.
- **Room tone / ambience continuity** across every cut in a scene;
  change of place = declared crossfade 0.5–1s, often J-cut ahead.
- **SFX on the event frame** (±1 frame by measured peak), function
  named in ledger; whoosh direction = camera/transition direction.
- **Designed silence** 0.3–0.8s before verdict/reveal, declared with
  reason — silence is a cue, an accidental hole is a defect.
- **Master −14 LUFS integrated, true peak ≤ −1.5 dBTP**, measured on
  the encoded file, intelligible on a phone speaker; check mono fold.
- **Completeness gate**: EDL audio columns vs final mix — every
  declared layer audible at its cue; missing layer = FAIL (see law).

## 7. Transitions, captions, grade

- Transition = meaning (edit-and-rhythm table): hard cut default;
  crossfade = time passing; wipe/slide = next step; push/zoom = deeper;
  match = same idea; morph = becoming. Pick 2–3 per film, consistent,
  each with SFX or declared silence. Whip rationing per closa-sync.
- Captions: word-level sync (±80ms), 1–3 word groups, one emphasis
  mechanism, safe zones, RTL words-only; caption change is not a state
  change and never substitutes for a cut.
- Grade: match shots within a scene before styling the film; skin/hero
  colours consistent across cuts; light explainer palette locked;
  check 168px + grayscale — story must read muted and small.

## 8. QC gates (measured, on the encoded file)

Run `scripts/audit_edit.py <file.mp4>` + human passes. All must pass or
be declared flaws with owner decision:

- [ ] EDL completeness: every shot/layer/caption in EDL present in cut
- [ ] No audio holes: silence-detect reviewed; every silence designed
- [ ] Loudness −14 LUFS ±1, TP ≤ −1.5 dBTP, mono/phone check
- [ ] No accidental jump cuts / black frames / frozen frames >3s
- [ ] Shot-length curve plotted; no 3 equal in a row; reveal holds ≥0.5s
- [ ] Cut-on-action / J-L / eyeline spot-check on frame strip
- [ ] Captions sync + Arabic shaping + safe zones
- [ ] Muted read: who/where/what changed answerable every second
- [ ] Eyes-closed listen: story + emotion clear from audio alone
- [ ] Export spec per platform (below), file probed after encode

## 9. Export specs

| Platform | Spec |
|---|---|
| YouTube 16:9 | 1920×1080, 25/30fps, H.264 High, yuv420p, AAC 48kHz, −14 LUFS |
| Shorts/Reels/TikTok 9:16 | 1080×1920 re-laid-out (never centre-crop), captions end ≤y1240 |
| Archive master | ProRes/near-lossless + stems (voice/foley/ambience/music) + EDL |

## Bounded hill-climb contract

- Candidates: 3–5 cut variants of the bottleneck sequence (hook,
  turn, payoff) at rough-cut fidelity.
- Objective: emotion/story (Murch top-2) 40, rhythm/pacing 20,
  comprehension (restate-the-idea) 20, audio completeness/clarity 10,
  craft/QC 10. Hard gates: missing layer, garbled Arabic, audio hole,
  accidental jump cut — veto regardless of score.
- Evidence: EDL, shot-length curve, frame strip, loudness report,
  muted + eyes-closed pass notes. Max 2 refinement rounds/stage,
  3 final whole; one lever per round; ledger every keep/revert.

Sources, verified repo stats and licences: `references/sources.md`.
Own-words synthesis; no proprietary code, text or assets copied.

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
