// Jeder Bossangriff muss auszuweichen sein. Rechnet auf einem Raster durch, wohin der langsamste Held laufen kann,
// mit höchstens einer Rolle je Angriff. Schockwellen: mindestens 2,1 s Abstand (so lange lädt die Rolle). Lauf: node dodge_test.mjs
// shortcut: Zielpunkt bleibt der Startplatz, Pfützen und Hindernisse zählen nicht; erweitern, wenn dort jemand Unfaires meldet
import assert from 'assert'; import {execSync} from 'child_process'; import {readFileSync} from 'fs';
for (const f of ['bosses', 'data']) execSync(`npx esbuild src/${f}.js --bundle --format=esm --outfile=.build/${f}_t.mjs --log-level=error`);
const {bossKits} = await import('./.build/bosses_t.mjs'), {FOES, HEROES} = await import('./.build/data_t.mjs');
const V = Math.min(...HEROES.map(h => h.spd)) * .95, RAD = 12, G = .35, DT = .1, PI2 = Math.PI * 2, hyp = Math.hypot, angD = (a, b) => { let d = (b - a) % PI2; if (d > Math.PI) d -= PI2; if (d < -Math.PI) d += PI2; return d };
let seed = 1; const R = () => (seed = seed * 16807 % 2147483647) / 2147483647, cl = (v, a, b) => Math.max(a, Math.min(b, v));
let T = 0, Z = [], Q = [], boss; const clamp = (o, r) => { const l = hyp(o.x, o.z), m = RAD - r; if (l > m) { o.x *= m / l; o.z *= m / l } };
const g = {arena: {clamp, inside: (x, z, r = 0) => hyp(x, z) < RAD - r, spot: () => { const a = R() * PI2, r = Math.sqrt(R()) * 10; return [Math.sin(a) * r, Math.cos(a) * r] }}, foes: []};
const emit = (k, x, z, a, t, c, d, dmg, fx) => Z.push({k, x, z, a, c, d, fx, s: T, t: T + t}), aim = (b, p) => Math.atan2(p.x - b.x, p.z - b.z);
const leap = (b, P, q, r) => q.at(.55, () => { const p = P(), o = {x: p.x, z: p.z}; clamp(o, b.r); emit(1, o.x, o.z, r, .95); q.at(.35, () => { b.x = o.x; b.z = o.z }) });
const hits = (q, X, Y) => { const dx = X - q.x, dz = Y - q.z, l = hyp(dx, dz); if (q.k === 1) return l < q.a + .25; if (q.k === 2) return l < q.a + .25 && Math.abs(angD(q.c, Math.atan2(dx, dz))) < q.d + .1; if (q.k === 3) { const u = dx * Math.sin(q.c) + dz * Math.cos(q.c), v = Math.abs(dx * Math.cos(q.c) - dz * Math.sin(q.c)); return u > -.3 && u < q.a + .2 && v < q.d + .2 } if (q.k === 9) return l < q.a && l > q.d - .1; return false };
const cells = []; for (let x = -RAD; x <= RAD; x += G) for (let z = -RAD; z <= RAD; z += G) if (hyp(x, z) < RAD - .4) cells.push([x, z]);
const key = new Map(cells.map((c, i) => [Math.round((c[0] + RAD) / G) + ',' + Math.round((c[1] + RAD) / G), i])), near = r => cells.map(c => { const n = Math.ceil(r / G), i = Math.round((c[0] + RAD) / G), j = Math.round((c[1] + RAD) / G), o = []; for (let a = -n; a <= n; a++) for (let b = -n; b <= n; b++) if (hyp(a, b) * G <= r + 1e-6) { const k = key.get((i + a) + ',' + (j + b)); if (k !== undefined) o.push(k) } return o });
// nur die Zellen rund um die Flugstrecke ansehen, sonst dauert es Minuten
const path = (b, t) => { const m = .6 + (t + DT / 2 - b.t) * b.v, w = b.r + b.v * DT, X = b.x + b.sx * m, Y = b.z + b.sz * m, o = []; if (hyp(X, Y) > RAD + w) return o; const lo = v => Math.floor((v - w + RAD) / G), hi = v => Math.ceil((v + w + RAD) / G); for (let i = lo(X); i <= hi(X); i++) for (let j = lo(Y); j <= hi(Y); j++) { const c = key.get(i + ',' + j); if (c !== undefined && shot(b, t, ...cells[c])) o.push(c) } return o };
const ST = Math.max(1, Math.round(G / (V * DT))), STEP = near(V * DT * ST), ROLL = near(3);   // je ST Zeitschritte eine Rasterzelle
// die 5 ältesten Bosse und die Geschosstempo stehen direkt in game.js
const src = readFileSync('src/game.js', 'utf8'), cut = (n, z) => { const i = src.indexOf(`const ${n} = `); assert(i > 0, n + ' nicht gefunden'); return src.slice(i + n.length + 9, src.indexOf(z, i)) }, E = {g, emit, aim, sum() {}, leap, cl, R};
const OLD = new Function(...Object.keys(E), 'return ' + cut('BOSS', ';\nconst aim'))(...Object.values(E)), SHOT = new Function('return ' + cut('SHOT', ';\n'))();
const shots = z => { const n = Math.round(z.a), o = SHOT[z.fx] || SHOT[1]; return Array.from({length: n}, (_, i) => { const A = z.d > 6 ? z.c + i / n * PI2 : z.c + (n > 1 ? (i / (n - 1) - .5) * z.d : 0); return {x: z.x, z: z.z, sx: Math.sin(A), sz: Math.cos(A), v: o.s, r: o.r + .34, t: z.t} }) };
// trifft die Kugel im Zeitschritt t bis t+DT? (kürzester Abstand zur geflogenen Strecke)
const shot = (b, t, X, Y) => { const a = .6 + Math.max(0, t - b.t) * b.v, e = .6 + (t + DT - b.t) * b.v, u = cl((X - b.x) * b.sx + (Y - b.z) * b.sz, a, e); return hyp(X - b.x - b.sx * u, Y - b.z - b.sz * u) < b.r };
const grow = (S, N) => { const o = new Uint8Array(S.length); for (let c = 0; c < S.length; c++) if (S[c]) for (const k of N[c]) o[k] = 1; return o };
const K = {...OLD, ...bossKits(E)}, bad = {}, roll = {}; let runs = 0;
for (const [id, list] of Object.entries(K)) for (const [fi, f] of list.entries()) for (const rage of [0, 1]) for (let n = 0; n < 6; n++) {
  if (f.k === 'call') continue; const d = FOES.find(q => q.id === id), a0 = R() * PI2, D0 = [2.5, 5, 8][n % 3], P0 = {x: Math.sin(a0) * D0, z: Math.cos(a0) * D0, vx: 0, vz: 0}; T = 0; Z = []; Q = []; boss = {x: 0, z: 0, r: d.r, dmg: d.dmg, rage, sw() {}, kx: 0, kz: 0, rot: a0};
  const q = (t, fn) => Q.push({t: T + Math.max(.001, t), fn}); q.at = q; const dur = f(boss, () => P0, a0, q);
  while (Q.length) { Q.sort((a, b) => a.t - b.t); const e = Q.shift(); T = e.t; e.fn() }
  runs++; const w = Z.filter(z => z.k === 4).map(z => z.t).sort((a, b) => a - b), name = `${id}/${f.k || fi}${rage ? ' wütend' : ''}`; for (let i = 1; i < w.length; i++) if (w[i] - w[i - 1] < 2.1) bad[name + ' Wellen'] = (w[i] - w[i - 1]).toFixed(2);
  let s = cells.findIndex(c => hyp(c[0] - P0.x, c[1] - P0.z) < G), A = new Uint8Array(cells.length), B = new Uint8Array(cells.length), pend = []; A[s] = 1; const zs = Z.filter(z => [1, 2, 3, 9].includes(z.k)), bs = Z.filter(z => z.k === 5).flatMap(shots), all = [...zs, ...Z.filter(z => z.k === 5)], end = Math.max(dur, ...zs.map(z => z.t), ...bs.map(b => b.t + 2.5)) + .2, react = (all.length ? Math.min(...all.map(z => z.k === 5 ? 0 : z.s)) : 0) + .25; /* Kugeln haben keine Bodenmarkierung, dort warnt das Ausholen bei 0 s */
  for (let t = 0, i = 0; t < end; t += DT, i++) { if (t > react && i % ST === 0) { if (i % (3 * ST) === 0) pend.push({t: t + .3, o: grow(A, ROLL)}); A = grow(A, STEP); B = grow(B, STEP) }
    pend = pend.filter(p => p.t > t || (p.o.forEach((v, c) => { if (v) B[c] = 1 }), false));
    for (const z of zs) if (z.t > t && z.t <= t + DT) for (let c = 0; c < cells.length; c++) if ((A[c] || B[c]) && hits(z, cells[c][0], cells[c][1])) A[c] = B[c] = 0;
    for (const b of bs) if (b.t <= t + DT && t - b.t < 3.4) for (const c of path(b, t)) A[c] = B[c] = 0
    if (!A.includes(1) && !B.includes(1) && !pend.length) { bad[name] = (bad[name] || 0) + 1; break } }
  if (!A.includes(1)) roll[name] = (roll[name] || 0) + 1 }
console.log('nur mit Rolle:', JSON.stringify(roll)); console.log('unfair:', JSON.stringify(bad)); assert.deepEqual(bad, {}); console.log('AUSWEICHEN OK', runs);
