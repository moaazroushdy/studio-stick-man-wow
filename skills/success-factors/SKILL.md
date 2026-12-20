---
name: success-factors
description: The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again before delivery. Score the film against all hundred, group by group, and report the score with the failures named by ID. It is the studio's checklist, not a lecture: every row can be checked on the encoded file.
---

# The hundred factors

Each factor is a rule plus the way it is checked. A film does not ship with an unchecked row. Score honestly: a factor that cannot be checked is reported as unchecked, never as a pass.

Groups: **H** hook and retention (18) · **S** story (14) · **P** picture and staging (13) · **C** camera (9) · **L** light and colour (9) · **M** motion and performance (11) · **A** audio (11) · **T** type and captions (7) · **D** delivery (8).

## H · Hook and retention

| # | Factor | Check |
|---|---|---|
| H1 | Frame 0 is a composed image with the subject in it | Open the encoded file at 0.00s: a subject is visible, not black, not a logo |
| H2 | No logo, no title card, no fade-in before the first idea | First 1.0s contains no logo and no black |
| H3 | Something moves or enters in frame 1 | Compare frame 1 and frame 8: the picture differs |
| H4 | The first caption lands within 0.5s | Caption 1 start time ≤ 0.5s |
| H5 | The hook states the anomaly, the stake or the number | Read caption 1: it is a question, claim or figure, not a greeting |
| H6 | The hook promises the payoff the film delivers | Write the promise in one line; write the payoff in one line; they match |
| H7 | The hook type is named and used deliberately | The script names it: broken expectation, consequence, number or question |
| H8 | The idea is visible before the first explanation | At 3s the viewer can already say what the film is about |
| H9 | Setup costs at most 20% of runtime | Sum of beats before the turn ≤ 0.2 × runtime |
| H10 | The turn arrives by 40% of runtime | The biggest visual change is timestamped and ≤ 0.4 × runtime |
| H11 | Every 5s block contains new information | Compare captions and picture states in each 5s block: none is a repeat |
| H12 | No beat repeats the previous beat's composition | Contact sheet: no two neighbouring frames share subject + framing |
| H13 | The payoff is shown, not narrated | The payoff beat has a visible state change |
| H14 | The last line restates the idea | Read the last caption: it is the idea, not a CTA |
| H15 | No CTA before the payoff | Any CTA appears only after the payoff beat |
| H16 | Runtime is inside the format's best band (15-40s for shorts) | ffprobe duration |
| H17 | The film ends on a held frame, not a cut to black | Last 0.5s shows the final image, not black |
| H18 | The film survives a muted watch | Full muted viewing recorded; the idea is clear |

## S · Story and writing

| # | Factor | Check |
|---|---|---|
| S1 | One idea, stated in one line, before assets | The line exists in brief.md |
| S2 | A stranger can repeat the idea from the line | Read the line to someone uninvolved |
| S3 | Beats are joined by but/therefore, never and-then | Read the beat list: every join is but or therefore |
| S4 | Every caption adds information the picture lacks | Cover the picture; cover the text; neither is redundant alone |
| S5 | Captions are 3-9 words, one semantic line | Count words per caption |
| S6 | No caption describes what is already visible | Read caption next to its frame |
| S7 | Numbers appear as digits | Grep the caption script for spelled-out numbers |
| S8 | The ending echoes the opening image or line | First and last beat share an image or a phrase |
| S9 | One held moment before the turn or payoff | A 0.5-1.0s beat with no new element exists |
| S10 | Nothing in the film needs a second watch to be understood | Muted watch: no beat requires backtracking |
| S11 | Facts and figures are sourced or cut | Each number traces to a source or is removed |
| S12 | No invented stakes, testimonials or capability | Claims list checked against sources |
| S13 | The script was written before any asset | File timestamps / notes order |
| S14 | The final line could not be swapped with the first without breaking the film | Swap test |

## P · Picture and staging

