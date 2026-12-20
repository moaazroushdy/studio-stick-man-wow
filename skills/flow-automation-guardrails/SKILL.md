---
name: flow-automation-guardrails
description: Guardrails for automating Google Flow (Veo/Omni/Nano Banana) generation from an agent - ToS and credit audit before any automation, account/credit ledger, still-first and preview approval before credit spend, reference-image and character-sheet locks, last-frame chaining, policy-block handling, and a hard ban on stored cookies/tokens. Use before any Flow batch, ad generation, or CLI/MCP automation of Flow. Never lowers studio, Arabic, persona, or viral-probability gates.
---

# Flow Automation Guardrails

Consolidated 2026-12-17 from the awesome-video-skills study
(shorts-story + editing-music, ADOPT+MERGE rows). Original writing;
mechanisms re-expressed, no code copied.

## Attribution and licence boundary
- ffroliva/gflow-cli (MIT): the idea that Flow can be driven through a
  CLI/MCP surface (text-to-video, image-to-video, chaining, assembly,
  captions, TTS extras). Adopted as an *interface idea only* until the
  audit in section 1 passes; this skill ships no gflow code.
- JimLiu/baocut, YeJe-cpu/SeeCut, 0xpratzyy/subtle and other
  NOASSERTION sources in the study: method ideas only, never code,
  prompts, or assets. AGPL editors (OpenChatCut, pireel, Denkocut,
  OpenVibeCut, ViralMint): contract ideas only, never embed or fork.

## 1. Audit before automation (blocking, in order)
1. **ToS check:** read the current Flow/Google terms for automated
   access, account sharing, and commercial use. If automation is not
   clearly permitted for the account type in use, automation stops;
   the manual browser route remains the route. Record date + verdict.
2. **Account check:** which account, whose credits, what plan. One
   account per batch; never pool or rotate accounts to evade limits.
   Switching accounts is the agent's job when authorised, and the
   spent/active state of each account is reported, not guessed.
3. **Credit check:** balance read before the batch, cost per clip at
   the chosen resolution stated (e.g. 360p vs 720p tiers differ),
   batch total computed, and a stop threshold set. A batch whose
   total exceeds the threshold needs explicit approval first.
4. **Credential check:** no cookies, tokens, or passwords in any repo,
   prompt, log, or skill file. Browser-session automation that needs
   exported cookies is rejected outright (study: cookie-based Grok
   posting rejected for exactly this reason).
5. **Capability check:** if the tool's documented capability and its
   installed version disagree, report-and-stop (study merge:
   chengfeng-videocut runtime mismatch). Never improvise around a
   version gap mid-batch.

## 2. Spend discipline (still-first, preview-first)
- **Still first:** approve a still frame / character sheet / product
  reference before any video credit is spent (study merge: cookbook
  still-first approval). A wrong still costs one image; a wrong clip
  costs a clip.
- **Preview approval:** generate the cheapest acceptable preview tier
  first, get it judged, then upscale/regenerate only approved shots
  (study merge: Jaycheng 720p-preview-before-final discipline,
  adapted to Flow tiers).
- **One variable per regeneration:** prompt, reference, seed, or
  duration - never two at once, or the cause of improvement is
  unknowable. Log prompt + reference + result as assets.
- **Costed variants:** when variants are needed, price the matrix
  before generating (study merge: ViralForge costed editable
  variants). "Generate ten and see" without a cost line is refused.

## 3. Reference and continuity locks
- Real product reference image attached for every product shot; pack
  at natural real-life size, never family-size. A prompt sent without
  the reference invents the wrong product - this check is pre-flight,
  not post-delivery.
- Character sheet (front/side/expression) attached for recurring
  characters; same face/wardrobe across scenes is checked on the
  contact sheet, not assumed (study merge: huynhcongdac consistency
  checklist for long story).
- Chain by last frame: each clip's final frame is the next clip's
  start reference when continuity is required; record the chain map
  clip -> source frame so a broken link is findable.
- Spoken lines are listed per clip before generation and transcribed
  back after; a clip that omits a spoken line is flagged, captions
  carrying the line is a labelled workaround, not a pass.

## 4. Failure handling
- Policy-blocked clip: record it, do not retry the same prompt in a
  loop, do not reword to evade the block. Rewrite the scene or drop
  it, and report the gap in the count (e.g. 23/24).
- Credit exhaustion mid-batch: stop, report exactly which clips
  exist, which are missing, and when credits refresh if known.
  Never claim a batch complete from a plan.
- Garbled Arabic (voice or on-screen text) vetoes the clip
  regardless of visual quality - existing hard gate, unchanged.

## 5. Batch ledger (contract)
Every Flow batch writes one ledger row per clip:
```json
{"clip_id":"c07","account":"<label, never credential>","model":"<name>",
 "tier":"360p|720p","credits":0,"prompt_sha":"<hash>","refs":["<file>"],
 "chain_from":"c06:last_frame","spoken_lines":["..."],
 "status":"approved|preview|blocked|missing","output":"<path>"}
```
Batch closes only when ledger rows == planned clips and every row is
approved or explicitly reported blocked/missing.

## 6. Gate
No Flow output bypasses studio gate, motion_qa strip, Arabic
listening/typography veto, persona, or viral-probability gate.
Automation changes who clicks, never what passes.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **flow-automation-guardrails** — Guardrails for automating Google Flow Veo/Omni/Nano Banana generation from an agent - ToS and credit audit before any automation, account/credit ledger, still-first and preview approval before credit spend, reference-ima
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
