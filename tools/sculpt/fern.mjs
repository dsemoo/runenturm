// fern.mjs [id…] : hängt jeder Figur eine zweite, sparsame Dreiecksliste an (gleiche Punkte), für Schatten und Kamera-Abstand im Kampf.
// Nach pack.py und klassen.py laufen lassen. Braucht meshoptimizer (MIT): MESHOPT=<Ordner>/node_modules/meshoptimizer/index.js node tools/sculpt/fern.mjs
import {readFileSync, writeFileSync, readdirSync} from 'fs'; const {MeshoptSimplifier: M} = await import(process.env.MESHOPT); await M.ready;
const D = new URL('../../src/fig/', import.meta.url).pathname, ids = process.argv.slice(2); let A = 0, B = 0;
for (const id of ids.length ? ids : readdirSync(D).filter(f => f.endsWith('.bin')).map(f => f.slice(0, -4))) {
  const b = readFileSync(D + id + '.bin'), n = b.readUInt32LE(0), h = JSON.parse(b.subarray(4, 4 + n)), daten = b.subarray(4 + n), ab = new Uint8Array(daten).buffer; delete h.f;
  const len = h.v * (8 + 4 + 4 + 4 + 4), q = new Uint16Array(ab, 0, h.v * 4), N = new Int8Array(ab, h.v * 12, h.v * 4), I = new Uint32Array(new Uint16Array(ab, len, h.i)), P = new Float32Array(h.v * 3), W = new Float32Array(h.v * 3);
  for (let i = 0; i < h.v; i++) for (let k = 0; k < 3; k++) { P[i * 3 + k] = q[i * 4 + k] / 65535 * (h.hi[k] - h.lo[k]); W[i * 3 + k] = N[i * 4 + k] / 127 }
  const [f, err] = M.simplifyWithAttributes(I, P, 3, W, 3, [.3, .3, .3], null, Math.floor(h.i * .22 / 3) * 3, .03); h.f = f.length; A += h.i; B += h.f;
  let s = JSON.stringify(h); while ((s.length + 4) % 4) s += ' '; const k = Buffer.alloc(4); k.writeUInt32LE(s.length);
  writeFileSync(D + id + '.bin', Buffer.concat([k, Buffer.from(s), Buffer.from(ab, 0, len + h.i * 2), Buffer.from(Uint16Array.from(f).buffer)])); if (ids.length || h.f / h.i > .35) console.log(id, h.i / 3, '->', h.f / 3, err.toFixed(4));
}
console.log('FERN OK', (B / A * 100).toFixed(0) + ' % der Dreiecke');
