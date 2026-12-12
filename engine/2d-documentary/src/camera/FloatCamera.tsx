// The camera floats. One continuous move through all its waypoints: a Catmull-Rom curve over
// position and a second over the point being looked at, eased once over the whole move, never per
// leg. Per-leg easing is what makes a camera halt for a fraction of a second at every waypoint,
// which reads as a deliberate pause and was flagged as a defect in testing.
import React, {useLayoutEffect} from 'react';
import * as THREE from 'three';
import {useThree} from '@react-three/fiber';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import {orbitPoint, type Orbit} from './angles';
import {hashSigned} from '../lib/rand';

export type CameraKey = {t: number; orbit: Orbit};

const smoothstep = (u: number): number => {
  const c = Math.max(0, Math.min(1, u));
  return c * c * (3 - 2 * c);
};

export const FloatCamera: React.FC<{keys: CameraKey[]; settleAt?: number}> = ({keys, settleAt = 0.88}) => {
  const {camera} = useThree();
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();

  // One spline through every key, plus a short tail so the move finishes early and the shot settles.
  const posCurve = React.useMemo(
    () => new THREE.CatmullRomCurve3(keys.map((k) => new THREE.Vector3(...orbitPoint(k.orbit))), false, 'catmullrom', 0.5),
    [keys]
  );
  const tgtCurve = React.useMemo(
    () => new THREE.CatmullRomCurve3(keys.map((k) => new THREE.Vector3(...k.orbit.target)), false, 'catmullrom', 0.5),
    [keys]
  );

  const progress = Math.min(1, frame / (durationInFrames * settleAt));
  const u = smoothstep(progress);
  const pos = posCurve.getPoint(u);
  const tgt = tgtCurve.getPoint(u);

  // A very slow hand-held drift, so a settled shot is still alive. Seeded: the same on every render.
  const t = frame / fps;
  pos.x += 0.018 * Math.sin(t * 0.9) + 0.006 * hashSigned(3, frame);
  pos.y += 0.012 * Math.sin(t * 1.3 + 1.1) + 0.004 * hashSigned(5, frame);
  pos.z += 0.010 * Math.sin(t * 0.7 + 2.2);

  useLayoutEffect(() => {
    camera.position.copy(pos);
    camera.lookAt(tgt);
    camera.updateProjectionMatrix();
  });

  return null;
};
