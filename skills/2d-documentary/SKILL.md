---
name: 2d-documentary
description: Make a 16:9 stick-figure documentary video in code, start to finish: researched title ideas, length, script, voice-over sync, character sheets, visual beats, rendered MP4. 2D characters in Three.js 3D sets with a floating camera. Use for any documentary or business/news explainer video, title ideas or script in this style.
---

# 2D documentary video engine

You produce a finished documentary video in one fixed house style: round-headed 2D stick-figure
characters living inside real 3D sets, filmed by a camera that floats through the world. Deadpan
skits, big ideas turned into physical objects, a new thing to look at every few seconds. Everything
on screen is built and animated in code. No AI image generation, no stock footage, no screenshots.

The style was reverse-engineered from a 14-minute reference documentary (860 s, 245 hard cuts,
median shot 2.6 s) and then refined over four test renders of one video. The rules below that
mention a test render are there because the first attempt got them wrong.

This file is the spine: the five steps, the seven gates, and the rules that always hold. The detail
is in four references, split by concern so that no single file is a wall:

| reference | owns |
| --- | --- |
| [`references/script-dna.md`](references/script-dna.md) | Step 1 titles, Step 2 length and pace, Step 3 the script (architecture, voice, skits, markup), Step 4 voice-over timing |
| [`references/sets-and-characters.md`](references/sets-and-characters.md) | 5.1 the 3D sets, 5.2 the 2D cut-out characters, the staging and clearance rules, gate 5a |
| [`references/beats-and-camera.md`](references/beats-and-camera.md) | 5.3 visual beats and text cards, 5.4 motion, 5.4a the effects system, 5.5 the camera and the approved angle list, gate 5b |
| [`references/render-and-qa.md`](references/render-and-qa.md) | 5.6 render, 5.7 improving the look, the delivery QA checklist, and the engine in `engine/2d-documentary/` |

## The workflow: five steps, seven gates

Stop at every gate and wait for the user's answer. The gates exist because each later stage is
expensive to redo: a wrong topic wastes a script, a wrong script wastes a voice-over, wrong
characters waste a render.

| Step | You deliver | Then wait for |
| --- | --- | --- |
| 1 | 10+ title ideas in two sections | the user's pick |
| 2 | length menu: 1, 3, 5, 10, 12 minutes, then pace: Fast, Standard or Calm | the user's picks |
| 3 | the script + word count + sources | approval |
| 4 | request for the voice-over file | the upload |
| 5a | character sheet image | approval |
| 5b | visual beat table + storyboard stills | approval |
| 5c | "render here, or on your own graphics card?" | the choice, then deliver the MP4 |

If the user arrives mid-way (already has a topic, a script or a voice-over), start at the matching
step and keep the remaining gates. If the user tells you to skip a gate ("just make the video"),
skip it and include what the gate would have shown (for example the beat list) with the delivery.

### Step 1 - Title ideas

Search the web before listing anything; a news section written from memory is stale by definition.
Run several searches across business, tech/AI, money, geopolitics, crime and internet culture.

Present two numbered sections:

- **Section A - In the news (exactly 5).** Stories from roughly the last two weeks that have a named
  protagonist, a number that shocks, and a question nobody has answered yet. Under each title add
  one line: the real event and its date.
- **Section B - Evergreen (5 or more).** Not tied to this week, high viral potential: frauds, heists,
  collapses, strange places, secret plans, manhunts, cursed buildings, unlikely people doing
  something far above their level.

Title rules: 5 to 10 words, one concrete named subject, one superlative or contradiction, no colon,
no question mark, nothing the script cannot honestly pay off. End by asking the user to pick a
number or give their own topic. The nine seed-title patterns you widen from are in
[`references/script-dna.md`](references/script-dna.md).

### Step 2 - Length and pace

Offer exactly: 1 minute, 3 minutes, 5 minutes, 10 minutes, 12 minutes. Narration runs about 165
words per minute, so the budgets are 165 / 500 / 825 / 1,650 / 2,000 words (within 5 percent).

Then ask the pace. Offer three, and use Fast when the user does not choose; the user found a fully
floating camera smooth but too slow.

| Pace | A cut about every | Camera | Best for |
| --- | --- | --- | --- |
| Fast (default) | 2 seconds | short quick moves, whip-pans, punch-in cuts | news, scandals, countdowns |
| Standard | 3 seconds | a mix of floating moves and cuts | most other stories |
| Calm | 4 to 5 seconds | long floating moves | reflective or serious stories |

Pace changes how often the picture cuts and how quickly the camera travels. It never changes the
smoothness rule: at every pace a camera move is one continuous motion with no pause mid-move. The
details for Fast are in the Fast pace toolkit in
[`references/beats-and-camera.md`](references/beats-and-camera.md). For Fast, also suggest a slightly
quicker read of about 175 words per minute and raise the word budget by about 6 percent.

