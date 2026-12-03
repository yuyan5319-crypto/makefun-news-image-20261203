// One-day news poster entry: the image is entry.png next to this file, and
// this program places an exact copy of it at <output>/entry.png, where
// <output> is MAKEFUN_OUTPUT_DIR (or /output on the grader). Node 22 runs
// this file as TypeScript directly; it uses only the standard library and
// needs no network, so the two grading runs produce identical bytes.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

const png = readFileSync(source);
const problems = checkImage(png);
mkdirSync(outDir, { recursive: true });
writeFileSync(target, png);
for (const p of problems) console.error(`main.ts: ${p}`);
console.error(`main.ts: wrote ${target} (${png.length} bytes)`);

// Read the PNG signature and IHDR dimensions from the first bytes and
// report every gate limit the picture breaks; an empty list means it fits.
function checkImage(buf: Buffer): string[] {
  const bad: string[] = [];
  if (buf.length > MAX_BYTES) {
    bad.push(`entry.png is ${buf.length} bytes, over the ${MAX_BYTES} byte cap`);
  }
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = magic.every((b, i) => buf[i] === b);
  if (!isPng || buf.length < 24) {
    bad.push('entry.png is not a readable PNG');
    return bad;
  }
  const width = buf.readUInt32BE(16);
  const height = buf.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    bad.push(`entry.png is ${width}x${height} pixels, over the ${MAX_SIDE}x${MAX_SIDE} cap`);
  }
  return bad;
}
