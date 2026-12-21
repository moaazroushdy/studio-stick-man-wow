---
name: cartoon-sound-layers
description: طبقات صوت الكارتون — 5-stem cartoon sound architecture for dialogue films (NO narrator): L1 dialogue, L2 foley, L3 cartoon SFX, L4 ambience, L5 Qur'an recitation (Mishary Rashid Alafasy) on its OWN stem mounted in the montage — dialogue muted during the verse, ambience ducked -14 dB, paginated verse text synced to the recitation, fades, -14 LUFS / TP -1.5 dBTP, licence ledger hard gate, WAV stem delivery + per-stem QC, tested ffmpeg mounting recipe. Music is not a default stem (owner order only, then L6). Use at the audio/montage stage of every cartoon/dialogue film, with sound-library-sfx + quran-and-hadith + professional-montage-editing.
---

# Cartoon Sound Layers — طبقات صوت الكارتون

Owner order 2026-12-21: «عايز كذا لير للساوند… وتجيب اصوات حلوة زى بتاعة
الكارتون زى مثلا صوت خطوات مطر تكسير حاجات وهكذا شوف احسن المصادر».
**NO NARRATOR (owner law, same day):** dialogue cartoon film — characters
speak with their own distinct voices (`story-voice-casting`); L1 is
characters only. A narrator track appearing by default = gate FAIL.

