# Render, QA, and the engine that does it

Section 5.6 and 5.7 of the spec, the checklist a file has to clear before delivery, and the working
engine in `engine/2d-documentary/`.

## 5.6 Render

**Ask before rendering:** "Render it here, or on your own graphics card?" 3D rendering in the cloud
workspace has no graphics card and is slow: the test minute took about 25 minutes, and the most
detailed set ran under one frame per second. Say this plainly for anything over about three minutes
and recommend the user's machine.

**Here:** render muted in chunks sized to finish well inside ten minutes each (start with 300 frames,
shorten for heavy sets), with a generous per-frame timeout; join the chunks with ffmpeg and add the
voice-over at the end. If a chunk fails on timeout, halve it and retry.

**Own graphics card:** if the user's computer is connected, write the project into a folder they
choose and run the render there with GPU rendering switched on (check the current Remotion docs for
the exact flags rather than assuming them). If it is not connected, send the project as a zip with
the install and render commands, and offer to render here instead.

## Check before delivering

Pull a frame every second or so into a contact sheet and actually look at it:

- duration matches the voice-over within 0.2 s;
- no blank or single-colour frames (a sign the camera is behind a wall or inside an object);
- no wall, floor or prop vanishing for a few frames as the camera approaches;
- no character on an empty background, and no character as a flat single-colour shape;
- characters match the approved sheet and face the right way in skits;
- every black card finishes writing before it cuts away;
- nothing important cropped at the start, middle or end of any camera move;
- every camera move has a reason in its line; close-ups only where the line is about that face or
  object;
- no character sliced in half by a wall or cut by the frame edge, and nobody overlapping a neighbour;
- no zoom on a group or during a dialogue line;
- step through each camera move frame by frame (a strip at 5 frames per second) and confirm it flows
  as one motion with no pause at the waypoints. Fix what fails by re-rendering just that range and
  splicing it in.

Then deliver the MP4 with the beat list and running time, and state honestly what still falls short.
Stills cannot show smoothness, so tell the user to watch for jumps.

## 5.7 Improving the look

When the user asks for improvements, change one major thing at a time, render it on the same test
video, and show a before/after. Write a change into this skill only after the user has seen the
result and confirmed it.

## The engine in this repository

`engine/2d-documentary/` is a Remotion 4 project with `@remotion/three`. It renders the frame, not
the film: one set, one cut-out rig, one beat.

```
npm install
npm run check        # stage clearance + camera safety, by calculation, before any render
npm run beat         # out/beat01.mp4      1920x1080, 30 fps, 8 s
npm run sheet        # out/character-sheet.png
npm run contact      # out/contact-sheet.jpg, one frame per 0.5 s
```

What it contains, and which file owns it:

| part | file |
| --- | --- |
| the rig: four views, nine expressions, seven poses, layered clothing | `src/rig/Character.tsx` |
| view chosen from the angle between facing and camera | `src/rig/views.ts` |
| one 3D set, toon materials, ink outlines, practical light, hero object | `src/sets/PollingPlace.tsx` |
| the camera: one Catmull-Rom move, no stop at waypoints, hand-held drift | `src/camera/FloatCamera.tsx` |
| the approved angle list, as code | `src/camera/angles.ts` |
| limbs and mouths on twos | `src/lib/twos.ts` |
| seeded randomness, so two renders are identical | `src/lib/rand.ts` |
| the beat table | `src/beats.json` |
| the stage and camera checks | `tools/stage-check.mjs` |

The render flags that work on a machine with no graphics card:

```
npx remotion render src/index.ts Beat01 out/beat01.mp4 \
  --browser-executable=/usr/bin/google-chrome --gl=swangle --concurrency=1
```

`--gl=swangle` is software WebGL. It is the reason a cloud render is slow, and it is why the
"render here or on your own card" question exists.

### What it costs

| | measured on one vCPU, no graphics card, software WebGL, 1920x1080 |
| --- | --- |
| one frame | 0.89 s |
| one second of finished video (30 frames) | 27 s of render |
| a 6 s beat (180 frames) | 2 min 38 s of render, plus about 12 s of bundling |
| a 32 s film (960 frames), extrapolated | about 14 min |
| a 12 minute film (21,600 frames), extrapolated | about 5.3 hours |

The extrapolations hold the set constant. More geometry costs more per frame, and the spec's own
note that the most detailed set ran under one frame per second is where this lands.

### What the engine does not do yet

- No black text card, no title card, no triptych, no table-top. The components they need are not
  built; `Stamp` is the only on-screen UI part that exists.
- No mouth driven by real audio: `loudness[]` is a placeholder envelope, and the beat says so.
- One set, one beat. A film is dozens of beats across several sets, and the set is written as one
  file, not a parameterised world.
- No dolly-through transition, no whip-pan, no punch-in. The camera supports a continuous move
  between angles; the Fast pace toolkit is not implemented.
- Nothing here gates a file. `gate.py` at the repository root judges a vertical short; the
  documentary QA is the checklist above, done by a person looking at a contact sheet.
