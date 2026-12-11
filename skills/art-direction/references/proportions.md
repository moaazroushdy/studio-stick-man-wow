# Proportions: measured rules for a 9:16 frame

Reference v1.0, 11 Dec 2026. Companion files: `proportions.json` (the same numbers, machine-readable),
`proportions.svg` (the diagram), `proportions.ar.md` (Arabic summary).

This file exists because a density number made a film uglier. The fix is not a taste argument, it is a
set of proportions taken from the people who teach composition and from the platforms that draw on top
of the frame, turned into numbers that can be checked on a rendered frame. Twenty-one external sources were read
for it, plus one measurement from this repo; every rule below carries the source id that supports it and the number that makes it checkable.
Where a classic rule does not survive 9:16, it says so and gives the reason.

Everything is stated at 1080 x 1920. `x` is a fraction of the frame width, `y` a fraction of the height.

## 0. The frame

1080 x 1920 is 1 : 1.7778 (long side over short side). It is not a canonical composition rectangle:

| rectangle | ratio | how far 9:16 is from it |
| --- | --- | --- |
| Root 3 | 1.732 | 2.6% |
| Phi | 1.618 | 9.9% |
| Root 4 | 2.000 | 11.1% |

Nearest is Root 3, and 2.6% is close enough that a Root 3 armature would nearly fit, but "nearly" is
how a grid that looks right ships a placement that is wrong. The rule: **derive the armature from the
frame's own diagonals, not from a named rectangle** [gridmakerpro].

## 1. Where the picture actually is

Three platforms, three different reserves, in pixels at 1080 x 1920 [shotstack][primores]:

| surface | top | bottom | left | right |
| --- | --- | --- | --- | --- |
| TikTok in-feed ad | 240 | 660 | 120 | 120, plus a 180 px button rail from y 840 |
| Instagram Reels ad | 269 | 672 | 65 | 65 |
| YouTube vertical ad | 288 | 672 | 48 | 192 |

Taking the largest reserve on each edge gives one box that clears all three:

```
x 120 - 780     y 288 - 1248     660 x 960 px
```

Below y 840 the right edge is 780, not 888, because TikTok's button column starts there. Backgrounds
and decoration may run full bleed; text, faces, numbers and the punchline live in the box.

Two consequences that matter more than the box itself:

- **The usable centre is (450, 768), not (540, 960).** It is up and to the left of the frame's
  geometric centre [shotstack]. Centring a layout on (540, 960) puts its bottom right corner under the
  caption bar and its right edge under the rail. The normalized usable centre is (0.417, 0.400), and
  0.400 is exactly the 2/5 harmonic line of the frame.
- **The usable box is 660 x 960 = 0.6875, close to 2:3.** So a 9:16 film is really composed inside a
  portrait 2:3 window, with the top 15% and bottom 35% belonging to the app.

