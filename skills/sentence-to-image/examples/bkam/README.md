# «بكام» — the frame table, run for real

The Closa film «بكام» (the customer asks the price, the seller answers with the price, the sale
becomes a number). Eight script sentences, timed from `speech-20261221-134534.wav` (40.60 s), the
Lamis reference from `closa-shorts-line/assets/f2b-1-mall.png`, in the look the owner approved in the film
he called «حلو جدا»: dark green satin blouse with the gathered neckline, cream trousers.

## What this folder is

| file | what it is |
|---|---|
| `build_frames.py` | the builder: reads the sentences, assembles every prompt from the frame record, writes the two files below |
| `frames.json` | the frame table — twelve records, the only source of truth for order, timing, cuts and captions |
| `PROMPTS.md` | the twelve copy-paste prompts, one per frame |
| `proof/s01b_fear_grip.jpg` | the generated proof frame for `s01b` (delivered as a 1080x1920 PNG; the JPEG here keeps the repository light) |

## The budget: eight sentences, twelve frames

Sentences 1, 3, 6 and 8 run past 4.5 s, so each is split at its own hinge (owner's rule, 21 Dec 2026).

| sentence | length | frames | hinge |
|---|---|---|---|
| 1 | 6.04 s | `s01a` + `s01b` | after «بكام؟» |
| 2 | 4.28 s | `s02` | — |
| 3 | 4.64 s | `s03a` + `s03b` | after «بدري» |
| 4 | 4.12 s | `s04` | — |
| 5 | 4.16 s | `s05` | — |
| 6 | 4.80 s | `s06a` + `s06b` | after «بكام؟» (the repeat) |
| 7 | 4.44 s | `s07` | — |
| 8 | 4.92 s | `s08a` + `s08b` | after «سعر» |

Twelve frames, 37.40 s of sentences, the audio's own 2.4 s of gaps and 0.8 s tail untouched.

## What each frame is asked to do

| frame | the object | the gaze | the cut |
|---|---|---|---|
| `s01a` | a blank price card slid across the counter | down at the card | push-in 1.00→1.05 |
| `s01b` | the same card, gripped to her chest | down-left at her own hand | push-in 1.00→1.07 |
| `s02` | two identical boxes side by side | up at his eyes | pull-back 1.06→1.00 |
| `s03a` | the card pushed across the counter (hand insert, no face) | — | truck right |
| `s03b` | four cards in a row | down at the row | pull-back 1.05→1.00 |
| `s04` | one card pushed forward by his finger | down at the chosen card | push-in 1.00→1.06 |
| `s05` | her raised index finger | at his eyes | push-in 1.00→1.05 |
| `s06a` | her flat palm stopping the card | at her own palm | push-in 1.00→1.06 |
| `s06b` | the open palm, held | into his eyes, across the axis | push-in 1.00→1.05 |
| `s07` | an open folder, a sheet with a hand-drawn circle | at the circle | push-in 1.00→1.07 |
| `s08a` | the card swept off the counter edge | — | truck right |
| `s08b` | the box held by both hands | down at the box | pull-back 1.05→1.00 |

## The gates, as they actually came back

```
$ python3 skills/sentence-to-image/scripts/check_frames.py \
      skills/sentence-to-image/examples/bkam/frames.json
PASS - frame table complete, budgeted, timed, continuous, mute-read recorded

$ python3 skills/sentence-to-image/scripts/check_frames.py ... --render
REFUSED - 12 problem(s)
1. s01a: mute read is not independent - the frame's author cannot read it, ...
```

That refusal is the point. The authoring gate passes; the render gate does not, because the twelve
mute reads in this file were written by the frame's author. Before a render is paid for, an
independent reader must be given each frame with the caption band masked plus three candidate
sentences (the right one and two decoys from the same script) and the verdicts must be written into
`mute_test`. The builder leaves `independent: false` on purpose so that nobody can mistake an
author's read for a viewer's.

## The proof frame

`s01b` was generated with the prompt in `PROMPTS.md`, with the mall reference attached and the
instruction to keep her face and outfit exactly. What it shows without its caption: a woman in a white
shirt at a jewellery counter, holding a small blank card against her chest, brows pulled together,
looking down at the card, a customer's dark shoulder at frame-right. The mute read recorded for it:
"she is afraid of the price she is holding".

Two things came back wrong on the first pass and were fixed by regenerating, not by editing the
record: the wardrobe (the first render wore the table's look 1, a white shirt, while the approved film
dresses her in the green satin blouse) and the grip (the first render held the card; the frame asks
her to clamp it, so the card bows under the thumb and the fingertips press in). The framing was also
MCU on the first pass and is a true CU here: head and chest only, her face in the upper half.

## What this run does not do

It does not render the film, does not touch the version with the owner, and does not publish. The
eleven frames besides `s01b` are written as prompts and not generated: that spend belongs to the
render owner, after the independent mute read.
