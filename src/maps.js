// Karten: Grundrisse aus einfachen Formen (Kreis, Kasten, Bogenbrücke, Blüte) minus Löcher.
// Daraus entstehen Randlinie, Abstand zum Rand, Wege für Gegner und Höhe der Brücken.
const S = Math.sin, C = Math.cos, hyp = Math.hypot, cl = (v, a, b) => v < a ? a : v > b ? b : v;
// c = Kreis [x,z,r] · b = Kasten [x,z,halbe Breite,halbe Tiefe,Drehung,Rundung] · f = Blüte/Stern [x,z,r,Ausschlag,Zacken,Drehung] · g = Bogenbrücke [x1,z1,x2,z2,halbe Breite,Höhe]
const one = q => { const [k, a, b, c, d, e = 0, f = .6] = q;
  if (k === 'c') return (x, z) => hyp(x - a, z - b) - c;
  if (k === 'b') { const s = S(e), t = C(e); return (x, z) => { const u = x - a, v = z - b, p = Math.abs(u * t - v * s) - c + f, w = Math.abs(u * s + v * t) - d + f; return hyp(Math.max(p, 0), Math.max(w, 0)) + Math.min(Math.max(p, w), 0) - f } }
  if (k === 'f') { const n = e, o = q[6] || 0; return (x, z) => (hyp(x - a, z - b) - c * (1 + d * C(Math.atan2(x - a, z - b) * n + o))) * .82 }
  if (k === 'g') { const L = hyp(c - a, d - b), ux = (c - a) / L, uz = (d - b) / L, mx = (a + c) / 2, mz = (b + d) / 2; return (x, z) => { const u = Math.abs((x - mx) * ux + (z - mz) * uz) - L / 2, v = Math.abs((x - mx) * uz - (z - mz) * ux) - e; return hyp(Math.max(u, 0), Math.max(v, 0)) + Math.min(Math.max(u, v), 0) } } };