Organic caveat: no platform publishes an organic safe zone, only ad zones [primores]. The ad numbers are
therefore a conservative superset. The repo's own floor is `gate.safe_bottom_pct = 15%`, which is looser
than every ad reserve; treat 15% as the absolute floor and 0.65 (the box's bottom) as the working line.

## 2. The classic grids, measured on this frame

| line | fraction | px | verdict |
| --- | --- | --- | --- |
| thirds, upper horizontal | 0.3333 | 640 | usable, the natural bar / horizon line |
| thirds, lower horizontal | 0.6667 | 1280 | **dead**, 32 px inside the caption bar |
| thirds, left vertical | 0.3333 | 360 | usable, best x for a single figure |
| thirds, right vertical | 0.6667 | 720 | 60 px from the button rail, elements only |
| phi, upper horizontal | 0.3819 | 733 | usable, and 93 px below the thirds line |
| phi, lower horizontal | 0.6180 | 1187 | marginal, 61 px above the safe bottom |
| phi, left vertical | 0.3819 | 413 | usable |
| phi, right vertical | 0.6180 | 667 | 113 px from the rail |
| armature, upper left | 0.2404 | 260, 462 | usable focal point |
| armature, upper right | 0.7596 | 820, 462 | element only, outside the text box |
| armature, lower two | 0.2404 / 0.7596 | 260 / 820, 1458 | **dead**, under the caption bar |

The pattern is simple and it is the whole design problem of this format: **the proportion lines that
survive are the upper ones.** Compose in the top 65% of the frame. The lower third is the platform's.

Phi and thirds differ by 93 px vertically (0.049 of the frame height) and 53 px horizontally. At this
size that is one line width of difference, which is why the two are usually interchangeable here, and
why neither is worth arguing about. What is worth arguing about is 640 against 1280.

## 3. Rule of thirds: what survives, what does not

- The **lower horizontal third does not survive**. 0.667 x 1920 = 1280, and the safe bottom is 1248 on
  the strictest platform. A horizon, table edge or bar line on the lower third is covered by the
  caption, the username and the CTA row on every surface.
- The **vertical thirds survive, but asymmetrically.** The right third sits 60 px from the button rail,
  so the breathing room that thirds promises exists only on the left. Put a single figure on the left
  third (x 0.333) and the empty space on its left is real [mmcvision][reelmind].
- **Centring is not automatically wrong here, and it is not automatically right either.** mmcvision
  calls the horizontal centre a trap in 9:16; the measurable version of that complaint is that the
  usable centre is at 0.417, not 0.5. A subject on 0.5 with a two-line caption under it is off balance
  by 90 px.
- Roger Deakins says he has not used the rule of thirds consciously since art college and that a good
  image comes from "just use your eyes" [superdirector]. The useful reading: thirds is a placement
  check, not a belief. Use it to catch a mistake, not to generate a frame.

## 4. Fibonacci and the harmonic divisions

The divisions that recur in composition teaching are 1/4, 1/3, 2/5, 1/2, 3/5, 2/3, 3/4 and the phi pair
0.382 / 0.618 [expertphotography][fujifilm]. On this frame, as y:

| 0.25 | 0.333 | 0.382 | 0.400 | 0.500 | 0.600 | 0.618 | 0.667 | 0.750 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 480 | 640 | 733 | 768 | 960 | 1152 | 1187 | 1280 | 1440 |

Usable for horizontal lines: 0.382, 0.400, 0.618 (tight). Usable for verticals: 0.382, 0.618. Dead:
0.667 and below. 0.400 is the one to remember, because it is both the safe-box centre and the 2/5 line,
so a bar or a horizon placed there is on a harmonic division and in the middle of the usable picture at
the same time.

The golden spiral is a route through a landscape frame; on a 9:16 frame it has no natural orientation
and eight equally defensible ones [fujifilm]. Do not use it as a check here. Use the lines.

## 5. Dynamic symmetry

Hambidge's system: a small family of rectangles whose ratios are irrational (Root 2 = 1.414, Root 3 =
1.732, Root 4 = 2, Root 5 = 2.236, Phi = 1.618), each generating diagonals and reciprocals whose
intersections are the placement points [gridmakerpro]. Two things are true at once:

- The method survives, and it is better than thirds in principle: placement derives from the canvas's
  own proportion instead of being imposed on it. For 9:16 that means the frame's own diagonal, not
  Root 3.
- The named rectangles do not survive, because none of them is 9:16. Drawing a Root 3 armature on this
  frame puts every intersection 2.6% off, which is 30 to 50 px.

The frame's own armature intersections are at (0.2404, 0.2404), (0.7596, 0.2404), (0.2404, 0.7596) and
(0.7596, 0.7596). The top two are usable; the bottom two land at y 1458 and are dead.

The empirical claim that viewers prefer these positions is contested: some studies find a preference,
others find none [gridmakerpro]. Use the system for consistency, not for magic.

## 6. Type

**The scale.** A modular scale is a sequence built on one ratio; Bringhurst's definition is "a modular
scale, like a musical scale, is a prearranged set of harmonious proportions" [alistapart]. The classic
print scale everyone quotes is an approximate geometric series with documented exceptions, and
Bringhurst's actual instruction is to limit the number of sizes, not to hit a ratio [mocmallen]. So the
ratio is a tool for consistency, and the constraint that matters is the number of levels.

**Why 1.25 and 1.333 behave differently here.** The readable range on this frame is roughly 40 px to
190 px, a ratio of 4.5:1. At 1.25 that range holds eight steps; at 1.333 it holds six, and every step
overshoots its floor by more. But 1.25's first steps are small: 40 to 50 px is 10 px at 1080 wide,
which is under a millimetre on a 6-inch phone and does not read as a rank difference at arm's length.
The rule that follows:

- build the scale at **1.25 from a 40 px base** (40, 50, 62.5, 78, 98, 122, 153, 191),
- require **at least two steps (1.5625x)** between two levels the eye has to rank,
- keep **three levels per frame at most**; NN/g's ceiling is three contrast variations before hierarchy
  collapses [nngroup]. A frame with four sizes has no hierarchy, it has a list.

**The floors, and snapping them.** The gap study measured the sources' type: label 1/48, numeral 1/18,
verdict 1/14 of frame height. In pixels that is 40, 107 and 137. Those three are measurements, not one
scale (107/40 = 2.67, 137/107 = 1.29). Snapped to the 1.25 scale they become 40 (step 0), 122 (step 5,
14% over its floor) and 153 (step 6, 11% over). Snapping costs a little size and buys a scale.

