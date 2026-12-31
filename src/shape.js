// Karten aus Rechtecken [x0, z0, x1, z1]: L-Form, Ring, Brücke, Hufeisen. Sprungfelder verbinden zwei Punkte.
export const LAYOUTS = [
  {n: 'L', rects: [[-7, -3, 6, 7], [1, -11, 11, 1]], pads: []},
  {n: 'Ring', rects: [[-11, -2, 11, 7], [-11, -12, -5, 1], [5, -12, 11, 1], [-11, -13, 11, -8]], pads: [[0, -.9, 0, -9.3]]},
  {n: 'Brücke', rects: [[-7, -2, 7, 7], [-7, -14, 7, -7], [-5.5, -9, -2, 0]], pads: [[3.5, -.9, 3.5, -8.2]]},
  {n: 'Hufeisen', rects: [[-6, -3, 6, 7], [-13, -10, -3, 1], [3, -10, 13, 1]], pads: [[-4.6, -8, 4.6, -8]]},
];
const cl = (v, a, b) => v < a ? a : v > b ? b : v;
export function shape(rects) {
  const has = (x, z, m = 0) => rects.some(r => x >= r[0] + m && x <= r[2] - m && z >= r[1] + m && z <= r[3] - m);
  const hit = (a, b) => a[0] < b[2] && b[0] < a[2] && a[1] < b[3] && b[1] < a[3];
  const at = (x, z) => rects.map((r, i) => i).filter(i => { const r = rects[i]; return x >= r[0] - .05 && x <= r[2] + .05 && z >= r[1] - .05 && z <= r[3] + .05 });
  return {has,
    // schiebt o auf den nächsten Punkt mit Abstand q zum Rand
    clamp(o, q) { if (has(o.x, o.z, q)) return; let bx = o.x, bz = o.z, bd = 1e9; for (const r of rects) { const x = cl(o.x, r[0] + q, r[2] - q), z = cl(o.z, r[1] + q, r[3] - q), d = (x - o.x) ** 2 + (z - o.z) ** 2; if (d < bd) { bd = d; bx = x; bz = z } } o.x = bx; o.z = bz },
    // Wegpunkt von a nach b; null = geradeaus
    way(a, b) { const from = at(a.x, a.z), to = at(b.x, b.z); if (!from.length || !to.length || from.some(i => to.includes(i))) return null; const prev = new Map(from.map(i => [i, -1])), q = [...from];
      for (let k = 0; k < q.length; k++) { let i = q[k]; if (to.includes(i)) { while (prev.get(prev.get(i)) !== -1) i = prev.get(i); const r = rects[prev.get(i)], s = rects[i]; return [(Math.max(r[0], s[0]) + Math.min(r[2], s[2])) / 2, (Math.max(r[1], s[1]) + Math.min(r[3], s[3])) / 2] }
        rects.forEach((r, j) => { if (!prev.has(j) && hit(rects[i], r)) { prev.set(j, i); q.push(j) } }) }
      return null },
    // Randstücke für die Mauern
    edges() { const out = [], seen = new Set();
      for (const [x0, z0, x1, z1] of rects) for (const [ax, az, bx, bz, nx, nz] of [[x0, z0, x1, z0, 0, -1], [x1, z0, x1, z1, 1, 0], [x1, z1, x0, z1, 0, 1], [x0, z1, x0, z0, -1, 0]]) {
        const len = Math.hypot(bx - ax, bz - az), n = Math.ceil(len / 1.5), L = len / n;
        for (let i = 0; i < n; i++) { const u = (i + .5) / n, mx = ax + (bx - ax) * u, mz = az + (bz - az) * u, key = `${Math.round(mx * 2)},${Math.round(mz * 2)}`;
          if (seen.has(key) || has(mx + nx * .2, mz + nz * .2)) continue; seen.add(key);
          let free = 1; for (let k = 1; k < 16; k++) if (has(mx + nx * k, mz + nz * k)) { free = 0; break }
          out.push({L, nx, nz, mx, mz, low: !free, i: out.length}) } }
      return out } };
}
