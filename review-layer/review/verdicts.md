# Verdict ledger - rebuilt 23 Dec 2026 06:45 Cairo

**This is not the full ledger.** The working box was rebuilt at 06:38 on 23 Dec and `/downloads` came back empty: the ledger (about 147 KB of verdicts from 17 to 22 Dec), the studio bible, the format registry, the format profile, the gate builds and the fonts are all gone from this machine. What follows is every entry whose text I still hold exactly - the ones I wrote in this layer myself on 22 and 23 Dec. Everything before that is missing, and the missing part is not reconstructed from memory anywhere below: a summary invented to look like the ledger would be worse than a gap.

What was lost, so a restore can be checked: `verdicts.md` (146,885 bytes, md5 `b9723a8641e07dcc78ef2024cdfada22` at the 22 Dec 08:27 write, and later writes on 22 Dec), `studio-bible.md` (31,486 bytes, md5 `48983296fceb82b1acfdedd479471305`, then 33,130 bytes, md5 `d754da824ad14b8b7badec0c06c3e020` after section 12d), `format-registry.json` (5,710 bytes, md5 `a20221606a83d9ed45e41fab796ce3df`), `format-profiles/format-character-v1.md` (8,323 bytes, md5 `682d10784024ee12282e252addffe79eb0dce2ebe6c2d90ab801bebaee63e2ee`), `gate-5cb42e756414e780c0018e5ade27a83e.py` / `gate-rebuilt-18.py` (69,063 bytes, md5 `5cb42e756414e780c0018e5ade27a83e`), `gate-rebuilt-20.py` (70,051 bytes, md5 `f5cbd8df1c8549568efe716ab6300734`), `gate-rebuilt-21.py` (77,407 bytes, md5 `a0b901f6e41a6f55cd545cda9f54179c`), `NotoSansArabic-Black.ttf`, `DejaVuSans-Bold.ttf`, `review/tests/motion-static-clip.sh`, `review/build/fm/`, `review/check-publish-log.py`.

**What the public repo holds and what it does not.** The repo's own `gate.py` at `5554ff9` is 76,921 bytes, md5 `462168ff67ae045c85f3950cee294bae`. Its history holds nine versions of that file, at 76,921 / 75,651 / 75,241 / 74,807 / 71,845 / 67,967 / 67,249 / 63,073 / 47,837 bytes. None of them is rebuilt-18 or rebuilt-21, so the gate this layer judges with cannot be restored from the repo.

**Still held outside this machine:** the analyzer commit `319b881` on branch `fix/virality-motion-proxies` (parent `5554ff9`), its diff, its bundle and the full patched tree were all sent to the parent as attachments on 22 Dec; `gate-rebuilt-21.py` was sent on 21 Dec 05:42.

---

### 22 Dec 2026 - the hook paid points for a flash; fixed in the analyzer, not in the gate

**The case.** Film v6e carried a wrong flash in its first 0.3 s. The analyzer scored it 61.6; the same film without the flash scored 55.0. The flash was worth 6.6 points to the film and 3.4 points of the hook dimension, so the film with the montage fault outscored the clean one and the clean one fell under the line. Opposite evidence from the same day: two static-frame films on one account retained 41.0% and 19.2%. Motion did not separate them; the first frame's camera look and a speakable first caption did.

**What changed in the analyzer** (`tools/virality-analyzer/virality/pipeline.py`):

1. `hook_0_3s` no longer scores visual change at all. It pays for the hook's own text (emotion words, a question or a number, filler as a penalty) and for the first-frame contrast of the film itself. The visual-change average is still printed, marked "measured, does not score: motion is not retention".
2. A head insert is now detected: the first sampled frame's coarse signature is compared with the film's last frame. It is flagged by name and asks for a look; the cut it reports pays through the transient penalty, measured on the cut itself.
3. `retention_architecture` no longer pays for resets or sustain and no longer penalises dead zones or peak timing. It pays for the film's own script coverage read from the transcript, and for the questions the script asks. The proxy numbers are printed "for the record, not scored".
4. The `RECUT HOOK` flag's "body works" half now uses the script-coverage reading, so no verdict is decided by motion.
5. The verdict guard: when the score sits under 60 but the dimensions that measure the film itself earn 60 or more, the verdict is "FIX — with note: the shortfall sits in motion proxies, not in the film". At 75 or more the same rule gives "PASS — with note". A clean film is not rejected on a proxy.

**Measured, before and after, with a neutral title** (`Why You Fail? 3 Reasons`), on a clean test film and the same film with its last frame inserted for 0.6 s at the head:

| file | before | after | hook before | hook after |
|---|---|---|---|---|
| clean | 68.5 | 70.0 | 6.6 | 6.0 |
| flash at head | 71.9 | 65.0 | 8.0 | 6.0 |

Before, the flash scored 3.4 points above the clean film. After, it scores 5.0 below it, with the cut named in the report. An earlier table measured with a film title as the input read 38.5 -> 37.0 and 41.9 -> 27.0; the numbers move with the title because packaging is scored, so the neutral-title table is the one to quote.

**The loop case.** A film that opens on the frame it closes on (a loop, a before/after pair) is flagged `open_equals_close` and costs nothing. Verified on an encoded palindrome: flagged, no penalty, 69.5 against 70.0 for the same film without the loop reading.

**Tests.** 14 pass: the hook pays nothing for a visual change in the first 3 s; a head insert is flagged and the cut pays; a film under 60 on proxies but at or above 60 on its own dimensions gets a fix list with a note, never REJECT; the loop case is flagged and costs nothing.

**Commit.** `319b881` on `fix/virality-motion-proxies`, parent `5554ff9`, two files only. Bundle md5 `dc9ec906d65afd67fcd529d444b6b6dc`, diff md5 `2b3967a5d56ab64b6c59d407d547cdc1`. I could not push it: the browser had no GitHub session, the vault's GitHub entry is a token and the sign-in form rejects a token, and the only Google sessions in the browser belong to an account that is not the repo owner. The parent stopped that line and had the harvest agent push from the bundle.

### 22 Dec 2026 23:45 Cairo - the day's publishes

**بصائر, three films, its own pipeline gate, information lines.** `GtgZvSM_azw` 2026-12-22T10:01:59Z (12:01 Cairo) "المصيبة مش وجعها؟ المفاجأة؟ آية في الحجر", 46 s on its watch page; `9TT1Ie77O3U` 14:57:11Z (16:57) "بتقولها ومش عارف معناها؟ آية في الصافات", 58 s; `raa8TKoY2QY` 18:56:20Z (20:56) "التقوى يعني تزهد في كل حاجة حلوة؟ آية في التغابن", 46 s. All three pages' own `datePublished` agree with the feed's `<published>` to the second.

**Closa, nothing that day.** Newest was `7LVDLTq3AIc`, feed `<published>` 2026-12-21T07:42:55Z; its watch page says `2026-12-20T23:42:55-08:00`, the same instant; the player reports 41 s against the 0:42 read from the playlist, which is rounding, not a different file.

**Nothing reached the gate that day**, so there was no verdict to give: no file arrived in /downloads and no film was judged.

### 23 Dec 2026 06:38 Cairo - feed 503 again, playlist read, nothing new

The Closa RSS answered `CRAWL_HTTP_503` on two tries with different cache-busting parameters. Read the uploads playlist in the cloud browser instead: newest is still "الطفل الداخلي والنجاح: سر الثقة بدون قبول حد!" at 0:42, "1d ago", which is `7LVDLTq3AIc`; the next six are all "2d ago" and match the 21 Dec and 20 Dec films already recorded. **Source for this read: the playlist's relative ages, not the feed's `<published>`.** Nothing newer than 2026-12-21T07:42:55Z. Site outcome recorded, lease released.

### 23 Dec 2026 07:00 Cairo - after the rebuild: the gate is back, and rebuilt-22 is the gate of record

**The box was rebuilt at 06:38 and /downloads came back empty.** The ledger, the 17-22 Dec bible, the format profile, the registry, the gate builds, the fonts and the fixtures were all lost. The parent held copies of rebuilt-21 (77,407, md5 `a0b901f6e41a6f55cd545cda9f54179c`), rebuilt-20 (70,051, md5 `f5cbd8df1c8549568efe716ab6300734`), rebuilt-17 (68,725, md5 `45776bcc428065ee040cb33180a32cd4`), rebuilt-19 (73,121, md5 `0ee0414486e24ba7ffe26c72165244c5`), rebuilt-15, two older registries, a three-verdict note from 11 Dec, the 12 Dec bible and the two fonts. Every hash was verified on arrival. rebuilt-18 (69,063, md5 `5cb42e756414e780c0018e5ade27a83e`) is not held by anyone and cannot be re-derived: the difference between rebuilt-17 and rebuilt-20 is the deleted `butted_cuts` row and the `cut_detection` message, but rebuilt-18 is 338 bytes larger than rebuilt-17, so it carries changes nobody can name. **It is retired. Any verdict taken with rebuilt-18 was taken by a different gate and must be read that way.**

**rebuilt-22 built, 78,055 bytes, md5 `2d06f8fd86611a93bf96e7182f597693`.** rebuilt-21 with one reversal: `caption_over_body` is gated again, on the parent's decision of 23 Dec, because a caption plate that cuts across the cast is a visible fault whatever the band's opacity. Nothing else moves; `VERSION` and the header assert both read rebuilt-22. Parity was tested, not assumed: rebuilt-21 and rebuilt-22 on the same 3 s clip differ in four lines only - the version line twice and the `caption_over_body` row twice. Both exit 1 on that clip, correct for a flat colour with no tone. The build reproduces byte-identically from rebuilt-21, checked again after the second wipe.

**Written anew, not recovered:** `review/format-profiles/format-character-v1.md` and the `character-v1` entry in `review/format-registry.json`, both marked on their face as new writing.

**The box was rebuilt a second time at 07:54, seventy-five minutes after the first.** Everything restored into /downloads went with it. From now the canonical copies live in `/workspace/review-layer/`, which survives a rebuild, and /downloads is a staging area only.

**Still missing and not invented:** the real ledger's 17-22 Dec history, `check-publish-log.py`, `review/tests/motion-static-clip.sh`, and `review/build/fm/`.

### 23 Dec 2026 08:39 Cairo - feed 503, playlist read, nothing new

Closa RSS answered `CRAWL_HTTP_503` again with a fresh cache-busting parameter. Uploads playlist read in the cloud browser: newest is still "الطفل الداخلي والنجاح: سر الثقة بدون قبول حد!" 0:42, "1d ago" = `7LVDLTq3AIc`; next is 0:36 "مندوبك مش ضعيف" "2d ago". **Source: the playlist's relative ages, not the feed's `<published>`.** Nothing newer than 2026-12-21T07:42:55Z. Site outcome recorded, lease released.

### 23 Dec 2026 16:42 Cairo - two Closa films went up today with no file here

Both read from the feed and checked on their own watch pages:

- `loyuq8N8qXk` - published 2026-12-23T14:23:45Z, 16:23 Cairo - 46 s - "ليه بتتكلم بعد ما تقول السعر؟"
- `JmzANdaLk0w` - published 2026-12-23T14:26:21Z, 16:26 Cairo - 47 s - "ليه نفس العرض بيقفل مع عميل ويفشل مع عميل؟"

**No file reached /downloads for either, so this layer has no verdict on them.** They are recorded as published without this layer's gate, not as films that passed it. Whether they passed another path's gate is not something I can see from here; the publisher's log would say, and it is not on this machine.

The watch pages' own `datePublished` agrees with the feed's `<published>` to the second on both.

### 23 Dec 2026 16:45 Cairo - post-publish review of today's two films, from the served decode

The gate that stopped a publish was lifted by Moaz on 23 Dec, so from today this layer reviews after publication. Both films were read on their own watch pages, frame by frame, at the player's own decode (720x1280 served).

**`loyuq8N8qXk` - "ليه بتتكلم بعد ما تقول السعر؟" - 46 s, 16:23 Cairo.** The film lane's analyzer scored it 75.4 PASS (their number, not mine). Nothing I saw contradicts it.

**`JmzANdaLk0w` - "ليه نفس العرض بيقفل مع عميل ويفشل مع عميل؟" - 47 s, 16:26 Cairo.** The film lane's analyzer scored it 71.7 FIX, and named the fault: the first caption is not a scene sentence.

**The fault is real and it is visible, confirmed on the published copy.** At 0.4 s, 1.0 s, 1.8 s, 2.6 s, 3.4 s, 5.0 s and 8.0 s the primary caption reads the same three words: «إيه اللي لسه» - "what is still" - with no completion anywhere in those eight seconds. The sentence that carries the hook runs in the small plate at the bottom right: at 5 s it reads «نفس العرض نفس السعر نفس اليوم عميل قال آه». So a viewer reading the main text gets an unfinished phrase for the first eight seconds, while the line that does the work is in the smaller text. That is not a measurement artefact and not a matter of taste: it is the same three words on screen for eight seconds.

Measured on the decode: the primary caption occupies rows 716-763 of 1280 (well inside the 0.79 floor of 1011). The bright ink below the floor at this timestamp is rows 1204-1211 and 1253-1256, which the zoomed crop shows to be the desk's metal edge, not text - the same false-positive shape as the sky at the top of q02, and not reported as a fault.

**What this teaches the loop.** The analyzer can score a film 71.7 and call the first caption wrong, and the film goes out anyway because the stop was lifted; the score did not stop it and would not have. The row that matters is the one that asks whether the first caption is a complete sentence and whether it changes inside the first seconds - neither is measured today. One instance does not make a rule; the second one does, and it gets written down as a broken rule at that point.

### 23 Dec 2026 17:00 Cairo - rebuilt-23: two rows on the first caption

Ordered by the parent at 16:46 after the published `JmzANdaLk0w` carried «إيه اللي لسه» as its primary caption for eight seconds. **`gate-rebuilt-23.py`, 81,340 bytes, md5 `f833a81b853bd5d76ea633db7a370ca2`** - rebuilt-22 plus these two rows and nothing else.

- `first_caption_complete` - the first caption must stand alone: at least four words and not ending on a connector or a hanging adverb (اللي، لسه، كمان، ده، كده …). The text is printed in the row, so a genuine three-word sentence can be overruled by a person; the count is a floor, not a grammar check.
- `first_caption_changes_early` - the first caption must change inside the first 3.0 s.

Both are measured from the cues, hard in every profile, and unverifiable without a cues file, like the other text rows.

**Tested on the fault and on a clean case**, same 3 s clip, two cue files: the v4c-shaped caption «إيه اللي لسه» held to 8.0 s fails both rows, with the reason written out; «السعر مش هو اللي بيقفل الصفقة» held to 2.0 s passes both. Nothing else in the build changed: rebuilt-22 and rebuilt-23 differ only in the header, the `VERSION` constant and this block.

**What the row cannot do:** it cannot tell a three-word sentence from a three-word fragment without a parser. It prints the text on every run for exactly that reason, and a person overrules it. The next film that fails it gets looked at before it is refused on that row alone.

### 23 Dec 2026 17:43 Cairo - the rebuilt call_v4c is up, and the fragment is gone

`RNfu82sTp6k` - "ليه نفس العرض بيقفل مع عميل ويفشل مع عميل؟" - published 2026-12-23T15:08:14Z (17:08 Cairo), 47 s. The page's own `datePublished` agrees with the feed. It replaces `JmzANdaLk0w`, which now answers as unavailable - the old upload was taken down and this one put in its place.

**The fault this layer named is fixed.** At 0.6 s, 1.6 s, 2.8 s and 4.0 s the mid-frame caption «إيه اللي لسه» is gone; the only text on screen is the corner plate, building up: «نفس» → «نفس العرض» → «نفس العرض نفس السعر» → «نفس العرض نفس السعر نفس اليوم عميل». Nothing is left hanging for eight seconds.

**But it would still fail the row ordered tonight, and that is worth saying plainly.** The first text a viewer reads is one word, «نفس». `first_caption_complete` asks for four words or more, so it flags this film. Whether it should be refused on that is a person's call, and my call is no: a build-up that resolves into a full phrase by 4 s is a device, not a fragment abandoned mid-air, and the old film's fault was that it never resolved. The row prints the text for exactly this case. If a build-up like this is acceptable as the house style, the row needs a second reading: "or a build-up that completes inside 4 s". That is the parent's decision, not mine.

The film's analyzer score was not re-run here; the lane's earlier 71.7 belongs to the previous upload, not to these bytes.

### 23 Dec 2026 17:52 Cairo - rebuilt-24: the first-caption row, refined

The parent refined the rule at 17:43 after this layer pointed out that the rebuilt `call_v4c` opens on one word and completes by 4 s: a build-up that completes is a device, a fragment that stops is the fault. **`gate-rebuilt-24.py`, 82,218 bytes, md5 `28b5ef43f131ba36d50c6c770fd92e9b`** - rebuilt-23 with the two first-caption rows replaced by one.

`first_caption_resolves`: the text on screen inside the first 4.0 s, accumulated from the cues, must reach four words, must not end on a connector that leaves it hanging, and the very first word on screen must not itself be a dangling connector (اللي، و، في، من، على، عن، مع، أو). A noun like «نفس» is a fine opening. rebuilt-23's separate "changes inside 3 s" row is folded in: kept beside this one it would refuse a single complete sentence held for five seconds, which is not the fault named.

**Tested on four cases, same 3 s clip and four cue files:**
- «إيه اللي لسه» held to 8 s - **FAIL**, 3 words by 4.0 s.
- «نفس» → «نفس العرض» → «نفس العرض نفس السعر» → «… نفس اليوم عميل» - **PASS**, the build-up resolves.
- a sentence that opens on «اللي» - **FAIL**, dangling opener.
- a plain complete sentence - **PASS**.

