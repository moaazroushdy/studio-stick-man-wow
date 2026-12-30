---
name: layered-motion-design
description: Layered motion for every film in the motion-graphics lane — a scene is a stage of layers, not a picture with captions; one camera move per scene, staggered entry, draw-on paths, a state change the eye can see, and a numeric motion QC that refuses a still scene. Wired to build/mg/ (lint, motion_qc, gate_mg), not a note in a folder.
---

# Layered Motion Design — الحركة الطبقية

Ported from `storytelling-explainer-video/skills/09-layered-motion-design` at the owner's order of
30 December 2026 ("more motion graphics with images; the views are falling"), and wired into this
repo as the render path rather than a document beside it.

## The law

A film is not slides that change. Every scene is a living stack: stop the film on any second and
something is moving or being built. **No still scene over `mg.max_static_s` (1.5 s), and no frame
with nothing on it over `mg.max_empty_s` (0.1 s).**

## The five layers, every scene

| layer | what it is | how it moves |
|---|---|---|
| L0 background | gradient, dot grid, two glows, one sweeping light | slowest: drift + pulse |
| L1 stage | the shelf, the floor, the line the event travels on | medium drift |
| L2 subject | the can, the card, the pods: the thing the scene is about | its own keys, staggered entry |
| L3 foreground | sparkles, the token, rings, arrows | fastest, small amplitude |
| L4 type | hook line, captions, labels | word-level entry, never character-level |

## Rules that are measured, not admired

- **One camera move per scene**, declared in the spec and named in the plan: push-in, zoom-out,
  pan, crane, or `locked` with a reason. `build/mg/lint.py` refuses a scene with none.
- **Stagger**: every element has its own entry, 0.15–0.4 s apart. Nothing appears as a block.
- **Draw-on**: lines, paths and arrows draw with the words, not before them.
- **The state changes in front of the eye**: a label shrinks away, a pod lights when the token
  arrives, a stamp lands. Explanation by change, not by description.
- **Events**: a visual event at least every `mg.max_event_gap_s` (2 s). This is a floor, not a
  target: an event the viewer will not notice is a number the counter noticed. If a scene cannot
  carry a real event, **shorten the scene**; do not sprinkle pulses.
- **A cut lands on a composed frame**: the subject of the next scene is already there when the cut
  happens, and the last caption holds until the next one starts. An empty frame at a cut is worse
  than a hard cut.

## Where it is wired (a law that is not wired is a note)

| stage | file | what it enforces |
|---|---|---|
| spec | `build/specs/<film>.spec.json` | `scenes[].layers[]` with role/speed/rect, `camera`, `events[]` |
| lint, before a browser opens | `build/mg/lint.py` | ≥ `mg.min_layers` layers, ≥3 different layer speeds, a camera move, event gaps, shape families, palette, safe zones, glyphs |
| render | `build/mg/render.py` | one clock: `MG.seek(t)`; no CSS animation, no timer, no random |
| measure, on the encoded file | `build/mg/motion_qc.py` | longest static stretch, longest empty stretch, events per scene, energy per declared layer, motion strip |
| gate | `build/mg/gate_mg.py`, called from `gate.py` for `lane == "mg"` | refuses the film when any number is out of band |

## Motion QC (numbers, not impressions)

`python3 build/mg/motion_qc.py --film out/<film>.mp4 --spec build/specs/<film>.spec.json --strip`
writes `out/<film>.mg.json` with: `longest_static_stretch_s`, `longest_empty_s`, `content_share_min`,
`events_total`, and per scene `events_measured`, `largest_event_gap_s`, `layers_moving`,
`layers_declared`. The same run writes a motion strip (one frame every 2 s) and a contact sheet
(one frame per scene). Read the strip before delivering: the numbers say the picture moves; only
the strip says whether the movement is worth watching.
