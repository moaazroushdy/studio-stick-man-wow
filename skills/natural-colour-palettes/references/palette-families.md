# Palette families — ramps, shifts, and how the numbers are computed

> Standalone copy under `skills/natural-colour-palettes/references/`
> (owner order 2026-12-21), same source as
> `skills/palette-and-costume-casting/references/palette-families.md`
> in this repo and the ai-cinema-director mirror. If the two copies
> ever disagree, palette-and-costume-casting is the casting owner and
> this file is updated to match — never fork the numbers silently.

Labels: `[measured]` reference XsGxLAZHxaU bins · `[rule]` studio law ·
`[hypothesis]` threshold to calibrate. Saturation/value are HSV;
contrast is WCAG relative-luminance ratio computed from HEX.

## Measured seed (do not drift from it without a tournament)

44 frames pooled `[measured]`: `#B8A7D7` lavender 19.1% · `#353556`
night navy 11.4% · `#E8D6EF` pale lilac 8.6% · `#EEF3F6` near-white
5.8% · `#D1E8EC` mint 5.5% · `#B9C5CB` shutter grey-blue 4.6% ·
`#18162B` deep navy 4.5% · `#4C4C6D` muted violet 4.0% · `#0C0E11`
heads 3.8% · `#6F5293` purple furniture 2.0% · accents <1.5% each.
Mean luminance 66.5%, mean saturation 26.5% `[measured]`.
Insert-frame floor sample ≈ `#755296` `[measured, frame sample]`.
Window blue `#AAD5EA`, floor-line yellow `#FFD166`, poster red
`#D64541`, glow green `#7BE495`, machine green `#2E9E5B`, show-card
navy `#232946` (story-engine locks) `[measured/sampled]`.

Computed from those HEX `[computed]`: day lavender H261 S22% V84%,
head contrast 8.79:1; night navy H240 S38% V34%, head contrast 1.65:1;
floor `#755296` H271 S45% V59%, wall-vs-floor contrast 2.80:1 — the
floor line reads by value step, not by outline `[rule: keep wall/floor
contrast 2.2–3.2:1 so the stage grounds without a black line]`.

## Harmony families (pick ONE per film `[rule]`)

### A. Analogous violet-blue (reference default)
Field hues 240–285°, suits may leave the family (that is how cast
separates), accent warm yellow 35–50° only.
Ramp: wall `#B8A7D7` → pale panel `#E8D6EF` → support `#6F5293` →
floor `#755296` → night `#353556` → deep `#18162B`.
Use for: what-if worlds, city/street, bedroom, any "normal world that
turns strange" story. Mood: dreamy, calm, slightly unreal.

### B. Analogous cool (mint→blue)
Field hues 170–230°, accent coral 15–25° only.
Ramp: wall `#C9D9DC` / `#D1E8EC` → panel `#EEF3F6` → support
`#5F6396` → floor `#76729A` → night `#2C3550` `[rule ramp]`.
Use for: transit, office/system, hospital, school, bureaucracy.
Mood: clean, institutional, a little cold — warmth must come from
suits (terracotta/rose/butter) or the film feels empty `[hypothesis]`.

### C. Warm analogous on cool field (home)
Field stays pale lilac/cream (low saturation), warmth lives in
support + suits: rose 340–355°, terracotta 15–30°, amber 35–50°.
Ramp: wall `#E8D6EF` → cream `#EFE6D0` → wood `#A98A6B` → floor
`#9A7BA8` → lamp accent `#FFD166`.
Use for: mother/home, memory, food, village, Ramadan/evening interiors.
Mood: safe, nostalgic. Danger scenes leave this family entirely
(shift to D) so the audience feels the loss of home `[rule]`.

### D. Split-complement danger (overlay, not a home family)
Field desaturated plum `#4A3550` (H287 S34% `[computed]`), floor
`#2E2138`, deep `#18162B`; ONE accent red-orange `#E4572E` (alarm,
stamp, countdown) ≤5% area `[rule]`. No new saturated hue, no green
"safe" light unless green was already the machine colour.
Use for: alarm, police, fire, deadline, storm. Head contrast 1.76:1
`[computed]` → white rim + accent + signage carry readability.

### E. Dawn/hope payoff `[hypothesis family]`
Wall `#E3C6C8` pale rose, floor `#8A6B7E`, panels `#EEF3F6`, accent
`#FFD166`. Head contrast 12.13:1 `[computed]`. Use once, at payoff,
after night/danger — the field itself says "morning". Calibrate:
if owner reads it as a new location instead of a mood, revert to day
lavender + lamp accent.

## Scene-shift table (geometry frozen, field swaps `[measured law]`)

| Scene | Wall | Floor | Support | Accent | Head CR `[computed]` |
|---|---|---|---|---|---|
| Day normal | `#B8A7D7` | `#755296` | `#6F5293` `#AAD5EA` | `#FFD166` line | 8.79:1 |
| Night | `#353556` | `#23233F` | `#18162B` `#4C4C6D` | `#FFD166` lamp/glow | 1.65:1 + rim |
| Danger | `#4A3550` | `#2E2138` | `#18162B` | `#E4572E` | 1.76:1 + rim |
| Calm/safe | `#C7DCD2` | `#7FA393` | `#EEF3F6` `#D1E8EC` | `#F2C14E` soft | 13.43:1 |
| Warm interior | `#E8D6EF` | `#9A7BA8` | `#EFE6D0` `#A98A6B` | `#FFD166` lamp | 14.08:1 |
| Institution | `#B9C5CB` | `#5C6B7A` | `#EEF3F6` `#232946` | `#D64541` stamp | 10.96:1 |
| Transit | `#C9D9DC` | `#76729A` | `#5F6396` `#AAD5EA` | `#FFD166` ticket | 13.29:1 |
| Dawn payoff | `#E3C6C8` | `#8A6B7E` | `#EEF3F6` | `#FFD166` | 12.13:1 |

Rules `[rule]`: max 3 field families per film; shift on a story beat
only; signage placard (white/black/one red) identical in all families;
suits identical in all families; beams stay alpha ≈16% white,
60–70°, over characters, in every family (at night beams read as
moon/street light — same geometry, free production value).

## Saturation & value budgets `[rule]`

| Element | HSV saturation | Value | Why |
|---|---|---|---|
| Wall | ≤30% | 75–95% day / 25–40% night | field must not compete with cast |
| Floor | 30–50% | 45–65% day | grounds stage, darker than wall |
| Furniture/support | 25–50% | 40–70% | present, never focal |
| Suits | 25–55% | 45–90% by status | identity without screaming |
| Crowd suits | 15–35% | 75–95% | pastel mass, heads carry |
| Accent/glow | ≤85% | any | ≤5% area, one meaning |
| Head | — | near-black `#0C0E11` | the constant anchor `[measured]` |

The rejected sample's teal `#1E8A96` = S80% `[computed]`; reference
mean saturation is 26.5% `[measured]`. That gap is the whole lesson:
**desaturate first, re-hue second.**

## Computation method (record numbers, never eyeball `[rule]`)

Compute HSV from each HEX (hue degrees, saturation/value percent) and
WCAG relative-luminance contrast ratios between paired HEX values with
any standard colour library; record the computed numbers beside the
locks, never estimate them by eye.

Record per lock: head-vs-wall (day/night), each suit-vs-day-wall and
suit-vs-night, text-vs-placard, wall/suit saturation range, accent
area % from the proof frame pixel count. Thresholds in SKILL.md
(VIVID CARTOON COLOUR LAW / GPALETTE).
