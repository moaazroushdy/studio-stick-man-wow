# The sets and the characters

Section 5.1 and 5.2 of the spec, plus the staging rules that keep a cut-out from being sliced in
half, and the character sheet gate (5a). The engine implements all of it in
`engine/2d-documentary/src/sets/`, `src/rig/` and `tools/stage-check.mjs`.

## 5.1 The world: real 3D sets

Every location is a real 3D set, because that is what lets the camera travel, orbit and look up or
down. Flat layered backdrops were tried first and confirmed as too limited.

Build each set as geometry: floor, walls, buildings with sides and roofs, furniture, signs on posts,
vehicles. Reuse one set for every beat that happens in that place (the opera, the town, the polling
place), changing only time of day and props.

Make it look drawn, not realistic. Toon materials with flat fills, a dark ink outline on every
object (`#111111`), and textures drawn in the same hand-lettered style as the characters. Palette:
muted editorial tones (teal `#4A6B6E`, wood brown `#6E4726`, slate blue `#2C3E50`, paper `#F4F1EA`,
wall beige) with one saturated accent.

One accent colour belongs to the subject (the reference uses neon green `#4ADE80` / `#22C55E`). Only
the hero object, money, power and key numbers get it, with a glow that spills onto the ground and
nearby faces.

Real, soft light. One key light per scene with soft cast shadows, a fill so nothing goes black, and
practical lights where the story has them: lamp pools, a window shaft, a spotlight cone, screen
glow. Grade each location: bright clean daylight, warm dusty gold for flashbacks and theatres, deep
blue with warm windows at night, orange for sunset. Keep at least half the running time bright so
the dark scenes hit harder.

Depth cues: haze toward the horizon, slightly soft far background, living details (drifting clouds,
swaying curtains, dust in a light beam, flickering windows, spinning fans).

Ground and sky: give outdoor ground some detail (road markings, paths, grass patches, shadows), not
one flat colour; wide shots looked plain without it.

Every beat is a complete place, never a character in empty space: at least a floor, a backdrop, and
three to six story props.

## 5.2 Characters: 2D cut-outs in the 3D world

The characters keep the flat drawn look of the user's character design sheet. In the set each one is
a flat cut-out standing at its spot, always turning to face the camera, with a soft shadow on the
ground.

Proportions for a figure about 420 px tall:

- **Head:** a large circle, as wide as the torso. Skin fill, a soft inner vignette, a shade crescent
  and a rim light. Small solid oval eyes, thin floating brows, a simple curved mouth. No nose, no
  ears.
- **Hair or hat:** one cap shape on the head with a few strand lines and a lighter highlight band
  (beanie-style hair, side part, long hair behind the shoulders, bun, hard hat).
- **Torso:** an egg or rounded capsule with real layered clothing: collar, lapels, zip or buttons,
  pockets, tie, badge, and a darker hem band at the bottom. Leather gets thin white streak
  highlights; knitwear gets soft fold lines.
- **Legs:** two straight dark strokes. **Shoes:** dark ovals with a small highlight.
- **Arms:** hidden as a seam line along the torso at rest. When acting, a thin stroke arm with a
  small mitten hand.

Minimum per character: three clothing layers, shade, highlight, outline. A flat single-colour body
is the most common way this style goes cheap.

One signature per person: hair shape, glasses shape or one garment. Real people are represented by
that signature and a name plate, never by a realistic likeness; when the script does not name a real
person, keep the character generic.

Supporting cast comes from the same rig by swapping hair, skin tone, glasses and outfit.

### Views

Draw each character in four views: front, three-quarter, side, back. In the set, pick the view from
the angle between where the character is facing and where the camera is: front within about 25
degrees, three-quarter to 70, side to 115, back beyond, mirrored for the other side. Give each
character a facing direction so two people in a skit actually look at each other.

| angle between the character's facing and the camera | view |
| --- | --- |
| 0 to 25 degrees | front |
| 25 to 70 degrees | three-quarter |
| 70 to 115 degrees | side |
| 115 to 180 degrees | back |

### Expressions and poses

Expressions (swap brows, eyes, mouth): neutral smile, happy, surprised (wide circle eyes, small o
mouth), thinking, concerned, angry, sad, deadpan (flat brows, flat mouth), panic (gritted teeth,
sweat drops).

Poses: idle, talking, pointing, holding an object, walking, cheering, shrugging.

### Limits of cut-outs, so plan around them

- A slow full circle around one person shows the drawing snap between views, so orbit groups and
  objects, not a single face.
- Never look straight down on a character.
- Do not let a cut-out stand where the camera will pass through it.

## Staging rules

A character was shown sliced in half in a test render because it stood inside a wall. These rules
exist because of that.

- **Clearance.** No character stands closer to a wall, rail, pillar or large prop than one full body
  width, measured from the character's centre, including an outstretched arm or a held prop. A
  cut-out is a flat card wider than the body you see; anything on the far side of a wall is cut off.
- **Spacing.** Characters standing side by side are at least 1.2 body widths apart, centre to
  centre, so nobody overlaps.
- **Build the space for the cast.** Size every platform, balcony, room and stage for the number of
  people on it, with those clearances. If four people share a balcony, the balcony is built for
  four. Never squeeze people in to make them fit.
- **Check by calculation, not by eye.** Before rendering, list every character's distance to the
  nearest wall and to its neighbours and confirm each passes.

`engine/2d-documentary/tools/stage-check.mjs` is that calculation: it reads `src/beats.json`, takes
each character's body width, measures the distance from its centre to every wall segment and to
every other character, and prints one line per check with the number, exiting non-zero on a fail. It
runs before a render, not after.

## Character sheet gate (5a)

Read the script, list every recurring character and the extras each chapter needs, build them, and
render one sheet image: each main character large in front view, plus three-quarter, side and back
views, six expressions, four poses and palette swatches; all extras in a single line-up row; the
hero object. Check that every face actually has eyes open and a mouth before sending. Send it and
wait.

`engine/2d-documentary` renders that sheet with `npm run sheet` (composition `CharacterSheet`,
written to `out/character-sheet.png`).
