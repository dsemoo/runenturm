// Karten: begehbar, zusammenhängend, Start frei, Sprungfelder gültig, Klemmen landet innen. Lauf: node maps_test.mjs
import A from 'assert'; import {existsSync} from 'fs'; import {MAPS, buildMap, stellen} from './src/maps.js';
let slow = 0, bad = 0; const assert = (c, m) => { if (!c) { bad++; console.log('  ✗', m) } }; assert.equal = (a, b, m) => assert(a === b, m); for (const id in MAPS) { const t = performance.now(), m = buildMap(id), ms = performance.now() - t; slow = Math.max(slow, ms); let a = 0; for (const o of m.ok) a += o;
  const s = m.cell(m.start.x, m.start.z), F = m.field(s); let lost = 0; m.ok.forEach((o, k) => { if (o && F[k] > 1e8) lost++ }); assert.equal(lost, 0, `${id}: ${lost} Kästchen unerreichbar`);
  assert(m.inside(m.start.x, m.start.z, 1.1) && m.inside(m.mid.x, m.mid.z, 1.1), id + ': Start zu eng'); assert(a > (id === 'klein' ? 80 : 190), `${id}: zu klein (${a})`);
  if (m.welt) for (const f of ['netz.bin', 'boden.bin', 'weit.bin', 'laub.bin', ...[0, 1, 2].flatMap(z => [`laub_${z}.bin`, `koerper_${z}.webp`, `boden_${z}.webp`, `weit_${z}.webp`])]) assert(existsSync(`src/fig/${id}/${f}`), `${id}: ${f} fehlt`);
  if (m.welt) for (let q = 1; q < 30; q++) { let u = q * 7919; const r = () => (u = u * 16807 % 2147483647) / 2147483647, l = stellen(m, r); assert(l.length > 4 && l.every(p => m.inside(p.x, p.z, .4)), `${id}: nur ${l.length} Fässer`) }
  for (const [x, z, u, v] of m.m.pads) assert(m.inside(x, z, .6) && m.inside(u, v, .6), `${id}: Sprungfeld ${[x, z, u, v]} Rand ${m.dist(x, z).toFixed(2)} ${m.dist(u, v).toFixed(2)}`);
  for (let i = 0; i < 400; i++) { const o = {x: (Math.random() - .5) * 44, z: (Math.random() - .5) * 44}; m.clamp(o, .4); assert(m.inside(o.x, o.z, .1), `${id}: Klemmen ${o.x.toFixed(2)},${o.z.toFixed(2)} ${m.dist(o.x, o.z).toFixed(2)}`) }
  // Gegner findet von überall zum Ziel
  for (let i = 0; i < 40; i++) { const k = [...m.ok.keys()].filter(k => m.ok[k]), p = k[Math.random() * k.length | 0], e = {x: p % 41 - 20, z: (p / 41 | 0) - 20}, z = m.start; let n = 0; while (Math.hypot(e.x - z.x, e.z - z.z) > 1.5 && n++ < 600) { const w = m.way(e, z) || [z.x, z.z], d = Math.hypot(w[0] - e.x, w[1] - e.z) || 1; e.x += (w[0] - e.x) / d * .15; e.z += (w[1] - e.z) / d * .15; m.clamp(e, .45) } assert(n < 600, id + ': Gegner bleibt hängen bei ' + e.x.toFixed(1) + ',' + e.z.toFixed(1)) }
  console.log(id.padEnd(10), String(a).padStart(4), 'm²', ms.toFixed(0) + ' ms', 'Ränder', m.rings.length, 'Punkte', m.E.length) }
assert(slow < 400); A(!bad, bad + ' Fehler'); console.log('KARTEN OK');
