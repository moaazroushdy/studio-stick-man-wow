// The two-on-twos rule: limbs and mouths change on every second frame, so the drawing keeps a
// hand-made cadence. The camera and the physics run on every frame.
//
// One helper, called where the rule applies, so it cannot be half-remembered per component.

export const twos = (frame: number): number => Math.floor(frame / 2) * 2;