**On the published rebuild itself:** `RNfu82sTp6k` passes this row on what it shows - the plate completes its phrase inside 4 s. Its verdict in this ledger is its own; the lane's 71.7 belongs to the previous upload and is not carried across.

### 23 Dec 2026 18:05 Cairo - a lane decides what its films are for

Ordered by the parent at 18:03: one rubric for every kind of film measured the wrong thing. A sales film was judged on words of emotion in its transcript when its job is to teach a selling move.

**In the analyzer** (commit `d6157a9`, stacked on `319b881` on branch `fix/virality-motion-proxies`; bundle `analyzer-lanes.bundle` md5 `1188d489ecf1fa5c08b9fa5b3990a8d9`, diff md5 `3c32ab474a713fe7c8e723376443a773`):

- `--lane sales`: hook 25, retention 25, platform fit 15, taught-action clarity (story_clarity_density) 15, comment 10, first frame 5, originality 5. Emotion and shareability are reported as indicators and cannot gate. A dimension the lane does not name is reported and not scored, so the old rubric cannot return through the rescale.
- `--lane motivation`: the built-in weights stand; feeling is the point, so emotion stays a gate.
- `--lane general`: the default, unchanged.
- No threshold moves: 75 / 60 are the same bands in every lane. Only what counts changes. The report names the lane.

**The consequence nobody asked for, said plainly:** packaging (title and thumbnail) and pacing drop to indicators in the sales lane, because the parent's list did not name them. That is a real loss - a sales film with a bad title should still be refused - and it is the parent's call whether to weight them.

**v13 under the sales rubric, from the six dimensions the parent gave:** hook 5, retention 8, platform 10, comment 9, emotion 4.5, shareability 4; first frame, story clarity and originality are not in hand, so the code's defaults are used (first frame 8, originality 6) and story clarity is bracketed 5.0 to 6.5. That gives **71.0 to 73.25 before penalties**. The same numbers under the general rubric give about **73.0** - so the lane change moves v13 by roughly minus one point, not up. The weights shift both ways: hook, retention and platform gain 16.5 points of weight where v13 is strong, but first frame and originality lose 5, and emotion and shareability lose 25 where it was weak. **The lane is right for the reason given and it does not rescue v13.** v13's own problem is the hook at 5 and whatever penalties its report carries, and without that report the exact figure cannot be stated.

### 23 Dec 2026 18:08 Cairo - packaging and pacing back in the sales lane

Parent's decision at 18:06: a sales film with a bad title or a dead pace is refused like any other, and the weight comes out of hook and retention, not out of the ceiling.

**Sales weights now:** hook 20, retention 20, platform fit 15, taught-action clarity 15, comment 10, packaging 8, pacing 5, first frame 4, originality 3 - sums to 100. Emotion and shareability stay indicators. The 75 / 60 bands are untouched. Commit `1e39113`, on top of `d6157a9` and `319b881`; diff `analyzer-lanes.diff`, md5 `af4689a79023f841f11b31482065fb67`, verified to apply clean on a fresh clone of `origin/main`. The bundle from the earlier commit would not regenerate (a corrupt pack in this clone after the environment rebuild), so the diff is the deliverable.

**v13 under the finished sales rubric:** 69.8 to 74.7 before penalties, from the six dimensions the parent gave and the code's defaults for the three not in hand. It falls either way; the hook at 5 is the cause, not the rubric.

**The lesson, in the parent's words and kept here:** changing the classification fixes the measurement, it does not fix the work. A film is repaired in the script.

### 23 Dec 2026 18:45 Cairo - two more films published, and the new row would have refused both wrongly

**`uv0YSWHDQ_M`** - "إمتى آخر مرة سألت عميلك: «تحب نبدأ إمتى»؟" - published 2026-12-23T16:04:24Z (18:04 Cairo), 42 s. **`Qx5J_EVMPOk`** - "ليه اللي بيسأل بيقفل واللي بيسكت بيخسر؟" - published 16:37:13Z (18:37 Cairo), 37 s. Both pages' `datePublished` agree with the feed. No file reached /downloads for either; these are post-publish reviews.

**The row ordered at 16:46 and refined at 17:43 would have refused both, and both are fine.** Measured on the served decode:
- `uv0YSWHDQ_M` opens on «اللي بيسأل بيقفل» - a complete clause whose subject is a relative pronoun. rebuilt-24's opener check fails it for starting on «اللي».
- `Qx5J_EVMPOk` opens on «إيه رأيك؟» - a complete question in two words. rebuilt-24's four-word floor fails it.

Neither is the fault that started this: «إيه اللي لسه» is a fragment because it *stops* on a word that needs its complement. **Two of two real films failing a row for something a viewer would not call wrong is the row's fault, not the films'.**

**`gate-rebuilt-25.py`, 82,602 bytes, md5 `e3fc15fbfaa03e3e4aedfaa1c61bd736`** - the row now fails only a single word held on screen, or text that stops on a word needing its complement (لسه، اللي، من، في …). The opener check and the four-word floor are gone; the 4.0 s window and the printed text stay.

**Tested on five cue sets:** «إيه اللي لسه» FAIL; the «نفس» build-up PASS; «اللي بيسأل بيقفل» PASS; «إيه رأيك؟» PASS; a clause opening on «اللي» PASS. The rule the parent wanted - a fragment is refused - still holds on the case that produced it.

### 23 Dec 2026 23:45 Cairo - the day's publishes, from the feed and one live page per channel

**Closa, three films.** `RNfu82sTp6k` 2026-12-23T15:08:14Z (17:08 Cairo), 47 s, the rebuilt call_v4c; `uv0YSWHDQ_M` 16:04:24Z (18:04), 42 s, "إمتى آخر مرة سألت عميلك: «تحب نبدأ إمتى»؟"; `Qx5J_EVMPOk` 16:37:13Z (18:37), 37 s, "ليه اللي بيسأل بيقفل واللي بيسكت بيخسر؟". All three reviewed after publication from the served decode; none reached /downloads, so none passed this gate. `JmzANdaLk0w` (the first call_v4c) is gone, replaced by `RNfu82sTp6k`.

**بصائر, three films, its own pipeline, information lines.** `QG1ChfUcAXE` 2026-12-23T09:58:18Z (11:58 Cairo); `X07tgIApWbc` 15:02:23Z (17:02); `tkm8VxLU3Rc` 19:01:09Z (21:01), "الألم نفسه ممكن يصنع قلب بيأذي؟ آية في الحجر", 35 s on its own page. The page's `datePublished` is `2026-12-23T11:01:09-08:00`, the same instant as the feed.

**Cross-checks:** one live watch page per channel, both agreeing with the feed to the second. Feed read with a cache-busting parameter; no 503 today after the morning.

**Nothing came to the gate today**, so there is no pre-publish verdict in this ledger for 23 Dec. The day's work in this layer: rebuilt-22, 23, 24 and 25 (caption_over_body gated again; the first-caption row, twice refined after real films showed it refusing complete sentences), the analyzer's motion fix and lane rubric merged to main at `18359c9` with CI green, and the record rebuilt twice after two environment wipes.

### 24 Dec 2026 00:05 Cairo - correction: four Closa films on 23 Dec, not three

My 23:30 report said three. The parent corrected it, and the parent is right: `loyuq8N8qXk` published at 16:23 that day and it was the first of the four. It was in this ledger from 16:42 - "two Closa films went up today with no file here" - but the evening report listed only the three the feed showed above it, because I stopped reading the feed at three entries. **The omission is mine, and it matters for exactly the reason the parent gave:** the first film of the day went up before any gate change, and a record that folds it in with the other three hides that.

The four, with the film lane's own scores beside them (the lane's numbers, not mine):

| film | time (Cairo) | length | lane id | lane score |
|---|---|---|---|---|
| `loyuq8N8qXk` | 16:23 | 45.9 s | v12d | 75.4 PASS |
| `RNfu82sTp6k` | 17:08 | 46.6 s | call_v4c | 76.6 PASS |
| `uv0YSWHDQ_M` | 18:04 | 41.5 s | v13 | 49 REJECT |
| `Qx5J_EVMPOk` | 18:37 | 37.0 s | v14 | 71 FIX |

`JmzANdaLk0w` (16:26, the first call_v4c) was taken down and replaced by `RNfu82sTp6k`; it is not a fifth film, it is the same film rebuilt.

**On v13 specifically:** my post-publish note said its first caption passes the caption row, and that stands - «اللي بيسأل بيقفل» is a complete clause. It is not an endorsement of the film: the lane scored it 49 and the hook was 5. A row passing is not a film passing.

### 24 Dec 2026 23:30 Cairo - the day's publishes, from the feed and live pages

**Closa: nothing today.** The feed's newest entry is still `Qx5J_EVMPOk` at 2026-12-23T16:37:13Z (18:37 Cairo 23 Dec), and the uploads playlist shows the same film as its newest item, "1d ago", with the channel marked "Updated yesterday". So no Closa film went up on 24 Dec, and nothing reached /downloads for the gate.

**بصائر: three films, its own pipeline, information lines.** Read from the feed with a cache-busting parameter, every entry, newest first:

| film | publish (UTC) | Cairo | length | title |
|---|---|---|---|---|
| `4wsXGFEWVBM` | 2026-12-24T09:56:20Z | 11:56 | 49 s | العزة مش تكبّر؟ آية في المنافقون |
| `iqtjmDxo3Fw` | 2026-12-24T15:00:32Z | 17:00 | 46 s | كل حاجة بتغيب |
| `kE__XfKhDug` | 2026-12-24T18:49:34Z | 20:49 | 49 s | نداء من جوه الظلمة |

**Cross-check.** Each of the three watch pages was read live: `datePublished` is `2026-12-24T01:56:20-08:00`, `07:00:32-08:00` and `10:49:34-08:00`, the same instants as the feed to the second, and `lengthSeconds` is 49, 46 and 49. One Closa watch page (`Qx5J_EVMPOk`, `datePublished` `2026-12-23T08:37:13-08:00`, 37 s) plus the uploads playlist confirm nothing newer on that channel.

**No gate verdict for any of them.** بصائر runs its own pipeline and nothing from it has ever reached /downloads, so this layer has no file to judge; the lines above are what went up, recorded after the fact, not a pass. `gate-rebuilt-25.py` (82,602 bytes, md5 `e3fc15fbfaa03e3e4aedfaa1c61bd736`) remains the gate of record and was not run today because nothing was delivered to it.

### 24 Dec 2026 23:50 Cairo - the role changed: independent verification, not a pre-publish gate

Parent, 24 Dec 23:44: the producer has its own gate (mechanical `check.py`, scorer, tofu, ayah matching) and films reach YouTube without passing through this layer. The pre-publish stop is not coming back, and I am not to add a second step in front of the producer's. **The job now is independent verification of what the producer says it did, read from the public pages, never from its own report** - two agents once said a cover had been uploaded when it had not. A producer saying it did something is not evidence that it did.

The four nightly checks: the film exists under its id with the page's own time and length matching; the cover is a custom cover, not an automatic frame (compare the image itself, never `maxresdefault` bytes against a frame - the dimensions differ); the first comment carries a بصائر link and is pinned, badge visible; the day's count is not under three, and a shortfall gets traced to production or to permissions. All clear earns one line; only a difference earns a message.

**Today's three بصائر films, checked this way at 23:45-23:50:**

| film | exists, time, length | pinned first comment | cover |
|---|---|---|---|
| `4wsXGFEWVBM` | yes; `datePublished` 2026-12-24T01:56:20-08:00 = feed 09:56:20Z; 49 s | Pinned by @سرالإشراق, links gadedhayatak.ai.studio | the film's own opening frame |
| `iqtjmDxo3Fw` | yes; 07:00:32-08:00 = 15:00:32Z; 46 s | same | same |
| `kE__XfKhDug` | yes; 10:49:34-08:00 = 18:49:34Z; 49 s | same | same |

**Count:** three today, so no shortfall. Closa published nothing on 24 Dec.

**The pinned comment and the link.** Each film has exactly one pinned comment by the channel, written as a question, ending "اللينك فوق جنب زرار الاشتراك" with a link card to `gadedhayatak.ai.studio`. That domain's own page title is "بصائر | مقالات وتدبر القرآن والحياة", so the link is the بصائر link the parent asked for. `4wsXGFEWVBM` also carries one viewer comment.

**The cover finding, stated exactly.** For each film I read `maxresdefault.jpg` and the frame the player serves at t=0.3 s, cropped both to the same vertical region and compared them as 72x128 greyscale: mean absolute difference 2.82 / 4.09 / 4.18 on a 0-255 scale, median 1. That is the same image three times over - the cover is the film's own opening frame, yellow title included. It is a designed opener, so it carries the title, but it is not a separate cover image, and from the public page alone I cannot tell whether a custom image was uploaded or YouTube took the first frame. That distinction is the parent's to rule on.

### 24 Dec 2026 23:52 Cairo - the parent's ruling on the cover, and what it changes

Parent, 24 Dec 23:48: **the first frame is the cover by design** in this series - a designed frame carrying the title in yellow. So "was a file uploaded, or did YouTube take the first frame?" makes no difference to the result: both produce the same image, and it is the intended design, not a shortcut. The producer does upload a file; on n7-n12 the covers were built from plates different from the film's frames, while n1, n2 and n5 carry frames from the film itself. **No decision outstanding and nothing to change.**

What this changes in the nightly check: a cover identical to the film's opening frame is a **pass**, not a finding. What counts as a difference from now on is a cover taken from the middle of the film, a stock or automatic image unrelated to the film, or a cover that does not carry the film's title. The comparison method stands and is kept: crop both images to the same vertical region, then compare - never `maxresdefault` bytes against a frame.

Also kept from the parent: the shape of the report was right - one line when everything checks out, detail only for a difference.

### 25 Dec 2026 03:25 Cairo - the cover check, corrected by the parent: do not compare the cover with a frame

Parent, 25 Dec 03:22: **the comparison I ran is not a valid test.** The series' covers are built from the film's own frames by design, so a cover will always resemble a frame, and comparing the two only invents faults that are not there. The frame comparison in the 23:50 entry is withdrawn as a finding.

**What the public page can actually establish:** the `maxres` image carries the film's own title in yellow, and it differs from one film to the next. That is the check. The blurred panels at the sides are YouTube's display of a vertical cover in a 16:9 slot, not something uploaded with the film.

**What it cannot establish:** whether a cover file was uploaded or YouTube took a frame. That is settled on the producer's side, by comparing its saved cover file against `maxres`, and it is not this layer's check.

**Under the corrected rule, today's three films pass:** `4wsXGFEWVBM` "العزة مش تكبّر" in yellow, `iqtjmDxo3Fw` "كل حاجة بتغيب" in yellow, `kE__XfKhDug` "نداء من جوه الظلمة" in yellow - three different images, each carrying its own film's title. The rest of the night's check stands as written: all three exist, page time and length match the feed, the pinned first comment carries the بصائر link (`gadedhayatak.ai.studio`), and the count is three.

**What stays from the parent:** one line when everything checks out, detail only for a difference.

### 25 Dec 2026 10:55 Cairo - no new Closa publish, but the newest film's cover changed this morning

The Closa feed answered normally at 10:54 and shows **no new publish**: the newest entry is still `Qx5J_EVMPOk`, `published` 2026-12-23T16:37:13Z. Its `updated` has moved to **2026-12-25T08:35:21Z** (11:35 Cairo today); every other entry keeps its 23 Dec `updated`. Published time, id and title are unchanged, so this is an edit to the video, not a re-upload.

**What changed is the cover.** The `maxres` image now carries «أغلى صفقة خسرتها» in white outlined type at the top right, over a jewellery-counter scene. That is not the film's title («ليه اللي بيسأل بيقفل واللي بيسكت بيخسر؟»), and it is a different image from the one recorded on 23-24 Dec. The file is kept at `evidence/2026-12-25/Qx5J_EVMPOk-maxres-2026-12-25.jpg`.

**Why this is not scored against the cover rule:** the parent's rule - the cover carries the film's own title in yellow and differs from film to film - is stated for the بصائر series (سر الإشراق). Closa is a different series with a different cover style (white outlined type, top of frame), so the rule is not applied to it here and no fault is called. What is recorded is the fact: the producer changed the packaging of a film that was already published, ten hours before this check.

### 25 Dec 2026 11:00 Cairo - the change policy, and a state file that makes it checkable

Parent, 25 Dec 10:55: a cover changed on an already-published film is **authorised work** - the back catalogue is being given covers, not just the new films. Closa and بصائر have deliberately different cover styles (Closa white outlined type over a separate scene, بصائر yellow on a frame from the film) and must not be compared with each other. The policy:

- cover changed on a published film: **record it, stay quiet**;
- title or description changed: **report** - it moves search and changes what a viewer sees;
- the film itself changed or was uploaded again: **report at once**;
- and the thing to actually watch: the new cover **replacing** the old one, not being added beside it. A studio that accepts the file and does not save it leaves `maxres` as it was, and that has happened twice.

**Built for it:** `tools/public-snapshot.py`. It reads a channel's feed and each film's `maxres`, and stores per film the published time, `updated`, title, a description hash and the `maxres` sha256 in `state/<label>.json`. On the next run it prints only differences, so a cover swap is visible as a hash change, and a claimed cover change with an unchanged hash is the failure. Baselines taken for both channels on their six newest films; a second run straight after printed "no change", so the comparison is quiet when nothing moved.

**On `Qx5J_EVMPOk` specifically:** its `maxres` hash is now recorded (`bb96d82bb813536b`, 129,590 bytes). I cannot prove from the page that this replaced an earlier image, because I did not keep that film's `maxres` before today - the three thumbnails I kept yesterday were the بصائر films. From tonight the comparison is exact for every film in the window.

