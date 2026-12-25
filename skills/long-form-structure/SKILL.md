---
name: long-form-structure
description: "How a 3:10 Arabic stickman film is built: the two-world system (photoreal lion against glowing line figures on black), the lighting that makes a figure read without an outline, the two-size gold-and-white type system, the fear-anger-hurt-provocation ladder, the door scene, the ayah close with attribution, and the pacing numbers a producer can hit. Measured 25 December 2026 from the encoded benchmark file, not from impressions. Use when building or reviewing any film longer than about 20 seconds, and use its compression table when the film is shorter."
---

# Long-form structure (the lion benchmark)

> **Every number in this file is a measurement of a 3:10 reference film, not a production target.**
> The repo's gates are what bind: the still limit, the caption dwell and the hook window are
> `gate.max_still_s`, `gate.max_caption_dwell_s` and `gate.hook_max_s` in
> `skills/gate_rules.src.json`, and their values live there, not here. A build that breaks any of
> them is refused. Take the visual devices from this file — the two worlds, the floor pool, gold
> against white, the ladder — not its pace. The owner's own read of the reference is that it is slow.
>
> **كل رقم في الملف ده قياس لفيلم مرجعي بطول ٣:١٠، ومش هدف إنتاج.** بوابات الريبو هي الملزِمة: حد
> الصورة الثابتة، ومدة الكابشن، ونافذة الهوك هي `gate.max_still_s` و`gate.max_caption_dwell_s`
> و`gate.hook_max_s` في `skills/gate_rules.src.json`، وقيمهم هناك مش هنا. أي بناء بيخالفهم
> بيترفض. خد من الملف التقاليد البصرية — العالمين، بِلعة النور، الدهبي مقابل الأبيض، السلم — مش
> الإيقاع. صاحب القناة نفسه وصف الفيلم المرجعي إنه بطيء.

## الخلاصة بالعربي

- الفيلم بيتبني على عالمين: أسد فوتوغرافي دافي على أسود، وشخصيات خط أبيض متوهجة على أسود ببِركة نور على الأرض. الأسد بيفتح ويقفل وبيفصل، والشخصيات هي اللي بتشيل الكلام.
- الشخصية بتتقري من غير تحديد لأنها خط أبيض متوهج (bloom) ورأسها دايرة بنقطة سودة، وتحت رجليها بِلعة نور دافية. اللي ورا باهت وأصغر.
- النص مقاسين بس: جملة كبيرة (٦.٩٪ من ارتفاع الكادر) وسطر صغير (٢.٨–٣.٣٪). الدهبي للجملة المحورية والمصدر والآية والخاتمة، والأبيض للتكملة.
- السلم: خوف ← غضب ← جرح ← استفزاز، كل واحدة ~٤.٦ ثانية، الجديدة بيضا والباقي بيهت، ونفس الشخصية معلّقة تحتهم.
- القفل: آية دهبية + خط فاصل + اسم السورة + اسم القارئ، ١٢ ثانية، وبعدها الأسد وجملة ختام.
- الأرقام: ٢٥ لقطة صورة، متوسط ٧.٦ ثانية، أطول ١٤، أقصر ٢.٧٥. تغيير نص كل ٤.٤ ثانية في المتوسط، وكل ٢.٣ ثانية في مقطع السلم.

## The file this is measured from

189.5 s, 540x960, 12 fps, H.264, AAC stereo. Measured 25 December 2026 on the encoded file with three passes: frame-difference segmentation on a 32x56 thumbnail (shot boundaries), bright-row banding on the 540x960 frame (text blocks and their heights), and half-second RMS on the audio track. Every number below comes from those passes; none is an impression.

**Frame rate is a property of the file, not a rule.** At 12 fps the motion is deliberately choppy. Do not copy the frame rate into a 30 fps render; copy the hold lengths.

## The two-world system

Two worlds alternate, and they never share a frame:

| | world A: the anchor | world B: the argument |
|---|---|---|
| image | photoreal lion, warm gold-brown fur | white line figures on pure black |
| light | rim light from behind-left, deep falloff to black | self-lit figures plus a warm elliptical pool on the floor |
| camera | locked, slow breathing drift | locked, figures move inside the frame |
| job | opens, punctuates, closes | carries the reasoning |

Measured: world A runs 0-12.5, 23-35.5, 146.5-167.5 and 181.5-189.5; world B runs 17.3-23, 35.5-127.5. One grey card at 12.5-15.8 is the only third world: a light grey ground with two figures, one dark and one glowing, used once as a diagram.

**Scale contrast is a device.** In the lion frames, small stick figures stand at the lion's feet. The same figures are full height in world B. That is the film's whole argument in one image: the same man, two scales.

## Making a figure read without an outline

- Body: a white stroke of even weight, roughly 6-8 px on a 960-tall frame, with a bloom/glow pass. No fill, no outline, no shading.
- Head: a circle of the same stroke with a small dark centre dot. The dot is what makes it a head rather than a ring.
- Ground: a warm elliptical light pool under the feet, wider than the figure, falling off to nothing. It anchors the figure to a floor that is never drawn.
- Depth: figures behind are smaller and at 25-35% opacity, with no glow. Three depths are enough (foreground, middle, back).
- Props are line-only: a bench is two horizontals and a leg; a doorway is a lit rectangle.

## Typography

Two sizes, measured on the 960-tall frame:

| role | cap height | position | colour |
|---|---|---|---|
| statement / ladder word | 66 px (6.9%) | upper middle, y 150-430 | white, or gold when it is the turn |
| caption / body line | 27-32 px (2.8-3.3%) | bottom fifth, y 758-844 | white |
| source / attribution | 20-24 px | directly under the caption, or under the ayah | gold or grey |
| closing line | 32-40 px, two lines | y 188-302, upper third over the lion | gold, with a thin gold rule under it |

