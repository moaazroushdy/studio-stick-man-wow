// One character in the set: a flat card standing at its spot, always turning to face the camera,
// with a soft shadow on the ground. The drawing inside the card is chosen from the view angle.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {useThree} from '@react-three/fiber';
import {useCurrentFrame} from 'remotion';
import {CARD} from '../theme';
import {paintCharacter, type Expression, type Look, type Pose, CARD_W, CARD_H} from './paint';
import {chooseView} from './views';

type Slot = {canvas: HTMLCanvasElement; ctx: CanvasRenderingContext2D; texture: THREE.CanvasTexture; key: string};

function makeSlot(): Slot {
  const canvas = document.createElement('canvas');
  canvas.width = CARD_W * 2;
  canvas.height = CARD_H * 2;
  const ctx = canvas.getContext('2d')!;
  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.anisotropy = 4;
  return {canvas, ctx, texture, key: ''};
}

export type CharacterProps = {
  id: string;
  x: number;
  z: number;
  facing: [number, number];
  expression: Expression;
  pose: Pose;
  mouthOpen: number;
  blink: boolean;
  look: Look;
  faceless?: boolean;
  pickaxeAngle?: number | null;
};

const shadowTex = (() => {
  let cached: THREE.CanvasTexture | null = null;
  return () => {
    if (cached) return cached;
    const c = document.createElement('canvas');
    c.width = 128;
    c.height = 128;
    const g = c.getContext('2d')!;
    const rad = g.createRadialGradient(64, 64, 4, 64, 64, 62);
    rad.addColorStop(0, 'rgba(0,0,0,0.42)');
    rad.addColorStop(0.6, 'rgba(0,0,0,0.16)');
    rad.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = rad;
    g.fillRect(0, 0, 128, 128);
    cached = new THREE.CanvasTexture(c);
    return cached;
  };
})();

export const Character: React.FC<CharacterProps> = (p) => {
  const {camera} = useThree();
  const frame = useCurrentFrame();
  const slot = useMemo(makeSlot, [p.id]);
  const camXZ: [number, number] = [camera.position.x, camera.position.z];
  const {view, mirrored} = chooseView(p.facing, [p.x, p.z], camXZ);

  const key = JSON.stringify([
    view,
    p.expression,
    p.pose,
    Math.round(p.mouthOpen * 20),
    p.blink,
    p.look,
    p.faceless ? 1 : 0,
    p.pickaxeAngle === null || p.pickaxeAngle === undefined ? 'x' : Math.round(p.pickaxeAngle),
  ]);
  useMemo(() => {
    if (slot.key === key) return;
    slot.key = key;
    slot.ctx.setTransform(2, 0, 0, 2, 0, 0);
    slot.ctx.clearRect(0, 0, CARD_W, CARD_H);
    paintCharacter(slot.ctx, {
      view,
      expression: p.expression,
      pose: p.pose,
      mouthOpen: p.mouthOpen,
      blink: p.blink,
      look: p.look,
      faceless: p.faceless,
      pickaxeAngle: p.pickaxeAngle,
    });
    slot.texture.needsUpdate = true;
  }, [key]);

  const yaw = Math.atan2(camera.position.x - p.x, camera.position.z - p.z);
  const bob = Math.sin((frame / 30) * 1.7) * 0.006; // idle breathing, every frame, tiny
  const shadow = shadowTex();

  return (
    <group>
      <mesh position={[p.x, 0.012, p.z]} rotation={[-Math.PI / 2, 0, 0]}>
        <planeGeometry args={[CARD.w * 0.86, CARD.w * 0.62]} />
        <meshBasicMaterial map={shadow} transparent depthWrite={false} />
      </mesh>
      <mesh
        position={[p.x, CARD.h / 2 + bob, p.z]}
        rotation={[0, yaw, 0]}
        scale={[mirrored ? -1 : 1, 1, 1]}
      >
        <planeGeometry args={[CARD.w, CARD.h]} />
        <meshBasicMaterial map={slot.texture} transparent alphaTest={0.02} toneMapped={false} side={THREE.DoubleSide} />
      </mesh>
    </group>
  );
};