import DORF1 from './fig/dorf1/plan.json' with {type: 'json'};
import BERG1 from './fig/berg1/plan.json' with {type: 'json'};
import HAFEN1 from './fig/hafen1/plan.json' with {type: 'json'};
const PLAN = {dorf1: DORF1, berg1: BERG1, hafen1: HAFEN1}; // gebackene Welten: Abstand zum Rand und Höhe als Raster (tools/welt/karte.py)
// Jede Karte: n Name, add/cut Formen, pads [x,z,zx,zz,Art] (Art 0 kurz, 1 mittel, 2 weit), mid = Mitte belegt (kein Hindernis dorthin)
export const MAPS = {
  ring: {n: 'Rundgang', add: [['c', 0, 0, 12.5]], cut: [['c', 0, -1.6, 4.3]], pads: [[0, 4.4, 0, -7.6, 1]]},
  bogen: {n: 'Bogenbrücke', add: [['f', 0, 7.4, 6.6, .05, 5, 0], ['f', 0, -9, 6.3, .05, 5, 3.14], ['g', 0, 1.8, 0, -3.6, 2.1, 1.35]], pads: [[-4.4, 4.4, -4.2, -6, 1], [4.2, -6, 4.4, 4.4, 1]]},
  drei: {n: 'Drei Inseln', add: [['c', 0, 6, 6], ['c', -8.6, -5.6, 5.4], ['c', 8.6, -5.6, 5.4], ['g', -2.8, 2.6, -6.2, -1.9, 1.7, .9], ['g', 2.8, 2.6, 6.2, -1.9, 1.7, .9], ['g', -4.6, -6.6, 4.6, -6.6, 1.7, 1.5]], pads: [[-4.6, 7.4, -10.6, -2.4, 1], [10.6, -2.4, 4.6, 7.4, 1]]},
  bluete: {n: 'Blüte', add: [['f', 0, -.5, 10.4, .24, 5, 3.14]], cut: [], pads: []},
  acht: {n: 'Achterbahn', add: [['c', -6.4, 0, 7.2], ['c', 6.4, 0, 7.2]], cut: [['c', -6.6, -.6, 2.5], ['c', 6.6, -.6, 2.5]], pads: [[-10.8, 4.2, 10.8, 4.2, 2], [10.8, -4.6, -10.8, -4.6, 2]]},
  halbmond: {n: 'Halbmond', add: [['c', 0, -1, 12.6]], cut: [['c', 0, -7.4, 7]], pads: [[-8.8, -7.2, 8.8, -7.2, 2]]},
  gassen: {n: 'Gassen', add: [['b', 0, -1, 12.5, 11, 0, .3]], cut: [['b', -6.3, -5.2, 2.7, 2.3, 0, .2], ['b', 6.3, -5.2, 2.7, 2.3, 0, .2], ['b', -6.8, 2.6, 2.2, 1.9, 0, .2], ['b', 6.8, 2.6, 2.2, 1.9, 0, .2]], pads: [], solid: 1},
  kreuz: {n: 'Kreuzweg', add: [['b', 0, -1, 4.2, 12, 0, 1.2], ['b', 0, -1, 13, 4.2, 0, 1.2]], pads: [[-3, 8.6, -10.8, -1, 0], [10.8, -1, 3, 8.6, 0], [-10.8, -3.4, -3, -10.6, 0], [3, -10.6, 10.8, -3.4, 0]]},
  zahnrad: {n: 'Zahnrad', add: [['f', 0, 0, 11.4, .11, 9, 0]], cut: [], pads: []},
  treppe: {n: 'Zickzack', add: [['b', -6, 7, 6.5, 3.4, 0, .5], ['b', 6, 0, 6.5, 3.4, 0, .5], ['b', -6, -7, 6.5, 3.4, 0, .5], ['b', 2, 3.6, 2.6, 4, 0, .5], ['b', 2, -3.6, 2.6, 4, 0, .5]], pads: [[-9.6, 4.8, -9.6, -4.8, 1], [10.4, -2, -1.6, -8.4, 1]]},
  ufer: {n: 'Zwei Ufer', add: [['b', 0, 6.2, 12, 4, 0, 2.4], ['b', 0, -7.6, 12, 4, 0, 2.4], ['g', -7.4, 3.2, -7.4, -4.6, 1.7, 1.5], ['g', 7.4, 3.2, 7.4, -4.6, 1.7, 1.5]], pads: [[0, 3.6, 0, -5, 1], [2.6, -5, 2.6, 3.6, 1]]},
  schnecke: {n: 'Schneckenhaus', add: [['c', 0, 0, 12.4]], cut: [['b', -.6, -5.4, 7.2, .8, .12, .7], ['b', -7.6, 1.2, .8, 5.6, .1, .7], ['b', 3, 2.2, .8, 3.6, -.15, .7]], pads: [[-5.4, -8.2, -4.4, -2.2, 0]]},
  pfote: {n: 'Pfote', add: [['c', 0, 3.4, 8], ['c', -10, -3.6, 3.8], ['c', -4.2, -9.4, 3.8], ['c', 4.2, -9.4, 3.8], ['c', 10, -3.6, 3.8], ['b', -7, -1, 1.7, 3.4, 1.05], ['b', -2.9, -5.4, 1.7, 3.6, .3], ['b', 2.9, -5.4, 1.7, 3.6, -.3], ['b', 7, -1, 1.7, 3.4, -1.05]], pads: [[-10.4, -5, -6, -9.8, 0], [6, -9.8, 10.4, -5, 0]]},
  steg: {n: 'Lange Tafel', add: [['b', 0, 0, 13.5, 6.2, 0, 1]], cut: [['b', 0, -1.6, 6.2, 1.1, 0, .9]], pads: []},
  herz: {n: 'Herz', add: [['c', -4.7, -4.4, 6], ['c', 4.7, -4.4, 6], ['b', 0, .4, 7.6, 7.6, .785, 1]], cut: [['c', 0, -10.6, 1.9]], pads: [[-4.6, -8, 4.6, -8, 1]]},
  stern: {n: 'Stern', add: [['f', 0, 0, 10.2, .3, 6, 0]], cut: [], pads: []},
  sanduhr: {n: 'Sanduhr', add: [['c', 0, 7, 7.2], ['c', 0, -8, 7], ['b', 0, -.4, 2.5, 5, 0, .4]], pads: [[-5.6, 4.4, -5.4, -5, 1], [5.4, -5, 5.6, 4.4, 1]]},
  waben: {n: 'Waben', add: [['f', 0, 5.4, 5.2, .06, 6, 0], ['f', -8.2, .4, 5.1, .06, 6, 0], ['f', 8.2, .4, 5.1, .06, 6, 0], ['f', -4.6, -8.2, 5.1, .06, 6, 0], ['f', 4.6, -8.2, 5.1, .06, 6, 0]], cut: [['c', 0, -2.2, 2]], pads: [[0, 1.6, 0, -6, 0]]},
  hafen: {n: 'Hafen', add: [['b', 0, 5.8, 12.6, 3.8, 0, .6], ['b', -9.6, -3.4, 3, 8, 0, .6], ['b', 0, -3.4, 2.9, 8, 0, .6], ['b', 9.6, -3.4, 3, 8, 0, .6]], pads: [[-8, -9.8, -1.4, -9.8, 0], [1.4, -9.8, 8, -9.8, 0]]},
  turm: {n: 'Turmhof', add: [['f', 0, 0, 12, .05, 8, 0]], cut: [['c', 0, -3.4, 2.7]], pads: [], solid: 1},
  auge: {n: 'Auge', add: [['c', 0, 1.4, 12.6]], cut: [['c', 0, -24.5, 15], ['c', -4.8, -3.4, 1.9], ['c', 4.8, -3.4, 1.9]], pads: []},
  kette: {n: 'Perlenkette', add: [['c', -9.6, 4.6, 4.6], ['c', 0, 6.4, 5], ['c', 9.6, 4.6, 4.6], ['c', 7.8, -5.6, 4.8], ['c', -7.8, -5.6, 4.8], ['b', -5, 5.6, 2.4, 1.9], ['b', 5, 5.6, 2.4, 1.9], ['g', -8.9, .8, -8.4, -1.8, 1.7, .7], ['g', 8.9, .8, 8.4, -1.8, 1.7, .7], ['g', -3.8, -6, 3.8, -6, 1.7, 1.3]], pads: [[0, 2.6, -5, -3.6, 1], [5, -3.6, 0, 2.6, 1]]},
  arena: {n: 'Runde Arena', add: [['c', 0, 0, 12]], pads: []}, okt: {n: 'Achteck', add: [['f', 0, 0, 12, .035, 8, 0]], pads: []}, kelch: {n: 'Kelch', add: [['f', 0, 0, 11.8, .1, 4, .785]], pads: []}, krone: {n: 'Krone', add: [['f', 0, 0, 11.6, .08, 12, 0]], pads: []}, platz: {n: 'Platz', add: [['b', 0, 0, 12.5, 10.5, 0, 3]], pads: []}, dreieck: {n: 'Dreipass', add: [['f', 0, -.6, 11.4, .13, 3, 3.14]], pads: []}, klein: {n: 'Hof', add: [['f', 0, 0, 7, .04, 8, 0]], pads: []},
  dorf1: {n: 'Dorf am Hang', welt: 1, solid: 1, add: [], cut: [], pads: []},
  hafen1: {n: 'Hafenstadt', welt: 1, nass: 1, fog: [0x4f9cc4, 0x7a5a8a, 0x141e4a], solid: 1, add: [], cut: [], pads: []},
  berg1: {n: 'Bergpfad', welt: 1, nass: 1, life: 'frost', fog: [0xa4c4e4, 0x9a78a8, 0x1c2a5c], solid: 1, add: [], cut: [], pads: []},
};
export const BOSSMAPS = ['arena', 'okt', 'kelch', 'krone', 'platz', 'dreieck'];

