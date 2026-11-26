// Entry for the make.fun news-image-20261125 bounty.
// The program writes one image summing up Wednesday 25 November 2026
// world news to /output/entry.png. The image itself lives beside this
// file as entry.png; make_image.py in this repository regenerates it.

import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const sourceImage = join(here, 'entry.png');
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const targetImage = join(outputDir, 'entry.png');

const pngBytes = readFileSync(sourceImage);
if (pngBytes.length === 0) {
  throw new Error('entry.png is empty');
}
writeFileSync(targetImage, pngBytes);