Companions, never lowered: `sound-library-sfx` (96-sound CC0 core, fetch
order, ledger), `quran-and-hadith` (Alafasy source/verification/text/credit
law — this skill owns only how L5 is mounted, ducked, paginated and QC'd),
`sound-and-music` (cue map, silence, −14 LUFS), `montage-editing` (layers
added never traded), `professional-montage-editing` (cut/EDL),
`bounded-hill-climbing` (palette tournament).
Number labels: **[measured]** = observed/verified, **[rule]** = house law,
**[hypothesis]** = try-and-test, never quoted as fact.

## The 5 layers (always separate stems, never baked together)

| Layer | Content | Level vs dialogue [rule] | Pan / space |
|---|---|---|---|
| **L1 Dialogue** | characters only, own voice each; breaths, laughs, efforts (grunt/gasp) belong here | reference 0 dB, centre, loudest | centre (mono-safe); room reverb per space (below) |
| **L2 Foley** | footsteps per surface, cloth, doors, props, paper, keys, chair | −10…−14 dB under L1; single contact may touch −6 dB for 1 frame | pan follows screen x of the object (±30 max [hypothesis]); same reverb as L1 |
| **L3 Cartoon SFX** | pops, boings, breaking/crashes, stamp, bubbles, whoosh, slide-whistle, squash/stretch | −6…−12 dB under L1; payoff hit may equal L1 for ≤0.2s, never over a word | centre for story hits; whoosh pans with camera direction |
| **L4 Ambience** | rain, street, bus, office, night, café, market | −18…−24 dB under L1, felt not heard; crossfade 0.5–1s on place change | wide stereo bed; mono fold must not cancel |
| **L5 Qur'an recitation** | **Mishary Rashid Alafasy only, own stem, mounted in montage** (never narrator/TTS/character voice, never baked into L1/L4) | reference while it plays: L1/L2/L3 **muted**, L4 ducked **−14 dB** (see §L5) | as delivered (stereo preserved); no reverb/EQ/comp added |

Master [rule]: **−14 LUFS integrated ±1, true peak ≤ −1.5 dBTP**, measured
on the encoded file (`ffmpeg loudnorm` two-pass). Note: −14 is the observed
YouTube turn-down point, not a published platform target [measured,
sound-and-music §3]. Phone-speaker + mono-fold listen is mandatory.

## Per-layer craft

### L1 Dialogue — الشخصيات بتتكلم
- One voice per character, cast before script lock (`story-voice-casting`);
  effort sounds (gasp, laugh, grunt) recorded/generated in that voice.
- Intelligibility gate: dialogue ≥ +6 dB above combined L2+L3+L4 (+L6 if ordered) at
  every word [rule, from sound-and-music §7]; quiet words ≥ +5 dB.
- Never speed dialogue past 1.08x to fit a shot [rule]; trim words instead.
- Egyptian/Cairene pronunciation where Arabic: garbled/Gulf/fusha = veto
  regardless of score [rule].

### L2 Foley — صوت الحاجات الحقيقية
- **Every visible contact gets a sound of its material** [rule]:
  wood/metal/paper/cloth/water/glass. A landing without a thud = shape moving.
- Footsteps per surface, matched to footfall frames: concrete, wood, grass,
  gravel, carpet, snow, puddle/rain-wet. Alternate a/b takes + ±5% pitch
  [hypothesis] so steps never machine-gun identically. Step rate follows
  the walk cycle, not a metronome.
- Cloth on big gestures/turns only (every move = noise); doors: handle →
  creak → latch as 3 cues; props: pick-up, put-down, slide each declared.
- Core inventory [measured 2026-12-21, catalog.json]: footsteps 8
  (concrete a/b, wood a/b, grass, gravel, walk-4, run-6), door 4, paper 6,
  impact 6 (stamp-thump, thud-soft/wood, knock, boom-soft, brake-squeak).
  **Gaps in core:** cloth, carpet/snow/puddle steps, keys, chair scrape —
  synthesise or Kenney RPG/Impact (below).

### L3 Cartoon SFX — أصوات الكارتون
- Vocabulary: pop/bubble-pop/plop, boing, slide-whistle up/down, slip,
  squash, stretch, cartoon-run, whoosh (soft/fast/whip/reverse/sub),
  stamp, breaking glass/wood, crash, ding, riser, sparkle.
- Core inventory [measured]: cartoon 8, pop 3, whoosh 6, transition 5,
  ding 4. **Gaps:** breaking/crash (none in core!), bubbles loop, big
  cartoon stamp — synthesised 2026-12-21 for the sample (see ledger in
  `your_files/stickman-wow-notanextra-style/sample_short/sfx/LEDGER.md`).
- Rationing [rule]: ≤1 accent per beat, 2–3 punctuation hits per Short;
  pop-on-every-caption and whoosh-on-every-cut = cheese = QC fail.
  Cartoon SFX exaggerate the *story* beat (idea pop, stamp verdict,
  breaking = consequence), never decorate idle motion.
- Pitch follows emotion [hypothesis]: rising = hope/question, falling =
  fail/verdict; declare direction in the cue map.

### L4 Ambience — أجواء المكان
- One bed per place, J-cut 0.3–1.0s before picture on place change
  (audio glue); never an ambience hole inside a scene [rule].
- Core inventory [measured]: 8 beds × 6s — rain, street, office, café,
  market, night-crickets, birds-garden, wind. **Gap:** bus/vehicle interior,
  classroom, kitchen — synthesised bus bed 2026-12-21; others synth/Kenney/
  Openverse-CC0.
- Rain: bed + occasional drip accents (L2) reads wetter than bed alone
  [hypothesis]; thunder is L3 punctuation, once, not a loop.

### L5 Qur'an recitation — التلاوة على ستيم لوحدها (owner law 2026-12-21)
- **Own stem, always.** The verse is never baked into dialogue, ambience or
  the master before QC: it is placed (`adelay` only) on `L5_quran.wav`,
  full film length, silence elsewhere, so the gate can diff it against the
  verified source file (sha256 + duration, `quran-and-hadith` §3/§5).
- **Source/verification** per `quran-and-hadith`: Alafasy via
  api.alquran.cloud `ar.alafasy` / everyayah `Alafasy_128kbps/SSSAAA.mp3`,
  checksum-matched, text `quran-uthmani`. Audio file is **never committed
  to a repo** (reciter rights); downloaded per production, ledger row with
  surah:ayah, URL, sha256, credit line. Monetised use = possible commercial
  use — owner confirms rights before relying on it (quran-and-hadith §7);
  the ledger records that status honestly, never as "CC0".
- **Forbidden on L5 [veto]:** time-stretch (`atempo`), pitch shift, loop,
  cut inside the verse, EQ, compression, added reverb, music under it,
  character/narrator reading over or instead of it, reciter credit without
  the actual recitation audio (false attribution). Only placement delay +
  the single master loudness gain (applied to the whole mix) may touch it.
- **Mounting in the montage [rule]:** the verse beat is planned in the EDL
  at script stage with its own duration (recitation length + guards), not
  squeezed into a dialogue gap. Picture goes still/quiet for the verse
  (ai-cinema-director recitation law): no moving counters, no new action
  competing with it. J-cut: ambience duck + picture settle start 0.5s
  before the first recited word; L-cut out: text page holds 0.8s after the
  last word before dialogue resumes.
- **Ducking/mute map during the verse [rule, measured target]:**
  | Stem | During verse | Ramp |
  |---|---|---|
  | L1 dialogue | **muted (−∞)**, plus 0.4s guard silence before/after | fade out 120ms ending ≥0.4s before verse start; fade in 150ms starting ≥0.4s after verse end |
  | L2 foley | **muted / no new cues** (a footstep under recitation = FAIL) | fade 120ms with L1 |
  | L3 cartoon SFX | **muted / no accents** | fade 120ms with L1 |
  | L4 ambience | **ducked −14 dB** from its pre-verse level (≥12 dB hard floor, quran-and-hadith) | down-ramp 0.5s before verse, hold, up-ramp 0.8s after |
  | L6 music (if ordered) | **muted** for the whole verse + guards | fade 300ms |
  Duck depth is **measured**, not assumed: compare L4 RMS in the verse
  window vs the 2s before the ramp; −14.0 ±1 dB = PASS (recipe in
  `references/montage-mounting-ffmpeg.md`).
- **Paginated verse text, synced [rule]:** verse text is shown as pages
  (verse-page law), never one wall of text and never word-by-word karaoke
  over recitation.
  - Text = verified mushaf text with full tashkeel, character-exact vs the
    API text; surah/ayah label isolated outside ﴿ ﴾, e.g. `(النجم: ٣٩)`,
    never glued to the last letter; Amiri/Scheherazade, never Kufi;
    native-1080 render, enlarged proof frame before render.
  - Page breaks at natural waqf/phrase boundaries (human-checked), 1 page
    if the verse is short; each page 2.5–6s on screen, whole verse block
    8–12s typical — if the recitation is longer, pages follow the audio,
    never the reverse (audio is never trimmed to fit pages).
  - Sync: page *i* appears at (onset of its first recited word − 100ms)
    and leaves at (onset of next page's first word − 100ms); last page
    holds until verse end + 0.8s. Word onsets from forced alignment or
    manual marking on the waveform, recorded in the EDL as
    `verse_pages: [{page, text, t_in, t_out}]`; page change = soft
    crossfade 150–250ms, no pop/slide/SFX on page change.
  - Credit «تلاوة الشيخ مشاري بن راشد العفاسي» visible under the text /
    on the end card whenever L5 audio is present.
- **Fades [rule]:** no fade is applied to the recitation waveform itself
  (first/last word intact); all fades live on the *other* stems and on
  the text pages, per the map above. Film head/tail: master fade-in
  ≤0.3s / fade-out 0.5–1s only where the EDL declares it, never eating a
  word or a verse edge.

### L6 Music — بس لو المالك طلب (not a default stem)
- Default OFF for dialogue cartoon [rule, owner 2026-12-21]. If ordered:
  it becomes stem `L6_music.wav`, declared track + licence in ledger, one
  track per film, tempo matched to cut rhythm (90–110 BPM calm / 120–140
  energetic [rule, sound-and-music]), ducked 12–16 dB under L1, **muted
  during any L5 verse**, drop to true silence before payoff.

## Sync, ducking, space [rule unless labelled]
- **Frame-exact:** cue peak lands on the event frame ±1 frame; sound starts
  10–20ms before the visual it belongs to [sound-and-music]. Place by
  measured `peak_at_s` from catalog, never by file start.
- **Ducking:** sidechain/manual −6…−12 dB under speech, attack 80–150ms,
  release 250–500ms [montage-editing]; ambience ducks least (continuity),
  music most. Duck, never delete a layer to save another [hard gate].
  **Verse exception (§L5):** L1/L2/L3/L6 mute, L4 −14 dB — muting for the
  verse is the declared design, not "deleting a layer".
- **Reverb per space** (one space = one reverb, L1+L2 share it):
  small room RT60 ~0.3s, office/classroom ~0.5s, hall/station ~1.2s,
  outdoors = none + early reflections only [hypothesis starting points —
  tune by ear, log final]. Mismatched reverb between voice and foley is
  the #1 "cheap AI film" tell.
- **Stereo:** dialogue centre always; foley pan = object screen x;
  ambience wide; nothing story-critical only in one ear (mono check).
- **Every transition declares SFX or deliberate silence + reason** [rule];
  designed silence 0.3–0.8s before verdict/reveal, bed to true silence.

## Sources — ranked, licences verified (detail: references/sources-and-ledger.md)
1. **House CC0 core** (`sound-library-sfx`, 96 procedural sounds, CC0-1.0,
   seed 20261219) — first, instant, no attribution. Note [measured
   2026-12-21]: wow repo copy carries `catalog.json` but the `library/`
   wavs live in `~/workspace/custom-skills/sound-library-sfx/library/`.
2. **Synthesise** (filtered noise + resonant partials) — CC0 by creation;
   best for cartoon/breaking/UI and anything licence-risky. Declared as
   generated in ledger, never passed off as recorded.
3. **Kenney audio packs — CC0** [verified: pack pages + License.txt in zip;
   Impact ~130 files incl. footstep_carpet/concrete/grass/snow/wood,
   impactGlass/Metal/Wood; RPG Audio doors/cloth/coins]. Take: footsteps
   surfaces + glass/metal breaks the core lacks. Avoid: none licence-wise;
   hashed zip URLs go stale — re-resolve from asset page, verify License.txt.
4. **Openverse API** (`api.openverse.org/v1/audio/`, keyless) filter
   `license=cc0` (CC BY only with credit line). Take: real rain/bus/street
   recordings. Avoid: NC/ND/SA; Openverse does not verify licences —
   confirm on the source page (`foreign_landing_url`) before use.
5. **Freesound** per-file: CC0 free, CC BY credit, **CC BY-NC banned**
   [rule]. Originals need OAuth2; free API terms non-commercial — prefer
   Openverse route / manual download + ledger.
6. **Pixabay SFX** — Pixabay Content License (not CC0): commercial in
   videos OK, no attribution, **no standalone redistribution** (never
   commit raw files to a repo), no audio API, manual download, ledger row.
   Content-ID claims possible — keep page URL to dispute.
7. **Sonniss GDC bundles** — royalty-free commercial, no attribution;
   local use only, never redistribute raw, no AI training.
8. **BBC Sound Effects — EXCLUDED** [house rule]: RemArc licence is
   personal/educational/research only; monetised use needs paid licence.
   Also banned: CC BY-NC, Sampling+, CapCut/TikTok rips, "free" with no
   licence text (= all-rights-reserved until proven otherwise).

Download honesty [measured 2026-12-21]: Openverse API returned a
Cloudflare challenge and Kenney's hashed zip URL redirected to the asset
page from this VM — external downloads blocked this session, so sample
beats use core CC0 + declared synthesis. Retry routes are in references.

## Licence ledger — hard gate
No ledger row = sound not usable; missing row / unlicensed audio / NC or
BBC file = **FAIL, no score overrides** [rule]. Template + filled sample:
`references/sources-and-ledger.md`. Every film ships `LEDGER.md` beside
the mix: file, layer, cue time, source URL or "synthesised (recipe/seed)",
licence, author, date, attribution required Y/N, commercial_ok.

## Stem delivery — WAV, full length, per-stem QC [hard gate]
Every film package ships, beside the master, in `stems/`:
`L1_dialogue.wav L2_foley.wav L3_cartoon_sfx.wav L4_ambience.wav
L5_quran.wav` (+ `L6_music.wav` only if ordered) and `MASTER.wav`.
- Format [rule]: **48 kHz, 24-bit PCM WAV, stereo** (L1 may be dual-mono),
  every stem **exactly the film duration** (silence where inactive),
  sample-aligned to the master (same start sample), no loudnorm baked into
  individual stems (master gain only, declared in the QC sheet).
- **Null test [rule]:** sum of stems (at declared gains) − MASTER(pre-
  loudnorm) must null to ≤ −60 dBFS RMS; a stem that does not sum to the
  master is a wrong stem, whatever it sounds like alone.
- `STEM_QC.md` per film, one row per stem: duration, sample rate/bit
  depth, integrated LUFS, true peak, max/RMS in verse window (L1/L2/L3/L6
  must read silence ≤ −60 dBFS there; L4 duck measured −14 ±1 dB; L5
  sha256/duration vs verified source), ledger rows complete Y/N, PASS/FAIL.
  Commands: `references/montage-mounting-ffmpeg.md` §QC.
- Master loudness [rule]: **−14 LUFS integrated ±1, TP ≤ −1.5 dBTP**,
  two-pass `loudnorm` (measure → linear apply), re-measured on the final
  encoded file (AAC/MP4), not only on the WAV. LRA reported; dialogue
  intelligibility and mono/phone checks still mandatory after loudnorm.

## Montage mounting recipe (ffmpeg)
Canonical, tested recipe: `references/montage-mounting-ffmpeg.md` —
verse placement by `adelay`, L1/L2/L3 mute windows + fades by `volume`
expressions, L4 −14 dB duck window, `amix=normalize=0`, stem export,
two-pass loudnorm, and the measurement commands for duck depth, verse-
window silence, null test and final LUFS/TP. Hand-rolled one-off filter
graphs that skip the measurements = QC FAIL.

## Bounded hill-climb contract
- Candidates: 3 sound palettes (core-synth / Kenney-CC0 / external-curated)
  on a 10–20s slice; beam 3, ≤2 refinement rounds/stage, ≤3 final-whole.
- Objective (frozen): dialogue intelligibility 30, scene believability 25,
  sync/frame accuracy 20, restraint/anti-cheese 15, loudness/phone 10.
- Hard gates: ledger complete (incl. L5 recitation row + rights status),
  no narrator-by-default, Arabic never masked, verse stem unaltered +
  dialogue silent in verse window + L4 duck −14 ±1 dB measured, paginated
  text synced + proof frame, stems WAV full-length + null test,
  −14 LUFS / ≤−1.5 dBTP measured on encoded master, every transition
  declared, no layer dropped to save another (verse mute map excepted).
- One lever per round (e.g. foley level, then ambience choice); keep only
  improvement above noise; ledger keep/revert. Evidence: cue map, ledger,
  loudnorm JSON, peak-alignment check, phone listen (LISTEN.md 3 stamps).

## QC checklist (gate)
- [ ] L1 characters only, distinct voices, no narrator track
- [ ] Every visible contact has material foley; footsteps match surface+frames
- [ ] L3 accents ≤1/beat, story-motivated; no pop/whoosh cheese
- [ ] L4 bed matches visible place, no holes, J-cut on place change
- [ ] L5 = Alafasy own stem, unaltered (adelay only), sha256/duration
      verified, credit shown, ledger row + rights status recorded
- [ ] Verse window: L1/L2/L3(/L6) silent ≤ −60 dBFS, L4 duck −14 ±1 dB
      measured, guards 0.4s, fades per §L5 map, picture still/quiet
- [ ] Verse pages: exact mushaf text, waqf breaks, t_in = word onset
      −100ms, 2.5–6s/page, last page +0.8s, proof frame passed
- [ ] L6 music absent, or owner-ordered + declared + ducked + verse-muted
- [ ] Stems WAV 48k/24-bit full-length in `stems/`, STEM_QC.md complete,
      null test ≤ −60 dBFS
- [ ] Peaks on event frames ±1; dialogue +6 dB over rest at every word
- [ ] −14 LUFS ±1, TP ≤ −1.5 dBTP measured; mono/phone pass
- [ ] Ledger complete; every transition SFX-or-declared-silence