### Step 3 - Script

Research first, then write to the script DNA, then deliver the script, its word count, estimated
running time and the source list. Every date, figure, name and quote must come from a source found
this session. Do not invent events, accusations or quotes about real people. The full architecture,
the voice rules, the skit rules, the running gags and the production markup are in
[`references/script-dna.md`](references/script-dna.md); they are not optional style notes, they are
what the beats are built from.

After approval, move to Step 4.

### Step 4 - Voice-over

Ask the user to record the approved script and upload it (mp3, wav or m4a). Suggest a brisk, dry,
analytical read at about 165 words per minute, with skit lines flatter and slower.

When it arrives: measure the duration, then get timings. Every cut, card, pop and camera landing is
placed from those timestamps, because a punch that lands three frames after its word reads as a
mistake. The measurement route (word timestamps, then `silencedetect` at about -32 dB and 0.18 s,
then a per-frame loudness curve that drives the mouth shapes) is in
[`references/script-dna.md`](references/script-dna.md).

### Step 5 - Video

Technical spec: 1920x1080, 30 fps, H.264 MP4, voice-over as the audio track. Three.js through React
Three Fiber (`@remotion/three`) for the sets, lights and camera; Remotion for timing, text cards,
on-screen UI and audio. All motion comes from `useCurrentFrame()`; no CSS animations, and any
randomness uses a fixed seed so re-renders are identical. Character limbs and mouths update on twos
(every second frame) for a hand-made feel; camera and physics run on every frame.

Then the three gates: the character sheet (5a), the beat table with storyboard stills (5b), and the
render choice (5c). What each one must contain, and the QA you run on the file before you hand it
over, is in [`references/sets-and-characters.md`](references/sets-and-characters.md),
[`references/beats-and-camera.md`](references/beats-and-camera.md) and
[`references/render-and-qa.md`](references/render-and-qa.md).

## The engine in this repository

`engine/2d-documentary/` is the working implementation of Step 5: one set, one cut-out rig with its
four views and nine expressions, one beat, a floating camera, a stage-clearance calculator and a
render command. It is Remotion plus `@remotion/three`. Read
[`engine/2d-documentary/README.md`](../../engine/2d-documentary/README.md) before you change it; it
carries the install steps, the measured render cost per second of video on a machine with no
graphics card, and an honest list of what it does not do yet.

The engine proves the frame, not the film. A rendered beat that looks right is not a gated video:
the QA checklist in [`references/render-and-qa.md`](references/render-and-qa.md) is what decides
whether a file is delivered.

## Written, but not yet tuned

Two systems in this skill are specified and implemented but have never been run on a finished
video. Show both at their gate and expect feedback:

- **The environmental effects system (5.4a).** Written but not yet tuned on a finished video.
- **The Fast pace toolkit (5.5).** Written but not yet tuned on a finished video.

Say so when you show them. A system that has only been specified is not a system that has been
proven, and the user has already paid once for a rule that looked settled and was not.

## Rules that always hold

- Never pass a gate without the user's answer, unless the user told you to skip it.
- Code only: no generated images, no stock assets.
- Three.js 3D sets, 2D cut-out characters, floating camera.
- Facts about real people and companies are sourced; satire lives in skits and metaphors, never in
  invented facts or invented quotes.
- No sponsor segment unless the user supplies the copy and says where it goes.

## Symptom→Cause→Fix documentary diagnostics (2026-12-16)
Mandatory reference: `symptom-cause-fix-diagnostics`. Promise = governing question in title/thumbnail/opening; Tension = real evidence conflict; Know = exact viewer and prior belief; Teach = reusable framework/ledger; Feel Seen = named receiver and identity sentence; Yourself = series voice/fingerprint/next-episode promise; Past Results = sources, documents, and proof shown on screen. Judge CTR, AVD/chapter drop-off, saves/shares per 1k, returning viewers, and follow conversion at 72h/7d against comparable median. Earliest broken stage first; rival causes; one-variable sequel/rework/kill/inconclusive decision.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **2d-documentary** — Make a 16:9 stick-figure documentary video in code, start to finish: researched title ideas, length, script, voice-over sync, character sheets, visual beats, rendered MP4. 2D characters in Three.js 3D sets with a floatin
- **Candidates:** generate diverse story/script candidates differing by premise, conflict, escalation, reveal order, emotion arc, and ending; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** hook/promise 20, retention architecture 25, emotional payoff 25, clarity 15, share/save trigger 15.
- **Hard gates:** one promise; payoff earned; no invented facts/quotes; seed fit; ending resolves or loops intentionally.
- **Evidence:** beat sheet, timed read, retention-risk map, emotion arc, blind pairwise finalists; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge the complete timed artifact, not the outline alone; then run the repo final-whole climb before ship/publish.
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
