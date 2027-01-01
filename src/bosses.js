// Angriffsmuster der Bosse. Jeder Baustein liefert (Boss, Ziel, Winkel, Zeitplan) => Dauer in Sekunden.
// n/nr = Anzahl normal / wütend, fx = Farb- und Trefferstil (SK in game.js)
export function bossKits({g, emit, aim, sum, leap, cl, R}) {
  const S = Math.sin, C = Math.cos, P2 = Math.PI * 2, N = (b, n, r) => b.rage ? r : n, safe = (b, x, z) => { const o = {x, z}; g.arena.clamp(o, b.r); return o };
  const A = {
    // Hiebfolge mit Schritt nach vorn
    combo: (n, nr, reach, half, fx, step = 9) => (b, P, an, q) => { const k = N(b, n, nr); for (let i = 0; i < k; i++) q(i * .75, () => { const a = aim(b, P()); b.rot = a; b.sw(1.05); emit(2, b.x, b.z, reach, .8, a, half, b.dmg, fx); q.at(.7, () => { b.kx = S(a) * step; b.kz = C(a) * step }) }); return k * .75 + 1.1 },
    // Risse zum Spieler, aufgefächert
    lines: (n, nr, cnt, spread, w, fx) => (b, P, an, q) => { b.sw(1.2); const k = N(b, n, nr); for (let i = 0; i < k; i++) q(i * .6, () => { const a = aim(b, P()); b.rot = a; for (let j = 0; j < cnt; j++) emit(3, b.x, b.z, 14, 1, a + (cnt > 1 ? (j / (cnt - 1) - .5) * spread : 0), w, b.dmg, fx) }); return k * .6 + 1.6 },
    // Stern in alle Richtungen, jedes Mal versetzt
    star: (n, nr, cnt, fx) => (b, P, an, q) => { b.sw(1.3); const k = N(b, n, nr); for (let i = 0; i < k; i++) q(i * .85, () => { for (let j = 0; j < cnt; j++) emit(3, b.x, b.z, 13, 1, an + j / cnt * P2 + i * Math.PI / cnt, .55, b.dmg, fx) }); return k * .85 + 1.4 },
    ring: (n, nr, cnt, fx) => (b, P, an, q) => { b.sw(1.4); const k = N(b, n, nr); for (let i = 0; i < k; i++) q(.5 + i * .55, () => emit(5, b.x, b.z, cnt, .3, i * Math.PI / cnt, 6.28, b.dmg * .7, fx)); return k * .55 + 1.6 },
    aimed: (n, nr, cnt, spread, fx) => (b, P, an, q) => { b.sw(1); const k = N(b, n, nr); for (let i = 0; i < k; i++) q(i * .42, () => { const a = aim(b, P()); b.rot = a; emit(5, b.x, b.z, cnt, .45, a, spread, b.dmg * .75, fx) }); return k * .42 + 1.2 },
    rain: (n, nr, r, fx, pool) => (b, P, an, q) => { b.sw(1.6); const k = N(b, n, nr); for (let i = 0; i < k; i++) q(.2 + i * .17, () => { const p = P(), [x, z] = i % 3 ? g.arena.spot(1) : [p.x, p.z]; emit(1, x, z, r, 1.05, 0, 0, b.dmg * .9, fx); if (pool && i % 4 === 0) emit(6, x, z, r * .9, 1.1, 0, 5, b.dmg * .4, fx) }); return k * .17 + 1.6 },
    slam: (r, w, wr, fx) => (b, P, an, q) => { b.sw(1.35); const x = b.x + S(an) * b.r * 1.7, z = b.z + C(an) * b.r * 1.7; emit(1, x, z, r, .95, 0, 0, b.dmg * 1.2, fx); const k = Math.min(3, N(b, w, wr)); for (let i = 0; i < k; i++) emit(4, x, z, 14, 1 + i * 2.2, 0, 6.5, b.dmg * .8, fx); return .7 + k * 2.2 },
    charge: (n, nr, fx, wave) => (b, P, an, q) => { const k = N(b, n, nr); for (let i = 0; i < k; i++) q(i * 1.05, () => { const a = aim(b, P()); b.rot = a; b.sw(1); emit(3, b.x, b.z, 9, .75, a, 1.35, b.dmg, fx); q.at(.72, () => { b.kx = S(a) * 58; b.kz = C(a) * 58; if (wave && i === k - 1) q.at(.35, () => emit(4, b.x, b.z, 11, .1, 0, 6.5, b.dmg * .7, fx)) }) }); return k * 1.05 + 1.2 },
    jump: (n, nr, r, fx, after) => (b, P, an, q) => { const k = N(b, n, nr), gap = after === 'wave' ? 2.2 : 1.7; for (let i = 0; i < k; i++) q(i * gap, () => { leap(b, P, q, r, fx); if (after) q.at(1.55, () => after === 'pool' ? emit(6, b.x, b.z, r * .8, .1, 0, 5, b.dmg * .4, fx) : after === 'wave' ? emit(4, b.x, b.z, 11, .1, 0, 6.5, b.dmg * .7, fx) : emit(5, b.x, b.z, 10, .1, 0, 6.28, b.dmg * .7, fx)) }); return k * gap + 1 },
    pools: (n, nr, r, fx) => (b, P, an, q) => { b.sw(1); const p = P(); emit(6, p.x, p.z, r, .95, 0, 6, b.dmg * .4, fx); for (let i = 0; i < N(b, n, nr); i++) { const [x, z] = g.arena.spot(2); emit(6, x, z, r * .9, 1.1, 0, 6, b.dmg * .4, fx) } return 2.1 },
    call: (...ids) => (b, P, an, q) => { b.sw(1.3); ids.forEach((id, i) => q(.35 + i * .12, () => sum(id, b.x + S(i / ids.length * P2) * 3, b.z + C(i / ids.length * P2) * 3))); return 2.2 },
    // Rundumschlag: Kegel für Kegel im Kreis
    sweep: (n, nr, reach, half, fx) => (b, P, an, q) => { b.sw(2.2); const k = N(b, n, nr), s = R() < .5 ? 1 : -1; for (let i = 0; i < k; i++) emit(2, b.x, b.z, reach, .9 + i * .25, an + s * (i - 1) * half * 1.7, half, b.dmg, fx); q(.8, () => b.spinA = 6.28); return k * .25 + 1.7 },
    // drehende Strahlen
    beams: (cnt, cr, k, kr, fx, turn = .2) => (b, P, an, q) => { b.sw(2); const s = R() < .5 ? 1 : -1, c = N(b, cnt, cr), m = N(b, k, kr), o = an + Math.PI / c; for (let i = 0; i < m; i++) q(i * .33, () => { for (let j = 0; j < c; j++) emit(3, b.x, b.z, 14, .8, o + j / c * P2 + s * i * turn, .5, b.dmg, fx) }); return m * .33 + 1.4 },
    checker: fx => (b, P, an, q) => { b.sw(1.2); const o = R() < .5 ? 0 : 1; for (const f of b.rage ? [0, 1, 0] : [0, 1]) { const i = q.c = (q.c || 0) + 1; q((i - 1) % 3 * .95, () => { for (let x = -3; x <= 3; x++) for (let z = -3; z <= 3; z++) if ((x + z + 10 + o + f) % 2 === 0 && g.arena.inside(x * 4, z * 4, -1)) emit(1, x * 4, z * 4, 2.35, 1.15, 0, 0, b.dmg, fx) }) } q.c = 0; return b.rage ? 4.4 : 3.5 },
    spiral: (k, kr, fx) => (b, P, an, q) => { b.sw(1.5); const m = N(b, k, kr); for (let i = 0; i < m; i++) q(.75 + i * .12, () => emit(5, b.x, b.z, b.rage ? 3 : 2, .1, i * .37, 6.28, b.dmg * .7, fx)); return m * .12 + 2.05 },
    // Bahnen quer durch die ganze Arena, par = Abstand paralleler Bahnen
    cross: (n, nr, fx, par = 0) => (b, P, an, q) => { b.sw(1.4); const k = N(b, n, nr); for (let i = 0; i < k; i++) q(i * .7, () => { const p = P(), a = (i % 2) * Math.PI / 2 + (par ? 0 : R() * .8); for (const o of par ? [-2, -1, 0, 1, 2] : [0]) { const ox = C(a) * o * par, oz = -S(a) * o * par; emit(3, cl(p.x + ox - S(a) * 14, -19, 19), cl(p.z + oz - C(a) * 14, -19, 19), 30, 1.1, a, par ? .75 : .9, b.dmg, fx) } }); return k * .7 + 1.6 },
    // Käfig: Kreis um den Spieler mit einer Lücke, dann schlägt es in der Mitte ein
    cage: (fx, r = 1.35) => (b, P, an, q) => { b.sw(1.5); for (let k = 0; k < N(b, 1, 2); k++) q(k * 1.5, () => { const p = P(), c = {x: p.x, z: p.z}, gap = R() * 9 | 0; for (let i = 0; i < 9; i++) if (i !== gap && i !== (gap + 1) % 9) emit(1, c.x + S(i / 9 * P2) * 3.5, c.z + C(i / 9 * P2) * 3.5, r, .8, 0, 0, b.dmg * .7, fx); emit(1, c.x, c.z, 2.9, 1.45, 0, 0, b.dmg * 1.1, fx) }); return N(b, 2.4, 3.9) },
    // Einschläge wandern Reihe für Reihe auf den Spieler zu
    march: (n, nr, fx, r = 1.6) => (b, P, an, q) => { b.sw(1.4); const w = N(b, n, nr); for (let k = 0; k < w; k++) { const a = an + (k - (w - 1) / 2) * .7; for (let i = 0; i < 6; i++) emit(1, cl(b.x + S(a) * (2.4 + i * 2.2), -19, 19), cl(b.z + C(a) * (2.4 + i * 2.2), -19, 19), r, .75 + i * .16, 0, 0, b.dmg * .9, fx) } return 2.6 },
    // Reifen: innen sicher, danach genau umgekehrt
    donut: (n, nr, inner, fx) => (b, P, an, q) => { const k = N(b, n, nr); for (let i = 0; i < k; i++) q(i * 1.25, () => { b.sw(1.2); if (i % 2) emit(1, b.x, b.z, inner + .5, 1.15, 0, 0, b.dmg * 1.1, fx); else emit(9, b.x, b.z, 11, 1.25, 0, inner, b.dmg, fx) }); return k * 1.25 + 1 },
    // Sog (s > 0) oder Druck (s < 0), dann folgt ein weiterer Angriff
    pull: (t, s, fx, then) => (b, P, an, q) => { b.sw(t + .6); emit(10, b.x, b.z, 15, t, 0, s, 0, fx); if (s > 0) emit(1, b.x, b.z, 3.4, t + .35, 0, 0, b.dmg * 1.3, fx); return then ? then(b, P, an, q) + .4 : t + 1.4 },
    dive: (n, nr, fx) => (b, P, an, q) => { b.air = 1; const k = N(b, n, nr); for (let i = 0; i < k; i++) q(.5 + i * .72, () => { const p = P(), a = R() * P2; emit(3, cl(p.x - S(a) * 9, -19, 19), cl(p.z - C(a) * 9, -19, 19), 18, 1, a, 1.35, b.dmg * 1.1, fx); q.at(.95, () => { b.x = cl(p.x - S(a) * 9, -11, 11); b.z = cl(p.z - C(a) * 9, -10, 10); b.rot = a; b.kx = S(a) * 70; b.kz = C(a) * 70 }) }); const T = .5 + k * .72 + .45; q(T, () => { const p = P(), o = safe(b, p.x, p.z); b.x = o.x; b.z = o.z; emit(1, b.x, b.z, 3.3, .8, 0, 0, b.dmg * 1.2, fx); q.at(.6, () => b.air = 0) }); return T + 2 },
    tail: (reach, fx) => (b, P, an, q) => { b.sw(1.1); emit(2, b.x, b.z, reach, .8, an + Math.PI, 1.3, b.dmg, fx); if (b.rage) emit(2, b.x, b.z, reach, 1.3, an, 1.3, b.dmg, fx); emit(4, b.x, b.z, 12, 1, 0, 7, b.dmg * .7, fx); q(.5, () => b.spinA = 6.28); return 2.5 },
    // Uhrzeiger: ein langer schneller und ein kurzer langsamer
    hands: fx => (b, P, an, q) => { b.sw(2); for (let i = 0; i < N(b, 12, 18); i++) q(i * .3, () => { emit(3, b.x, b.z, 15, .8, an + 1 + i * .5236, .5, b.dmg, fx); if (i % 3 === 0) emit(3, b.x, b.z, 7, .95, an + Math.PI - i * .175, .8, b.dmg, fx) }); return N(b, 12, 18) * .3 + 1.3 },
    // zwölf Schläge: Kreise rundherum, einer bleibt frei
    twelve: fx => (b, P, an, q) => { b.sw(2); const f = R() * 12 | 0; for (let r = 0; r < N(b, 1, 2); r++) for (let i = 0; i < 12; i++) if (i !== f) emit(1, b.x + S(i * .5236) * (4 + r * 3.6), b.z + C(i * .5236) * (4 + r * 3.6), 1.75, .7 + i * .11, 0, 0, b.dmg * .9, fx); return 3.2 },
    // drei Köpfe beißen nacheinander
    heads: (reach, half, fx) => (b, P, an, q) => { for (let k = 0; k < N(b, 1, 2); k++) q(k * 1.5, () => { const a = aim(b, P()), o = R() < .5 ? 1 : -1; b.rot = a; b.sw(1.5); [0, o, -o].forEach((s, i) => emit(2, b.x, b.z, reach, .8 + i * .3, a + s * half * 1.8, half, b.dmg, fx)) }); return N(b, 2.6, 4) },
    blink: (n, nr, reach, fx) => (b, P, an, q) => { const k = N(b, n, nr); for (let i = 0; i < k; i++) q(i * 1.15, () => { emit(7, b.x, b.z, 2, .1, 0, 0, 0, 0); const p = P(), a = R() * P2, o = safe(b, p.x + S(a) * 3.4, p.z + C(a) * 3.4); b.x = o.x; b.z = o.z; b.born = .1; emit(7, b.x, b.z, 2, .1, 0, 0, 0, 0); b.rot = aim(b, p); b.sw(1); emit(2, b.x, b.z, reach, .85, b.rot, 1.1, b.dmg, fx) }); return k * 1.15 + .9 },
    // Wurf auf den Laufweg
    lob: (n, nr, r, fx) => (b, P, an, q) => { const k = N(b, n, nr); for (let i = 0; i < k; i++) q(i * .6, () => { const p = P(); b.rot = aim(b, p); b.sw(.9); emit(1, cl(p.x + (p.vx || 0) * .6, -19, 19), cl(p.z + (p.vz || 0) * .6, -19, 19), r, 1, 0, 0, b.dmg, fx) }); return k * .6 + 1.2 },
    // Rollen lädt 2,1 s: Schockwellen kommen höchstens alle 2,2 s, sonst wären sie nicht auszuweichen
    pulse: (n, nr, fx) => (b, P, an, q) => { b.sw(1.4); const k = Math.min(3, N(b, n, nr)); for (let i = 0; i < k; i++) emit(4, b.x, b.z, 14, .8 + i * 2.2, 0, 6.5, b.dmg * .8, fx); return k * 2.2 },
  };
  for (const k in A) { const f = A[k]; A[k] = (...a) => Object.assign(f(...a), {k}) } // Name des Musters fürs Bestiarium
  return {
    ooze: [A.jump(2, 3, 2.7, 10, 'pool'), A.pools(3, 5, 1.9, 10), A.pull(1.7, 4.5, 10), A.ring(2, 4, 10, 10), A.march(1, 3, 10)],
    widow: [A.donut(1, 3, 3.6, 2), A.blink(2, 3, 4.6, 12), A.spiral(14, 22, 2), A.cross(3, 5, 12), A.call('bones', 'cult', 'bones')],
    yeti: [A.lob(3, 5, 2.1, 2), A.slam(3, 1, 3, 2), A.charge(1, 3, 2, 1), A.sweep(4, 6, 6.5, .5, 2), A.donut(1, 2, 3.8, 2)],
    chimera: [A.heads(6.5, .55, 4), A.pools(3, 5, 1.9, 10), A.charge(2, 3, 4), A.tail(5, 10), A.aimed(3, 5, 5, 1.1, 4)],
    mammoth: [A.charge(2, 4, 2, 1), A.slam(3.4, 1, 3, 2), A.lob(3, 5, 2.1, 2), A.sweep(4, 6, 6.8, .55, 2), A.march(2, 4, 2)],
    plant: [A.combo(2, 3, 5.4, .8, 10, 4), A.pull(1.7, 4.5, 10), A.aimed(2, 4, 5, 1, 10), A.cage(10), A.pools(3, 5, 1.9, 10)],
    tortoise: [A.rain(8, 13, 1.7, 4), A.pools(3, 5, 1.9, 4), A.jump(2, 3, 3, 4, 'wave'), A.ring(2, 3, 12, 4), A.charge(1, 3, 4)],
    djinn: [A.pull(1.7, -4.5, 15), A.star(2, 3, 8, 5), A.blink(2, 3, 4.4, 15), A.rain(8, 13, 1.6, 5), A.spiral(12, 20, 15)],
    owl: [A.twelve(12), A.beams(2, 3, 7, 10, 12, .18), A.aimed(3, 5, 5, 1.1, 12), A.donut(2, 3, 3.8, 12), A.cross(3, 4, 12)],
    bull: [A.charge(2, 4, 4, 1), A.combo(2, 3, 5.4, 1.15, 4), A.march(3, 5, 4), A.donut(2, 3, 3.8, 4), A.rain(8, 14, 1.8, 4)],
    puffer: [A.ring(2, 3, 12, 9), A.jump(2, 3, 3, 9, 'ring'), A.pull(1.8, 5, 9), A.rain(9, 15, 1.7, 9), A.pulse(2, 4, 9)],
    manta: [A.dive(3, 4, 9), A.star(2, 3, 8, 9), A.tail(6, 9), A.aimed(3, 5, 5, 1, 9), A.pulse(2, 3, 9)],
    kraken: [A.cross(4, 6, 9), A.cage(9), A.pull(2, 5, 9), A.cross(2, 3, 9, 4.6), A.pools(4, 6, 2.1, 9), A.spiral(18, 26, 9), A.call('jelly', 'crab')],
    cupcake: [A.combo(2, 3, 5, 1, 8), A.rain(10, 16, 1.6, 8), A.jump(2, 3, 3, 8, 'pool'), A.pools(3, 5, 2, 8), A.ring(2, 3, 14, 8)],
    ginger: [A.sweep(5, 8, 6.5, .5, 8), A.charge(2, 3, 8, 1), A.aimed(3, 5, 3, .5, 8), A.march(3, 5, 8), A.cross(2, 3, 8, 4.8)],
    queen: [A.star(2, 4, 8, 8), A.checker(8), A.cage(8), A.spiral(18, 28, 8), A.call('gummy', 'cane', 'gummy'), A.pulse(3, 4, 8)],
    ram: [A.charge(3, 5, 15), A.rain(10, 16, 1.6, 5), A.donut(2, 3, 3.8, 15), A.tail(4.8, 15), A.lines(2, 3, 3, .9, .7, 5)],
    phoenix: [A.dive(3, 5, 4), A.aimed(3, 5, 7, 1.3, 4), A.donut(2, 4, 4, 4), A.beams(3, 4, 6, 9, 4), A.rain(8, 14, 1.7, 4, 1)],
    griffin: [A.pull(1.8, -4.5, 15, A.aimed(3, 5, 5, .9, 15)), A.combo(3, 4, 5.6, 1, 15), A.dive(2, 4, 15), A.cross(2, 3, 15, 4.6), A.rain(10, 16, 1.6, 15), A.charge(2, 3, 15, 1)],
    stamper: [A.jump(2, 3, 3.2, 13, 'wave'), A.march(3, 5, 13), A.donut(2, 3, 3.8, 13), A.cross(2, 3, 13, 4.8), A.aimed(3, 5, 3, .6, 13)],
    spiderbot: [A.beams(2, 3, 9, 12, 13, .17), A.rain(12, 18, 1.5, 13), A.jump(2, 3, 2.7, 13), A.pools(3, 5, 1.9, 13), A.call('drone', 'bot', 'drone')],
    clock: [A.hands(13), A.twelve(13), A.pulse(3, 5, 13), A.sweep(4, 6, 7.5, .6, 13), A.checker(13), A.call('bot', 'springer', 'bot')],
    boar: [A.charge(3, 5, 10), A.lines(2, 3, 3, .9, .7, 10), A.cross(2, 4, 10, 4.6), A.slam(3.1, 1, 3, 10), A.combo(2, 3, 4.8, .9, 10)],
    saw: [A.lines(2, 4, 3, 1, .8, 13), A.sweep(6, 9, 5.8, .5, 13), A.cross(3, 5, 13), A.charge(2, 3, 13), A.donut(1, 3, 3.6, 13)],
    treant: [A.star(2, 3, 8, 10), A.cage(10), A.spiral(18, 28, 10), A.slam(3.5, 2, 3, 10), A.march(3, 5, 10), A.call('woodling', 'woodling', 'wasp')],
    sockbeast: [A.jump(2, 3, 3, 14, 'wave'), A.combo(2, 4, 5, .85, 14), A.cage(14), A.aimed(3, 5, 5, 1, 14), A.pull(1.6, 4.5, 14)],
    pin: [A.ring(3, 5, 14, 14), A.charge(2, 4, 14), A.rain(12, 18, 1.4, 14), A.star(2, 3, 10, 14), A.donut(1, 3, 3.6, 14)],
    bear: [A.pull(1.9, 5, 14), A.combo(3, 4, 5.2, 1, 14), A.jump(2, 3, 3.3, 14, 'wave'), A.rain(12, 18, 1.6, 14), A.cage(14), A.pulse(3, 4, 14)],
    croc: [A.combo(2, 4, 5.6, .6, 10, 14), A.tail(5.4, 10), A.charge(2, 3, 10), A.pools(4, 6, 2.1, 10), A.lines(2, 3, 2, .55, .9, 10)],
    ape: [A.lob(3, 6, 2.2, 10), A.pulse(3, 5, 10), A.jump(3, 4, 2.9, 10), A.call('monkey', 'monkey', 'monkey'), A.charge(1, 3, 10, 1)],
    cerberus: [A.heads(7, .5, 4), A.lines(2, 4, 3, .8, .8, 4), A.charge(2, 4, 4, 1), A.aimed(3, 5, 6, 1.6, 4), A.rain(10, 16, 1.7, 4, 1), A.donut(2, 3, 4, 4)],
    ratking: [A.call('rat', 'rat', 'rat', 'rat'), A.lob(3, 5, 2, 11), A.pools(3, 5, 2, 10), A.charge(1, 3, 11), A.combo(2, 3, 5, 1, 11)],
    gargoyle: [A.dive(3, 4, 13), A.rain(10, 16, 1.7, 13), A.donut(2, 3, 3.8, 13), A.beams(2, 3, 7, 11, 13), A.combo(2, 3, 5, 1, 13)],
    mayor: [A.spiral(18, 28, 11), A.cross(2, 4, 11, 4.6), A.cage(11), A.combo(3, 4, 5.4, .9, 11), A.call('guard', 'thief', 'guard'), A.checker(11)],
    scorpion: [A.lines(3, 5, 1, 0, .8, 10), A.heads(5.6, .6, 11), A.pools(3, 5, 1.9, 10), A.jump(2, 3, 2.8, 11), A.ring(2, 4, 12, 10)],
    cobra: [A.aimed(3, 5, 7, 1.2, 10), A.pull(1.9, 5, 11), A.sweep(4, 6, 7, .55, 11), A.donut(2, 3, 3.8, 11), A.combo(2, 4, 5.4, .6, 10, 14)],
    pharao: [A.beams(4, 5, 8, 11, 11, .2), A.checker(11), A.pull(1.8, 4.5, 11, A.twelve(11)), A.call('mummy', 'scarab', 'scarab'), A.cross(4, 6, 11), A.donut(3, 4, 3.8, 11), A.twelve(11)],
    mirror: [A.blink(3, 5, 5, 12), A.star(2, 3, 10, 12), A.lines(3, 5, 1, 0, .7, 12), A.ring(2, 4, 16, 12), A.donut(2, 4, 3.8, 12)],
    devourer: [A.pull(2.1, 5.5, 12), A.dive(3, 5, 12), A.pools(4, 6, 2.1, 12), A.sweep(5, 8, 7.5, .5, 12), A.cage(12)],
    heart: [A.pulse(4, 6, 12), A.beams(3, 5, 8, 12, 12, .17), A.spiral(22, 32, 12), A.checker(12), A.pull(1.9, 5, 12), A.donut(3, 5, 4, 12), A.cage(12), A.call('voidling', 'shade', 'voidling')],
  };
}
