---
name: palette-and-costume-casting
description: إزاي تختار الألوان المناسبة للفيديو واللبس — choose the palette family and cast each character's suit colour + costume for flat black-round-head suit cartoons (what-if lane, reference XsGxLAZHxaU), so colour tells personality, role, status and scene emotion before a word is spoken. Load at Stage 0 / art-direction / start-frame stage of any what-if or suit-cast film, when a proof frame looks garish, muddy, busy or "مش زي الفيديو", or when two characters blur together at phone size. Owns palette-family choice, per-character suit HEX, costume silhouette/accessory, scene palette shifts and the HEX lock sheet. It does not own story/directing (notanextra-whatif-story-engine), the studio five-role palette/grade (colour-and-grade), or generic silhouette/continuity law (costume-and-wardrobe) — it casts inside those laws, never below them.
---

# Palette & costume casting — اختيار ألوان الفيديو واللبس

Owner order 2026-12-21: «ازاى تختار الالوان المناسبة للفيديو واللبس» —
as a skill, after rejecting a sample with a gradient background, saturated
teal/green suits, busy props, stick limbs and small heads:
"جودة الالوان والرسومات مش زى الفيديو خالص".
That rejection is the golden negative anchor for this skill. Every rule
below exists so that frame can never be produced again.

**The one idea:** in this lane colour is casting. The wall is one flat
field, the head is one black disc, and the suit is the character's name
tag — personality, job and status readable in a muted 168px thumbnail.
If you need a caption to know who someone is, the casting failed.

**Number labels (mandatory):** every number in this skill is tagged
`[measured]` (computed from reference XsGxLAZHxaU, teardown
`teardowns/XsGxLAZHxaU.md`), `[rule]` (studio law set by owner/existing
skills), or `[hypothesis]` (our threshold, to calibrate against owner
verdicts and published retention — never quoted as measured).

## Relationship to neighbouring skills (no rule lowered, stricter wins)

| Skill | It owns | This skill adds |
|---|---|---|
| `colour-and-grade` | five-role palette, one accent ≤15% of frame `[rule]`, text contrast ≥4.5:1 `[rule]`, per-act grade | which palette *family* a suit-cast story gets, per-character suit HEX, scene-shift HEX families, flat-field law for this lane (accent tightened to ≤5% here, see §1) |
| `costume-and-wardrobe` | silhouette-first, one role marker, continuity, crowd economy, 40px silhouette test `[rule]` | the actual garment catalogue for black-head casts (hoodie/suit/dress/uniform), drawstrings/accessories, colour×trait×status casting table |
| `notanextra-whatif-story-engine` + `references/locks-and-palette.md` | story, directing, measured seed palette, lock templates | the *decision procedure* that picks and varies that seed per new story/cast, and the tournament that proves the choice on proof frames |
| `ricksclips-color-and-light` | saturated warm painted world, Lab targets | **conflict declared:** in the what-if lane the measured pastel reference wins (already declared in the story engine); RicksClips saturation applies only to accent/glow moments — lamps, orbs, stamps — never re-grade the lavender world |

## 1. The measured reference palette law

Reference bins, 44 frames pooled `[measured]`: lavender wall `#B8A7D7`
19.1%, night navy `#353556` 11.4%, pale lilac `#E8D6EF` 8.6%, near-white
`#EEF3F6` 5.8%, mint `#D1E8EC` 5.5%, shutter grey-blue `#B9C5CB` 4.6%,
deep navy `#18162B` 4.5%, muted violet `#4C4C6D` 4.0%, near-black heads
`#0C0E11` 3.8%, purple furniture `#6F5293` 2.0%; every accent <1.5%.
Mean luminance 66.5%, mean saturation 26.5% `[measured]` — a bright
pastel world; darkness is reserved for night, climax and cards.
(Floor sampled on insert frames ≈ `#755296` `[measured, frame sample]`;
furniture purple `#6F5293` is the pooled bin — same family, do not mix
both in one set.)

Laws derived from those bins:

