// Beat 01. One place, one camera idea, two characters, one hero object.
//
// The words this beat covers: "The box is sealed. The count starts at nine."
// No audio: this is a frame test, so the mouths run from a placeholder loudness curve and the beat
// table says so. In a finished film the same array comes from the voice-over.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import beats from '../beats.json';
import {PALETTE} from '../theme';
import {PollingPlace} from '../sets/PollingPlace';
import {Character} from '../rig/Character';
import {FloatCamera} from '../camera/FloatCamera';
import {Stamp} from '../ui/Stamp';
import {twos} from '../lib/twos';
import {placeholderLoudness} from '../lib/loudness';
import type {Look} from '../rig/paint';

const OFFICER: Look = {
  skin: '#E9C3A0',
  hair: '#2A2320',
  style: 'side-part',
  coat: PALETTE.slate,
  shirt: PALETTE.paper,
  tie: PALETTE.wood,
  accent: PALETTE.accent,
};

const OBSERVER: Look = {
  skin: '#C98F62',
  hair: '#1E1A17',
  style: 'bun',
  coat: PALETTE.teal,
  shirt: '#E7DFCB',
  glasses: true,
};

const beat = (beats as any).beats[0];

export const Beat01: React.FC = () => {
  const frame = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();

  // Limbs and mouths move on twos; the camera runs on every frame.
  const f2 = twos(frame);

  const officerSpeaking = frame < 72;
  const observerSpeaking = frame >= 78 && frame < 144;
  const mouthOfficer = officerSpeaking ? placeholderLoudness(f2, fps, 11) : 0;
  const mouthObserver = observerSpeaking ? placeholderLoudness(f2, fps, 23) : 0;

  // A blink about every 3.2 seconds, and never on frame 0.
  const blink = frame > 0 && frame % 96 < 2;

  const turned = frame >= Math.round(4.65 * fps);
  const observerFacing: [number, number] = turned ? [0, 1] : [-0.75, 0.66];

  const keys = beat.camera.keys.map((k: any) => ({t: k.t, orbit: k.orbit}));

  return (
    <AbsoluteFill style={{backgroundColor: '#161B20'}}>
      <ThreeCanvas
        width={width}
        height={height}
        camera={{fov: 45, near: 0.1, far: 90, position: [0, 4.6, 8.6]}}
      >
        <color attach="background" args={['#161B20']} />
        <fog attach="fog" args={['#1C2530', 14, 34]} />
        <ambientLight intensity={0.62} />
        <directionalLight position={[5, 9, 7]} intensity={1.15} color="#FFF3DE" />
        <directionalLight position={[-6, 4, 4]} intensity={0.28} color="#9FB6C8" />
        <FloatCamera keys={keys} />
        <PollingPlace />
        <Character
          id="officer"
          x={beat.characters[0].x}
          z={beat.characters[0].z}
          facing={beat.characters[0].facing as [number, number]}
          expression={officerSpeaking ? 'neutral' : 'deadpan'}
          pose={officerSpeaking ? 'talking' : 'idle'}
          mouthOpen={mouthOfficer}
          blink={blink}
          look={OFFICER}
        />
        <Character
          id="observer"
          x={beat.characters[1].x}
          z={beat.characters[1].z}
          facing={observerFacing}
          expression={turned ? 'concerned' : 'deadpan'}
          pose={observerSpeaking ? 'talking' : 'idle'}
          mouthOpen={mouthObserver}
          blink={blink}
          look={OBSERVER}
        />
      </ThreeCanvas>
      <Stamp text="POLLING STATION 21:04" atFrame={14} />
    </AbsoluteFill>
  );
};
