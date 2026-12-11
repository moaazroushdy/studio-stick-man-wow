# Dead air: the escalation list and the deletion rule

Our own film 7 failed on this and nothing else. Grain-free, at the gate's decode scale, it held
four stretches of 2.7 to 3.4 seconds in which the picture did not change: 4.2-6.9, 10.5-13.8,
15.7-19.1 and 21.2-23.9 s. The drawing was right and the rhythm was dead. This file is the fix
procedure, in the order it must be tried.

## 1. Diagnose before animating

Measure, do not judge:

```
python3 measure.py out/<film>.mp4      # prints longest_still_s, stills_over_2s, motion_energy
```

Every window in `stills_over_2s` is a defect. Name the window and what is supposed to be happening
in it before touching the code. "Nothing was supposed to be happening" is the answer that matters:
that is a deletion, not an animation.

## 2. The escalation list

Try in order. Stop at the first level that honestly fits the beat.

1. **The subject keeps doing its own action.** If the stone is being shaped, it is still being
   shaped: chips keep coming off through the roll, not just until 62% of the timeline.
2. **Secondary motion on the subject, readable at decode scale.** A rolling sphere changes no
   silhouette; its facets do. Rotate texture that survives a 4x downscale, not 2px speckles.
3. **Material accumulating or eroding.** Grit piles where the stone has been, dust in the beams,
   crumbs that stay. The world keeps a record of what happened.
4. **Weight transfer.** A foot re-plants, a hip shifts, a hand resets its grip. Cheapest honest
   motion there is, and it reads as a person rather than a puppet.
5. **A new object enters or leaves.** A crumb rolls past the frame edge, a leaf crosses the beam.
6. **Light changes because something moved through it.** A pool on the floor shifts as the subject
   crosses it, a shadow lengthens. Light is motion the audience accepts without questioning it.
7. **A camera move.** Last, and only in a lane whose source moves the camera. A locked-off source
   stays locked off: adding a push-in to a locked-off lane is inventing a style the source does
   not have, and the gate's relative-motion rule refuses it.

Never escalate by adding grain, noise or a global flicker to satisfy a motion measurement. Grain
belongs in the picture for fidelity when the source has it, and the motion checks are measured on
grain-suppressed frames precisely so it can never carry a pass.

## 3. The deletion rule

If a beat cannot be given honest motion at levels 1-6, **delete the beat**. Do not pad it, do not
hold it, do not add a camera drift to cover it. A 22-second film with no dead air beats a
25-second film with four dead stretches.

Deleting a beat is a plan change: record it in the plan's `beats` list with the reason, so the
scorecard can show what the film lost and why.

## 4. Asymmetric timing

Even spacing is the second-most common dead-air cause, after a still picture. Beats are not
distributed evenly:

- **Front-load.** The densest cutting sits in the first 7 seconds in the live-action lanes
  (measured: 24 cuts inside the first 7.3 s of a 57.9 s film, `SlqWlvhWYNw`).
- **One burst.** In a long film, one dense burst near the midpoint reads as a second hook.
- **Hold after the turn.** The reveal gets the longest shot in the film. Cutting away from a reveal
  is how a film throws away its own payoff.
- **Never three shots the same length in a row.** If the plan's beat durations contain a run of
  three within 10% of each other, change one.

## 5. The check

Before a film leaves the studio, `stills_over_2s` is empty, `motion_energy` clears the gate floor
with grain suppressed, and every remaining hold in the plan names what the hold is for.
