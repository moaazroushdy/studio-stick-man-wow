---
name: shapes-icons-visual-language
description: The shape vocabulary of the motion-graphics lane — every concept gets a shape that looks like its meaning, never a frame of coloured rounded rectangles; a draw recipe per shape and a lint that counts shape families per scene. Wired to build/mg/engine.js and build/mg/lint.py.
---

# Shapes & Icons Visual Language — لغة الأشكال

Ported from `storytelling-explainer-video/skills/11-shapes-icons-visual-language`, 30 December 2026.

## The law

**No diagram made of squares.** If every element in a frame is a rounded rectangle in a different
colour, that is a table in costume. Each concept gets a shape that carries its role, so the viewer
knows what a thing does before reading its label.

- At most `mg.max_cards_per_scene` (2) rounded cards in one scene.
- A scene with four or more elements uses at least `mg.min_shape_families` (3) different families:
  poly (hexagon, diamond, tag, arrow), organic (can, cloud, heart, spark, pin), solid (cylinder,
  gear, coin, ring, stamp, shield, envelope, phone, bars), line, type, light.

## The vocabulary (concept → shape)

| concept | shape | how it moves |
|---|---|---|
| a product / a container | can, cylinder, boxed item | settles, wobbles, gets labelled |
| an independent unit | hexagon pod | pops, lights when reached |
| a token / a message / money | coin, envelope | travels on a drawn path, spins |
| a decision | diamond, with two exits | the chosen exit lights |
| proof / approval | stamp, ring with a check | lands with overshoot |
| a name / a claim | pill plate, card with type | slides in from the reading side |
| time running out | hourglass, bars | drains, grows |
| failure | warning triangle, X in a circle | shakes once on entry |

## Draw recipes

`build/mg/engine.js` holds the paths: `can`, `hex`, `cylinder`, `gear`, `shield`, `cloud`,
`envelope`, `doc`, `avatar`, `diamond`, `pill`, `coin`, `pin`, `tag`, `stamp`, `phone`, `heart`,
`spark`, `bars`, `arrow`, `line`, `ring`, `grid`, `glow`, `textglyph`. One stroke weight, one shadow,
one corner radius (see `modern-illustration-characters`). A new shape is added there, not drawn
inline in a film.

## Where it is wired

`build/mg/lint.py` counts families and cards per scene and refuses the spec; `build/mg/gate_mg.py`
reports the count for the delivered film. The 30 December film `mg1` draws can (organic), hexagon
pods (poly), coins and a stamp (solid), arrows and lines, and type — five families, two cards.

## The silence test

Mute the film, cover the labels: can a stranger say what each element is for? If not, the shape is
wrong, and no amount of colour will fix it.
