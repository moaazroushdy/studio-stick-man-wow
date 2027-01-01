---
name: professional-montage-editing
description: مونتاج احترافي — professional editing for dialogue cartoon films (NO narrator): audio-led assembly, cut on action/dialogue beat, J/L and match cuts, whip/zoom transitions with SFX, pacing curve vs the 2.94s reference mean, rehook edit points, colour continuity, word-level caption sync, EDL schema with sound layers per cut, numeric final QC. Builds on montage-editing + edit-and-rhythm, lowers no rule. Use at the edit stage of every film.
---

# Professional Montage Editing — المونتاج الاحترافي

Owner order 2026-12-21: «مونتاج احترافى» beside the sound layers, for a
**dialogue cartoon film — characters speak, NO narrator**. This skill is
the edit-stage conductor for that lane; it builds on `montage-editing`
(Murch Rule of Six, Eisenstein types, layers-never-traded law) and
`edit-and-rhythm` (shot length, transition meanings, breathing) and
**lowers no rule from either**. Companions: `cartoon-sound-layers`
(L1–L5), `sound-library-sfx`, `captions-artistry`,
`full-cartoon-film-rehook-system`, `bounded-hill-climbing`.
Labels: **[measured]** observed, **[rule]** house law, **[hypothesis]** test.

## Audio-led editing order [rule]
Picture is cut to sound, never the reverse, in dialogue film:
1. **Dialogue edit (radio edit):** character lines in story order, pauses
   trimmed to breath (keep 0.15–0.4s between lines [hypothesis]; comedy
   beat = longer, declared). If it does not work ears-only, picture will
   not save it. Never chop a word/breath/laugh to fit a shot; never speed
   speech past 1.08x.
2. **Foley/SFX cue map** from action timestamps (`cartoon-sound-layers`).
3. **Rough picture cut** to the dialogue: cut on action / on the line.
4. **Fine cut:** pacing curve, J/L trims, rehook points, holds.
5. **Sound pass:** all 5 layers together, ducked — layers added, never
   traded [hard gate, montage-editing]. Missing layer = labelled partial
   sample, never silently cancelled.
6. **Captions + grade pass**, then **numeric QC** (below) on encoded file.

## Where to cut
- **Murch Rule of Six** priority [rule]: Emotion 51 > Story 23 > Rhythm 10
  > Eye-trace 7 > Screen plane 5 > 3D space 4. Sacrifice bottom-up only.
- **Cut on action:** leave mid-movement, enter with movement continuing;
  never cut on a static pose when an action version exists.
- **Cut on dialogue beat:** new speaker = new shot or reaction insert;
  cut to listener for the punch word, back for the payoff [measured
  teardown pattern, edit-and-rhythm lessons]. No face held >~4s in
  dialogue exchange [hypothesis from measured lane].
- **J-cut** (next audio 0.3–1.0s before picture): default into new place/
  speaker — ambience or first word pulls viewer forward.
- **L-cut** (audio continues over next picture): reaction, payoff hold,
  emotional carry; laugh tails always L-cut, never clipped.
- **Match cut:** shape/movement/idea rhyme (stamp down → door slam;
  thought bubble pop → real bubble). One per sequence = craft, five = gimmick.
- **Eyeline/180°:** consistent screen direction; crossing needs neutral
  shot or declared reason. Cutaway/insert (hands, prop, sign) compresses
  time and hides joins honestly.
- Every cut changes subject, viewpoint, action or information [rule];
  none = twitch (delete), all four = viewer lost (add bridge). Accidental
  jump cut = QC fail; declared jump cut = style with SFX punctuation.

## Transitions + SFX [rule]
Hard cut is the professional default. Pick 2–3 transition types per film,
use consistently, each declares SFX or deliberate silence:
| Transition | Means | Dur. | SFX pairing |
|---|---|---|---|
| Hard cut | invisible default | 0 | none, or foley continuity |
| Whip pan | same energy, new place | 0.2–0.35s | whoosh-whip, peak on mid-whip frame; rationed (closa-sync) |
| Zoom/push-in | deeper / realisation | 0.5–0.8s | riser-short or pop on arrival |
| Match cut | same idea | 0 | matched impact (stamp→slam) |
| Crossfade | time passing | 0.4–0.8s | ambience crossfade 0.5–1s |
| Slide/wipe | next step | 0.3–0.5s | whoosh-soft, direction = slide direction |
| Morph | becoming | 0.6–1.2s | stretch/squash |
| Blackout/impact frame | strike / verdict | 2 frames–0.5s | hit or true silence before it |

