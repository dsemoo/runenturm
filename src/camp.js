// Lager im Menü: wächst mit dem Fortschritt. Portal mit einer Rune je bezwungenem Turm, Schmiede nach Ausbau, Marktstand nach Helden
import {Batch, MAT} from './geo.js';
import {Group, Mesh} from 'three';
import {BIOMES} from './data.js';
import {surMesh} from './surprise.js';
const S_ = Math.sin, C_ = Math.cos, M = {m: 1};
export const campLvl = S => ({won: Math.min(15, S.tc), forge: [1, 12, 40].filter(n => Object.values(S.up).reduce((a, b) => a + b, 0) >= n).length, shop: S.own.length > 1 ? 1 : 0});
export function camp({won, forge, shop}) {
  let b = new Batch(); const z = 0, y = 2.75, st = 0x6a6484, s2 = 0x4a4562;
  // Portal: Steinbogen, darin wirbelndes Licht, außen 15 Runensteine
  for (let i = 0; i < 3; i++) b.add('b', i % 2 ? s2 : st, [0, .12 + i * .2, z + .2 - i * .25], [0, 0, 0], [5 - i * .7, .24, 2.2 - i * .4]);
  for (let i = 0; i < 18; i++) { const a = i / 18 * 6.283; b.add('b', i % 2 ? st : s2, [S_(a) * 2.05, y + C_(a) * 2.05, z], [0, 0, -a], [.78, .5, .62 + (i % 3) * .08]) }
  b.add('C', won ? 0x4a2a9a : 0x2a2448, [0, y, z], [1.571, 0, 0], [3.6, .05, 3.6], {g: won ? .3 : .06, gr: 0}); // Wirbel aus vier Armen
  for (let q = 0; q < 6; q++) { const pts = [], tr = [], N = 22; for (let i = 0; i <= N; i++) { const u = i / N, r = .1 + u * 1.68, a = q * 1.047 + u * 3.1, w = .1 + u * .26; for (const k of [0, w]) pts.push([S_(a + k) * r, y + C_(a + k) * r, z + .05 + (q % 2) * .01]); if (i) tr.push([i * 2 - 2, i * 2 - 1, i * 2], [i * 2 - 1, i * 2 + 1, i * 2]) } b.poly(pts, tr, q % 2 ? 0x57e6ff : 0xb08aff, {g: won ? .75 + won * .03 : .08, shade: i => 1.1 - i / 60}) }
  b.add('S', 0xf4eaff, [0, y, z + .06], [0, 0, 0], [.5, .5, .08], {g: won ? 1.6 : .1});
  for (let i = 0; i < 15; i++) { const a = -2.5 + i / 14 * 5, on = i < won; b.add('d', on ? BIOMES[i].torch : 0x37324c, [S_(a) * 2.62, y + C_(a) * 2.62, z + .1], [0, 0, -a], [.26, on ? .56 : .4, .22], on ? {g: 1.5} : {}) }
  const gate = b; b = new Batch();
  // Schmiede: Amboss, dann Esse, dann Kamin mit Blasebalg
  if (forge) { const x = 2.75, q = -2.6; b.add('y', 0x5a3420, [x, .3, q], [0, 0, 0], [.75, .6, .75]).add('b', 0x4a5064, [x, .68, q], [0, .3, 0], [.45, .2, .4], M).add('b', 0x6a7288, [x, .86, q], [0, .3, 0], [1.05, .2, .46], M).add('k', 0x6a7288, [x + .62, .86, q - .18], [0, .3, -1.571], [.34, .5, .2], M).add('b', 0xffa03a, [x - .1, .98, q], [0, .3, 0], [.5, .05, .1], {g: 2.2}).add('c', 0x6b3f22, [x + .1, 1.12, q + .1], [0, .8, 1.2], [.07, .8, .07]).add('b', 0x8a92a8, [x - .28, 1.24, q + .02], [0, .8, 1.2], [.24, .4, .24], M);
    if (forge > 1) { b.add('b', st, [x + .5, .55, q - 1.7], [0, 0, 0], [1.9, 1.1, 1.3]).add('b', s2, [x + .5, 1.2, q - 1.7], [0, 0, 0], [2.05, .22, 1.45]); for (let i = 0; i < 9; i++) b.add('i', i % 2 ? 0xff7a1c : 0x3a2a2a, [x + .5 + (i % 3 - 1) * .4, 1.36, q - 1.7 + (i / 3 | 0) * .3 - .3], [i, i, 0], .32, i % 2 ? {g: 2} : {}) }
    if (forge > 2) { b.add('Y', st, [x + .5, 2.4, q - 1.9], [0, 0, 0], [1.7, 1.3, 1.2]).add('b', s2, [x + .5, 3.7, q - 1.9], [0, 0, 0], [.8, 1.7, .8]).add('b', 0xe0a83a, [x + .5, 1.85, q - 1.25], [0, 0, 0], [1.75, .14, .1], M) } }
  const m = new Mesh(gate.build(), MAT.world); m.castShadow = m.receiveShadow = true; m.scale.setScalar(.72); m.position.set(.35, 0, -5.6);
  const all = new Group(); all.add(m); if (forge) { const f = new Mesh(b.build(), MAT.world); f.castShadow = f.receiveShadow = true; all.add(f) }
  if (shop) { const t = surMesh('shop', -3.1, -5.2); t.rotation.y = .45; t.scale.setScalar(.8); all.add(t) }
  return all }
