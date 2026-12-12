// Seeded randomness. Every effect and every drift uses one of these, never Math.random:
// a re-render has to produce the identical frame, or the QA contact sheet proves nothing.

export function mulberry32(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** A stable number in [0,1) for a (seed, index) pair. */
export function hash01(seed: number, index: number): number {
  return mulberry32(seed * 7919 + index * 104729)();
}

/** A stable number in [-1,1). */
export function hashSigned(seed: number, index: number): number {
  return hash01(seed, index) * 2 - 1;
}