- **60/30/10 `[rule, fitted to the measured bins]`:** ~60% of frame =
  one flat field family (wall + floor + beam tints of the same hue
  family), ~30% = support (furniture flats, secondary panels, suit
  mass), ~10% = heads + signage + accent combined. The pooled bins put
  field-family colours at ≈63% `[measured]`; 60/30/10 is the working
  rule, not a claim of exact measurement.
- **Flat fields, zero gradient `[rule, owner rejection]`:** wall and
  floor are each ONE solid HEX. Depth comes from 3–5 translucent
  diagonal beams (~60–70°, alpha ≈16% white) over everything including
  characters `[measured/sampled]`, never from a gradient, vignette
  wash or textured wall. Check: ≥90% of wall-mask pixels within
  ±6/255 per channel of the lock HEX, beams/props excluded
  `[hypothesis threshold]`.
- **Huge negative space `[rule]`:** ≥45% of a wide/medium frame is
  empty flat field `[hypothesis threshold; sampled reference inserts
  and mediums run far emptier]`. Props ≤5 hero props per wide shot
  `[rule]`; a prop that does not carry a joke, a plant or the plot is
  deleted, not recoloured.
- **Value contrast against the black head is the readability engine:**
  head `#0C0E11` on day lavender = 8.79:1 contrast `[measured HEX,
  computed ratio]`. Day/calm/interior walls must give head contrast
  ≥5:1 `[rule]`. Night/danger walls cannot (navy `#353556` = 1.65:1
  `[computed]`) — there the **white rim** is mandatory: rim ≥3px at
  1280px width `[rule]`, rim-vs-background ≥4.5:1 `[rule]`, on head
  and the lit side of the suit, exactly as sampled in the reference.
- **Saturation budget `[rule, from measured mean 26.5%]`:** wall/floor
  HSV saturation ≤30% (day lavender = 22% `[computed]`); suits
  25–55%; only the single accent/glow may reach 85%, and total accent
  area ≤5% of frame `[rule — tighter than colour-and-grade's 15%,
  because measured accents are <1.5% each]`. A suit above 55%
  saturation is the rejected teal/green failure, whatever its hue.
- **Hue harmony families `[rule]`** — pick ONE per film, accents from
  its complement only:
  1. *Analogous violet-blue* (hues 240–285°) + warm yellow accent
     (35–50°): the reference family; default for what-if stories.
  2. *Analogous cool* (mint→blue, 170–230°) + coral accent: calm,
     institutional, transit, "system" stories.
  3. *Warm analogous* (rose→amber, 15–50°) on a cool field: home,
     family, memory, food — warmth lives in suits/props, field stays
     cool so heads still read.
  4. *Split-complement danger*: desaturated plum field + red-orange
     accent only; no new saturated hue enters with the danger.
- **One colour, one meaning, held to the end** (colour-and-grade law,
  inherited): if red is the stamp/alarm, red is never a suit.

Full family tables with HEX ramps: `references/palette-families.md`.

## 2. Emotion / scene palette shifts

**Geometry never moves; only the field HEX swaps** `[measured:
day/night = palette swap of identical geometry]`. **Suits never change
with the scene** `[rule]` — suit HEX is identity; night adds rim and
glow, it does not re-dye the cast. One shift per emotional beat, held
for the whole scene; no per-shot grade drift (colour-and-grade law).

