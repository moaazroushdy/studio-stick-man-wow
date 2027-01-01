# Closa Animation-Only — كل فيديوهات Closa Studio أنيميشن

Standing user order 2026-12-17: **ALL Closa Studio videos must be animation.**
Applies to every Closa surface (@ClosaSales, @ClosaEG, TikTok @closa539) and
every future Closa queue item, in both studio trees.

## The rule (hard gate, never lowered)
1. Every Closa video is character animation: animated characters act the
   story on screen from Frame 0 to the last frame.
2. Motion reset every ~2s; no static shot >2s; no slide decks, no
   talking-head-only, no text-card-only, no static-image-with-voiceover.
3. Style lock per series, declared before production and held word-for-word
   in every prompt/shot: character design, palette, line/render style,
   background world. One series = one look; changing style mid-series
   requires a new series name.
4. Voice/captions support the animation, never replace it: if the story
   cannot be understood muted from the animated action, rework the shots.
5. Existing non-animated Closa assets are not re-published as new Closa
   videos; remake them animated first.

## قواعد إنتاج كلوزا — أمر المالك، تليجرام ١٣ ديسمبر ٢٠٢٦ ١٤:٢٤

قواعد المالك الخمسة لكل فيديو كلوزا: ممنوع الستيك مان، والاتجاه الرسمي البنت وبنت الأنمي، ومفيش ترقيم حلقات، ومفيش تكرار فورمت من غير أرقام، وكل فيديو بجملة أخيرة هي نفس جملة العنوان.

These override everything else in this file and in the Closa pipeline. The owner's words, verbatim:

1. ممنوع تنزيل فيديوهات الاستيك مان على قناة كلوزا. مش بتجيب مشاهدات ومش ناجحة.
2. الاتجاه الرسمي هو فيديوهات البنت (مريم) وبنت الأنمي — اشتغل عليهم باستمرار كخط أساسي، بزوايا كاميرا مختلفة وانتقالات حقيقية وهدوم مختلفة كل حلقة وخلفيات وأفعال أثناء الشرح، مش صورة ثابتة.
3. أي فيديو قايم لوحده مايتحطش عليه لفظ استكمال ولا جزء ولا تكملة ولا رقم حلقة يوحي إنه متسلسل. العنوان والوصف لازم يوصفوا الفيديو نفسه بس.
4. قبل ما تكرر أي فورمت تاني، اتأكد إن المحاولة اللي اتنشرت منه جابت أرقام فعلًا. لو مفيش رقم، استنى. لو الرقم وحش، الفيديو اللي بعده فورمت مختلف مش نسخة أحسن من نفسه.
5. كل فيديو: شخص حقيقي في موقف حقيقي، كان بيعمل إيه غلط، إيه اللي اتغير، وجملة واحدة تطلع بيها في آخر 3 ثواني — وهي نفس الجملة اللي العنوان وعد بيها. مفيش رقم على الشاشة من غير مصدر.

Restated by the owner on 20 December 2026 15:18 (app chat): «كلوزا عايزك تبطل تنزل فيديوهات استيك مان تانى وعايز فيديوهات بالشخصيات بتاعة القناة الاصلية».

Where each one bites: rule 1 at queue intake, before a slot is assigned · rule 2 at plan and look (cast, camera angle, wardrobe, background and on-screen action chosen per episode, not one still image) · rule 3 at packaging, so the title and the description describe this film only · rule 4 before any format repeats · rule 5 at script and at the last three seconds of the render.

**What this does not change:** the thresholds in `skills/gate_rules.src.json` stay as they are (`closa.animation_required`, `closa.motion_reset_s`, `closa.max_still_s`). Rule 2's "not a static image" is enforced by the gates that already exist, not by a new number.

## Pipeline wiring
- Idea/script: one declared **sales move** in the spec's `sales_move` field before the first line is
  written (someone asks / someone calls / a price said / a deal closed / a customer refuses / someone
  buys - see `closa-episode-writing` rule 3), and beats must be seeable animated actions (who moves,
  what changes on screen every ~2s), declared in the plan.
- Plan/look: style lock + cast/place locks written before render.
- Render: animated shots only (studio engine, Flow, Blender, or 2D/3D
  animation lanes); last-frame chaining where Flow is used.
- QC gate (animation QC, all must pass):
  - [ ] Characters animated in every shot; no static/talking-head-only shot
  - [ ] Motion/state change at least every ~2s; longest still <=2s
  - [ ] Style lock held across all shots (no style drift)
  - [ ] Story readable muted from action alone
  - [ ] Frame 0 shows the animated contest/stake, hook <=1.5-3s
- Publish: packaging states the animated format honestly; AI disclosure
  where generation was used.

## Gate rules (source: skills/gate_rules.src.json)
- `closa.animation_required` = true
- `closa.max_still_s` = 2.0
- `closa.motion_reset_s` = 2.0

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **Closa Animation-Only — كل فيديوهات Closa Studio أنيميشن** — Closa Animation-Only — كل فيديوهات Closa Studio أنيميشن
- **Candidates:** generate diverse art/visual candidates differing by silhouette, composition, palette, lighting, camera, pose, and motion language; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** beauty/appeal 25, story clarity 25, character consistency 20, motion readability 15, production feasibility 15.
- **Hard gates:** no crude placeholder as final; character/style locks preserved; anatomy/hands/text checked; safe zones respected.
- **Evidence:** contact sheet, character/style lock comparison, motion strip, mobile-size review, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge art inside the timed sequence with voice, captions, and platform UI; then run the repo final-whole climb before ship/publish.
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
