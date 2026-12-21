---
name: cartoon-sound-layers
description: طبقات صوت الكارتون — 5-layer cartoon sound architecture for dialogue films (NO narrator): L1 character dialogue only, L2 foley, L3 cartoon SFX, L4 ambience, L5 music only when owner orders. Frame-exact sync, ducking numbers, stereo/reverb per space, licence ledger hard gate, verified source ranking (house CC0 core first). Use at the audio stage of every cartoon/dialogue film, with sound-library-sfx + professional-montage-editing.
---

# Cartoon Sound Layers — طبقات صوت الكارتون

Owner order 2026-12-21: «عايز كذا لير للساوند… وتجيب اصوات حلوة زى بتاعة
الكارتون زى مثلا صوت خطوات مطر تكسير حاجات وهكذا شوف احسن المصادر».
**NO NARRATOR (owner law, same day):** dialogue cartoon film — characters
speak with their own distinct voices (`story-voice-casting`); L1 is
characters only. A narrator track appearing by default = gate FAIL.

Companions, never lowered: `sound-library-sfx` (96-sound CC0 core, fetch
order, ledger), `sound-and-music` (cue map, silence, −14 LUFS),
`montage-editing` (layers added never traded), `professional-montage-editing`
(cut/EDL), `bounded-hill-climbing` (palette tournament).
Number labels: **[measured]** = observed/verified, **[rule]** = house law,
**[hypothesis]** = try-and-test, never quoted as fact.

## The 5 layers (always separate stems, never baked together)

| Layer | Content | Level vs dialogue [rule] | Pan / space |
|---|---|---|---|
| **L1 Dialogue** | characters only, own voice each; breaths, laughs, efforts (grunt/gasp) belong here | reference 0 dB, centre, loudest | centre (mono-safe); room reverb per space (below) |
| **L2 Foley** | footsteps per surface, cloth, doors, props, paper, keys, chair | −10…−14 dB under L1; single contact may touch −6 dB for 1 frame | pan follows screen x of the object (±30 max [hypothesis]); same reverb as L1 |
| **L3 Cartoon SFX** | pops, boings, breaking/crashes, stamp, bubbles, whoosh, slide-whistle, squash/stretch | −6…−12 dB under L1; payoff hit may equal L1 for ≤0.2s, never over a word | centre for story hits; whoosh pans with camera direction |
| **L4 Ambience** | rain, street, bus, office, night, café, market | −18…−24 dB under L1, felt not heard; crossfade 0.5–1s on place change | wide stereo bed; mono fold must not cancel |
| **L5 Music** | **ONLY when owner orders it, declared in EDL/ledger** | ducked 12–16 dB under L1 (sound-and-music: bed 18–20 dB under primary where no dialogue) | wide; instrumental only under speech |

Master [rule]: **−14 LUFS integrated ±1, true peak ≤ −1.5 dBTP**, measured
on the encoded file (`ffmpeg loudnorm` two-pass). Note: −14 is the observed
YouTube turn-down point, not a published platform target [measured,
sound-and-music §3]. Phone-speaker + mono-fold listen is mandatory.

## Per-layer craft

### L1 Dialogue — الشخصيات بتتكلم
- One voice per character, cast before script lock (`story-voice-casting`);
  effort sounds (gasp, laugh, grunt) recorded/generated in that voice.
- Intelligibility gate: dialogue ≥ +6 dB above combined L2+L3+L4+L5 at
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

### L5 Music — بس لو المالك طلب
- Default OFF for dialogue cartoon [rule, owner 2026-12-21]. If ordered:
  declare track + licence in ledger, one track per film, tempo matched to
  cut rhythm (90–110 BPM calm / 120–140 energetic [rule, sound-and-music]),
  duck under every line, drop to true silence before payoff.

## Sync, ducking, space [rule unless labelled]
- **Frame-exact:** cue peak lands on the event frame ±1 frame; sound starts
  10–20ms before the visual it belongs to [sound-and-music]. Place by
  measured `peak_at_s` from catalog, never by file start.
- **Ducking:** sidechain/manual −6…−12 dB under speech, attack 80–150ms,
  release 250–500ms [montage-editing]; ambience ducks least (continuity),
  music most. Duck, never delete a layer to save another [hard gate].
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

## Bounded hill-climb contract
- Candidates: 3 sound palettes (core-synth / Kenney-CC0 / external-curated)
  on a 10–20s slice; beam 3, ≤2 refinement rounds/stage, ≤3 final-whole.
- Objective (frozen): dialogue intelligibility 30, scene believability 25,
  sync/frame accuracy 20, restraint/anti-cheese 15, loudness/phone 10.
- Hard gates: ledger complete, no narrator-by-default, Arabic never
  masked, −14 LUFS / ≤−1.5 dBTP measured, every transition declared,
  no layer dropped to save another.
- One lever per round (e.g. foley level, then ambience choice); keep only
  improvement above noise; ledger keep/revert. Evidence: cue map, ledger,
  loudnorm JSON, peak-alignment check, phone listen (LISTEN.md 3 stamps).

## QC checklist (gate)
- [ ] L1 characters only, distinct voices, no narrator track
- [ ] Every visible contact has material foley; footsteps match surface+frames
- [ ] L3 accents ≤1/beat, story-motivated; no pop/whoosh cheese
- [ ] L4 bed matches visible place, no holes, J-cut on place change
- [ ] L5 absent, or owner-ordered + declared + ducked
- [ ] Peaks on event frames ±1; dialogue +6 dB over rest at every word
- [ ] −14 LUFS ±1, TP ≤ −1.5 dBTP measured; mono/phone pass
- [ ] Ledger complete; every transition SFX-or-declared-silence
