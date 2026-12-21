---
name: viral-mechanism-router
description: Route the film's mechanism by category, goal, duration and seed viewer before the script exists, which opening, which retention engine, which payoff fits this kind of film, with contraindications and the measured daily-study ranking behind each one. Load at Stage 0 / idea stage, and again when the owner asks for ideas. It does not write the script, the hook wording or the look.
---

# Viral mechanism router (راوتر الميكانيزمات)

A mechanism that does not fit the film's job makes it worse, not better. An incomplete-list board in a
values film that has no list to fill is decoration; a quote-only stickman film is the exact thing the
measured study below found at the bottom of its lane. This skill picks the mechanism *before* the script,
from what the category's own winners actually do.

## Declare these in the Stage 0 brief

- `category`, values/stickman · Closa sales · explainer · cartoon/what-if · kids · roblox · presentation ·
  documentary · product ad
- `goal`, stop-scroll · retention · completion · share · save · comment · sale
- `duration` and `platform`
- `seed_viewer`
- the **primary outcome of the category**: comprehension for an explainer, a sale or a lead for Closa, a
  completion and a share for a values Short, trust for a documentary.

A mechanism that distorts the primary outcome is rejected regardless of how viral it looks.

## Mechanism taxonomy

| Mechanism | Fits best | Goal | Contraindication |
|---|---|---|---|
| Incomplete-list open loop (an empty table fills row by row) | stickman, explainer, Closa, ad, documentary, presentation | retention / completion / save | fake or padded rows; a list with no real payoff |
| Process-first opening (the making, result last) | stickman, creator, explainer | stop / retention | a proven result-first reference structure |
| Presentation opening (topic + stakes + question in 2s) | every video | stop | title, logo, agenda or definition first |
| Before/after withheld | stickman, ad, animation | completion / share | the result shown in Frame 0 without a loop |
| Counter or race diverging | stickman, number explainers | retention | invented numbers |
| Comparison / ranking table | explainer, ad, documentary | save / share | unfair or unsourced ranking |
| Challenge timer / countdown | roblox, stickman, animation | completion | fake urgency |
| Misconception -> prediction -> mechanism | explainer | retention / save | definition first |
| Objection list fills | Closa, ad | sale / comment | strawman objections |
| Evidence board | documentary, true story | completion / trust | unverified claims stated as fact |
| Quest / rule checklist | roblox, animation | completion | rules changed mid-film |
| Retention by action (an unresolved physical task) | stickman, animation | retention | destruction bait |
| Contest / fight with a visible winner | stickman, roblox | completion / share | a winner nobody can see resolve |
| Scale ladder (each rung re-hooks: bigger than you think) | explainer | retention | rungs that do not each pay off |
| Acted objection scene (the call, not the lecture) | Closa, ad | sale | a talking head describing the sale |

## The Stage 0 tournament

1. Generate 5–8 mechanism combinations (opening + retention engine + payoff) that fit the declared
   category, goal, duration and seed. Screen them cheaply on paper or on the storyboard.
2. Score on a frozen rubric: seed clarity muted 25, retention architecture 25, primary-outcome fit 25,
   share/save/comment trigger 15, craft cost 10. Hard gates: Arabic quality, truth of claims, safe zones,
   category outcome.
3. Keep a diverse beam of 3; blind pairwise the finalists; refine one lever at a time, max 2 rounds per
   stage, final whole max 3; stop on plateau, noise or budget.
4. Declare the chosen mechanisms, the row/beat timings, and the measurement plan (VVSA, APV/completion,
   rewatch, share/save/comment, sale) in the brief.
5. After publish, log predicted against realised per category. Only measured outcomes re-rank this table.

## What the daily 100-video study has already measured

Two studies are in `references/`, both with their coverage stated honestly (frame inspection 100/100,
full transcripts 61–63/100, not 100 full watches, YouTube throttled downloads). The findings that
changed a rule here:

- **Stickman: action, task or contest beats a quote, by a lot.** 2026-12-20: top-5 action/task stickman
  averaged 16.6M views; motivational-quote stickman in the same pool had a median of 3,724. 2026-12-21
  sharpened it: fight/vs stickman median 139,019 views against 2,005 for non-fight, roughly 69×.
  **Rule taken:** a values/stickman film needs a visible job, contest or board that resolves on screen,
  with the wisdom as the verdict line, not as the whole film. Quote-only staging is rejected at Stage 0.
- **Closa: act the objection, don't lecture it.** A real sales-call example at 1.51M beat a motivation
  talking head at 593K, a one-minute pitch at 226K and pricing-psychology explainers at 7.7K–88.5K.
- **Explainer: open on the stake, define last.** Scale-ladder topics (median 23.5M) carry a subject as a
  ladder of comparisons, each rung a partial payoff and a new open loop.
- **Packaging: numbered specificity plus a quantified promise** is the mechanism; the percentage itself
  is usually unmeasured, so we do not repeat it as fact.

The studies also list what they **rejected**: "guaranteed viral" claims, unmeasured percentage promises,
paid brand catalogue views used as organic proof, creator-reported retention benchmarks stated as
platform law. Keep that list; it is the difference between a study and a scrape.

## Idea mode («اديني أفكار»)

When the owner asks for ideas for a film, do not hand back one idea. Classify the film (category, goal,
duration, seed), mine every fitting proven mechanism for that category, generate the practical
combinations each with its Frame 0, open loop, payoff timing, evidence, contraindication and production
cost, run the tournament above, then present the classification, the ranked ideas with their reasons, and
the one recommended build. Ideas when he asks for ideas; a build only on his order.

## Overlaps, and who wins

- `skills/hook-taxonomy-mandatory/` owns the hook's 36 types and the declaration fields. It wins on the
  hook. This skill chooses which mechanisms surround it.
- `skills/trend-idea-mining/` owns the trend pull and the demand brief. It wins on where the demand
  evidence comes from.
- `skills/incomplete-list-open-loop/`, `retention-by-action/`, `presentation-opening-video/` own their
  patterns' numbers. This router points at them; it does not restate their rules.
- `skills/virality-and-algorithm/` owns the platform-behaviour model. This skill is downstream of it.
- `skills/bounded-hill-climbing/` owns the tournament mechanics. The budget here is an instance of it.

## Bounded Hill-Climb Contract

- **Candidates:** 5–8 mechanism combinations that differ by opening, retention engine and payoff.
- **Objective (frozen first):** the rubric above; hard gates are Arabic, truth, safe zones, category fit.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement; standard = 5–8 screened to beam 3, max 2
  rounds per stage, final whole max 3; deep only by explicit owner order.
- **Evidence:** the paper screen, the storyboard, then the analyzer's BEFORE score on the winner.
- **Stop:** target reached, two no-keep rounds, gain inside noise, or budget spent.
- **Ledger:** mechanisms tried, the lever, the evidence, the keep/revert, the next hypothesis.
