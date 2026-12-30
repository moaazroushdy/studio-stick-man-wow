---
name: arabic-motion-graphics-merge
description: Arabic motion graphics in an RTL-native way — reading order and entrance direction from the right, word-only reveals that never cut a connected letter, shaping test strings before a scene is built, and a typography floor at phone width. Wired to build/mg/engine.js and build/mg/lint.py.
---

# Arabic Motion Graphics — موشن جرافيك عربي

Ported from `storytelling-explainer-video/skills/arabic-motion-graphics-merge`, 30 December 2026,
plus one correction the owner made by looking at a frame: a masked reveal cut a connected Arabic
word in half, which reads as broken text, not as animation.

## The law

**RTL is structural, not mirrored.** Reading order, progress direction, chart axes and entrance
sides follow Arabic reading. Anything that enters the frame enters **from the right**.

## Text rules

1. **Words, never characters.** Text is split on spaces only, so a ligature is never broken by an
   animation step.
2. **A word enters as a word.** Default reveal: the word travels a short distance in from the right
   of its own box and fades up (`build/mg/engine.js`, `reveal` unset). The mask mode
   (`reveal: "mask"`) exists for Latin text; on Arabic it shows a half letter and is refused by
   review, not by code.
3. **The reading order is the reveal order**: word 0 is the rightmost word of an RTL line, so it
   enters first, and the line fills from the right.
4. **Typography floor**: `mg.min_text_px` (40 px at 1080 wide) is the smallest caption this lane
   will encode; captions stay inside the declared safe area and above the platform UI band.
5. **Glyphs**: every character in the spec is checked against the font that draws it before the
   render (`build/text_glyphs.py` via `build/mg/lint.py`). Two films shipped a tofu box in December
   for a long dash and an ellipsis, neither of which Noto Sans Arabic draws: do not use them.
6. **A card that carries type is a plate, not a prop.** The label log records it that way, so a
   label on a card is not reported as a label covered by an object.

## Shaping test before a scene is built

Render the exact strings (ligatures, diacritics, Arabic + digits + Latin brand names) at 200% and
look at them. A borrowed RTL pattern is admitted only after it passes that test in this renderer.

## Where it is wired

`build/mg/lint.py` (side margins, safe area, `mg.min_text_px`, caption word and character ceilings,
glyph coverage), `build/mg/engine.js` (RTL reveal direction, word-level entry), and the label log
that `gate.py` reads for overlaps.
