// The cut-out character, painted with Canvas 2D.
//
// Canvas rather than an SVG image because a texture built from a data URL is asynchronous, and an
// asynchronous texture inside a render is a place a frame can hang. This is synchronous: same
// inputs, same pixels, every frame.
//
// Everything here follows the spec's proportions for a figure about 420 px tall: head as wide as
// the torso, no nose, no ears, three clothing layers, shade, highlight, ink outline.

export type View = 'front' | 'three-quarter' | 'side' | 'back';
export type Expression =
  | 'neutral'
  | 'happy'
  | 'surprised'
  | 'thinking'
  | 'concerned'
  | 'angry'
  | 'sad'
  | 'deadpan'
  | 'panic';
export type Pose = 'idle' | 'talking' | 'pointing' | 'holding' | 'walking' | 'cheering' | 'shrugging';
export type HairStyle = 'beanie' | 'side-part' | 'long' | 'bun' | 'hard-hat' | 'none';

export type Look = {
  skin: string;
  hair: string;
  style: HairStyle;
  coat: string;
  shirt: string;
  tie?: string;
  accent?: string;
  glasses?: boolean;
};

export type PaintOpts = {
  view: View;
  expression: Expression;
  pose: Pose;
  /** 0 closed, 1 wide. Comes from the loudness curve, never from a per-frame guess. */
  mouthOpen: number;
  blink: boolean;
  look: Look;
  /** A faceless figure: the spec's white stickman in the tunnel film has no eyes and no mouth. */
  faceless?: boolean;
  /** A pickaxe held in the right hand, at this angle in degrees (0 = level, -90 = overhead). */
  pickaxeAngle?: number | null;
};

export const CARD_W = 420;
export const CARD_H = 500;

const CX = 210;
const HEAD_CY = 124;
const HEAD_R = 92;
const HEM = 344;
const FOOT = 428;
const INK = '#111111';
const LINE = 4;

const headCX = (view: View): number => (view === 'side' ? CX + 16 : view === 'three-quarter' ? CX + 6 : CX);

function torsoPath(ctx: CanvasRenderingContext2D, view: View): void {
  const narrow = view === 'side' ? 0.62 : 1;
  const wide = 88 * narrow;
  const top = 74 * narrow;
  const hem = 56 * narrow;
  ctx.beginPath();
  ctx.moveTo(CX - top, 210);
  ctx.bezierCurveTo(CX - wide, 244, CX - wide, 302, CX - hem, HEM);
  ctx.lineTo(CX + hem, HEM);
  ctx.bezierCurveTo(CX + wide, 302, CX + wide, 244, CX + top, 210);
  ctx.closePath();
}

function legPose(pose: Pose): {left: number; right: number} {
  switch (pose) {
    case 'walking':
      return {left: -22, right: 26};
    case 'cheering':
      return {left: -16, right: 16};
    default:
      return {left: -8, right: 8};
  }
}

function drawLegs(ctx: CanvasRenderingContext2D, o: PaintOpts): void {
  const spread = legPose(o.pose);
  ctx.lineCap = 'round';
  ctx.strokeStyle = '#22201E';
  ctx.lineWidth = 13;
  for (const side of [-1, 1] as const) {
    const hipX = CX + side * 24;
    const footX = CX + side * 30 + (side === -1 ? spread.left : spread.right);
    ctx.beginPath();
    ctx.moveTo(hipX, HEM - 6);
    ctx.lineTo(footX, FOOT);
    ctx.stroke();
  }
  // Shoes: dark ovals with a small highlight, per the spec.
  for (const side of [-1, 1] as const) {
    const footX = CX + side * 30 + (side === -1 ? spread.left : spread.right);
    ctx.beginPath();
    ctx.ellipse(footX + side * 6, FOOT + 12, 27, 13, 0, 0, Math.PI * 2);
    ctx.fillStyle = '#1B1917';
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = 3;
    ctx.stroke();
    ctx.beginPath();
    ctx.ellipse(footX + side * 6 - 6, FOOT + 7, 9, 3.5, -0.2, 0, Math.PI * 2);
    ctx.fillStyle = 'rgba(255,255,255,0.35)';
    ctx.fill();
  }
}

