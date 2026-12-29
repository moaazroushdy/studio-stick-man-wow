# Amendments after 12 December - restored 23 Dec 2026, read before using the bible below

The working box was rebuilt at 06:38 on 23 Dec and the bible this layer was using (31,486 bytes, md5 `48983296fceb82b1acfdedd479471305`, later 33,130 bytes, md5 `d754da824ad14b8b7badec0c06c3e020`) was lost. The text below it is the 12 Dec reconstruction, which predates four amendments. They are recorded here so nobody works from the older rules. Each says how well I hold its wording.

**A1. One safe-area floor, 18 Dec 2026 - the 12 Dec text below is out of date on this.** The two floors in section 5 (1248 for بصائر, 1520 for Closa) are replaced by ONE floor for both channels: **1520 of 1920 = 0.79**, because the interface that covers the bottom of the frame does not know which channel it is covering. بصائر's 1248 is retired. Not retroactive: the three بصائر films published on 17 Dec are not re-judged and not re-uploaded. Where the text below says 1248, read 1520. *Held as a rule with its date and reason; the exact sentence of the amendment is lost.*

**A2. Format profiles, 21 Dec 2026 (was section 12b).** `format-character-v1` is the official profile for character films, written row by row. It turns off no row that measures the film itself; it says which rows are not applicable to that format and why. The profile file itself (8,323 bytes, md5 `682d10784024ee12282e252addffe79eb0dce2ebe6c2d90ab801bebaee63e2ee`) is lost with the rest, so the row-by-row text is not in my hands. *Held as a summary only.*

**A3. The D1/D2 near-limit numbers, 21 Dec 2026 (was section 12c).** Two real character films passed the publisher's gate on 21 Dec with these clearances, which is what the near-limit table records:

| row | D1 | D2 | limit |
|---|---|---|---|
| arabic_block_bottom | 1434 | 1438 | 1439 |
| safe_area_ink | 1448 | 1492 | 1520 |
| frame_margin_geometry | 99 | 34 | 24 |
| closing_line clearance | 0.316 s | 0.055 s | inside the last 3 s |
| loudness | -14.0 | -14.0 | -14.0 |
| true_peak | -2.1 | -2.1 | -2.1 |

Three rules came with them: a declared feature must exist in the encode at its declared geometry, and a gap inside it is a fail, not a shortfall; a ratio measured from the top of the frame runs the other way, so a larger fraction is LOWER; and a number whose source cannot be named does not enter this file. *Held with the numbers and the rules; the prose around them is lost.*

**A4. Motion is not retention, 22 Dec 2026 (was section 12d) - full text follows.**

A dimension measured on frame differences - visual change, visual resets, sustain, dead zones, peak timing, "motion avg" - is a proxy. It is not a prediction of retention, and it is not evidence that a film will hold anyone.

The case that made this a rule: film v6e carried a wrong flash in its first 0.3 s. It scored 61.6. The same film without the flash scored 55.0. The analyzer paid 6.6 points for the flash. On the same day, two static-frame films on one account retained 41.0% and 19.2%: motion did not separate them. The first frame's camera look and a speakable first caption did.

1. A proxy row is labelled on its face, wherever its number appears: "frame differences, not a retention measurement".
2. No proxy row carries points in the score, and no proxy row turns a verdict.
3. A clean film is never rejected on a proxy. If the score sits under 60 while the dimensions that measure the film itself earn 60 or more, the verdict is a fix list with a note, not a rejection.
4. A number that changes with its own definition is not a number. Fix the definition before the number reaches a report.

