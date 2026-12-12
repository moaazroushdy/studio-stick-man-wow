#!/usr/bin/env node
// The staging rules, by calculation instead of by eye.
//
// The spec asks for this before a render: "list every character's distance to the nearest wall and
// to its neighbours and confirm each passes", and for every camera key, confirm the camera is
// inside the room, above the floor and not inside a character. A character was sliced in half in a
// test render because it stood inside a wall; this is the check that would have caught it.
//
//   node tools/stage-check.mjs [--verbose]
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {dirname, join} from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const beats = JSON.parse(readFileSync(join(here, '..', 'src', 'beats.json'), 'utf8'));
const verbose = process.argv.includes('--verbose');

const {w: BODY_W, h: BODY_H} = beats.body;
const MIN_WALL = BODY_W;              // one full body width from a wall, rail, pillar or large prop
const MIN_NEIGHBOUR = BODY_W * 1.2;   // 1.2 body widths, centre to centre
const MIN_CAMERA = BODY_H * 2;        // two body heights, unless the shot is an earned close-up
const PASS = 'PASS';
const FAIL = 'FAIL';

let failures = 0;
const line = (verdict, text, number) => {
  if (verdict === FAIL) failures += 1;
  const shown = number === undefined ? '' : `  ${number.toFixed(2)}`;
  console.log(`${verdict.padEnd(4)}  ${text}${shown}`);
};

const distToSegment = ([px, pz], [ax, az], [bx, bz]) => {
  const dx = bx - ax;
  const dz = bz - az;
  const len2 = dx * dx + dz * dz || 1;
  const t = Math.max(0, Math.min(1, ((px - ax) * dx + (pz - az) * dz) / len2));
  return Math.hypot(px - (ax + t * dx), pz - (az + t * dz));
};

// Distance from a point to an axis-aligned rectangle (0 when the point is inside it).
const distToRect = ([px, pz], r) => {
  const dx = Math.max(r.x - r.w / 2 - px, 0, px - (r.x + r.w / 2));
  const dz = Math.max(r.z - r.d / 2 - pz, 0, pz - (r.z + r.d / 2));
  return Math.hypot(dx, dz);
};

// The camera position formula, repeated from src/camera/angles.ts so the check measures the same
// camera the render builds.
const orbitPoint = ({target, azimuth, elevation, distance}) => {
  const az = (azimuth * Math.PI) / 180;
  const el = (elevation * Math.PI) / 180;
  return [
    target[0] + distance * Math.sin(az) * Math.cos(el),
    target[1] + distance * Math.sin(el),
    target[2] + distance * Math.cos(az) * Math.cos(el),
  ];
};

const viewFor = (facing, charPos, camPos) => {
  const norm = (v) => {
    const m = Math.hypot(v[0], v[1]) || 1;
    return [v[0] / m, v[1] / m];
  };
  const f = norm(facing);
  const toCam = norm([camPos[0] - charPos[0], camPos[1] - charPos[1]]);
  const dot = Math.max(-1, Math.min(1, f[0] * toCam[0] + f[1] * toCam[1]));
  const deg = (Math.acos(dot) * 180) / Math.PI;
  const mirrored = f[0] * toCam[1] - f[1] * toCam[0] < 0;
  const view = deg <= 25 ? 'front' : deg <= 70 ? 'three-quarter' : deg <= 115 ? 'side' : 'back';
  return {view, deg, mirrored};
};

const {room, walls, props} = beats.set;
console.log(`set ${beats.set.id}  room ${room.maxX - room.minX} x ${room.maxZ - room.minZ}  body ${BODY_W} x ${BODY_H}`);
console.log(`rules: wall and prop clearance >= ${MIN_WALL}, neighbour spacing >= ${MIN_NEIGHBOUR}, camera to character >= ${MIN_CAMERA}\n`);

for (const beat of beats.beats) {
  console.log(`beat ${beat.n}  ${beat.start}s to ${beat.end}s  ${beat.shot}`);
  const chars = beat.characters;

  for (const c of chars) {
    const p = [c.x, c.z];
    let nearestWall = {id: 'none', d: Infinity};
    for (const w of walls) {
      const d = distToSegment(p, w.a, w.b);
      if (d < nearestWall.d) nearestWall = {id: w.id, d};
    }
    line(nearestWall.d >= MIN_WALL ? PASS : FAIL, `${c.id} to nearest wall (${nearestWall.id})`, nearestWall.d);

    let nearestProp = {id: 'none', d: Infinity};
    for (const r of props) {
      const d = distToRect(p, r);
      if (d < nearestProp.d) nearestProp = {id: r.id, d};
    }
    line(nearestProp.d >= MIN_WALL ? PASS : FAIL, `${c.id} to nearest prop (${nearestProp.id})`, nearestProp.d);
  }

  for (let i = 0; i < chars.length; i += 1) {
    for (let j = i + 1; j < chars.length; j += 1) {
      const d = Math.hypot(chars[i].x - chars[j].x, chars[i].z - chars[j].z);
      line(d >= MIN_NEIGHBOUR ? PASS : FAIL, `${chars[i].id} to ${chars[j].id}`, d);
    }
  }

  const keys = beat.camera.keys;
  const samples = [];
  for (let k = 0; k < keys.length; k += 1) {
    samples.push({label: `key ${k + 1}`, orbit: keys[k].orbit});
    const next = keys[k + 1];
    if (next) {
      for (let s = 1; s < 4; s += 1) {
        const u = s / 4;
        const mix = (a, b) => a + (b - a) * u;
        samples.push({
          label: `path ${k + 1}->${k + 2} at ${u}`,
          orbit: {
            target: keys[k].orbit.target.map((v, i) => mix(v, next.orbit.target[i])),
            azimuth: mix(keys[k].orbit.azimuth, next.orbit.azimuth),
            elevation: mix(keys[k].orbit.elevation, next.orbit.elevation),
            distance: mix(keys[k].orbit.distance, next.orbit.distance),
          },
        });
      }
    }
  }

  for (const s of samples) {
    const [x, y, z] = orbitPoint(s.orbit);
    const inside =
      x > room.minX + 0.3 && x < room.maxX - 0.3 &&
      z > room.minZ + 0.3 && z < room.maxZ - 0.3 &&
      y > room.minY && y < room.maxY;
    if (verbose || !inside) {
      line(inside ? PASS : FAIL, `${s.label} inside the room`, undefined);
    }
    for (const c of chars) {
      const d = Math.hypot(x - c.x, y - BODY_H * 0.55, z - c.z);
      if (verbose || d < MIN_CAMERA) {
        line(d >= MIN_CAMERA ? PASS : FAIL, `${s.label} to ${c.id}`, d);
      }
    }
  }

  // Which of the four drawn views the camera sees, at each key. The clip has to show the turn.
  for (let k = 0; k < keys.length; k += 1) {
    const pos = orbitPoint(keys[k].orbit);
    const seen = chars.map((c) => {
      const facing = c.turnsToCameraAt !== undefined && k === keys.length - 1 ? [0, 1] : c.facing;
      const v = viewFor(facing, [c.x, c.z], [pos[0], pos[2]]);
      return `${c.id} ${v.view} ${v.deg.toFixed(0)}deg${v.mirrored ? ' mirrored' : ''}`;
    });
    console.log(`      key ${k + 1} sees: ${seen.join(', ')}`);
  }
  console.log('');
}

console.log(failures === 0 ? 'stage-check: all checks pass' : `stage-check: ${failures} check(s) failed`);
process.exit(failures === 0 ? 0 : 1);
