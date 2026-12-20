---
name: background-motion
description: Background Motion — حركة حاجات الخلفية (owner order 2026-12-19: clock, fan, flags, paper plane). Ambient life loops with numeric timing/easing/loop rules, subtlety budget so the hero stays focal, and SFX sync hooks (clock tick, fan hum, paper whoosh) for the sound-library layers. Pairs with background-art (hosts), scene-composition (planes), faces-expressions (crowd idle), character-rigging.
---

# Background Motion — حركة الحاجات اللي في الخلفية

Owner order: the background must LIVE — clock hands ticking, ceiling fan
turning, bunting swaying, a paper plane crossing — but never upstage the
hero. Ambient motion is seasoning with a budget, not a second film.

## The subtlety budget (hard rules)
- Total background motion energy ≤ 25% of hero motion: smaller amplitude,
  slower speed, lower contrast. If the eye leaves the hero during his beat,
  the loop is too loud — halve amplitude first, then speed.
- No background event starts on the hero's emphasis word; ambient beats sit
  in narration pauses or run continuously under them.
- Every loop declares: period, easing, amplitude, phase offset (nothing in
  the room moves in sync — synchronised sway reads as fake), and its SFX
  hook or deliberate silence with reason (every-transition sound law).

## Loop catalogue (numeric defaults, tune per film)
| Element | Motion | Timing | Easing | SFX hook |
|---|---|---|---|---|
| Wall clock second hand | step 6°/s, tiny overshoot settle | 1.0s steps | ease-out 120ms + 1.5° overshoot | tick on each step frame, ducked −18dB under voice |
| Clock minute/hour | continuous creep | real-time scaled ×60 in exam/time scenes | linear | none (silence declared) |
| Ceiling fan | rotate, 3 blades, motion-blur arc at speed | 1.6–2.4s/rev | linear after 1s spin-up | soft hum loop −24dB, starts/stops with scene |
| Bunting/flags | sway rotate ±3–5°, each flag phase-offset | 2.8–4.2s period | sine | none or faint cloth rustle on gust beat |
| Paper plane | bezier flight, bank into turns, loop-de-loop optional | 3–5s crossing | ease-in-out, speed varies with height | paper whoosh on pass, pan follows position |
| Curtains/plants | sway ±2°, leaf flutter | 3.5–5s | sine, two frequencies summed | none declared |
| Dust/light particles | slow drift + twinkle | 6–10s life | linear drift, sine alpha | none declared |
| Window light | slow intensity breathing ±4% | 8–12s | sine | none declared |
| Background cast idle | write (arm micro-move), look up, whisper lean, tap pencil | behaviour switch every 3–7s, staggered | ease-in-out 300ms | pencil taps/paper rustle sparse, −20dB |

## Crowd idle law
Each background character gets ONE idle behaviour from the catalogue plus
blink/gaze (faces-expressions). Behaviours desynchronise by random phase.
One crowd member may react to the hero's big beat (look up, gasp) — exactly
one, on the beat, as an audience surrogate. The rest keep living their
scene; a room that freezes when the hero speaks is a failed background.

## Implementation
Deterministic timeline (GSAP seek(t) or equivalent): every loop is a pure
function of t so frame-stepped render is reproducible. Phase offsets seeded
per element id, never Math.random() at render. Parallax: BG loops move with
their plane rate; fan/clock stay glued to the wall plane during camera moves.

## QC gates
- Motion QA strip: background pixels change every second (no dead room),
  hero region change dominates BG change (budget check).
- Loop seam check: first/last frame of each period match (no pop).
- SFX ledger: every audible loop has a hook entry with sync frame + level;
  silent loops declare silence + reason.
- 168px: ambient motion still perceptible as life, not noise.

## Bounded Hill-Climb Contract
- Candidates: 3–5 ambient sets (which elements live, amplitudes) screened on
  a 10s slice.
- Objective: room feels alive 30, hero focus kept 30, loop seamlessness 20,
  SFX sync quality 20.
- Hard gates: subtlety budget; no synced sway; ledger complete.
- Evidence: 10s slice, motion-QA numbers, ledger.
- Budget: micro–standard (beam 2–3, max 2 rounds, 3 final-whole).
- Ledger: film hill-climb ledger.

## Sources
Synthesised in own words from GSAP timeline mechanics, Rive state machines,
Lottie shape-layer loops, OpenToonz xsheet timing. Verified numbers in
references/sources.md. Nothing proprietary copied.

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