const area = r => r.reduce((s, p, i) => { const w = r[(i + 1) % r.length]; return s + p[0] * w[1] - w[0] * p[1] }, 0) / 2;
const G = .5, W = 21, N = W * 2 / G + 1; // Raster für den Abstand
function contour(f) {
  // Randlinie: Marching Squares mit Feinschliff
  const q = .4, n = Math.round(W * 2 / q), v = new Float32Array((n + 1) * (n + 1)); for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) v[j * (n + 1) + i] = f(i * q - W, j * q - W);
  const pts = new Map(), seg = new Map(), P = (i, j, h) => { const k = `${i},${j},${h}`; if (!pts.has(k)) { const a = v[j * (n + 1) + i], b = h ? v[j * (n + 1) + i + 1] : v[(j + 1) * (n + 1) + i], t = a / (a - b); pts.set(k, h ? [(i + t) * q - W, j * q - W] : [i * q - W, (j + t) * q - W]) } return k };
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const a = v[j * (n + 1) + i] < 0, b = v[j * (n + 1) + i + 1] < 0, c = v[(j + 1) * (n + 1) + i + 1] < 0, d = v[(j + 1) * (n + 1) + i] < 0, s = a * 8 + b * 4 + c * 2 + d; if (!s || s === 15) continue; const T = () => P(i, j, 1), R = () => P(i + 1, j, 0), B = () => P(i, j + 1, 1), L = () => P(i, j, 0), ln = (p, r) => seg.set(p, r);
    // Reihenfolge: Innen liegt immer rechts der Laufrichtung
    ({1: () => ln(B(), L()), 2: () => ln(R(), B()), 3: () => ln(R(), L()), 4: () => ln(T(), R()), 5: () => { ln(T(), L()); ln(B(), R()) }, 6: () => ln(T(), B()), 7: () => ln(T(), L()), 8: () => ln(L(), T()), 9: () => ln(B(), T()), 10: () => { ln(L(), B()); ln(R(), T()) }, 11: () => ln(R(), T()), 12: () => ln(L(), R()), 13: () => ln(B(), R()), 14: () => ln(L(), B())})[s]() }
  const loops = []; while (seg.size) { const s = seg.keys().next().value, l = []; let k = s; while (seg.has(k)) { l.push(pts.get(k)); const x = seg.get(k); seg.delete(k); k = x } if (l.length > 6) loops.push(l) }
  // gleichmäßig neu abtasten (alle rund .75 m)
  return loops.map(l => { const L = [0]; for (let i = 0; i < l.length; i++) { const a = l[i], b = l[(i + 1) % l.length]; L.push(L[i] + hyp(b[0] - a[0], b[1] - a[1])) } const tot = L[l.length], c = Math.max(8, Math.round(tot / .75)), o = []; let i = 0; for (let k = 0; k < c; k++) { const u = k / c * tot; while (L[i + 1] < u) i++; const a = l[i], b = l[(i + 1) % l.length], t = (u - L[i]) / (L[i + 1] - L[i] || 1); o.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]) } return o });
}
const gitter = s => Float32Array.from(atob(s), c => (c.charCodeAt(0) << 24 >> 24) / 20), lies = (D, x, z) => { const u = cl((x + W) / G, 0, N - 1.001), w = cl((z + W) / G, 0, N - 1.001), i = u | 0, j = w | 0, a = u - i, b = w - j, k = j * N + i; return (D[k] * (1 - a) + D[k + 1] * a) * (1 - b) + (D[k + N] * (1 - a) + D[k + N + 1] * a) * b };
// Plätze für Fässer, Kisten und Krüge: am Rand, auf ebenem Grund, in Grüppchen; auf allen Geräten gleich. Stege sind zu schmal und bleiben frei
export function stellen(A, r) { const o = [], W = 8, eben = (x, z) => { const h = A.height(x, z); return [[.5, 0], [-.5, 0], [0, .5], [0, -.5]].every(([a, b]) => Math.abs(A.height(x + a, z + b) - h) < .04) };
  const ok = (x, z) => A.inside(x, z, .4) && !A.inside(x, z, 1.25) && eben(x, z) && Math.hypot(x - A.start.x, z - A.start.z) > 3.5 && A.m.pads.every(p => Math.hypot(p[0] - x, p[1] - z) > 2) && Array.from({length: W}, (_, i) => i / W * 6.283).some(a => A.inside(x + Math.cos(a) * 1.5, z + Math.sin(a) * 1.5, 1.9));
  for (let i = 0, k = 0; i < 900 && k < 5; i++) { const x = (r() - .5) * 40, z = (r() - .5) * 40; if (!ok(x, z) || o.some(p => Math.hypot(p.x - x, p.z - z) < 4.5)) continue; k++; o.push({x, z, k: r() * 3 | 0});
    for (let j = 0, n = 0; j < 12 && n < 1 + k % 2; j++) { const a = r() * 6.283, u = x + Math.cos(a), v = z + Math.sin(a); if (ok(u, v) && o.every(p => Math.hypot(p.x - u, p.z - v) > .95)) { n++; o.push({x: u, z: v, k: r() * 3 | 0}) } } }
  return o }