| Scene emotion | Wall | Floor | Support flats | Accent (≤5%) | Head contrast |
|---|---|---|---|---|---|
| Day / normal world `[measured]` | `#B8A7D7` | `#755296` | `#6F5293`, `#AAD5EA` window | `#FFD166` floor line | 8.79:1 `[computed]` |
| Night `[measured]` | `#353556` | `#23233F` `[rule ramp]` | `#18162B`, `#4C4C6D` | lamp `#FFD166` + glow | 1.65:1 → white rim mandatory |
| Danger / alarm `[rule family]` | `#4A3550` desat plum | `#2E2138` | `#18162B` | `#E4572E` alarm only | 1.76:1 `[computed]` → rim + accent carry it |
| Calm / safe `[rule family]` | `#C7DCD2` pale mint | `#7FA393` | `#EEF3F6`, `#D1E8EC` | none, or soft `#F2C14E` | 13.43:1 `[computed]` |
| Warm interior / home `[rule family]` | `#E8D6EF` pale lilac | `#9A7BA8` | `#EFE6D0` cream, wood `#A98A6B` | lamp `#FFD166` | 14.08:1 `[computed]` |
| Institution / office `[rule family]` | `#B9C5CB` shutter grey-blue | `#5C6B7A` | `#EEF3F6`, navy card `#232946` | stamp red `#D64541` | 10.96:1 `[computed]` |
| Transit / bus / street day `[rule family]` | `#C9D9DC` | `#76729A` | seats `#5F6396`, window `#AAD5EA` | ticket/sign yellow `#FFD166` | 13.29:1 `[computed]` |
| Dawn / hope / payoff `[hypothesis family]` | `#E3C6C8` pale rose | `#8A6B7E` | `#EEF3F6` | `#FFD166` | 12.13:1 `[computed]` |

Shift rules: (a) the shift is a *story beat* — alarm, nightfall, entering
the institution — never decoration `[rule]`; (b) signage/placard system
stays white + black text + one red accent in every family `[measured]`,
so jokes read identically day and night; (c) thought-bubble/UI layers
sit above beams and never take the scene tint `[rule]`.

## 3. Suit colour = personality + role + status

Cast colour from the trait the audience must feel in 2 seconds muted
`[rule]`, then check it against role and status. Value (dark/light)
carries status; hue carries temperament; saturation carries energy —
and stays inside the 25–55% budget `[rule]`.

| Trait / role / status | Hue family | Value | Saturation | Example HEX `[rule]` |
|---|---|---|---|---|
| Hero / newcomer / honest | steel blue 200–215° | mid | 40–50% | `#527FA3` |
| Calm authority / judge / boss | plum-mauve 315–335° | mid-dark | 30–40% | `#855672` |
| Officer / enforcer / system | indigo 220–235° | dark | 40–50% | `#42507E` |
| Warm eccentric / comic relief | terracotta-sand 15–30° | mid-light | 40–50% | `#C98A68` |
| Mother / caregiver / home | dusty rose 340–355° | mid-light | 30–40% | `#B87A8A` |
| Child / innocence / truth-teller | butter yellow 38–48° | light | 40–50% | `#DCBE78` |
| Elder / memory / wisdom | cream-grey, near-neutral | light | 10–25% | `#EFE6D0` |
| Villain / threat (person) | desat plum-charcoal 270–290° | darkest suit | 20–35% | `#4A3A56` |
| Crowd / background | pastel pink/cream/lilac/mint | light | 15–35% | `#E8A7C3` `#EFE6D0` `#B79CED` |
| Rich / high status | deep teal-navy or burgundy, *desaturated* | dark | 30–45% | `#33566B` / `#6E4256` |
| Poor / tired / invisible | grey-lilac, washed | mid-light | 10–20% | `#B9B3C7` |

Casting laws:
- **Hero gets the most distinct suit + the accent adjacency**
  (costume-and-wardrobe law, inherited); nobody else wears the hero's
  hue family within 30° `[rule]`.
- **Characters who share a frame** must separate by luminance ratio
  ≥1.25 in grayscale **or** by silhouette/accessory `[rule]` — colour
  alone is the first thing lost at phone size (inherited law).
- **Suit vs immediate background:** contrast ≥1.30:1 **or** hue
  separation ≥60° with the white rim present `[rule]`; pastel suits on
  lavender live by hue separation + black head, exactly as measured.
- **Status is value:** darker = more power in frame; the hero starts
  mid-value and earns the light (rim/glow/accent), never a re-dye
  `[hypothesis — test on retention, log verdict]`.
- Gender/culture are told by **silhouette and garment** (§4), never by
  pink-vs-blue suit coding alone `[rule]`.

## 4. Costume design per character

