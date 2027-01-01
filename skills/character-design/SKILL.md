---
name: character-design
description: Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it before animating any person, creature or mascot, and when a character looks generic, stiff or unreadable. It does not decide wardrobe (costume-and-wardrobe) or timing (movement-and-animation).
---
# Character design
A character in a 30-second film has to be legible in one glance and expressive in one frame. Two properties, in that order.
Contributes to studio-standard: gate G4, factors P3, P4, P10, M7.
## 1. One drawing family
Every character in the film is drawn by the same hand: same line weight, same corner treatment, same fill rule, same eye construction. If the operator is a clean vector stickman and the customer is a wobbly sketch, the film reads as assembled from two projects.
Decide the family once:
- **Line**: weight in px at the design plane (e.g. 6px at 1080 wide), slightly irregular or perfectly even, but one choice.
- **Ends**: round caps, always, or square, always.
- **Fill**: outline only, or flat fill inside the outline, never both across the cast.
- **Head**: shape and how the face sits in it.
## 2. Proportions that read
For a stickman-family cast: **4 to 4.5 heads tall**, long single-line torso and limbs, small oval hands and feet. That proportion reads as an adult at any size. A 2.5-head chibi reads as a child or a mascot, which is a different film.
At 1080 wide, the head is roughly 90-120px in a full-body shot. Anything under 40px tall for a character means the face is gone: do not write an expression beat for a character that small.
## 3. Silhouette and staging
- Each character has a dominant silhouette difference (shared with costume-and-wardrobe).
- **Faces carry the beat.** Eyes plus brows plus mouth, three parts. A single worried face reused for the whole film is the most common way a drawn film feels dead.
- Expressions needed for a 30s film: neutral, alert, alarmed, defeated, satisfied. Five is enough, if the brows and the mouth both change.
- Body acts with the face: lean, shoulder direction, weight on one leg, hands doing something. A front-facing pictogram with a swapped mouth is not acting.
## 4. Drawing order for a shot
1. Block the pose as a stick skeleton: spine, shoulders, hips, limbs, head centre.
2. Place contacts first: hands on the object, feet on the ground.
3. Draw the outline over the skeleton, one line family.
4. Add the face last, at the exact beat the expression changes.
5. Check the silhouette filled black, at 40px.
## 5. Reuse and continuity
- Keep a cast sheet: one image with every character, neutral pose, labelled.
- Reuse the same drawing code for the same character in every shot. Do not redraw the operator per scene, or the proportions will drift and the audience will feel it without naming it.
- A character can be simplified further at small sizes, never elaborated.
## 6. Your check
- Silhouette test at 40px: distinguishable, black filled.
- Expression test: five expressions exist and differ in brows and mouth, not only in a caption.
- Contact test: hands touch what they hold; feet are planted.
- Family test: every character has the same line weight and fill rule.
- Proportion test: 4-4.5 heads tall, head 90-120px in a full shot.
- The face is never covered by a caption.
Hands the cast sheet and the drawing functions to movement-and-animation, and the pose set to production-design so props fit the hands.
## 7. The faceless 3D-shaded capsule mannequin (comparison-lane standard)
When a film uses the dark-stage comparison grammar (`jpj3u8o8pv0`, 13.9M views), do not draw thin 1-stroke lines or cartoon eyes/mouths:
- **Faceless spherical head**, ~5.4-5.7 heads tall (`h ~ 370-380px`, `HEAD_R ~ 0.088*h`), no eyes or mouth; posture and spine angle carry 100% of the emotion.
- **Capsule limbs & torso with directional shading**: dark outer outline, mid-grey shadow body, offset light-silver core + bright specular highlight toward the overhead spotlight, and darker tone on far limbs (`back leg -> back arm -> torso -> head -> front leg -> front arm`) for immediate 3D depth.
- **Grounded oval shoes & rounded hands**: hands and feet are solved via 2-bone IK (`solve_ik`) so palms touch the stone/marker and soles stay flat on the floor with zero gap or air-floating.

## 8. Trait / drawing / hair system — كل شخصية ليها صفات ورسمة وشعر (owner order 2026-12-21)

Owner: «هما فى الفيديو كل شخصية ليها صفات ورسومات وشعر، فين الكلام دا؟ ظبطه
فى الاسكيلز» — reference `XsGxLAZHxaU` (Not an Extra grammar, measured in
`teardowns/XsGxLAZHxaU.md`; cast observations + worked cast in
`skills/notanextra-whatif-story-engine/references/character-traits-hair.md`).
This section is the law for that lane and the default cast system for any
black-round-head film. It **supersedes §2's thin-limb proportions inside
this lane only** (wide solid suit, thick sleeves/pants, NO stick limbs);
other lanes keep §1-7. Identity formula, never broken:

