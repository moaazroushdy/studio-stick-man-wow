# The 2D documentary engine

The working Step 5 of [`skills/2d-documentary`](../../skills/2d-documentary/SKILL.md): 2D cut-out
characters standing inside a real Three.js set, filmed by a camera that floats, rendered frame by
frame with Remotion.

It proves the frame, not the film. What is in here is one set, one rig, one beat.

## Install and run

Needs Node 20 or newer. This is the one part of this repository that is not Python, so its packages
live in `package.json` here rather than in the root `requirements.txt`.

```
npm install
npm run check        # stage and camera clearance, by calculation, before any render
npm run beat         # out/beat01.mp4, 1920x1080, 30 fps, 6 s
npm run sheet        # out/character-sheet.png (gate 5a)
npm run contact      # out/contact-sheet.jpg, one frame every half second
```

On a machine with a graphics card, `npm run beat` uses Remotion's defaults. On a cloud box with no
graphics card, point it at a local Chrome and software WebGL:

```
CHROME_PATH=/usr/bin/google-chrome GL=swangle npm run beat
```

Rendering a long beat on a machine without a graphics card does not fit in one command timeout, so
render it in chunks and join them:

```
npx remotion render src/index.ts Beat01 out/f0 --sequence --frames=0-89 \
  --browser-executable=/usr/bin/google-chrome --gl=swangle --concurrency=1
npx remotion render src/index.ts Beat01 out/f1 --sequence --frames=90-179 \
  --browser-executable=/usr/bin/google-chrome --gl=swangle --concurrency=1
ffmpeg -framerate 30 -pattern_type glob -i 'out/f0/element-*.jpeg' -c:v libx264 -pix_fmt yuv420p out/s0.mp4
ffmpeg -framerate 30 -pattern_type glob -i 'out/f1/element-*.jpeg' -c:v libx264 -pix_fmt yuv420p out/s1.mp4
printf "file 's0.mp4'\nfile 's1.mp4'\n" > out/list.txt
ffmpeg -f concat -safe 0 -i out/list.txt -c copy out/beat01.mp4
```

`--sequence` writes frames rather than a file, so a chunk that is killed by a timeout leaves its
finished frames on disk instead of losing the whole render.

## What it costs

Measured on the machine this was written on: one vCPU, no graphics card, software WebGL
(`--gl=swangle`), 1920x1080.

| | measured |
| --- | --- |
| one frame | 0.89 s |
| one second of finished video (30 frames) | 27 s of render |
| the 6 s beat in `out/` (180 frames) | 2 min 38 s of render, plus about 12 s of bundling |
| a 32 s film (960 frames), extrapolated | about 14 min |
| a 12 minute film (21,600 frames), extrapolated | about 5.3 hours |

The extrapolations assume the same set. A set with more geometry costs more per frame; the spec's
own note is that the most detailed set in its reference ran under one frame per second, which is
where this number lands.

## What is in here

| part | file |
| --- | --- |
| the rig: four views, nine expressions, seven poses, layered clothing, shade, highlight, ink outline | `src/rig/paint.ts` |
| the view chosen from the angle between facing and camera | `src/rig/views.ts` |
| one character in the set: a flat card, always facing the camera, with a soft ground shadow | `src/rig/Character.tsx` |
| one 3D set: toon fills, an ink outline on every object, practical lamp, hero object, dust in the beam | `src/sets/PollingPlace.tsx` |
| the camera: one Catmull-Rom move, eased once over the whole path, with a hand-held drift | `src/camera/FloatCamera.tsx` |
| the approved angle list and the orbit formula every camera position comes from | `src/camera/angles.ts` |
| limbs and mouths on twos | `src/lib/twos.ts` |
| seeded randomness, so two renders are identical | `src/lib/rand.ts` |
| the beat table | `src/beats.json` |
| the staging and camera checks | `tools/stage-check.mjs` |

## What the test beat shows, honestly

The 6 s clip in `out/beat01.mp4` is a polling station at night: two generic characters at a glowing
ballot box, an establishing high-wide that arrives as a two-shot, a stamp tag swinging on its string,
dust in the lamp beam. Checked frame by frame on the contact sheet.

What is wrong with it, so nobody has to find out the hard way:

- **The grade is too bright for a night scene.** The wall and floor read as daylight beige; the spec
  asks for deep blue with warm windows. This is a palette and light change, not a rig change.
- **The dust is barely visible** at 1080p from this distance. It needs a bigger particle or a tighter
  beam before it earns its place.
- **The final framing is tight at the bottom.** The feet sit close to the frame edge at the end of
  the move. It passes "fully in frame" but not with the margin the rule asks for.
- **No black text card, no title card, no dolly-through, no whip-pan, no punch-in.** Those are in the
  spec and not in this engine yet.
- **The mouths are driven by a placeholder curve, not by audio.** `src/lib/loudness.ts` says so.

## The 32 s four-tunnel film (version A)

`src/film/` is a second composition on the same engine: four stacked 1080x480 tunnels, one locked-off
camera each, one world. It is the proof that the panels are four views of real 3D space rather than
four paintings - the chamber is black because it is unlit, the cavern glows because a point light is
inside it, and the boulders are geometry.

```
npm run film         # out/diamonds_film.mp4, 1080x1920, 30 fps, 32 s
npm run score         # out/score.wav, synthesised: no samples
```

Render it in 100-frame chunks with `--sequence` and join the frames; at 1.15 s per 1080x1920 frame
the whole film is about 18 minutes on one vCPU with no graphics card.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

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
