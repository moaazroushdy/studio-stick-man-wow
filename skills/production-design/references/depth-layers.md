# Depth layers on a locked-off stage (folded from the game-studio pack, gate 2)

Source: the game pack's `environment-background-artist` discipline and its hard gate
`workflow/gates/background-readability.md`. Adapted for a stage with no camera movement: parallax is
not available, so the read has to come from value, atmosphere and detail density.

## The rule

A background is not wallpaper. It says where this is and how far it goes. A background that is
beautiful and unreadable fails; one that competes with the subject fails worse.

1. **Name the layers.** Every stage is built and reviewed in named depth layers, each with a job:

| Layer | Job | On a locked-off stage |
|---|---|---|
| L0 Frame | push the eye inward | a dark edge, a foreground pillar, a shoulder in frame |
| L1 Play space | where the action happens | the lit floor, the pool the subject stands in |
| L2 Mid-ground | say where you are | a low band, a wall suggestion, props at a readable distance |
| L3 Far silhouette | scale and horizon | a faint distant band, one landmark |
| L4 Atmosphere | time, weather, mood | the light cones, haze, the far gradient |

2. **Three depth cues minimum**, stated in the plan. On a locked-off stage the usable ones are:
   value separation between layers, atmospheric perspective (contrast and saturation falling with
   distance), detail-density gradient, scale reference, occlusion. Parallax is not available, and
   saying so is part of the plan.
3. **Detail density falls with distance.** Highest where the action is, calm in the far layers. No
   high-frequency noise directly behind a subject's silhouette.
4. **One landmark**, readable at the film's viewing size.
5. **Background motion is subordinate.** Anything in L2-L4 moves at lower amplitude and lower
   contrast than the subject.
6. **The subject owns the contrast.** The subject is the highest-contrast moving thing in frame; the
   background value range is compressed behind its silhouette.
7. **The lowest tier still reads:** the phone size, the muted watch, the compressed file.
8. **No decoration without a job.**

## The tests, adapted

- **Layer squint.** Blur a frame with the subject out of shot to roughly 8x8 pixel blocks and count
  the distinct value bands. Fewer than three means the stage is a flat band, not a place.
- **Subject pop.** Blur the same way with the subject in. The subject must remain the
  highest-contrast element.
- **Place read.** Show the blurred frame for two seconds: "Where is this? Which way would you go?"

The first two are measured on the encoded frame here. The third needs a person; when it is not run,
the gate says `unproven`.
