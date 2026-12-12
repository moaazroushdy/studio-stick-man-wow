// Gate 5a: the sheet the user approves before anything is rendered.
// Four views, nine expressions, seven poses, palette swatches, drawn from the same painter the set
// uses, so what the user approves is what the film draws.
import React, {useLayoutEffect, useRef} from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {paintCharacter, CARD_W, CARD_H, type Expression, type Pose, type View, type Look} from '../rig/paint';
import {PALETTE} from '../theme';
import {useHandFont} from '../lib/fonts';

const LOOKS: {name: string; look: Look}[] = [
  {name: 'the officer', look: {skin: '#E9C3A0', hair: '#2A2320', style: 'side-part', coat: PALETTE.slate, shirt: PALETTE.paper, tie: PALETTE.wood, accent: PALETTE.accent}},
  {name: 'the observer', look: {skin: '#C98F62', hair: '#1E1A17', style: 'bun', coat: PALETTE.teal, shirt: '#E7DFCB', glasses: true}},
  {name: 'an extra', look: {skin: '#8D5B3C', hair: '#241E1A', style: 'hard-hat', coat: PALETTE.wood, shirt: '#DCCFB8'}},
];

const VIEWS: View[] = ['front', 'three-quarter', 'side', 'back'];
const EXPRESSIONS: Expression[] = ['neutral', 'happy', 'surprised', 'thinking', 'concerned', 'angry', 'sad', 'deadpan', 'panic'];
const POSES: Pose[] = ['idle', 'talking', 'pointing', 'holding', 'walking', 'cheering', 'shrugging'];

export const CharacterSheet: React.FC = () => {
  const ref = useRef<HTMLCanvasElement>(null);
  const fontReady = useHandFont();
  const frame = useCurrentFrame();

  useLayoutEffect(() => {
    const canvas = ref.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d')!;
    const W = 1920;
    const H = 1080;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.fillStyle = PALETTE.paper;
    ctx.fillRect(0, 0, W, H);
    const font = (px: number) => `600 ${px}px ${fontReady ? 'Caveat' : 'sans-serif'}`;
    ctx.fillStyle = PALETTE.ink;

    const draw = (opts: Parameters<typeof paintCharacter>[1], x: number, y: number, scale: number, label: string) => {
      ctx.save();
      ctx.translate(x, y);
      ctx.scale(scale, scale);
      paintCharacter(ctx, opts);
      ctx.restore();
      ctx.font = font(30);
      ctx.textAlign = 'center';
      ctx.fillStyle = PALETTE.slate;
      ctx.fillText(label, x + (CARD_W * scale) / 2, y + CARD_H * scale + 6);
    };

    ctx.font = font(46);
    ctx.textAlign = 'left';
    ctx.fillStyle = PALETTE.ink;
    ctx.fillText('Four views', 60, 52);
    VIEWS.forEach((v, i) => {
      draw(
        {view: v, expression: 'neutral', pose: 'idle', mouthOpen: 0, blink: false, look: LOOKS[0].look},
        60 + i * 300,
        70,
        0.62,
        v
      );
    });

    ctx.textAlign = 'left';
    ctx.font = font(46);
    ctx.fillText('Nine expressions', 60, 460);
    EXPRESSIONS.forEach((e, i) => {
      draw(
        {view: 'front', expression: e, pose: 'idle', mouthOpen: 0, blink: false, look: LOOKS[1].look},
        60 + i * 150,
        478,
        0.3,
        e
      );
    });

    ctx.textAlign = 'left';
    ctx.font = font(46);
    ctx.fillText('Seven poses', 60, 736);
    POSES.forEach((p, i) => {
      draw(
        {view: 'three-quarter', expression: 'neutral', pose: p, mouthOpen: 0, blink: false, look: LOOKS[2].look},
        60 + i * 180,
        754,
        0.3,
        p
      );
    });

    ctx.textAlign = 'left';
    ctx.font = font(46);
    ctx.fillText('Palette', 1420, 470);
    const swatches: [string, string][] = [
      ['ink', PALETTE.ink],
      ['paper', PALETTE.paper],
      ['teal', PALETTE.teal],
      ['wood', PALETTE.wood],
      ['slate', PALETTE.slate],
      ['wall', PALETTE.wallBeige],
      ['accent', PALETTE.accent],
    ];
    swatches.forEach(([name, hex], i) => {
      const x = 1420 + (i % 2) * 240;
      const y = 500 + Math.floor(i / 2) * 110;
      ctx.fillStyle = hex;
      ctx.fillRect(x, y, 90, 70);
      ctx.strokeStyle = PALETTE.ink;
      ctx.lineWidth = 2;
      ctx.strokeRect(x, y, 90, 70);
      ctx.textAlign = 'left';
      ctx.fillStyle = PALETTE.slate;
      ctx.font = font(28);
      ctx.fillText(name, x + 102, y + 30);
      ctx.font = font(22);
      ctx.fillText(hex, x + 102, y + 58);
    });

    ctx.textAlign = 'left';
    ctx.fillStyle = PALETTE.slate;
    ctx.font = font(26);
    ctx.fillText(`frame ${frame}`, 60, 1040);
  }, [fontReady, frame]);

  return (
    <AbsoluteFill style={{backgroundColor: PALETTE.paper}}>
      <canvas ref={ref} width={1920} height={1080} />
    </AbsoluteFill>
  );
};