Construction (measured, non-negotiable): solid-black round head
22–28% of figure height `[measured]` (3.6–4.5 heads tall), white rim,
no nose/ears/neck; **wide** one-piece suit body — torso width ≥0.60×
head diameter `[rule, from sampled frames]` — tapered limbs with real
width, black dot hands, tiny coloured shoes, darker zipper line only.
Stick limbs, small heads and thin capsule bodies are the rejected
sample `[owner rejection]`. Identity = suit colour + hair/covering
silhouette + ONE accessory `[measured]`; a second accessory needs a
story reason `[rule]`.

| Garment | Silhouette tell | Details that sell it | Tells the audience |
|---|---|---|---|
| Hoodie | soft trapezoid, hood bump behind head | 2 white drawstrings, kangaroo pocket line, cuffs | young, casual, newcomer, off-duty |
| Zip suit / onesie | clean tapered column | centre zipper line darker than suit, tiny shoes | the default citizen of this world |
| Blazer + trousers | squared shoulders, V opening | white shirt triangle, one button dot, pressed line | authority, interview, money, formality |
| Dress (A-line block) | trapezoid widening to hem, legs below | hem band in darker shade, flat shoes | feminine read without body detail; age by length/colour |
| Uniform | straight column + cap disc | cap, badge dot, reflective stripe (pale, not neon), belt line | officer, guard, driver, nurse — job in one glance |
| Cardigan / shawl | open V over suit, soft shoulders | shawl triangle or open front lines, bun hair | mother, elder, warmth, home |
| Hijab + long dress | head-covering wrap shape around black head + long A-line | wrap in muted suit-family shade, face opening = black disc, long sleeves | Muslim woman, modest, chic by colour pairing — never a costume joke |
| Galabeya / thobe block | long straight column to ankles | centre placket line, collar band | Egyptian/Gulf elder, home, tradition — by story, not stereotype |
| Too-big / worn clothes | sleeves past hands, patch square | one patch, drooping drawstring | poor, tired, comic, beloved |
| Child scale | 0.55–0.70× hero height `[rule]`, head % larger | hair puffs/ponytail silhouette, short dress or hoodie | innocence; scale is the costume |

Clothing tells story/status/culture `[rule]`: one garment fact per
character minimum (pressed vs worn, uniform vs hoodie, covered vs
bare head) written in the lock sheet with its story reason. Costume
changes mid-film are beats with their own shot (inherited continuity
law), e.g. hoodie → blazer for the interview payoff.

Garment construction details, hair/covering silhouettes and accessory
catalogue: `references/costume-casting.md`.

## 5. Decision procedure — new story, step by step

1. **Story mood first `[rule]`:** one line — "cozy world, loud brain"
   — plus the emotional arc (normal → danger → calm payoff). No HEX
   before this line exists.
2. **Palette family:** pick ONE harmony family (§1) whose field hue
   matches the mood; default analogous violet-blue unless the story
   is institution/calm/home-led. Declare the single accent and what
   it means.
3. **Scene list → shifts:** list scenes, assign each a §2 family;
   same geometry, field swap only. Max 3 field families per film
   `[rule]` (day + night + one emotional), or the world stops being
   one place.
4. **Cast list → traits:** per character write trait / role / status /
   garment / accessory in one row each (§3–§4) before choosing HEX.
5. **Suit assignment:** hero first (most distinct), then authority/
   antagonist (darkest), then warm/child accents of cast, crowd last
   in pastels. Check pairwise: hue ≥30° apart for principals sharing
   frames, grayscale separation or silhouette difference `[rule]`.
6. **Contrast pass (computed, not eyeballed):** head-vs-wall,
   suit-vs-background, text-vs-placard ratios with numbers recorded
   `[rule]`; fix by value first, hue second, saturation last.
7. **Tournament on proof frames** (§6) — same 3 compositions, only
   palette/costume lever moves.
8. **Lock:** fill the HEX lock sheet (§7) verbatim into every scene
   spec; lock is frozen before full render; changes = new labelled
   version + re-tournament of the changed lever `[rule]`.
