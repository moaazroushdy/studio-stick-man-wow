---
name: sentence-to-image
description: Turn each sentence of a script into one frame that says the sentence without its caption — pose, face, gaze, the object in the hand, and the camera — then a copy-paste image prompt per frame and a delivery folder the edit drops in. Encodes the owner's rule of 2026-12-21: every sentence gets its own picture, the transitions are hard and fast, the body language and the facial expression carry the meaning, and the object she holds or the thing she looks at points at the sentence. Load it before a film's frames are generated, and whenever a film reads as captions sitting over unrelated pictures.
---

# Sentence to image — الجملة تبقى صورة

Owner's order, 21 Dec 2026, on the "بكام" film:

> «عايز كل جملة بصورة بترنزيشن سريعة جدا. الصورة بتعبر بالبادي لانجوج والفيسيل اكسبريشن. ويا سلام لو ماسكة حاجة أو بتبص لحاجة بتدل على الجملة.»

Three demands, and this skill is only those three made checkable:

1. **One sentence, one frame** (and a second frame when the sentence runs long).
2. **The frame says the sentence with the body, the face, the gaze and the object** — not with the caption.
3. **Fast transitions**: a hard cut at every sentence boundary, and nothing sits still inside a frame.

It does not write the script, choose the wardrobe or the look, render the film or add the voice. It sits between the script and the edit.

## 1. Where it sits in the pipeline

| stage | owner | artifact |
|---|---|---|
| S3 script and captions | screenwriter | `build/specs/<film>.spec.json` captions block |
| **S3.6 sentence → frame table** | **director** | **`build/frames/<film>/frames.json`** |
| S3.7 frame generation | director | `build/frames/<film>/s01_….png` |
| S4 spec and shot list | director | the frame table is the shot list for a stills film |
| S7 render / S9 cut | lighting-render, editor | the film, from the delivered frames |

A film on the stills route cannot enter S4 without a frame table that passes `scripts/check_frames.py` and a recorded mute-read gate (§7). No frame table, no generation spend.

## 2. The input contract

```json
{
  "film": "bkam",
  "language": "ar",
  "audio": {"file": "speech-….wav", "duration_s": 40.6},
  "character": {
    "name": "Lamis",
    "reference_images": ["assets/f2b-1-mall.png"],
    "wardrobe_look": "the look the owner approved in the reference still",
    "face_lock": "dark brown hair in a loose updo with face-framing strands, warm brown eyes, defined brows, small gold hoops",
    "modesty_check": "on the generated image: face, neck, hands and forearms only"
  },
  "channel": {"name": "Closa", "canvas": [1080, 1920], "fps": 30, "palette": "warm showroom gold on charcoal", "caption_band": [1240, 1460], "safe_zones": "keep faces and props out of the top 12% and the bottom 24%"},
  "sentences": [
    {"i": 1, "text": "…", "start": 0.30, "end": 6.34}
  ]
}
```

Every field is required. A frame cannot be written against a missing character reference: a described face drifts between frames, and a drifting face is the one defect a viewer names first.

## 3. The frame budget — one sentence is one frame until it runs long

The owner's rule: **a sentence longer than 4.5 s gets two frames, not one.**

```
n_frames = 1                      if duration <= 4.5 s
n_frames = ceil(duration / 4.5)   if duration >  4.5 s
frame_length = duration / n_frames          must land in [1.8 s, 4.5 s]
```

- The split point is the sentence's **hinge** — the clause where the meaning turns (`سأل بكام؟` | `الخوف…خلاك ترد بالسعر`) — never the arithmetic middle.
- The two frames are two different pictures: the second changes at least two of {shot size, subject position, prop, gaze target, background}. A push-in on the same frame is not a second frame.
- Never split below 1.8 s: two frames of 0.9 s are one unreadable flash.
- A sentence under 2.2 s keeps one frame; do not pad it to hit a rhythm.

Measured targets that set those numbers: the median first visual cut in 35,066 Shorts is 2.53 s (R38); 60–66 % of viewers leave inside the first 3 s (R41); most swipes land at 1.2–1.3 s (R40). A frame that needs 5 s to be understood is a frame that lost the viewer twice.

## 4. The five channels, and the one that carries the sentence

Every frame declares five channels and names **exactly one** as `load_bearing`:

| channel | what it is | example |
|---|---|---|
| `pose` | what the body is doing: weight, spine, shoulders, hands | weight back on the rear foot, chin up, one finger raised |
| `face` | brows, lids, mouth, jaw | brows pinched in, lips parted, jaw tight |
| `gaze` | where the eyes are, and which way | down-left at the card in her hand |
| `object` | the thing held, touched or looked at, and which hand | a blank price card, right hand, chest height |
| `camera` | size, angle, lens, height | MCU, eye level, 50 mm, at her eye row |

Rules:

