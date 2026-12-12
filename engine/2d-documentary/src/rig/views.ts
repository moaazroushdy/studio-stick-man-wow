// Which of the four drawn views to show, from the angle between where the character faces and
// where the camera is. Front within about 25 degrees, three-quarter to 70, side to 115, back beyond.
import type {View} from './paint';

export type ViewChoice = {view: View; angleDeg: number; mirrored: boolean};

const norm = (v: [number, number]): [number, number] => {
  const m = Math.hypot(v[0], v[1]) || 1;
  return [v[0] / m, v[1] / m];
};

export function chooseView(
  facing: [number, number],
  charPos: [number, number],
  camPos: [number, number]
): ViewChoice {
  const f = norm(facing);
  const toCam = norm([camPos[0] - charPos[0], camPos[1] - charPos[1]]);
  const dot = Math.max(-1, Math.min(1, f[0] * toCam[0] + f[1] * toCam[1]));
  const angleDeg = (Math.acos(dot) * 180) / Math.PI;
  const cross = f[0] * toCam[1] - f[1] * toCam[0];
  const view: View =
    angleDeg <= 25 ? 'front' : angleDeg <= 70 ? 'three-quarter' : angleDeg <= 115 ? 'side' : 'back';
  return {view, angleDeg, mirrored: cross < 0};
}