9. **Owner start-frame approval** (repo gate, inherited): winner +
   one alternative shown; no full render before approval.

## 6. Bounded hill-climbing colour tournament

Standard budget `[rule, bounded-hill-climbing]`: **5–8 candidates →
cheap screen → beam 3 → blind pairwise → max 2 refinement rounds,
one lever per round.** Candidates must differ by *mechanism* — palette
family, suit-assignment logic, or costume-silhouette system — not by
one hue nudged 10°. Declared coupled surface: palette family + suit
assignment move together; composition, script, poses stay frozen.

- **Proof frames `[rule]`:** identical 3 compositions per candidate —
  (a) hero medium on day field, (b) full cast wide, (c) night/danger
  beat — rendered cheap, judged at full size, 168px, and grayscale.
- **Cheap screen first `[rule]`:** deterministic checks below kill
  candidates before subjective judging; proposer ≠ judge; pairwise
  blind, both orders, labels hidden.
- **Frozen rubric `[rule]`** (score /10 per axis, weighted):
  reference fidelity & flatness 25 · character distinguishability
  (168px + grayscale) 25 · emotion/story read muted 20 ·
  harmony/beauty 15 · signage/text contrast 10 · lock simplicity
  (fewest HEX, easiest render) 5. **Pass: weighted ≥80/100 and no
  axis <7/10** `[rule, aligned to repo beauty gate avg≥8/no axis<7]`.
- **Numeric checks `[rule unless tagged]`:** wall flatness ≥90%
  pixels within ±6/255 of lock `[hypothesis]`; wall saturation ≤30%;
  suits 25–55%; accent area ≤5%; head-vs-day-wall ≥5:1; night rim
  ≥3px + rim contrast ≥4.5:1; suit-vs-bg ≥1.30:1 or hue Δ≥60°;
  text ≥4.5:1 (small text 7:1, inherited); head 22–28% of figure
  `[measured]`; torso ≥0.60× head diameter; negative space ≥45%
  `[hypothesis]`; props ≤5/wide.
- **168px test `[rule]`:** at 168px wide, muted, a stranger names
  hero, authority and child, and reads the signage headline; else
  redesign, not enlarge.
- **Grayscale test `[rule]`:** cast still separable by value/
  silhouette; story beat (day vs night vs danger) still readable.
- **Refine one lever** (field family, hero suit, authority value,
  costume silhouette…), keep only gains above judge noise, revert
  losers, ledger every candidate + score + reason. Stop: target hit,
  2 no-keep rounds, marginal gain in noise, or cap — then owner
  start-frame approval decides taste, not more rounds.

Full protocol + ledger template: `references/tournament-and-gate.md`.

## 7. HEX lock sheet template (fill verbatim, freeze before render)

```text
PALETTE & COSTUME LOCK — <film> v<n>  (frozen <date>; changes = new version)
Mood line: <one line>   Harmony family: <§1 family>   Accent meaning: <...>
FIELD  day wall #______ floor #______ beams alpha __% angle __°
       night wall #______ floor #______  danger/calm wall #______
SUPPORT furniture #______ window #______ placard #FFFFFF text #0C0E11
        accent #______ (area ≤5%)  floor line #______
HEAD   #0C0E11  diameter __% of figure  rim #EEF3F6 width __px@1280
CAST   <name>: suit #______ zipper/darker #______ shoes #______
       garment <hoodie/blazer/dress/uniform/...> accessory <one only>
       hair/covering silhouette <...> height __× hero trait/role/status <...>
       contrast: suit-vs-day-wall __:1  suit-vs-night __:1  hue Δ vs hero __°
       (one block per character; crowd pastels listed as a set)
SCENES <scene>: family <day/night/...> wall #______ floor #______
       signage <...> props ≤5: <list>   (one line per scene)
CHECKS flatness __%  wall sat __%  suit sat range __–__%  accent area __%
       head contrast day __:1 night rim __px  text contrast __:1
       168px pass Y/N  grayscale pass Y/N  tournament winner <id> score __/100
NEVER  gradients, suit re-dye per scene, second accent, stick limbs,
       small heads, busy props, text on suits, skin tones.
```

