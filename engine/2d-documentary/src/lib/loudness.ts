// In a finished film this array comes from the voice-over: one value per frame, measured from the
// audio (see skills/2d-documentary/references/script-dna.md, Step 4).
//
// This is the placeholder the test beat uses, and the beat says so: a seeded syllable envelope at
// about 4.2 syllables a second with a breath every couple of seconds. It is not audio, it is a
// shape, and it exists so the mouth is driven by a curve instead of by a guess per frame.
import {hash01} from './rand';

const SYLLABLES_PER_SECOND = 4.2;

export function placeholderLoudness(frame: number, fps: number, seed = 11): number {
  const t = frame / fps;
  const syllable = Math.sin(Math.PI * ((t * SYLLABLES_PER_SECOND) % 1)) ** 1.4;
  const breath = t % 2.7 < 0.22 ? 0.0 : 1.0;
  const wobble = 0.75 + 0.25 * hash01(seed, Math.floor(t * SYLLABLES_PER_SECOND));
  return Math.max(0, Math.min(1, syllable * breath * wobble));
}
