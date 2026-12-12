// One set: a polling station at night. Real geometry, toon fills, an ink outline on every object,
// practical light where the story has it, and one accent colour that belongs to the hero object.
//
// Everything is a box, a cylinder or a cone. That is the point: a set the camera can travel through
// is built from solids, and a flat backdrop cannot be flown past.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {useCurrentFrame} from 'remotion';
import {PALETTE} from '../theme';
import {hash01} from '../lib/rand';
import {useHandFont} from '../lib/fonts';

type Vec3 = [number, number, number];

const INK = 0x111111;

const InkBox: React.FC<{
  size: Vec3;
  position: Vec3;
  color: string;
  rotation?: Vec3;
  outline?: number;
}> = ({size, position, color, rotation, outline = 0.022}) => (
  <group position={position} rotation={rotation}>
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

/** A soft blob shadow, drawn instead of ray-traced: no shadow map, no per-frame cost. */
const Blob: React.FC<{position: Vec3; scale: [number, number]; opacity?: number}> = ({position, scale, opacity = 0.22}) => {
  const tex = useMemo(() => {
    const c = document.createElement('canvas');
    c.width = 128;
    c.height = 128;
    const g = c.getContext('2d')!;
    const rad = g.createRadialGradient(64, 64, 2, 64, 64, 62);
    rad.addColorStop(0, `rgba(0,0,0,${opacity})`);
    rad.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = rad;
    g.fillRect(0, 0, 128, 128);
    return new THREE.CanvasTexture(c);
  }, [opacity]);
  return (
    <mesh position={[position[0], 0.014, position[2]]} rotation={[-Math.PI / 2, 0, 0]}>
      <planeGeometry args={scale} />
      <meshBasicMaterial map={tex} transparent depthWrite={false} />
    </mesh>
  );
};

/** The sign board: hand-lettered caps, drawn to a canvas with the embedded font. */
const Sign: React.FC<{position: Vec3; text: string}> = ({position, text}) => {
  const fontReady = useHandFont();
  const tex = useMemo(() => {
    const c = document.createElement('canvas');
    c.width = 512;
    c.height = 256;
    const g = c.getContext('2d')!;
    g.fillStyle = PALETTE.paper;
    g.fillRect(0, 0, 512, 256);
    g.strokeStyle = PALETTE.slate;
    g.lineWidth = 12;
    g.strokeRect(6, 6, 500, 244);
    g.fillStyle = PALETTE.slate;
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.font = `600 76px ${fontReady ? 'Caveat' : 'sans-serif'}`;
    g.fillText(text, 256, 100);
    g.font = `600 44px ${fontReady ? 'Caveat' : 'sans-serif'}`;
    g.fillStyle = PALETTE.wood;
    g.fillText('OPEN TILL NINE', 256, 186);
    const t = new THREE.CanvasTexture(c);
    t.colorSpace = THREE.SRGBColorSpace;
    return t;
  }, [fontReady, text]);

  return (
    <group position={position}>
      <mesh position={[0, 0.9, 0]}>
        <cylinderGeometry args={[0.07, 0.07, 1.8, 8]} />
        <meshToonMaterial color={PALETTE.wood} />
      </mesh>
      <mesh position={[0, 2.0, 0]}>
        <boxGeometry args={[1.9, 0.95, 0.08]} />
        <meshToonMaterial color={PALETTE.paper} />
      </mesh>
      <mesh position={[0, 2.0, 0.045]}>
        <planeGeometry args={[1.86, 0.92]} />
        <meshBasicMaterial map={tex} toneMapped={false} />
      </mesh>
      <mesh position={[0, 2.0, 0]}>
        <boxGeometry args={[1.98, 1.03, 0.14]} />
        <meshBasicMaterial color={INK} side={THREE.BackSide} />
      </mesh>
    </group>
  );
};

/** Dust in the lamp beam: in-world, seeded, driven from the frame number, dozens not thousands. */
const Dust: React.FC<{origin: Vec3}> = ({origin}) => {
  const frame = useCurrentFrame();
  const count = 42;
  const geo = useMemo(() => new THREE.BufferGeometry(), []);
  useMemo(() => {
    const arr = new Float32Array(count * 3);
    const t = frame / 30;
    for (let i = 0; i < count; i += 1) {
      const drift = t * (0.05 + 0.06 * hash01(21, i));
      arr[i * 3] = origin[0] + (hash01(22, i) - 0.5) * 2.6 + Math.sin(t * 0.4 + i) * 0.08;
      arr[i * 3 + 1] = origin[1] - 1.6 + ((hash01(23, i) + drift) % 1) * 3.0;
      arr[i * 3 + 2] = origin[2] + (hash01(24, i) - 0.5) * 2.4;
    }
    geo.setAttribute('position', new THREE.BufferAttribute(arr, 3));
  }, [frame]);
  return (
    <points geometry={geo}>
      <pointsMaterial size={0.055} color="#FFF3D6" transparent opacity={0.5} depthWrite={false} sizeAttenuation />
    </points>
  );
};

/** The hero object: the ballot box. Only the accent colour and the glow are allowed to be loud. */
const BallotBox: React.FC<{position: Vec3}> = ({position}) => (
  <group position={position}>
    <mesh>
      <boxGeometry args={[0.92, 0.72, 0.62]} />
      <meshToonMaterial color={PALETTE.accentDeep} emissive={PALETTE.accentDeep} emissiveIntensity={0.55} />
    </mesh>
    <mesh>
      <boxGeometry args={[0.97, 0.77, 0.67]} />
      <meshBasicMaterial color={INK} side={THREE.BackSide} />
    </mesh>
    <mesh position={[0, 0.22, 0.32]}>
      <boxGeometry args={[0.5, 0.06, 0.03]} />
      <meshBasicMaterial color={INK} />
    </mesh>
    <mesh position={[0, -0.1, 0.32]}>
      <planeGeometry args={[0.62, 0.3]} />
      <meshBasicMaterial color={PALETTE.paper} />
    </mesh>
    <pointLight color={PALETTE.accent} intensity={2.2} distance={5.5} position={[0, 0.2, 0.2]} />
  </group>
);

export const PollingPlace: React.FC = () => (
  <group>
    {/* Floor and its detail: a carpet strip and two painted lines, never one flat colour. */}
    <InkBox size={[18, 0.2, 15.6]} position={[0, -0.1, 0.8]} color={PALETTE.floor} />
    <InkBox size={[12, 0.02, 2.6]} position={[0, 0.011, 1.6]} color={PALETTE.wallShade} outline={0.006} />
    <InkBox size={[18, 0.02, 0.12]} position={[0, 0.012, -1.9]} color={PALETTE.teal} outline={0.006} />

    {/* Back wall, panels, posters, banner. */}
    <InkBox size={[18, 5.2, 0.24]} position={[0, 2.6, -7]} color={PALETTE.wallBeige} />
    {[-6.4, -3.6, 3.6, 6.4].map((x) => (
      <InkBox key={x} size={[2.4, 1.9, 0.08]} position={[x, 2.1, -6.85]} color={PALETTE.wallShade} outline={0.012} />
    ))}
    <InkBox size={[1.5, 1.9, 0.06]} position={[-1.4, 3.1, -6.8]} color={PALETTE.teal} outline={0.01} />
    <InkBox size={[1.5, 1.9, 0.06]} position={[1.4, 3.1, -6.8]} color={PALETTE.wood} outline={0.01} />
    <InkBox size={[7.2, 0.78, 0.08]} position={[0, 4.3, -6.78]} color={PALETTE.slate} outline={0.012} />
    <InkBox size={[7.0, 0.16, 0.04]} position={[0, 4.05, -6.7]} color={PALETTE.accent} outline={0.008} />

    {/* Side walls and the warm windows at night. */}
    <InkBox size={[0.24, 5.2, 15.6]} position={[-9, 2.6, 0.8]} color={PALETTE.wallShade} />
    <InkBox size={[0.24, 5.2, 15.6]} position={[9, 2.6, 0.8]} color={PALETTE.wallShade} />
    {[-4.2, 1.2].map((z) => (
      <InkBox key={z} size={[0.1, 1.5, 1.1]} position={[-8.85, 2.7, z]} color={PALETTE.warmWindow} outline={0.014} />
    ))}
    <InkBox size={[18, 0.2, 15.6]} position={[0, 5.3, 0.8]} color={PALETTE.nightBlue} />

    {/* Three voting booths on the left, sized for a person and a screen behind them. */}
    {[-6.6, -4.6, -2.6].map((x) => (
      <group key={x}>
        <InkBox size={[1.3, 0.09, 0.8]} position={[x, 0.95, -3.4]} color={PALETTE.wood} />
        {[
          [x - 0.55, -3.75],
          [x + 0.55, -3.75],
          [x - 0.55, -3.05],
          [x + 0.55, -3.05],
        ].map(([lx, lz], i) => (
          <InkBox key={i} size={[0.07, 0.95, 0.07]} position={[lx, 0.47, lz]} color={PALETTE.wood} outline={0.012} />
        ))}
        <InkBox size={[1.3, 1.1, 0.07]} position={[x, 1.55, -3.85]} color={PALETTE.slate} outline={0.014} />
        <Blob position={[x, 0, -3.4]} scale={[1.8, 1.3]} />
      </group>
    ))}

    {/* The count table, built for two people and a box. */}
    <InkBox size={[2.6, 0.1, 1.2]} position={[0, 1.0, -2.6]} color={PALETTE.wood} />
    {[
      [-1.2, -3.1],
      [1.2, -3.1],
      [-1.2, -2.1],
      [1.2, -2.1],
    ].map(([lx, lz], i) => (
      <InkBox key={i} size={[0.09, 1.0, 0.09]} position={[lx, 0.5, lz]} color={PALETTE.wood} outline={0.014} />
    ))}
    <Blob position={[0, 0, -2.6]} scale={[3.4, 1.9]} />
    <BallotBox position={[0, 1.42, -2.6]} />

    {/* A practical light: the lamp over the count. */}
    <mesh position={[0, 3.9, -1.4]}>
      <cylinderGeometry args={[0.02, 0.02, 1.4, 6]} />
      <meshToonMaterial color={INK} />
    </mesh>
    <mesh position={[0, 3.15, -1.4]}>
      <coneGeometry args={[0.52, 0.42, 16, 1, true]} />
      <meshToonMaterial color={PALETTE.slate} side={THREE.DoubleSide} />
    </mesh>
    <mesh position={[0, 2.98, -1.4]} rotation={[Math.PI / 2, 0, 0]}>
      <circleGeometry args={[0.44, 20]} />
      <meshBasicMaterial color="#FFE9B0" />
    </mesh>
    <pointLight color="#FFE9B0" intensity={1.35} distance={9} position={[0, 2.9, -1.4]} />

    <Sign position={[6.4, 0, -4.6]} text="POLLING" />
    <Dust origin={[0, 3.1, -1.4]} />
  </group>
);