- **At least three of the five must be doing work.** A frame with pose only, plus a caption, is a talking head and is refused.
- The other four must not contradict the load-bearing one. A face reading fear over a body reading welcome is two sentences at once.
- **The object is the physical form of the sentence's abstract word.** "Price" → a card. "Comparison" → several of the same thing in a row. "The difference" → the product itself. "The real problem" → the page with the circle on it. If no object can be named, the sentence is not filmable yet; send it back to the script.
- **One object per frame, in one named hand, at one named screen position.** Two competing props is a caption in pictures.
- **The grip carries the emotion**: knuckles white = fear, open palm = offer, thumb over the top = claim, fingertips only = reluctance.

## 5. Writing the frame

A frame record has twelve fields and none of them may be blank:

```json
{
  "id": "s01b",
  "sentence_index": 1,
  "sentence": "العميل سأل بكام؟ والخوف من إنك تخسره خلاك ترد بالسعر. متجاوبش.",
  "hinge": "after «بكام؟»",
  "why": "the fear that produces the wrong answer, before the answer",
  "load_bearing": "object",
  "shot": {"size": "CU", "angle": "eye", "lens_mm": 85, "height": "her eye row", "reason": "a decision is happening; the face must fill the frame"},
  "pose": "shoulders drawn in, elbows tight to the ribs, card gripped at chest height",
  "face": "brows pinched and pulled together, lids lowered, lips parted but not speaking, jaw tight",
  "gaze": {"target": "the price card in her own hand", "direction": "down-left"},
  "object": {"name": "blank price card", "hand": "right", "position": "chest height, lower third, screen-left of centre", "state": "edge bent by the grip"},
  "set": "jewellery showroom counter, dark warm background, gold rim light, customer's shoulder as a dark mass at frame-right",
  "composition": {"subject_box": [0.18, 0.10, 0.78, 0.62], "negative_space": "upper right for the caption band", "safe_zone_check": "face inside 12–76 % of height"},
  "motion": {"camera": "push_in 1.00 → 1.06", "body": "one breath, one blink"},
  "duration_s": 3.02,
  "transition": "cut",
  "caption": {"text": "الخوف من إنك تخسره", "in": 3.30, "out": 6.34},
  "prompt": "…the copy-paste block from §6…",
  "mute_read": "she is afraid of the price in her own hand",
  "mute_test": {"reader": "independent-reader-1", "independent": true, "verdict": "pass"}
}
```

Six more fields ride along for the edit and the checks, and they are written by the builder, never by hand: `order`, `file`, `duration_frames`, the continuity pair `two_shot` / `screen_side` (which side of the axis each person stands on), and the evidence pair `generated` / `image` (whether a frame exists as a picture, and where).

`why` is one line and it is the sentence's job, not a mood. A frame whose `why` cannot be written in one line has no reason to exist and is cut, not illustrated.

## 6. The prompt — assembled, never improvised

Nine labelled lines, in this order, one frame per prompt. The order is the prompt-anatomy order the image-model guides converge on (R29, R30, R35).

```
SHOT: <size>, <angle>, <lens> mm, camera at <height>
SUBJECT: the same woman as the reference image — <face_lock>. Keep her face and her outfit exactly as in the reference; change only pose, expression, gaze, hands and background.
WARDROBE: <garment, cut, colour, fabric, coverage>
ACTION: <verb first: what the body is doing right now>
FACE: <brows, lids, mouth, jaw>
GAZE: <target and direction>
OBJECT: <name>, in her <hand>, at <position>, <state>
SET: <two or three planes, light source, palette>
COMPOSITION: subject at <box>, <negative space>, 9:16 with the caption band empty
STYLE: <channel look: warm showroom gold on charcoal, 50 mm, shallow depth>
NEGATIVE: no text, no letters, no watermark, no logo, no extra fingers, no face change, no different outfit, no revealing clothing
```

Prompt rules that decide whether the frame lands:

1. **State the pose and the action explicitly** — "hands naturally gripping the card at chest height", "looking down at the card", not "sad". Generic emotion words move the model less than a described body (R27, R37).
2. **Camera and lens language beats quality words.** "85 mm, eye level, shallow depth" does more than "8K, ultra detailed" (R31, R37).
3. **Always pass the character still as a reference image** and say what may change. Without a reference, refuse the frame (R36, R34).
4. **Ask for the caption band empty.** Text is burned in the edit, never generated (lane rule, §9).
5. **One avoid list per prompt**, the same list every time, so a defect that shows up once is refused everywhere (R33).
6. Model notes: gpt-image — describe the body, not the mood (R27, R37). Nano Banana — write a photographer's brief plus an avoid list (R33). FLUX — camera, lens, light in short precise phrases (R31). Ideogram — angle, shot type, subject position (R30). Luma — subject, style, composition, lighting, environment, mood, details (R29). Midjourney — subject and details first, parameters last (R32). Firefly — bracketed fields `[context][light][style]` (R35).

## 7. Gates — a frame that has not passed is not a frame