> **character = trait (readable in behaviour) + hair silhouette + suit HEX
> + body silhouette + default face.** Change any one and it is a new
> character; share any two with a cast-mate and the audience merges them.

### 8.1 Per-character trait sheet (filled BEFORE any drawing)
One sheet per named character, written before the script's second draft —
the trait must cause at least one gag/decision, or it is decoration:
| field | rule |
|---|---|
| name / role | story function in 3 words (hero, calm judge, proud neighbour) |
| personality | ONE dominant trait + ONE contradiction (loud brain, but honest) |
| want | what they chase on screen, visible as an object/action |
| flaw | the trait's cost; the flaw must fire at least once per film |
| silhouette | body class (§8.4): tall-broad / standard / stocky / slim / child / stooped |
| proportions | height vs hero (ratio), head % of height, width factor |
| hair | catalogue id (§8.3) + hair colour HEX — never "some hair" |
| suit | HEX + shoe HEX + the one accessory (or "none, declared") |
| default face | catalogue id (§8.2) = their resting trait made visible |
| behaviour tell | one repeatable gesture/posture (stamp tap, hat touch, sleeve tug) |
| voice/bubble tell | sentence length / bubble style if the film has one |
Crowd/extras get a 1-line sheet (trait word + hair id + suit HEX) — crowd
is still cast, never clones (reference crowd at 0:12: six people, six
hair+suit combinations).

### 8.2 Head-size law + face catalogue
**Head-size law:** solid near-black `#0C0E11` round head, diameter
**24-28% of figure height** for adults (hero 26%), **30-34% for children**,
22-24% for tall authority (smaller head = more imposing). No nose, ears,
or neck; head overlaps torso by ≥12% of head diameter — zero gap at every
tilt (faces-expressions invariant 1). **White rim light on ONE edge only**
(right edge default): arc stroke ≈1.2% of figure height, `#EEF3F6`,
covering ~120° of the head's right side + continuing onto the right
shoulder. Rim on both sides or a full outline = wrong family, reject.
Face sits low-centre: eye line at 52% of head diameter from crown, eyes
spaced 36% of head radius each side of centre, mouth at 72%. White marks
only; mouth width ≤45% of head radius; NO teeth grids (friendly-appeal
veto). Expression = eye/mouth shape swap (movement-library sheet); the
**default** face is trait, the swaps are emotion:
| face id | eyes | mouth | trait it declares | emotion swaps it takes well |
|---|---|---|---|---|
| `half_lid` | thick slanted lid bar + small white under-eye | tiny flat dash | sleepy, deadpan, unimpressed (hero default) | shock (wide dots+O), happy arcs |
| `calm_dot` | small round dots | small arc smile | calm, kind, in control (officer) | determined angled slits |
| `glasses` | white ring glasses + dot pupils + bridge | flat dash | judge, keeper, intellectual authority | O-mouth shock inside rings |
| `side_glance` | white ovals, pupils pushed to one side | small wavy line | proud, suspicious, caught-out | half-lid smug |
| `warm_closed` | closed happy arcs (∩ ∩) | open arc smile | warm elder, mom, content | sad droop (inner-up lids) |
| `bright` | big round whites, dark pupils low | open half-disc smile | curious child, optimist | shock, closed-arc laugh |
| `angled_slit` | slits slanting down-in | tight flat line | determined, angry, rival | half-lid cooldown |
| `shock` | huge round dots | small white O | panic beat only — never a default | — |
Blink/gaze laws from faces-expressions apply unchanged (blink 120-180ms
every 2-4s staggered, gaze saccade before head turn).

