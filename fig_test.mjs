// Modellierte Figuren: Dateien vorhanden, Netz heil, Knochen passen zum Skelett im Spiel
import {readFileSync, existsSync} from 'fs'; import assert from 'assert'; import {buildSync} from 'esbuild';
buildSync({stdin: {contents: "export {FIG, parse, idle, MAX} from './src/sculpt.js'; export {rig} from './src/models.js'; export {HEROES} from './src/data.js'", resolveDir: '.'}, bundle: true, format: 'esm', outfile: '.build/fig.mjs', logLevel: 'error'});
const {FIG, parse, idle, MAX, rig, HEROES} = await import('./.build/fig.mjs'); let kb = 0; const TON = new Set(['ram', 'phoenix', 'griffin', 'stamper', 'spiderbot', 'clock', 'boar', 'saw', 'treant', 'sockbeast', 'pin', 'bear', 'croc', 'ape', 'cerberus', 'puffer', 'manta', 'kraken', 'cupcake', 'ginger', 'queen', 'bull', 'wyrm', 'golem', 'brokk', 'zara', 'shield', 'knight', 'mage', 'archer', 'gnome', 'nia', 'tilda', 'rurik', 'oskar', 'yuki', 'freya', 'grimm', 'kaz', 'bjorn', 'king', 'widow', 'ooze', 'yeti', 'frost', 'chimera', 'weaver']); // in tools/sculpt/form neu geformt: Dornen und Platten dürfen weiter ausladen als die gebaute Fassung
const NEU = new Set(['saw min.z']); // bewusst größer als die gebaute Fassung: Biberschwanz
for (const h of HEROES) { assert(FIG.has(h.rig), h.rig + ' ist nicht modelliert'); for (const k of ['', 1, 2]) assert(existsSync(`src/fig/${h.rig}_p${k}.webp`), h.rig + ' Porträt'); for (const k of ['', 1, 2]) assert(existsSync(`src/fig/${h.rig}_a${k}.webp`), h.rig + ' Action-Bild'); const sk = ['1c', '1o', '2c', '2o'].filter(k => existsSync(`src/fig/${h.rig}_${k}.webp`)); assert(sk.length === 4, h.rig + ' Skins unvollständig: ' + sk) }
for (const id of FIG) {
  const b = readFileSync(`src/fig/${id}.bin`), g = parse(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)), r = rig(id), n = g.attributes.position.count, box = o => { o.computeBoundingBox(); return o.boundingBox }; kb += b.length / 1024;
  for (const k of 'cno') { assert(existsSync(`src/fig/${id}_${k}.webp`), id + '_' + k); kb += readFileSync(`src/fig/${id}_${k}.webp`).length / 1024 }
  assert(n < 25000, `${id}: ${n} Punkte`); assert(Math.max(...g.index.array) < n, id + ' Index'); assert(g.index.count > 900, id + ' fast leer');
  const S = g.attributes.skinIndex.array, W = g.attributes.skinWeight.array; for (let i = 0; i < S.length; i++) if (W[i]) assert(S[i] < r.bones.length, id + ' Knochen ' + S[i]);
  const K = new Set(g.attributes.stoff.array); assert(Math.max(...K) < 13, id + ' Materialklasse'); if (TON.has(id)) assert(K.size > 3, id + ': Materialklassen fehlen, tools/sculpt/klassen.py laufen lassen');
  const A = box(g), B = box(r.geo); for (const v of ['min', 'max']) for (const a of 'xyz') if (!NEU.has(`${id} ${v}.${a}`)) assert(Math.abs(A[v][a] - B[v][a]) < (TON.has(id) ? .6 : .16), `${id} ${v}.${a}: ${A[v][a].toFixed(2)} statt ${B[v][a].toFixed(2)}, neu backen`);
}
const l = Array.from({length: MAX + 2}, (_, i) => ({i, seen: i * 1e4})); assert.deepEqual(idle(l, 6e4).map(r => r.i), [0, 1, 2]); assert.equal(idle(l.slice(0, MAX - 1), 1e9).length, 0); assert.equal(idle(l.map(r => ({seen: 9e9})), 9e9).length, 0);
console.log('FIGUREN OK', FIG.size, 'Figuren', kb / FIG.size | 0, 'KB im Schnitt');
