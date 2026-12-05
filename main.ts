// news-image-20261205 — a front page of the world's news for Saturday 5 December 2026.
//
// The image is drawn at build time by tools/render.py and committed as entry.png beside
// this file; at run time this program only copies it to /output/entry.png. That keeps the
// run deterministic and offline: no network, no clock, no randomness — two runs write the
// same bytes. Node 22, standard library only.
//
// Local run (outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output):
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const dest = join(outDir, 'entry.png');

copyFileSync(src, dest);

// Self-check against the gate limits (PNG signature, <= 1 MiB, <= 1024x1024). Any problem
// goes to stderr only; the copied file is what the judge reads either way.
const png = readFileSync(dest);
const MAX_BYTES = 1_048_576;
const MAX_DIM = 1024;
const SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

if (!png.equals(readFileSync(src))) {
  console.error('warning: copied entry.png differs from the source');
}
if (!SIGNATURE.every((byte, i) => png[i] === byte)) {
  console.error('warning: entry.png is not a PNG by its signature');
} else {
  const width = png.readUInt32BE(16);
  const height = png.readUInt32BE(20);
  if (png.length > MAX_BYTES) console.error(`warning: entry.png is ${png.length} bytes (max ${MAX_BYTES})`);
  if (width > MAX_DIM || height > MAX_DIM) console.error(`warning: entry.png is ${width}x${height} (max ${MAX_DIM}x${MAX_DIM})`);
}