### 8.3 Hair catalogue — الشعر هو بطاقة الهوية
Hair is drawn in 2-3 marks maximum, readable at 168px, and is the FIRST
identity read (before suit colour). Black hair merges with the black head,
so black styles read by **silhouette mass outside the head circle** or by
**strand lines in a lighter tone** (gold-brown `#B08D57`, silver
`#C9CDD6`, grey-blue `#8E97A8`, white curl marks). Placement is given as %
of head diameter (HD) / head radius (R) from head centre.
| hair id | trait / age / culture read | drawing instructions |
|---|---|---|
| `strand_fringe` | young adult hero, ordinary, a bit tired | 4 concentric arcs top-left quadrant, gold-brown `#B08D57`, stroke 5.5%R, radii 98/85/72/59%R, spanning ~95° from left edge to top-centre; rest of head bare |
| `side_sweep` | neat professional, older teen | 2-3 long arcs sweeping left-to-right across the crown, grey-blue or silver, stroke 5%R, ends tapering at right temple |
| `bun` | composed woman, judge/teacher/mom-at-work | solid black circle Ø55%R sitting on crown (centre 105%R above head centre, overlapping head 20%) + 1 thin sweep arc across crown so bun reads as hair, not a ball |
| `long_straight` | young woman, calm, elegant | two black panels hugging head sides from crown to 170%R below centre (≈shoulder/waist), panel width 30%R, straight inner edge, slight outward flare at ends; drawn BEHIND torso |
| `long_silver` | warm elder, grandmother, wisdom | as `long_straight` but silver `#E3E7F0` wavy panels (gentle S-curve) + 3 silver crown arcs; silver = age read instantly |
| `bob` | brisk woman, cashier, neighbour | black side panels ending at chin level (100%R below centre), blunt horizontal cut, width 32%R; optional coloured headband arc (teal/red, stroke 7%R) |
| `afro_curly` | joyful kid / expressive adult, Black hair culture honoured as shape | ring of 12-16 overlapping black circles Ø55-65%R around crown+sides down to eye line, + 5-7 white curl arcs (small C marks) on the front row — the white curls are what separate hair from head |
| `spiky` | rebel, rival, hyper kid | 5-7 black triangles along crown arc, height 35-50%R, uneven heights, tips slightly bent one direction |
| `bald_rim` | elder man, keeper, monk-calm | no hair mass; 2 short silver arcs above the ears (side tufts) OR bare head + glasses; the white rim + face carry identity — declare it, never default to it |
| `cap` | officer, guard, delivery, authority | navy `#232946` half-disc cap covering top 38% of head + brim bar wider than head (108%HD) at 30% above eye line + one gold badge dot; cap colour ≠ suit colour |
| `hat_prop` | comic neighbour, proud eccentric (cone hat) | the prop IS the hair slot: one absurd hat worn with total pride (traffic cone, colander, tiny crown); drawn solid, 60-90%HD tall, never explained in dialogue |
| `hijab` | hijabi woman, chic and dignified (Noura law applies) | smooth wrap silhouette: head circle extended into a teardrop drape to shoulders, face oval window (black face inside), one fold arc + under-chin curve; colour is her identity HEX, outfit stays chic — never a shapeless sack |
| `ponytail` | sporty girl, trainer, runner | black mass arc on crown + tail panel from back-top of head falling to 150%R, width 34%R, slight curve; hair tie dot in accent colour |
Rules: hair never covers eyes; hair mass never exceeds 45% of HD above the
crown (except declared `hat_prop`); a character keeps the same hair id +
colour in EVERY shot including night palette (hair does not recolour);
silhouette test: hair alone, head filled black at 40px, must name the
character.

### 8.4 Drawing construction (proportions as % of figure height H)
Draw in this order, every character, every shot (same code path):
1. **Contact shadow**: soft ellipse width 34%H under feet.
2. **Back hair** (`long_*`, `ponytail` tail) behind everything.
3. **Pants**: two thick tapered legs, width 8.5%H at hip → 6.5%H at ankle,
   hip line at 60%H from crown (legs 40%H), slight stance gap; far leg
   one shade darker (×0.72). NO stick lines — a leg thinner than 5%H is a
   defect in this lane.
4. **Shoes**: flat ellipses 10%H long × 3.4%H tall, character shoe HEX,
   toe pointing outward 5°.
5. **Torso — wide solid suit/hoodie**: width 30%H (×width factor:
   stocky 1.18, broad authority 1.12, slim 0.94, child 0.92), shoulders
   rounded (radius 5%H), tapering to 88% at hip; flat fill, no outline,
   no gradient. Shoulder line sits under the head overlap (§8.2).
6. **Suit details** (all three, always): centre zipper line darker shade
   (×0.72) width 1.2%H; **two white drawstrings** from collar, length
   11%H, width 1.4%H, white dot ends; **highlight streak** lighter tint
   (suit mixed 35% toward white) vertical on left chest width 1.6%H +
   shorter streak on left sleeve. These three marks are the reference's
   fingerprint (ref_300) — missing drawstrings = wrong film.
7. **Sleeves**: thick tapered arms width 7.5%H at shoulder → 5.4%H at
   wrist, black dot hands Ø6%H; far arm darker shade; arms keep their
   own edge against torso (darker far side does this).
