# Locks & palette — copy verbatim into every scene spec

## Palette law (measured bins, reference XsGxLAZHxaU)
Wall lavender #B8A7D7 · night navy #353556 · pale lilac #E8D6EF ·
near-white #EEF3F6 · mint #D1E8EC · shutter grey-blue #B9C5CB ·
deep navy #18162B · muted violet #4C4C6D · head near-black #0C0E11 ·
furniture purple #6F5293 · window blue #AAD5EA.
Suit colours (original per film, one per character, flat, no gradient):
protagonist teal #1E8A96 · friend coral #F08C5A · authority sage #6FA287 ·
crowd pink #E8A7C3 / yellow #F2C14E / cream #EFE6D0 / lilac #B79CED.
Accents only: poster red #D64541, poster yellow #F2C14E, glow green
#7BE495, floor line yellow #FFD166. Saturation stays pastel (reference
mean 26.5%); glow/stamp moments may exceed it briefly (ricksclips lever).
Day set = lavender geometry; night set = same geometry in #353556/#18162B.

## Character lock template (fill once per film, never edit mid-film)
```
CHARACTER LOCK — <name>: solid-black round head, diameter 25% of figure
height, no nose/ears/neck/hair except <hair silhouette>. One-piece suit
<HEX>, darker zipper line centre torso, thin tapered limbs, black dot
hands, <shoe colour> tiny shoes. Face: two white eye marks + tiny white
mouth; default expression <half-lid/dot>; expressions by eye-shape swap
only. Height <x> heads; relative height vs protagonist <ratio>.
Accessory (one only): <...>. Never: outlines on body, gradients, skin
tones, extra fingers, text on suit.
```

## Set lock template
```
SET LOCK — <hero set>: flat side-on stage, wall <HEX day>/<HEX night>,
ground line 78% picture height, floor accent line #FFD166. Fixed
furniture: <list with x positions %>. 4 translucent diagonal beams
down-right 65°, alpha 16% white, over characters. Signage slot upper-
right, poster slot upper-left. Furniture never moves; only palette,
<state element: shutter/door/curtain>, occupants change. No perspective,
no cast shadows except contact shadow + glow halos.
```

## Typography law
Bold geometric sans (DejaVu Sans Bold / Noto Sans Bold in render route),
ALL CAPS, tight leading. Kicker 2.2% of picture height letter-spaced over
headline 7-11%. Placard: white rounded rect, black text, one red accent
word/number. Machine pill: green #2E9E5B, white text. Show card: navy
#232946, white headline, yellow subline. Countdown numeral: glowing red,
>=18% picture height. Signage readable at 168px or it is redesigned.
Arabic versions: Noto Sans Arabic Bold, RTL words-only shaping, same
placard system (arabic-video-typography + captions-artistry laws).
