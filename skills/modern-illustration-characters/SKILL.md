---
name: modern-illustration-characters
description: Flat 2.0 illustration rules for the motion-graphics lane — silhouette first, one stroke, one shadow, one radius, a five-colour palette with one hero colour, and a character sheet when a figure appears. Wired to the palette and fill checks in build/mg/lint.py.
---

# Modern Illustration — الرسم المسطح الحديث

Ported from `storytelling-explainer-video/skills/20-modern-illustration-characters`, 30 December 2026.

## The point

Modern is not more detail. Modern is a shape that reads in one second on a phone: flat forms, one
soft shadow, working negative space.

## Rules

1. **Silhouette test**: every shape and figure is recognisable as a pure black silhouette. Fail →
   simplify before adding anything.
2. **Shape language**: circle = friendly/safe, triangle = danger/motion, rounded rectangle =
   stability/technical. The shape says the feeling before the words do.
3. **Built from primitives**: circle + rounded rectangle + arc, plus one identifying feature.
4. **One rule**: one stroke weight, one shadow, one corner radius. Mixing them is what looks cheap.
5. **Limited palette**: the film declares its colours in `palette` (five to six keys: `bg`, `ink`,
   `hero`, `support`, `accent`, plus `paper`/`ok`). A fill that is not a palette key is refused by
   the lint, because a colour chosen in the moment is a colour chosen twice.
6. **Negative space**: one hero element and one supporting element per frame.
7. **Sizes**: an icon at phone width is one shape with no interior detail; a spot illustration is
   three to six shapes. Test by shrinking.
8. **A character sheet before any render** if a figure appears: front/side, six expressions,
   colours, proportions. (This repo also bans crude code-drawn figures as final art; see
   `fine-arts-character-drawing`.)
9. **Acting, not jumping**: an emotion is built (anticipation → action → reaction), with slight
   squash and stretch, and the eyes lead the body.
10. **One visual family**: never a realistic icon beside a cartoon figure in the same frame.

## Where it is wired

`build/mg/lint.py` refuses a fill or a text colour that is not in the film's `palette`, and
`build/mg/gate_mg.py` reports the palette count it measured. The engine draws every shape from the
same stroke/shadow/radius contract in `build/mg/engine.js`.
