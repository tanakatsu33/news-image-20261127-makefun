// make.fun entry for news-image-20261127 (Node 22, standard library only).
// The front page is pre-drawn by draw.py into entry.png next to this file; running this program copies those exact
// bytes to /output/entry.png (PNG, <= 1 MiB, 1024x1024).
//
// Local test, with MAKEFUN_OUTPUT_DIR standing in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