**Line rules.** 32 characters maximum, 60% of frame width maximum, two lines maximum, 1.5 s on screen
minimum [axisaistudios][asapmotion]; the repo's `gate.caption_max_chars = 32` already agrees. At 40 px,
32 characters is about 704 px, which is 65% of the width, so the two limits are the same limit.

**Where type goes.** y 0.15 to 0.65. Never above 0.15 (search bar, header, logo), never below 0.65
(caption, username, CTA, sound). Practitioners who place lower thirds at 70 to 85% [axisaistudios] are
working in organic drama, where the CTA row is absent; that is a judgment call with no published spec
behind it [primores], and it fails the cross-post test.

## 7. Colour by area

The 60-30-10 rule says split a composition's colour by area, roughly 60% dominant, 30% secondary, 10%
accent [designvocabulary]. It is a trade convention, not a measured perceptual law: the entry that
defines it says no source names an inventor or offers a measurement that these proportions are more
pleasing, and that the numbers are round figures, not targets. Designers break it on purpose and the
better rooms often do [livingetc].

What is real inside the rule is scarcity: an accent works because it is small and contrasting, and once
it is everywhere it stops being an accent [designvocabulary][nngroup]. So the rule we keep is the band,
not the exact numbers:

| role | share of frame area | what it is in our films |
| --- | --- | --- |
| ground | 0.55 - 0.70 | the set, the sky, the wall |
| secondary | 0.25 - 0.35 | the figure mass and the mid plane |
| accent | 0.05 - 0.12 | the counter, or the verdict, whichever carries the payload |

Plus: at most four colours, two primary and two secondary, at most three contrast variations [nngroup];
text contrast 4.5:1, large text 3:1 [xavierreye]; subject against ground 1.5:1 [gate].

Measure it by area, not by count. The palette-bin metric in `evaluate.py` counts distinct colours, which
measures variety; it cannot tell a 5% accent from a 50% one. The check here is k-means in CIELAB, k=4,
sorted by area share.

## 8. Hierarchy and eye path

Hierarchy is built from contrast, scale and grouping, in that order of strength [nngroup]. Flow is an
entry point, a path and an exit [smashing]; Arnheim's structural net puts magnets at the centre and the
four corners, and reading patterns like Gutenberg, F and Z describe text-heavy pages, not designed
frames, which is why they are useless here.

The checkable version for a film:

1. exactly **one** region at maximum local contrast, and it is the element the film is about;
2. the declared order is written in the plan (for these films: figure, counter, verdict, label) and the
   rendered frame's measured contrast order matches it;
3. no bright patch inside the outer 8% of width or 10% of height unless it is that focal, because a
   bright object at the edge pulls the eye off a correctly placed subject [expertphotography].

## 9. The cast in the frame

- **Centroid** inside x 0.25 - 0.55 and y 0.35 - 0.65. The safe box's centre is (0.417, 0.400), which
  is the natural anchor for a layout; the measured source cast in film10 sits lower, at 0.52 - 0.59 of
  frame height [film10-camera-read], and both are inside the band. 0.65 is the hard edge, because that
  is where the caption bar starts.
- **Figure weight**: the longest continuous bright run through a figure should be at least 0.20 of the
  frame height. The sources measure 0.24 to 0.27; our films measured 0.05 to 0.07 before the December
  fix, which is the whole reason the figures read as wire.
- **Headroom**: top of head below y 0.15. Feet may reach y 0.75 but not 0.80.
- **Vertical elements**: a doorway, window, pole or wall edge is the 9:16 equivalent of a leading line.
  Put its jamb on a vertical third (0.333) or phi vertical (0.382), and the head of a doorway on the
  upper third line, so the frame's geometry does something instead of framing nothing.

## 10. The rules

| id | rule | number |
| --- | --- | --- |
| `art.grid.horizon` | bar, horizon or table line | y 0.333 +/- 0.02 or 0.382 +/- 0.02; never 0.64 - 0.70 |
| `art.grid.subject_x` | figure centroid x | 0.28 - 0.50; 0.60 - 0.72 is the rail zone |
| `art.type.on_scale` | every type size | a step of 40 x 1.25^n, within 2%, and above its floor |
| `art.type.levels` | distinct sizes per frame | 3 maximum, adjacent semantic levels >= 1.5625x |
| `art.type.safe` | text bounding box | x 0.111 - 0.722, y 0.15 - 0.65 |
| `art.type.line` | one line of text | <= 32 chars, <= 0.60 width, <= 2 lines |
| `art.colour.share` | CIELAB cluster area | ground 0.55 - 0.70, secondary 0.25 - 0.35, accent 0.05 - 0.12 |
| `art.colour.one_accent` | clusters near maximum chroma | exactly 1, touching the payload element |
| `art.hierarchy.focal` | regions at maximum local contrast | 1 |
| `art.hierarchy.edge` | bright area in the outer band | <= 0.02 of the frame |
| `art.figure.weight` | longest bright run through a figure | >= 0.20 of height |
| `art.figure.centroid` | silhouette centroid | x 0.25 - 0.55, y 0.35 - 0.65 |

