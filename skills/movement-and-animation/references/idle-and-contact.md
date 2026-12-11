# Idle, contact and cleanup (folded from the game-studio pack)

Source: the game pack's `character-animator`, `gameplay-animator` and `mocap-cleanup-artist`
disciplines. Game-specific state machines and blend trees are excluded; what survives decides whether
a figure reads as alive and whether its feet stay on the floor.

## 1. The idle is the character

The viewer sees the idle more than any action. An idle carries the trait (see
`character-design/references/trait-readability.md`) and is never a held pose: weight shifts, breath,
a hand that resets. A held pose reads as a paused asset.

## 2. Contact is a measurement, not a look

- **Feet on the ground.** The stance foot's contact point stays on the ground line for the whole
  stance phase; the swing foot lifts and lands without sliding backwards through the floor.
- **Hands on the prop.** A hand pinned to an object stays at the same point on the object while the
  body moves: solve the arm with IK from the pin.
- **No float.** Between two frames a planted contact must not move more than a pixel or two at the
  film's own resolution.
- **Check on frames:** sample the encoded film at the contact frames and measure.

## 3. Cleanup pass

1. Fix contacts first, then arcs, then timing. Never the other way round.
2. Remove jitter with no cause: a limb vibrating without an impulse reads as a broken rig.
3. Keep small asymmetries. A 5-10% left-right difference is what makes motion human.
4. The first and last frames of a cycle must match exactly, or the loop pops.

## 4. Anticipation, contact, follow-through

Every action is timed in three parts: anticipation before, contact at the change, follow-through
after. A lift with no anticipation reads as a slide.
