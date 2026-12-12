// One panel: a dug chamber on the left, a rock face on the right, one white stickman between them.
// Everything is real geometry inside the same world as the other three panels.
import React from 'react';
import * as THREE from 'three';
import {Character} from '../rig/Character';
import {STAGE} from './layout';
import type {PanelState} from './panelState';
import type {Look} from '../rig/paint';

const INK = 0x111111;

const Box: React.FC<{
  size: [number, number, number];
  position: [number, number, number];
  color: string;
  outline?: number;
}> = ({size, position, color, outline = 0.02}) => (
  <group position={position}>
    <mesh>
      <boxGeometry args={size} />
      <meshToonMaterial color={color} />
    </mesh>
    <mesh>
      <boxGeometry args={[size[0] + outline * 2, size[1] + outline * 2, size[2] + outline * 2]} />
      <meshBasicMaterial color={INK} side={THREE.BackSide} />
    </mesh>
  </group>
);

const WHITE: Look = {skin: '#F7F5F2', hair: '#F7F5F2', style: 'none', coat: '#F7F5F2', shirt: '#F7F5F2'};

const ROCKS: [number, number, number, string][] = [
  [-1.2, 0.9, 0.55, '#6B4A2A'],
  [0.1, 1.4, 0.6, '#5A3B21'],
  [1.4, 0.7, 0.5, '#7A5533'],
  [-0.4, -0.4, 0.62, '#63421F'],
  [1.0, -1.3, 0.55, '#7A5533'],
  [2.2, 1.5, 0.45, '#5A3B21'],
];

export const Panel: React.FC<{index: number; state: PanelState}> = ({index, state}) => {
  // The floor sits above the panel edge, so a figure standing on it keeps its feet inside the frame.
  const floorY = -STAGE.h / 2 + 0.62;

  return (
    <group>
      <Box size={[STAGE.w, 0.26, 5.2]} position={[0, floorY, 0.5]} color="#3A2B1C" />
      <Box size={[5.2, 0.06, 4.6]} position={[-3.2, floorY + 0.14, 0.3]} color="#141110" outline={0.006} />

      <Box size={[5.6, STAGE.h, 0.4]} position={[-3.1, 0, -1.7]} color="#050505" outline={0.01} />
      <Box size={[5.6, 0.4, 5.0]} position={[-3.1, STAGE.h / 2 - 0.2, 0.5]} color="#0A0A0A" outline={0.01} />

      <Box size={[6.6, STAGE.h, 1.8]} position={[3.1, 0, -1.1]} color="#5A3D24" />
      {ROCKS.map(([x, y, r, colour], k) => (
        <Box key={k} size={[r * 1.6, r * 1.3, 0.7]} position={[x + 2.6, y + 0.2, -0.3]} color={colour} outline={0.014} />
      ))}

      {state.boulders.map((b, k) => (
        <mesh key={k} position={[b.x, floorY + b.y, 0.6]} rotation={[b.spin, b.spin * 0.7, b.spin * 0.4]}>
          <boxGeometry args={[b.r * 2, b.r * 2, b.r * 2]} />
          <meshToonMaterial color="#6B4A2A" />
        </mesh>
      ))}

      {state.cavern > 0 ? (
        <group position={[4.0, 0, 0.2]}>
          <pointLight color="#38E1D6" intensity={6 * state.cavern} distance={7} position={[0.4, 0.2, 1.4]} />
          {[
            [0.2, 0.4, 0.1],
            [0.9, 0.9, -0.1],
            [1.2, 0.1, 0.2],
            [0.1, 1.2, 0.0],
            [0.7, -0.9, 0.3],
          ].map(([x, y, z], k) => (
            <mesh key={k} position={[x, y, z]} rotation={[0.4, 0.6, 0.2]}>
              <octahedronGeometry args={[0.16 * (0.6 + state.diamonds * 0.6), 0]} />
              <meshBasicMaterial color="#7BF3EA" />
            </mesh>
          ))}
        </group>
      ) : null}

      <pointLight
        color={index === 1 && state.tintAlpha > 0.15 ? '#FF6A5E' : '#F2C879'}
        intensity={index === 0 ? 1.5 : 1.2}
        distance={10}
        position={[state.charX + 1.2, 0.9, 2.4]}
      />

      <group position={[0, floorY, 0]}>
      <Character
        id={`panel-${index}`}
        x={state.charX}
        z={0.3}
        facing={[state.facing, 0]}
        expression="deadpan"
        pose={state.pickaxeAngle === null ? 'walking' : 'talking'}
        mouthOpen={0}
        blink={false}
        look={WHITE}
        faceless
        pickaxeAngle={state.pickaxeAngle}
      />
      </group>

      {state.tint ? (
        <mesh position={[0, 0, 3.2]}>
          <planeGeometry args={[STAGE.w, STAGE.h]} />
          <meshBasicMaterial color={state.tint} transparent opacity={state.tintAlpha} />
        </mesh>
      ) : null}
    </group>
  );
};