## Pacing curve vs reference
- Reference grammar [measured, Not-an-Extra teardown XsGxLAZHxaU]:
  **mean shot 2.94s, 151 shots / 444s, locked camera** — rhythm comes
  from cutting + dialogue, not camera moves. Our dialogue cartoon targets
  mean 2.5–3.2s [hypothesis band around measured mean]; Shorts lane keeps
  visual reset ~every 2s, still ≤3s without state change [rule].
- Curve, not constant [rule]: build (shots shorten) → turn (shortest /
  hard stop) → rest (longest hold 0.8–1.5s) → payoff (medium + final
  hold). Never 3 equal shots in a row. Hold 0.5–1.5s after every reveal.
- One deliberate cut-rate burst at the argument-tightening point
  (~20–26% of length, 3–4s) is a [hypothesis] from measured sales lane —
  test, do not assume, in cartoon lane.
- Measure before imitating: shot-length histogram of reference vs ours in
  the EDL; never eyeball rhythm.

## Rehook edit points
- Long film (6–8min): rehook every **30–45s** [rule, rehook system] —
  new question/stake/signage gag + pattern interrupt cut (whip/match/
  blackout) + L3 accent or designed silence before it.
- Shorts: rehook every **7–10s** [rule]; first rehook ≤7s, payoff row/
  verdict held at end, loop ending where format allows.
- Rehook is an edit point, not just a script point: declare in EDL with
  timestamp, mechanism, transition+SFX; a rehook with no picture/sound
  change does not count.

## Colour continuity [rule]
Match shots within a scene before styling the film: same palette/grade
across cuts of one place (palette-and-costume-casting locks), skin/hero
colours consistent, light direction consistent across eyeline cuts.
Place change may shift palette only as declared tonal montage. Check
168px + grayscale: story reads muted and small; captions end ≤y1240 (9:16).

## Captions sync [rule]
Word-level sync **±80ms**, 1–3 word groups, one emphasis mechanism,
( `montage.sync_max_ms` is `[declared, QC-enforced]`: no code reads it — no film we hold ships an
EDL — so the editor checks the sync against the EDL and the reviewer confirms it by hand.
RTL Arabic words-only shaping, safe zones (`captions-artistry`).
Caption change is not a state change and never substitutes for a cut.
Dialogue captions name the speaker where voices could confuse [hypothesis].

## EDL schema (template: references/edl-and-qc.md)
Written EDL before timeline work; every cut row carries: shot id, in/out,
duration, story job, emotion, cut type+reason, transition+SFX-or-silence,
**L1 dialogue line / L2 foley / L3 SFX / L4 ambience / L5 music-or-OFF**,
caption words, rehook flag. Shot with no story job is cut on paper.

## Final QC — numeric, on the encoded file [rule]
- Loudness −14 LUFS ±1 integrated; true peak ≤ −1.5 dBTP (loudnorm JSON).
- Sync: dialogue/caption ±80ms; foley/SFX peak on event frame ±1 frame.
- Dead air: silence-detect reviewed; every silence designed (0.3–0.8s
  pre-verdict) — accidental hole >0.5s inside a scene = fail.
- No black/frozen frames >3s without state change; no accidental jump cuts.
- Shot-length curve plotted vs 2.94s reference mean; no 3 equal in a row;
  reveal holds ≥0.5s; rehooks at declared intervals.
- EDL completeness: every declared layer/caption/rehook present in cut;
  missing layer = FAIL (layers never traded).
- Muted read (who/where/what changed, every second) + eyes-closed listen
  (story from dialogue+sound alone) + phone-speaker/mono pass.
- Licence ledger complete (`cartoon-sound-layers`); garbled Arabic veto.

## Bounded hill-climb contract
- Candidates: 3–5 cut variants of bottleneck sequence (hook/turn/payoff)
  at rough fidelity; beam 3, ≤2 refinement rounds/stage, ≤3 final-whole.
- Objective (frozen): emotion/story (Murch top-2) 40, rhythm/pacing 20,
  comprehension 20, audio completeness/clarity 10, craft/QC 10.
- Hard gates: missing layer, narrator-by-default, garbled Arabic, audio
  hole, accidental jump cut, unlicensed sound — veto regardless of score.
- One lever per round (cut point, then transition, then hold length);
  keep only improvement above noise; ledger keep/revert + evidence
  (EDL, shot curve, frame strip, loudnorm, muted/eyes-closed notes).
