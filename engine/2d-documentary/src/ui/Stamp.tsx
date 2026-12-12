// The date or place stamp: a small yellow tag hanging from a string at a top corner. It drops in
// and swings like a damped pendulum, all of it computed from the frame number, no CSS animation.
import React from 'react';
import {useCurrentFrame, useVideoConfig, AbsoluteFill} from 'remotion';
import {PALETTE} from '../theme';
import {useHandFont} from '../lib/fonts';

export const Stamp: React.FC<{text: string; atFrame?: number}> = ({text, atFrame = 12}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const fontReady = useHandFont();
  const t = Math.max(0, (frame - atFrame) / fps);
  const drop = 1 - Math.exp(-t * 9);
  const swing = Math.exp(-t * 2.4) * Math.sin(t * 11) * 14;
  const visible = frame >= atFrame;

  if (!visible) {
    return null;
  }

  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div
        style={{
          position: 'absolute',
          right: 54,
          top: 0,
          transformOrigin: 'top center',
          transform: `translateY(${drop * 44 - 44}px) rotate(${swing}deg)`,
        }}
      >
        <div style={{width: 2, height: 46, background: 'rgba(17,17,17,0.55)', margin: '0 auto'}} />
        <div
          style={{
            background: '#F2C879',
            color: '#231F1B',
            border: '3px solid #111111',
            borderRadius: 6,
            padding: '10px 18px 12px',
            fontFamily: fontReady ? 'Caveat, sans-serif' : 'sans-serif',
            fontWeight: 600,
            fontSize: 40,
            letterSpacing: 1,
            boxShadow: `0 6px 0 rgba(0,0,0,0.18)`,
            whiteSpace: 'nowrap',
            transform: 'translateX(-50%) translateX(90px)',
          }}
        >
          {text}
        </div>
      </div>
    </AbsoluteFill>
  );
};
