// The approved angle list, as data, and the one formula every camera position is built from:
// a target point plus an orbit angle, an elevation and a distance.
//
// The scene builds its spline keys with orbitPoint(), and tools/stage-check.mjs repeats the same
// six lines in JavaScript, so the camera the check measures is the camera the render uses.

export type AngleName =
  | 'establishing-high-wide'
  | 'over-the-shoulder'
  | 'point-of-view'
  | 'two-shot-profile'
  | 'hero-low-angle'
  | 'back-view-reveal'
  | 'through-the-frame'
  | 'ground-level'
  | 'object-hero'
  | 'slight-tilt';

export const APPROVED_ANGLES: {name: AngleName; for: 'people' | 'places'; note: string}[] = [
  {name: 'over-the-shoulder', for: 'people', note: 'first choice for skits; use the back view for the near character'},
  {name: 'point-of-view', for: 'people', note: 'right after a reaction, to show what caused it'},
  {name: 'two-shot-profile', for: 'people', note: 'a standoff or an argument, one character at each side'},
  {name: 'hero-low-angle', for: 'people', note: 'knee height, looking up: a boss, a winner, a bold claim'},
  {name: 'back-view-reveal', for: 'people', note: 'lines about what a character is facing'},
  {name: 'establishing-high-wide', for: 'places', note: 'the first shot in every new location'},
  {name: 'through-the-frame', for: 'places', note: 'an occasional variation on a plain wide shot'},
  {name: 'ground-level', for: 'places', note: 'a vehicle arriving, feet walking in, a row of objects'},
  {name: 'object-hero', for: 'places', note: 'close and slightly below one object, scene soft behind it'},
  {name: 'slight-tilt', for: 'places', note: 'at most once or twice per video, for trouble'},
];

export type Orbit = {target: [number, number, number]; azimuth: number; elevation: number; distance: number};

/** Target point + orbit angle + elevation + distance, which is how a true arc is described. */
export function orbitPoint(o: Orbit): [number, number, number] {
  const az = (o.azimuth * Math.PI) / 180;
  const el = (o.elevation * Math.PI) / 180;
  return [
    o.target[0] + o.distance * Math.sin(az) * Math.cos(el),
    o.target[1] + o.distance * Math.sin(el),
    o.target[2] + o.distance * Math.cos(az) * Math.cos(el),
  ];
}