## 8. Anti-patterns — the owner rejection, itemised

| Anti-pattern | Why it fails | Fix |
|---|---|---|
| Gradient / textured background | kills flat-field law; world stops matching reference | one solid HEX + diagonal beams |
| Saturated teal/green suits (S>55%) | screams over pastel field; hero reads as sticker | desaturate into 25–55% budget, keep hue |
| Busy props / detailed set | eats negative space, jokes compete with clutter | ≤5 hero props, signage carries the gag |
| Stick limbs / thin capsule body | kindergarten figure; suit mass is the character | wide suit torso ≥0.60× head, tapered limbs |
| Small head (<22% figure) | face/expression unreadable at 168px | head 22–28% `[measured]` |
| Two accents / accent suit + accent prop | viewer gets two ideas (inherited law) | one accent meaning, ≤5% area |
| Suit colour changes per scene | identity dissolves; cast re-learned every cut | field swaps, suits frozen, rim/glow only |
| Same-hue principals | cast merges in grayscale/compression | hue Δ≥30° + value/silhouette separation |
| Pink=girl / blue=boy as only tell | lazy, and fails silhouette test | garment + hair/covering silhouette + accessory |
| Neon reflective stripes / glow everywhere | RicksClips saturation leaking into pastel lane | glow only on accent moments, pale stripe |
| Dark wall, no rim | black head vanishes (1.65:1) | white rim ≥3px mandatory at night/danger |
| Recolouring to fix a boring frame | colour cannot fix composition/story | fix staging/hook first, then re-tournament |

## 9. Worked example — thoughts-city cast (summary)

Full casting with scene HEX, contrasts and lock sheet:
`references/worked-example-thoughts-city.md`. Headline decisions —
note the earlier example locks (saturated teal `#1E8A96`, S=80%
`[computed]`) are superseded by this casting under the saturation
budget; coordinator to rewire example locks:

| Character | Trait/role/status | Garment + accessory | Suit HEX | Sat |
|---|---|---|---|---|
| Hero (You) | honest newcomer | hoodie, white drawstrings, thought bubble | `#527FA3` steel blue | 50% |
| Interviewer | calm authority, warm verdict | blazer, bun, red stamp | `#855672` plum | 35% |
| Officer | system, polite enforcer | uniform, cap, badge, fine ticket | `#42507E` indigo | 48% |
| Bus man | warm eccentric | zip suit, traffic-cone hat | `#C98A68` terracotta-sand | 48% |
| Mom | caregiver, far away | cardigan/shawl, bun, phone frame | `#B87A8A` dusty rose | 34% |
| Girl | truth-teller child | A-line dress, hair puffs | `#DCBE78` butter | 45% |

Scenes: interview = institution family on lavender day field
(wall `#B8A7D7`, floor `#755296`, stamp accent `#D64541`); bus =
transit family (wall `#C9D9DC`, seats `#5F6396`, floor `#76729A`);
night street = night family (wall `#353556`, floor `#23233F`, white
rim + bubble glow, lamp `#FFD166` ≤5%). Suits identical in all three.

## 10. Gate checklist (pass/fail — any FAIL stops render)

- [ ] Mood line + one harmony family + one accent meaning declared
- [ ] Wall/floor single solid HEX each; flatness check recorded
- [ ] 60/30/10 respected; negative space ≥45% `[hypothesis]`; props ≤5/wide
- [ ] Wall sat ≤30%; every suit 25–55%; accent area ≤5%
- [ ] Head 22–28% `[measured]`; torso ≥0.60× head; no stick limbs
- [ ] Head-vs-day-wall ≥5:1; night/danger white rim ≥3px present
- [ ] Each principal: trait/role/status row + garment + ONE accessory
- [ ] Principals hue Δ≥30°; grayscale + 168px cast separation pass
- [ ] Suit-vs-bg ≥1.30:1 or hue Δ≥60° per character, numbers recorded
- [ ] Text/signage contrast ≥4.5:1 recorded (small text 7:1)
- [ ] Scene shifts = field swap only; suits frozen across scenes
- [ ] Tournament ledger: 5–8 → beam 3 → blind pairwise, rubric frozen,
      winner ≥80/100, no axis <7
