---
name: dub-localize-en-ar
description: EN to AR and AR to EN dubbing/localisation stage for owned films, ads and explainers - transcribe, translate for meaning and emotion not word order, spoken_text pronunciation layer, natural adopted voice, re-cut picture to measured dubbed duration, RTL word-exact captions in safe zones, and the Arabic hard veto. No synthetic CTA end-card on supplement ads; genuine-addition and rights rules unchanged.
---

# Dub Localize EN-AR

Consolidated 2026-12-17 from the awesome-video-skills study
(editing-music ADOPT row JimLiu/baocut + shorts-story merges).
Original writing; no code copied.

## Attribution and licence boundary
- JimLiu/baocut (NOASSERTION): transcribe/subtitle/translate/dub on
  an editable timeline - method only, never code or assets.
- HibaBenzahra/HibAi-Editing-Studio merge: Arabic/Darija word-by-word
  caption RTL validation case. Melvynx translate lane: duplicate,
  not adopted. All NOASSERTION/AGPL sources: ideas only.

## 1. Rights and source lock
Dub only owned or licensed material. Lock the source version,
transcript with word timestamps, and shot table before translating;
a dub against a moving edit never converges.

## 2. Translate the beat, not the sentence
- Each line keeps its job: hook, turn, proof, payoff, CTA. Egyptian
  Arabic for audience-facing lines where the channel lane is
  Egyptian; MSA only where the format demands it. Idioms are
  re-created, not transliterated.
- Numbers, names, and claims are checked against the source;
  supplement lines carry no dose/cure claim the source did not
  carry, and none the regulations do not allow.
- Title, hook text, and thumbnail are re-packaged per language
  (zero duplication across surfaces), not translated word-for-word.

## 3. spoken_text and voice
Display text and spoken_text are separate strings
(narration-measured-cuts contract): selective tashkeel, separated
numbers, one emphasis word, pause before verdict/brand, pitch
falls at close (egyptian-golden-announcer-voice). Natural adopted
voice only, no pitch-shifting. Emotion arc is re-declared for the
dub; a flat dub of an emotional original fails emotional-voice 7/7.

## 4. Re-cut to measured duration
Dubbed lines run longer or shorter than the source. Measure the
real dubbed block, then re-cut picture/B-roll to it - never
time-stretch voice, never speed-ramp faces to fit. Original-audio
peaks and budgeted silences are re-placed on the new grid
(beat-sync-editing where music-led). Channel isolation: no source
voice bleed under the dub.

## 5. Captions RTL
Word-exact captions, RTL word-only splitting (never character
splitting - Arabic ligatures), inside platform safe zones,
arabic-video-typography rules. Captions carry meaning when a
spoken line is intentionally omitted only as a labelled workaround
with a regeneration plan, never as a silent pass.

## 6. Ads boundary (unchanged user rules)
No appended end card, no synthetic CTA voice on supplement ads;
share/comment triggers are natural correct Egyptian Arabic inside
scene and captions. Real product reference and natural pack size
in every product shot. Garbled Arabic pronunciation or broken
Arabic text vetoes the dub regardless of score.

## 7. QC and contract
Hard errors: mistranslated claim/number, garbled Arabic, bleed,
stretched voice, caption outside safe zone, missing spoken line.
Pairwise-judge the dub against the source on hook/emotion/payoff
(pairwise-qa-gate); a dub that wins on accuracy but loses the hook
is re-translated at the hook, not shipped.
```json
{"source":"<owned film>","from":"en","to":"ar-EG","lines":0,
 "spoken_text_sheet":"<path>","measured_blocks":[0.0],
 "captions":"rtl-word-exact","arabic_veto":"pass|fail"}
```

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **dub-localize-en-ar** — EN to AR and AR to EN dubbing/localisation stage for owned films, ads and explainers - transcribe, translate for meaning and emotion not word order, spokentext pronunciation layer, natural adopted voice, re-cut picture t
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