`proportions.json` carries the same list with the measurement definition and the pass condition for each.

## 11. The classic rule that does not survive 9:16

**The lower horizontal third.** 0.667 x 1920 = 1280 px, and every platform reserves 660 to 672 px at the
bottom, so the safe bottom is 1248. The line is 32 px inside the caption bar. A horizon, a bar or a table
edge placed on "the lower third" is covered by the app on all three surfaces, and the composition loses
its own floor line. The upper third (640) and the phi line (733) are the ones that work, and the reason
the rule keeps getting repeated is that it was measured on a 4:3 or 3:2 frame where the lower third is
still inside the picture.

Two more, more quietly: 60-30-10 is a convention and not a law [designvocabulary], and the golden spiral
has no orientation on a portrait frame [fujifilm].

## 12. Sources

All read on 11 Dec 2026. Platform pixel numbers come from two independent compilations that both say
they measured the platforms' own template files, and they agree [shotstack][primores].

| id | source |
| --- | --- |
| expertphotography | https://expertphotography.com/golden-ratio-photography |
| fujifilm | https://www.fujifilm-x.com/en-us/stories/advanced-month-1-composition-2-golden-ratio/ |
| artincontext | https://artincontext.org/golden-ratio-overlay/ |
| gridmakerpro | https://gridmakerpro.com/learn/dynamic-symmetry-complete-guide/ |
| mmcvision | https://mmcvision.com/composing-for-vertical-without-ruining-the-wide/ |
| reelmind | https://reelmind.ai/blog/short-side-cinematography-framing-techniques-for-vertical-video-formats |
| superdirector | https://superdirector.app/learn/shot-composition |
| alistapart | https://alistapart.com/article/more-meaningful-typography/ |
| mocmallen | https://www.mocmallen.com/blog/the-modular-scale-is-a-convention |
| xavierreye | https://xavierreye.com/en/tutos/composition-typographie |
| designvocabulary | https://designvocabulary.com/en/entries/sixty-thirty-ten/ |
| livingetc | https://www.livingetc.com/advice/is-the-60-30-10-rule-outdated |
| nngroup | https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ |
| smashing | https://www.smashingmagazine.com/2015/04/design-principles-compositional-flow-and-rhythm/ |
| shotstack | https://shotstack.io/learn/vertical-video-safe-zones/ |
| primores | https://primores.org/wiki/marketing/short-form-video-safe-zones/ |
| asapmotion | https://asapmotion.co/guides/vertical-video-motion-graphics/ |
| axisaistudios | https://www.axisaistudios.com/blog/lower-third-design-for-vertical-drama-mobile-legibility |
| 24fps | https://24fps.dev/video-editor/layouts/thirds-bottom-subject |
| caba | https://www.caba.in/blog/motion-graphics-for-reels |
| envato | https://elements.envato.com/learn/motion-graphics-for-short-form-video |
| film10-camera-read | https://github.com/moaazroushdy/shorts-studio/commit/9060d6f (this repo) |

Three books are quoted on those pages rather than read directly: Bringhurst, *The Elements of
Typographic Style* [alistapart][mocmallen][xavierreye]; Hambidge, *The Elements of Dynamic Symmetry*
[gridmakerpro]; Arnheim, *Art and Visual Perception* [smashing].

Source quality, stated plainly: the platform numbers are the strongest thing here because two
compilations of the platforms' own files agree pixel for pixel. The composition rules come from
photographic and design teaching, which is craft knowledge, not experiment. asapmotion, axisaistudios,
caba, envato and reelmind are vendor content, used only where their numbers corroborate each other or
the stronger sources; none of them is load-bearing alone.

## 13. What is still open

- The ad safe zones are ad zones. No platform publishes an organic spec [primores]; test the layout on
  a phone before a run.
- Dynamic symmetry's perceptual claim is contested; the geometric method is not.
- Nothing here is wired into `evaluate.py` yet. The code owner adds the six gate ids listed in
  `proportions.json` under `wiring.suggested_gate_ids` and reads the numbers from the file.
