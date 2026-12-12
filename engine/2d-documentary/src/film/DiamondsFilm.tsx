// Four tunnels, one frame, one locked-off camera per tunnel. 1080x1920, 32 s.
//
// Each panel is its own 3D stage, so the depth, the light and the cavern glow are real geometry
// rather than a painted backdrop; the header, the dots, the names and the spoken lines are drawn in
// the frame over them.
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {FILM, PANEL_CAMERA, PANEL_H, PANEL_W, panelBand} from './layout';
import {panelState} from './panelState';
import {Panel} from './Panel';
import {useHandFont} from '../lib/fonts';

const PANELS = [
  {name: 'ANGER', dot: '#E23B32'},
  {name: 'OBSESSION', dot: '#E23B32'},
  {name: 'DISCIPLINE', dot: '#F4F1EA'},
  {name: 'MOTIVATION', dot: '#F4F1EA'},
];

const GOLD = '#E8B84B';

const Header: React.FC<{frame: number}> = ({frame}) => {
  const flip = frame >= 29 * FILM.fps;
  return (
    <div
      style={{
        position: 'absolute',
        top: 0,
        left: 0,
        right: 0,
        height: 132,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        background: 'linear-gradient(180deg, rgba(6,5,4,0.94) 0%, rgba(6,5,4,0.78) 72%, rgba(6,5,4,0) 100%)',
      }}
    >
      <div
        style={{
          fontFamily: 'Helvetica, Arial, sans-serif',
          fontWeight: 800,
          fontSize: 54,
          letterSpacing: 1.2,
          color: '#F6F2E9',
          textShadow: '0 3px 0 rgba(0,0,0,0.55)',
          whiteSpace: 'nowrap',
        }}
      >
        {flip ? (
          <>
            WHICH ONE ARE <span style={{color: GOLD}}>YOU?</span>
          </>
        ) : (
          <>
            WHO REACHES THE <span style={{color: GOLD}}>DIAMONDS?</span>
          </>
        )}
      </div>
    </div>
  );
};

const Labels: React.FC = () => (
  <>
    {PANELS.map((p, i) => (
      <div
        key={p.name}
        style={{position: 'absolute', top: panelBand(i).top + 10, left: 20, display: 'flex', alignItems: 'center', gap: 9}}
      >
        <div style={{width: 13, height: 13, borderRadius: 7, background: p.dot, boxShadow: '0 0 0 2px rgba(0,0,0,0.55)'}} />
        <div
          style={{
            fontFamily: 'Helvetica, Arial, sans-serif',
            fontWeight: 700,
            fontSize: 22,
            letterSpacing: 3.5,
            color: '#EDE7DA',
            opacity: 0.8,
          }}
        >
          {p.name}
        </div>
      </div>
    ))}
    {[1, 2, 3].map((i) => (
      <div key={i} style={{position: 'absolute', top: panelBand(i).top - 3, left: 0, right: 0, height: 6, background: '#0A0908'}} />
    ))}
  </>
);

const Captions: React.FC<{captions: (string | null)[]; frame: number}> = ({captions, frame}) => {
  const fontReady = useHandFont();
  return (
    <>
      {captions.map((text, i) => {
        if (!text) return null;
        const band = panelBand(i);
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              top: band.top + band.height - 62,
              left: 0,
              right: 0,
              textAlign: 'center',
              fontFamily: fontReady ? 'Caveat, sans-serif' : 'sans-serif',
              fontWeight: 600,
              fontSize: 50,
              color: '#F8F4EA',
              letterSpacing: 1,
              textShadow: '0 3px 0 rgba(0,0,0,0.8), 0 0 20px rgba(0,0,0,0.85)',
            }}
          >
            {text}
          </div>
        );
      })}
    </>
  );
};

export const DiamondsFilm: React.FC = () => {
  const frame = useCurrentFrame();
  const states = [0, 1, 2, 3].map((i) => panelState(i, frame));

  return (
    <AbsoluteFill style={{backgroundColor: '#080706'}}>
      {[0, 1, 2, 3].map((i) => (
        <div key={i} style={{position: 'absolute', top: panelBand(i).top, left: 0, width: PANEL_W, height: PANEL_H}}>
          <ThreeCanvas
            width={PANEL_W}
            height={PANEL_H}
            camera={{fov: PANEL_CAMERA.fov, near: 0.1, far: 60, position: PANEL_CAMERA.position}}
            style={{backgroundColor: '#080706'}}
          >
            <color attach="background" args={['#080706']} />
            <ambientLight intensity={0.5} />
            <directionalLight position={[3, 6, 10]} intensity={0.7} color="#FFF0D8" />
            <directionalLight position={[-5, 3, 8]} intensity={0.32} color="#C9B79C" />
            <Panel index={i} state={states[i]} />
          </ThreeCanvas>
        </div>
      ))}
      <Labels />
      <Captions captions={states.map((s) => s.caption)} frame={frame} />
      <Header frame={frame} />
    </AbsoluteFill>
  );
};
