# Sources & ledger — cartoon-sound-layers (verified 2026-12-21; re-verify before big commercial use)

## House CC0 core inventory (relevant slice, measured from catalog.json)
96 sounds, CC0-1.0 original procedural synthesis, 48kHz stereo, seed
20261219 (`sound-library-sfx/scripts/synth_library.py`). Wavs in
`~/workspace/custom-skills/sound-library-sfx/library/` (wow copy: catalog only).
- footsteps (8): step-concrete-a/b, step-wood-a/b, step-grass, step-gravel,
  walk-concrete-4steps (2.2s), run-concrete-6steps (2.0s)
- ambience (8×6s): rain-loop, street-loop, office-loop, cafe-murmur,
  market-loop, night-crickets, birds-garden, wind-loop
- cartoon (8): boing, cartoon-run, pop-mouth, slide-whistle-up/down, slip,
  squash, stretch · pop (3): pop, bubble-pop, plop
- impact (6): stamp-thump, thud-soft, thud-wood, knock-door, boom-soft,
  brake-squeak · door (4): open-creak, close, bell, lock-click
- whoosh (6), transition (5), ding (4), paper (6), clock (5), machine (10),
  ui (7), phone (4), nature (3: thunder, splash, fire), money (2), alarm (2), misc (5)
- GAPS (synth/external): breaking glass/wood/crash, bus interior, cloth,
  carpet/snow/puddle footsteps, bubbles loop, big cartoon stamp, keys.

## External sources table
| Source | Licence [verified] | Take | Avoid |
|---|---|---|---|
| Kenney (kenney.nl/assets/impact-sounds, rpg-audio, interface-sounds) | CC0, License.txt in zip, no attribution | footstep surfaces, impactGlass/Metal/Wood breaks, doors, cloth | stale hashed zip URLs — re-resolve from page |
| Openverse API api.openverse.org/v1/audio/?license=cc0 | per-file; cc0/by filter | real rain/bus/street/room recordings (Freesound previews) | NC/ND/SA; licence unverified by Openverse — confirm at source page |
| Freesound | CC0 / CC BY / CC BY-NC per file | CC0 cartoon + ambience originals | BY-NC banned; API free tier non-commercial; originals OAuth2 |
| Pixabay SFX | Pixabay Content License, commercial OK, no credit | manual one-off picks | standalone redistribution / committing raw files; Content-ID claims — keep URL |
| Sonniss GDC | royalty-free commercial, no credit | pro ambience/foley, local only | redistribution, AI training, committing raw |
| OpenGameArt | per-asset | CC0/CC BY/OGA-BY only | SA/GPL |
| BBC Sound Effects | RemArc personal/edu/research | — | EXCLUDED house rule for monetised work |
| YouTube Audio Library | YouTube-safe | YouTube-only beds | ads/client files/other platforms |

Session evidence 2026-12-21: Openverse API → Cloudflare challenge page;
Kenney hashed zip → 302 to asset page (download behind page form). Both
blocked from this VM; sample SFX therefore core-CC0 + synthesis, declared.

## Ledger template (hard gate — one row per file used)
| file | layer/cue | source (URL or synthesised+seed) | author | licence | date | attribution? | commercial_ok |
|---|---|---|---|---|---|---|---|
| footsteps-walk-concrete.wav | L2 @0:03.2 | house core footsteps/walk-concrete-4steps.wav | this skill | CC0-1.0 | 2026-12-21 | N | Y |
| breaking-glass-crash.wav | L3 @0:07.0 | synthesised, seed 20261221 | this skill | CC0-1.0 (original) | 2026-12-21 | N | Y |
| <external>.wav | L4 | <page URL> | <creator> | CC0 / CC BY 4.0 | <date> | Y/N | Y |
| 005011.mp3 (example) | L5 @VS | everyayah.com/data/Alafasy_128kbps/005011.mp3 + api.alquran.cloud ar.alafasy, sha256=<hash> | Mishary Rashid Alafasy | reciter rights — NOT CC0; personal/educational streaming per alquran.cloud terms, monetised use may be asked to remove; owner rights-confirmation status: <pending/confirmed+date> | <date> | Y — «تلاوة الشيخ مشاري بن راشد العفاسي» on screen | N until owner confirms |

Rules: row BEFORE first use; unverifiable licence = all-rights-reserved,
replace the sound; CC BY credit line goes in video description verbatim;
Pixabay/Sonniss rows must note "in-video use only, raw not redistributed".

L5 rules: recitation audio is never committed to a repo (downloaded per
production, checksum-verified per `quran-and-hadith`); the ledger row
records surah:ayah, source URL, sha256, credit shown, and the honest
rights status. Claiming CC0/commercial_ok for a recitation = ledger FAIL.
