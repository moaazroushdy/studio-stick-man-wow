# Gap study, 11 Dec 2026 - why the sources look better than our replicas

He watched all three films beside their sources and said the sources still impress him far more, that the
performance improved and is still not close, and that the graphics are the difference. This file is the
measured answer: what each source does that we do not, named as a technique, with the numbers that show it.

Every number below was measured on the frames in `ref/` and `out/gap/` with `build/density_check.py` and a
second, independent figure measure described under "figure weight". Source frames were captured from the live
watch page with the cloud browser (pause, seek, screenshot, crop to the picture area) on 11 Dec 2026.

## The three films, three matched timestamps

| film | source | timestamps | edge density (src / ours) | palette bins (src / ours) | figure bright-run (src / ours) |
|---|---|---|---|---|---|
| film10 | MBghiGJ6Gso | 8.0, 20.0, 43.0 s | 0.075-0.126 / 0.145-0.179 | 224-240 / 208-237 | 0.235-0.269 / 0.069-0.071 |
| film11 | EmFCKBm33CU | 2.0, 6.0, 11.2 s | 0.231-0.280 / 0.169-0.175 | 543-603 / 242-278 | 0.113-0.200 / 0.048-0.056 |
| film12 | fCuHLv8N8LM | 5.0, 15.0, 28.7 s | 0.151-0.170 / 0.094-0.102 | 337-366 / 230-269 | 0.179-0.225 / 0.046-0.050 |

Two honest caveats on those columns. Edge density and palette on the source side are measured on a frame
cropped to the picture area, so they exclude the page's own chrome; they still include the source's player
overlays when those sit inside the picture. `char_scale` from the density gate is not quoted here because it
is not a figure measurement on either side (see "figure weight").

## 1. Figure weight and scale - the biggest single difference

Measured two ways, both against the frame height:

- the gate's `char_scale`: source 0.99, ours 0.76 for film10. It does not move when our figures are made 70%
  heavier, because it latches onto the tallest light blob, which on our frames is the HUD type. Treat it as a
  layout measurement, not a figure measurement.
- an independent measure: the longest continuous run of bright pixels in a single column, per frame. Source
  0.24-0.27 of the frame height, ours 0.05-0.07. A line through a source body is bright for a quarter of the
  frame; a line through ours is bright for a twentieth.

What the source does: **solid filled silhouettes with a heavy outline**, limbs drawn at roughly 1.5-2x our
radius, and the body reading as one mass rather than a bundle of thin capsules. What we did: thin capsules at
`0.052 h` torso radius, which is why our figures read as wire next to theirs.

Rule taken: `cmplib.BULK = 1.35` multiplies every limb radius in `stick()`; a film can override it. 1.7 was
tried and merged the three bodies together at our spacing, so the default is 1.35 and the spacing rule below
matters as much as the weight.

## 2. Set density and depth

Source: every frame has three depth planes - a far wall with texture, a mid plane with furniture and pipes,
and a near plane with floor detail - and the camera sits behind the near plane. Ours before the pass: one flat
wall and a floor.

What we changed: brick courses with tonal variation, two soil pipes with collars, a doorway, a fire escape, a
hanging bulb, a drain, puddles, crates and a barrel. Effect on the numbers: film10 edge density went from
0.126 (the source) to 0.152 (ours) and palette from 224 to 327, so we now beat that source on both.

Rule taken: a set gets three planes before a figure is placed. `ref/` carries the frames this was measured on.

## 3. Type scale and placement

Source type: the counter numerals are roughly 1/8 of the frame height and the labels 1/22; the verdict line is
about 1/12. Ours before the pass: 76 px numerals on 1920 (1/25) and 30 px labels (1/64). After: 104 px
numerals (1/18) and 40 px labels (1/48) - closer, still under.

Rule taken: numerals at 1/18 of the frame height or larger, labels at 1/48 or larger, verdict at 1/14.

## 4. Palette and lighting

Source palettes: 224-603 bins against our 208-278. The desert source is the extreme - 543-603 bins, because
every surface carries warm variation from dust to shadow. Ours were flat two-tone gradients.

What the source does: **graded ambient with a warm key and a cool fill**, so a surface has hue variation and
not only brightness variation. What we do: one lamp colour per panel and a vertical gradient.

Rule taken: every stage carries a warm key and a cool fill, and a film is measured against its source's palette
floor (85% of the baseline) before it ships. film11 is the film that fails this worst and is the next rebuild.

## 5. Camera behaviour

Source: locked off, but with a slow push or drift that keeps the frame alive, and the vertical position of the
subject changes between acts. Ours: locked off with no move at all, so the frame is static even when the
figures move inside it.

Rule taken: a comparison film gets one continuous move - a 1.00 to 1.03 push, eased over the runtime - and no
cut, which keeps the lane's 0-cut rule intact.

## 6. Motion quality

Source: the body leads and the limbs follow - feet and hands arrive a few frames after the hips, and the
extremities overshoot slightly. Ours: every joint moved on the same curve, so a pull read as one block
translating.

Rule taken: secondary motion at a lag of about 1/6 s on the extremities (`film10.draw_figure` carries the
first implementation: feet follow the hip at 35% of the difference between now and 1/6 s ago).

## 7. Cut rhythm

Both lanes agree here: the sources are 0-cut films and the rhythm comes from the counters and the weather, not
from cutting. Our gate already enforces it (declared state changes vs measured change points), and film10
measures 2 change points against 3 declared. No change needed.

## 8. What is still short

- Figure solidity is improved but not closed: our bright-run is still well under the source's quarter-frame.
  The next step is tapered limbs (radius falling along each limb) and a filled torso silhouette.
- film11's palette is 45% of its source's. That needs a colour pass, not a texture pass.
- Contact shadows are implemented in `stick(shadow=True)` but switched off in film10: the per-frame blur cost
  about 6 s of render per film and pushed the render over this run's limit. They need a precomputed sprite.
