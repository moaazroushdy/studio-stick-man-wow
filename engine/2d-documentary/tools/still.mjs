// Render one still (the character sheet). Same flags as render.mjs.
import {spawn} from 'node:child_process';

const [, , id, out] = process.argv;
if (!id || !out) {
  console.error('usage: node tools/still.mjs <composition-id> <out-file>');
  process.exit(2);
}

const args = ['remotion', 'still', 'src/index.ts', id, out];
if (process.env.CHROME_PATH) args.push(`--browser-executable=${process.env.CHROME_PATH}`);
if (process.env.GL) args.push(`--gl=${process.env.GL}`);

const child = spawn('npx', args, {stdio: 'inherit'});
child.on('exit', (code) => process.exit(code ?? 1));
