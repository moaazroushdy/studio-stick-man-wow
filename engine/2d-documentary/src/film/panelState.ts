// What each panel is doing at a given frame. One function per panel, no hidden state, so a still at
// any frame can be reproduced exactly and the beat table can be checked against the code.
import {FILM} from './layout';

export type PanelState = {
  charX: number;
  facing: 1 | -1;
  pickaxeAngle: number | null;
  bob: number;
  shake: number;
  tint: string | null;
  tintAlpha: number;
  cavern: number;
  diamonds: number;
  boulders: {x: number; y: number; r: number; spin: number}[];
  caption: string | null;
};

const swing = (t: number, rate: number, centre: number, amp: number): number =>
  centre + amp * Math.sin(t * rate);

export function panelState(i: number, frame: number): PanelState {
  const t = frame / FILM.fps;
  const base: PanelState = {
    charX: -2.6,
    facing: 1,
    pickaxeAngle: -70,
    bob: 0,
    shake: 0,
    tint: null,
    tintAlpha: 0,
    cavern: 0,
    diamonds: 0,
    boulders: [],
    caption: null,
  };

  if (i === 0) {
    // ANGER: coiled and motionless with the pickaxe overhead until 17 s, then the fling, the charge,
    // the bare-fist punching, and the cavern at 28 s.
    if (t < 17) {
      return {...base, pickaxeAngle: -74 + Math.sin(t * 1.4) * 1.2, bob: Math.sin(t * 1.9) * 0.012, caption: null};
    }
    if (t < 18) {
      const u = (t - 17) / 1;
      return {...base, pickaxeAngle: -74 + u * 250, bob: 0.02, caption: 'I DON\u2019T NEED THIS.'};
    }
    if (t < 28) {
      const u = (t - 18) / 10;
      const punch = Math.sin(t * 9) > 0.7 ? 1 : 0;
      return {
        ...base,
        charX: -2.6 + u * 5.6,
        pickaxeAngle: null,
        bob: Math.abs(Math.sin(t * 6)) * 0.06,
        shake: punch * 0.06,
        boulders: [0, 1, 2, 3, 4].map((k) => ({
          x: -2.6 + u * 5.6 + 0.9 + ((t * 3.1 + k * 0.7) % 1) * 1.6,
          y: 0.3 + ((t * 2.3 + k * 0.5) % 1) * 1.7,
          r: 0.1 + 0.06 * ((k % 3) + 1),
          spin: t * 4 + k,
        })),
        tint: '#B4231F',
        tintAlpha: punch ? 0.16 : 0.05,
        caption: t < 22 ? 'I\u2019LL BREAK THROUGH.' : 'I\u2019LL SACRIFICE EVERYTHING TO WIN.',
      };
    }
    return {
      ...base,
      charX: 3.1,
      pickaxeAngle: null,
      cavern: 1,
      diamonds: Math.min(1, (t - 28) / 1.4),
      bob: Math.sin(t * 2) * 0.02,
      caption: null,
    };
  }

  if (i === 1) {
    // OBSESSION: frantic swings, a crimson burnout, then stalled and grinding.
    if (t < 20) {
      return {...base, pickaxeAngle: swing(t, 11, -30, 52), bob: Math.abs(Math.sin(t * 11)) * 0.05, caption: 'I GOTTA BE FASTER.'};
    }
    if (t < 25) {
      return {
        ...base,
        pickaxeAngle: swing(t, 3, -50, 14),
        tint: '#C4161C',
        tintAlpha: 0.22 + 0.1 * Math.sin(t * 6),
        bob: Math.sin(t * 3) * 0.02,
        caption: 'I\u2019M TOO SLOW!',
      };
    }
    return {...base, pickaxeAngle: swing(t, 1.2, -46, 8), bob: Math.sin(t * 1.1) * 0.01, tint: '#C4161C', tintAlpha: 0.08};
  }

  if (i === 2) {
    // DISCIPLINE: the same swing, the same rhythm, one knee, then on.
    if (t >= 14 && t < 17) {
      return {...base, pickaxeAngle: -60, bob: -0.12, caption: 'BE PATIENT.'};
    }
    return {...base, pickaxeAngle: swing(t, 4, -40, 46), bob: Math.abs(Math.sin(t * 4)) * 0.03, caption: 'I CAN DO THIS.'};
  }

  // MOTIVATION: slow swings, the pause, the drop, and the walk away into the shadow.
  if (t < 16) {
    return {...base, pickaxeAngle: swing(t, 2, -40, 34), bob: Math.abs(Math.sin(t * 2)) * 0.02, caption: 'I\u2019LL FIND IT.'};
  }
  if (t < 20) {
    return {...base, pickaxeAngle: -46, caption: t < 18 ? '?' : '???'};
  }
  if (t < 22) {
    return {...base, pickaxeAngle: null, caption: null};
  }
  const u = Math.min(1, (t - 22) / 10);
  return {
    ...base,
    charX: -2.6 - u * 3.0,
    facing: -1,
    pickaxeAngle: null,
    bob: -0.06,
    caption: null,
  };
}