8. **Head + rim** (§8.2), then **hair** (§8.3), then **face** (§8.2),
   then the **one accessory** (stamp, badge, cone, bubble) last.
Height classes vs hero: authority 1.04-1.08, interviewer/peer 0.96-1.00,
stocky comic 0.90-0.94 but widest, elder 0.92-0.96 with 2-4° stoop,
child 0.62-0.70 with head 30-34%.

### 8.5 Cast diversity rules (hard gates)
- **No two named characters share hair id + suit HEX + silhouette class**
  — and in practice no two share ANY two of the three. Crowd: no exact
  repeat within one frame; rotate ≥4 hair ids and ≥4 suit HEXes.
- Suit HEXes in one cast must differ in hue family, not just lightness
  (teal/sage/blue are three families only if saturation/value also step;
  when in doubt, spread around the wheel: teal, coral, sage, pink, cream,
  lilac, navy, violet).
- One `hat_prop`, one `glasses`, one `bald_rim` per cast maximum — rare
  reads stay rare or they stop reading.
- Age/gender/culture spread is cast design, not tokenism: hair catalogue
  ids are chosen so a muted 2s glance sorts the cast by age and role.
- Hero is never the most decorated character; hero = plainest hair
  (`strand_fringe`) + mid suit + default `half_lid`, so everyone else
  reads as "more" against him.

### 8.6 Character lock sheet (verbatim template — fill once, never edit mid-film)
```
CHARACTER LOCK — <name> (<role>): trait <dominant + contradiction>;
want <visible want>; flaw <cost that fires>. Silhouette <class>,
height <ratio>× hero, width factor <x>, head <n>% of height.
Hair <catalogue id> <HEX> (drawing: <marks + placement %HD>).
Suit <HEX> wide solid hoodie, zipper darker, 2 white drawstrings,
left highlight streak; pants <same/darker HEX>, shoes <HEX>.
Face default <face id>; swaps by eye/mouth shape only; white rim
right edge only. Accessory (one): <...>. Behaviour tell: <gesture>.
Never: stick limbs, neck gap, rim both sides, teeth, hair change,
suit recolour at night, second accessory.
```
Copy the filled lock verbatim into every scene spec (locks-and-palette
law). A lock that fits two characters is rewritten until it fits one.

### 8.7 Gate checklist (cast gate, before start-frame approval)
- [ ] Trait sheet exists for every named character + 1-line crowd sheets;
      every flaw fires on screen at least once.
- [ ] Lineup proof rendered: full cast side by side on flat lavender
      `#B8A8D9`, floor `#755296`, name+trait labels; judged at 168px and
      grayscale — every character named correctly by hair+silhouette
      alone, suits still separable in grayscale by value.
- [ ] Diversity: no shared hair+suit, no shared hair+silhouette, hue
      families spread, rare reads ≤1 each.
- [ ] Construction: head 24-28% (child 30-34%), rim one edge, drawstrings
      + zipper + highlight on every torso, sleeves/pants ≥5%H thick,
      head-torso overlap with zero neck gap in extreme poses.
- [ ] Face defaults match traits; expression sheet (8 swaps) exists;
      blink/gaze invariants declared in shot list.
- [ ] Locks filled from §8.6 verbatim into scene specs; beauty rubric
      avg ≥8 / no axis <7 on the lineup (first-time-right-art).

This cast gate is human QC. `cast.trait_hair_sheet_required` is `[declared, QC-enforced]`: no code
reads it; the reviewer confirms every sheet and the lineup before start-frame approval, and a cast
without them is refused at review, not by a script.

### 8.8 Bounded hill-climb contract (cast stage)
Already present below (§ Bounded Hill-Climb Contract) — cast-specific
binding: candidates = 3 cast lineups differing by hair/suit/silhouette
assignment (not recolours of one lineup); objective = identity read at
168px 35, trait read muted 25, diversity 20, beauty 20; hard gates =
§8.5 + §8.7; evidence = lineup PNG + grayscale/168px crops; budget micro
(3 candidates, beam 2, 1 refinement + 1 final); one lever per refinement
(hair assignment OR suit palette OR silhouette spread); ledger in the
film's QC file with owner verdict.

## Lessons from teardowns
- [character] Use a faceless 3D-shaded capsule mannequin (dark outline, directional highlight, darker back limbs, oval shoes, IK-pinned hands) instead of thin 1-line cartoon stick figures for dark-stage comparison films. (source: jpj3u8o8pv0, 13932201 views)
- [character] Trait-roster ensemble: recurring trait characters with known dynamics (Motivation impulsive and quits early, Discipline steady and methodical, Obsession unhinged and breaks its own body to win) so returning viewers read the cast before a word appears; keep each trait's silhouette, color and behavior consistent across films. (source: MindFrame-case-study, pasted by user 2026-12-12; creator-reported evidence b)

