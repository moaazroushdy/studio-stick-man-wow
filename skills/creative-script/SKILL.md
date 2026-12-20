---
name: creative-script
description: Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same turn, the same payoff shape - sharpened rather than replaced, then written in Egyptian Arabic that lands in one line. Load it before a premise exists.
---
# Creative script: the idea, then the line
The rules library says how to build a film. It does not say what to say. This skill is where the saying is decided, and its first law comes from the user himself: **no invented premises.**
## 1. The source law
A film starts from a named video we measured: an id, a view count, and the structure we are taking from it. Not "inspired by". Not a theme. The turn and the payoff shape are copied, the surface is ours.
- The plan file names `source_video: {id, views, structure}` before a script exists.
- `build/plan.py` refuses a source we have not torn down, and `gate.py` refuses a plan with no source. That is deliberate: a new video earns its place by being torn down first.
- If the user hands us a premise of his own, that premise wins and the plan says so plainly (`source_video: user`), rather than dressing an invented idea in a borrowed id.
What a teardown gives us is the **shape**, not the subject:
| Source (views) | The structure to reuse |
| --- | --- |
| ipxkqTZj6P8 (55M) | premise in the title, N attempts, absurd failure as the payoff |
| nh37LqGWfwU (28M) | small figure against a bigger threat, impact frames, a twist at the end |
| p9O7gTVIf6Q (43M) | the challenge in three words, a failing answer shown first, the winning answer last |
| jWFAWvPGqt4 (27M) | numbered promise plus a refrain, the same two words opening each item |
| uwitWUcnC7U (88M) | four words, the promise stated first, then delivered |
| AgsHs9AnKvk (36M) | a puzzle named, attempts fail, the mechanism revealed at 85% |
| fHyQSQd6fQ4 (20M) | one scene animated in place, the turn is a colour shift |
| 8TRNiaYDchM (40M) | an incident with a number, an absurd detail, a one-line moral (needs a voice) |
| Q0BOH_s9gSU (26M) | one sentence in two halves, the second half reframes the first (needs a voice) |
| jVPR4mnGHiw (85M) | a contrast case with no single idea: craft only, not a structure to reuse |
## 2. Sharpen the turn, do not change the idea
Same shape, higher contrast. Five ways to sharpen, in order of yield:
1. **Raise the stake in the last frame.** The payoff must change something visible (a door opens, a wall was never a wall), not confirm something.
2. **Make the failed attempts different in kind, not degree.** Ladder, then catapult, then a knock: each failure teaches a different lesson, so the viewer cannot predict the next.
3. **Cut the setup.** If the first 2 seconds explain, delete them and start inside the action.
4. **One idea, one line.** If the film needs a sentence with "and" in it to describe, it has two ideas.
5. **Let the last caption land the turn, not the summary.** The last line names what changed; it never repeats the premise.
## 3. The one-line test
Before anything is built, the idea must pass:
- Can it be said in one line, with a turn in the second half? ("He tries three ways over the wall; the wall was a door.")
- Does the payoff land at 83-95% of the length? (measured in all ten teardowns)
- Would a muted viewer understand it from the pictures and six short captions?
- Does the first frame already contain the promise or the threat?
If any answer is no, the idea is not ready. Rewrite the idea, not the film.
## 4. Writing the Arabic line
Egyptian Arabic, spoken register, never formal. The caption is what a person would say out loud, not what a headline would print.
- **Six words or fewer** per caption, one idea per caption, 1-3 seconds on screen.
- **The turn word goes last.** Arabic reads right to left, so the emphasised word is the one the eye reaches at the end of the line; the accent colour sits on it.
- **Verbs, not nouns.** "قام خبط" beats "الخبط" because the body does something.
- **One dialect marker per line** ("عايز", "قام", "خبط", "ولا") tells the viewer this is Egyptian; two or more reads as costume.
- **No moral stated early.** The viewer must not be told the lesson before the film has earned it (virality-and-algorithm/L1).
- **Read it muted.** If the captions alone do not carry the story, the pictures are decoration.
## 5. What this skill hands over
1. The idea in one line, with its turn.
2. The source video id, its views, and the structure taken.
3. The caption list in order, each with its emphasised word.
4. The shot list, written to scene-description's format.
Then movement-and-animation owns how it moves, and the gate decides whether it is finished.
## 6. Hook batching, 4 S's & 25-title scoring matrix (30M+ viral standard)
1. **Triple Hook alignment (0-2s):** Visual hook + on-screen text + audio/VO must all communicate the exact same Subject + Stakes with Speed and Super Clarity (4 S's). Never write a clever line on an unrelated image.
2. **Batch 6-10 hooks across 3+ archetypes:** Never pick the first hook written. Generate at least 6 hooks across distinct patterns (broken expectation, consequence first, snapback reversal, live counter) and keep the clearest muted winner.
3. **25-Title Scoring Matrix:** Draft 25 titles, score each 0-3 on `(Curiosity + Specificity + Emotion)`. Ship ONLY a title scoring `7+/9`.
## 7. Seven-sweep polish, Egyptian AI-tell purge & zero-invention
- Read `skills/brand-context.md` and `skills/ar-ai-tells.md` before finalizing any Arabic line.
- Run seven fast sweeps on the script: `Clarity -> Voice -> So What -> Prove It -> Specificity -> Emotion -> Zero Risk`.
- **Zero invention:** Never invent statistics (`"99% of people"`). Write `[NEED: source]` until verified or delete the claim.
- **Write backward:** Nail the exact final twist line (`IDEAS DON'T ROLL. MOTION DOES.`) and cut dead seconds right after payoff.

## Lessons from teardowns
- [script] Build every short backward from its visual payoff line, keep language at 5th-grade simplicity, and end immediately after payoff or loop into frame 0. (source: jpj3u8o8pv0, 13932201 views)
- [script] Never state the lesson before demonstrating the contrast; pair a visible failing attempt against the winning answer and cut all filler setup. (source: p9O7gTVIf6Q, 43M views)
- [script] Serialized moral dramas are the second engine beside trait races: 40-48s underdog parables with recurring themes, a twist, and direct sequels, built on universal archetypes (underdog vs doubter, talent vs hard work, self-sabotage vs perseverance) that hit across age and border. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)
- [script] Invisible psychology needs a visceral metaphor: burnout, obsession and overthinking become a wheelless cart, a mine tunnel, a body breaking on a bar - if the trait cannot be drawn as physical cost, the premise is not ready. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)

## Emotional voice storytelling (2026-12-14)
Mandatory companion: skills/emotional-voice-storytelling/SKILL.md — the
voice reacts with feeling while telling the story: emotion-arc mapping
per beat, character-emotion description while speaking (inner state,
body, breath, pace, pitch, volume, pauses, emphasis), voice-direction
sheet, brain-immersion mechanics, 7/7 QC. Load it at script, plan,
audio and gate stages; its declarations (voice.lane / voice.emotion_arc /
voice.sheet / voice.peak) are gate-checked and undeclared is a refusal.
Silent films carry the same arc through captions, music and foley.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **creative-script** — Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same turn, the same payoff shape - sharpened rather than replaced, then writ
- **Candidates:** generate diverse text/script candidates differing by angle, wording, structure, rhythm, typography, and call to action; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** clarity 30, audience fit 25, retention/persuasion 20, correctness 15, readability/safe-zone fit 10.
- **Hard gates:** correct Arabic shaping/RTL; selective tashkeel only; no broken glyphs; claims truthful; text inside safe zones.
- **Evidence:** rendered-frame glyph check, read-aloud/transcribe-back where spoken, safe-zone overlay, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check words with visuals, voice, timing, and platform overlays together; then run the repo final-whole climb before ship/publish.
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