Two faults named outright: a stray insert at the head (the first frame being the film's own last frame is a montage fault, found by comparing frame 0 with the tail); and a flash that lifts a score (a flash in the first three seconds is never a hook - if a number rises when the fault is added, the number is measuring the fault).

**A5. The cues file, 29 Dec 2026 - one shape, and the gate fails by name on any other.**

The producer reissued the cues for n18, n19 and n20 at 10:08 with `kind` and `drawn` on every `strings` entry. The shape is now fixed, in the gate's docstring under CUES CONTRACT and enforced by one row, `cues_schema`. Any other shape is a named fail, not a best guess.

- **Top level:** `id`, `title`, `file`, `duration` (seconds, number), `resolution`, `fps`, `pix_fmt`, `color_range`, `loudness_lufs`, `closing_line{text, t0}`, `ayah{ref, text, window[2]}`, `action{window[2]}`, `cues[]`, `strings[]`.
- **`cues[i]`** = `{n, start, end, text, wps}`: the **spoken** line and when it is heard. This is the narration timeline. For a caption cue it is also the caption's words; the last cue is the **spoken** closing, which is not the drawn closing line.
- **`strings[j]`** = `{kind, text, drawn, window[start, end], n}`: every piece of text the film **draws**. `kind` is `caption | closing | hook | ayah | narration`. `drawn: true` means it appears on screen and it must declare a window (the hook may omit it). `drawn: false` means spoken and never drawn; only `narration` carries it, and it is never counted as drawn text, never glyph-checked, never a number on screen. `caption` and `closing` carry `n`, matching `cues[n]` and its window.
- **`closing_line{text, t0}`**: the drawn closing words and the second they appear. `t0` must sit inside the last 3.0 s and the line must share a content word with the title.
- A cue whose words are drawn has exactly one `strings` entry with the same window. A cue whose words are only spoken has a `strings` entry with `drawn: false` and no drawn caption of its own. That is the shape, not a gap.

Two defects this closed in the gate, both misreadings and neither a measurement: `strings` items were stringified as Python objects instead of read as text (the glyph row measured the dict repr, and the numbers row pulled digits out of it), and a `drawn: false` line was counted as a drawn string.

**A6. What the accent is, 29 Dec 2026 - a definition, not an exception.**

The 15% ceiling on the accent does not move. What it is measured on is defined: **the accent is a saturated artificial or decorative colour** - a graphic, a plate, a stroke, an overlay. **Natural light is not an accent**: sun, sky, fire, reflection. The rule was written to stop decorative colour taking the frame, not to ban light in a shot.

Told apart by shape, not by colour, because a sunset and an amber plate are the same colour: a natural region is one connected amber area that spans most of the frame width or height, is anchored to a frame edge, and **blends** into what surrounds it. A drawn element ends on an edge. Measured on n20: the sunset sky is one region of 16.4% of the frame, 1080 px wide, anchored to the top edge, boundary gradient 2.39 against an interior of 1.12. A solid amber plate at the same size ends on a step and its boundary gradient runs into the tens.

`look-gate.py` prints both the amber in the frame and how much of it was excluded, so the exclusion is never silent. The brightness ceiling (`L-4`, mean luma <= 25%) is **not** touched by this: natural light still has to sit inside the channel's look.

**A7. Motion is measured against the frame's own contrast, 29 Dec 2026.**

The gate's motion row was an absolute difference (mean |diff| under 1.0 luma levels), so it moved with exposure: the same slow drift passed on one render and failed on the same film darkened 0.3 EV. It is now `mean|diff| / max(mean std of the two frames, 8.0)` under **0.04**, with the 2.0 s floor unchanged. A still frame changes at the noise level while its std is real contrast, so the ratio stays tiny however the film is lit; a moving frame's difference grows with its contrast, so the ratio is stable. The floor keeps a black frame from dividing by nothing. Calibration and three controls are in the gate's constant block under VERSION.

The gate also gates the **share** of the film that is near-identical, at **10%** (parent, 29 Dec 10:56). A fixed film measures about 1% - n19 after its fix read 1.1% - so 10% of a 45 s film is a deliberate hold and more. The ceiling is a share of the whole film, not a second floor on the longest run.

What this exposed, and the producer needs it: **the ayah card is where films go still.** All four versions measured hold the card with a drift of 0.016-0.042 of the card's own contrast - n18 for 6.0 s, n20 for 15.0 s. Those are the same fault as n19's 4 s frozen shot, and the fix is the same: real movement or a cut inside the card's window. A card that sits still while the narration runs over it is a hold, and the spec's L-9 caps a hold at 3 s.

**A8. The ayah text never moves, 29 Dec 2026.**

When a held card is fixed, the motion goes in the **background**: a slow zoom, a pan, or a cut between two versions. The Quranic text itself does not move, does not scale and is not cropped - it stays complete in frame at every moment (parent, 29 Dec 10:51). A card whose text drifts or breathes is worse than a card that holds.

`ayah-static.py` measures that: inside the declared ayah window it takes the box the text's bright ink occupies and checks in every sampled frame that the ink is still there, in the same place, at the same size. Exit 1 when the centroid drifts more than 2 px, the box changes size by more than 2 px, or the ink count moves more than 5%. On n20 it reads 0.57 px drift, 1 px size change, 2.6% ink change - the text holds while the background does not. A control with the card panned 30 px reads 11.2 px drift and fails.

---

# Studio bible - restored copy, 12 Dec 2026 lineage

# Studio bible

Moaz's video studio: two YouTube channels, one crew, one standard.
Every role reads this before it touches a video. If something is not written here, it is not a rule.
The director (the review agent) is the only one who says OK or sends work back. Nothing goes out without that OK.

**Version: reconstructed 12 Dec 2026, 14:20 Cairo. This is NOT the 11 Dec 06:35 original.** Content and version line change together - see rule 21, added today for exactly this reason. Rebuilt from three sources after the sandbox was wiped a second time, on 12 Dec: (1) `studio-bible-2026-12-11.md`, 37,616 bytes, whose own version line reads "8 Dec 2026, 18:35 Cairo" but whose body already carries the 11 December amendments in section 11 and the amended section 5, so its label and its content disagree and the content is what was kept; (2) `bible-v2-section5`, 11 Dec, which on a line-by-line diff is identical to the section 5 already in that file apart from a two-line amendment pointer, so nothing was replaced; (3) `bible-clauses`, 11 Dec, whose five clauses were in no bible file at all and are pasted in verbatim as section 12.
**What this file does not contain, named so nobody thinks it was withdrawn:** the AI declaration standing, the feed-cache rule and the status-staleness rule. All three were in the 11 Dec rebuild and their text did not survive the wipe. The rasm paragraph under rule 6 is restored from that copy's own words and is marked as such.
**12 Dec 14:05, the two rulings:** duration and audio are settled in 12.2, 12.4 and 12.6, and rule 21 was added.
**12 Dec 14:20:** the gate of record is named in 12.7, because the newer gate cannot be run by anyone.
If the version line on your copy is not this one, your copy is stale: stop, ask the director for the current file, and build nothing from what you have. A stale copy is how a fixed error comes back as a new file.

---

## 1. Hard rules

These are not preferences. One failure means the work does not ship.

1. **Never any of his private projects, anywhere.** No BTC or HiGHS trading signals, no Middle East pharma supplements page, no HIVEN honey brief, no client work, no personal finances, no family names. Not in a title, description, comment, caption, voiceover, filename or set dressing. These channels are public.
2. **Basair has no music.** No bed, no nasheed, no sting, no Muse soundtrack. Voice and natural sound only. A muted clip is fine; a music bed is not.
3. **Basair: every woman on screen wears proper hijab.** Whole cast, every frame, no exception, no "artistic" variant.
4. **Only the locked cast appears.** No new faces, no stock people, no hands or silhouettes that read as a fourth character. If a shot needs someone who is not in the cast, change the shot.
5. **Never depict a prophet, a companion, or any sacred figure.** No exceptions, no partial, no shadow, no back of the head.
6. **Every ayah is verified word for word** against a Qur'an source before the script is approved, and the card carries the surah and ayah number. A verse is never bent to carry a meaning it does not carry.
   [restored 12 Dec from the 11 Dec copy] The letters are verified too, not only the words. **The card's Arabic is the quran-uthmani text character for character**, and the render is checked for the superscript alif before the card is accepted. A font that drops the superscript and substitutes a full alif has changed the rasm, and the fix is the font, never the text and never the acceptance. The check reads the rendered frame, never a text string, and it is a measurement rather than an eye. On 8 Dec a superscript alif on «الإنسان» was read as a full alif at 3x zoom and two correct cards were held for a day. What settled it was width: both cards land within 2 px of an Uthmani render of the same verse and 15 to 16 px short of the same verse rendered with a full alif substituted in. A full alif adds width and joins the baseline; a superscript floats above it, shorter, with a gap under it. And a check that only looks where a word appears is not a comparison: of those four cards only two verses contained «الإنسان» at all, so that check would have cleared the other two whatever they said.
7. **Never invent a fact, a statistic, a case study or a client.** A made-up example is labelled "مثال توضيحي، مش حالة حقيقية". A number carries its source or it goes. Two clauses that came out of the 8 Dec gate: a technique presented as someone's carries the name, while a behaviour you are telling the viewer to do does not, as long as the source line credits it. And a research volume belongs to the study that produced it: Dixon's 2.5 million calls is the JOLT work, and it is not the source of the Challenger 40 to 60 per cent.
8. **His personal channel is never touched.** Only the two channels below, only on the account named for each.
9. **One upload attempt per file.** A failure stops and reports. No retry, no re-encode, no second session, no second file.
10. **Nothing publishes without the director's OK.** The director never publishes; the upload role never publishes without the OK.
11. **The ayah is the turn, not the recap.** What comes after it must change what the viewer just heard, not restate the setup. The test is one line: a sentence after the ayah that could be deleted without losing anything is the wrong sentence, so cut it and let the action line come sooner.
12. **A verse may be quoted in part, but only cleanly.** A partial quote is allowed when the quoted words end at a complete unit of meaning that stands on its own, the card marks the omission with an ellipsis and still names the surah and the ayah, and the script never presents the part as the whole verse. Trimming a verse so it says something it does not say is not allowed. When a complete verse carries the point, use the complete verse.
13. **No two videos in a row open on the same move.** The «مش X، Y» reframe (a negation, then the correction) appears at most once per batch, and two consecutive hooks never share their opening word. Written after the 8 Dec batch, where all three Basair hooks used that one move («مش دايماً الطريق هو المعوّج»، «وقتك مش ناقص، ناقصك لغو»، «والوفاء مش مزاج») and two of them opened on «بتقول» as well. Three days of that and the viewer thinks he has seen the video before, and he is right.
14. **Each persona enters the same idea from a different door.** The idea is the channel's; the entry point belongs to the person. One enters from something that happened to him, one from a question she is asked, one from a thing he does every day without noticing. A persona is never a format: a fixed shape (he narrates, she asks, he lists) turns into a tic by the fourth video.
15. **The ayah turns near the middle.** The ayah lands at the middle of the video, plus or minus two caption chunks, so the channel has an audible rhythm. The turn is counted where the ayah is read, not where it is quoted: the citation plus the line that draws its meaning is one beat. On 8 Dec the three Basair videos quoted at chunk 6 of 12, 9 of 14 and 5 of 15, three different shapes of the same beat and no rhythm. q36 quotes at 5 but reads the ayah at 8 of 15, which is the middle, because «مش وعد للعميل، وعد لربنا قبله» is the line that turns it. A citation with no reading after it is not a turn, which is why the count follows the reading.
16. **Vary the size of the ask.** Some action lines fit in ten seconds; some take the evening. «نفّذ وعد واحد متأخر النهاردة» and «اقفلي باب واحد من اللغو النهاردة» are both one small thing, and a channel that only ever asks for one small thing teaches that everything is small.
17. **Sometimes the viewer is wrong about something he is proud of.** Not every video is a correction of a mistake he is making. On 8 Dec all six were corrections, which tires the viewer by the second week and caps the writing, because the only move left is the reveal.
18. **Closa widens past "what to say in the meeting".** Not every video is about the sentence said in the meeting. On 8 Dec four of four were (the first four seconds, letting the client say the gain, the loss in your first line, and what to do after «خليني أفكر»). Unused and on the site, checked line by line on 8 Dec: implication questions (Rackham, quoted on the site: amateurs ask about facts, professionals ask about consequences and their financial effect), the 1-to-10 certainty scale (the site: 1 is seeing the offer as bad, 10 is settled certainty, and it is both logical and emotional), two silences with two numbers, and the number depends on who spoke last. After you speak, four seconds, and it covers a diagnostic question as well as a mirror: the site's Voss unit says «درّب «صمت الـ 4 ثوانٍ» بعد سؤالك التشخيصي التالي دون مقاطعة», English "Hold Full 4-Second Silence After Your Next Mirror or Diagnostic Question", and its drill says «بعد أن يسكت العميل كرر آخر كلمتين بنبرة هادئة، وشغّل الصمت في ذهنك 4 ثوانٍ كاملة ودعه يكمل القصة الحقيقية». After he speaks, three: the listening hook says «بعد أن يجيب العميل على سؤالك، اصمت 3 ثوانٍ كاملة مع «أفهمك تماماً / نعم»», and after you say the price, «صمت 3 ثوانٍ كاملة بعد الرقم». One place on the site says three after a question, the Amr companion in the listening unit; the Voss line names the diagnostic question explicitly and is the one a script cites when it asks and then holds four, the mirror (Voss: repeat the last two or three words in an inquiring tone and he keeps going), the two ways a deal dies (Dixon and McKenna: 40 to 60 per cent die with no decision at all), and documented numbers in a pitch. A number that is not on the site does not go into a script, and "on the site" means in the page's script, not in its rendered text: the rendered page drops the drill and synthesis blocks, which is where half the sourced lines live. The 80 per cent figure is on the site, in the implication-questions drill: «80% من الهدر المالي يحدث في بطء التطبيق», 80 per cent of the budget bleed sitting in slow implementation. It is the site's sample discovery line, not a research finding, so it goes into a script only in that shape, tied to implementation drag and said as the seller's own observation, never as a general waste statistic. An earlier version of this rule said the figure was not on the site at all, and that was wrong.
19. **At least one video per batch speaks to a woman who runs something.** Every Closa video so far speaks to a man: c01, c02, c05 in the seller's voice and c06 in the motivator's. A channel that never speaks to her is missing half its audience. The address sits on substance, not on a pronoun: in c11 the substance is a branch standing still and costing money every month, which is an owner's problem, so the video is for owners and the address happens to be hers. Swap the endings and it still works; it just stops being the one that speaks to her.
20. **The woman-addressed video rotates its persona.** Which persona carries it changes from batch to batch, seller, motivator or presenter, and never the same one twice running. If it always lands on the seller, "speaks to her" becomes a slot in the format and the viewer learns to skip it from the first frame. Rules 18, 19 and 20 are per-batch: they are checked when the batch is picked, not when the script is written.

Rules 13 to 17 are writing rules and hold for every batch. Rules 18 and 19 are per-batch and are checked when the batch is picked, not when the script is written.

21. **A file whose content is newer than its version line is a stale file.** Content and version line change together or the change did not happen. Written on 12 December after this bible broke its own rule: the 11 December amendments were written into a file whose version line still read "8 Dec 2026, 18:35 Cairo", so when the sandbox was wiped there was no way to tell the current file from the old one and the 11 December work became unrecoverable. The same rule holds for a premise, a record, a cue sheet and a gate: a label that lags its content is how a fixed error comes back as a new file, and how a live rule disappears.

---

## 2. The two channels

### سر الإشراق (Basair): da'wa
- Channel ID `UC1qz0Ja1Vev3maxaHsDOQOA`, account `secretofbrightness@gmail.com`.
- What it is for: turning Moaz's own site into daily da'wa shorts. One idea from the Qur'an per video, in the register of a calm friend, not a lecture.
- Source of every idea and every claim: **https://gadedhayatak.ai.studio**. The researcher reads the article, not the topic title.
- Slots, Cairo: 12:15, 17:00, 21:00. One video per slot, nothing twice.
- Language: Egyptian Arabic spoken, fusha only for the ayah itself.
- Title: Arabic only, 40 characters or less.
- Description: two lines, then `#بصائر #تدبر`.
- First comment: from the channel immediately after publish, from the rotation, always with the site address `gadedhayatak.ai.studio`.

### Closa: marketing and selling
- Channel ID `UCyzLZqOcqgUybgZBhXvBaSg`, account `moaazgs73@gmail.com`.
- What it is for: short, practical marketing and sales lessons for small business owners, from the material on his own site. Goal he set: build it into a channel that earns.
- Source: **https://moaazeng.github.io/market_deploma/** (the market diploma). General marketing and sales only.
- Slots, Cairo: 16:00, 20:00, 22:00.
- Language: Egyptian Arabic spoken; titles bilingual `Arabic | English #Shorts`.
- Description: one Arabic line, one English line, then the fixed line `Closa: marketing and selling tips. تسويق وبيع.` and `#تسويق #بيع #Marketing`.
- Any invented example is labelled illustrative, as the published ones already are.

---

## 3. The cast (locked)

### Basair, three characters
1. **The elder.** Older man, weathered face, simple clothing, quiet authority. He carries the hard truths.
2. **The woman.** Egyptian woman in proper hijab, composed, warm, never styled like an advertisement.
3. **The successful man.** Man in his late thirties, put together, the one who had the thing and lost it, or has it and still worries.

Same three faces across every video. The library holds them: master image plus the pose and mood clips, generated once and reused. A face is never regenerated "close enough".

### Closa, three characters
1. **The classic presenter.** Egyptian man about 35, charcoal blazer over an open white shirt, composed and credible.
2. **The seller.** Young woman, anime-tinged look, visibly excellent at marketing. Sharp and warm, never pushy. People should want to listen to her and buy from her.
3. **The motivator.** Fit, gym-built professional in the Alex Hormozi register. High energy, direct, makes you want to move.

No fourth character. No mixing a Basair face into a Closa video or the reverse.

### Look and wardrobe
- Basair: modest, warm, natural light, real places (street, courtyard, ridge, valley). No logos, no luxury branding, no studio gloss. Wardrobe plain and modest; the woman's hijab is part of every outfit.
- Closa: clean, modern, one strong key light, uncluttered background. Business-casual, consistent per character across every video.
- Framing, both channels: 9:16 vertical, medium shot, eye level, locked camera. The same framing for a character in every clip, so cuts match. Variety comes from the action and from cropping in the edit, never from moving the camera between generations. The crop number is not the framing: the neutral poses are cut at 1.00 and the action poses at 1.12 to 1.24 to keep hands clear of the rule, so the gate checks the face box in the rendered frame, never the crop figure. Two personas at different scales read as two different cameras.
- Muse clips are 10 seconds and loop cleanly (first frame equals last frame). A clip that does not loop is a wasted generation.
- Shot grammar: a gesture illustrates the words spoken at that moment. A count gesture lives on the number, never on the list the number introduces, because three fingers over a line that names qualities reads as a miscount and a viewer notices a wrong gesture faster than a missing one.
- Basair uses Muse for pictures only. Strip or replace its audio with the voiced track. No music ever.

---

## 4. The shape of a video

Four beats, in this order, nothing extra:

1. **Hook, first second.** One line on screen, spoken, 40 characters or less, one anchor in frame. It has to open a question the viewer needs closed. No logo, no greeting, no "in this video".
2. **One idea.** A single sentence the whole video is about. If the script has two ideas, it is two videos.
3. **The proof.** Basair: one ayah, verified, on a clean card with its source line, read slowly. The ayah is where the video turns (rule 11): everything before it sets up the feeling, everything after it acts on it. Closa: one concrete example, number or before-and-after, sourced or labelled illustrative.
4. **The action line, over the whole window of the last spoken line.** A named action the viewer can do now: اكتب، قول، سمّي، سيب، جرب. It fits this video and changes between videos. The line is drawn for the full window of the last spoken line, not for a fixed two seconds, and it never appears before the voice does. While it is up it is the only thing on screen: no brand mark with it, no second caption, no card. The mark goes earlier in the video or not at all. The file still lands inside the channel's duration.

Length, per channel (section 5): بصائر 25 to 40 seconds, كلوزا 11 to 18. Shorter is better than padded.

---

## 5. File spec and layout

**Amended 11 December 2026.** Closa now carries two formats with two duration bands, and the no-music rule is Basair's alone. Section 11 governs where it conflicts with this section. Read 11.1 before applying the 11 to 18 second band to anything.

Every number in this file carries its channel. A number that holds on both says both. A number that belongs to one channel names it. **Any clearance number standing on its own, with no channel beside it, is بصائر's**, and a كلوزا station that finds one raises it instead of applying it, because the two floors are 272 pixels apart and applying the wrong one is how a Closa frame gets built to a Basair number.

### Both channels: delivery

1080x1920, 30fps, h264 High profile, yuv420p tv-range, CFR, faststart, under 15 MB, audio at -16 LUFS plus or minus one, mono fine. These come from the upload route, not from a channel: they are what the uploader accepts and what keeps the feed even. Deliver 1080x1920 from the 720-class source, upscaled, cover-fit. The 720 note is about what Flow and Muse generate, not about what ships.

### Per channel: the numbers that are not shared

| | بصائر | كلوزا |
|---|---|---|
| Duration | 25 to 40 seconds | 11 to 18 seconds |
| Clearance floor, no text below it | y=1248 | y=1520 |
| Pre-publish score | 78 or above | not set yet, see below |
| Ayah card checked at zoom for harakat | yes | no ayah card |

The mechanical check reads the channel for duration the same way it reads it for the clearance line, and prints the channel and the line it applied on every file.

بصائر only: no caption and nothing bright below y=1248, and every ayah card is checked at zoom for harakat before the file is accepted.

كلوزا only: no text below y=1520, with the end card as the single named exemption (see the Closa exception). Closa delivery, measured on a real Closa encode rather than assumed: 1080x1920, 30/1 CFR, h264 High, yuv420p tv-range, bt709, faststart present, -16 LUFS, true peak -1.4 dBTP, every mechanical check true. The reference encode was a test built from stills at 4034 kbps and 5.99 MB for 12 seconds, which predicted about 9 MB at 18 seconds. The first real file, c04 on 8 Dec, measured 7196 kbps and 13.9 MB at 15.83 seconds, so on real footage the same settings reach about 16.2 MB at 18 seconds and break the 15 MB ceiling. Real footage costs roughly twice the bits of the stills test. The Closa path needs a maxrate or a higher CRF before any Closa video runs past about 16 seconds, and the ceiling is a length limit as much as a size limit. At the c04 rate (14,573,325 bytes over 15.8333 seconds, 7363 kbps including audio) 15 MB arrives at 17.09 seconds. The studio's MB is the MiB the station reports, since it calls 14,573,325 bytes 13.9 MB, so a file that reads 15.0 is already at the wall. The longest Closa script in reserve is 17.1 seconds and misses by less than a tenth of a per cent, so a maxrate that trims one or two per cent carries the whole batch without shortening a single script. What that trim costs on the picture is a measurement, not an opinion: it is settled on the densest frame of the first file built with it, against the same frame of the file built without it. A published Short cannot supply these numbers, because what YouTube serves back is re-encoded; they come from the station's own encode.

The pre-publish score must be 78 or above on the final encoded file, and the gate is never lowered for a deadline. The 78 was calibrated on بصائر files, so it is a بصائر gate until the scorer has been run on one finished كلوزا file. Closa ships one video a day.

### Layout, exact numbers

One look for both channels and both stations. These numbers are the channel. They were checked against a rendered mock at 1080x1920, not chosen on paper.

- Canvas 1080x1920. Footage full bleed, y=0 to y=1920, cover-fit, no letterbox, no band, no black bar. The band is gone: at 57% of the height it left only about 150px of usable space above the safe line, which fits one caption line and nothing else, so captions straddled its edge and the ayah card could never live in it.
- بصائر scrim: linear gradient, 0% black at y=620 rising to 65% black at y=1248, held at 65% from y=1248 to y=1920. It carries legibility and keeps the covered zone dark, with no edge for text to land on. كلوزا has no scrim; it has the panel below.
- Text zone for Basair: y=780 to y=1240. No text outside it, ever. Closa has its own layout, below.
- بصائر captions: 56px bold, white, 2px dark stroke, centred, maximum two lines, maximum 34 characters per line. Line 1 ink bottom y=1010, line 2 ink bottom y=1090. A line that will not fit at 56px is split, never shrunk.
- بصائر hook: the line 1 slot, ink bottom y=1010, one line, up to 40 characters, auto-fit between 56px and 48px so it stays inside x=40 to x=1040.
- بصائر action line: one line, up to 40 characters, 64px bold auto-fit down to 52px, anchored on its baseline. The position is the baseline and it belongs to the builder, one code path for every file. Neither ink extreme is a position: measured on four encoded files on 8 Dec, ink tops ran 1117 to 1145 and ink bottoms 1197 to 1217, because a shadda or a hamza lifts the top and a shallow or deep tail moves the bottom, on the same baseline. What binds is two bounds: the ink bottom at or above y=1224, which leaves 24px clear of the 1248 floor, and the ink top no higher than y=1100, so a mark may rise but the line may not drift up. The line holds to the file's last frame and never drops early to leave a bare tail. Nothing else on screen with it. The writer writes it at 40 characters or less in the script, because it is also the last spoken line; it is never shortened at the edit. كلوزا carries its action line inside the panel, under the Closa exception.
- Ayah card: box x=80 to x=1000, y=780 to y=1170, 24px radius, black at 72%. Measured on four encoded cards on 8 Dec: the box top lands at y=781, the verse block is centred in the box at a line pitch of 85px, one line of verse inks from 912 to 991, three lines ink from 830 to 1077, and the source line in gold inks 1102 to 1143. Three lines is the maximum, and the measured three-line card leaves 43px at the top and 27px at the bottom, so a fourth line breaks the box and is refused rather than shrunk. The numbers that stood here before, a 58px face on a 58px pitch from a baseline at 900, were never rendered and do not describe the card that exists.
- بصائر mark: never in the action line's window and never after it. If it appears at all, one line, 44px, gold, baseline y=860, and nothing else on screen with it. كلوزا's mark is the wordmark on the end card, below.
- Nothing above y=120 on either channel. بصائر: nothing below y=1248 except the scrim, and any caption or action-line pixel below y=1248 fails the gate. كلوزا: nothing below y=1520 except the end card, see the exception below.

Captions are cut to the voice, not to sentences: chunks of 34 characters or less, one on screen at a time, replaced as he speaks. The two-line slot is for a chunk that wraps, never for two sentences stacked. The writer is not constrained by this, the editor is.

### Closa exception: text on the panel, not on the photo

Closa does not use the y=1248 line. The live Closa Shorts were measured on the channel, 22 frames across 11 videos: the navy panel fades in from y=950, the gold rule sits at y=1215, the Arabic block is top-anchored at y=1284, and the English sits 40px under it at 42px. That text is readable because it sits on the channel's own opaque panel, not on a photograph, which is the whole reason the clearance rule does not apply to it.

What the panel carries: the spoken line, re-set per chunk, not a held caption. The Arabic is one line in 12 of the 22 published frames and two lines in the other 10, always top-anchored at 1284 to 1301. The English is a condensation of that line, not a translation, and there is no second smaller caption anywhere on the channel.

The hard bound, and it is tighter than the channel's own practice: the Arabic block's ink must end at y=1439 or above, because the English sits 40px under it and a 42px English line then lands above the 1520 floor. The channel itself runs its English down to 1669. We do not follow it: our floor is the better number and it holds. A chunk that cannot end at 1439 gets shorter, never smaller.

The exception carries one hard condition: no text in a Closa frame goes below y=1520. If a caption ever needs a third line, the panel moves up. It never grows down.

The floor governs text and anything a viewer reads. It does not govern the panel's own geometry, which is one gold rule and nothing else. That rule sits at y=1215 to y=1221, 7px thick, x=90 to x=990, 901px wide, colour 207,175,65, centred on x=540 with 90px margins, and it is identical in all 22 frames measured across the 11 published Shorts. There is no second rule anywhere on the channel: every gold run below y=1550 on those frames is text, not furniture. A bottom rule at 1773 appeared in an earlier version of this file from a misread thumbnail, and it does not exist.

One published frame shows why the floor exists rather than why it should move: the Short at DliApMvKugA carries a two-line Arabic headline and a two-line English, and its English bottom lands at 1626. Our build does not copy that frame. A four-line text block is the thing the floor prevents.

Everything below y=1520 other than that one rule and the end card is forbidden. Furniture is not a word that opens space: a second rule, a divider, a badge, a progress bar, a caption box or a decorative frame is a new element and fails the gate.

The end card is the other thing below the floor: a brand mark, alone on screen, on the last frame, with nothing to read there, and all three published Closa videos do it. The wordmark measures 1813 to 1838, 36px, centred at x=540. It is the only thing below the rule at 1215 besides that rule itself, and the only thing that ever will be. Nothing here can be read as a general licence to put anything else below 1520.

The mark fades in and never cuts on. It may overlap the last caption, because it sits 365px below the lowest text and there is nothing for it to collide with, but it has to arrive rather than appear. On 8 Dec both c02 and c04 put it on at full opacity in a single frame, 0.9 seconds before the text cleared, with nothing in the band on the frame before it, which reads as a pop under a live line. The fade runs from the mark's first frame to the frame the caption clears, so the mark is at full strength on the last frame. Waiting for the caption to clear instead is not the fix: the caption clears at 15.567 of 15.833, which would leave the mark 8 frames, and a 0.267-second flash is worse than a 0.9-second rise.

At 64px on this panel width a line holds about 26 characters, so the Arabic is written to 26 or fewer per line, and a chunk that needs a third line is shortened rather than shrunk.

Numerals: the Arabic line carries Arabic-Indic digits (٤, ٩٩٪, ١٠) because that is how the scripts are written, and the English line carries Latin digits. One convention for the whole channel, and the face has to prove it draws the Arabic-Indic figures before a build, because a missing glyph is worse than the inconsistency. If Moaz would rather the channel used Latin digits inside Arabic text, that is a change to every script at once, never a per-video choice.

Duration: كلوزا runs 11 to 18 seconds, not بصائر's 25 to 40. Closa ships one video a day.

Basair keeps y=1248 unchanged and for a real reason: Basair's text sits over a photograph and needs the clearance. Do not read the Basair numbers on this page and apply them to Closa, and do not read this exception and relax Basair.

### How a number gets trusted

- A layout number is only trusted after it is rendered at the shipping canvas, 1080x1920. A crop, a strip or a scaled preview cannot validate it.
- A layout mock shows a compliant example or it does not count as proof. If the mock shows three text lines where the spec allows two, the mock is wrong, not the spec, and nothing is built from it until it is re-rendered.
- Every y value in this file names whether it is a baseline, a top or an ink bottom. A station reads the word literally, so a baseline called a bottom lands 26px out.
- Every number in this file carries where it was measured: which frame, which file, how many samples. A number whose source cannot be named is a guess, and a guess does not enter this file even when it comes from the director or from Moaz. The 1773 bottom rule was written here from a misread 16:9 thumbnail; 22 frames across 11 videos then showed there is no second rule on the channel at all.
- A claim is checked where it lives, and the citation names the sentence. The site is split across two places that do not carry the same text: some lines are in the rendered page and some only in the page's JavaScript bundle. On 8 Dec the rendered page carried the four-second silence and dropped the 30 per cent and the three-second silence entirely. So the check is not "read the bundle instead of the page", it is: find the sentence in whichever of the two carries it, and quote it with its unit and its original wording beside it. A claim whose sentence cannot be produced does not go into a script, and a gate that cannot produce it has not checked anything.
- A number that has never been rendered is a guess with a decimal point. The action line stood at "ink bottom y=1180" for a day and had never appeared in a render, because the reference mock carries captions only; the first three encoded files put that line at 1210 to 1217 and the number was simply wrong. The station that draws the line is the one that supplies its number.
- A measurement of a block covers the block's full range, not its first line. The gold rule read 900 wide off three frames and 901 across 22; the English was recorded at 1507 from a one-line block while the channel's real range runs to 1669, because 10 of 22 frames set the Arabic on two lines and pushed the English down. A sample too small to show the variation is not a measurement of the thing. Before a number goes in this file, ask what the block does at its longest.

---

## 6. Arabic register

- Egyptian Arabic, spoken register, the way he actually talks. Short lines. One thought per caption.
- No stiff MSA narration, no Gulf or Levantine idiom, no translated-sounding phrasing. Read it out loud; if it does not sound like a person talking, rewrite it.
- Fusha appears only in the ayah itself and in a hadith quote with its source.
- Captions match the spoken audio word for word. No paraphrase on screen.
- On Basair a religious error is the most expensive mistake the studio can make. When in doubt, cut the claim, not the citation.

---

## 7. Titles, descriptions, comments

- Title: 40 characters or less, one promise, and the video pays it off. No clickbait the video does not deliver.
- Description: as set per channel above, word for word. Basair's two hashtags are what make the live Short show three with the Shorts tag. Never invent a hashtag.
- First comment: goes up from the channel right after publish, from the rotation, in the approved voice. Basair's always ends with the site address.
- The site address is never presented as a clickable link on a Short, because links in Shorts comments and descriptions are not clickable. The pointer line must match where the link really is (the channel's links section).

---

## 8. Publishing rules

- Public, not made for kids, listed as a Short, on the right channel and the right account.
- Check the channel for something already sitting in that slot before uploading.
- Buffer drops descriptions. The description and the first comment go in from Studio after publish, every time, both channels.
- The ledger is the single record: one row per video with file, slot, title, score, status, live URL and one line saying why it went out.

---

## 9. The crew and the handoff order

One artifact, one owner. Nobody builds what another role owns, and nobody starts before the previous handoff is written down.

1. **Researcher.** Picks the topic from the channel's source site, reads the article, and hands over: the idea in one sentence, the source URL, the ayah or the example with its citation, and the topic id from the queue. Marks the topic used so it cannot be picked twice.
2. **Writer.** Turns that into a script: hook, one idea, proof, action line. Word count for 25 to 40 seconds. Hands over the script file with the locked ayah text and its source line.
3. **Director.** Reads the script before anything is generated. OK or a numbered fix list. Nothing moves until the script has an OK.
4. **Voice.** The channel's established voice records the script, the same voice every time. Moaz records the Basair voice; Closa keeps the voice already on its published videos. The audio is the spine; captions are cut to it, not the other way round.
5. **Visuals.** Cast, wardrobe and sets come from the library for that channel. Generates or pulls the clips, checks every clip against the cast sheet and the loop rule, and rejects anything off-model.
6. **Edit and sound.** Assembles to the voice, adds captions, the ayah card, the action line, the mark. Applies the file spec. Nothing new is invented at this stage: the edit station places copy and never originates it, and if a line is missing when the build reaches it, it reports the gap to the director and leaves the frame empty. It does not fill the line and it does not paraphrase one into place.
7. **Director's gate.** Watches the encoded file: first frame, hook, ayah card at zoom, the action line's whole window, safe zone, loudness, score, and the checklist. OK or a numbered fix list with the reason.
8. **Upload.** Uploads the exact file that was approved, one attempt, then the description and first comment from Studio, then the ledger row and the live URL.

If a role finds the previous handoff wrong, it sends it back to that role through the director. It does not fix it silently and it does not build a second version.

Every re-gate starts by diffing the new file against the last passed one, because a change list is a claim and the diff is the fact. On 8 Dec a rebuild declared two chunks changed and three had changed: the builder's digit conversion also fired on a third Arabic line, which was the right thing to do and was not in the list.

**One voice direction per file.** Every segment of a file is cut with the same style string, and a re-record reuses that string verbatim instead of typing a fresh one. On 8 Dec four segments were re-recorded with a fresh string, performed in a different direction from their five neighbours, and passed every mechanical check, because a style change does not move the spectrum. The station records the style string beside each segment and the gate asks for it.

Where a word's meaning turns on a sukoon, the take is checked by ear against the card, and the direction that keeps the word wins for that segment even when it differs from the batch. On 8 Dec the fast direction ate the sukoon on «نقص» and the synthesiser sang «ناقصة», so that one segment is cut slow while its five neighbours stay fast, and the caption stays as written. A file with one segment in another direction is the correct trade against a file whose audio contradicts its card.

The director holds the canonical copy of this file. A role that needs something changed in it asks the director; the director is the only one who edits it, and every copy the crew works from is pushed from that one file and carries its version line.

---

## 10. When to ask Moaz

Only for what only he can give: the Basair voice recording, a change to the cast, a new channel, money, or a decision between two options that the record does not settle. Everything else the crew decides and the director closes.

---

## 11. Amendments, 11 December 2026

These amend sections 5 and 9. Where they conflict with the text above, this section wins, and the reason it exists is clause 0 of the kit: if a rule is not written here, it is not a rule.

### 11.1 Closa has two formats, and they do not share a duration band

Section 5's 11 to 18 seconds was written for the format Closa was making on 8 December: a spoken sales-skill video, one idea, voice-led. On 11 December Moaz added a second format to the same channel, and it is not the same kind of film.

- **Sales-skill videos.** Unchanged: 11 to 18 seconds, voice-led, one idea from the site.
- **Motivational and mindset films.** A silent-by-nature two-panel comparison, one continuous shot, no cuts, a counter carrying time, a single payoff line near the end, a loop. **20 to 30 seconds, with 25 seconds as the reference length**: the strongest film in this family, STICK TO IT's "Overthinker vs Doer: Same Stone", runs 25.0 seconds and holds 13,935,145 views.

Both formats ship on the same channel. A film declares its format, and the duration band is read from the declaration, not assumed.

The reason the band is not simply widened for everything: the 11 to 18 second band was measured on spoken videos, where a viewer's tolerance is set by the voice. A two-panel comparison sets its own pace with the counter, and the reference proves a longer cut carries. Do not apply either band to the other format.

### 11.2 Closa carries audio. The no-music rule is Basair's

Section 1, rule 2 and section 2 both say Basair has no music. That is a Basair rule and it was never a Closa rule, and on 11 December it was being applied to Closa by inference, which produced silent films that fail the delivery spec.

- **Closa films carry an audio track at -16 LUFS, plus or minus one, true peak at or below -1 dBTP**, as section 5 already states for both channels. A silent track reads about -70 LUFS and fails.
- **Music is not forbidden on Closa.** Basair's prohibition stays Basair's. A Closa film may carry a bed, and the motivational format should, because every film in its reference family does.
- Basair's rule is unchanged and absolute: no bed, no nasheed, no sting, no Muse soundtrack. Voice and natural sound only.

### 11.3 What this does not change

The safe area, the end card, the gold rule, the clearance floors, the Arabic register, the publishing rules and the crew order are untouched. This section adds a format and settles audio. It does not reopen anything else.

A film built before this section keeps the record it was built with; it is not retroactively failed, and it is not retroactively passed either.

---

## 12. Clauses in force, 11 December 2026

These five clauses come from `bible-clauses-2026-12-11`. That file says the kit already reads them and that none of them was in the studio bible, which meant the kit was enforcing rules this document did not state. They are pasted here verbatim, each with the gate that reads it, so the bible and the gate stop disagreeing. Clause 12.0 is the reason the rest of this section exists.

### 12.0 The principle, and it governs everything above

> If a rule is not written here, it is not a rule, and a gate may not be satisfied by changing the standard after the film exists. A rule change is a bible change, made before the next film, and it applies to that film and not to the one that failed.

### 12.1 Palette, read by G5

> PALETTE: a drawn film declares its colour plan before the build: background tone, figure tone, and each accent object named with its colour. The gate records the measured share of every declared colour and of any undeclared colour. A drawn film passes when no undeclared colour exceeds 0.1% of the frame and the declared accent is present in at least one frame. A film that declares a lit, coloured look also measures 60-30-10 with one accent per force. No film is ever judged against its own earlier pixels.

This clause is why the look_baseline mechanism was removed from the kit on 11 December: a film judged against its own pixels passes by construction.

### 12.2 Duration, read by G7V

> DURATION: a Closa Short is 11 to 18 seconds. A film outside the band is not delivered.

**Ruled 12 December 2026: this band is the sales-skill band and applies to that format only.** The motivational two-panel format is governed by 11.1: 20 to 30 seconds with 25 seconds as the reference length. A motivational film at 25 seconds is in band and is delivered on length. The reason 11.1 wins is that it is the section that knows Closa has two formats, while 12.2 was written as if there were one.

### 12.3 Delivery, read by G11D

> DELIVERY: every encode carries bt709 colour tags and is written with +faststart; a file without either is not delivered.

Tested on the container, not on the render: colour_primaries, transfer and matrix all bt709, and the moov atom before mdat. Flags: `-color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart`.

### 12.4 Audio level, read by G8

> AUDIO LEVEL: a silent Closa film is exempt from the -16 LUFS floor and shows a silence share of 40% or more with no bed. A film with any mix reaches -16 LUFS within 1 LU, true peak at or below -1 dBTP.

**Ruled 12 December 2026: the silent exemption in this clause is withdrawn, not held.** 11.2 governs. Closa carries audio, a silent track reads about -70 LUFS and fails, and the motivational format carries a bed. The reason is not the LUFS number: a silent Short reads as broken in the feed, and the motivational format depends on the bed for the lift the format exists for. A film that is deliberately silent is an explicit exception granted by Moaz by name and by date, recorded in this file as a named exception, never as a standing exemption. The fix for a silent film is to add the bed.

### 12.5 Direction pack order, read by G4

> DIRECTION: the direction pack is written before the first render. A pack written after the build describes the work instead of directing it and does not satisfy G4.

Read by G4 as the required number `pack predates first render=1`, with both dates in the source.

### 12.6 Ruled 12 December 2026

Both questions that were left open here are now settled. Nothing in this section is still open.

**Duration.** 12.2's 11 to 18 seconds is the sales-skill band and applies to that format only. The motivational two-panel format is governed by 11.1: 20 to 30 seconds, 25 as the reference length. ps01_same_seed at 25.03 seconds is in band and is delivered on length.

Recorded as wrong, not as superseded: on 11 December the director refused ps01_same_seed v1 at 25.03 s for exceeding the Closa band, against a band that the section written for that film's format says does not apply to it. The refusal on length was the director's error. Everything else sent back on that film stands on its own: the missing bt709 colour tags, the missing faststart, the G5 pass obtained by changing the rule after the film existed, the payoff held shorter than two reads, and the searcher's seed already on the ground in frame 0.

**Audio.** 11.2 governs. A silent Closa film is a failing film, and the fix is to add the bed, never to exempt it. 12.4's standing exemption is withdrawn. A deliberately silent film is an exception granted by Moaz by name and by date and written into this file as a named exception; there is no standing exemption for silence on Closa.

The general form of both rulings, since it is the reason 12.0 exists: where two rules disagree, the one that knows the film's format wins, and a rule is changed before a film is made, never after it has failed.

### 12.7 The gate of record, 12 December 2026

**The 16:01 gate is not runnable and is not pending.** `gate-8634dad3.py` calls `measure.analyse()`, and no surviving copy of `measure.py` exposes it: five copies exist and every one is the command-line tool whose own docstring says it is deliberately not a gate. Its `layout_log` dependency was rebuilt on 12 December to the contract the gate calls, but no `analyse()` shim will be written, because a gate whose measurement layer was written by the reviewer is a verdict the reviewer cannot sign.

**`gate-043ff928.py`, rebuilt-2, is the gate of record.** It is probe-proven: on a blank 3 s clip it fails six checks with their numbers - colour tags, duration band, faststart, loudness, caption presence, gold rule. Two named weaknesses travel with every verdict it produces: its thresholds are hardcoded in the tool rather than read from `skills/rules.json`, so a threshold can drift from this document without anything refusing; and its Closa duration band is hardcoded at 11 to 18 seconds, so on a motivational two-panel film the reviewer overrides that one line against 11.1 and states the override and the reason in the verdict.

The library itself carries the same duration mismatch and it is recorded, not compensated for: `gate.length_s` is `[15, 60]`, one global band, against 12.2 (11 to 18, sales-skill) and 11.1 (20 to 30, motivational). The per-format band travels in the film's plan, so the correct band goes with the film and the global rule is only ever the fallback. `rules.json` is generated and is never hand-edited.

## 13. The cover hook's colour, 26 December 2026

**Ruled 26 December 2026 23:34: the clause is written into the house-look spec §4** (md5 `6ea98883ef0ea680862b0d751a229ddf`): hook or question on the cover is amber `#e8b02c`; Quranic text is white `#f7f7f7` and never amber; one accent per film and the cover follows it; the accent stays at or under 15% of the frame. It is measured by `cover-hook.py` (md5 `962a896bd51aeda879a5f32f7d685887`) on the cover's text band, and a cover that differs is named. It is a new rule rather than a codification - the reason is internal consistency with the film's own amber accent, not which colour was more common, and the three white question hooks in the corpus are recorded as pre-rule precedent. It governs covers from 26 December 2026; the approved covers that predate it and carry white question hooks (`X07tgIApWbc`, `QG1ChfUcAXE`, `sfQSJz8ehJA`) stay as they are.

The history of how it got here, kept because it is why the clause says what it says. Moaz asked on 25 December for the cover's hook line in yellow and for one accent across the day's set. He asked on 26 December whether the house-look spec sets it. It does not: `specs/sir-al-ishraq-look.md` fixes the amber `#e8b02c` accent inside a film, at ≤15% of the frame, and §5 permits the text either white `#f7f7f7` on a dark box or amber on a dark field; §1.3 describes the channel's own accepted films as carrying "نص عربي تقيل بلون أصفر أو أبيض". Nothing in it governs the cover's hook, and nothing sets one accent across a set.

The corpus cannot settle it either, measured on the text band of each cover, as the share of bright pixels within 80 of `#e8b02c`: amber on `IQUNWqtMRWs` 98.2%, `GSng1I45mKM` 98.3%, `wR_EIlClvrg` 97.0%, `IxK5k-wqTFg`; white on `X07tgIApWbc`, `QG1ChfUcAXE`, `sfQSJz8ehJA` 89.0%. Moaz's own earliest film `WfdCdXyfrIo` carries "نص أصفر كبير على أسود".

Until he rules, a cover whose hook colour differs from the rest of the day's set is reported to him as a **difference**, never as a fault, and no film is failed on it. If he rules, the rule is written here first and measured after, and the measurement is the share of bright pixels in the cover's text band, not an eye judgement on a thumbnail.

**A cover that was never uploaded is not a cover.** Ruled 27 December 2026: custom-thumbnail upload is locked on the channel until Moaz completes a one-time verification, so a film publishing now carries YouTube's automatic frame instead of a cover. The clause above governs an uploaded cover; a film without one is recorded as **cover deferred - channel locked on verification**, never as a breach. The automatic frame has been acceptable while this holds - the films open on a clean frame, so the frame YouTube picks shows the face centred, the caption legible and the mood intact - but it is a fallback, not a design. When the verification happens, the uploaded cover is taken and measured like any other.

### 13.1 The cover is 9:16, and its hook is white, ruled 27 December 2026

Two corrections to the clause above, both from the owner through the parent at 23:34.

**Size first.** A cover is **1080x1920 (9:16)**, the image filling the frame - cropped, never padded - with the hook in the lower third over the image itself. The 16:9 covers that ran until today put the vertical film in the middle of a black rectangle: 85% of the cover was black and the grid showed a small film floating in a black box. The look gate could not see it, because it silently cropped the centre band and measured that. It now rejects any cover that is not 9:16 and any uniform dark bar on an edge, and measures brightness, black and accent **on the image**. Those three rows are **سر الإشراق only**: a Closa cover is never failed or passed on luma, black or accent, because Closa runs on a night background.

**A cover is never judged from `maxresdefault`, ruled 29 December.** A 9:16 cover renders there as a band in the middle with blurred flanks - the same shape as YouTube's own frame for a vertical film. The 28 December reading ("blurred flanks = YouTube's frame, black flanks = an uploaded 16:9 cover") is true only when the uploaded cover is 16:9, so it is retired as a test for whether a cover exists. The cover is proven by the **producer** in its slot report (بصائر) and by the **lane** (Closa), and neither is this layer's job: this layer does not open the studio, because one session serves one account. What it checks is the **delivered cover file before upload**; with no file the cover is **undetermined**. A served maxres can never pass or fail a cover, and "no cover" is never concluded from one.

**Placement is per channel, ruled 28 December.** The hook sits in the **lower third on سر الإشراق**. On **Closa** it sits **top or middle**, because the lower third there belongs to the numbers row (`100 -> 20 -> 4 -> 1`): `kAJ7MR6KF-4` is the reference - hook 53%-69%, counter 70%-75%, hook white. A hook outside the lower third on a Closa cover is not a fault, and `cover-hook.py` returning exit 2 there is the channel's design, not a finding.

**Colour second.** The hook on a سر الإشراق cover is **white `#f7f7f7`**; the amber is reserved for the accent inside the film. Four of four covers on the channel are white, which is the design settled, and the 26 December clause was built on a corpus reading that divided 4/3 and does not survive the design. A white hook is not a fault and is never reported as one.

**Scope of the pinned comment.** بصائر only. Closa's description closes with the invitation and carries no comment link, so the pinned-link check is not applied to a Closa film.