## 9. Facial-hair trait law — الدقن صفة معلنة مش زخرفة (owner law 2026-12-21)

Owner correction on «خطوة واحدة تكفي»: «شيل الدقن بتاع الواد دا» —
the young hero had been given a beard nobody declared. Law:

- **A beard (or moustache/stubble) is a DECLARED trait per character**,
  chosen for age/role/story — elder/wisdom, authority, a specific
  profession or period — never a default decoration the drawing adds
  on its own, and never copied across the cast.
- **Young hero = clean-shaven by default.** A young lead gets facial
  hair only when the owner explicitly orders it for that character;
  absent that order, clean-shaven is the lock and any beard on him is
  a defect to remove, not a style choice to defend.
- **The cast/trait sheet (§8.1) and character lock (§8.6) must declare
  facial hair explicitly for every named character** — one of:
  `clean-shaven` / `stubble` / `moustache` / `trimmed beard` /
  `full beard` / `white elder beard`, with colour HEX. Silence in the
  sheet = clean-shaven; the renderer never invents it.
- Facial hair, when declared, is part of identity: same shape/colour
  every shot (like hair id + suit HEX), counts toward the §8.5
  diversity read, and gets secondary motion in the rig
  (character-rigging anti-robotic law) instead of moving as a rigid
  plate glued to the jaw.
- Worked example («خطوة واحدة تكفي», owner 2026-12-21): **Youssef
  (young hero) = clean-shaven** — beard removed at owner order;
  **Salem (elder) keeps his white elder beard** — it is his declared
  age/wisdom trait. Same film, two opposite declarations: that
  contrast is cast design, not inconsistency.
- Gate: lineup/cast-sheet check names each character's facial-hair
  declaration; a beard appearing on a character whose sheet does not
  declare one (or missing on one whose sheet does) = FAIL before
  start-frame approval.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **character-design** — Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it before animating any person, creature or mascot, and when a character looks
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

<!-- character-beauty-law:v1 -->
## Character Beauty Law (owner order 2026-12-21, BY DEFAULT)

Every character is designed to be **beautiful first, funny/cute second**.
Crude, lopsided or "kindergarten figure" drawing is a gate failure, not a
style. This law sits above lane grammar (stickman / suit-cast / painted
cartoon): the lane decides simplification, never appeal.

### Appeal construction
- **Proportions:** declared head-unit ratio per cast (hero 5.5-6.5 heads
  painted lane, chibi/kid 3-4, suit-cast round-head per reference lock);
  head, torso, limbs in harmonious ratio, no accidental long neck, tiny
  hands, or legs of unequal length. Symmetry where anatomy is symmetric.
- **Face:** big expressive eyes (iris + highlight + upper-lid line, gaze
  readable at 168px), brows that carry emotion, nose/mouth placed on a
  declared face grid (eyes ~mid-head, mouth below nose with breathing
  room), soft cheek volume. No scary, hollow, or mismatched eyes.
- **Silhouette:** clean, readable in pure black at 168px; hair mass,
  shoulders, costume shape identify the character without colour/face.
  No tangent limbs merged into torso, no detached head/hands.
- **Hair:** groomed shape with a designed silhouette (mass + 2-3 strand
  breaks + highlight band), never a scribble cap or bald-by-accident.
  Hijab, when cast, is elegant draped cloth with fold logic, same bar.
- **Costume:** elegant, fitted, trait-coded (palette-and-costume-casting);
  clean edges, declared accessory max 2, shoes/feet finished, never
  placeholder rectangles.
- **Facial hair is a declared trait**, never an accident of shading:
  young hero = clean-shaven by default; beard/moustache only when the
  cast sheet declares age/role/status reason, drawn as a groomed shape
  with clean cheek/neck lines.

### Beauty rubric gate (proof frames, before render)
Score the character lineup + face close-up + full-body proof frame,
0-10 per axis: **face / proportions / silhouette / hair / costume /
colour**. Pass = **average >= 8 AND no axis < 7**. Any axis < 7 = redesign
that axis (one lever, bounded rounds), re-proof, re-score; never render
a full film hoping motion hides weak design. Scores + proof frames are
filed in the film package; owner start-frame approval still applies.
Tournament when designing new cast: 5-8 candidates -> beam 3 -> blind
pairwise on the rubric; predicted-vs-owner verdict logged.
