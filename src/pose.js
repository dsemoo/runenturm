// Körpersprache je Kreatur, liegt über der Grundbewegung in animate(). Alles in Radiant, wo nicht anders gesagt
// c Schritttempo · st Schrittweite · kn Knie gebeugt · hu Buckel · ar Arme abgespreizt · ax Arme vor(-)/zurück(+) · el Ellenbogen gestreckt(+)/angewinkelt(-)
// ro Wiegen · bo Wippen · tw zuckender Kopf · jt klappernde Gelenke · li Hinken · ti schiefer Kopf · hp Hüpfen · fl Schweben · br Atem · qz ruckt in Stufen · gl Galopp · hd Kopfhaltung · sn Schnüffeln · sy Rumpf schlängelt
export const POSE = {
  // flink und geduckt
  gob: {c: 1.5, st: .9, kn: .5, hu: .4, ar: .28, ax: -.2, el: -.35, bo: 1.6, tw: 1}, goldi: {c: 1.6, kn: .4, hu: .32, ar: .3, el: -.4, bo: 1.8, tw: 1}, hexer: {c: 1.15, st: .7, kn: .3, hu: .3, tw: .7, ro: .8}, thief: {c: 1.2, st: 1.15, kn: .55, hu: .42, ax: .35, ar: .15, bo: .3, tw: .4}, ratking: {c: .9, kn: .35, hu: .34, ar: .2, tw: 1, ro: 1.4},
  // schwer und brutal
  orc: {c: .72, st: 1.05, kn: .34, hu: .28, ar: .42, el: -.15, ro: 2.2, br: 2.5}, draugr: {c: .62, st: .8, hu: .2, ar: .18, el: .25, li: .5, ti: .2, ro: 1.6}, frost: {c: .62, kn: .2, hu: .1, ar: .35, ro: 2, br: 2.5}, yeti: {c: .66, st: 1.05, kn: .34, hu: .34, ar: .5, ax: -.15, el: .1, ro: 2.6, br: 3}, king: {c: .7, hu: -.06, ar: .2, ro: .9, br: 1.5}, saw: {c: .75, hu: .16, kn: .2, ar: .35, ro: 1.8, br: 2.5}, lumber: {c: .85, ar: .4, ro: 1.6, hu: .06, br: 1.6}, gargoyle: {c: .75, kn: .5, hu: .4, ar: .35, ro: 1.2, br: 1.5}, treant: {c: .5, st: .7, ar: .25, ro: 2, br: 2, ti: .06}, bull: {c: .8, hu: .22, kn: .25, ar: .4, ro: 1.6, br: 3},
  // untot
  bones: {c: 1.1, kn: .12, hu: .1, jt: 1, ti: .16, ar: .1}, bowman: {c: 1.05, kn: .12, hu: .08, jt: 1, ti: -.14}, mummy: {c: .7, st: .5, ax: -1.15, el: .4, li: .4, ro: 2, ti: .12}, pharao: {c: .6, st: .45, hu: -.07, bo: .3, br: 1.4}, mirror: {c: .85, st: .9, jt: .25, ar: .15},
  // stolz, steif, würdevoll
  guard: {c: .95, st: 1.15, hu: -.07, el: .3, ro: .2, bo: .7}, jackal: {c: .9, hu: -.08, ar: .12, bo: .6}, priest: {c: .8, st: .5, hu: -.05, bo: .2}, cult: {c: .8, st: .35, hu: .14, bo: .1, ti: .1}, djinn: {c: .8, st: .05, fl: .12, bo: .2, ro: 1.2, ar: .45, el: -.35, hu: .12, br: 3}, owl: {c: .8, st: .5, hu: .06, tw: 1.6, ti: .08, ro: 1.6, br: 2}, widow: {c: .7, st: .1, bo: .1, fl: .1, ro: .7}, queen: {c: .8, st: .2, hu: -.06, bo: .4, ro: 1.1}, needle: {c: 1.35, st: .8, hu: -.08, el: .2, bo: 1.4},
  // tierisch
  monkey: {c: 1.3, kn: .6, hu: .6, ax: -.35, ar: .3, el: .3, bo: 2.2, tw: .8, ro: 1.2}, ape: {c: .8, kn: .55, hu: .55, ax: -.2, ar: .3, el: .35, bo: 1.4, ro: 1.8, br: 3}, beaver: {c: 1.3, st: .7, kn: .25, hu: .14, ro: 3, tw: .5}, fishman: {c: .95, kn: .4, hu: .3, ar: .4, ro: 2.2}, plush: {c: 1, hp: 1, hu: .05, el: -.4, tw: .4}, bear: {c: .7, st: .7, ro: 3, ar: .4, hu: .1, br: 2},
  // Gebäck, Maschinen, Schweber
  stamper: {fest: 1}, clock: {uhr: 1}, // fest: Ofenglut pulsiert nur · uhr: Zahnrad und Zeiger laufen in der Scheibenebene
  ginger1: {c: 1, st: .55, ar: .45, el: .45, ro: 4}, ginger: {c: .75, st: .55, ar: .4, el: .3, ro: 3.6}, cane: {c: 1, st: .7, hu: -.08, bo: 2}, cherub: {c: .8, st: .15, fl: .22, bo: .2}, bot: {c: 1, st: .8, el: -.4, qz: 9}, bomber: {c: 1.15, st: .65, hu: -.1, ro: 3, ar: .2}, mayor: {c: .85, st: .65, hu: -.1, ro: 2.4, ar: .15},
  // Helden
  kaz: {c: 1.3, kn: .35, hu: .24, bo: 1.5, tw: .8}, gnome: {c: 1.2, ro: 1.6, bo: 1.2}, shield: {c: .8, st: .9, kn: .22, hu: .12, ro: 1.8, br: 1.5}, knight: {c: .9, hu: .14, ar: .15, jt: .3, ro: 1, br: 1.8}, brokk: {c: .8, kn: .25, hu: .2, ar: .2, ro: 1.8, br: 2}, oskar: {c: .85, kn: .22, hu: .18, ar: .2, ro: 1.8, br: 2}, tilda: {c: .9, st: .3, fl: .14, bo: .3}, rurik: {c: 1, qz: 12, el: -.1}, yuki: {c: 1.2, st: 1.15, kn: .32, hu: .28, bo: 1.3}, freya: {hu: -.05, ar: .1, br: 1.4}, zara: {c: 1.25, kn: .18, hu: .22, bo: 1.8, ro: 1, tw: .4}, bjorn: {c: .92, kn: .16, hu: .1, ar: .14, ro: 1.4, br: 2.2}, archer: {c: 1.1, kn: .14, hu: .1, tw: .7},
  // Vierbeiner
  wolf: {c: 1.15, gl: 1, hd: .12, sn: .5}, rat: {c: 1.8, st: .8, hd: .08, sn: 1, tw: .7}, rhino: {c: .7, hd: .22, sn: .4, br: 2}, ramling: {c: 1.3, gl: .7}, ram: {c: .8, hd: .15, br: 2}, boar: {c: .95, hd: .15, sn: 1, br: 2}, croc: {mw: .5, c: .7, sy: 1, st: .7, rr: .35}, cerberus: {c: .9, gl: .5, br: 2, rr: .62}, chimera: {c: .9, gl: .5, br: 1.5}, mammoth: {c: .6, st: .75, hd: .04, br: 2.5, rr: .45, sy: .4}, tortoise: {c: .55, st: .6, hd: -.05, br: 1.5, rr: .3, sy: .5}, griffin: {c: .85, hd: -.05, tw: .5}, pin: {c: 1.2, sn: .8, st: .7},
  spid: {c: 1.25}, scarab: {c: 1.4}, crab: {c: 1.3}, weaver: {c: .8}, scorpion: {c: .8}, spiderbot: {c: .75}, snake: {c: 1.15}, cobra: {c: .7}, devourer: {c: .6},
};
// Geste in Ruhe, alle 8 Sekunden: r brüllen · b auf die Brust trommeln · s am Kopf kratzen · l Ausschau halten · v verbeugen · f Muskeln zeigen · h heulen
const GE = {bjorn: 'r', kaz: 'l', gnome: 'l', shield: 'v', mage: 'r', knight: 'r', archer: 'l', brokk: 'f', nia: 'l', tilda: 'v', oskar: 'b', rurik: 'f', yuki: 'h', grimm: 'v', freya: 'r', zara: 'b', gob: 's', goldi: 's', monkey: 's', thief: 'l', orc: 'r', king: 'r', bull: 'r', draugr: 'r', frost: 'r', gargoyle: 'f', bear: 'f', ginger: 'f', saw: 'f', ape: 'b', yeti: 'b', guard: 'v', priest: 'v', queen: 'v', djinn: 'f', owl: 'l', mayor: 'v', bowman: 'l', fishman: 'l', beaver: 's', lumber: 'f'};
const S = Math.sin, C = Math.cos, NONE = {}, rnd = n => { const x = S(n * 127.1) * 43758.5; return (x - Math.floor(x)) * 2 - 1 };
export const poseOf = m => m.po ||= POSE[m.rig?.id.split('~')[0]] || NONE;
// Blick springt ruckartig weiter und hält dann, wie bei wachen Tieren
const dart = t => { const n = Math.floor(t), u = Math.min(1, (t - n) * 7); return rnd(n) * u + rnd(n - 1) * (1 - u) };
export function posture(m, a, t, w) {
  const p = poseOf(m), B = m.B, sp = a.spd, at = a.atk, add = (b, x = 0, y = 0, z = 0) => { const r = B[b]?.rotation; if (r) r.set(r.x + x, r.y + y, r.z + z) };
  // Gewicht im Schlag: beim Ausholen zurücklehnen, beim Treffer Ausfallschritt nach vorn. Nur Haltung, der Zeitpunkt des Treffers bleibt
  if (m.kind === 'human' && at >= 0 && at <= 1 && a.kind !== 'aim' && a.kind !== 'staff') {
    const W = m.mv ? .22 : a.kind === 'slam' ? .62 : a.wind || .25, e = x => x * x * (3 - 2 * x), bk = at < W ? e(at / W) : Math.max(0, 1 - (at - W) / .08), go = at < W ? 0 : e(Math.min(1, (at - W) / .12)) * (1 - e(Math.min(1, Math.max(0, (at - W - .15) / Math.max(.1, .85 - W))))), L = B.hip.userData.y, f = a.alt ? 'R' : 'L', b = f === 'L' ? 'R' : 'L', q = 1 - sp * .8;
    B.hip.position.y -= L * (.05 * bk + .12 * go) * q; add('hip', -.1 * bk + .14 * go); add('leg' + f, (.12 * bk - .75 * go) * q); add('shin' + f, (.1 * bk + .55 * go) * q); add('leg' + b, (.1 * bk + .4 * go) * q); add('shin' + b, (.15 * bk + .25 * go) * q);
  }
  const ro = a.roar || 0, ge = m.kind === 'human' && (ro > 0 || at < 0 && sp < .05) && (GE[m.rig.id.split('~')[0]] || ro > 0 && 'r'), u = ro || (t % 8 - 5.4) / 2.2;
  if (ge && u > 0 && u < 1) { const e = Math.min(1, u * 5, (1 - u) * 4), q = e * e * (3 - 2 * e), to = (b, x, y, z) => { const o = B[b]?.rotation; if (o) o.set(o.x + (x - o.x) * q, o.y + (y - o.y) * q, o.z + (z - o.z) * q) }, z = S(u * 38);
    if (ge === 'r') { const k = u < .28 ? -.22 : .2; add('body', k * q + z * .012 * q); add('head', -.38 * q); add('jaw', .6 * q); to('armL', -.5, 0, 1.05); to('foreL', -.9, 0, 0); to('armR', -2.3, 0, -.45); to('foreR', -.3, 0, 0) }
    if (ge === 'h') { add('body', -.2 * q); add('head', -.75 * q + z * .02 * q); add('jaw', .55 * q); to('armL', .35, 0, .5); to('armR', .35, 0, -.5) }
    if (ge === 'b') { add('body', -.14 * q, z * .1 * q); add('head', -.22 * q); add('jaw', .4 * q); to('armL', -.75 - z * .3, -.55, .15); to('armR', -.75 + z * .3, .55, -.15); to('foreL', -1.9 + z * .35, 0, 0); to('foreR', -1.9 - z * .35, 0, 0) }
    if (ge === 'f') { add('body', -.08 * q, S(u * 6.3) * .3 * q); to('armL', -.15, 0, 1.45); to('armR', -.15, 0, -1.45); to('foreL', -2 + z * .06, 0, 0); to('foreR', -2 - z * .06, 0, 0) }
    if (ge === 's') { add('head', .05 * q, .15 * q, -.28 * q); to('armL', -2.25, 0, .75); to('foreL', -1.65 + z * .16, 0, 0) }
    if (ge === 'l') { add('body', .1 * q, S(u * 6.3) * .3 * q); add('head', 0, S(u * 6.3) * .45 * q); to('armL', -1.75, -.25, .55); to('foreL', -1.75, 0, 0) }
    if (ge === 'v') { add('body', .5 * q); add('head', .2 * q); to('armL', -.7, -.5, 0); to('foreL', -1.6, 0, 0) }
  }
  // Auftritt der Bosse ohne Menschenkörper: aufbäumen, Flügel spreizen, aufrichten, anschwellen
  if (ro > 0 && m.kind !== 'human') { const e = Math.min(1, ro * 5, (1 - ro) * 4), q = e * e * (3 - 2 * e), z = S(ro * 60) * .03 * q, wide = ['jaw', 'jawL', 'jawR']; for (const b of wide) add(b, .75 * q);
    if (m.kind === 'quad') { const k = q * (p.rr ?? 1); add('hip', -.62 * k); B.hip.position.y += B.hip.userData.y * .3 * k; add('fL', -.75 * k + z * 6 * (p.rr ?? 1)); add('fR', -.45 * k - z * 6 * (p.rr ?? 1)); add('bL', .62 * k); add('bR', .62 * k); add('head', .05 * q + .5 * k + z, z); add('wingL', 0, 0, .8 * q); add('wingR', 0, 0, -.8 * q) }
    if (m.kind === 'dragon') { add('n1', -.4 * q); add('n2', -.3 * q); add('head', .35 * q + z, z * 2); add('wingL', 0, .3 * q, .5 * q); add('wingR', 0, -.3 * q, -.5 * q); add('wingL2', 0, .5 * q, .3 * q); add('wingR2', 0, -.5 * q, -.3 * q) }
    if (m.kind === 'spider') { add('body', -.35 * q); B.hip.position.y += B.hip.userData.y * .3 * q; add('l0L', -1.1 * q + z * 5, 0, .2 * q); add('l0R', -1.1 * q - z * 5, 0, -.2 * q); add('l1L', -.4 * q); add('l1R', -.4 * q); add('abd', -.25 * q + z * 3) }
    if (m.kind === 'snake') { add('n1', -.45 * q); add('n2', -.25 * q); add('head', .4 * q + z, S(ro * 14) * .25 * q) }
    if (m.kind === 'blob' || m.kind === 'mush' || m.kind === 'float') { const k = 1 + .22 * q + z * 2; if (B.body) B.body.scale.multiplyScalar(k); B.hip.position.y *= 1 + .12 * q }
    if (m.kind === 'float') for (let i = 0; B['t' + i]; i++) { const b = B['t' + i].position, l = Math.hypot(b.x, b.z) || 1; add('t' + i, -.9 * q * b.z / l, 0, .9 * q * b.x / l) }
    if (m.kind === 'golem') { add('armL', -2.2 * q + z * 4, 0, .5 * q); add('armR', -2.2 * q - z * 4, 0, -.5 * q); add('body', -.15 * q); add('head', -.3 * q) }
  }
  if (p === NONE) return;
  const br = S(t * 1.7) * .018 * (p.br || 0), look = p.tw ? dart(t * 1.4) * p.tw : 0, st = p.st ?? 1;
  if (m.kind === 'human') {
    const f = at >= 0 && at <= 1 ? Math.max(0, 1 - at / .12, (at - .8) / .2) : 1, kn = p.kn || 0, hu = p.hu || 0, L = B.hip.userData.y, k = 1 - (p.li || 0);
    for (const s of ['L', 'R']) { for (const b of ['leg', 'shin']) if (B[b + s]) B[b + s].rotation.x *= st * (s === 'R' ? k : 1) }
    if (p.hp) { const h = Math.abs(S(w * .8)) * sp, x = -h * .7; for (const s of ['L', 'R']) { B['leg' + s].rotation.x = x; B['shin' + s].rotation.x = -x * .9 } B.hip.position.y += h * .34 * p.hp }
    if (p.fl) { B.hip.position.y += p.fl + S(t * 2.2) * .05; add('legL', .25 + S(t * 2) * .08); add('legR', .4 + S(t * 2 - 1) * .08); add('shinL', .3); add('shinR', .35) }
    add('legL', -kn); add('legR', -kn); add('shinL', kn); add('shinR', kn); B.hip.position.y += -L * .48 * (1 - C(kn)) + Math.abs(C(w)) * .07 * sp * ((p.bo ?? 1) - 1); B.hip.position.z = -S(kn) * L * .48;
    const ro = p.ro || 0; add('hip', 0, 0, S(w) * .055 * ro * sp + S(t * 1.1) * .012 * ro); add('body', hu + br, 0, Math.max(0, S(w)) * (p.li || 0) * .3 * sp);
    add('head', -hu * .8 - br, look * .5, (p.ti || 0) + look * .12 - S(w) * .04 * ro * sp); const ax = ((p.ax || 0) - hu) * f, ar = (p.ar || 0) * f + br * 2; add('armL', ax, 0, ar); add('armR', ax, 0, -ar); add('foreL', (p.el || 0) * f); add('foreR', (p.el || 0) * f);
    if (p.jt) { const j = p.jt * (.03 + .05 * sp); add('head', S(t * 17) * j, 0, S(t * 13) * j); add('jaw', Math.max(0, S(t * 19)) * j * 2); add('foreL', S(t * 21) * j * 2); add('armL', 0, 0, S(t * 15) * j); add('body', 0, S(t * 11) * j) }
  } else if (m.kind === 'quad') {
    const g = w * 1.5; for (const b of ['fL', 'fR', 'bL', 'bR']) if (B[b]) B[b].rotation.x *= st;
    if (p.gl) { const u = p.gl * Math.min(1, sp * 1.3), mix = (b, v) => { if (B[b]) B[b].rotation.x += (v * sp - B[b].rotation.x) * u }; mix('fL', S(g) * .95); mix('fR', S(g - .45) * .95); mix('bL', S(g + 2.7) * .95); mix('bR', S(g + 2.3) * .95); add('hip', S(g + 1.2) * .16 * u); add('head', -S(g + 1.2) * .13 * u); B.hip.position.y += Math.max(0, S(g + .4)) * .12 * u }
    const sn = (ro > 0 ? 0 : p.sn || 0) * Math.max(0, S(t * .55)) ** 6 * (1 - Math.min(1, sp * 3)); add('head', (p.hd || 0) + br + sn * (.35 + S(t * 16) * .05), look * .45); add('body', br); if (p.sy) { add('body', 0, S(g) * .16 * sp * p.sy); add('head', 0, -S(g) * .12 * sp); add('tail', 0, -S(g - .6) * .35 * sp) }
    if (p.mw && at > 0) add('head', -p.mw * Math.max(0, Math.min(1, at * 8, (1 - at) * 8))); // Krokodil reißt den Oberkiefer hoch
    // Pfoten auf den Boden: der tiefste Fuß (Ferse oder Zehen) trägt den Körper, nichts versinkt
    if (!a.fly && !ro) { const h = B.hip.rotation.x; let tief = 0; for (const b of ['fL', 'fR', 'bL', 'bR']) if (B[b]) { const l = B[b].position, len = B.hip.userData.y + l.y, u = h + B[b].rotation.x, y = B.hip.position.y + l.y * C(h) - l.z * S(h) - len * C(u); tief = Math.min(tief, y, y - len * .36 * S(u)) } B.hip.position.y -= tief }
  }
}
