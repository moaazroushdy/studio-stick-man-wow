# Counter-comparison, 30 m, two panels, one stone

The reusable workflow behind a film of this lane. Every rule here is either measured off the source or stated by the user as a constraint, and each carries its number so a later build can be checked against it instead of argued about.

Source of record: `jpj3u8o8pv0`, MindFrame Animation, 25.0 s, 360x640, two stacked panels on one dark stage, counter 1-100 over 0-20 s, payoff at 80%, end card at 96%. Profile: `profiles/jpj3u8o8pv0.json`. Frames: `mindframe/jpj3u8o8pv0/`.

## 1. Capture, before any build

1. Capture through `teardowns/cap2.js` unmuted: the video plays with sound, the audio is tapped through an `AudioContext` into a gain node at 0.0001 so nothing reaches the speakers, and the analyser samples at the same 0.25 s grid as the frames. A muted capture is not a capture: `v.muted` false, `v.volume` never 0, and the audio mode is recorded in the capture (`unmuted_tap`, `no_audio_track`, `muted_autoplay_blocked`, `captured_but_silent`).
2. Never fabricate an audio metric when the capture is empty. If the track is silent or missing, the profile records `silent_share`, LISTEN.md says the film has no source audio, and the mix is **designed** rather than **matched**. No loudness, bed or accent claim may cite the source.
3. Every view count and every measurement carries the time it was read. A video's channel is read from its own watch page, never inferred from the listing it appeared in.

## 2. Rig: the faceless capsule mannequin

| Property | Value |
| --- | --- |
| Height | about 5.5 heads |
| Build | faceless shaded capsules, rounded joints, oval flat-sole shoes |
| Outline | dark outer outline, mid-grey body |
| Light | directional highlight from above; darker far limbs |
| Joints | knees bend forward, elbows soft, never a straight stick |

Anti-kneeling constraint, in pixels at 360x640:

- Knee height at least **24 px above the ground** in every sampled frame. Below that the figure reads as kneeling, which is what got the 14:27 cut rejected.
- Pushing hip height at least **115 px above the ground**.
- Trailing leg extended to **90-95% of full reach**, with at least **35 px of knee clearance**.

These three are the numbers the rejected versions failed. They are gate checks, not style notes.

## 3. Locomotion from one source of truth

`scroll_at(t)` is the integral of the ground speed: one continuous function of time, monotonic, and the only input to stride phase, ground debris and stone rotation.

- Stride phase is `(scroll_at(t) / stride_len) mod 1`.
- A planted stance foot moves backward at exactly the scroll rate, so **foot slip is 0 px** by construction. Measured slip on a planted stance must be **at most 6 px**.
- Debris and stone rotation read the same integral. Two clocks are how a wheel slides instead of rolling.
- Active stride alternation during push and walk: no frame where both legs are frozen in the same stance.

## 4. Stage and stone

- The spotlight gradient lives in **world space** and does not move with the stone. The stone's cracks and facets rotate **independently** of it. Result: the top highlight always stays on top while the cracks spin. A texture that translates while its shading travels with it is a ball being dragged, which is exactly what the user saw at 14:27.
- Cumulative stone rotation during the rolling phase: gate floor **360 deg**; the bar the user set for the look is **at least 1000 deg**, with the spin visible frame to frame.
- Rotation is measured as angular displacement about the stone's centre, from the builder's declared stone centre and radius. It is never inferred from a texture's horizontal motion.

## 5. Gate enforcement

Measured, never described. Each line names its instrument.

| Check | Threshold | Instrument |
| --- | --- | --- |
| Label and prop overlaps | 0 | `build/layout_log.py` boxes over sampled frames |
| Knee clearance | >= 24 px above ground | kinematics log (builder joint positions) |
| Pushing hip height | >= 115 px | kinematics log |
| Trailing leg extension | 90-95% of reach, knee clearance >= 35 px | kinematics log |
| Foot slip on planted stance | <= 6 px | kinematics log + ground scroll |
| Stride alternation | both legs never frozen in push/walk | kinematics log |
| Cumulative stone rotation | >= 360 deg rolling | prop log (`rot_deg`) |
| First motion | <= 0.5 s | grain-suppressed, area-scaled frames |
| Longest still | <= 3.0 s | same |
| Motion energy | >= 0.75 | same |
| Synthetic camera shake | none | frame-difference spectrum, not a substitute for motion |
| Motion strip | 12 frames at t = 0, 2, 4 ... 24 s, inspected frame by frame | `build/motion_qa.py` strip |

Grain is suppressed before any motion measurement: grain passes a motion check that the eye does not, and a global flicker is not motion either.

## 6. Choreography, to the second

Top panel (doer):

- Day 1-52: drives at about **34 deg** lean, both hands pinned to the stone, chipping its corners.
- Day 53-82: straightens to about **18 deg**, walking behind a rolling sphere.
- Day 83-99: about **5 deg**, walking naturally behind it, decelerating to a stop at day 100.
- Payoff at **20.0 s** and **21.2 s**.

Bottom panel (overthinker): the board fills across twelve stages while he cycles poses on a phase offset from the doer so the frame never goes fully still: drawing, stepping back to think, glancing at the stone, both hands on head, dropping his arms, frantic drawing, both hands on hips at day 100.

End card at **24.0 s**, the whole scene blurred and dimmed behind crisp text.

## 7. Rules that protect the workflow itself

1. **Do not falsify a threshold to make a step pass.** If a number cannot be met, report the number and say so. Three instruments measured the wrong quantity on 11 Dec; each was caught by re-checking the question, not by tuning the bar.
2. **Declare regions from geometry the builder knows.** Mask boxes, crop windows and thresholds come from the rig, the layout or the source metadata, never from a heuristic over the pixels being measured. A number from an undeclared region is thrown away.
3. **Non-regression.** The Arabic tell scan, the details law, LISTEN.md, the grain-suppressed motion measurement and the overlap audit stay in the gate. A rebuild may not drop a check to pass.
4. The film is not the priority; correct measurement is. A green gate on a film the user rejects from one viewing is a gate defect, and it is ours.
