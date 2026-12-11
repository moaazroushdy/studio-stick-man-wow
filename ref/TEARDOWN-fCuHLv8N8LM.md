# Teardown: fCuHLv8N8LM — "Action vs Hope: Who Will Escape?" (Mindframe Animation)

Captured 2026-12-11 17:39 EET through our own signed-in browser session: frames drawn from
the player into a canvas, one full frame at t=28.9 s saved at 608x1080. Public numbers at
capture: **1,096,842 views**, published 2026-12-08.

## What it is

A wordless split-screen comparison. One flooded room, one EXIT door, two stick figures.
The top panel is labelled **ACTION** and its figure works the problem: it swims, it forces
the door, it climbs. The bottom panel is labelled **HOPE** and its figure waits: it stands,
it gestures, it looks up. The water rises through the whole film. The two panels never cut
away from each other; the argument is the comparison itself.

## Measured, at 608x1080 (multiply by 1.777 for 1080x1920)

| element | measured |
|---|---|
| length | 33.12 s |
| cuts | none. One continuous take, both panels animating together |
| layout | two panels, 1 px pure-black seam at y=512, that is 47.4% of the height (y=910 at 1920) |
| panel heights | top 0..512, bottom 513..~1010, then a black band to the bottom |
| labels | "ACTION" and "HOPE", small caps, top-left of each panel, x=18, cap height 17 px (30 px at 1080) |
| panel grade | top rgb(25,34,52) cool navy; bottom rgb(64,71,78) warmer grey; the difference is the point |
| figures | white stick figures with a soft blue rim, no faces |
| on-screen words | short exclamations in white caps, and the payoff in white with one red word |
| payoff | "WHICH ONE ARE YOU?" from about 28.7 s to the end, large type, ~188 px tall at 608 (334 px at 1080) |
| bottom band | pure black, channel name "Mindframe Animation" in grey, small |
| accumulation | the water line rises across the full 33 s, so every second changes the frame |

## The grammar to build to

1. One room, one obstacle, two figures, one difference between them. Never explain the
   difference in words; the panels are the explanation.
2. No cuts. The picture changes because the world changes (water rising, door failing),
   not because the camera does.
3. Labels at the top-left of each panel, small, so the viewer reads them once and then
   reads the action.
4. Two grades, one per panel, so the eye can tell which is which at a glance.
5. On-screen words only as exclamations, one at a time, never a sentence.
6. The payoff is a question aimed at the viewer, held for the last few seconds, with one
   word in red.
7. Length: 30-35 s. This is the deep-story band, not the 15 s band.

## What we cannot do in this lane yet

The repo's engine renders the same comparison shape (film7/film8 lineage), and the gate's
own README records the honest gap: our motion sits at 0.48 of the source's, and the source
builds across the film from 0.078 to 0.129 per second while our cut sits flat. That ratio
is the thing to close before this film ships, not the layout.

## Evidence

- `ref/fCuHLv8N8LM-sheet.jpg` — 15 frames at 2.2 s spacing
- `ref/fCuHLv8N8LM-t28.9.png` — one frame at the payoff
