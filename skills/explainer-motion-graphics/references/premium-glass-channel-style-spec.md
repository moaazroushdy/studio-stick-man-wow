# Premium Glass Topic Channel — Style Spec (owner order 2026-12-19)

Owner rejection that created this spec: «ايه الحزام اللي ماشي دا عايز موشن
جرافكس احسن… يختارلي افضل الصور والرسومات وتتحط في البايبلاين بتاع ستيكمان».
The flat 3-stripe conveyor belt (v3 proof) is BANNED as a final diagram.
Replacement: an original, licence-safe **glass topic channel** drawn in code
(SVG), no external images, no copied artwork.

## Bounded tournament (micro/standard, frozen rubric)
Rubric: concept clarity 30 / premium feel 25 / motion richness 20 /
Arabic RTL fit 15 / render cost 10. Hard gates: light palette, original
drawing, deterministic seek(t) render, readable at 168px.

| Candidate | Clarity | Premium | Motion | RTL | Cost | Total | Verdict |
|---|---|---|---|---|---|---|---|
| A flat 3-stripe belt (v3 proof) | 18 | 6 | 8 | 10 | 10 | 52 | REJECT — owner-called cheap |
| B glass topic channel: glass panel, 3 numbered slot-queue lanes, glowing receipt cards + trails, offset bookmark flags, consumer reader heads with scan beams, counter dashboard card | 28 | 23 | 19 | 14 | 8 | **92** | **KEEP — shipped in Kafka v3 full film** |
| C dark neon dashboard | 24 | 20 | 17 | 11 | 8 | 80 | REJECT — breaks light-palette law |
| D isometric factory conveyor | 20 | 19 | 14 | 9 | 4 | 66 | REJECT — clarity + cost |

One-lever refinement after keep: card scale .62→.80 (168px legibility),
counter card raised clear of lane 0, shelf removed from title zone.

## Component anatomy (templates/kafka-glass-channel-scenes.js → channel())
- Glass panel 1040×560 @ (800,300): layered gradients (#EAFBF7→#A8DCD6),
  white rim light, diagonal sheen, offset depth shadow — depth, not flat.
- Header bar: teal gradient, «توبيك الإيصالات» RTL right, `TOPIC · receipts`
  LTR left, gold live-dot pulse.
- 3 partition lanes (P0 teal #14B8A6 / P1 coral #F0643C / P2 sky #3B9BD4):
  rounded slot-queue rows, 10 numbered slots per lane (0–29 offsets),
  dashed data-stream line (moving dashoffset = flow, NOT belt stripes).
- Receipt cards: white, coloured header, offset number badge, glow halo +
  horizontal glow trail, bob ±4px, tilt ±3°.
- Offset bookmarks: gold flag on a pole at the reader's slot, number inside.
- Consumer readers: rounded reader heads, scan-beam cone, antenna + gold dot.
- Counter dashboard card: «أحداث محفوظة» + live count (tabular, LTR digits).
- States: boot (lanes stagger in), frozen (outage: cards hold, dim overlay),
  highlight lane (gold ring), dim (platform down).

## Numeric motion language (never eyeballed)
- Lane/card entrance 420ms cubic-bezier(.22,1.36,.36,1), overshoot ~8%,
  stagger 90ms (lane i delay i×220ms in boot, chip stagger 90–180ms).
- Chip pop 300ms cubic-bezier(.34,1.56,.64,1), scale .8→1 (outBack).
- Card flow: constant lane speed, ease only at pickup/drop; dash stream
  90px/s; glow trail 120px.
- Camera secondary: push 1.00→1.045/scene ease-out, cut pulse +1.2%;
  parallax L0 .3 / L1 .6 / L2 1.0 / L3 1.4 (declared; single-SVG render
  approximates with layer offsets).
- Motion reset ~2s (hero gesture cycle), no still >3s (background loops:
  clock second-hand step 6°/s + settle overshoot, plant sway ±2.6°,
  dust particles, window light breathing ±4%).

## Palette (locked)
Cream #FFF7EA · ink #173F3E · teal #0E7C7B/#14B8A6 · coral #F0643C ·
sky #3B9BD4 · gold accent #F2B33D (≤5%). Type: Noto Kufi Arabic;
title 58px/1080, chip 28px, caption 42px. Arabic split by words only.

## Reuse rule
Any explainer diagram that was a flat belt/stripe/arrow row must be rebuilt
as a glass channel / dashboard card with: numbered slots or counters,
flowing tokens with glow trails, state flags (bookmark/stamp), reader/
actor heads, and a header bar naming the concept in Arabic + LTR term.
