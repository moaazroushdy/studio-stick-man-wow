---
name: viral-thumbnail-design / PROMPT
description: The one prompt to hand a producer together with any film's script. Compiles this skill into the exact words you say to the image model, plus the composite and audit rules. Read this when producing; read SKILL.md when judging.
---

# Thumbnail production prompt (v1, 2026-12-21)

This is the short, executable version of `SKILL.md`. It produces the same visual
school as the two reference covers built from it:

- سر الإشراق, q58 «كلها لغيرك» — dawah, variant A
- Closa, D2 «هبعتلك التفاصيل» — sales, variant B

If anything here contradicts `SKILL.md`, `SKILL.md` wins.

## Inputs — fill these five, nothing else

1. **SCRIPT** — the film's own lines (not the topic, not a summary).
2. **TITLE** — the published title, word for word.
3. **VARIANT** — `A` motivation / dawah (identity gap: one figure, one accent) or
   `B` sales / business (decision gap: one actor + the stakes object).
4. **ACCENT** — exactly one colour: amber `#FFB020` (dawah) or gold `#F5BE3C` (Closa).
5. **LANGUAGE** — `ar` (Noto Sans Arabic Black) or `en` (heavy condensed caps).

## Step 1 — the words, decided before any image

Write **1–4 words** (3 is the sweet spot) that:

- repeat **zero** words from the TITLE;
- open a question the film answers, and never state the punchline;
- name the stake or the anomaly as an observation — never quote scripture, and
  never present a line of the film as if it were the lesson;
- give exactly one word the accent colour; the rest stay white.

Passed: «كلها لغيرك» (A), «هبعتلك التفاصيل» (B).
Failed: any headline containing «دعاء», «مندوب», «جمل» or «مكالمة» when those
words are in the title.

## Step 2 — the image prompt (copy as-is, fill the brackets)

> Vertical 9:16 cinematic still for a YouTube thumbnail. No text of any kind.
> **[HERO]** — one person: [age, wardrobe, identity], framed [close-up / chest-up],
> positioned in the lower two-thirds of the frame, face above the 65% line.
> Pose carries the emotion: [the exact pose]. Lips closed, expression [intense /
> hopeful / caught], no open-mouth shock face, no caricature.
> **[STAKES]** — [the object, the second figure, or the empty space the story is
> about], small, out of focus, behind the hero, off to one side.
> **Light:** [cold blue-white key from the phone/screen on one side] + warm amber
> rim on the other. **Background:** deep teal to near-black `#050B0D`, one accent
> colour only, soft vignette, strong subject-to-background separation, shallow
> depth of field, cinematic film grade, crisp skin detail.
> **Composition:** generous clean dark negative space across the top third for a
> headline; nothing important in the bottom quarter or against the right edge.
> Photorealistic editorial still, ultra detailed.
> Absolutely no text, no letters, no numbers, no logo, no watermark.

Then read the result against the SCRIPT: the image must deliver what the film's
first 3–5 seconds deliver. If it promises something the film does not pay off,
regenerate — do not fix it in the text.

## Step 3 — composite the words, never let the model write them

Render on a **2160×3840** canvas (the art upscaled with Lanczos + light unsharp
mask is fine; the type must be native at this size):

- font: `fonts/NotoSansArabic-Black.ttf`, `layout_engine=RAQM`, `direction="rtl"`,
  `language="ar"` — otherwise the Arabic breaks;
- 2 lines: supporting line white, accent line bigger and in the accent colour;
  sizes 345–440 on this canvas; line gap ≈ 0.04 of the first line's height;
- stroke ≈ 2.8–3.0% of the font size in `#070D0F`, plus a soft 45° shadow at ~80%;
- headline block starts at **y ≥ 300** and ends above the hero's head; keep all
  type inside x 240–1920; cap height ≥ 320 px where the words allow it;
- a soft dark gradient over the top ~40% (`strength 150–185`) before the type, so
  white text never fights the sky.

## Banned

- AI-baked letters, any Latin/Arabic text inside the generated image.
- Two accent colours, two heroes, more than three focal groups.
- Repeating the title, or answering the question the thumbnail asks.
- Text in the bottom third or over the right edge.
- Shipping a cover the film's Frame 0 does not match.
- Quote marks or verse fragments in the headline.

## Audit before export (must pass all seven)

1. Reads at 168 px wide, still readable at 120 px.
2. Reads in grayscale (subject vs stage ≥ 3:1).
3. ≤4 words, zero title duplication, punchline withheld.
4. Safe box clean: type inside y 300–3040 and x 240–1920 of 2160×3840.
5. Pose carries the emotion; no caricature.
6. Frame 0 and the first 3–5 s deliver the promise.
7. sRGB, PNG master, JPG q93 with `subsampling=0` under 2 MB for upload.

Log the result after publish (swipe-away / % viewed, card CTR, video age) and
append the lesson — append-only, per the improvement protocol in `SKILL.md`.
