// Elementformen: Feuer, Eis, Gift und normales Licht werden an der Farbe erkannt
import assert from 'assert'; import {buildSync} from 'esbuild'; import {Color, LinearSRGBColorSpace} from 'three';
buildSync({entryPoints: ['src/fx.js'], bundle: true, format: 'esm', outfile: '.build/fx.mjs', logLevel: 'error'}); const {elem} = await import('./.build/fx.mjs'), k = h => elem(new Color().setHex(h, LinearSRGBColorSpace));
for (const [art, l] of [[1, [0xff6a1c, 0xff7a1c, 0xff8a2a, 0xffa030]], [2, [0xc8f4ff, 0xa8ecff, 0x9fe8ff, 0xbfe4ff]], [3, [0x8aff4a, 0x9aff6a, 0x6fe04a]], [0, [0xffffff, 0xffd27a, 0x6aff8a, 0xb06aff, 0x4fe0ff, 0xff4030, 0xffb43a]]]) for (const h of l) assert.equal(k(h), art, h.toString(16));
console.log('EFFEKTE OK');