### 25 Dec 2026 23:45 Cairo - nightly check: five بصائر films, all four checks on each

**Closa published nothing on 25 Dec.** The snapshot shows no new entry; the newest is still `Qx5J_EVMPOk` (23 Dec), whose cover moved this morning and is recorded above.

**بصائر published five**, read from the feed in full, each page opened live:

| film | publish UTC | Cairo | length | title |
|---|---|---|---|---|
| `IQUNWqtMRWs` | 2026-12-25T09:53:11Z | 11:53 | 30 s | لسه مستني؟ |
| `GSng1I45mKM` | 15:00:08Z | 17:00 | 37 s | إمبارح كنت ماسك في حاجة… النهاردة مش موجودة |
| `wR_EIlClvrg` | 18:53:09Z | 20:53 | 45 s | كلمة قالها حد من سنين… ولسه شايف أثرها |
| `IxK5k-wqTFg` | 18:56:50Z | 20:56 | 42 s | من يسحب خيوطك؟ \| السيادة الداخلية وحكم النفس |
| `sfQSJz8ehJA` | 20:18:20Z | 22:18 | 60 s | مين اللي بيتحرك؟ الشمس ولا الأرض؟ |

**1. Exists, time and length.** All five: the page's own `datePublished` is the same instant as the feed (all published in -08:00, e.g. `2026-12-25T01:53:11-08:00`), and `lengthSeconds` is 30 / 37 / 45 / 42 / 60.

**2. Pinned first comment with the بصائر link.** All five: one pinned comment by @سرالإشراق, `Pinned by` visible, link card to `gadedhayatak.ai.studio`, each written as a question or a small experiment that points at the film.

**3. Count.** Five today, above the floor of three.

**4. The cover - this is the one difference, stated exactly.** Each cover is a designed image and different from the others; four carry a yellow line and one carries white type. **But only one of the five carries the film's own title.** `IQUNWqtMRWs` is exact («لسه مستني؟»). The other four carry a hook line instead: `GSng1I45mKM` shows «ماسك في إيه؟» against the title «إمبارح كنت ماسك في حاجة… النهاردة مش موجودة»; `wR_EIlClvrg` shows «لسه فاكرها؟»; `IxK5k-wqTFg` shows «الغيظ في إيدك» against a title about «من يسحب خيوطك»; and `sfQSJz8ehJA` shows «مين اللي بيتحكم؟» where the title says «مين اللي بيتحرك؟» - white type, not yellow. Sheets and full-size covers kept in `evidence/2026-12-25/covers/`.

This is recorded as measured, not scored: the covers are designed and on-brand, so it may be that the hook line is the intent for these and the rule as I wrote it ("carries the film's own title") is too literal. It is the parent's call which of the two is wrong.

### 25 Dec 2026 23:50 Cairo - the look gate, built and checked against the spec's own numbers

Parent, 25 Dec 23:46, three things.

**1. The cover rule is corrected: the hook line is right.** The film's title on a cover only repeats the text beside it in the grid; the hook is what stops the thumb. The rule from now on is **a line from the film, shorter and stronger than the title, in yellow**. One accent across the day's set: four yellow and one white reads as a mistake in the grid, not a choice, so the white cover on `sfQSJz8ehJA` is an open fix item.

**2. A film was deleted on the owner's order and the reason was the look, not the words.** التوبة (`7aooOusMaeI`, 25 Dec, deleted): «مش حلو خالص ولا يناسب ستايل القناة والجرافكس وحش جدا» - 21:13. The channel is cinematic photography or 3D; that film was flat vector drawn in code (black silhouette, orange gradient, a bare sun circle). Two films passed this layer at 76.4 and 76.2 that same day and one of them was gone within the hour: **the gate measured pacing and hook and did not measure whether the look belongs to the channel.** That gap is what the spec closes.

**3. `look-gate.py`, built on the spec.** Spec taken from `skills/sir-al-ishraq-look/SKILL.md` on main, kept at `specs/sir-al-ishraq-look.md`, md5 `b02bca5a3fbe08d446645b39c94a6ba1`, 27,981 bytes. The script measures the items the spec made measurable and prints the rest as eye checks; it never invents a number for texture, because the spec says there is no working metric for it yet.

**Validated against the spec's own table** - the spec measured the channel's covers, and the script reproduces every row to the decimal:

| film | spec mean luma / black | look-gate |
|---|---|---|
| `wR_EIlClvrg` | 5.8% / 84.8% | 5.8% / 84.8% |
| `IQUNWqtMRWs` | 6.9% / 75.7% | 6.9% / 75.7% |
| `IxK5k-wqTFg` | 13.5% / 63.3% | 13.5% / 63.3% |
| `GSng1I45mKM` | 17.2% / 41.9% | 17.2% / 41.9% |
| `sfQSJz8ehJA` | 42.8% / 1.1% | 42.8% / 1.1% |

Exit codes: 0 all measurable items pass, 1 a measurable item fails, 2 could not run. Tested all three: `wR_EIlClvrg` passes (0); `sfQSJz8ehJA` fails L-4 on both counters (1); a synthetic frame drawn in the rejected film's own language - orange two-colour gradient, black silhouette, bare sun circle - fails at 31.7% luma and 11.5% black (1); a missing file returns 2 and is never a pass.

**Order of gates for this channel:** a سر الإشراق film passes the look gate before it passes this layer's gate, at the parent's instruction. Both wake prompts now carry it, and the nightly check runs the look gate on the day's published films so a film that slipped through is still measured after the fact.

**Freeze recorded:** no new publishing on سر الإشراق until Moaz answers about the style of the two films still live. A new film during the freeze is reported as a difference, not treated as a routine publish.

### 26 Dec 2026 12:03 Cairo - a new Closa film went up: `shpOa5-1VXE`

**`shpOa5-1VXE`** - «اللي بيسكت مش العميل… إنت اللي سكتّ» - published **2026-12-26T09:42:32Z (11:42 Cairo)**, **42 s**, read from its live page (`datePublished` `2026-12-26T01:42:32-08:00`, `lengthSeconds` 42) and agreeing with the feed. Its `updated` is one minute later, 09:43:32Z.

**It was published without passing this gate, and no file reached /downloads for it.** This layer saw it first from the feed, after publication, as it now will for every film: the producer has its own gate and films do not pass through here first. No score is carried onto it from any earlier upload, and no verdict is recorded beyond this line.

Cover `maxres` recorded at first sight: sha256 prefix `60300ed2acecca74`, 148,068 bytes.

### 26 Dec 2026 12:05 Cairo - correction: `shpOa5-1VXE` was owner-approved, not a miss

Parent, 26 Dec 12:03: the film did not skip this layer's gate by accident. **It was shown to Moaz himself and he approved it** - three films went to him on Telegram and he answered «زى الفل» and «تمام». The approval came from the owner, not from a number.

So the line above is corrected: **owner-approved**, with its lane score recorded beside it as reference, not as a verdict. This is **v15, score 52.5** - under 75, published on the owner's decision.

**Coming today, same approval:** v16 at 12:45 and v17 at 13:45. Their lane scores: **v16 56.0**, **v17 54.8**. All three sit under 75 and all three went out on the owner's word. On v16 the analyzer itself wrote that the shortfall sits in the motion proxies, not in the film.

**The rule from here:** a Closa film the owner has OK'd is recorded as **owner-approved**, with its score beside it as reference and never as the thing that decides. **A film that has not been put in front of him is the one that stops at the gate.** Recording a score next to an approved film is right; treating that score as the reason it went out is not.

**And the look gate is سر الإشراق only.** Closa's style is the generated character, and the house-look spec is not applied to it.

### 26 Dec 2026 13:03 Cairo - `dcAwHQXY2qU` (v16), owner-approved

**`dcAwHQXY2qU`** - «اللي بيدّي خصم بيقول للعميل: السعر كان مبالغ» - published **2026-12-26T10:50:16Z (12:50 Cairo)**, **48 s** (page `datePublished` `2026-12-26T02:50:16-08:00`, `lengthSeconds` 48).

**owner-approved** - shown to Moaz with the others and approved. Lane score **v16 56.0**, recorded beside it **as reference, not as the verdict**: under 75 does not make an approved film a fault, and the analyzer's own note on this film was that the shortfall sits in the motion proxies, not in the film. No file reached /downloads and this layer did not gate it.

### 26 Dec 2026 14:03 Cairo - `j3woRb-e42Y` (v17), owner-approved

**`j3woRb-e42Y`** - «اللي بيبيع أمان مش منتج: الاعتراض مش بيترد، بيختفي» - published **2026-12-26T11:50:13Z (13:50 Cairo)**, **43 s** (page `datePublished` `2026-12-26T03:50:13-08:00`, `lengthSeconds` 43).

**owner-approved** with the same approval as v15 and v16. Lane score **v17 54.8**, recorded as reference and not as the verdict. No file reached /downloads and this layer did not gate it.

**The day's Closa set so far:** v15 `shpOa5-1VXE` 11:42 (42 s, 52.5) · v16 `dcAwHQXY2qU` 12:50 (48 s, 56.0) · v17 `j3woRb-e42Y` 13:50 (43 s, 54.8). All three owner-approved, all three under 75, all three published on his word.

### 26 Dec 2026 17:05 Cairo - two more Closa films, approval not yet relayed

- **`ek5wzSzI2L0`** - «إنت مش غالي… إنت بعيد» - published **2026-12-26T14:23:14Z (16:23 Cairo)**, **58 s** (page `datePublished` `2026-12-26T06:23:14-08:00`, `lengthSeconds` 58).
- **`d1y2SbpQIvw`** - «إنت مش ضعيف في البيع… إنت واقف في سوق مش جعان» - published **2026-12-26T14:59:29Z (16:59 Cairo)**, **54 s** (page `2026-12-26T06:59:29-08:00`, 54).

Both read from their live pages and agreeing with the feed. **No approval has been relayed for either, and no lane score either**, so they are recorded as published facts only - not as owner-approved and not as a miss. The distinction matters: a film the owner has not been shown is the case that stops at the gate, and only the parent can say which these are.

**Closa, 26 Dec so far:** v15 `shpOa5-1VXE` 11:42 (42 s, 52.5, owner-approved) · v16 `dcAwHQXY2qU` 12:50 (48 s, 56.0, owner-approved) · v17 `j3woRb-e42Y` 13:50 (43 s, 54.8, owner-approved) · `ek5wzSzI2L0` 16:23 (58 s) · `d1y2SbpQIvw` 16:59 (54 s).

### 26 Dec 2026 17:10 Cairo - `owner-instructed`, not `owner-approved`, and a new row: the caption must match its shot

**Correction to the entry above.** `ek5wzSzI2L0` and `d1y2SbpQIvw` are **owner-instructed**, not owner-approved. They come from the Hormozi plan Moaz himself ordered («عايزك تبتدى تعمل فيديوهات من الموقع من قسم اليكس هورموزي»), so the publishing authority is his work order, not his having seen and approved these two films. The difference is kept because it decides what a fault means: an approved film carries his judgement, an instructed film carries his instruction and still owes the standard. Lane scores: **ek5wzSzI2L0 52.0**, **d1y2SbpQIvw 57.9**.

**`d1y2SbpQIvw` is coming down today.** The caption «ومياه في يوم برد» sat over a sunlit shot of people, and the shot that belonged to it began **1.2 s later**. It is minutes old and nobody has watched it, so the correction is cheaper than leaving it. A corrected version will publish under a new link. This is the third time this fault class has been caught after publication.

**New row: caption-to-shot.** Parent's instruction - for every caption, the shot underneath must show the same moment from its first frame to its last. Built as `caption-shot.py`, a pre-gate check like the look gate.

- **Measured:** for every cue, whether a shot boundary falls inside the cue's opening window (default 1.5 s), on downscaled greyscale frame differences with a cut threshold of 12.0. A caption that arrives before its shot appears as a cut just after the cue starts.
- **Not measured, and said so in the output:** whether the words describe the picture. No metric here reads meaning. A winter caption over a sunny shot with no cut in its window passes this check, so the cue text is printed beside a frame strip per cue (`--sheets`) for the eye comparison that stays a real check.
- **Tested on a synthetic film built for the purpose** - a warm shot for 3 s, a hard cut, a cool shot for 3 s: cues aligned to the cut give exit 0; the same film with the second cue starting 1.8 s, i.e. **1.22 s before its shot**, gives exit 1 and names the offset; a missing file gives exit 2 and is never a pass. The flagged offset reproduces the real fault's 1.2 s.
- **Not yet run on a real film:** no delivered film has arrived in /downloads since the check was built, and yt-dlp cannot fetch a published one from this box. It runs on the next film delivered here, and its false-positive rate on real cuts is the number to watch before it becomes a hard gate row.

The row is deliberately a flag, not a refusal, on its own: a cut 1.2 s into a caption is also what a fast-cut film looks like, and a rule that refuses good films has already been the bigger fault twice.

### 26 Dec 2026 18:05 Cairo - three more Closa films, and the takedown confirmed

- **`avzR9aLjZ7A`** - «إنت مش ضعيف في البيع… إنت واقف في سوق مش جعان» - **2026-12-26T15:08:52Z (17:08 Cairo)**, **54 s**. This is the corrected version of `d1y2SbpQIvw`, same title, new link, as the parent said it would be.
- **`oqJwhnl1Cmg`** - «الخصم بيقول للعميل إن سعرك الأول كان كدب» - **15:33:16Z (17:33)**, **52 s**.
- **`_miVk-qeep8`** - «العميل اللي دفع قليل بيدفعك إنت التمن» - **15:43:38Z (17:43)**, **56 s**.

All three read from their live pages, agreeing with the feed.

**The takedown is done:** `d1y2SbpQIvw` answers **404** on YouTube's oembed endpoint, so it is off the channel, and `avzR9aLjZ7A` is up in its place. No approval or lane score has been relayed for the three new films, so they are recorded as published facts, not as approved.

**Tool gap found and closed:** a takedown leaves no trace in the feed - the entry simply stops appearing - so the snapshot could not have shown it. `public-snapshot.py` now takes `--check-live N`, asks YouTube's oembed endpoint about the N newest stored films and reports any that answer 404 as TAKEN DOWN, and any other answer as "not a verdict" rather than a pass.

### 26 Dec 2026 23:32 Cairo - nightly check: two بصائر films, three differences

**Closa:** no publish since 17:43 (`_miVk-qeep8`). Nothing changed on the twelve newest films, and every one of the eight newest answers on the liveness check.

**بصائر published two:**

| film | publish UTC | Cairo | length | title |
|---|---|---|---|---|
| `3B0p7A8yxy4` | 2026-12-26T15:00:02Z | 17:00 | 54 s | لما محدش شايفك… بتعمل إيه؟ |
| `Jda7fhclQdY` | 19:00:29Z | 21:00 | 53 s | الباب اللي فتحه ربنا… وانت قافله بإيدك؟ |

Both pass the first check (page `datePublished` is the same instant as the feed - `07:00:02-08:00` and `11:00:29-08:00` - and `lengthSeconds` 54 and 53) and the third (one pinned comment by @سرالإشراق with the `gadedhayatak.ai.studio` link, each written as a question).

**Difference 1 - the count is two, under the floor of three.** Whether the cause is production or permissions is not visible from the page; it is the parent's to say.

**Difference 2 - both went up during the freeze.** The freeze recorded on 25 Dec 23:46 was that no new film publishes on this channel until Moaz answers about the style of the two films still live. Two published today. Either the freeze was lifted without this layer being told, or it was not honoured. Recorded as fact, not as a fault, because only the parent knows which.

**Difference 3 - the accent is not one accent.** `3B0p7A8yxy4` carries the yellow hook «لما محدش شايفك؟». `Jda7fhclQdY` carries the ayah «قُلْ يَا عِبَادِيَ…» in white/silver over the scene, with no yellow hook line at all. That is the white-among-yellow that reads as a mistake in the grid, and it is the same shape as `sfQSJz8ehJA` yesterday.

**Look gate on both covers:** `3B0p7A8yxy4` 10.1% luma / 65.0% black, `Jda7fhclQdY` 11.4% / 68.3% - both inside the ceiling, both on the channel's measured range. Covers and the sheet kept in `evidence/2026-12-26/covers/`.

### 26 Dec 2026 23:55 Cairo - corrections to the 23:32 entry, from the parent

**1. The freeze was not in force, and there was no breach.** The parent, 23:32: the freeze was lifted by his own decision today at 14:47, and what it had covered was the flat vector art he had rejected, not the channel. So the two بصائر films published today did not break a freeze. There is no incident and no violation; the gap was his in not telling this layer. The 23:32 sentence "either the freeze was lifted without this layer being told, or it was not honoured" is withdrawn, and the freeze step is out of the nightly wake prompt. Recorded as the tenth lesson: a process state the parent relayed is a dated fact to re-check, not a standing condition to keep reporting.

**2. The count of two was permissions, not production.** The parent, 23:32: the 12:15 slot was lost, the stock was ready, and tomorrow has three slots. The 23:32 line that left the cause open is closed.

**3. The accent, measured: the spec does not set one for covers.** The 23:32 line called `3B0p7A8yxy4`'s hook «لما محدش شايفك؟» yellow. It is **white**: in its cover's text band 90.8% of the bright pixels are near-white and 0.0% are within 80 of `#e8b02c`; `Jda7fhclQdY`'s ayah «قُلْ يَا عِبَادِيَ…» is white too. The day split by channel, not at random: the seven Closa films carry amber hooks (40-62% amber among the bright pixels of their text bands), the two بصائر films white.