| # | Factor | Check |
|---|---|---|
| P1 | Principal picture changes at least every 2.5s | Measure state-change timestamps from the timeline |
| P2 | Every cut changes subject, viewpoint, action or information | Cut list annotated with what changed |
| P3 | The subject occupies at least a third of frame height at key beats | Measure on frames |
| P4 | One focal point per frame | Frame inspection: the eye lands in one place |
| P5 | Nothing important sits inside the bottom 300px or top 120px | Overlay safe zone; check |
| P6 | A scale reference exists whenever scale matters | Frames with size claims contain a human, door or known object |
| P7 | Geography is established before action in a new place | First frame of each new set is wide enough to orient |
| P8 | The frame still reads with all text removed | Hide captions; the picture still tells the beat |
| P9 | Negative space is used, not filled | ≥10% margin, no edge-to-edge clutter |
| P10 | Props are recognisable at phone size | View at 390px wide: props identifiable |
| P11 | No placeholder shapes where a real object is meant | Every icon/object matches the thing named |
| P12 | Foreground, middle and background exist in at least one shot | Depth layers visible in the contact sheet |
| P13 | The final image is the strongest single frame | Compare frames; the payoff frame wins |

## C · Camera

| # | Factor | Check |
|---|---|---|
| C1 | Every shot has a stated purpose | Shot list has a purpose column, all filled |
| C2 | One main move per shot, sealed with start, end, speed | Shot list: one move, three values |
| C3 | At least four different camera moves in the film | Count distinct move types |
| C4 | Every move is motivated by the subject or the information | Each move names what it follows or reveals |
| C5 | No unmotivated handheld shake | Frame-to-frame camera offset is smooth or zero |
| C6 | Push in for attention, pull out for consequence | Move type matches the beat's job |
| C7 | Camera never moves during a hold | Hold beats have static camera |
| C8 | Framing suits the ratio: vertical favours depth, tilts, vertical reveals | Move list contains vertical-appropriate moves |
| C9 | No zoom and dolly mixed by accident | Each shot names one, not both |

## L · Light and colour

| # | Factor | Check |
|---|---|---|
| L1 | One key direction per scene, stated | Lighting note per scene |
| L2 | The subject separates from the background by value or hue | Grayscale the frame: subject still distinct |
| L3 | Max five colours in the palette, one accent | Count palette entries |
| L4 | The accent is used for the thing that matters | The accent appears on ≤15% of frame area and on the key object |
| L5 | Text contrast ≥4.5:1 against its backing | Measure pixels |
| L6 | Light changes at the turn | Compare frames before and after the turn |
| L7 | No pure black and no pure white in the image area | Sample values: min > 4, max < 251 |
| L8 | Colour carries meaning consistently (one colour = one idea) | Colour map written and held across shots |
| L9 | Grade is consistent across the whole film | Contact sheet: no shot drifts in temperature |

## M · Motion and performance

| # | Factor | Check |
|---|---|---|
| M1 | Nothing moves at constant speed | Every move has an ease; sample velocity over frames |
| M2 | Anticipation before a big action | 2-3 frames opposite motion before the action |
| M3 | Follow-through after a big action | 3-5 frames of settle/overshoot |
| M4 | Contacts hold: hand on object stays on object | Step through the contact at 0.2s intervals |
| M5 | Feet are planted; weight is believable | Contact frames inspected |
| M6 | No limb teleports between poses | Consecutive frames: joints move < 8% of height |
| M7 | Expression changes with the beat, not randomly | Expression list matches beat list |
| M8 | One thing moves at a time at phone size | Frame inspection: a single dominant motion |
| M9 | Staggered entrances: 3-6 frames apart | Element entry timestamps |
| M10 | Holds after reveals: 0.5-1.5s | Timeline hold values |
| M11 | Motion is legible muted: the action explains itself | Muted watch: each action understood without words |

## A · Audio