- [ ] HEX lock sheet filled verbatim and frozen; owner start-frame
      approval recorded before full render

## Bounded Hill-Climb Contract

Core mechanics: `skills/bounded-hill-climbing/SKILL.md`. Applied to
palette-and-costume-casting — choosing palette family, suit HEX and
costume per character for flat suit-cast films.
- **Candidates:** 5–8 palette/costume systems differing by family,
  suit-assignment logic or silhouette system, on identical proof frames.
- **Objective (frozen):** reference fidelity/flatness 25, character
  distinguishability 25, emotion/story read 20, harmony/beauty 15,
  signage contrast 10, lock simplicity 5.
- **Hard gates:** flat fields (no gradient), saturation budget, head
  22–28%, white rim at night, text ≥4.5:1, 168px + grayscale pass,
  owner start-frame approval. No score overrides a gate.
- **Evidence:** 3 proof frames/candidate at full/168px/grayscale,
  computed contrast table, blind pairwise record, tournament ledger.
- **Budget:** standard = 5–8 screened to beam 3, max 2 refinement
  rounds here + max 3 final-whole rounds; micro = 3/beam 2/1+1 for
  a single-scene Short; deep only by explicit owner order.
- **Refinement:** diverse beam, one lever at a time (coupled palette+
  suit surface declared), keep only improvement above judge noise,
  revert losers.
- **Stop:** target ≥80/no axis <7, 2 no-keep rounds, marginal gain in
  noise, evaluator disagreement, or cap; owner taste decides finalists.
- **Final whole:** winning casting judged inside the timed sequence
  with voice/captions/platform UI; then repo final-whole climb.
- **Ledger:** candidate, lever, evidence, score, gates, cost,
  keep/revert/beam, next hypothesis — in the film package.
- **Viral Front Gate:** Stage 0 (seed/persona, demand, promise,
  packaging, hook, retention, emotion, score) before script/render;
  casting serves the declared hook/Frame 0, never replaces it.

## References
- `references/palette-families.md` — harmony families, HEX ramps,
  scene-shift tables, contrast/saturation computation method.
- `references/costume-casting.md` — trait×role×status casting depth,
  garment construction, hair/covering silhouettes, accessories.
- `references/tournament-and-gate.md` — tournament protocol, numeric
  checks with method, ledger + gate sheet templates.
- `references/worked-example-thoughts-city.md` — full worked casting:
  hero/interviewer/officer/bus man/mom/girl + interview/bus/night HEX.

## Lessons from owner verdicts
- [palette] Gradient background + saturated teal/green suits + busy
  props + stick limbs + small heads = "جودة الالوان والرسومات مش زى
  الفيديو خالص" (owner rejection, 2026-12-21) — flat field, pastel
  saturation budget, wide suit, big head are hard gates, not taste.
- [casting] Identity = suit colour + hair silhouette + one accessory
  `[measured, XsGxLAZHxaU]` — cast those three together or not at all.

## VIVID CARTOON COLOUR LAW (owner order 2026-12-21: «عايز VIVID COLORS دا كرتون»)

Two layers, never confused:
1. **Grammar from the reference** (measured): flat solid colour fields,
   60/30/10, huge negative space, black-head contrast, signage pops.
2. **Vividness by owner order** (supersedes any muted-only reading):
   this is a cartoon — saturation/chroma are pushed vivid by default.
   A desaturated/muddy frame is a gate failure, not a style choice.

Numeric targets (house ricksclips colour/light, adapted to flat vector):
- CIELAB **L50 ≥ 52**, **chroma p90 ≥ 52**, highlight **2–5% of pixels
  > L90**, warmth **b\* ≈ +16** on the graded frame.
- Shadows are **saturated violet-indigo, never grey**; lamps/windows are
  real light (bright core + halo + warm pool on the floor).