What the spec actually says (`specs/sir-al-ishraq-look.md`, md5 `b02bca5a3fbe08d446645b39c94a6ba1`): §4 fixes the accent as amber `#e8b02c` with "one accent in the film, not more" and the accent at ≤15% of the frame; §5 التباين says the text is **either** white `#f7f7f7` on a dark box **or** amber `#e8b02c` on a dark field. Both are allowed. Nothing in the spec says the cover hook must be amber, and nothing sets one accent across a set or across a day. So today's two films do not break the spec: the rule is the parent's own from 25 Dec 23:46, and by that rule the two white covers are the ones that differ.

Precedent in work the owner approved, measured the same way: amber hooks on `IQUNWqtMRWs` (98.2%), `GSng1I45mKM` (98.3%), `wR_EIlClvrg` (97.0%), `IxK5k-wqTFg` (amber on its hq cover, maxres answers 404); white on `X07tgIApWbc`, `QG1ChfUcAXE` (the spec's own `#f7f7f7` row), `sfQSJz8ehJA` (89.0%). Both colours already sit in the approved corpus, so the corpus cannot settle the question either - it is a decision for the parent to write into the spec or into the house rules, not something this layer infers.

Sheets: `evidence/2026-12-26/covers/approved-accent-sheet.png` (the approved films, text band boxed) and `today-set-sheet.png` (today's nine).

### 26 Dec 2026 23:40 Cairo - the cover rule is written, and the corpus does not split the way the ruling assumes

**The parent ruled at 23:34 and the clause is now in the spec.** `specs/sir-al-ishraq-look.md` §4, md5 **`db58c06002c0423b41f77b752b653b1f`** (29,574 bytes, was 27,981):

1. A hook or question on the cover is amber `#e8b02c`.
2. Quranic text is white `#f7f7f7` and never amber.
3. One accent per film, and the cover follows the film's accent - no amber cover on a white film.
4. The accent stays at or under 15% of the frame, unchanged.

**The tool: `cover-hook.py`, md5 `962a896bd51aeda879a5f32f7d685887`, 4,676 bytes.** It crops the 9:16 centre, looks only in the two bands §5 allows for cover text (top 8-25%, bottom 85-99%), keeps bright pixels that sit on an edge so a sun disc or a lit wall is not read as type, and reports the share within 80 of `#e8b02c` against the share with every channel above 200. Exit 0 the dominant colour matches `--expect`, 1 it differs, 2 could not classify - never a pass. Tested before use: amber on `IQUNWqtMRWs` 92.3%, `GSng1I45mKM` 93.3%, `wR_EIlClvrg` 86.2%; white on `3B0p7A8yxy4` 74.1%, `X07tgIApWbc` 57.5%, `sfQSJz8ehJA` 72.4%; exit 2 on `Jda7fhclQdY` and `QG1ChfUcAXE`, whose text sits in-frame rather than in a cover band, and on a missing file. It reads colour only; whether the text is Quranic or a hook stays an eye check.

**The correction the ruling needs, stated once:** the corpus does not divide into "ayah cards white, question hooks amber". Three published covers in §1.3 carry **white question hooks** - `X07tgIApWbc` «بتتعب على إيه؟», `QG1ChfUcAXE` «الطريق معوّج؟ ولا عينك اتعودت؟», `sfQSJz8ehJA` «مين اللي يتحكم؟ الشمس ولا الأرض؟» - against four amber ones (`IQUNWqtMRWs`, `GSng1I45mKM`, `wR_EIlClvrg`, `IxK5k-wqTFg`). The only ayah card in the corpus is `Jda7fhclQdY`, whose text is white and in-frame. So clause 1 is a new rule rather than a codification, and those three covers are non-conforming against it. They are approved films that predate the rule: recorded as approved, left untouched, and the clause governs covers from 26 December 2026 forward, as the clause itself says.

`3B0p7A8yxy4` stays the day's outlier, recorded as a difference and not a fault, not re-uploaded.

### 26 Dec 2026 23:45 Cairo - the clause is reworded, the repo change is committed, the push has no credentials

**The parent corrected the derivation at 23:37 and the clause now says it:** a new rule, not a codification; the reason is internal consistency (§4 already fixes the film's accent as amber, so a white cover on an amber film contradicts its own film), not which colour was more common; the three white covers in the corpus are named as pre-rule precedent. Wording that read as "a rule was already working" is out. `IxK5k-wqTFg` is marked in §1.3 as deleted by the owner, kept as a colour reference only and no longer an example.

**The spec:** `specs/sir-al-ishraq-look.md` md5 **`6ea98883ef0ea680862b0d751a229ddf`** (30,411 bytes), identical to the repo's `skills/sir-al-ishraq-look/SKILL.md`. The canonical copy had drifted behind the repo by one paragraph (the re-measure note and `references/measure_frames.py`); that paragraph is now in both, so the two files match byte for byte.

**The repo change is committed, not pushed.** Fresh clone at `14ab9c1`, branch `spec/cover-accent-rule`, commit **`3b5219e308252c5280059eba9bcf794bf5e9ba3b`**, with `build/regen.py` output (manifest digest `26b15d1b` → `56c8421a`, rules and stats digests moved with it, nothing else changed). Checks run before the commit, all exit 0: manifest (433 files match), pipeline (17 stages, 12 gates), index maps, skill roots, stats inputs-only, spec glyphs, studio doctor, titan brief, `check_package.py` on the zipped tree (689 files, every imported module present), and `studio demo --lang en` whose gate verdict then passed `make_stats --gate-json --check` clean. The demo gate's own FAILs are the committed baseline, not this change.

**The push is blocked:** no credential exists in this sandbox - no SSH key, no token in the environment, `gh` is not logged in, `git push --dry-run` answers "could not read Username for 'https://github.com'". The commit is therefore handed over as a patch (`/downloads/0001-sir-al-ishraq-look-the-cover-follows-its-film-s-accent.patch`) and the branch stays in `/workspace/wow-push`. A token is a persistent secret and cannot be sent through a chat message; the push needs either a machine that holds the credential or a route the parent arranges.

### 26 Dec 2026 23:44 Cairo - the clause is on main, verified from GitHub, not from the report

The parent pushed the branch. Verified here from GitHub's own API and from the raw file on main, not from the message:

- `studio-stick-man-wow` main = **`35164895e7cd4f9067a46f9f21560afa7250b1db`**, commit message "sir-al-ishraq-look: the cover follows its film's accent, ruled 26 December 2026", committed 2026-12-26T21:40:35Z (23:40 Cairo).
- `skills/sir-al-ishraq-look/SKILL.md` on main = **`6ea98883ef0ea680862b0d751a229ddf`**, 30,411 bytes - the same file this layer holds, byte for byte, and the cover clause and the "deleted by the owner, colour reference only" note on `IxK5k-wqTFg` are both in it.
- CI run **`52012711370`**: completed, **success**, head sha `3516489`. No regen repair commit, so the manifest, rules and stats arrived current in the same commit (digest `26b15d1b` → `56c8421a`); counts unchanged at 173 skills and 478 rules, which is right: the clause is skill text, not a new threshold rule.

The patch this layer handed over (`595e9c7470643aa4effeee0445c894a1`) and the branch in `/workspace/wow-push` are now redundant for delivery and stay only as the local record.

### 27 Dec 2026 08:09 Cairo - the Closa RSS feed is down; the playlist page is the route that works

Three consecutive hourly reads of `https://www.youtube.com/feeds/videos.xml?channel_id=UCyzLZqOcqgUybgZBhXvBaSg` answered **HTTP 503** (06:08, 07:08, 08:08 Cairo), so the snapshot tool cannot read the feed at all. The fallback in the hourly wake works: the uploads playlist `list=UUyzLZqOcqgUybgZBhXvBaSg`, read as text in the cloud browser, still shows **53 videos** and the newest upload unchanged at `_miVk-qeep8` (17:43 Cairo on 26 Dec). No film has published since.

Two limits travel with that route, and both are why the feed stays the primary: the playlist gives **relative** ages ("14h ago"), which are a window and not a publish time, and it does not carry the feed's own `<published>` or `<updated>`, so a metadata change cannot be told from a settled one there. Until the feed answers, a publish found on the playlist is opened on its own watch page for `datePublished` and `lengthSeconds` before it is recorded - the page is the exact time, not the playlist.

### 27 Dec 2026 11:10 Cairo - new Closa film zsUs4GReflA, and its cover is the first to fail the new clause

| film | publish UTC | Cairo | length | title |
|---|---|---|---|---|
| `zsUs4GReflA` | 2026-12-27T08:58:41Z | 10:58 | 60 s | مية محاولة كل يوم لمية يوم |

Read from the feed's own `<published>` and from the live page, which agrees: `datePublished` `2026-12-27T00:58:41-08:00`, `lengthSeconds` 60. The feed had answered **503 for four consecutive hours** (06:08-09:08) and recovered by 10:09.

**The cover is a difference, and it is the first cover measured under the clause written yesterday.** `cover-hook.py` cannot classify it (exit 2: the top band is 26.1% amber, 3.4% white, 70.5% neither, which is scene light, not type), and the eye check says why: the cover carries **«زوّد اللي نجح» in white**, sitting in the middle of the frame at roughly 60% of the height, with no amber hook line anywhere. Two rules are against it - the 26 December cover clause (a hook on the cover is amber) and §5's placement, which puts cover text in a top band at 10-23% or a bottom band at 88-97% and says explicitly not in the middle.

It is recorded as a difference on the cover, not a fault on the film: nothing here reads the film, and a cover is changed without touching the film. The cover is kept at `evidence/2026-12-27/covers/zsUs4GReflA.jpg`, md5 `6b2a78b505f53838d05c7d4a8f31a181`.

**Length is not a fault.** 60 s looks long against the 11-18 s sales band in the old bible, but the gate of record's own header records that Closa publishes 11 s to 1:11 and that the per-channel band was dropped because no band fitted both channels. 60 s sits inside what the channel actually publishes.

### 27 Dec 2026 11:12 Cairo - correction: there is no cover on zsUs4GReflA, and the cover clause does not reach an auto frame

The parent, 11:11: the image on `zsUs4GReflA` is **not a cover**. YouTube generated it from the film itself, because **custom-thumbnail upload is locked on the channel until Moaz completes a one-time verification**. The white text «زوّد اللي نجح» is the film's caption at that moment, not cover text.

**Withdrawn:** the 11:10 line that called it a difference against the 26 December cover clause and against §5's placement. The clause governs a **cover that was uploaded**, and none was. What is recorded instead is a state: **cover deferred - the channel is locked on verification**. A film that publishes without a custom cover is deferred, not in breach, until that verification happens; after it, the uploaded cover is taken and measured by `cover-hook.py` as normal.

**Kept, because it is useful:** the auto frame landed on a good frame - the face centred, the caption legible, the light and mood right. That is not luck: these films open on a clean frame, so while thumbnails are locked the automatic frame is an acceptable fallback rather than a hole in the grid.

Length stays as recorded: 60 s is inside the 11 s to 1:11 the channel actually publishes, and the gate of record carries no band.

### 27 Dec 2026 12:10 Cairo - second Closa film today: DBMnMD60l7o

| film | publish UTC | Cairo | length | title |
|---|---|---|---|---|
| `DBMnMD60l7o` | 2026-12-27T09:49:45Z | 11:49 | 50 s | عندك متابعين ومفيش مبيعات؟ |

The feed's `<published>` and the page's own `datePublished` (`2026-12-27T01:49:45-08:00`) and `lengthSeconds` 50 agree.

**Cover deferred, not measured.** The image is YouTube's automatic frame again - the 9:16 centre strip with the blurred flanks, which is what a vertical film looks like on a 16:9 canvas, not an uploaded cover - and the channel stays locked on thumbnail upload until the owner's one-time verification. This one happens to carry **amber** caption text («ويفتح شهيتك على الأكل اللي بيتدفع فيه») where yesterday's auto frame carried white, which is worth knowing but is not a cover measurement: both are captions from their own films, not chosen cover text. Kept at `evidence/2026-12-27/covers/DBMnMD60l7o.jpg`, md5 `146968ab01f7b425a33b5d5765f60494`.

Two films on the channel today so far: 10:58 and 11:49.

### 27 Dec 2026 23:33 Cairo - nightly check: four films, and both بصائر covers carry white hooks

**Closa, two:**

| film | publish UTC | Cairo | length | title |
|---|---|---|---|---|
| `zsUs4GReflA` | 2026-12-27T08:58:41Z | 10:58 | 60 s | مية محاولة كل يوم لمية يوم |
| `DBMnMD60l7o` | 2026-12-27T09:49:45Z | 11:49 | 50 s | عندك متابعين ومفيش مبيعات؟ |

Both pages agree with the feed: `datePublished` 00:58:41-08:00 and 01:49:45-08:00, `lengthSeconds` 60 and 50. Covers are **deferred** - YouTube's automatic frame on both, no uploaded cover, the channel locked on thumbnail upload until the owner verifies once.

**بصائر, two:**

| film | publish UTC | Cairo | length | title |
|---|---|---|---|---|
| `Hqxv6N6Gsog` | 2026-12-27T10:15:06Z | 12:15 | 32 s | بتسكت عن حق حد؟ ده مش أدب |
| `4Tq5qUpGEAw` | 2026-12-27T15:00:05Z | 17:00 | 35 s | الكلام في الناس؟ آية واحدة تغير إحساسك |

**Look gate on both بصائر covers: pass on the measurable items.** `Hqxv6N6Gsog` mean luma 5.8%, black 85.8%, accent 0.0%; `4Tq5qUpGEAw` 8.2%, 70.9%, 0.0%. Both inside the ceiling, both on the channel's measured range. Covers kept: `evidence/2026-12-27/covers/Hqxv6N6Gsog.jpg` md5 `d78ba2fb8fd3cf52fe5520bf62af7d49`, `4Tq5qUpGEAw.jpg` md5 `e02433c55ad8e5afdca3ab0d09663de7`.

**Both بصائر covers carry a white question hook, which the 26 December clause puts at amber.** These are designed covers, not auto frames - the 16:9 black field with the film frame centred and the hook set below it. Measured on the hook band: `Hqxv6N6Gsog` «بتسكت عن حق حد؟» amber 0.0% / white 76.6%; `4Tq5qUpGEAw` «الكلام في الناس؟» amber 0.0% / white 74.3%. Placement is right (bottom band), colour is not. Named as differences, not faults. The pattern is now four for four on this channel: `3B0p7A8yxy4`, `Jda7fhclQdY`, and today's two are all white, so if the ayah channel is white by design that is the parent's to say and the clause needs the exception written into it.

**Pinned comment with the site link: present on both بصائر films**, by @سرالإشراق, each written as a question and each carrying `gadedhayatak.ai.studio`. On Closa the two films carry no pinned comment: `DBMnMD60l7o` has one viewer comment and `zsUs4GReflA` has none. This check has been applied to بصائر films; whether Closa films are meant to carry it too is the parent's to say.

**The count is four, above the floor of three.** No shortfall to explain.

**Tooling note:** `public-snapshot.py` reported `uv0YSWHDQ_M` and `RNfu82sTp6k` as NEW in the Closa window, both published 23 December. Both are already in this ledger (17:08 and 18:04 Cairo that day), so the stored state had lost them rather than the channel republishing; not a difference, but the state file is thinner than the ledger and should be rebuilt from it when convenient.

Backup: `/workspace/review-backup-2026-12-27.zip`, md5 `04ed704520fa64d22f859b0cd64d388e`, 7,897,071 bytes.

### 28 Dec 2026 00:40 Cairo - the cover was the wrong shape, and the gate could not see it

The parent looked at the two بصائر covers himself and named a bigger fault than the hook colour: **the size.** Both were 1280x720 (16:9) with the vertical film crammed into the middle and the rest black - `Hqxv6N6Gsog` 85.8% black, `4Tq5qUpGEAw` 70.9% - so the grid showed a small film floating in a black box. And the gate passed them, which is the worse half: `look-gate.py --cover` silently cropped the centre 9:16 band and measured that, so a wrongly shaped cover could never fail.

**The gate is fixed and tested.** `look-gate.py` md5 **`cfead1745c26560ff8247647756756e1`** now carries two new rows before the brightness rows:

- `cover_geometry`: the cover must be 1080x1920 (9:16, ratio 0.5625 within 0.5%); a 16:9 cover fails and says its size.
- `cover_padded`: a uniform dark bar wider than 5% of any edge is padding, and the image must fill the frame cropped rather than padded.
- Brightness, black and accent are now measured **on the whole image** when it is 9:16; on a wrongly shaped cover they are still measured on the centre band, and the row says so rather than pretending.

Tested before use: `Hqxv6N6Gsog` exit 1 (geometry plus two padded bars), `4Tq5qUpGEAw` exit 1 (geometry plus one bar), a 1080x1920 crop of `4Tq5qUpGEAw` exit 0 (luma 8.2%, black 70.8%, no fails), the same crop letterboxed into a 1080x1920 canvas exit 1 with 20.1% and 22.0% bars top and bottom. The old 16:9 covers on the channel are all now non-conforming, which is the correct reading of the rule rather than a new fault of theirs.

**The hook colour is settled the other way and the clause is amended.** `specs/sir-al-ishraq-look.md` md5 **`4cd220eeef30514d8c388ddd6ab8e951`** (30,518 bytes): the hook on a سر الإشراق cover is **white `#f7f7f7`**, the amber `#e8b02c` is reserved for the accent inside the film, and the cover is 1080x1920 with the image filling the frame and the hook in the lower third. The 26 December clause was built on a corpus reading that divided 4/3; the design settled it, so today's two white hooks are **not** differences and the entry above that named them is withdrawn on that point.

**Pinned comment scope:** بصائر only (parent, 27 Dec 23:34). Closa's description closes with the invitation and carries no comment link, so the two Closa films having no pinned comment is not a difference at all.

**The state bug, found and fixed.** `public-snapshot.py` rebuilt the state file from only the fetched window, so every video that scrolled out of it was forgotten; a later, wider read then reported old films as NEW - `uv0YSWHDQ_M` and `RNfu82sTp6k` (23 Dec, already in this ledger) and then `loyuq8N8qXk`, `7LVDLTq3AIc`, `SQDT4G5KVIU` on Closa and `X07tgIApWbc`, `QG1ChfUcAXE`, `raa8TKoY2QY` on بصائر. The state is cumulative now (`new = dict(old)` before merging the window); both files were rebuilt by a wide read, hold 15 videos each, and a second wide read reports nothing. `public-snapshot.py` md5 `2887a008aac146cb4d81f2c66c2e7097`.

Bible §13.1 carries the two rulings; the three wake prompts now run the geometry check before the colour check, and the nightly's comment step is marked بصائر only.

### 28 Dec 2026 05:16 Cairo - a fifth film on 27 Dec that the feed did not carry last night

| film | publish UTC | Cairo | length | title |
|---|---|---|---|---|
| `kAJ7MR6KF-4` | 2026-12-27T10:15:58Z | 12:15 | 48 s | مفيش طريقة خامسة في التسويق |

Read from the playlist (RSS answered 503 again) and from the live page: `datePublished` and `uploadDate` both `2026-12-27T02:15:58-08:00`, `lengthSeconds` 48. It sits first in the channel's uploads, above `DBMnMD60l7o`.

**It was not in the feed at 23:30 last night.** The nightly's Closa read reported no new film then, and this one carries a publish time of 12:15 that day, so the feed's window did not carry it at 23:30 - the page's own `datePublished` is the exact source and it says 12:15. The count for 27 December is therefore **five**, not four: `zsUs4GReflA`, `DBMnMD60l7o`, `kAJ7MR6KF-4` on Closa and `Hqxv6N6Gsog`, `4Tq5qUpGEAw` on بصائر. Still above the floor of three, so nothing to explain, but the nightly's line is corrected.

**Its cover cannot be measured yet:** `maxresdefault` answers with YouTube's 120x90 placeholder (1,097 bytes, md5 `e2ddfee11ae7edcae257da47f3a78a70`), so there is no full-size thumbnail to judge. Not a pass and not a fault - no measurement.

**And a correction to what this layer said at 00:40 about published covers.** A served maxres is not proof of the uploaded cover's shape: for a vertical film YouTube renders its own 16:9 thumbnail, and its padding is a **blurred copy** of the frame, not flat black. That distinction is what separates the two cases seen so far - the بصائر covers have **flat black flanks**, which is an uploaded 16:9 cover, while the Closa ones have **blurred flanks**, which is YouTube's automatic frame. So the geometry fail is right for بصائر and cannot be read from a maxres on Closa; the binding check is the one on the delivered file, before upload, which is where the gate now runs it.

### 28 Dec 2026 05:19 Cairo - `datePublished` is the upload time, and kAJ7MR6KF-4 is Private: the count is four

The parent, 05:18: `datePublished` is **not** the publish time. It is stamped at upload and it stays put when a film is scheduled or left private. `kAJ7MR6KF-4` has been **Private** since upload, showing the Private badge, no views and "17h ago" on its own page. **The count for 27 December is four**, not five, until that film goes public at 06:00; if it does, it is five and it is the first film of the test cohort, and if it does not, it is four and there is no test.

Read on the page itself at 05:18 and it says the same thing: the badges are `Private`, `Private`, `Dec 27, 2026`, the body text carries "Private", while `playabilityStatus.status` is **`OK`** and `publishDate` and `uploadDate` are both `2026-12-27T02:15:58-08:00`. So the three traps are confirmed together: the date is the upload, `playabilityStatus: OK` means the player can play it for this viewer, and zero views proves nothing because the owner can watch a private film.

**The rule from here, and it goes into both watches: a film has published when its own page shows no Private and no Scheduled state** - the badge text is the test. Nothing is counted, and nothing is called a difference, on a date alone.

**Also kept, because the parent confirmed it:** a served maxres is not evidence of the uploaded cover's shape. Blurred flanks are YouTube's own rendering of a vertical film; flat black flanks are an uploaded 16:9 cover. The binding cover check is on the delivered file before upload.

### 28 Dec 2026 06:16 Cairo - kAJ7MR6KF-4 went public at 06:00:15: first film of the test cohort

| film | publish UTC | Cairo | length | title |
|---|---|---|---|---|
| `kAJ7MR6KF-4` | 2026-12-28T04:00:15Z | 06:00:15 | 48 s | مفيش طريقة خامسة في التسويق |

**Public, confirmed by the badge and not by a date.** The page's badges are now `AI` and `AI` - no **Private** and no **Scheduled** - so it has published, and the feed's own `<published>` agrees: `2026-12-28T04:00:15+00:00`. It counts for **28 December**, not the 27th, so 27 December stays at four and today is at one. Per the parent it is the **first film of the test cohort**.

**A refinement to the rule, measured here:** while it was private the page's `publishDate` and `uploadDate` both read `2026-12-27T02:15:58-08:00`; now they both read `2026-12-27T20:00:15-08:00`, which is the publish moment. So the date does move when a film publishes - what it cannot do is tell you anything **before** that, which is why the badge is the test and the date is only corroboration afterwards.

**Cover deferred.** The maxres is YouTube's automatic frame again - the blurred mirrored flanks, the caption «مش محتاج طريقة جديدة» white over the image - so no uploaded cover was used and there is nothing to measure. Kept at `evidence/2026-12-28/covers/kAJ7MR6KF-4.jpg`.

Views 0 at the moment of reading, one minute after publish, which means nothing either way.

### 28 Dec 2026 08:17 Cairo - a new upload that is still Private, and the playlist is not a publish list

| film | upload UTC | Cairo | length | title | state |
|---|---|---|---|---|---|
| `kIloQ9hudCM` | 2026-12-27T22:01:48Z | 08:01 | 21 s | اللي بيسأل بيبيع واللي بيتكلم لأ | **Private** |

Found because the RSS answered 503 again and the playlist was read instead. The page's badges are `Private`, `Private`, the body carries "Private", `playabilityStatus` is `OK` and the date is `2026-12-27T22:01:48-08:00`. **It has not published, so it is not counted**: 28 December stands at one (`kAJ7MR6KF-4` at 06:00:15), not two.

**And a fact about the route:** the uploads playlist includes private uploads when the browser is signed in as the owner - this film appears in it at index 1 with "14 min ago". So the playlist is not a list of published films either; the badge on each film's own page stays the only test, exactly as the rule says.

### 28 Dec 2026 12:18 Cairo - a designed cover appeared on kAJ7MR6KF-4, and this layer never saw the file

The snapshot reported a cover change on an already-published film: `kAJ7MR6KF-4` `7ed62593109eedab` -> `06bd302cc75671a3`. Policy says record it and stay quiet; recorded here because the new image is not another automatic frame.

**What the served image shows:** a designed composition - the vertical film centred with the hook «واحد بس؟» in **white with a black outline**, a row of four boxes reading `100 -> 20 -> 4 -> 1` under it, and outlined «؟» and «١٦» graphics on the blurred flanks. So a custom cover was uploaded, which means the channel's thumbnail upload is no longer locked. The hook is **white**, which is the settled colour rule; the row sits inside the image, not on a padding bar.

**What cannot be measured:** the uploaded asset's shape. YouTube serves 16:9 for a vertical video whatever was uploaded, so a 1280x720 maxres says nothing about whether the file was 1080x1920. The 27 December clause puts the binding check on the **delivered cover file**, and no file reached this layer - so this cover is recorded as seen, not as passed, and the geometry row was not run on it.

Kept at `evidence/2026-12-28/covers/kAJ7MR6KF-4-cover2.jpg`, md5 `ca8e5069024d149ab1fe51334bbb9f26`.

### 28 Dec 2026 12:20 Cairo - the first cover measured on a delivered file

The parent sent the file that was actually uploaded: `kAJ7MR6KF-4-cover-final-1ad5bcb5.jpg`, 457,847 bytes, md5 **`61bc7c69e428e2b99986b187bca2dae5`**, **1080x1920, ratio 0.5625 exactly**. So the uploaded cover was 9:16 all along and the 1280x720 maxres was YouTube's own rendering of it, as suspected. From now on the cover file comes to this layer before the upload, and nothing is passed that was not measured on its own file.

**Geometry: pass.** `look-gate.py --cover` raised **no** `cover_geometry` and no `cover_padded` row on it.

**The luma and black rows are not applied, and are not a fault.** The gate also printed mean luma 32.8% (over the 25% ceiling) and black 13.3% (under the 30% floor) - but those two rows are the **سر الإشراق look**, and this is a Closa film, whose style is the generated character. Quoting them here would be the cross-channel mistake the rules exist to prevent. Recorded so nobody reads them as a pass either.

**Hook colour: white** - «واحد بس؟» in white with a black outline. `cover-hook.py` answers **exit 2**: it reads the top band (8-25%) and the bottom band (85-99%) and found neither, because the hook is not in either.

**Hook placement: a difference, and measured.** The bright text sits in two clusters - rows 1014-1322 = **53%-69%** of the height, which is the hook, and rows 1340-1435 = **70%-75%**, which is the `100 -> 20 -> 4 -> 1` row. The clause puts the hook in the **lower third** (from 66.7% down), so the hook is above it while the numbers row is inside it. Named as a difference on placement only at the time; **withdrawn at 12:21** - see the entry below, which is the rule that governs it.

### 28 Dec 2026 12:21 Cairo - hook placement is per channel, and the kAJ cover is right as it is

The parent ruled, relaying the owner: **the hook's place differs by channel.**

- **سر الإشراق:** the hook goes in the **lower third** - the style that settled on that channel.
- **كلوزا:** the hook goes **top or middle**, because the lower third is reserved there for the numbers row (`100 -> 20 -> 4 -> 1`).

So `kAJ7MR6KF-4`'s cover is **correct as delivered**: hook at 53%-69%, counter row at 70%-75%, hook white. **No fault, nothing to change.** The 12:20 placement difference is withdrawn, and `cover-hook.py` answering exit 2 on it is a placement reading that this channel expects, not a fault. Colour and shape stand as measured: white hook, 1080x1920, ratio 0.5625, no padding.

**And the brightness and black ceilings are سر الإشراق's**, applied to a سر الإشراق film only. A Closa film runs on a night background and those two numbers are not its business: never a pass, never a fault.

The spec's cover clause now carries the split (canonical `specs/sir-al-ishraq-look.md`, md5 **`d81064cd0f604a6aeb3509cdd10a588b`**), so the next cover is measured against the right rule without asking again.

## 28 December 2026 - nightly check, 23:30 Cairo

**Count: four published.** Closa one, بصائر three. `kIloQ9hudCM` is still **Private** at 23:45 and is not counted.

| # | channel | id | publish UTC | Cairo | length | title |
|---|---|---|---|---|---|---|
| 1 | Closa | `kAJ7MR6KF-4` | 2026-12-28T04:00:15Z | 06:00 | 48 s | مفيش طريقة خامسة في التسويق |
| 2 | بصائر | `5-OjDeFviSw` | 2026-12-28T10:13:54Z | 12:13 | 37 s | أضعف لحظة في علاقتك بأمك… والآية قالت تعمل إيه |
| 3 | بصائر | `UpSre4FiNww` | 2026-12-28T14:56:11Z | 16:56 | 45 s | ليه جاله خبر موت ابنه… وقال كلمة واحدة؟ |
| 4 | بصائر | `n3J3sEaJpd8` | 2026-12-28T18:56:10Z | 20:56 | 40 s | حاجة واحدة في الدنيا بتكبر كل ما تطلبها أكتر |

### The badge test, run on every one

`kAJ7MR6KF-4` badges `AI`. `UpSre4FiNww` badges none. `5-OjDeFviSw` none. `n3J3sEaJpd8` `AI`. **No Private and no Scheduled on any of the four**, and none of the bodies carries either word, so all four have published. `kIloQ9hudCM` badges **Private**, its body says Private, so it has not published: uploaded 27 Dec 22:01:48Z, 21 s, title اللي بيسأل بيبيع واللي بيتكلم لأ. `datePublished` was not used as the test on any of them.

`lengthSeconds` matches the feed's length on all four (48 / 37 / 45 / 40), so the id the feed gives is the film that is on the page.

### Covers: deferred on the three بصائر films, measured on the Closa one

**Corrected 29 Dec 07:26 - see the entry below.** Each of the three maxres images is a 405 px band at x 437-842 with the flanks carried across. That is what a **9:16 cover also looks like** in `maxresdefault`, so this reading cannot say whether a cover was uploaded. What was recorded here as "cover deferred, no cover uploaded" is withdrawn: **the cover is undetermined on all three.** Kept at `evidence/2026-12-28/covers/<id>-maxres.jpg`.

The Closa cover on `kAJ7MR6KF-4` was measured from the file that was actually uploaded - see the 12:20 and 12:21 entries: 1080x1920, ratio 0.5625, no padding, white hook at 53%-69% with the counter row at 70%-75%, which is the Closa placement.

### Pinned بصائر link: present on all three

Each of the three بصائر films carries exactly one comment, from `@سرالإشراق`, and each shows **Pinned by @سرالإشراق** in its header. Each carries the `gadedhayatak.ai.studio` link. Not applied to `kAJ7MR6KF-4`: بصائر only.

### No film file arrived, so the film checks did not run - the rule from 23:48

None of the three بصائر films was delivered to this layer as a file today. The parent ruled at 23:48: **when no file arrives, the answer is "no film file", and the thumbnail is never measured and turned into a verdict.** A single thumbnail frame is not the film, so a reading taken from it stays an **observation** and is never a result. The producer now attaches the day's first mp4 to its report and the parent forwards it.

**Brightness is an observation, never a fault, and never a gate** (parent, 23:48). A daylight scene is not wrong; it is worth saying and nothing more.

The numbers below are kept as that observation, with what they cannot establish written beside them.

### What was measured on the frames, and what it is not

The films themselves were not delivered to this layer today, so the gate of record and the caption-to-shot check had nothing to run on, and **L-4 was measured on the centre band of each served thumbnail** (405x720, the film's own frame scaled) rather than on the film:

| film | mean luma | black | L-4 |
|---|---|---|---|
| `5-OjDeFviSw` | 47.2% | 3.7% | over the 25% ceiling and under the 30% floor |
| `UpSre4FiNww` | 26.7% | - | 1.7 points over the ceiling |
| `n3J3sEaJpd8` | - | - | no L-4 fail |

**A thumbnail frame is not the film's mean luma**, so this is an observation on a frame, not a verdict on the film and not a fault. A daylight scene is not wrong: it was reported to the parent as something worth seeing, and it is not a gate.

### Backup

`/workspace/review-backup-2026-12-28.zip`, 8,592,368 bytes, md5 `90b9505d7d412c050a5d9e20998cfccb`, copied to `/downloads`.

## 29 December 2026

### 29 Dec 2026 07:23 Cairo - kIloQ9hudCM has published

| film | upload UTC | publish UTC | Cairo | length | title |
|---|---|---|---|---|---|
| `kIloQ9hudCM` | 2026-12-27T22:01:48Z | 2026-12-29T04:00:34Z | **06:00** | 21 s | اللي بيسأل بيبيع واللي بيتكلم لأ |

It was **Private** at 23:45 on 28 Dec and at 05:23 today; the snapshot now reports it as new in the window, and the page agrees: badges are `AI` alone, **no Private and no Scheduled**, and the body carries neither word. `lengthSeconds` 21 matches the film that sat private, so this is the same upload going public, not a second upload.

**`publishDate` moved when it published**, as it did on `kAJ7MR6KF-4`: it read `2026-12-27T22:01:48-08:00` while the film was private and reads `2026-12-28T20:00:34-08:00` now. That is the publish moment, and it is corroboration only - the badge is the test.

**Cover: undetermined from maxres.** The image is a 405 px band at x 437-842 with the flanks carried across, and per the parent on 29 Dec 07:24 a 9:16 cover renders exactly like that, so `maxresdefault` cannot say whether a cover exists. Withdrawn as "cover deferred": **not determined.** Kept at `evidence/2026-12-29/covers/kIloQ9hudCM-maxres.jpg`.

**Approval status: owner-instructed** (parent, 29 Dec 07:24). The owner asked on 9 December for stickman videos with English on screen on this channel, and this film executes that order. It is not **owner-approved**: he has not been shown this film.

### 29 Dec 2026 07:26 Cairo - the maxres cannot tell you whether a cover exists, and that rule is now retired

The parent corrected the reading above. **A 9:16 cover always renders in `maxresdefault` as a band in the middle with blurred flanks** - that is YouTube's rendering of a vertical image on a 16:9 canvas, not evidence that no cover was uploaded. The rule recorded on 28 December ("blurred flanks = YouTube's own frame, black flanks = an uploaded 16:9 cover") holds in **one case only**: when the uploaded cover itself is 16:9. With a 9:16 cover the render looks the same, and the only difference is that the band in the middle is 9:16 rather than 16:9.

**So `maxresdefault` is never used to decide whether a cover exists.** Who proves a cover, settled 29 Dec 07:25:
- the **producer**, in its slot report, for each بصائر film; the **lane**, for each Closa film;
- this layer checks the **delivered cover file before upload**, which is what was agreed on 28 December and what the gate measures.

**This layer does not open the studio.** One session serves one account, and a second channel's studio answers "you don't have permission". With no delivered file the cover is **undetermined** - which is the honest state and not a fault.

Consequences recorded here: the "cover deferred, no cover uploaded" calls on `5-OjDeFviSw`, `UpSre4FiNww`, `n3J3sEaJpd8` and `kIloQ9hudCM` are **withdrawn and read as undetermined**. The cover on `kAJ7MR6KF-4` stands, because it was measured on the delivered file (`61bc7c69e428e2b99986b187bca2dae5`, 1080x1920), not on a served image.

**And `kIloQ9hudCM` is owner-instructed**, not owner-approved: the stickman-with-English request of 9 December is the owner's own order, and he has not been shown this film.

### 29 Dec 2026 09:28 Cairo - n18, the first film delivered as a file

`n18-4e3ccb5f.mp4` · md5 **`b310aecc9476f70c93e3204f887e407d`** · 5,949,286 bytes · **1080x1920** · h264 30 fps, 1412 frames · **47.067 s** · aac audio · سر الإشراق, first slot tomorrow. Kept at `evidence/2026-12-29/n18/`.

**Build: gate-rebuilt-25.py** - run at 82,602 bytes, md5 `e3fc15fbfaa03e3e4aedfaa1c61bd736`; its input handling was fixed at 09:31 and the gate of record is now **83,487 bytes, md5 `5005a0adbd96cef4d0f751023fec46c6`** (see the 09:31 entry: the only change is what happens when `--cues` is missing or unusable, no row and no threshold). `--channel basair --format story`. **Profile: none** (story format, no `format-character-v1`).

**1. Look gate - PASS, exit 0.** On the film, not on an image: film mean luma **18.4%** (ceiling 25), black **54.7%** (floor 30), accent **2.3%** (ceiling 15). `measurable_fails: []`. Sampled frames agree: mean luma 18.0%, black 58.0%, accent 2.3%, mean saturation 51.3%.

**2. Gate of record - could not run, and it did not fail cleanly.** No cues file was delivered with the film, and `gate-rebuilt-25.py` **crashes** without one: `UnboundLocalError: local variable 'cues' referenced before assignment` at line 1268 (`if cues:`), exit 1. That is a defect in the gate's argument handling, not a verdict on the film: a missing input should be exit 2 with "could not measure". Reported to the parent, and the gate was **not** edited - the rule is that the gate is never changed to fit.

**3. Caption-to-shot - the measurement could not run; an eye check was done instead.** `caption-shot.py` needs the cues file. Without it, the film was read by hand: ffmpeg finds scene changes at **0.6, 5.2, 11.47, 18.33 and 41.37 s**, so five shots (0.6-5.2, 5.2-11.47, 11.47-18.33, 18.33-41.37, 41.37-47.07). Strips at 0.1 s steps across each interior cut show **no caption straddling any cut**: each caption clears before the cut and the next one starts with the new shot. That is an eye check at 0.1 s resolution, not the tool's measurement, and it cannot read meaning - the words against the pictures stay an eye call.

**4. What the frames show, by eye.**

- Hook at 2 s: two lines, white, on the dark field - text block **7.1% of frame height**, over the 5.5% floor (L-6).
- Captions sit at **51%-63% of frame height**, x within 19%-86%: inside the safe box, white on a dark field.
- The ayah card - Fussilat 34, fully vocalised - comes up at about **25.5 s** and is clear by **41.0 s**, all of it inside the 18.33-41.37 shot. The source line «سورة فصلت: ٣٤» is in **amber**, which is right: the amber belongs inside the film.
- One light source per shot (sunset rim, lamp at the window), a catchlight in every face, three depth layers. The channel watermark «بصائر» is in amber at mid-left.

**5. The film's longest hold, named and not called a fault.** Shot 4 runs **23.0 s** (18.33-41.37) and carries the ayah card for about 15.5 s of it. A reading hold on a Quranic verse is a deliberate choice, so this is recorded as the film's longest hold rather than as a fault - but it is the one number the parent may want to see.

**6. Cover - undetermined.** No cover file was delivered, and a served image is not evidence (see 07:26). Asked for `n18_cover.png` so it can be measured before the upload.

### 29 Dec 2026 09:31 Cairo - the gate refuses without cues instead of crashing

The parent's call: a missing `--cues` is **exit 2, "could not measure", with a message** - not a traceback and never exit 1, because exit 1 reads as "the film failed" and that would be a lie.

**What changed, and only this.** Fourteen added lines in `gate-rebuilt-25.py`, nothing removed, no row, no threshold and no measurement touched:

- `if not a.cues:` prints a refusal saying the caption, card and drawn-text rows cannot be measured without the caption timeline, and exits **2**;
- `cues = []` and `cuedur = 0.0` are initialised before the cues section, because `cues` was bound only when the file parsed and carried a cues array - so an unreadable or empty cues file crashed on the first `if cues:` instead of failing the `cues_readable` row and exiting 1.

**Gate of record: 83,487 bytes, md5 `5005a0adbd96cef4d0f751023fec46c6`** (was 82,602 bytes, `e3fc15fbfaa03e3e4aedfaa1c61bd736`).

**Tested both ways.**

- `n18` with no `--cues`: prints the refusal, **exit 2**.
- `film7_en.mp4` with its own cues file: runs to the end, **no crash**, reports `cues_readable: no cues array` for that file's schema and exits **1** with the named rows. Before the change that same run crashed.

The fix is input handling, not a change to what the gate measures; the rule that the gate is never edited to agree with a film still stands.

### 29 Dec 2026 09:40 Cairo - n18, the three checks on the delivered file and cover

**Files.** film `n18-4e3ccb5f.mp4` md5 **`b310aecc9476f70c93e3204f887e407d`**; cover `n18_cover-aefedab6.png` md5 **`a0239a8ec7bad96bdaec3041f356a5d5`**, 2160x3840; cues `n18_cues-3a645482.json` md5 **`2737e05a857c27a31fe318fbf1a332b8`**. All kept under `evidence/2026-12-29/n18/`.

**Gate of record: FAIL, exit 1**, on `gate-rebuilt-25.py` (83,487 bytes, md5 `5005a0adbd96cef4d0f751023fec46c6`), `--channel basair --format story --profile format-character-v1` (the right profile: the film is full-bleed character, not a scoreboard).

**Rows that fail, by name - eight under the character profile:**

| row | measured |
|---|---|
| `pix_fmt` | yuvj420p |
| `colour_tags` | space=bt470bg range=pc |
| `loudness` | -15.8 LUFS against a -14.0 +-1 target, 0.8 under |
| `cues_within_duration` | last cue ends 47.097 s, the film is 47.067 s - 30 ms over |
| `metadata_standalone` | unverifiable: the cues carry no title |
| `closing_line` | unverifiable: the cues carry no closing line |
| `text_inventory_declared` | the cues carry no strings array, so drawn text is not covered by the glyph check |
| `glyphs_resolve` | unverifiable: no strings supplied |

Under the default `scoreboard-v1` profile the same run fails **thirteen**, because five scoreboard rows fail as unverifiable on a character film. With `format-character-v1` those five are `N/A` with a reason: `geometry_source_declared`, `panel_containment`, `format_repeat`, `number_order`, `frame_margin_geometry`. `frame_margin` drops to **WARN** - 56 frames with something crossing a 24 px inner band, worst 766 px, which the profile explains: the background is full-bleed picture, so a bright character at the edge is not a fault.

**What passed and matters.** `safe_area`: lowest text row y=1230 of 1920 at 25.5 s, ratio 0.641 against the 0.792 floor, 290 px clear. `caption_present` 90 of 95 sampled frames. `caption_for_every_cue` 0 empty windows. `caption_changes_on_cue` 0 repeats. `first_caption_resolves` PASS - «لما حد يغلط فيك، أول حاجة بتيجي في دماغك إنك ترد.» is 11 words and a complete thought. `cut_detection` 10 cuts. `cues_ordered`, `cues_no_overlap` (gaps 0.35, 0.35, 0.35, 16.609), `cues_text_present` 5/5, `cues_duration_matches_file` all PASS.

**Caption-to-shot: exit 1, one flag.** `caption-shot.py` finds a shot change at **0.62 s**, 0.62 s after cue 1 opens at 0.0 s - so the hook «لما حد يغلط فيك…» sits on two shots: the hill man for its first 0.62 s, then the suited man. Cues 2 to 5 are clean, `opens_across_cut: false` on each. The tool measures only whether a cut falls in a cue's opening window; the words against the pictures stay an eye check.

**Cover: geometry pass, padding fail.**

- **1080x1920 proportion: pass.** 2160x3840, ratio **0.562500** exactly, no `cover_geometry` row.
- **`cover_padded`: FAIL.** Rows 2895-3840 - **75.4% to 100%, 24.6% of the height** - are uniform black: mean 1.6 of 255, std 0.56, max 15. The picture stops at 75.4% and the bottom quarter is empty, so the image does not fill the frame.
- **Hook colour: white**, and `cover-hook.py` answers **exit 2** (46 text-coloured pixels in the top band, too few to classify) because the hook is in neither of the bands it reads.
- **Hook place, measured on its own rows:** the hook occupies rows 2526-2892 = **65.8% to 75.3%** of the height. Its lowest ink is at **75.3%**, inside the 79.2% safe floor; its top edge is 0.9 points above the lower-third line at 66.7%. So the hook is in the lower third and inside the safe floor - but the band it sits in is the last strip of picture above a black quarter.

**The two things to fix before the upload:** the cover's bottom quarter is padding, and cue 1 opens 0.62 s before its shot.

### 29 Dec 2026 09:44 Cairo - cover-hook could pass a padded cover, and now cannot

The parent asked whether `cover-hook.py`'s two bands could let a cover with black padding through. **They could, and it did.** Built a 1080x1920 test cover with a 13.2% black bar at the top, the picture in the middle and a 25.0% black bar at the bottom, with the hook in white inside the top band: the old tool answered **`expected white: PASS`, exit 0**. `look-gate.py --cover` failed the same file on both bars - so the guard was the order of the two tools, not the tool.

**Fixed in `cover-hook.py`, 29 Dec.** It now runs look-gate's own padding and 9:16 rule before it reads any colour (a line whose std < 3 and mean < 20 is a bar; more than 5% of an edge is padding), and a padded or non-9:16 cover is **exit 1**, named. `cover-hook.py` md5 **`f6f9cdc056584596a6378455524a43e7`** (was `962a896bd51aeda879a5f32f7d685887`).

**Regression, four cases.**

| cover | before | now |
|---|---|---|
| padded, hook on the black top bar | exit 0 PASS | **exit 1**, names the 13.2% top and 25.0% bottom bars |
| padded, hook over the picture | exit 2 | **exit 1**, names the 25.0% bottom bar |
| `n18_cover-aefedab6.png` (24.6% bottom bar) | exit 2 | **exit 1**, names the 24.6% bottom bar |
| `kAJ7MR6KF-4-cover-final-1ad5bcb5.jpg` (clean 9:16, hook mid-frame) | exit 2 | **exit 2**, unchanged |
| clean 9:16 crop with a white hook | exit 0 PASS | **exit 0 PASS**, unchanged |

**Still not measured, and said so in the tool:** meaning, legibility and position. The colour read can also be taken from scene light inside a band rather than from text, which is why a colour PASS is never a pass on its own - the eye check on the frame stands.

### 29 Dec 2026 09:51 Cairo - n18 v2, re-measured from the files

**Files, hashed here.** film `n18-f70ef0f1.mp4` md5 **`18a958b32e898c945597f247e680b561`** · cover `n18_cover-f59bc981.png` md5 **`aff2d2eede07159f9e78b8485f7a86de`** · cues `n18_cues-00b4d3ed.json` md5 **`f6a02cea29fdc047084f705cf93db685`**. Kept at `evidence/2026-12-29/n18v2/`.

**Film: PASS on every row except one.**

- `pix_fmt` **PASS** yuv420p · `colour_tags` **PASS** space=bt709 range=tv · `loudness` **PASS** -14.5 LUFS against -14.0 +-1 · `true_peak` **PASS** -1.3 dBTP · `cues_within_duration` **PASS** last cue 47.05 against 47.067 · `metadata_standalone` **PASS** - «غلط فيك؟ الرد اللي بيكسبه» carries no continuation word and no episode number · `text_inventory_declared` **PASS** 8 drawn strings · `glyphs_resolve` **PASS** 82 characters covered by the two faces · `safe_area` **PASS** lowest text 0.641 against the 0.792 floor, 290 px clear · `caption_present` 89/95 · `caption_for_every_cue`, `caption_changes_on_cue`, `first_caption_resolves` all **PASS**.
- **`closing_line` FAIL - and it is the cues, not the film.** The cues carry `closing_line` as a **plain string**; the gate reads `closing_line` as an **object with `text` and `t0`**, so it reports "the cues declare no closing line". Shape fix: `"closing_line": {"text": "...", "t0": <seconds>}`, with `t0` inside the last three seconds (≥ 44.067). The line itself is right: «لو سمعتها صح، أول واحد هتكسبه في الموضوع ده هو نفسك.»
- **Caption-to-shot: exit 0, `flags: []`.** Cue 1 now starts at 0.62 s, which is the cut, so no cue opens across a shot boundary any more. Cues 2 to 5 unchanged and clean. This measures cut-inside-window only; the words against the pictures remain an eye check.
- **Look gate on the film: PASS.** mean luma 17.7% (ceiling 25), black 55.8% (floor 30), `measurable_fails: []`.
- Rows that are `N/A` under `format-character-v1`: `geometry_source_declared`, `panel_containment`, `format_repeat`, `number_source_declared`, `number_order`, `frame_margin_geometry`. `frame_margin` is **WARN** (54 frames, worst 720 px) - the profile says a bright character at the edge of a full-bleed picture is not a fault.

**Cover: geometry PASS, padding still FAIL, hook white, hook lower.**

- 2160x3840, ratio **0.562500** exactly - the shape is right.
- **`cover_padded` FAIL: 587 px at the bottom = 15.3% of the height**, and it is flat black: rows 85.3%-100% run mean 0.47 of 255, std 0.52, max 13. The picture ends at 84.6%; the bottom sixth is empty. Down from 24.6% in v1, still a padded bar, and the rule is any bar over 5%.
- **`cover-hook.py` (new) answers exit 1** - it refuses the padding before it reads any colour. So: **the cover did not pass it.**
- Hook colour measured directly anyway: **white**, 77.4% white against 0.0% amber over 4,511 text pixels, mean RGB 227/227/227.
- Hook rows **2927-3250 = 76.2%-84.6%** of the height. In v1 it was 65.8%-75.3%, so it moved down by about 10 points: its lowest ink is now at **84.6%**, past the 79.2% line that v1 sat inside. The spec's cover clause names the lower third and sets no 79% line for a cover - reported to the parent as the one thing to decide, not called a fault here.

### 29 Dec 2026 10:00 Cairo - n18 v3 cover, the hook-tail rule, and the contrast row

**The new cover passes every cover row.** `n18_cover-57d8ac0c.png` md5 **`a077c667bcc26e06789f123074cbe99d`**, 2160x3840, ratio **0.562500**.

- **`cover_padded`: PASS.** No bar on any edge. The bottom rows are the picture, not a bar: row 3400 mean 12.7 std 6.2, row 3800 mean 5.9 std 3.2, row 3839 mean 5.6 std 3.3 - dark, but with texture, so the bar test does not fire. That is the soft gradient the producer described, and it is what makes this cover full-bleed where v2 was not.
- **Hook tail: PASS.** The hook block runs **67.8%-76.6%** of the height, so its lowest ink is at 76.6% against the **79.2%** limit (the Shorts title and channel name are drawn below that line).
- **Contrast: PASS.** **18.32:1** against the median background and **16.47:1** against its brightest tenth - ink 250/250/250 on 18/15/11, measured in the ring around the letters across the columns they occupy. The floor is 4.5:1. The hook does **not** sit on the light robe: cropped rows 2450-3050 at full resolution show the letters over the dark rock and the shadowed side of the robe, and the brightest tenth of the background around them is still dark.
- **Colour: white**, 75.7% white against 0.0% amber.

**`cover-hook.py` now carries three rules and refuses a cover that breaks any of them**, all as named exit-1 rows: padding and non-9:16 (mirroring look-gate), `cover_text_tail` at 79.2%, and `cover_contrast` at 4.5:1. It finds the hook as the block of near-white text carrying the most white, then reads the colour from that block instead of two fixed bands - which is what let the old tool return exit 2 on a hook sitting at 68% of a cover. md5 **`a6ec4581554b434312fd50f265f10772`**.

**Reproduced on the covers with a known hook before it was used:** 65.6-75.5% (n18 v1), 76.0-84.8% (n18 v2), 67.8-76.6% (n18 v3), 52.8-76.8% (kAJ). The contrast row reads 16.4:1 on the n18 v3 cover and, on the already-published `kAJ7MR6KF-4` cover, 16.4:1 against the median but **1.42:1 against the brightest tenth** - because on that cover the white hook and the white counter row merge into one block and the ring reaches the bright flank graphics. That cover is already up and the row is a pre-upload check, so nothing changes for it; the case is recorded because it shows the block detection still needs to separate a hook from a white row under it.

**The cues, read whole.** `n18_cues-19a0b6a1.json` md5 **`5835d788ca018fd55928a61c1532fe57`**: title «غلط فيك؟ الرد اللي بيكسبه» · `closing_line` **now an object** `{text, t0: 44.5}`, inside the last three seconds · 8 strings · 5 cues at 0.62-4.844, 5.194-11.093, 11.443-17.962, 18.312-24.733, 41.342-47.05 · duration 47.067 · `pix_fmt yuv420p`, `color_range tv`, `loudness_lufs -14.5`, each matching the file. One leftover: `action.window` still ends at **47.097**, past the 47.067 film - the same 30 ms the last cue had in v1. Nothing gates it, and it is worth cleaning.

**Gate on the film with the new cues: FAIL, one row.** `closing_line` now reads the object and lands at t=44.5 s, and fails on content: **it shares 0 content words with the title** - the title's words are «غلط فيك؟ الرد اللي بيكسبه» and the closing line «لو سمعتها صح، أول واحد هتكسبه في الموضوع ده هو نفسك» does not carry any of them. The row wants the closing line to echo the title's promise in a word the two share; «بيكسبه» in the title against «هتكسبه» in the closing line is the same root and not the same word. Everything else on the film is unchanged from v2 and passes.

### 29 Dec 2026 10:02 Cairo - the hook is the longest white line, and the contrast row gates on the average

Two changes to `cover-hook.py`, both from the parent at 10:01.

**The hook is now the longest single line of white text**, split from the rows under it at the row gaps inside a block. Before, a white counter row under a white hook was welded to it, which is why the published `kAJ7MR6KF-4` cover read **1.42:1**: the block was the hook plus the counter row plus the bright flank graphics. Split into lines, kAJ's hook alone runs **55.4%-61.3%** and the row reads **18.32:1** on the average background and **2.50:1** on the brightest tenth - the same cover, measured as the hook instead of as everything white on the frame.

**The contrast row gates on the average background**, which is what the owner asked for: the ratio between the ink and the background under it, below **4.5:1** is a fail. The brightest tenth is still printed beside it, because it says which part of the hook is weakest, but it does not gate - a hook that crosses one bright edge is not a hook nobody can read.

**Regression, four covers with a known hook.**

| cover | hook line | tail | contrast (avg / brightest tenth) | exit |
|---|---|---|---|---|
| `n18_cover-57d8ac0c.png` (v3) | 70.3-76.0% | 76.0% | 18.44 / 16.67 | **0 PASS** |
| `n18_cover-f59bc981.png` (v2) | 78.5-84.2% | 84.2% | - | **1** padding + tail |
| `n18_cover-aefedab6.png` (v1) | - | - | - | **1** padding |
| `kAJ7MR6KF-4-cover-final-1ad5bcb5.jpg` | 55.4-61.3% | 61.3% | 18.32 / 2.50 | **0 PASS** |

`cover-hook.py` md5 **`2e563fab738347125d18635b6ca94664`**.

**Known limit, recorded in the tool itself.** Still not handled: a hook that wraps onto two lines and carries less white per line than another white element on the cover, and a cover whose hook is amber rather than white, because the mask is near-white by design. The next step, written in the file: take the hook's box from the film's own `strings` when the cover is generated from the film, instead of guessing it from the picture.

**And a working rule from the parent, 10:01.** When the owner or the parent describes what they see on a frame, measure it and tell them the number, including when the number says they are wrong. A row is never passed because of a description. Applied today: the hook on the v3 cover was described as white on a light robe; the crop at full resolution and the ring measurement put it on dark rock and the shadowed side of the robe at 18.4:1, and that is what was reported.

### 29 Dec 2026 10:07 Cairo - n18 v4: PASS

**Files.** film `n18-2005d2ce.mp4` md5 **`259e4336a27dfe82fc88c87e2db977d6`** (4,276,263 bytes, 1080x1920, h264 30 fps, **47.067 s**, yuv420p, bt709/tv) · cover `n18_cover-57d8ac0c.png` md5 **`a077c667bcc26e06789f123074cbe99d`** (unchanged) · cues `n18_cues-613d2dbf.json` md5 **`7e13c8ace74c7165cbe0754faad1db9b`**. Kept at `evidence/2026-12-29/n18v4/`.

**Gate of record: PASS, exit 0** on `gate-rebuilt-25.py` (83,487 bytes, md5 `5005a0adbd96cef4d0f751023fec46c6`), `--channel basair --format story --profile format-character-v1`. **39 rows pass, 0 fail, 1 warning** (`frame_margin`, 54 frames with a bright figure at the inner edge of a full-bleed picture - a warning by the profile, not a fault).

**`closing_line`: PASS.** It reads the object at **t=44.5 s** and shares **«بيكسبه»** with the title «غلط فيك؟ الرد اللي بيكسبه» - 1 content word of 3 title words and 5 closing words. The row wanted a literal shared word and the redrawn line gives it.

**Cover, all three rows: PASS.**

- `cover_padded`: no bar on any edge; the bottom rows carry texture (mean 5.6-12.7 with std 3.2-6.2).
- `cover_text_tail`: hook line **70.3%-76.0%**, lowest ink **76.0%** against the 79.2% limit.
- `cover_contrast`: **18.44:1** on the average background under the letters, **16.67:1** on its brightest tenth. Floor 4.5:1. Colour white, 75.8% white to 0.0% amber.

**Also on the film:** look gate PASS (mean luma 17.7%, black 55.8%, no measurable fails) · caption-to-shot **exit 0, `flags: []`**, all five cues `opens_across_cut: false` · `cues_within_duration` PASS (47.05 against 47.067) · `text_inventory_declared` 8 strings · `glyphs_resolve` 82 characters · `metadata_standalone` PASS.

**Cues, read whole.** `action.window` is now **41.342-47.05**, inside the film. `strings` carries 8 entries: five captions, the cover hook, the ayah and the closing. **The drawn closing matches the string exactly** - frames at 41.8, 42.6, 44.6 and 46.4 s all read «الرد اللي بيكسبه: أول واحد تكسبه هو نفسك.» with no other text on screen.

**One data defect, not a film defect.** `strings` still lists caption n=5 with the **spoken** line «لو سمعتها صح، أول واحد هتكسبه في الموضوع ده هو نفسك.» over the window 41.342-47.05, and that sentence **never appears on screen**: the band shows the closing line for the whole window. The caption row passes because it checks that the band carries text in each cue window, not that the text is the cue's. Fix is in the cues: cue 5's drawn text is the closing line, so the spoken sentence should not be declared as a drawn caption.

**Spoken against drawn, the parent's question.** The voice says «هتكسبه» and the card says «تكسبه». Same verb, same meaning, and the drawn form binds to «أول واحد» («أول واحد تكسبه هو نفسك»), which reads naturally and is the stronger line because it carries the title's «بيكسبه». A viewer reading along is not confused by a future-form difference on the same verb. **Accepted.** The thing to clean is the cues entry above, not the film.

---

## n18, reissued cues, 29 Dec 10:14 - PASS holds

Same film, md5 `259e4336a27dfe82fc88c87e2db977d6`. Cues reissued at 10:08 (`n18_cues-c4c41744.json`, md5 `735328ac27ddb963b8103991287dce60`): every `strings` entry now carries `kind` and `drawn`. Gate **rebuilt-26** (`0c983a900af2817d9c131e8e0235ac00`, 89,004 bytes), profile `format-character-v1`, **exit 0, 48 rows, 0 FAIL, 1 WARN** (`frame_margin`, unchanged and explained by the profile).

- `cues_schema` **PASS** - the cues match the pinned contract.
- `closing_line` **PASS** - t=44.502 s, inside the last three seconds (44.067), shares «بيكسبه» with the title.
- `text_inventory_declared` **PASS** - **7 drawn** strings, plus 1 spoken-only line marked `drawn:false`, not counted.
- `glyphs_resolve` **PASS** - **45 distinct characters** across the 7 drawn strings. The earlier figures of 82 and 87 were the dict repr being measured, not the text.
- `number_source_declared` N/A - "no number is declared as drawn on screen", which is now true.

Cue 5 carrying the spoken line «لو سمعتها صح…» is **correct under the contract**: `cues[]` is the spoken timeline, and the drawn words for that window are the `closing` string. Nothing asked of the producer here.

Negative test on the same film: narration flipped to `drawn:true` plus one plain-string entry → **exit 1, `cues_schema` FAIL**, both defects named, no other row moved.

---

## n19, 29 Dec 10:24 - FAIL, one row

Film `n19-3c3e50b5.mp4`, md5 `90839770d70f398427ee2a95920a95e7`, 46.533 s, 1080x1920, yuv420p, tv. Cues `0fc50d4b3cf012a89edaa20fd9d87208`. Gate rebuilt-26, profile `format-character-v1`: **exit 1, 48 rows, 1 FAIL, 1 WARN**.

- `motion_present` **FAIL** - longest unbroken run of near-identical samples **4.0 s from 21 s to 25 s**, 8 of 93 intervals at 0.5 s, smallest inter-frame mean difference **0.12**, floor 2.0 s. Checked at full resolution: 21.5 s and 25.0 s are the same shot of the man at the desk, total mean difference over those 3.5 s is **3.05 of 255** with 9.0% of pixels moving more than 8. There is a very slow push; the eye reads a hold. The spec's L-9 caps a still at 3 s, so this is over by 1.0 s on the spec's own number as well as the row's.
- `frame_margin` WARN (21 frames, worst 922 px) - profile warning, unchanged in kind from n18.
- Everything else clean: `closing_line` PASS at **t=44.533** sharing «ايدك» and «حاجه»; `cues_within_duration` PASS 46.533 = 46.533; `first_caption_resolves` PASS, 10 words; `caption_changes_on_cue` PASS; `loudness` -14.8 LUFS, `true_peak` -1.4 dBTP.
- caption-shot: **exit 0, `flags: []`**, all five cues `opens_across_cut: false`.
- look-gate: **PASS**, film mean luma 6.3%, black 82.5%.
- Cover `n19_cover-6d9adc9a.png` md5 `93ca248d3bde92b4a8f761b2f9a51363`: 2160x3840 (exact 9:16), no padding bars, hook block 69.3%-72.2%, tail 72.2% against the 79.2% limit, **contrast 11.44:1 median / 7.93:1 brightest tenth**; column-strip worst **7.8:1 median / 6.8:1 brightest tenth**. White 72.1%, amber 0.0%. The hook is not on the beige: the beige hijab sits above the hook line and the letters sit on the shadowed scarf.

**Fix:** the segment running 21.1-28.4 s needs a real camera move or a cut; nothing else in the film needs touching.

## n20, 29 Dec 10:25 - gate PASS, look-gate three rows

Film `n20-eae3a2a3.mp4`, md5 `b389e645967d226dbf2ad1066687f60b`, 47.467 s. Cues `fbd6d8e4ba394bcfbdd7cf472189a9cb`. Gate: **exit 0, 48 rows, 0 FAIL, 1 WARN** (`frame_margin`, 58 frames, worst 1078 px).

- `closing_line` PASS at **t=45.467**, shares «عندك»; `cues_within_duration` PASS 47.467 = 47.467; `loudness` -15.0 LUFS, `true_peak` -2.3 dBTP.
- caption-shot: **exit 0, `flags: []`**.
- look-gate: **exit 1, three measurable fails.** `L-4` frame 2 (23.73 s) mean luma **28.8%** against the 25% ceiling; `L-4b` frame 2 accent **17.0%** and frame 3 (35.60 s) accent **16.8%** against the 15% ceiling. Film mean luma **22.3%**, black 52.3% - the film average is under the ceiling, two of the three sampled frames are over.
- Cause, read off the frames: both are the same sunset shot (sun low over a field, figure walking away). The amber measured is the sunset itself, not decorative amber text; frame 3 is the ayah card over that same background. The spec caps the accent at 15% of the frame and does not say whether a sunset counts as the accent. **Not settled here.**
- Cover `n20_cover-915f8ec2.png` md5 `da8ae3cbbe2aad43712f3dcaabfb0f12`: 2160x3840, no padding, hook block 70.4%-74.5%, tail 74.5%, **contrast 20.02:1 / 15.58:1**, worst strip 16.0:1, white 77.5%, amber 0.0%.

## Decisions on the two open questions, 29 Dec 10:28 (parent)

- **n19 - fix it.** The 4.0 s near-static stretch at 21-28.4 s goes back for a camera move or a cut. The gate re-runs on the new file; nothing else in the film changes.
- **n20 - the sunset is not accent.** Recorded as a **definition**, not an exception: the accent is a saturated artificial/decorative colour (graphic, plate, stroke, overlay); natural light - sun, sky, fire, reflection - is not an accent. The 15% ceiling stays.
  - Implemented in `look-gate.py`: an amber region is natural light only when it is one connected region of 5-60% of the frame, spanning >= 80% of the frame width or height, anchored to a frame edge, with a boundary gradient below 8.0. Everything else counts as accent. The row prints the amber in the frame and how much was excluded.
  - Controls, same night: a hard-edged amber plate at 20.0% of frame -> accent **20.0%**, `L-4b` **FAIL** (boundary gradient 43.1). A soft glow at 19.1% -> accent **0.3%**, pass (boundary gradient 0.3). n20 f2 17.0% amber -> 16.4% excluded, accent **0.6%**; f3 16.8% -> accent **0.1%**.
  - n20's look-gate is now **exit 1 on `L-4` alone**: frame 2 mean luma **28.8%** against 25%. The brightness ceiling is not an exception; the producer lowers n20's exposure about -0.3 EV and the film comes back to the look check only. n18 and n19 re-run clean under the new rule.

---

## n19 v2, 29 Dec 10:37 - PASS

Film `n19-c4108991.mp4`, md5 `0eefa1341119d8357a2e6aa7fb5d96cb`, 46.533 s, 1080x1920, yuv420p, tv, 5.07 MiB. Cues unchanged (`0fc50d4b3cf012a89edaa20fd9d87208`). Gate rebuilt-26, profile `format-character-v1`: **exit 0, 48 rows, 0 FAIL, 1 WARN** (`frame_margin`, 32 frames, worst 982 px).

- `motion_present` **PASS**: longest near-identical run **0.5 s** (1 of 93 intervals), smallest difference 0.92. Was 4.0 s. Cuts measured at 0.25 s sampling: **21.25 / 25.50 / 29.75 / 33.75 / 38.75** (diffs 43.5, 53.5, 33.3, 27.5, 44.0). The cut the producer listed at 37.9 measures at 38.75, which is where cue 5 starts (38.642); there is no cut at 37.9.
- `closing_line` PASS at 44.533, shares «ايدك» and «حاجه»; `cues_within_duration` 46.533 = 46.533; `cues_schema` PASS; 7 drawn strings, 43 characters; `first_caption_resolves` 10 words.
- look-gate **exit 0**: film mean luma **13.1%**, black 68.9%; frames 3.6 / **24.6** / 11.1 (frame 2 sits 0.4 points under the 25% ceiling); accent max **4.5%**.
- caption-shot **exit 0, flags empty**. Audio -14.8 LUFS, -2.3 dBTP.
- Cover unchanged (`93ca248d3bde92b4a8f761b2f9a51363`), 11.44:1, tail 72.2%.

## n20 v2, 29 Dec 10:38 - FAIL, one row

Film `n20-4571e536.mp4`, md5 `cc9786ac4121e63b488b48f51dec9914`, 47.466 s. Cues `e40d1c9abd15e6f3e8f7289e66e00311`. Gate: **exit 1, 48 rows, 1 FAIL, 1 WARN** (`frame_margin`, 34 frames, worst 654 px).

- `motion_present` **FAIL**: longest near-identical run **4.0 s from 37 s to 41 s**, 8 of 95 intervals, smallest difference 0.14. That stretch is the tail of the ayah card (window 25.877-41.39). Same class of fault as n19 v1, and the same fix: a real move or a cut.
- The row sits on its cutoff, and the cutoff is an absolute luma difference (d < 1.0 on the sampled greyscale frames), so the exposure change moved it: the previous, brighter render measured **1.09-1.28** per 0.5 s over the same stretch and passed; this one measures **0.35-0.89** and fails. Normalised to a common frame mean the two are the same motion (means 0.93 vs 0.99, max 1.22 vs 1.28). The drift is small in both; neither render is a still image, but 4 s of it is over the spec's L-9 ceiling of 3 s.
- Normalising the metric is **not** a safe repair and was not applied: the genuine freeze in n19 v1 (a very dark film) normalises to **2.20-6.46**, i.e. it would pass. A replacement metric needs its own calibration, and that is the parent's call.
- look-gate **exit 0**: film mean luma **17.5%**, black 56.1%; frames 10.4 / **22.7** / 19.4; accent max **10.1%** (frame 3 amber 9.4%, of which 9.2% natural light, accent 0.2%).
- `closing_line` PASS at 45.467, shares «عندك»; `cues_within_duration` 47.467 vs 47.466 PASS; caption-shot **exit 0, flags empty**; audio -15.0 LUFS, -2.3 dBTP.
- Cover unchanged (`da8ae3cbbe2aad43712f3dcaabfb0f12`), 20.02:1, tail 74.5%.

---

## The motion row, recalibrated, 29 Dec 10:47 - rebuilt-27

Parent's instruction at 10:41: the row's basis was wrong, because it measured an absolute luma difference and so moved with exposure. It is now `mean|diff| / max(mean std of the two frames, 8.0)` against **0.04**, with the 2.0 s floor unchanged. Gate of record: **rebuilt-27**, md5 `17ad242505f87b7a396340c93b30b19a`, constant block under VERSION carries the table and the reason.

| film | run under the old row | run under rebuilt-27 | verdict now |
|---|---|---|---|
| n19 v1 `90839770…` (the 4 s freeze) | 4.0 s | **4.0 s at 21-25**, smallest change 0.004 | **FAIL** (unchanged) |
| n19 v2 `0eefa134…` (fixed) | 0.5 s | **0.5 s**, smallest change 0.029 | **PASS** (unchanged) |
| n20 v1 `b389e645…` (bright) | 1.5 s, passed | **15.0 s at 26-41**, smallest change 0.004 | **FAIL** (was PASS) |
| n20 v2 `cc9786ac…` (-0.3 EV) | 4.0 s, failed | **15.0 s at 26-41**, smallest change 0.003 | **FAIL** (unchanged) |
| n18 `259e4336…` (passed 10:14) | 1.5 s | **6.0 s at 34-40**, smallest change 0.010 | **FAIL** (was PASS) |

Controls, run at three thresholds: a still frame encoded bright, the same frame darkened, and pure black all give **5.5 s** at 0.03 / 0.04 / 0.05 - identical at every exposure, and the floor keeps the black frame from dividing by zero.

The two exposures of n20 now agree, which was the point: raw 0.27 against 0.14, relative 0.004 against 0.003, same 15.0 s run in the same place.

**Consequence, recorded not absorbed: n18 no longer passes.** Its ayah card holds at 0.034-0.042 of its own contrast for 6.0 s (34-40 s). The old row passed it because that card is brighter, not because it moves. Its 10:14 PASS stands as the record of what that build said; under rebuilt-27 the film has the same fault n20 has, and the fix is the same one.

---

## The still share, and the ayah text, 29 Dec 10:53 - rebuilt-27 final

Parent at 10:51: n20's 15.0 s hold inside a 47.5 s film is a worse structural fault than n18's 6.0 s, and the longest-run row saw both with one ceiling. So a second row now prints the share, and the ayah text gets its own check.

**motion_still_share** (reported, NOT gated - no ceiling for the share has been set): the percentage of the film's sampled intervals that are near-identical under the same basis as motion_present (rel < 0.04, 0.5 s step).

| film | still share | of the film | longest run | verdict |
|---|---|---|---|---|
| n19 v2 `0eefa134...` (fixed) | **1.1%** | 0.5 s of 46.533 | 0.5 s | PASS |
| n18 `259e4336...` | **40.4%** | 19.0 s of 47.067 | 6.0 s at 34-40 | **FAIL** |
| n20 v2 `cc9786ac...` | **46.3%** | 22.0 s of 47.466 | 15.0 s at 26-41 | **FAIL** |
| n19 v1 `90839770...` | 18.5% (off-gate basis) | 8.6 s of 46.533 | 4.0 s at 21-25 | FAIL |
| n20 v1 `b389e645...` | 45.7% (off-gate basis) | 21.5 s of 47.467 | 15.0 s at 26-41 | FAIL |
| still frame bright / dark / pure black | 100% | - | whole clip | controls behave |

Gate of record now: **rebuilt-27**, md5 `b5fa51f2ea617effaeb93aeb1b09e94d`, 93,227 bytes, 49 rows.

**ayah-static.py** (new, md5 `ad6003e9ae66fa702087542afa58f734`): measures the ayah text's own ink box across the declared window - centroid drift, size change, ink-count change - exit 1 when the text moved, scaled or left the frame. On n20 v2: drift **0.57 px**, size **1 px**, ink **2.6%**, so the text holds. Control, the same card panned 30 px over 8 s: **11.2 px drift**, FAIL. Motion goes in the background only; the text is checked every time a fixed card comes back.

**n18 and n20 both go back to the producer** with that condition: background motion or a cut, text untouched. n19 v2 stands as the example of the fix done right (1.1% still, text holds).

**Ceiling set, 29 Dec 10:56.** `motion_still_share` is now a gated row at **10%** of the film (parent: a fixed film measures about 1%, so 10% of a 45 s film is a deliberate hold and more). n18 fails it by name at **40.4%** (19.0 s of 47.067) beside `motion_present` at 6.0 s; n20 v2 fails both at **46.3%** (22.0 s of 47.466) and 15.0 s; n19 v2 passes at 1.1%. Gate of record: rebuilt-27, md5 `c7c5a0d1980e67e589c711e582c1ced0`, 93,400 bytes.

## 29 Dec 17:40 - n18 and n20 re-rendered: both pass

| file | md5 | duration | gate | motion_still_share | motion_present | ayah text |
| --- | --- | --- | --- | --- | --- | --- |
| n18 `n18-fe97a601.mp4` | `91df816befdcf8159cca8c09ffefb57c` | 47.100 s | **PASS** (49 rows) | **0.0%** (0.0 s of 47.100) | 0.0 s run, floor 2.0 s | **PASS** box y449-535 x91-450, place 0.0 px, size 1 px, ink 1.9% |
| n20 `n20-cf924f32.mp4` | `ccf013537cfc28dc0e955e39fe511ab3` | 47.500 s | **PASS** (49 rows) | **3.2%** (1.5 s of 47.500) | 0.5 s run at 27.5-28.0, floor 2.0 s | **PASS** box y449-535 x91-450, place 0.0 px, size 1 px, ink 4.2% |

Cues: n18 declares 47.067 against a 47.100 file, n20 declares 47.466 against 47.500; `cues_duration_matches_file` and `cues_within_duration` both pass, and the ayah windows (25.233-40.642, 25.877-41.390) land on the card.

The fix is the one that was asked for: the card holds while the picture behind it cuts. n20 cuts behind the card at 28.4 s - the text box is y449-535 x91-450 in all 30 measured frames, and the change is in the shot, not in the text.

**ayah-static.py rewritten, md5 `7ed5857d018653665c7331d8416a8647`.** The first run of these two files reported the text leaving the frame at 28.377 s and 27.4 px of drift. Neither was true. A plain brightness mask took the first shot's sunset sky for ink, and a median taken over translucent text moves when the shot behind the card changes. The row now: white ink (dimmest channel, so a sunset is bright but not white) inside a caption band, the box from the most compact frame, then a second pass inside that box, place and size from the ink's own edges, the first 0.5 s of the window left out because that is the card arriving. Regression: n18 v4 `259e4336...` **PASS** 0.0 px, these two **PASS**; the superseded n20 v2 `cc9786ac...` reads 6 px of box growth at 31.4 s, which is that render's own card and is why it was redone.

**Correction, 29 Dec 17:43 - L-4 does apply to these films.** My first note on this round said the house-look spec was "سر الإشراق only, so L-4 is not a rule for بصائر". That sentence was wrong and I withdraw it. The spec's own first line is "the house look of the سر الإشراق channel" and بصائر publishes on سر الإشراق, so the spec is exactly the rule that governs these films; the 26 Dec note excludes Closa, not بصائر. The consequence, by name: **n20 `ccf01353...` FAILS `L-4` at f1.png, mean luma 27.2% against a 25.0% ceiling** (the other sampled frames read 5.2% and 12.3%, film 14.9%, black 64.6%). n18 passes look-gate with no row named. So n20's gate PASS stands and its look row fails: the opening frame goes back to the producer, not the whole film.

**What none of this measures.** `ayah-static` cannot read the text: it proves the white ink held its place and size, not that it is the right ayah or that it is legible at arm's length. `motion_present` and `motion_still_share` measure change between sampled frames, not whether the change is beautiful. The gate does not open the studio and does not look at covers; covers are judged from the delivered file before upload.

## 29 Dec 23:30 - nightly check

Published today, read from the public pages, not from the producer's report: **three** films, the floor met.

| id | publish UTC | publish Cairo | title |
| --- | --- | --- | --- |
| `zK1bxyDDNnk` | 09:29:37 | 11:29 | القلق مش ضعف… الآية دي بتقولك تعمل إيه |
| `uNdKhNwV8fc` | 14:58:58 | 16:58 | الجيش كله متجمّع عليهم… وردّهم كان جملة واحدة |
| `Psmqx9A7Jf4` | 19:06:57 | 21:06 | بتقول «أنا مش قدها»؟ الجملة دي استقالة مش تواضع |

All three answer on oembed (200), so each exists under the id the feed gives and is public. First comment on each carries `gadedhayatak.ai.studio` and reads the pinned badge itself: «تم تثبيته من قِبل @سرالإشراق». The link is a live redirect to `http://gadedhayatak.ai.studio/`, not plain text. maxres answers 200 on all three (80,081 / 87,216 / 71,272 bytes).

Covers: **undetermined**. No cover file was delivered to this layer today, and a served maxres is not evidence of a cover's shape or design.

Closa: no change across 17 films.

Two `<updated>` moves on 28 Dec films (`sfQSJz8ehJA`, `wR_EIlClvrg`) with title, description and cover unchanged - metadata settling, noted, quiet.

Two things this check does not establish: the page's `lengthSeconds` was read for `Psmqx9A7Jf4` only (44 s); the other two refused the player request, so their length is not verified here. And the three films are live, not judged - no delivered file arrived for them, and no film file means no verdict.

## 30 Dec 05:30 - Closa watch, RSS down

The Closa feed answered **503**, so the playlist was read in the browser instead (released after the read).

Newest item in the uploads playlist is **scheduled, not published**: `BGu8XCRHL8s` «خلي غيرك يجيب», 0:20, upload stamped `2026-12-29T15:57:45-08:00` = **15:57:45 UTC / 17:57 Cairo**, scheduled **06:00 Cairo on 30 Dec** (parent, 30 Dec 05:31, read from the studio). The public page shows the badge **Private** and refuses comments - that is what a scheduled film looks like from outside, not a fault (parent, 30 Dec 05:31). Uploaded, not yet published: not counted, not judged, and no cover to check from a maxres. The re-check is after 06:00: is the page Public, and does maxres answer 200.

The last Closa publish stands at `kIloQ9hudCM` «اللي بيسأل بيبيع واللي بيتكلم لأ», 29 Dec 04:00:34 UTC / 06:00 Cairo.

What this does not establish: nothing about the film itself. A scheduled film's real state lives in the studio, not on the public page; this layer read the public face and the parent supplied the schedule.

## 30 Dec 06:08 - the scheduled Closa film published

`BGu8XCRHL8s` «خلي غيرك يجيب» is **public** now. The channel feed gives the publish stamp `2026-12-30T04:00:10+00:00` = **04:00:10 UTC / 06:00:10 Cairo**, ten seconds after the slot. oembed answers 200, maxres answers **200 with 127,774 bytes**, and the page carries neither a Private nor a Scheduled string. Length 0:21 in the playlist, 0:20 on the player.

So the reading at 05:30 was the public face of a scheduled film, not a fault: it was Private because it had not published yet, and the studio held the schedule the whole time.

Cover: **undetermined**. No cover file was delivered to this layer, and a maxres is not evidence of a cover's shape or design.

## 30 Dec 23:30 - nightly check

Published today on سر الإشراق, read from the public pages, not from the producer's report: **three**, the floor met.

| id | publish UTC | publish Cairo | length | title |
| --- | --- | --- | --- | --- |
| `axtYP1Esh-0` | 09:26:19 | 11:26 | 0:48 | غلط فيك؟ الرد اللي بيكسبه |
| `1OWlEU7l9pU` | 14:57:34 | 16:57 | 0:47 | قبل ما تعد، عدّ اللي عندك |
| `8YF8yq_u1q0` | 19:01:57 | 21:01 | 0:47 | كل حاجة في إيدك مستعارة |

All three answer on oembed (200). First comment on each carries `gadedhayatak.ai.studio` and is **pinned**: `1OWlEU7l9pU` and `8YF8yq_u1q0` carry the badge text «تم تثبيته من قِبل @سرالإشراق» in the comment payload; `axtYP1Esh-0` came back from the same call **without** the badge field, and the browser read its comments section as «Pinned by @سرالإشراق» - so all three are pinned, and the missing field was the fetch, not the film. The link is a live redirect to `http://gadedhayatak.ai.studio/` on all three, not plain text. maxres answers 200 at 67,624 / 97,503 / 86,720 bytes.

Closa: one publish today, `BGu8XCRHL8s` at 04:00:10 UTC / 06:00:10 Cairo (recorded at 06:08). No change across the other 18.

Covers: **undetermined** for all three. No cover file was delivered to this layer, and a served maxres is not evidence of a cover's shape or design. The look gate's L-4 and L-4b therefore have no film or cover of today's to measure here; the last measurable failure recorded is n20's frame-1 L-4 at 27.2% on the delivered film (29 Dec 17:43).

Two things this check does not establish: whether the three films are good - they are live, not judged, because no film file arrived; and nothing about claims or monetisation, which is the lane's reading.

## 31 Dec 23:30 - nightly check

Published today on سر الإشراق, read from the public pages and the channel's own playlist, not from the producer's report: **four**, the floor met.

| id | publish UTC | publish Cairo | length | title |
| --- | --- | --- | --- | --- |
| `2mM3h41imxI` | 09:26:31 | 11:26 | 0:46 | بتتعب سنين… وتوصل تلاقيه مش هو |
| `-OI6CnFa6WY` | 14:00:30 | 16:00 | 0:58 | ليه الحذر الزايد بيخدع صاحبه؟ |
| `FLkZU7w61vk` | 14:58:50 | 16:58 | 0:44 | مين بيحرس البيت وانت نايم؟ |
| `h6lTr7BsOXw` | 19:10:27 | 21:10 | 0:41 | الكلمة اللي قلتها وانت مستعجل… حد بنى عليها |

Publish test, read tonight in the browser: every one of the four watch pages carries **neither a Private nor a Scheduled badge**, and each plays. oembed answers 200 on all four, so each exists under the id the feed gives and is public. maxres answers 200 at 70,948 / 56,054 / 81,670 / 90,049 bytes. The player reports 0:45 / 0:57 / 0:43 / 0:40 against the playlist's 0:46 / 0:58 / 0:44 / 0:41 - the player rounds down by a second, and the two readings agree on all four.

Comments (بصائر only): read in the browser at 22:57 tonight - the first comment on each of the four carries `gadedhayatak.ai.studio` and is **pinned**, badge «Pinned by @سرالإشراق». No comment was posted, edited, deleted or pinned by this layer.

Covers: **undetermined** for all four. No cover file was delivered to this layer today, and a served maxres is not evidence of a cover's shape or design.

Closa: no change across 18 films. Today's Closa publish stands at `BGu8XCRHL8s` «خلي غيرك يجيب», 04:00:10 UTC / 06:00:10 Cairo, recorded at 06:08.

One observation, not a finding: the uploads playlist header says «1 unavailable video is hidden». No film of the 18 in the stored state disappeared, and nothing in the feed moved, so the hidden item is older than this state and was not identified here.

Two things this check does not establish: whether the four films are good - they are live, not judged, because no film file arrived for any of them; and their exact length from the delivered file, which the playlist and the player can only approximate to the second. Nothing about claims or monetisation, which is the lane's reading.

## 1 Jan 04:55 - the hookgate `first_text_s` correction: no recorded verdict of this layer rests on it

The parent relayed on 1 Jan 04:50 that `hookgate.py` read text held on screen for more than 60% of the film as background, so `first_text_s` came back wrong (18.1 s on a film whose text is on screen from frame 0, where 0.1 s is right), fixed in `production-skills` at `20adc55` by cutting the caption band (0.15-0.85 of the length) out of the background mask. The instruction: any old report resting on that number is suspect and gets re-measured, and a film recorded FAIL on that item gets corrected.

Checked, not assumed: **this layer never ran `hookgate.py` and never recorded `first_text_s`, an H1 row or a clause-2 verdict.** A search of the whole `/workspace/review-layer` tree (ledger, specs, gate builds, tools, evidence) returns no reference to `hookgate` and none to `first_text_s`; the ledger carries no `H1`. The tools this layer judges with are `look-gate.py`, `cover-hook.py`, `caption-shot.py`, `ayah-static.py` and `gate-rebuilt-25.py` (build rebuilt-27). Their text rows are `first_caption_resolves`, `first_caption_complete`, `first_caption_changes_early` and `closing_line`, and they read the film's own cues and drawn strings, not a background mask - so the mask fault cannot have moved any of them. `cover-hook.py` measures the hook's geometry and contrast on a delivered **cover image**; it has no time axis and no `first_text_s`.

So there is no verdict to withdraw, no film to re-measure and no report to correct for this. If a producer's slot report ever quotes `first_text_s` to this layer, it is measured again with the fixed version before it is used.

**Scope note from the same message, recorded:** the new opening-motion rule `motion_mean >= 2.0` (with `f0_motion >= 11`, 0/15 dead frames) comes from the silent-sticker corpus and **does not apply to سر الإشراق**; it would need to pass through `sir-al-ishraq-look` first. This layer therefore does not apply it. The motion rows that do gate a سر الإشراق film here stay as the parent set them on 29 Dec: `motion_present` against the 2.0 s floor and `motion_still_share` at 10% of the film, both from `gate-rebuilt-25.py` build rebuilt-27.

## 1 Jan 23:30 - nightly check

Published today on سر الإشراق, read from the public pages, not from the producer's report: **three**, the floor met.

| id | publish UTC | publish Cairo | length | title |
| --- | --- | --- | --- | --- |
| `si1jBAPf7LI` | 09:29:25 | 11:29 | 0:42 | المودة ولا الاستحمال؟ |
| `_KolMaimxkQ` | 14:59:49 | 16:59 | 0:41 | قيمتك عند مين؟ |
| `whdPUxIPHLs` | 18:52:24 | 20:52 | 0:41 | اللغو اللي بياخد وقتك |

Publish test, read in the browser at 22:35: none of the three watch pages carries a **Private** or a **Scheduled** badge, the only badge on each is the AI label, and each plays - the player reported 42 / 41 / 41 s against the feed's same titles. All three appear in the channel feed as new entries with the stamps above.

Comments (بصائر only): the first comment on each carries `gadedhayatak.ai.studio` and is **pinned** - «Pinned by @سرالإشراق» read in the browser on all three, not inferred from a comment payload. The comment fetch returned one thread per film tonight, so no zero-comment reading had to be worked around.

Covers: **undetermined** for all three. No cover file was delivered to this layer today, and a served maxres is not evidence of a cover's shape or design. The producer and the studio hold the cover proofs.

Closa: no change across 18 films, and no publish today - the newest Closa film is still `BGu8XCRHL8s` at 04:00:10 UTC / 06:00:10 Cairo on 30 Dec. The Closa RSS answered 503 on several of today's hourly checks and each one was read from the uploads playlist in the browser instead, released after the read.

Two things this check does not establish: whether the three films are good - they are live, not judged, because no film file arrived for any of them; and nothing about claims or monetisation, which is the lane's reading.