- **Gold carries meaning, white carries continuation.** Gold is used for the pivotal clause of a two-line caption (the first line gold, the second white), for every source attribution, for the ayah, and for the closing line. Never gold for decoration.
- **One idea per frame.** The caption band holds one sentence; when the sentence needs two lines the first is gold and the second white.
- **Up to four layers** can coexist: a ghost word behind, the current word, a caption, an attribution. Nothing else.
- Font is a modern Arabic sans with full vocalisation on the ayah only. The ayah is set heavier and looser than the captions, three lines, with a thin gold rule under it.

## Structure map (189.5 s)

| time | what | length |
|---|---|---|
| 0.0-12.5 | lion, two-line statement, tiny figures at its feet | 12.5 s |
| 12.5-15.8 | grey card: two figures, absent versus present, gold clause | 3.3 s |
| 15.8-17.3 | fade to black | 1.5 s |
| 17.3-23.0 | one glowing figure alone, the thesis line | 5.7 s |
| 23.0-35.5 | lion, then lion close-up | 12.5 s |
| 35.5-98.5 | the figure sequence: sitting with others behind, reaching, alone, extended, sitting. Captions at 86.4, 91.0, 92.4, 97.8 | 63.0 s |
| 98.5-127.5 | the ladder: fear, anger, hurt, provocation | 29.0 s |
| 127.5-134.5 | the door, first pass | 7.0 s |
| 134.5-146.5 | the ayah card with attribution and reciter | 12.0 s |
| 146.5-167.5 | lion returns, two angles | 21.0 s |
| 167.5-181.5 | the door, long pass | 14.0 s |
| 181.5-189.5 | lion, a white caption first, then the caption clears and the gold closing line holds to the last frame | 8.0 s |

**No call to action exists in this film.** The last frame carries only the gold closing line, two lines at y 188-302, held to the end with no fade to black. If our lane needs a CTA it is added by us, not copied.

## The ladder (98.5-127.5)

Four words arrive on the same figure, each about 4.6 s after the last:

| word | lands at | state |
|---|---|---|
| خوف | 100.0 | bright white, hanging on a thin string above the figure |
| غضب | 104.2 | new word bright, fear fades to grey |
| جرح | 108.8 | new word bright, the two above fade further |
| استفزاز | 113.5 | new word bright, three grey words stacked above |

The words stack downward, each older word dropping in opacity and size, all hanging on thin vertical strings from the same figure. The figure never changes and never reacts. A caption under the stack names the mechanism ("كلما سميت الشيء باسمه، عاد إلى حجمه"). The stack then holds from 113.5 to 127.5 with only the caption changing.

This is the film's best device and it is cheap: one figure, four words, four captions, no new art.

## The door (127.5-134.5 and 167.5-181.5)

A warm lit rectangle in black: a doorway seen from a dark room, a street lamp inside it, light spilling onto the floor in the foreground, one figure walking through. It is the same rectangle the film opened with (the lion as the lit thing, the figures as the dark). It appears twice: seven seconds as a statement, fourteen seconds as the close, and the second pass is twice as long because the caption there is the argument.

## Audio

- A continuous bed at -17 to -23 dB with about 22 onsets a minute: sparse, percussive, no melody carrying the argument.
- **Full silence from 69.5 to 99.0 (29.5 s).** The film drops to digital silence through the last third of the figure sequence and comes back as the ladder starts. That is the strongest audio decision in the file.
- Short gaps of 0.5-2.5 s elsewhere mark phrase ends.
- The recitation sits over the ayah card (134.5-146.5); the audio there is not separable from the bed by measurement, and no transcription was made.

## Pacing numbers

| measure | value |
|---|---|
| image shots | 25 |
| mean shot length | 7.6 s |
| median shot length | 7.0 s |
| longest hold | 14.0 s (the second door) |
| shortest shot | 2.75 s (lion close-up); the 1.5 s fade is not a shot |
| text changes | ~43 across the film |
| text change rate, whole film | one every 4.4 s |
| text change rate, ladder section | one every 2.3 s |
| image change rate | one every 7.6 s |

**The rule the numbers express:** the image changes about half as often as the words do. A shot holds while two or three captions pass under it. Text changes on the beat, image changes on the argument.

## Compressing to our length

Our Closa films run 20-40 s. The structure compresses by keeping the devices and cutting the repetitions:

| benchmark | at 3:10 | at 30-40 s |
|---|---|---|
| lion / anchor world | 4 passes, 55 s total | open and close only, 3-4 s each |
| figure sequence | 63 s, five poses | one pose, 6-8 s |
| ladder | 4 words at 4.6 s each | 3 words at 2.0 s each |
| door | two passes, 21 s | one pass, 4-5 s, used as the turn |
| ayah card | 12 s | only in a dawah film; the Closa lane closes on the sales line |
| silence drop | 29.5 s | 1.5-2 s before the turn |
| closing line | gold, 8 s | gold, last 3-4 s |

**One line:** because our format is a tenth of this length, we keep the two-world cut, the floor pool, the gold-versus-white type and the ladder, and we spend them once each instead of four times.

**Our own pace, next to the reference's:** a shot averages 2-3 s and the caption changes every 1.5-2.5 s. The reference moves at roughly half that rate, which is why its hold lengths are copied nowhere.

## What this skill does not claim

- No retention or reach data exists for this film in our hands, so nothing here is claimed to perform.
- The audio was not transcribed; only levels, silence and onset rate were measured.
- The lion footage, the recitation and the exact lines are the film's own and are not to be copied. This skill carries structure and craft only.