export function buildMap(id) {
  const m = MAPS[id], welt = m.welt && PLAN[id], WD = welt && gitter(welt.d), WH = welt && gitter(welt.h), A = m.add.map(one), K = (m.cut || []).map(one), f = welt ? (x, z) => lies(WD, x, z) : (x, z) => { let d = 99; for (const a of A) d = Math.min(d, a(x, z)); for (const k of K) d = Math.max(d, -k(x, z)); return d };
  const f0 = (x, z) => { let d = 99; A.forEach((a, i) => { if (m.add[i][0] !== 'g') d = Math.min(d, a(x, z)) }); for (const k of K) d = Math.max(d, -k(x, z)); return d };
  const rings = contour(f), base = welt ? [] : m.add.some(a => a[0] === 'g') ? contour(f0) : rings; // base: ohne Brücken, dort ist Luft unter dem Bogen
  const E = []; rings.forEach((r, ri) => r.forEach((p, i) => { const b = r[(i + 1) % r.length], dx = b[0] - p[0], dz = b[1] - p[1], L = hyp(dx, dz); let nx = dz / L, nz = -dx / L; const mx = (p[0] + b[0]) / 2, mz = (p[1] + b[1]) / 2; if (f(mx + nx * .2, mz + nz * .2) < f(mx - nx * .2, mz - nz * .2)) { nx = -nx; nz = -nz } E.push({p, q: b, L, nx, nz, mx, mz, ri, i, n: r.length}) }));
  // Abstandsfeld
  const D = WD || new Float32Array(N * N); if (!welt) for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const x = i * G - W, z = j * G - W; let d = 1e9; for (const e of E) { const u = cl(((x - e.p[0]) * (e.q[0] - e.p[0]) + (z - e.p[1]) * (e.q[1] - e.p[1])) / (e.L * e.L), 0, 1), w = (x - e.p[0] - (e.q[0] - e.p[0]) * u) ** 2 + (z - e.p[1] - (e.q[1] - e.p[1]) * u) ** 2; if (w < d) d = w } D[j * N + i] = Math.sqrt(d) * (f(x, z) < 0 ? -1 : 1) }
  const dist = (x, z) => lies(D, x, z);
  const br = m.add.filter(p => p[0] === 'g').map(([, x1, z1, x2, z2, w, h]) => { const L = hyp(x2 - x1, z2 - z1); return {x: (x1 + x2) / 2, z: (z1 + z2) / 2, ux: (x2 - x1) / L, uz: (z2 - z1) / L, L: L / 2 + .9, w: w + .25, h} });
  const height = welt ? (x, z) => lies(WH, x, z) : (x, z) => { let y = 0; for (const b of br) { const u = (x - b.x) * b.ux + (z - b.z) * b.uz, v = Math.abs((x - b.x) * b.uz - (z - b.z) * b.ux); if (Math.abs(u) < b.L && v < b.w + .3) { const t = u / b.L; y = Math.max(y, b.h * (1 - t * t) ** 1.4) } } return y };
  // Wege: Abstand zum Ziel auf 1-m-Kästchen, je Zielkästchen gemerkt
  const Q = 41, ok = new Uint8Array(Q * Q); for (let j = 0; j < Q; j++) for (let i = 0; i < Q; i++) ok[j * Q + i] = dist(i - 20, j - 20) < -.55 ? 1 : 0; const NB = [[1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1], [1, 1, 1.42], [1, -1, 1.42], [-1, 1, 1.42], [-1, -1, 1.42]], flow = new Map();
  const cell = (x, z) => { let i = cl(Math.round(x) + 20, 1, Q - 2), j = cl(Math.round(z) + 20, 1, Q - 2); if (ok[j * Q + i]) return j * Q + i; let b = -1, bd = 9; for (let a = -2; a < 3; a++) for (let c = -2; c < 3; c++) { const k = (j + a) * Q + i + c; if (ok[k]) { const d = hyp(i + c - 20 - x, j + a - 20 - z); if (d < bd) { bd = d; b = k } } } return b };
  const field = t => { let F = flow.get(t); if (F) return F; if (flow.size > 40) flow.clear(); F = new Float32Array(Q * Q).fill(1e9); F[t] = 0; let cur = [t]; while (cur.length) { const nx = []; for (const k of cur) for (const [a, b, c] of NB) { const o = k + a + b * Q; if (ok[o] && (c === 1 || (ok[k + a] && ok[k + b * Q])) && F[o] > F[k] + c + .01) { F[o] = F[k] + c; nx.push(o) } } cur = nx } flow.set(t, F); return F };
  const clear = (a, b) => { const d = hyp(b.x - a.x, b.z - a.z), n = Math.ceil(d / .6); for (let i = 1; i < n; i++) if (dist(a.x + (b.x - a.x) * i / n, a.z + (b.z - a.z) * i / n) > -.4) return false; return true };
  const rx = Math.max(...E.map(e => Math.abs(e.mx))), rz = Math.max(...E.map(e => Math.abs(e.mz)));
  const M = {id, m, welt, WH, rings, base, areas: base.map(area), E, dist, height, br, rx, rz, inside: (x, z, q = 0) => dist(x, z) < -q, ok, cell, field,
    // schiebt o auf den nächsten Punkt mit Abstand q zum Rand
    clamp(o, q) { if (dist(o.x, o.z) <= -q) return; o.x = cl(o.x, -20, 20); o.z = cl(o.z, -20, 20); for (let k = 0; k < 4; k++) { const d = dist(o.x, o.z) + q; if (d <= .001) return; let gx = dist(o.x + .3, o.z) - dist(o.x - .3, o.z), gz = dist(o.x, o.z + .3) - dist(o.x, o.z - .3); const l = hyp(gx, gz); if (l < 1e-4) { gx = o.x; gz = o.z } const s = d / (l < 1e-4 ? hyp(gx, gz) || 1 : l); o.x -= gx * s; o.z -= gz * s } if (dist(o.x, o.z) > -q + .15) { let b = 1e9, bk = 0; for (let k = 0; k < Q * Q; k++) if (ok[k]) { const d = (k % Q - 20 - o.x) ** 2 + ((k / Q | 0) - 20 - o.z) ** 2; if (d < b) { b = d; bk = k } } o.x = bk % Q - 20; o.z = (bk / Q | 0) - 20 } },
    way(a, b) { if (clear(a, b)) return null; const t = cell(b.x, b.z); let k = cell(a.x, a.z); if (t < 0 || k < 0) return null; const F = field(t); if (F[k] > 1e8) return null; for (let s = 0; s < 2; s++) { let b0 = k; for (const [x, z, c] of NB) { const o = k + x + z * Q; if (F[o] < F[b0] && (c === 1 || (ok[k + x] && ok[k + z * Q]))) b0 = o } k = b0 } return [k % Q - 20, (k / Q | 0) - 20] }};
  M.start = welt ? {x: welt.start[0], z: welt.start[1]} : {x: 0, z: 4.2}; M.clamp(M.start, 1.5); M.mid = welt ? {x: welt.mid[0], z: welt.mid[1]} : {x: 0, z: 0}; M.clamp(M.mid, 1.5); return M;
}
