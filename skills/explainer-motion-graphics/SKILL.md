---
name: explainer-motion-graphics
description: Explainer + motion-graphics adapter (owner order 2026-12-19) — merges the storytelling-explainer-video pipeline (problem story, bright colour, layered motion, 2.5D camera, character continuity, style-bible proof frame, audio SFX sync) and motion-graphics-style-clone numeric motion language INTO studio-stick-man-wow, so a 16:9 explainer starring a recurring character (e.g. the Closa photoreal hero) is produced with wow's gates: viral Stage 0 adapted to explainer, bounded hill-climbing tournaments, pixar-grade START-FRAME APPROVAL GATE, fine-arts beauty rubric, golden Egyptian voice, multi-layer element SFX. Use for any explainer/teaching film in this repo; not for vertical stickman shorts (story-and-hook lane).
---

# Explainer Motion Graphics — دمج بايبلاين الشرح والموشن في wow

Owner order 2026-12-19: "ادمج البايبلاين مع sticky man wow واعمل فيديو يشرح
كافكا بنفس شخصية فيديوهات كلوزا بجرافكس حلوة وألوان فاتحة وموشن جرافكس
وكاميرا رهيبة وكذا لاير للصوت غير اللي بيتكلم علشان أصوات العناصر جوه".
This skill is the adapter: it does not replace any wow gate, it routes the
explainer pipeline through them. A parked file is not a merge — every stage
below names the owning skill and the artifact it must produce.

## Stage map (explainer repo → wow owner → artifact)

| # | Stage | Explainer source | wow owner / gate | Artifact |
|---|---|---|---|---|
| 0 | Front gate | 16-viral-opening, 30-trend-mining | bounded-hill-climbing Stage 0 (explainer rubric: restate 30 / retention 25 / opening stake 15 / share-save 15 / craft 15) | V0 artifact + climb contract, frozen before script |
| 1 | Problem story + script | 01, 02, 16, 18, 19, 35-presentation-opening | creative-script, emotional-voice-storytelling | SCRIPT: دخلة جامدة (topic+stake+open question muted ≤2s), definition LAST, But/Therefore |
| 2 | Look / proof frame | 14-bright-colour, 17, 20-modern-illustration, 25-style-bible-proof-frame | pixar-grade-motion-craft START-FRAME APPROVAL GATE + fine-arts-character-drawing (avg ≥8, no axis <7) + first-time-right-art tournament | 3 diverse proof frames from the REAL render stack, 168px + grayscale checks, owner approval before any full render |
| 3 | Motion design | 09-layered-motion, 23-3d-25d-depth-camera, 24-character-continuity-rig, 15-character-animation | movement-and-animation, cinematography, camera-angles, closa-layers-character-motion (L0–L4, parallax, reset ~2s, still ≤3s) | storyboard: per-scene layer stack, camera move, character action, MG template |
| 4 | Motion language | motion-graphics-style-clone (numeric spec) | render-pipeline | parameterized templates: easing/stagger/overshoot in ms + cubic-bezier, never eyeballed |
| 5 | Voice | 04-golden-announcer, 05/13-pronunciation | egyptian-golden-announcer-voice + arabic-ai-voice-pronunciation (garbled Arabic = veto), captions-artistry, arabic-video-typography (words only) | voice.txt + captions.txt, transcribe-back, -16 LUFS |
| 6 | Multi-layer audio | 26-audio-sfx-music-sync | audio-synthesis-foley + audio-library, sound-and-music | SFX_LEDGER: narration / element foley / transition SFX / ambience as separate layers; every transition+element arrival has a sound or declared deliberate silence+reason, sync word/frame, source, ducking |
| 7 | Render | 06-render-engines, 28-deterministic-render-qc | render-pipeline, gate.py, qa-gate | HTML/GSAP-or-equivalent deterministic frames → FFmpeg; motion_qa strip; gate verdict |
| 8 | Verdict + climb | 08-qc-gates | bounded-hill-climbing final-whole round, virality-analyzer BEFORE/AFTER where applicable | HILL_CLIMB_LEDGER with kept/rejected candidates and scores |

## Hard rules carried in (never lowered)
- Character acts every shot; no static slide / talking-head-only / text-card-only
  (closa-animation-only). Motion reset ~2s, longest still ≤3s.
- Layer stack L0 background → L1 midground props → L2 character → L3 foreground
  FX → L4 text/captions, real parallax on camera moves (closa-layers).
- Palette is declared per film in the style bible. Owner's 2026-12-19 Kafka
  order (light bright colours) OVERRIDES the Closa gold/black fingerprint for
  that film; gold survives only as a small accent. Record the exception in PLAN.
- No generated text baked into AI imagery; all text typeset in the render layer.
  Arabic split by words only, never characters.
- Character identity lock: same hero across scenes via reference-frame identity
  plates (generated/painted art at the beauty bar; code composites and animates
  approved art, never originates crude final character drawing).
- No invented product/company figures; unverified numbers are flagged, not stated.
- Local commits only until owner confirms push.

## Scene / background / faces wiring (2026-12-19)
Stage 2 (look) additionally requires element-distribution (real-place layout sketch gate: exam/classroom desk grid rows x columns + aisles, collision checks) + scene-composition (three planes,
silent-read gate) + background-art (L0/L1 set, palette HEX lock, Arabic
signage in render layer). Stage 3 (motion) additionally requires
background-motion (ambient loop table + subtlety budget + SFX hooks into
the Stage 6 ledger) + faces-expressions (expression sheet, neck-attachment
invariant, gaze-before-head, blink cadence). Proof frame must pass all four
skills' gates before owner approval is requested.

## Premium glass channel (owner order 2026-12-19, Kafka v3 full film)
Flat belt/stripe diagrams are BANNED as final art («ايه الحزام اللي ماشي دا»).
Explainer systems render as a glass topic channel: glass panel + header bar,
3 numbered slot-queue partition lanes, glowing receipt cards with trails,
offset bookmark flags, consumer reader heads with scan beams, counter
dashboard card. Tournament (A belt 52 / B glass 92 keep / C neon 80 /
D isometric 66), numeric motion language, palette and reuse rule:
`references/premium-glass-channel-style-spec.md`. Working template:
`templates/kafka-glass-channel-scenes.js` (channel(), card(), chip(),
nodeBox(), readerHead(), stampCheck(), background loops, hero director).
Proof: `assets/glass-topic-channel-proof.jpg`,
`assets/contact-sheet-14-scenes.jpg`.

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