- Grade: contrast + saturation ×1.3 + warmth; **no ACES/film emulation
  on painted colour** (it greys the cartoon).
- Vivid suit colour per character trait (hero saturated teal-blue,
  authority deep vivid navy, warmth coral/pink, calm vivid green);
  accent pops reserved for rehooks/signage/stamps so colour rehooks read.
- Guardrails that vivid never breaks: black head + white rim contrast,
  168px + grayscale readability, one accent meaning held to the end,
  text contrast. Vivid ≠ garish: hue families stay harmonious (60/30/10).
- QC: measure L50/chroma p90/highlight % on proof frames + final strip;
  report numbers, fix the palette (not a filter) when below target.

<!-- natural-colour-palettes:v1 -->
## Natural Colour Palettes Library (owner order 2026-12-21, BY DEFAULT)

Curated nature-derived palettes. Pick ONE family per film/scene arc,
declare it in the plan, cast costume inside it (60 dominant field /
30 secondary / 10 accent). HEX are starting locks — tune lightness to
the lane, keep hue relationships.

| Palette | 60 dominant | 30 secondary | 10 accent | Skin/costume note | Mood / use |
|---|---|---|---|---|---|
| Dawn rose-gold | `#F6D7C3` | `#D98E73` | `#B23A48` (+ gold `#E9B44C` sparkle) | warm field flatters all skin; hero in deep rose or cream | hope, morning, tenderness |
| Fog violet | `#D9D2E9` | `#8E7CC3` | `#4A3F78` (+ lantern `#FFC46B`) | cool field: warm skin/costume pop; avoid grey faces | dream, memory, night-before |
| Sea teal-sand | `#EAD9B8` | `#1F7A78` | `#E4572E` | sand warms skin, teal costume = hero calm | coast, journey, clarity |
| Workshop amber-indigo | `#343A5E` | `#B07D4F` | `#FFB84D` | indigo field, amber light on faces; costume cream/rust | craft, night work, ingenuity |
| Forest moss | `#DCE8C8` | `#5F7D4F` | `#2E4B2F` (+ berry `#A63D40`) | green cast risk: keep faces warm-lit, costume rust/cream | growth, patience, refuge |
| Desert sand-clay | `#EFDCBE` | `#C08552` | `#8C4A2F` (+ turquoise `#2A9D8F`) | clay harmonises warm skin; turquoise = one hero accent | endurance, heritage, heat |
| Night indigo-lantern | `#232946` | `#3E4A7A` | `#FFC46B` (+ rose `#EE6C8A`) | faces lit warm from lantern side, never blue-grey | night, faith, quiet courage |
| Spring meadow | `#E3F2C9` | `#7FB069` | `#386641` (+ blossom `#EF7AA0`, sky `#7FC8E8`) | fresh field; costume white/denim/blossom | renewal, kids, comedy |

### Vivid-but-natural rule
Vivid is mandatory (VIVID CARTOON COLOUR LAW above: L50 >= 52, chroma
p90 >= 52, highlight 2-5% > L90, warmth b* ~ +16) AND natural: chroma is
**hierarchical** — large 60 fields carry moderate chroma, only the 10
accent hits maximum saturation; hues are analogous neighbours plus ONE
complementary accent, never two garish complements fighting at equal
area/saturation. Skin hues are protected: no green/magenta/blue cast on
faces, shadow colour is saturated violet-indigo, never grey or mud.
If it looks like candy packaging or a grey photograph, it fails both ways.

### Palette tournament + cohesive grade
New film/scene: render the SAME proof frame in 5-8 candidate palettes
(from this library or declared variants) -> beam 3 -> blind pairwise at
168px + grayscale; winner locked as HEX sheet before production.
One cohesive grade across the film: same white balance, shadow hue and
warmth in every scene; scene palette shifts are declared story beats
(dawn->night), graded as a ramp, never random per-shot colour jumps.
QC: measure L50/chroma p90/highlight % on proof + final strip; fix the
palette, not a filter, when below target.
