---
name: sound-library-sfx
description: مكتبة أصوات شاملة — fetch/select/synthesise ANY sound (footsteps خطوات, clock ticks دقة ساعة, whoosh, paper, printer, conveyor, stamp, SMS, ambience, cartoon movement) from a licensed core library + approved external sources, and mix it as separate layers beside the narration. Use in EVERY video pipeline at the audio stage.
---

# Sound Library SFX — مكتبة الأصوات الشاملة

Owner order 2026-12-19: a sound skill that can get any sound — footsteps,
clock ticks, movement, element foley — gathering the best sounds from the
best sources, wired into all video repos and every pipeline as **separate
audio layers beside the speaker's voice**.

Companions (never lowered): `transition-sounds-sound-design` (every-transition
sound law), `cc0-sfx-frame-exact` (per-file licence ledger, peak placement),
`audio-synthesis-foley` (procedural synthesis), explainer
`26-audio-sfx-music-sync`, motion-clone `references/audio-guide.md`,
`bounded-hill-climbing` (palette tournament on a 10–20s slice, beam 3).

## The layers (always separate, never baked into narration)

| Layer | Content | Level rule |
|---|---|---|
| A Narration | golden announcer / dialogue | loudest, centred; everything ducks under it |
| B Element foley | sounds of things inside the scene (printer, conveyor, stamp, footsteps, clock) | −10…−14 dB under voice, on the visual event frame |
| C Transition SFX | whoosh/pop/riser/page, direction = camera direction | peak on the cut frame, max ~1 per scene change |
| D Ambience | place bed (office/street/rain/café), crossfade 0.5–1s | −18…−24 dB under voice, felt not heard |
| E Music | ONLY when ordered | ducked 12–16 dB under voice; no-music default for golden-voice pieces |

Master: **−14 LUFS integrated, true peak ≤ −1.5 dBTP**, voice intelligible
on a phone speaker. Deliberate silence (0.3–0.8s) before verdict/reveal is a
designed cue, declared in the ledger with its reason.

## Core library (ships with this skill)

`library/<category>/*.wav` — **96 original procedural sounds, CC0-1.0**,
48 kHz stereo, generated deterministically by `scripts/synth_library.py`
(seed 20261219; regenerate = same bytes). Categories: footsteps, clock,
whoosh, transition, pop, ding, ui, paper, machine, impact, phone, alarm,
door, ambience, cartoon, nature, money, misc. `catalog.json` carries per-file
duration, peak dBFS, **peak_at_s** (place by measured peak, ±1 frame),
licence, provenance, Arabic+English keywords. No ledger row = not usable.

Search it in Arabic or English:
```
python3 scripts/search_sounds.py خطوات
python3 scripts/search_sounds.py "clock tick"
python3 scripts/search_sounds.py إيصال طابعة --json
```

## Getting a sound that is not in the core (in this order)

1. **Core library first** (above) — instant, CC0, no attribution.
2. **Synthesise it** — extend `synth_library.py` recipes (filtered noise +
   resonant partials + envelopes); generated = CC0, documented as generated.
   Best for UI/cartoon/machine/UI ticks and anything licence-risky.
3. **Kenney audio packs (CC0)** — Interface/Impact/UI/RPG/Digital/Sci-fi;
   direct zip from kenney.nl asset page (re-resolve the hashed URL from the
   page if it 404s; verify `License.txt` inside the zip says CC0 before use).
4. **Openverse audio API (keyless)** — `api.openverse.org/v1/audio/`,
   filter `license=cc0,by` only; CC BY = credit line mandatory in description.
5. **Freesound** — per-file licence: CC0 free, CC BY credit, **CC BY-NC
   banned** for monetised/commercial. API needs a free key; originals need
   OAuth2; free API terms are non-commercial — commercial API use is
   negotiated with UPF, so prefer Openverse/manual download + ledger.
6. **Pixabay sound effects** (owner's reference) — Pixabay Content License:
   commercial use in videos OK, no attribution, **no standalone
   redistribution** (never ship the raw file in a repo/pack), no audio API —
   manual download per sound, ledger row with page URL.
7. **Sonniss GDC bundles** — royalty-free commercial, no attribution, huge
   pro WAV libraries; never redistribute as sounds, no AI training. Local
   use only, do not commit raw files to repos.
8. **BBC Sound Effects — EXCLUDED** for commercial/monetised work (RemArc:
   personal/educational/research only; commercial = paid licence).
   OpenGameArt: per-asset licence, CC0/CC BY/OGA-BY only, avoid SA/GPL.

Full scored evaluation: `references/sources-evaluated.md`.
Fetch recipes + licence gates: `scripts/fetch_sound.py --help`.

## Pipeline wiring (every video repo)

Audio stage, after voice timing exists, before final render/QC:
1. Derive cues from storyboard: every element arrival, transition, and
   character action declares sound **or deliberate silence + reason**,
   sync word/frame, layer (B/C/D), source, ducking — the SFX ledger.
2. Resolve each cue: core → synthesise → approved external (ledger row
   before first commercial use; unverifiable = all-rights-reserved, replace).
3. Mix layers separately (`scripts/mix_layers.py`), peaks on event frames,
   duck under narration, loudnorm measure on the final file.
4. QC gate hard-fails: missing ledger row, unlicensed audio, SFX masking
   Arabic consonants/numbers, no loudness measurement, whoosh-on-every-cut
   cheese, ambience mismatching the visible place.

## Arabic taxonomy (brief → file)

خطوات=footsteps · دقة ساعة=clock tick · وش/انتقال=whoosh · بوب=pop ·
دينج=ding · إيصال/ورق=paper/receipt · طابعة=printer · سير متحرك=conveyor ·
ختم=stamp · رسالة/اهتزاز=sms buzz · إنذار=alarm · باب=door ·
أجواء=ambience · مطر=rain · مكتب=office · شارع=street · كرتون=cartoon ·
رايزر=riser · كليك=click · كتابة=typing · فلوس=coin/cash.
Full map in `references/taxonomy-ar-en.md`; `search_sounds.py` understands both.

## Bounded hill-climb contract
- Candidates: 3 sound palettes (core-synth / Kenney-CC0 / external-curated)
  screened on a 10–20s slice; beam 3, max 2 refinement rounds, 3 final.
- Objective: voice intelligibility 30, scene believability 25, sync/frame
  accuracy 20, restraint/anti-cheese 15, loudness/phone 10.
- Hard gates: licence ledger complete, Arabic never masked, −14 LUFS /
  ≤−1.5 dBTP measured, every transition declared.
- Evidence: SFX ledger, loudnorm JSON, peak-alignment check, phone listen.

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
