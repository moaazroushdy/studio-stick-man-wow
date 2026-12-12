// Render one composition, with the flags a machine without a graphics card needs.
//
//   npm run beat                                  # a machine with a GPU: Remotion's defaults
//   CHROME_PATH=/usr/bin/google-chrome GL=swangle npm run beat   # cloud box, software WebGL
//
// Remotion's own headless shell is downloaded on first use when CHROME_PATH is not set.
import {spawn} from 'node:child_process';

const [, , id, out] = process.argv;
if (!id || !out) {
  console.error('usage: node tools/render.mjs <composition-id> <out-file>');
  process.exit(2);
}

const args = ['remotion', 'render', 'src/index.ts', id, out, '--concurrency=1'];
if (process.env.CHROME_PATH) args.push(`--browser-executable=${process.env.CHROME_PATH}`);
if (process.env.GL) args.push(`--gl=${process.env.GL}`);

const child = spawn('npx', args, {stdio: 'inherit'});
child.on('exit', (code) => process.exit(code ?? 1));
