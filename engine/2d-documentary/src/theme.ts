// The palette and the body measurements, in one place, so a set and a check cannot disagree.
// Values are the spec's: muted editorial tones plus one saturated accent for the subject.

export const PALETTE = {
  ink: '#111111',
  paper: '#F4F1EA',
  teal: '#4A6B6E',
  wood: '#6E4726',
  slate: '#2C3E50',
  wallBeige: '#D9CDBA',
  wallShade: '#C4B69F',
  floor: '#EFE9DC',
  nightBlue: '#22303C',
  warmWindow: '#F2C879',
  accent: '#4ADE80',
  accentDeep: '#22C55E',
} as const;

// A cut-out card: the drawing sits inside it with margins, so an outstretched arm never
// touches the card edge. World units, feet at the bottom of the card.
export const CARD = {w: 1.6, h: 1.9} as const;

// What the staging rules measure. The body width includes the arm, not just the torso,
// because a cut-out is a flat card wider than the body you see.
export const BODY = {w: 0.9, h: 1.9} as const;

// The two-body-heights rule for how close the camera may come to a character.
export const MIN_CAMERA_TO_CHARACTER = BODY.h * 2;

export const FPS = 30;