| # | Factor | Check |
|---|---|---|
| A1 | Every visible action has a sound at its contact frame | Cue map vs action list |
| A2 | Three layers exist: bed, foley, punctuation | Stems or cue list |
| A3 | At least one deliberate silence before the turn or payoff | Timeline shows a gap ≥0.4s with bed ducked |
| A4 | Music starts at or before 0.2s, never after a silent intro | Waveform at head |
| A5 | Integrated loudness -14 LUFS ±1 | ffmpeg loudnorm measurement |
| A6 | True peak ≤ -1 dBTP | loudnorm measurement |
| A7 | Music sits 18-20dB under the primary element | Stem levels |
| A8 | SFX sit 6dB under the primary element | Stem levels |
| A9 | No SFX on every caption (pop fatigue) | Count SFX per 10s |
| A10 | Sound transitions used at least twice (sound leads or trails the cut) | Cue list shows a pre-lap or tail |
| A11 | No clipping, no phase issues, no audible loop seam | Listen at phone speaker level |

## T · Type and captions

| # | Factor | Check |
|---|---|---|
| T1 | One type family, two weights maximum | Font list |
| T2 | Caption size ≥42px at 1080 wide | Measure glyph height |
| T3 | Max 2 lines, max 30 characters per line | Count |
| T4 | Caption stays up long enough to read twice | Duration ≥ reading time × 1.6 |
| T5 | Captions never cover the subject's face or the key prop | Frame inspection per caption |
| T6 | Emphasis is semantic: a colour or weight change marks the important word | Emphasis list |
| T7 | Arabic shapes correctly and the line is RTL throughout | Inspect glyph joining and punctuation side |

## D · Delivery

| # | Factor | Check |
|---|---|---|
| D1 | 1080x1920, 30fps, H.264, yuv420p, faststart | ffprobe |
| D2 | Deterministic render: the same timeline renders identical frames | Render a frame twice, compare hashes |
| D3 | No black frames, no frozen tail | ffmpeg blackdetect, freezedetect |
| D4 | Audio and picture end together within 1 frame | ffprobe streams |
| D5 | A contact sheet exists and was looked at | out/contact.jpg present, reviewed |
| D6 | The film was watched muted, full length, at phone size | Review note recorded |
| D7 | The film was watched with sound, full length | Review note recorded |
| D8 | Credits and licences for every audio and font used | CREDITS.md matches the assets |

## Scoring

Report as `group: passed/total`, then list every failure by ID with the frame or timestamp. Anything at 100% for H, S, P, M and D is shippable. A factor deliberately broken goes in `NOTES.md` with the reason, and it is reported as "broken on purpose", not as a pass.

## Lessons from teardowns
- [verdict] Do not rank structures by views in this sample: one channel spans 32,910 views (14.0 s, published the same day) to 747,520 (33.1 s, six days old). Age and length differ, so the numbers show construction, not causation. (source: fCuHLv8N8LM, 747520 views)

## Symptom→Cause→Fix success/failure coding (2026-12-16)
Code every winner and loser with `symptom-cause-fix-diagnostics` rows (Promise, Tension, Know, Teach, Feel Seen, Yourself, Past Results) 0/1/2, blind to outcome when feasible. Compare matched videos only; report denominator, ratio to comparable median, earliest broken stage, rival causes, and the one-variable next test. A symptom names a hypothesis, not proof of its board cause.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **success-factors** — The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again before delivery. Score the film against all hundred, group by group, and re
- **Candidates:** generate diverse offer/message candidates differing by audience pain, angle, proof, price framing, guarantee/risk reversal, and CTA; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** qualified response 30, value clarity 25, trust/proof 20, margin/unit economics 15, shareability 10.
- **Hard gates:** truthful claims; product/price accuracy; no unsupported cure/proof claims; economics survive CAC/margin math.
- **Evidence:** offer sheet, unit-economics check, creative contact sheet, bounded lead/spend test where authorised; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge creative + landing + follow-up + economics as one funnel; then run the repo final-whole climb before ship/publish.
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