| gate | what it measures | how | pass |
|---|---|---|---|
| G-SI-1 completeness | every sentence has its frames; every frame has all twelve fields | `python3 skills/sentence-to-image/scripts/check_frames.py build/frames/<film>/frames.json` | exit 0 |
| G-SI-2 **mute read** | the frame says the sentence with the caption covered | an independent reader, given the **generated image** with the caption band masked and three candidate sentences (the right one plus two decoys from the same script) | picks the right sentence, or states its idea unprompted. Recorded per frame in `mute_test` with `basis: image`. `check_frames.py --render` refuses a frame whose verdict is `unverified`, whose read is self-assessed, or which has no generated image |
| G-SI-3 budget and timing | `n_frames` per §3, every length in [1.8, 4.5], sum equals the audio within 0.15 s | the same script | exit 0 |
| G-SI-4 continuity | eyeline side, wardrobe, and no two adjacent frames with the same object and the same gaze | the same script | exit 0 |
| G-SI-5 delivery | naming, size, order, contact sheet | the same script + `--delivery` | exit 0 |

**A read of a description is not a gate.** A written description of a frame is written by someone who knows the sentence, so choosing that sentence back is paraphrase, not comprehension. On «بكام» twelve descriptions were read on 21 Dec 2026 and scored 12/12; that number counts for nothing. The only read that counted was the one taken from a generated image, and every frame without an image stays `unverified`.

**G-SI-2 is a gate, not advice.** A frame that fails it does not go to the edit. The repair order is cheapest first: change the **object**, then the **gaze**, then the **pose**, then the **camera**; a rewrite of the prompt with the same five channels reproduces the same unreadable frame.

`mute_test.independent` must be `true` before a render is paid for, and the checker enforces that with `--render`: at authoring time a self-read may be recorded, but the table cannot pass `--render` on one. The author of the frame cannot be its own reader: they know the sentence. A second agent is enough, and it must be given the image and the three candidates, never the script.

## 8. Fast transitions — the cut is the rhythm

- **Every transition is a hard cut.** No dissolves, no wipes, no fade to black between frames. A dissolve between two stills reads as a slideshow; a cut reads as a film.
- **Consecutive frames must differ in at least two of** {shot size, subject position, prop, gaze target, background}. This is what makes the cut feel like a change of attention rather than a re-render.
- **Nothing sits still for more than 2.0 s inside a frame.** One camera move (push-in, pull-back, truck or tilt) of 3–8 % scale, plus one small body motion (breath, blink, weight shift). This is the repo's static-scene rule applied to a still.
- **Cut on the blink** — the cut lands where the viewer's attention already wants to move (R21, R23). Practically: cut on the last stressed word of the sentence, not after the breath.
- **Keep the axis.** Two people talking stay on opposite screen sides across every cut (R20), and the eyeline direction matches where the target sits on screen (R16, R17).

## 9. Lane rules (they outrank every craft rule above)

- **Closa has no music.** Frames carry no music bed, and nothing in this skill adds one.
- **Lamis is Closa's character.** `references/wardrobe.md` in `closa-shorts-line` owns the eight looks and the modesty check; the check runs on the generated image, not the prompt: face, neck, hands and forearms only. Two consecutive films do not open in the same outfit.
- **The approved still outranks the wardrobe table.** When the look the owner approved in a delivered film disagrees with the nearest row of the table, the still wins: the character must arrive looking like the version he called «حلو جدا», or the film is a different woman. The table is a menu; the approved still is the order. On «بكام» that is the dark green satin blouse with the gathered neckline and the cream trousers, not the table's look 1.
- **No text, no letters, no watermark, no logo inside a generated frame.** Captions are burned in the edit inside y 1240–1460.
- **سر الإشراق never uses this cast.** The dawah lane keeps its own characters and its own veiling rule.
- **A real person's face is never a frame.** Reference images are the character's own approved stills only.

## 10. Delivery to the edit

```
build/frames/<film>/
  frames.json            the only source of truth for order, timing and captions
  s01_<slug>.png         … one file per frame, zero-padded, in `order`
  contact_sheet.jpg      4 columns, labelled with the frame id
  README.md              the handoff paragraph and the gate results
```

- **Size**: 1080x1920 sRGB PNG. Generate at **2160x3840** for any frame with a push-in, so the move has pixels to spend; the edit downscales.
- **Naming**: `s<NN>_<slug>.png`, slug in ASCII, matching the frame `id` and the `order` field. A file the edit has to rename is a file that arrives late.
- **The edit never re-decides**: `duration_s`, `duration_frames` (30 fps), `transition: "cut"`, `camera_move`, `caption.text` and `caption.in/out` are already in `frames.json`.
- **The handoff paragraph** names the film, the frame count, the audio file it was timed to, the wardrobe look used, and the two gate results (G-SI-1…5 and the mute read).

## 11. The 50 sources behind the rules

Every rule above carries an id (`R01`–`R50`). `SOURCES.md` beside this file lists the fifty sources, the link to each, what each one provides, and the exact rule taken from it. A rule with no source in that table is not allowed to stay in this file.
