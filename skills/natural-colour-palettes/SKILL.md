---
name: natural-colour-palettes
description: "مكتبة الباليتات الطبيعية — باليتات مستوحاة من الطبيعة (60/30/10 بهيكسات مقفلة) مع قانون الألوان الحيوية vivid-but-natural وتورنمنت باليت وبوابة قياس CIELAB على البروف فريم والفيلم النهائي، نسخة standalone صريحة من قسمي VIVID + Natural Colour Palettes في palette-and-costume-casting (studio-stick-man-wow)، متوافقة مع نسخة ai-cinema-director ومهيأة للرندر المحلي (HEX locks في خطة الفيلم والجريد). بوابة art-direction قبل الرندر، GPALETTE في GATES."
---

# Natural Colour Palettes — مكتبة الباليتات الطبيعية (local-render lane)

> Standalone note (owner order 2026-12-21: wow has ALL new skills too):
> this explicit skill extracts, without contradiction, the VIVID
> CARTOON COLOUR LAW + Natural Colour Palettes Library sections of
> `skills/palette-and-costume-casting/SKILL.md` in this repo, matching
> the standalone `skills/natural-colour-palettes/` in
> ai-cinema-director (Flow lane); harmony ramps in
> `references/palette-families.md` (same source, also kept under
> `skills/palette-and-costume-casting/references/`). Here the chosen
> family is declared once in the film plan / HEX lock sheet, cast
> costume inside it (`skills/palette-and-costume-casting/`), graded
> with `skills/ricksclips-color-and-light/` +
> `skills/colour-and-grade/`, and measured on proof frames and the
> final strip. Costume colour axis is scored with
> `skills/character-beauty-law/`. Palette choice follows
> `skills/bounded-hill-climbing/`; a failed measurement is fixed in
> the palette, never by a filter alone.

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
palette, not a filter, when below target (GPALETTE in
`workflows/studio-pipeline/GATES.md`).