function drawTorso(ctx: CanvasRenderingContext2D, o: PaintOpts): void {
  const view = o.view;
  torsoPath(ctx, view);
  const grad = ctx.createLinearGradient(CX - 90, 210, CX + 90, HEM);
  grad.addColorStop(0, o.look.coat);
  grad.addColorStop(0.62, o.look.coat);
  grad.addColorStop(1, shade(o.look.coat, 0.72));
  ctx.fillStyle = grad;
  ctx.fill();
  ctx.strokeStyle = INK;
  ctx.lineWidth = LINE;
  ctx.stroke();

  // Shirt: a wedge at the chest, under the coat, so there are real clothing layers.
  const narrow = view === 'side' ? 0.62 : 1;
  ctx.save();
  torsoPath(ctx, view);
  ctx.clip();
  ctx.beginPath();
  ctx.moveTo(CX - 30 * narrow, 212);
  ctx.lineTo(CX, 250);
  ctx.lineTo(CX + 30 * narrow, 212);
  ctx.lineTo(CX + 22 * narrow, 210);
  ctx.lineTo(CX, 232);
  ctx.lineTo(CX - 22 * narrow, 210);
  ctx.closePath();
  ctx.fillStyle = o.look.shirt;
  ctx.fill();

  // Lapels.
  ctx.strokeStyle = 'rgba(17,17,17,0.55)';
  ctx.lineWidth = 3;
  for (const side of [-1, 1] as const) {
    ctx.beginPath();
    ctx.moveTo(CX + side * 34 * narrow, 214);
    ctx.lineTo(CX + side * 12 * narrow, 262);
    ctx.stroke();
  }

  // Tie or zip: the third layer, so the body is never one flat colour.
  if (o.look.tie) {
    ctx.beginPath();
    ctx.moveTo(CX, 232);
    ctx.lineTo(CX + 10, 246);
    ctx.lineTo(CX + 4, 300);
    ctx.lineTo(CX, 312);
    ctx.lineTo(CX - 4, 300);
    ctx.lineTo(CX - 10, 246);
    ctx.closePath();
    ctx.fillStyle = o.look.tie;
    ctx.fill();
  } else {
    ctx.strokeStyle = 'rgba(17,17,17,0.45)';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(CX, 236);
    ctx.lineTo(CX, HEM - 10);
    ctx.stroke();
  }

  // Buttons or badge.
  ctx.fillStyle = 'rgba(17,17,17,0.55)';
  for (let i = 0; i < 3; i += 1) {
    ctx.beginPath();
    ctx.arc(CX + 22 * narrow, 268 + i * 22, 3.4, 0, Math.PI * 2);
    ctx.fill();
  }
  if (o.look.accent) {
    ctx.beginPath();
    ctx.arc(CX - 30 * narrow, 280, 9, 0, Math.PI * 2);
    ctx.fillStyle = o.look.accent;
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = 2.5;
    ctx.stroke();
  }

  // Pocket and hem band: the darker band at the bottom the spec asks for.
  ctx.strokeStyle = 'rgba(17,17,17,0.5)';
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(CX - 46 * narrow, 306);
  ctx.lineTo(CX - 18 * narrow, 306);
  ctx.stroke();
  ctx.fillStyle = 'rgba(0,0,0,0.16)';
  ctx.fillRect(CX - 90, HEM - 16, 180, 16);

  // Shade on the far side and a highlight down the near side.
  ctx.fillStyle = 'rgba(0,0,0,0.10)';
  ctx.beginPath();
  ctx.ellipse(CX + 52, 268, 34, 78, 0.12, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,0.10)';
  ctx.beginPath();
  ctx.ellipse(CX - 54, 262, 16, 62, -0.1, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
}

function drawArms(ctx: CanvasRenderingContext2D, o: PaintOpts): void {
  const narrow = o.view === 'side' ? 0.62 : 1;
  const shoulderL: [number, number] = [CX - 70 * narrow, 226];
  const shoulderR: [number, number] = [CX + 70 * narrow, 226];

  const arm = (from: [number, number], to: [number, number], bend: number) => {
    ctx.strokeStyle = '#22201E';
    ctx.lineWidth = 11;
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(from[0], from[1]);
    ctx.quadraticCurveTo((from[0] + to[0]) / 2, (from[1] + to[1]) / 2 + bend, to[0], to[1]);
    ctx.stroke();
    // Mitten hand.
    ctx.beginPath();
    ctx.arc(to[0], to[1], 12, 0, Math.PI * 2);
    ctx.fillStyle = o.look.skin;
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = 3;
    ctx.stroke();
  };

  if (o.pose === 'idle') {
    // At rest the arm is a seam line along the torso, per the spec.
    ctx.strokeStyle = 'rgba(17,17,17,0.35)';
    ctx.lineWidth = 3;
    for (const side of [-1, 1] as const) {
      ctx.beginPath();
      ctx.moveTo(CX + side * 74 * narrow, 232);
      ctx.quadraticCurveTo(CX + side * 86 * narrow, 286, CX + side * 60 * narrow, 322);
      ctx.stroke();
    }
    return;
  }

  switch (o.pose) {
    case 'talking':
      arm(shoulderR, [CX + 104, 300], -26);
      break;
    case 'pointing':
      arm(shoulderL, [CX - 132, 174], -18);
      break;
    case 'holding':
      arm(shoulderL, [CX - 34, 300], 14);
      arm(shoulderR, [CX + 34, 300], -14);
      ctx.fillStyle = '#E7DFCB';
      ctx.strokeStyle = INK;
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.rect(CX - 34, 292, 68, 26);
      ctx.fill();
      ctx.stroke();
      break;
    case 'walking':
      arm(shoulderL, [CX - 92, 300], 12);
      arm(shoulderR, [CX + 92, 288], -12);
      break;
    case 'cheering':
      arm(shoulderL, [CX - 96, 142], 10);
      arm(shoulderR, [CX + 96, 142], -10);
      break;
    case 'shrugging':
      arm(shoulderL, [CX - 112, 214], 18);
      arm(shoulderR, [CX + 112, 214], -18);
      break;
    default:
      break;
  }
}

function drawHead(ctx: CanvasRenderingContext2D, o: PaintOpts): void {
  const hx = headCX(o.view);

  ctx.beginPath();
  ctx.arc(hx, HEAD_CY, HEAD_R, 0, Math.PI * 2);
  ctx.fillStyle = o.look.skin;
  ctx.fill();

  // Inner vignette, shade crescent, rim light: the three passes that stop a head reading as a disc.
  ctx.save();
  ctx.beginPath();
  ctx.arc(hx, HEAD_CY, HEAD_R, 0, Math.PI * 2);
  ctx.clip();
  const vg = ctx.createRadialGradient(hx - 24, HEAD_CY - 26, 8, hx, HEAD_CY, HEAD_R * 1.15);
  vg.addColorStop(0, 'rgba(255,255,255,0.22)');
  vg.addColorStop(0.55, 'rgba(255,255,255,0.03)');
  vg.addColorStop(1, 'rgba(0,0,0,0.13)');
  ctx.fillStyle = vg;
  ctx.fillRect(hx - HEAD_R, HEAD_CY - HEAD_R, HEAD_R * 2, HEAD_R * 2);
  ctx.fillStyle = 'rgba(0,0,0,0.10)';
  ctx.beginPath();
  ctx.ellipse(hx + 58, HEAD_CY + 6, 40, 86, 0.08, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();

  ctx.beginPath();
  ctx.arc(hx, HEAD_CY, HEAD_R - 3, -2.5, -0.9);
  ctx.strokeStyle = 'rgba(255,255,255,0.5)';
  ctx.lineWidth = 6;
  ctx.lineCap = 'round';
  ctx.stroke();

  ctx.beginPath();
  ctx.arc(hx, HEAD_CY, HEAD_R, 0, Math.PI * 2);
  ctx.strokeStyle = INK;
  ctx.lineWidth = LINE;
  ctx.stroke();
}

function drawHair(ctx: CanvasRenderingContext2D, o: PaintOpts): void {
  const hx = headCX(o.view);
  const style = o.look.style;
  const colour = o.look.hair;

  if (style === 'none') {
    return;
  }

  if (style === 'long') {
    ctx.fillStyle = colour;
    for (const side of [-1, 1] as const) {
      ctx.beginPath();
      ctx.moveTo(hx + side * 78, HEAD_CY - 20);
      ctx.quadraticCurveTo(hx + side * 104, HEAD_CY + 90, hx + side * 74, HEAD_CY + 150);
      ctx.quadraticCurveTo(hx + side * 60, HEAD_CY + 60, hx + side * 58, HEAD_CY - 10);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = INK;
      ctx.lineWidth = 3;
      ctx.stroke();
    }
  }

  if (o.view === 'back') {
    // From behind, the hair is the whole head: no face is drawn at all.
    ctx.beginPath();
    ctx.arc(hx, HEAD_CY, HEAD_R + 2, 0, Math.PI * 2);
    ctx.fillStyle = colour;
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = LINE;
    ctx.stroke();
  } else {
    ctx.beginPath();
    ctx.moveTo(hx - HEAD_R + 4, HEAD_CY - 6);
    ctx.quadraticCurveTo(hx - HEAD_R - 2, HEAD_CY - HEAD_R - 12, hx, HEAD_CY - HEAD_R - 14);
    ctx.quadraticCurveTo(hx + HEAD_R + 2, HEAD_CY - HEAD_R - 12, hx + HEAD_R - 4, HEAD_CY - 6);
    ctx.quadraticCurveTo(hx + 40, HEAD_CY - 58, hx - 10, HEAD_CY - 52);
    ctx.quadraticCurveTo(hx - 62, HEAD_CY - 46, hx - HEAD_R + 4, HEAD_CY - 6);
    ctx.closePath();
    ctx.fillStyle = colour;
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = LINE;
    ctx.stroke();
  }

  if (style === 'bun') {
    ctx.beginPath();
    ctx.arc(hx - (o.view === 'side' ? 88 : 0), HEAD_CY - 92, 30, 0, Math.PI * 2);
    ctx.fillStyle = colour;
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = 3;
    ctx.stroke();
  }
  if (style === 'hard-hat') {
    ctx.beginPath();
    ctx.moveTo(hx - HEAD_R - 6, HEAD_CY - 30);
    ctx.quadraticCurveTo(hx, HEAD_CY - HEAD_R - 46, hx + HEAD_R + 6, HEAD_CY - 30);
    ctx.closePath();
    ctx.fillStyle = '#E8B84B';
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = LINE;
    ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,0.35)';
    ctx.fillRect(hx - 42, HEAD_CY - 78, 84, 9);
  }

  // Strand lines and the lighter highlight band, per the spec.
  ctx.strokeStyle = 'rgba(255,255,255,0.28)';
  ctx.lineWidth = 3;
  for (let i = 0; i < 3; i += 1) {
    ctx.beginPath();
    ctx.moveTo(hx - 46 + i * 34, HEAD_CY - 76);
    ctx.quadraticCurveTo(hx - 30 + i * 34, HEAD_CY - 58, hx - 22 + i * 34, HEAD_CY - 44);
    ctx.stroke();
  }
  ctx.strokeStyle = 'rgba(255,255,255,0.16)';
  ctx.lineWidth = 10;
  ctx.beginPath();
  ctx.arc(hx, HEAD_CY, HEAD_R - 12, -2.4, -1.3);
  ctx.stroke();
}

function brow(ctx: CanvasRenderingContext2D, x1: number, y1: number, x2: number, y2: number): void {
  ctx.strokeStyle = INK;
  ctx.lineWidth = 5;
  ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();
}

function drawFace(ctx: CanvasRenderingContext2D, o: PaintOpts): void {
  if (o.view === 'back') {
    return;
  }
  const hx = headCX(o.view);
  const hy = HEAD_CY;
  const side = o.view === 'side';
  const three = o.view === 'three-quarter';

  const eyeNear: [number, number] = side ? [hx + 34, hy - 2] : three ? [hx + 40, hy - 2] : [hx + 34, hy - 2];
  const eyeFar: [number, number] = three ? [hx - 22, hy - 2] : [hx - 34, hy - 2];
  const mouthX = side ? hx + 30 : hx;
  const mouthY = hy + 46;

  const eyes = (rx: number, ry: number, shift: [number, number] = [0, 0]) => {
    if (o.blink) {
      ctx.strokeStyle = INK;
      ctx.lineWidth = 5;
      for (const p of side ? [eyeNear] : [eyeNear, eyeFar]) {
        ctx.beginPath();
        ctx.moveTo(p[0] - 11, p[1] + shift[1]);
        ctx.lineTo(p[0] + 11, p[1] + shift[1]);
        ctx.stroke();
      }
      return;
    }
    const draw = (p: [number, number], scale: number) => {
      ctx.beginPath();
      ctx.ellipse(p[0] + shift[0], p[1] + shift[1], rx * scale, ry, 0, 0, Math.PI * 2);
      ctx.fillStyle = INK;
      ctx.fill();
    };
    draw(eyeNear, 1);
    if (!side) {
      draw(eyeFar, three ? 0.78 : 1);
    }
  };

  const mouth = () => {
    if (o.mouthOpen > 0.06) {
      ctx.beginPath();
      ctx.ellipse(mouthX, mouthY + 2, side ? 9 : 13, 5 + 13 * o.mouthOpen, 0, 0, Math.PI * 2);
      ctx.fillStyle = '#3A2320';
      ctx.fill();
      ctx.strokeStyle = INK;
      ctx.lineWidth = 3;
      ctx.stroke();
      return;
    }
    ctx.strokeStyle = INK;
    ctx.lineWidth = 5;
    ctx.lineCap = 'round';
    const curve = (dy: number, w: number) => {
      ctx.beginPath();
      ctx.moveTo(mouthX - w, mouthY);
      ctx.quadraticCurveTo(mouthX, mouthY + dy, mouthX + w, mouthY);
      ctx.stroke();
    };
    switch (o.expression) {
      case 'happy':
        curve(16, side ? 12 : 20);
        break;
      case 'sad':
      case 'concerned':
        ctx.beginPath();
        ctx.moveTo(mouthX - 16, mouthY + 6);
        ctx.quadraticCurveTo(mouthX, mouthY - 8, mouthX + 16, mouthY + 6);
        ctx.stroke();
        break;
      case 'surprised':
      case 'panic':
        ctx.beginPath();
        ctx.arc(mouthX, mouthY + 2, 9, 0, Math.PI * 2);
        ctx.stroke();
        break;
      case 'deadpan':
      case 'angry':
        ctx.beginPath();
        ctx.moveTo(mouthX - 16, mouthY + 2);
        ctx.lineTo(mouthX + 16, mouthY + 2);
        ctx.stroke();
        break;
      case 'thinking':
        ctx.beginPath();
        ctx.moveTo(mouthX + 2, mouthY + 3);
        ctx.lineTo(mouthX + 20, mouthY + 1);
        ctx.stroke();
        break;
      default:
        curve(9, side ? 12 : 17);
        break;
    }
  };

  switch (o.expression) {
    case 'happy':
      brow(ctx, hx - 52, hy - 42, hx - 20, hy - 50);
      brow(ctx, hx + 20, hy - 50, hx + 52, hy - 42);
      eyes(9, 12);
      break;
    case 'surprised':
      brow(ctx, hx - 52, hy - 56, hx - 20, hy - 58);
      brow(ctx, hx + 20, hy - 58, hx + 52, hy - 56);
      eyes(13, 15);
      break;
    case 'thinking':
      brow(ctx, hx - 52, hy - 40, hx - 20, hy - 52);
      brow(ctx, hx + 20, hy - 46, hx + 52, hy - 44);
      eyes(9, 12, [4, -4]);
      break;
    case 'concerned':
      brow(ctx, hx - 52, hy - 40, hx - 18, hy - 52);
      brow(ctx, hx + 18, hy - 52, hx + 52, hy - 40);
      eyes(9, 12);
      break;
    case 'angry':
      brow(ctx, hx - 54, hy - 56, hx - 16, hy - 38);
      brow(ctx, hx + 16, hy - 38, hx + 54, hy - 56);
      eyes(9, 10);
      break;
    case 'sad':
      brow(ctx, hx - 52, hy - 52, hx - 18, hy - 38);
      brow(ctx, hx + 18, hy - 38, hx + 52, hy - 52);
      eyes(9, 12, [0, 3]);
      break;
    case 'deadpan':
      brow(ctx, hx - 52, hy - 44, hx - 20, hy - 44);
      brow(ctx, hx + 20, hy - 44, hx + 52, hy - 44);
      eyes(9, 12);
      break;
    case 'panic':
      brow(ctx, hx - 52, hy - 58, hx - 18, hy - 54);
      brow(ctx, hx + 18, hy - 54, hx + 52, hy - 58);
      eyes(13, 15);
      // Sweat drops.
      ctx.fillStyle = 'rgba(120,180,220,0.9)';
      for (const dx of [-1, 1] as const) {
        ctx.beginPath();
        ctx.ellipse(hx + dx * 74, hy - 46 + (dx === 1 ? 10 : 0), 5, 8, 0, 0, Math.PI * 2);
        ctx.fill();
      }
      break;
    default:
      brow(ctx, hx - 52, hy - 46, hx - 20, hy - 44);
      brow(ctx, hx + 20, hy - 44, hx + 52, hy - 46);
      eyes(9, 12);
      break;
  }

  mouth();

  if (o.look.glasses) {
    ctx.strokeStyle = INK;
    ctx.lineWidth = 4;
    const lens = (x: number, r: number) => {
      ctx.beginPath();
      ctx.arc(x, hy - 2, r, 0, Math.PI * 2);
      ctx.stroke();
    };
    lens(eyeNear[0], side ? 22 : 24);
    if (!side) {
      lens(eyeFar[0], three ? 18 : 24);
      ctx.beginPath();
      ctx.moveTo(eyeFar[0] + 24, hy - 4);
      ctx.lineTo(eyeNear[0] - 24, hy - 4);
      ctx.stroke();
    }
  }
}

function drawPickaxe(ctx: CanvasRenderingContext2D, o: PaintOpts): void {
  if (o.pickaxeAngle === null || o.pickaxeAngle === undefined) {
    return;
  }
  const gripX = CX + 58;
  const gripY = 268;
  const a = (o.pickaxeAngle * Math.PI) / 180;
  const len = 150;
  const tipX = gripX + Math.cos(a) * len;
  const tipY = gripY + Math.sin(a) * len;

  ctx.strokeStyle = '#6E4726';
  ctx.lineWidth = 13;
  ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(gripX, gripY);
  ctx.lineTo(tipX, tipY);
  ctx.stroke();
  ctx.strokeStyle = INK;
  ctx.lineWidth = 3;
  ctx.stroke();

  // The steel head: a curved bar across the end of the handle.
  ctx.save();
  ctx.translate(tipX, tipY);
  ctx.rotate(a);
  ctx.beginPath();
  ctx.moveTo(-9, -52);
  ctx.quadraticCurveTo(40, -21, 28, 0);
  ctx.quadraticCurveTo(40, 21, -9, 52);
  ctx.quadraticCurveTo(3, 0, -9, -52);
  ctx.closePath();
  ctx.fillStyle = '#CBD5DB';
  ctx.fill();
  ctx.strokeStyle = INK;
  ctx.lineWidth = 3;
  ctx.stroke();
  ctx.restore();
}

export function paintCharacter(ctx: CanvasRenderingContext2D, o: PaintOpts): void {
  ctx.save();
  ctx.lineJoin = 'round';
  drawLegs(ctx, o);
  drawTorso(ctx, o);
  drawArms(ctx, o);
  drawHead(ctx, o);
  drawHair(ctx, o);
  if (!o.faceless) {
    drawFace(ctx, o);
  }
  drawPickaxe(ctx, o);
  ctx.restore();
}

/** Darken or lighten a hex colour by a factor, so the shade is derived and never hand-picked. */
export function shade(hex: string, factor: number): string {
  const n = parseInt(hex.replace('#', ''), 16);
  const r = Math.round(Math.min(255, ((n >> 16) & 255) * factor));
  const g = Math.round(Math.min(255, ((n >> 8) & 255) * factor));
  const b = Math.round(Math.min(255, (n & 255) * factor));
  return `#${((r << 16) | (g << 8) | b).toString(16).padStart(6, '0')}`;
}
