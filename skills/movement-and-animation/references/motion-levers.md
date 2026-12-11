
## Measured: what each lever is actually worth (11 Dec 2026, film7)

Nine levers applied to one film in one afternoon, each measured on the same recipe (180x320 grey at
30 fps, per-pixel frame difference, threshold at the larger of 3x the film's own temporal noise floor or
4 grey levels), against a source whose moving area is 0.1129 of the frame:

| lever | moving area | note |
|---|---|---|
| textured stone face (strata + 300 mottles) | +0.006 | rotation now changes the whole disc, not just the cracks |
| floor marks tripled (44 -> 150 over 88 px) | +0.011 | the largest single gain |
| stone travel +100 px | +0.001 | |
| free roll after release | +0.005 | also fixed a dead final five seconds |
| early stone shudder 7 -> 16 deg | +0.001 | |
| weight shift foot to foot | +0.000 | true to the pose, worth nothing numerically |
| pen travels and lays ink with it | -0.001 | a correctness fix that cost motion |
| chips as chunks instead of dust | +0.002 | |
| floor pellets and impact dust | +0.001 | |

Total 0.036 across nine levers, taking the film from 0.32 to 0.50 of its source. The lesson: past a
point, adding small props buys about 0.001 each, and closing a gap of 0.05 that way would take fifty of
them and turn the frame into a workshop floor. When the lever arithmetic flattens, the answer is not a
better prop. It is the staging: how much of the frame the subject occupies and how much it does.
