# SFX sources evaluated — 2026-12-19 (verify again before big commercial use; licences change)

Scoring: licence safety for monetised YouTube/commercial 30 · coverage 25 ·
quality 20 · access/API 15 · attribution burden 10. Facts checked via web
research 2026-12-19; download attempts noted honestly.

| Source | Licence | Commercial | Attribution | Access | Score | Verdict |
|---|---|---|---|---|---|---|
| **This skill core (procedural synth)** | CC0-1.0 original | ✅ | none | local, instant, deterministic | 96 | **Primary** — 96 sounds, regenerate anytime |
| **Kenney audio packs** | CC0 (License.txt in each zip) | ✅ | optional | direct zip, no account; hashed URLs go stale, re-resolve from asset page | 92 | **Primary external** — Interface 100 files, Impact ~130, UI/RPG/Digital/Sci-fi |
| **Openverse audio API** | per-file, filter cc0,by | ✅ (filtered) | CC BY = credit | keyless REST `api.openverse.org/v1/audio/` | 85 | **Fetch route** for Freesound/Jamendo CC0+BY |
| **Freesound** | per-file CC0 / CC BY / CC BY-NC | CC0+BY ✅, NC ❌ | BY = credit | account for originals; API key, OAuth2 originals; free API terms non-commercial | 78 | Use CC0/BY only, ledger per file |
| **Pixabay SFX** (owner reference) | Pixabay Content License (not CC0 since 2019) | ✅ in videos | none | **no audio API**, manual download; no standalone redistribution | 76 | Manual picks only, never commit raw files |
| **Sonniss GDC bundles** | royalty-free, lifetime, unlimited projects | ✅ | none | multi-GB zips (2024 ≈23.5GB; archive ~207GB) | 80 | Pro quality; local only, no redistribution, no AI training |
| **OpenGameArt** | per-asset CC0/BY/BY-SA/OGA-BY/GPL | CC0/BY/OGA-BY ✅ | BY = credit | direct download, licence filter | 70 | CC0/BY only; avoid SA/GPL |
| **GitHub CC0 collections** (soundkit, sfx-kit, plinkfx, barty-motion-graphics, free-sfx-library) | CC0 audio claimed per repo | ✅ if verified per file | none | git clone / shadcn / npm | 72 | Verify licence file inside before use; never blind-copy |
| **BBC Sound Effects** | RemArc: personal/educational/research | ❌ monetised/commercial | BBC credit | free browse/download | — | **EXCLUDED** unless paid licence bought |
| **YouTube Audio Library** | YouTube-safe | ✅ inside YouTube | some tracks | manual, YouTube Studio | 65 | Safe on YouTube only; not for ads/client files |

## Download evidence this session
- Kenney direct zips (5 packs): server returned 199-byte non-zip responses
  from this VM — **download blocked here**; fetch recipe in
  `scripts/fetch_sound.py` re-resolves from the asset page. Core library
  therefore ships synthesised CC0 + Kenney as first external route.
- External repo clones are not copied into this skill: licence claims in a
  repo description are claims to verify per file (cc0-sfx-frame-exact rule),
  and raw third-party audio does not travel into Moaaz's repos without a
  verified ledger row.

## Licence hard rules
1. CC BY-NC, BBC RemArc, Sampling+ = banned for monetised/commercial video.
2. Pixabay/Sonniss: use inside finished videos; never redistribute raw files
   standalone or commit them to public repos.
3. Every external file: ledger row (source URL, author, licence, date,
   attribution Y/N, commercial_ok) BEFORE first use.
4. Content-ID claims can still happen on legal audio; keep page URL +
   licence link to dispute.
