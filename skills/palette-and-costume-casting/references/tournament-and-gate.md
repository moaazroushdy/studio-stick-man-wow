# Tournament & gate — prove the casting before render spend

Labels: `[measured]` · `[rule]` · `[hypothesis]`. Mechanics:
`skills/bounded-hill-climbing/SKILL.md` (standard budget). This file is
the palette/costume adapter; it never lowers repo gates (beauty
avg≥8/no axis<7, start-frame approval, virality BEFORE/AFTER).

## Contract (write before generating candidates `[rule]`)

```yaml
goal: <casting decision, e.g. "thoughts-city palette+cast locked">
audience: <seed viewer from Stage 0>
baseline: <reference frames XsGxLAZHxaU + rejected sample if any>
objective: fidelity25 distinguish25 emotion20 harmony15 signage10 lock5
hard_gates: [flat field, sat budget, head 22-28%, night rim,
             text>=4.5:1, 168px pass, grayscale pass]
anchors: [reference ref frames = good, owner-rejected sample = bad]
budget: standard   # micro only for single-scene Short
stop_target: winner >=80/100, no axis <7, owner approves start frame
evidence: <proof frames + contrast table + ledger path>
```

## Candidates: 5–8, differing by mechanism `[rule]`

Example candidate axes (pick 5–8 diverse combos, not hue nudges):
A reference-faithful violet-blue family + steel/plum/indigo cast ·
B cool institutional family + warm cast · C warm-home family ·
D violet field + all-pastel cast (hero separated by value) ·
E violet field + dark authority / light hero inversion ·
F split-complement danger-led (alarm story) ·
G costume-led variant (same palette, silhouette system changes:
hoodie hero vs blazer hero) · H crowd-led variant (pastel crowd vs
grey crowd). Declared coupled surface: palette family + suit
assignment. Frozen: composition, poses, script, signage text.

## Proof frames `[rule]`

Identical 3 compositions per candidate, cheap render:
(a) hero medium, day field, signage slot filled;
(b) full cast wide, day field;
(c) night or danger beat, hero + one principal.
Judge each at full size, **168px wide**, and **grayscale**. Same
frames side-by-side with reference frames at the same size — a
passing number is not approval (ricksclips law, inherited).

## Cheap screen (deterministic, before subjective judging `[rule]`)

| Check | Threshold | Label |
|---|---|---|
| Wall flatness: wall-mask pixels within ±6/255 of lock HEX | ≥90% | `[hypothesis]` |
| Wall saturation (HSV) | ≤30% | `[rule]` |
| Suit saturation, every principal | 25–55% | `[rule]` |
| Accent area (pixel count) | ≤5% of frame | `[rule]` |
| Negative space (empty flat field, wide/medium) | ≥45% | `[hypothesis]` |
| Hero props per wide | ≤5 | `[rule]` |
| Head diameter / figure height | 22–28% | `[measured]` |
| Torso width / head diameter | ≥0.60 | `[rule]` |
| Head-vs-day-wall contrast | ≥5:1 | `[rule]` (ref 8.79:1) |
| Night/danger rim width @1280 + rim contrast | ≥3px, ≥4.5:1 | `[rule]` |
| Suit-vs-bg contrast OR hue separation | ≥1.30:1 or Δ≥60° | `[rule]` |
| Text-vs-placard contrast (small text) | ≥4.5:1 (7:1) | `[rule, inherited]` |
| Wall/floor contrast | 2.2–3.2:1 | `[rule]` (ref 2.80:1) |

Any hard-gate fail = candidate killed, reason logged. No score
resurrects it.

## Scoring & pairwise `[rule]`

Frozen rubric, /10 per axis, weighted: reference fidelity & flatness
25 · character distinguishability (168px+grayscale) 25 · emotion/
story read muted 20 · harmony/beauty 15 · signage/text contrast 10 ·
lock simplicity 5. Screen to **beam 3** (diverse Pareto, not clones),
then **blind pairwise** finalists in both orders, labels hidden,
proposer ≠ judge. Owner sees winner + one alternative at start-frame
approval; owner veto is golden-pair evidence, logged verbatim.

Pass: weighted **≥80/100 and no axis <7/10** `[rule]`. Refine max
**2 rounds**, one lever per round (field family / hero suit /
authority value / silhouette system / accent), keep only gains above
judge noise (score baseline twice if noise unknown), revert losers.
Stop: target, 2 no-keep rounds, marginal gain in noise, disagreement
dominates, or cap. Final whole: winner judged in timed sequence with
voice/captions/UI, max 3 rounds (repo law).

## Ledger template (one row per candidate `[rule]`)

```text
| id | family/casting lever | proof frames | gates | score/100 | axis<7? | pairwise | decision | reason/next hypothesis |
|----|----------------------|--------------|-------|-----------|---------|----------|----------|------------------------|
```

Plus: predicted owner verdict vs actual, recorded after approval —
first-time-right calibration `[rule]`. Rejected candidates are
knowledge: a killed saturated-teal candidate stays in the ledger so
nobody re-proposes it next film.

## Gate sheet (copy into film package, all must PASS `[rule]`)

```text
PALETTE & COSTUME GATE — <film>
[ ] mood line / family / accent meaning declared
[ ] flat fields, flatness __%   [ ] 60/30/10, neg space __%, props __
[ ] wall sat __%  suits __–__%  accent area __%
[ ] head __% figure  torso __×head  no stick limbs
[ ] head CR day __:1  night rim __px / __:1
[ ] cast rows complete (trait/garment/accessory)  hue Δ principals __°
[ ] 168px cast+signage pass  grayscale cast+beat pass
[ ] suit-vs-bg table recorded  text CR __:1
[ ] scene shifts field-only, suits frozen
[ ] tournament ledger complete, winner __/100, no axis <7
[ ] HEX lock frozen v__  owner start-frame approval: <date/word>
VERDICT: PASS / FAIL (<named gate>)   — FAIL stops render, no override
except logged owner override naming the gate.
```
