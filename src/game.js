// Spielkern. Jeder Spieler rechnet den eigenen Helden (Treffer, Schaden, Beute) selbst,
// der Gastgeber rechnet Gegner, Wellen und Stockwerke. Solo = Gastgeber ohne Gäste.
import {TRACKS, pick} from './tracks.js';
import * as T from 'three';
import {MAT} from './geo.js';
import {rig, animate} from './models.js';
import {FX} from './fx.js';
import {buildArena} from './world.js';
import {buzz} from './haptic.js';
import {HEROES, FOES, F, BIOMES, PERKS, PERK, RAR, calcStats} from './data.js';
import {SKILL} from './skills.js';
import {encFoes, encDmg, decDmg, Net, MAXFOES} from './net.js';
import {sfx, music} from './audio.js';

const PI2 = Math.PI * 2, R = Math.random, cl = (v, a, b) => Math.min(b, Math.max(a, v)), hyp = Math.hypot, angD = (a, b) => { let d = (b - a) % PI2; return d > Math.PI ? d - PI2 : d < -Math.PI ? d + PI2 : d }, r2 = v => Math.round(v * 100) / 100;
export const g = {on: false, T: 0, input: {x: 0, z: 0}, foes: [], shots: [], esh: [], zones: [], pools: [], loot: [], falls: [], turrets: [], dying: [], late: [], mates: new Map(), dmgOut: new Map(), ev: [], ui: null, cam: {x: 0, z: 0, d: 17}};
// Stil der Angriffe: Farbe der Warnung, Farbe der Wirkung
const SK = [
  {c: 0xff5040, h: 0xffc0a0}, {c: 0xff3a3a, h: 0x9affd0, deb: 0xd8caa0}, {c: 0xff2f4a, p: 0x4ac8ff, h: 0xc8f4ff, deb: 0xa8ecff, slow: 1}, {c: 0xff3a6a, p: 0xb05aff, h: 0xe0b8ff, slow: 1}, {c: 0xff3a1c, p: 0xff6a1c, h: 0xffc04a}, {c: 0xff3a3a, p: 0xffc83a, h: 0xfff0b0, deb: 0x6a63a0}, {c: 0xff4fd0, h: 0xffb0f0}, {c: 0xd84aa8, h: 0x8aff6a},
];
const SHOT = [{s: 8.5, r: .22, n: 'arrow', c: 0xffc0a0}, {s: 6, r: .3, n: 'orb', c: 0x4affb0}, {s: 7, r: .28, n: 'orb', c: 0x7fe0ff}, {s: 6.5, r: .3, n: 'orb', c: 0xb070ff}, {s: 6.2, r: .32, n: 'orb', c: 0xff7a1c}, {s: 5.2, r: .32, n: 'orb', c: 0xffc83a}];

const pool = {};
function takeModel(name, parent) { const m = pool[name]?.pop() || rig(name).make(MAT.norm); m.name = name; m.g.visible = true; m.g.rotation.set(0, 0, 0); m.g.scale.setScalar(1); m.mesh.material = MAT.norm; parent.add(m.g); return m }
function giveModel(m) { m.g.removeFromParent(); (pool[m.name] ||= []).push(m) }

// ---------- Lauf starten / beenden ----------
export function start(o) { // {scene, hero, lvl, up, seed, net, host, name}
  end(); const def = HEROES[o.hero]; Object.assign(g, {on: true, over: false, paused: false, T: 0, net: o.net || null, host: o.host !== false, seed: o.seed, tw: o.tw | 0, fl: 0, wv: 0, ws: 1, gw: 0, ph: 'travel', pt: 0, ft: 0, evId: 0, evSeen: 0, foeId: 0, kills: 0, coins: 0, banked: 0, dealt: 0, combo: 0, comboT: 0, bossKills: 0, st: {}, mkN: 0, mkT: -9, rerolls: o.up.roll || 0, up: o.up, scene: o.scene, picks: 0, picked: 0, lost: 0});
  g.h = {def, i: o.hero, lvl: o.lvl, x: 0, z: 3, rot: Math.PI, vx: 0, vz: 0, perks: {}, m: takeModel(skinned(def, o.skin), g.scene), sk: o.skin || 0, xc: 0, xt: 3, sc: 0, scd: 0, dsT: 0, ward: 0, cd: 0, at: -1, atl: .4, n: 0, dg: 0, dgT: 0, inv: 0, ult: .25, spin: 0, blk: 0, down: false, rev: 0, revived: 0, ac: 0, uc: 0, dc: 0, orb: 0, met: 3, nov: 4, rav: 0, buffShot: 0, eq: o.up.start || 0};
  recalc(); g.h.hp = g.S.hp; for (let i = 0; i < (o.up.start || 0); i++) { const p = offer(1)[0]; if (p) addPerk(p.id, true) } if (g.host) nextFloor();
}
export function end() { if (!g.on && !g.h) return; g.on = false; for (const l of [g.foes, g.dying]) { for (const e of l) giveModel(e.m); l.length = 0 } for (const m of g.mates.values()) dropMate(m); g.mates.clear(); if (g.h) giveModel(g.h.m); g.h = null; for (const t of g.turrets) giveModel(t.m); if (g.chest) giveModel(g.chest.m); g.chest = null; for (const k of ['shots', 'esh', 'zones', 'pools', 'loot', 'falls', 'turrets', 'late', 'ev']) g[k].length = 0; g.dmgOut.clear(); FX.clear(); if (g.arena) { g.arena.dispose(); g.arena = null } }
const dropMate = m => { giveModel(m.m); FX.drop(m.ring) };
export function recalc() { const h = g.h, old = g.S?.hp || 0; g.S = calcStats(h.i, g.up, h.lvl, h.perks); h.m.g.scale.setScalar(g.S.size); if (h.hp > g.S.hp) h.hp = g.S.hp; return g.S.hp - old }

const count = (k, n = 1) => { g.st[k] = (g.st[k] || 0) + n }; // für Aufgaben und Erfolge
// ---------- Buffs ----------
export function offer(n = 3, minR = 0) { const pk = g.h.perks, luck = 1 + .12 * (g.up.luck || 0) + g.fl * .015, W = [100, 46 * luck, 17 * luck, 5.5 * luck], out = [];
  let l = PERKS.filter(p => (pk[p.id] || 0) < p.max && !(p.id === 'burn' && g.h.def.id === 'mage' && pk.burn >= 3)); for (let i = 0; i < n && l.length; i++) { let c = i === 0 && minR ? l.filter(p => p.r >= minR) : l; if (!c.length) c = l; const w = p => W[p.r] * (p.syn?.some(s => pk[s]) ? 1.7 : 1); let q = R() * c.reduce((a, p) => a + w(p), 0), k = c[c.length - 1]; for (const p of c) if ((q -= w(p)) < 0) { k = p; break } out.push(k); l = l.filter(p => p !== k) } return out }
export function addPerk(id, quiet) { const h = g.h, p = PERK[id]; h.perks[id] = (h.perks[id] || 0) + 1; const d = recalc(); if (d > 0) h.hp = Math.min(g.S.hp, h.hp + d + (id === 'hp' ? g.S.hp * .2 : 0)); if (!quiet) { g.picked++; count('rune'); FX.decal({m: 5, x: h.x, z: h.z, r: 2, c: RAR[p.r].c, life: 1.2, add: 1}); FX.burst(h.x, 1, h.z, RAR[p.r].c, 26, 5, .6, .9, {g: -2}); FX.flash(h.x, 2, h.z, RAR[p.r].c, 50) } g.ui?.perks() }

// ---------- Ablauf (Gastgeber) ----------
export const alive = () => [...(g.h.down ? [] : [g.h]), ...[...g.mates.values()].filter(m => !m.down && !m.stale)];
const nPl = () => 1 + [...g.mates.values()].filter(m => !m.stale).length;
const hpS = () => 1.4 ** g.tw * 1.17 ** (g.fl - 1) * (1 + .06 * (g.fl - 1)) * (1 + .7 * (nPl() - 1)), dmS = () => (1.25 + .15 * (g.fl - 1) + .007 * (g.fl - 1) ** 2) * (1 + .2 * g.tw);
function setPh(p) { g.ph = p; g.pt = 0; g.ui?.phase(p) }
function nextFloor() { g.fl++; g.wv = 0; g.ws = g.fl % 5 === 0 ? 1 : g.fl < 3 ? 2 : 3; enterFloor(); nextWave() }
export function enterFloor() {
  g.arena?.dispose(); for (const e of g.foes) giveModel(e.m); g.foes.length = 0; for (const e of g.dying) giveModel(e.m); g.dying.length = 0; for (const k of ['shots', 'esh', 'zones', 'pools', 'loot', 'falls', 'late']) g[k].length = 0; for (const t of g.turrets) giveModel(t.m); g.turrets.length = 0; if (g.chest) giveModel(g.chest.m); g.chest = null; FX.clear();
  g.arena = buildArena(g.scene, g.fl, g.seed, false, g.tw); g.ft = 0; g.hitF = 0; g.low = 1; const h = g.h, a = g.net ? (g.slot || 0) * 2.09 : 0; h.x = g.net ? Math.sin(a) * 1.3 : 0; h.z = 3.2 + (g.net ? Math.cos(a) * 1.3 : 0); h.vx = h.vz = 0; h.jp = null; if (h.down) revive(.5); if ((g.fl - 1) % 5 === 0) h.revived = 0; g.cam.x = h.x; g.cam.z = h.z; for (const m of g.mates.values()) m.ring = matRing(m);
  music(TRACKS[pick(g.arena.th.id, g.arena.wx, g.arena.boss, g.fl)]); g.ui?.floor(); FX.decal({m: 5, x: h.x, z: h.z, r: 2.4, c: HEROES[h.i].col, life: 1.4, add: 1}); FX.burst(h.x, .4, h.z, HEROES[h.i].col, 24, 4, .5, .8, {g: -5});
}
function nextWave() { g.wv++; g.gw++; g.spawnT = g.wv === 1 ? 1.5 : .5; g.bossAdd = 0; const b = g.arena.boss; g.bud = b ? 0 : (5 + g.fl * 1.1 + g.wv * 1.8) * (1 + .4 * (nPl() - 1)); g.bossLeft = b ? 1 : 0; setPh('fight') }
const capF = () => g.net ? MAXFOES - 4 : Math.min(20, 9 + g.fl * .9);
function addFoe(type, x, z, o = {}) { if (g.foes.length >= MAXFOES) return; g.foeId = g.foeId % 4095 + 1; const d = FOES[type], hp = d.hp * hpS() * (d.boss ? 1.55 : 1.15) * (o.elite ? 3.2 : 1); const e = mkFoe({id: g.foeId, type, x, z, hp, max: hp, elite: o.elite, dmg: d.dmg * dmS() * (o.elite ? 1.35 : 1) * (d.boss ? 1.12 : 1), t: .6 + R() * .7, rage: 0}); if (d.boss) { e.t = 2.2; e.q = []; g.ui?.boss(e); emit(8, x, z, 0, 0, 0, 0, 0, 0) } emit(7, x, z, d.r * (o.elite ? 3 : 2.2), .5, 0, 0, 0, 0); return e }
function mkFoe(e) { const d = FOES[e.type]; Object.assign(e, {d, r: d.r * (e.elite ? 1.3 : 1), rot: e.rot || 0, kx: 0, kz: 0, slowT: 0, iceT: 0, burnT: 0, burnD: 0, nc: 0, ac: e.ac || 0, at: -1, atl: .5, born: 0, fl: 0, spd: 0, m: takeModel(d.m || d.id, g.scene), y: 0, sc: (d.sc || 1) * (e.elite ? 1.32 : 1)}); g.foes.push(e); return e }
function spawner(dt) {
  g.spawnT -= dt; if (g.spawnT > 0) return; const b = g.arena.th, A = g.arena;
  if (g.bossLeft) { g.bossLeft = 0; addFoe(F[b.bosses[g.fl / 5 - 1]], 0, -4); return }
  if (g.bud > 0 && g.foes.length < capF()) { const n = 2 + (R() * 3 | 0); let [x, z] = A.spot(1), k = 0; while (k++ < 12 && alive().some(h => hyp(h.x - x, h.z - z) < 4.5)) [x, z] = A.spot(1); const lim = Math.min(b.mob.length, 1 + Math.ceil(((g.fl - 1) % 5 + 1) * .75) + (g.fl > 5 ? 1 : 0)), t = F[b.mob[R() * lim | 0]];
    const el = g.fl > 2 && R() < .07 + g.fl * .003 && g.bud > 5; for (let i = 0; i < (el ? 1 : n) && g.bud > 0 && g.foes.length < capF(); i++) { const o = {x: x + (R() - .5) * 2.4, z: z + (R() - .5) * 2.4}; A.clamp(o, .7); g.bud -= FOES[t].val * (el ? 3 : 1); addFoe(t, o.x, o.z, {elite: el}) } g.spawnT = g.foes.length < 4 ? .7 : 1.9 }
}
function hostFlow(dt) {
  if (g.ph === 'fight') { spawner(dt); if (!g.foes.length && g.bud <= 0 && !g.bossLeft && g.pt > 1) { setPh('clear'); waveClear() } }
  else if (g.ph === 'clear') { if (g.pt > (g.wv >= g.ws ? 2.6 : 1.3)) setPh(g.fl >= 15 && g.wv >= g.ws ? 'over' : 'pick') }
  else if (g.ph === 'pick') { const ok = g.picked >= g.gw && [...g.mates.values()].every(m => m.stale || m.pk >= g.gw); g.tl = Math.max(0, 25 - g.pt); if (g.net && g.tl <= 0 && g.picked < g.gw) g.ui.autoPick(); if (ok || (g.net && g.pt > 27)) { if (g.wv < g.ws) nextWave(); else setPh('travel') } }
  else if (g.ph === 'travel') { if (g.pt > .9) nextFloor() }
  if (g.ph !== 'over' && !alive().length && g.h.down) { g.wipe = (g.wipe || 0) + dt; if (g.wipe > (g.net ? 1.2 : .9)) setPh('over') } else g.wipe = 0;
}
function waveClear() { // bei allen
  const h = g.h, last = g.wv >= g.ws; g.zones.length = 0; g.esh.length = 0; g.pools.length = 0; for (const e of [...FX.decals]) if (e.m <= 2) FX.drop(e); for (const l of g.loot) l.mag = 1; if (h.down) revive(.4); else heal(g.S.hp * (last ? .1 : .04)); sfx('clear');
  if (last) { const boss = g.arena.boss, perf = !g.hitF, fame = 1 + g.tw + (boss ? 5 : 0), bon = Math.round((40 + 20 * g.fl) * (1 + .25 * g.tw) * (boss ? 3 : 1) * (perf ? 1.5 : 1) * g.S.gold); g.coins += bon; count('floor'); count('r_' + h.def.role); count('fame', fame); if (perf) count('perf'); if (g.mates.size) count('coop'); const m = takeModel('chest', g.scene); g.chest = {m, t: 0}; m.g.position.set(0, 9, 0); m.B.lid.rotation.x = 0; g.ui?.praise({boss, perf, low: g.low, t: g.ft, fl: g.fl, bon, fame}); g.ui?.coin() } g.ui?.bank() }
function chestTick(dt) { const c = g.chest; if (!c) return; c.t += dt; const m = c.m; if (c.t < .45) { m.g.position.y = 9 * (1 - (c.t / .45) ** 2); return } if (!c.l) { c.l = 1; m.g.position.y = 0; sfx('slam'); FX.shake(.5); FX.puff(0, .2, 0, 0xb0a890, 10, 4, 1.3); FX.decal({m: 3, x: 0, z: 0, r: 4, c: 0xffd27a, life: .4, add: 1}) }
  if (c.t > .75 && !c.o) { c.o = 1; sfx('chest'); FX.burst(0, .8, 0, 0xffd27a, 50, 6, .7, 1.1); FX.flash(0, 2, 0, 0xffd27a, 90); FX.decal({m: 5, x: 0, z: 0, r: 2.6, c: 0xffd27a, life: 1.8, add: 1}); const n = g.arena.boss ? 26 : 10; for (let i = 0; i < n; i++) loot(0, 0, 'gem', Math.ceil((1 + (g.fl + g.tw * 5) * .12) * (g.arena.boss ? 1.6 : 1)), 7); loot(0, 0, 'heart', .2, 4) } if (c.o) { m.B.lid.rotation.x += (-1.9 - m.B.lid.rotation.x) * Math.min(1, dt * 12); for (let i = 0; i < 2; i++) FX.spark((R() - .5) * .8, .6, (R() - .5) * .5, 0xffd27a, .5, .8, 5) } if (c.t > .5 && c.t < .62) m.g.scale.set(1.15, .8, 1.15); else m.g.scale.lerp(new T.Vector3(1.1, 1.1, 1.1), .25) }

// ---------- Angriffe der Gegner ----------
// Ereignis: [nr, art, zeit, x, z, a, verzögerung, richtung, d, schaden, stil]
export function emit(k, x, z, a, b, c, d, dmg, fx) { const e = [++g.evId, k, Math.round(g.T * 100), r2(cl(x, -20, 20)), r2(cl(z, -20, 20)), r2(a), r2(b), r2(((c % PI2) + PI2) % PI2), r2(d), Math.round(dmg), fx]; if (g.net) g.ev.push(e); applyEv(e, 0) }
function applyEv([, k, , x, z, a, b, c, d, dmg, fx], age) {
  const s = SK[fx] || SK[0], t = Math.max(.05, b - age); if (k === 8) { sfx('roar'); FX.shake(.9); FX.decal({m: 3, x, z, r: 9, c: s.h, life: .8, add: 1}); return }
  if (k === 7) { FX.decal({m: 5, x, z, r: a, c: 0xb06aff, life: .75, add: 1}); FX.burst(x, .3, z, 0xb06aff, 10, 2, .5, .6, {g: -5}); return }
  const Z = {k, x, z, a, t, c, d, dmg, fx}; if (k === 4) Z.a = a; g.zones.push(Z);
  const base = {x, z, c: s.c, life: t}; if (k === 1 || k === 6) FX.decal({m: 0, r: a, ...base}); else if (k === 2) FX.decal({m: 1, r: a, dir: c, h: d, ...base}); else if (k === 3) FX.decal({m: 2, l: a, w: d, dir: c, ...base}); else if (k === 5 && a === 1 && fx === 0) FX.decal({m: 2, l: 9, w: .1, dir: c, a: .6, ...base});
  if (k <= 3 && dmg > 24) sfx('warn', .25) }
function detonate(q) {
  const {k, x, z, a, c, d, dmg, fx} = q, s = SK[fx] || SK[0], h = g.h, dx = h.x - x, dz = h.z - z, l = hyp(dx, dz); let hit = false;
  if (k === 1) { hit = l < a + .25; if (a > 1) { FX.boom(x, z, a, s.h); if (s.deb) FX.debris(x, .3, z, s.deb, 5 + a * 2, 3 + a); FX.shake(cl(a * .13, 0, .6) * cl(1.4 - l / 12, .2, 1)); if (a >= 2.6) buzz(30); sfx(a > 2 ? 'slam' : 'boom') } }
  if (k === 2) { hit = l < a + .25 && Math.abs(angD(c, Math.atan2(dx, dz))) < d + .1; FX.decal({m: 4, x, z, y: .8, r: a, dir: c, h: d, c: s.h, life: .28, add: 1}); if (a > 3) { for (let i = 0; i < 26; i++) { const w = c + (R() - .5) * 2 * d, u = 8 + R() * 8; FX.glow.add(x, 1, z, Math.sin(w) * u, R() * 2, Math.cos(w) * u, .4 + R() * .3, .9 + R() * .6, new T.Color().setHex(s.h, T.LinearSRGBColorSpace), {dr: 2.5}) } FX.shake(.35); sfx(fx === 4 ? 'fire' : fx === 2 ? 'frost' : 'heavy') } }
  if (k === 3) { const u = dx * Math.sin(c) + dz * Math.cos(c), v = Math.abs(dx * Math.cos(c) - dz * Math.sin(c)); hit = u > -.3 && u < a + .2 && v < d + .2; for (let i = 0; i < a * 1.6; i++) { const p = i / 1.6, X = x + Math.sin(c) * p, Zz = z + Math.cos(c) * p; FX.burst(X, .3, Zz, s.h, 2, 2.5, .8, .5, {g: -2}); if (s.deb && i % 2) FX.debris(X, .2, Zz, s.deb, 1, 2) } FX.shake(.22); sfx(fx === 2 ? 'frost' : 'boom') }
  if (k === 4) { FX.decal({m: 3, x, z, r: a, c: s.p || s.h, life: a / d, add: 1, a: 1.3}); q.wave = 0; q.done = 0; g.pools.push({wave: 1, x, z, r: 0, max: a, v: d, dmg, fx}) }
  if (k === 5) { const n = Math.round(a), o = SHOT[fx] || SHOT[1]; for (let i = 0; i < n; i++) { const A = d > 6 ? c + i / n * PI2 : c + (n > 1 ? (i / (n - 1) - .5) * d : 0); g.esh.push({x: x + Math.sin(A) * .6, z: z + Math.cos(A) * .6, vx: Math.sin(A) * o.s, vz: Math.cos(A) * o.s, a: A, o, dmg, t: 3.4, fx}) } FX.burst(x, 1, z, o.c, 6, 3, .5, .25); sfx(o.n === 'arrow' ? 'bow' : 'fire') }
  if (k === 6) g.pools.push({x, z, r: a, t: d, dmg, fx, dec: FX.decal({m: 7, x, z, r: a * 1.06, y: .04, life: d, c: s.p || s.c})});
  if (hit) { hurt(dmg, x, z); if (s.slow) h.slowT = 1.4 } }

// ---------- eigener Held ----------
export function hurt(d, x, z) {
  const h = g.h, S = g.S; if (h.down || h.inv > 0 || h.dgT > 0 || h.dsT > 0 || !g.on || g.ph === 'over') return;
  if (h.def.id === 'shield' && h.blk <= 0) { h.blk = 9; h.inv = .4; FX.num(h.x, 2.2, h.z, 'Geblockt', '#8fd0ff', 17); FX.burst(h.x, 1, h.z, 0x8fd0ff, 14, 5, .5, .35); FX.decal({m: 3, x: h.x, z: h.z, r: 1.8, c: 0x8fd0ff, life: .3, add: 1}); sfx('block'); return }
  d = Math.max(1, d * (1 - Math.min(.6, S.dr)) * (h.ward > 0 ? .4 : 1) * (h.spin > 0 ? (h.def.id === 'shield' ? .25 : .7) : 1)); h.hp -= d; g.hitF = 1; buzz(35); h.inv = .35; h.fl = .12; g.combo = 0; g.low = Math.min(g.low, h.hp / S.hp); FX.num(h.x, 2.1, h.z, Math.round(d), '#ff5a4a', 20); FX.shake(cl(d / S.hp * 2.2, .2, .7)); FX.stop(.045); FX.burst(h.x, 1, h.z, 0xff4030, 10, 4, .45, .4); sfx('hurt'); g.ui?.hurt();
  if (h.perks.thorn) { area(h.x, h.z, 2.8 * S.area, S.dmg * 2 * h.perks.thorn, {kn: 5}); FX.decal({m: 3, x: h.x, z: h.z, r: 3 * S.area, c: 0x9aff6a, life: .32, add: 1}); FX.burst(h.x, .6, h.z, 0x9aff6a, 16, 8, .45, .35) }
  if (h.hp <= 0) { h.hp = 0; if (h.perks.phoenix && !h.phx) { h.phx = 1; revive(1); FX.boom(h.x, h.z, 4, 0xffa030); area(h.x, h.z, 4.5, S.dmg * 6, {kn: 8}); FX.num(h.x, 2.6, h.z, 'Phönix!', '#ffb43a', 26, {l: 1.4}); return } if (h.def.id === 'knight' && !h.revived) { h.revived = 1; revive(.5); FX.num(h.x, 2.6, h.z, 'Eidbruch!', '#4fe0ff', 24, {l: 1.4}); area(h.x, h.z, 3.5, S.dmg * 3, {kn: 8}); return }
    h.down = true; h.rev = 0; h.at = -1; h.spin = 0; FX.debris(h.x, 1, h.z, 0x8a8a9a, 8, 4); FX.stop(.16); FX.shake(.8); sfx('over') } }
export function heal(a) { const h = g.h; if (h.down || h.hp >= g.S.hp) return; const b = h.hp; h.hp = Math.min(g.S.hp, h.hp + a); if (h.hp - b >= g.S.hp * .02) { FX.num(h.x, 2.2, h.z, '+' + Math.round(h.hp - b), '#6fe88a', 16); for (let i = 0; i < 6; i++) FX.spark(h.x + (R() - .5), .4 + R(), h.z + (R() - .5), 0x6fe88a, .5, .6, 3) } }
function revive(f) { const h = g.h; h.down = false; h.hp = g.S.hp * f; h.inv = 2; h.rev = 0; sfx('revive'); FX.decal({m: 5, x: h.x, z: h.z, r: 2, c: 0x8fffd0, life: 1.4, add: 1}); FX.burst(h.x, .5, h.z, 0x8fffd0, 30, 4, .6, .9, {g: -6}); FX.flash(h.x, 2, h.z, 0x8fffd0, 60) }
export function dodge() { const h = g.h; if (!g.on || h.down || h.dg > 0 || h.dgT > 0 || g.ph === 'over') return; const l = hyp(g.input.x, g.input.z), a = l > .15 ? Math.atan2(g.input.x, g.input.z) : h.rot; h.dgT = .3; h.dg = 2.1 * g.S.dcd; h.vx = Math.sin(a) * 15; h.vz = Math.cos(a) * 15; h.rot = a; h.dc++; h.at = -1; h.buffShot = 1; sfx('dodge'); FX.puff(h.x, .2, h.z, 0x9a94a8, 5, 1.6, .8); if (h.perks.mine) { const x = h.x, z = h.z; later(.25, () => { boomHit(x, z, 2.4 * g.S.area, g.S.dmg * 2.5 * h.perks.mine, 0xff9a3a) }) } }
export function ult() { const h = g.h; if (!g.on || h.down || h.ult < 1 || g.ph === 'over') return; h.ult = 0; h.ub = 3.5; h.uc++; count('ult'); buzz([30, 40, 70]); FX.stop(.09); FX.shake(.6); sfx('ult'); doUlt(h, false) }
const later = (t, f) => g.late.push({t, f});
const boomHit = (x, z, r, d, c, o) => { FX.boom(x, z, r, c); FX.shake(.18); sfx('boom'); area(x, z, r, d, {kn: 4, ...o}) };
// Ultimate; vis = nur Anzeige (Mitspieler)
function doUlt(h, vis) {
  const id = h.def.id, S = vis ? {dmg: 0, area: 1} : g.S, c = parseInt(h.def.col.slice(1), 16); FX.decal({m: 5, x: h.x, z: h.z, r: 3, c, life: 1, add: 1}); FX.decal({m: 3, x: h.x, z: h.z, r: 5, c, life: .5, add: 1}); FX.burst(h.x, 1, h.z, c, 40, 9, .7, .7); FX.flash(h.x, 2, h.z, c, 100);
  if (NEW[id]) return NEW[id].ult(h, vis, S, c);
  if (id === 'gnome') { const o = {x: h.x + Math.sin(h.rot) * 1.4, z: h.z + Math.cos(h.rot) * 1.4}; g.arena.clamp(o, .5); g.turrets.push({m: takeModel('turret', g.scene), ...o, t: 12, cd: .4, vis, aim: h.rot, y: 6}) }
  if (id === 'shield') h.spin = 4;
  if (id === 'mage') for (let i = 0; i < 12; i++) later(.15 + i * .19, () => { const e = g.foes[R() * g.foes.length | 0], p = e ? [e.x + (R() - .5) * 1.6, e.z + (R() - .5) * 1.6] : g.arena.spot(1); meteor(p[0], p[1], S.dmg * 3.4, 2.3 * S.area) });
  if (id === 'knight') { const r = 6.5 * S.area; let n = 0; for (const e of g.foes) if (hyp(e.x - h.x, e.z - h.z) < r + e.r) { n++; const E = e; later(.1 + n * .05, () => { FX.decal({m: 6, x: E.x, z: E.z, r: 1.6, c: 0x4fe0ff, life: .5, add: 1}); g.falls.push({x: E.x, z: E.z, t: .22, l: .22, n: 'blade', c: 0x8ff0ff, f() { FX.burst(E.x, .6, E.z, 0x4fe0ff, 14, 5, .55, .4); FX.shake(.25); sfx('heavy'); if (!vis && g.foes.includes(E)) hit(E, S.dmg * 5, {kn: 3}) }}) }) } if (!vis) later(.5, () => heal(g.S.hp * Math.min(.45, .12 + n * .05))) }
  if (id === 'archer') for (let i = 0; i < 20; i++) later(i * .06, () => { const a = i * 2.4; g.shots.push({n: 'raven', x: h.x, z: h.z, a, v: 9, hom: 7, t: 3.2, r: .5, dmg: S.dmg * 1.9, c: 0xa77bff, vis, trail: 0x9a6bff}); if (i % 4 === 0) sfx('bow') }) }
function meteor(x, z, d, r) { FX.decal({m: 0, x, z, r, c: 0xffa040, life: .55, a: .5}); g.falls.push({x, z, t: .55, l: .55, n: 'orb', c: 0xff7a1c, s: 1.1, f() { boomHit(x, z, r, d, 0xff7a1c, {burn: 1}); FX.debris(x, .3, z, 0x4a2a20, 7, 6) }}) }

// Treffer am Gegner durch den eigenen Helden
export function hit(e, d, o = {}) {
  if (e.hp <= 0 || e.gone || d <= 0) return; const h = g.h, S = g.S, pk = h.perks, soft = o.soft; let cr = !soft && R() < S.crit; if (cr) d *= 2; if (e.slowT > 0 || e.iceT > 0) d *= (pk.ice ? 1.7 : 1) * (h.def.id === 'oskar' ? 1.35 : 1); if (cr && h.def.id === 'grimm') heal(S.hp * .01); if (pk.exec && e.hp < e.max * .35) d *= 1 + .4 * pk.exec; if (pk.bers) d *= 1 + 1.2 * (1 - h.hp / S.hp); d *= .92 + R() * .16; if (!Number.isFinite(d)) return;
  const q = g.dmgOut.get(e.id) || {d: 0, s: 0, f: 0}; q.d += d; q.t = g.T; g.dmgOut.set(e.id, q); g.dealt += d; if (g.host) e.hp -= d; e.fl = .09; if (S.leech) { const a = h.down ? 0 : Math.min(h.lc, d * S.leech); h.lc -= a; h.hp = Math.min(S.hp, h.hp + a) }
  if (!soft && !(h.spin > 0) && !(h.ub > 0)) h.ult = Math.min(1, h.ult + (e.d.boss ? .009 : .012) * S.ult); if (!soft || d >= 4) FX.num(e.x, 1.4 + e.r * 1.4, e.z, Math.round(d), cr ? '#ffd23a' : o.col || '#ffffff', cr ? 25 : soft ? 13 : 17); FX.burst(e.x, .9, e.z, cr ? 0xffd23a : o.c || 0xffe0b0, cr ? 9 : 4, 5, .42, .3); sfx(cr ? 'crit' : 'hit'); if (cr) FX.stop(.02); if (!soft) FX.shake(cr ? .12 : .05);
  const an = Math.atan2(e.x - (o.x ?? h.x), e.z - (o.z ?? h.z)), kn = (o.kn ?? 2.2) * (e.d.boss ? 0 : e.elite ? .4 : 1) / (e.d.val > 2.5 ? 2.5 : 1); e.kx += Math.sin(an) * kn; e.kz += Math.cos(an) * kn;
  if (soft) return;
  const bn = (pk.burn || 0) + (h.def.id === 'mage' ? 1 : 0); if (bn || o.burn) { e.burnT = 3; e.burnD = Math.max(e.burnD, S.dmg * .4 * Math.max(1, bn) / 3) }
  if (o.ice && !e.d.boss && !(e.iceT > 0)) { q.f++; if (g.host) e.iceT = 1.5 }
  if (pk.frost || o.frost) { if (!(e.slowT > .6)) { q.s++; if (g.host) e.slowT = 2 } if (!e.d.boss && R() < .06 * (pk.frost || 0) && !(e.iceT > 0)) { q.f++; if (g.host) e.iceT = 1.5; FX.burst(e.x, 1, e.z, 0xa8ecff, 14, 4, .5, .5); sfx('frost') } }
  if (pk.chain && !o.np && R() < .2) { let p = e; const done = new Set([e]); for (let i = 0; i < 1 + pk.chain; i++) { const n = near(p.x, p.z, 5, x => !done.has(x)); if (!n) break; done.add(n); FX.bolt(p.x, p.z, n.x, n.z); hit(n, S.dmg * .7, {np: 1, soft: 1, col: '#9fd8ff'}); p = n } sfx('zap') }
  if (cr && pk.storm && !o.np) { FX.bolt(e.x + 1, e.z - 7, e.x, e.z, 0xffe27a); FX.decal({m: 6, x: e.x, z: e.z, r: 2, c: 0xffe27a, life: .3, add: 1}); area(e.x, e.z, 1.6, S.dmg * 1.5, {np: 1, soft: 1, col: '#ffe27a'}); sfx('zap') } }
export const area = (x, z, r, d, o) => { let n = 0; for (const e of [...g.foes]) if (hyp(e.x - x, e.z - z) < r + e.r) { hit(e, d, {x, z, ...o}); n++ } return n };
export const near = (x, z, r, f) => { let b = null, bd = r; for (const e of g.foes) { const d = hyp(e.x - x, e.z - z) - e.r; if (d < bd && e.born > .35 && (!f || f(e))) { bd = d; b = e } } return b };

// Nahkampf-Hieb mit gebogenem Schweif
function cut(h, a, vis, r, ha, dmg, col, o = {}) {
  FX.decal({m: 4, x: h.x, z: h.z, y: .95, r: r * 1.08, dir: a, h: ha, c: col, life: .32, add: 1, flip: h.n % 2}); FX.decal({m: 4, x: h.x, z: h.z, y: .55, r: r * .75, dir: a, h: ha * .85, c: 0xffffff, life: .22, add: 1, flip: h.n % 2});
  if (vis) return 0; let c = 0; for (const e of [...g.foes]) { const dx = e.x - h.x, dz = e.z - h.z, l = hyp(dx, dz); if (l < r + e.r && (l < .8 + e.r || Math.abs(angD(a, Math.atan2(dx, dz))) < ha + .25)) { hit(e, dmg, {kn: 2.5, ...o}); c++ } } if (c) FX.stop(.02); return c }
const smash = (x, z, r, col, d, vis, o) => { FX.boom(x, z, r, col); FX.shake(.25); sfx('slam'); if (!vis) area(x, z, r, d, {kn: 4, ...o}) };
const mates = (h, r) => hyp(h.x - g.h.x, h.z - g.h.z) < r; // Heilung wirkt auf den eigenen Helden in Reichweite
const NEW = {
  brokk: {atk(h, a, vis, S, m, pr, col) { const x = h.x + Math.sin(a) * 1.6, z = h.z + Math.cos(a) * 1.6; cut(h, a, vis, 2.2 * S.area, 1, 0, col); smash(x, z, 1.9 * S.area, col, S.dmg, vis, h.n % 4 ? {} : {ice: 1}); for (let i = 0; i < m; i++) pr({n: 'axe', a: a + (i - (m - 1) / 2) * .35, v: 13, c: col, dmg: S.dmg * .5, pierce: 4, r: .6, t: .8, s: .9}) },
    ult(h, vis, S, col) { for (let i = 0; i < 3; i++) later(i * .45, () => { FX.decal({m: 3, x: h.x, z: h.z, r: (3.5 + i * 2) * S.area, c: col, life: .5, add: 1, a: 1.5}); smash(h.x, h.z, (3 + i * 1.7) * S.area, col, S.dmg * 2.6, vis, {ice: 1}) }) }},
  nia: {atk(h, a, vis, S, m, pr, col) { cut(h, a + (h.n % 2 ? .3 : -.3), vis, 2.2 * S.area, 1.1, S.dmg, col); if (!(h.n % 3)) sfx('swing'); for (let i = 0; i < m; i++) pr({n: 'blade', a: a + (i - (m - 1) / 2) * .3, v: 18, c: col, dmg: S.dmg * .6, r: .35, t: .5, s: .5}) },
    ult(h, vis, S, col) { if (!vis) h.inv = Math.max(h.inv, 1.6); for (let i = 0; i < 8; i++) later(i * .14, () => { const e = g.foes[R() * g.foes.length | 0]; if (!e) return; FX.bolt(h.x, h.z, e.x, e.z, col); FX.decal({m: 4, x: e.x, z: e.z, y: 1, r: 2, dir: R() * 6, h: 2.6, c: col, life: .25, add: 1}); sfx('swing'); if (!vis) area(e.x, e.z, 1.4, S.dmg * 4.5, {kn: 1}) }) }},
  tilda: {atk(h, a, vis, S, m, pr, col) { for (let i = -1; i <= 1 + m; i++) pr({n: 'blade', a: a + i * .4, v: 11, hom: 5, c: 0x6fe04a, dmg: S.dmg * .62, r: .4, t: 1.6, s: .55, trail: 0x58d03a}); sfx('bow') },
    ult(h, vis, S) { for (let i = 0; i < 16; i++) later(i * .05, () => { const A = i * 2.4, d = 1 + i * .34, x = h.x + Math.sin(A) * d, z = h.z + Math.cos(A) * d; FX.burst(x, .2, z, 0x6fe04a, 14, 5, .6, .7); FX.debris(x, .2, z, 0x3f9a34, 4, 3); if (!vis) area(x, z, 1.5, S.dmg * 3, {kn: 3}) }); FX.decal({m: 5, x: h.x, z: h.z, r: 5, c: 0x6fe04a, life: 2, add: 1}); if (mates(h, 6)) later(.3, () => heal(g.S.hp * .25)) }},
  oskar: {atk(h, a, vis, S, m, pr) { for (let i = -1; i <= 1 + m; i++) pr({n: 'arrow', a: a + i * .2, v: 17, c: 0xa8ecff, dmg: S.dmg * .7, r: .35, s: 1.1, trail: 0x7fe4ff, ho: {frost: 1}}); sfx('frost', .5) },
    ult(h, vis, S) { FX.decal({m: 3, x: h.x, z: h.z, r: 9 * S.area, c: 0xc8f4ff, life: .8, add: 1, a: 1.6}); FX.burst(h.x, .6, h.z, 0xc8f4ff, 80, 14, .7, .8); sfx('frost'); if (!vis) area(h.x, h.z, 8 * S.area, S.dmg * 4.5, {ice: 1, kn: 1}) }},
  rurik: {atk(h, a, vis, S, m, pr, col) { const L = 4.2 * S.area; FX.decal({m: 4, x: h.x, z: h.z, y: .9, r: L, dir: a, h: .24, c: col, life: .2, add: 1}); for (let i = 1; i < 7; i++) FX.spark(h.x + Math.sin(a) * L * i / 6, .95, h.z + Math.cos(a) * L * i / 6, col, .55, .22, 1); sfx('swing'); if (vis) return; let first = null; for (const e of [...g.foes]) { const dx = e.x - h.x, dz = e.z - h.z, u = dx * Math.sin(a) + dz * Math.cos(a), v = Math.abs(dx * Math.cos(a) - dz * Math.sin(a)); if (u > -.3 && u < L + e.r && v < .75 + e.r + m * .35) { hit(e, S.dmg, {kn: 4}); first ||= e } } if (first && !(h.n % 5)) { const n = near(first.x, first.z, 6, x => x !== first); if (n) { FX.bolt(first.x, first.z, n.x, n.z, col); hit(n, S.dmg, {np: 1}) } } },
    ult(h, vis, S, col) { const l = [...g.foes].slice(0, 14); l.forEach((e, i) => later(i * .07, () => { FX.bolt(e.x + 1, e.z - 8, e.x, e.z, col); FX.boom(e.x, e.z, 1.3, col); sfx('zap'); if (!vis && g.foes.includes(e)) area(e.x, e.z, 1.4, S.dmg * 4, {ice: 0, kn: 2}) })) }},
  kaz: {atk(h, a, vis, S, m, pr) { for (let i = 0; i <= m; i++) pr({n: 'orb', a: a + (i - m / 2) * .28, v: 11, c: 0xff5a2a, dmg: S.dmg, boom: 2.3 * S.area * 1.25, s: .75, r: .4, trail: 0xffb02a}); sfx('fire', .6) },
    ult(h, vis, S) { const a = h.rot; for (let i = 0; i < 9; i++) later(i * .09, () => { for (const o of [-1.8, 0, 1.8]) { const u = 1.5 + i * 1.25; smash(h.x + Math.sin(a) * u + Math.cos(a) * o, h.z + Math.cos(a) * u - Math.sin(a) * o, 1.5, 0xff7a1c, S.dmg * 2.2, vis, {burn: 1}) } }) }},
  yuki: {atk(h, a, vis, S, m, pr, col) { cut(h, a, vis, 2.9 * S.area, 1.4, S.dmg * .7, col); const n = (h.n % 5 ? 1 : 3) + m; for (let i = 0; i < n; i++) pr({n: 'blade', a: a + (i - (n - 1) / 2) * .26, v: 17, c: col, dmg: S.dmg * .55, pierce: 4, r: .55, t: .55, s: 1, trail: col}); sfx('swing') },
    ult(h, vis, S, col) { for (let i = 0; i < 16; i++) later(i * .12, () => { FX.decal({m: 4, x: h.x, z: h.z, y: .5 + R(), r: (2.5 + R() * 2.5) * S.area, dir: R() * 6, h: 2.4, c: i % 2 ? col : 0xffffff, life: .24, add: 1, flip: i % 2}); sfx('swing'); if (!vis) area(h.x, h.z, 4.6 * S.area, S.dmg * .9, {kn: 1}) }) }},
  grimm: {atk(h, a, vis, S, m, pr) { for (let i = 0; i <= m; i++) pr({n: 'orb', a: a + (i - m / 2) * .7, v: 8, hom: 6, c: 0x8aff4a, dmg: S.dmg, pierce: 1, s: .42, r: .45, t: 2.2, trail: 0x8aff4a}); sfx('fire', .4) },
    ult(h, vis) { for (const sd of [-1, 1]) { const o = {x: h.x + sd * 1.8, z: h.z}; g.arena.clamp(o, .5); g.turrets.push({m: takeModel('turret', g.scene), ...o, t: 12, cd: .4 + sd * .1, vis, aim: h.rot, y: 6}) } }},
  freya: {atk(h, a, vis, S, m, pr, col) { cut(h, a, vis, 3.3 * S.area, 1.5, S.dmg, col, {kn: 4}); if (!vis && !(h.n % 6)) heal(g.S.hp * .04); for (let i = 0; i < m; i++) pr({n: 'blade', a: a + (i - (m - 1) / 2) * .35, v: 13, c: col, dmg: S.dmg * .5, pierce: 6, r: .7, t: .7, s: 1 }); sfx('heavy') },
    ult(h, vis, S, col) { for (let i = 0; i < 8; i++) { const A = i * .785; FX.decal({m: 2, x: h.x, z: h.z, l: 7 * S.area, w: .5, dir: A, c: col, life: .5, add: 1}) } smash(h.x, h.z, 6 * S.area, col, S.dmg * 4, vis); if (mates(h, 7)) later(.3, () => heal(g.S.hp * .3)) }},
  zara: {atk(h, a, vis, S, m, pr, col) { const sd = h.n % 2 ? 1 : -1, x = h.x + Math.sin(a) * 1.3 + Math.cos(a) * sd * .35, z = h.z + Math.cos(a) * 1.3 - Math.sin(a) * sd * .35; FX.burst(x, 1, z, col, 6, 4, .45, .18); FX.decal({m: 3, x, z, r: 1.1, c: col, life: .18, add: 1}); cut(h, a, vis, 2.1 * S.area, .9, S.dmg, col); if (!(h.n % 3)) sfx('swing'); for (let i = 0; i < m; i++) pr({n: 'orb', a: a + (i - (m - 1) / 2) * .3, v: 16, c: col, dmg: S.dmg * .5, r: .35, t: .4, s: .3}) },
    ult(h, vis) { h.spin = 3 }},
};

// Werkzeuge für die zweiten Attacken (skills.js)
const X = {FX, sfx, later, boomHit, smash, area, hit, near, clamp: (o, r) => g.arena.clamp(o, r), healP: f => heal(g.S.hp * f),
  fall: (x, z, t, n, c, s, f) => g.falls.push({x, z, t, l: t, n, c, s, f}), shot: (h, o) => g.shots.push({x: h.x, z: h.z, t: 1.3, ...o}),
  dash(h, a, v, t, vis) { if (vis) return; h.dsT = t; h.vx = Math.sin(a) * v; h.vz = Math.cos(a) * v }, ward(h, t, vis) { h.ward = t },
  teamHeal: (x, z, r, f) => { if (hyp(g.h.x - x, g.h.z - z) < r) heal(g.S.hp * f) }, teamWard: (x, z, r, t) => { if (hyp(g.h.x - x, g.h.z - z) < r) g.h.ward = t; for (const m of g.mates.values()) if (hyp(m.x - x, m.z - z) < r) m.ward = t },
  cone: (h, a, r, w) => g.foes.filter(e => hyp(e.x - h.x, e.z - h.z) < r + e.r && Math.abs(angD(a, Math.atan2(e.x - h.x, e.z - h.z))) < w), lane: (x, z, a, l, w) => g.foes.filter(e => { const u = (e.x - x) * Math.sin(a) + (e.z - z) * Math.cos(a), v = Math.abs((e.x - x) * Math.cos(a) - (e.z - z) * Math.sin(a)); return u > -1 && u < l + e.r && v < w + e.r }),
  nearest: (h, n, r) => g.foes.filter(e => hyp(e.x - h.x, e.z - h.z) < r).sort((a, b) => hyp(a.x - h.x, a.z - h.z) - hyp(b.x - h.x, b.z - h.z)).slice(0, n), target: (h, a, r, d) => { const e = near(h.x, h.z, r), t = e ? {x: e.x, z: e.z} : {x: h.x + Math.sin(a) * d, z: h.z + Math.cos(a) * d}; g.arena.clamp(t, .4); return t },
  // brennender Boden des Helden
  field(x, z, r, t, d, c, vis, o) { FX.decal({m: 7, x, z, r: r * 1.06, y: .045, life: t, c}); for (let i = 0; i < t / .4; i++) later(i * .4, () => { for (let k = 0; k < 3; k++) FX.spark(x + (R() - .5) * r * 1.6, .3, z + (R() - .5) * r * 1.6, c, .8, .5, 4); if (!vis) area(x, z, r, d, {kn: 0, np: 1, ...o}) }) }};
function doSkill(h, vis) { const col = parseInt(h.def.col.slice(1), 16), e = near(h.x, h.z, 9), a = e ? Math.atan2(e.x - h.x, e.z - h.z) : h.rot; h.at = 0; h.atl = .4; h.fired = 1; if (!vis) h.rot = a; FX.decal({m: 5, x: h.x, z: h.z, r: 1.9, c: col, life: .45, add: 1}); SKILL[h.def.id]({h, a, vis, X, col, S: vis ? {dmg: 0, area: 1} : g.S}) }
export function skill() { const h = g.h; if (!g.on || !h || h.down || h.scd > 0 || h.dgT > 0 || h.jp || h.spin > 0 || g.ph === 'over') return false; h.scd = h.def.x2[2] * g.S.scd; h.sc++; count('skill'); buzz(25); FX.num(h.x, 2.6, h.z, h.def.x2[0], h.def.col, 16); doSkill(h, false); return true }

export const skinned = (def, sk) => sk ? def.rig + '~' + sk : def.rig;
// Attacke ab Stufe 30: a = Zielrichtung, t = Zielpunkt
function special(h, vis) {
  const S = vis ? {dmg: 0, area: 1} : g.S, col = parseInt(h.def.col.slice(1), 16), a = h.rot, D = S.dmg, A = S.area;
  const tg = near(h.x, h.z, 12), t = tg ? {x: tg.x, z: tg.z} : {x: h.x + Math.sin(a) * 5, z: h.z + Math.cos(a) * 5};
  const pr = o => g.shots.push({x: h.x, z: h.z, r: .4, t: 1.3, vis, c: col, ...o}), ring = (n, o) => { for (let i = 0; i < n; i++) pr({a: a + i / n * 6.283, ...o}) };
  const at = (k, f) => [...g.foes].slice(0, k).forEach((e, i) => later(i * .08, () => f(e)));
  const line = (step, r, d, o) => { for (let i = 1; i <= 7; i++) later(i * .06, () => smash(h.x + Math.sin(a) * i * step, h.z + Math.cos(a) * i * step, r, col, d, vis, o)) };
  g.ui && !vis && FX.num(h.x, 2.6, h.z, h.def.x30[0], h.def.col, 18); FX.decal({m: 5, x: h.x, z: h.z, r: 2.2, c: col, life: .5, add: 1}); sfx('legend', .4);
  ({gnome: () => ring(16, {n: 'orb', v: 14, dmg: D * 2, boom: 1.6 * A, s: .4, trail: col}),
    shield: () => { for (let i = -3; i <= 3; i++) pr({n: 'axe', a: a + i * .28, v: 14, dmg: D * 2, pierce: 8, r: .7, t: 1, s: 1.1}) },
    mage: () => line(1.2, 1.7 * A, D * 2.2, {burn: 1}),
    knight: () => line(1.1, 1.3 * A, D * 1.8, {kn: 5}),
    archer: () => { for (let i = 0; i < 12; i++) later(i * .07, () => { const x = t.x + (R() - .5) * 4, z = t.z + (R() - .5) * 4; g.falls.push({x, z, t: .3, l: .3, n: 'blade', c: col, f() { FX.burst(x, .4, z, col, 8, 4, .4, .3); if (!vis) area(x, z, 1.4, D * 2) }}) }) },
    brokk: () => g.falls.push({x: t.x, z: t.z, t: .55, l: .55, n: 'orb', c: col, s: 2.4, f() { smash(t.x, t.z, 4 * A, col, D * 5, vis, {ice: 1}) }}),
    nia: () => ring(24, {n: 'blade', v: 16, dmg: D * 2, pierce: 2, t: .7, s: .6}),
    tilda: () => at(5, e => { FX.debris(e.x, .2, e.z, 0x3f9a34, 8, 4); smash(e.x, e.z, 1.5, col, D * 3, vis, {ice: 1}) }),
    oskar: () => { for (let i = -1; i <= 1; i++) pr({n: 'arrow', a: a + i * .22, v: 18, dmg: D * 4, pierce: 20, r: 1, s: 2.6, trail: 0xa8ecff, ho: {ice: 1}}) },
    rurik: () => { let p = h; at(8, e => { FX.bolt(p.x, p.z, e.x, e.z, col); p = {x: e.x, z: e.z}; sfx('zap'); if (!vis) area(e.x, e.z, .8, D * 2.5) }) },
    kaz: () => pr({n: 'orb', a, v: 8, dmg: D * 5, boom: 4.5 * A, s: 1.8, r: .8, t: 1.6, trail: 0xff7a1c}),
    yuki: () => ring(12, {n: 'blade', v: 15, dmg: D * 2.2, pierce: 4, r: .7, t: .6, s: 1.1, trail: col}),
    grimm: () => { for (let i = 0; i < 8; i++) later(i * .07, () => smash(h.x + Math.sin(i * .785) * 3, h.z + Math.cos(i * .785) * 3, 1.6 * A, col, D * 3, vis)) },
    freya: () => { at(3, e => { FX.bolt(e.x, e.z - 9, e.x, e.z, col); smash(e.x, e.z, 2 * A, col, D * 3, vis) }); if (!vis) heal(g.S.hp * .05) },
    zara: () => { FX.decal({m: 3, x: h.x, z: h.z, r: 5 * A, c: col, life: .4, add: 1, a: 1.6}); smash(h.x, h.z, 4.5 * A, col, D * 6, vis, {kn: 9}) }})[h.def.id]();
}

// normaler Angriff; vis = nur Anzeige
function attack(h, a, vis) {
  const id = h.def.id, S = vis ? {dmg: 0, area: 1} : g.S, pk = vis ? {} : h.perks; h.n = (h.n || 0) + 1; const pr = o => g.shots.push({x: h.x + Math.sin(a) * .6, z: h.z + Math.cos(a) * .6, r: .3, t: 1.3, vis, ...o}), m = pk.multi || 0;
  if (NEW[id]) return NEW[id].atk(h, a, vis, S, m, pr, parseInt(h.def.col.slice(1), 16));
  if (id === 'gnome') { const big = h.n % 6 === 0; for (let i = 0; i <= m; i++) { const A = a + (i - m / 2) * .16 + (R() - .5) * .06; pr(big && i === 0 ? {n: 'orb', a: A, v: 15, c: 0xff9a2a, dmg: S.dmg * 2.2, boom: 1.9 * S.area, r: .4, s: .55, trail: 0xff9a2a} : {n: 'orb', a: A, v: 21, c: 0xffd28a, dmg: S.dmg, s: [.13, .13, .55], trail: 0}) } sfx('rivet'); FX.burst(h.x + Math.sin(a) * .9, 1, h.z + Math.cos(a) * .9, 0xffb04a, 4, 3, .5, .12); FX.flash(h.x + Math.sin(a), 1.2, h.z + Math.cos(a), 0xffb04a, 12) }
  if (id === 'mage') { for (let i = 0; i <= m; i++) pr({n: 'orb', a: a + (i - m / 2) * .24, v: 13, c: 0xff6a1c, dmg: S.dmg, boom: 1.6 * S.area, s: .5, r: .35, trail: 0xff7a1c}); sfx('fire'); FX.flash(h.x, 1.6, h.z, 0xff6a1c, 18) }
  if (id === 'archer') { const tri = h.buffShot ? 2 : 0; h.buffShot = 0; const n = m + tri; for (let i = 0; i <= n; i++) pr({n: 'arrow', a: a + (i - n / 2) * .15, v: 25, c: 0xcbb0ff, dmg: S.dmg, pierce: 2, r: .4, s: 1, trail: 0x9a6bff}); sfx('bow') }
  if (id === 'shield' || id === 'knight') { const kn = id === 'knight', full = !kn && h.n % 3 === 0, r = (kn ? h.def.area : h.def.area) * S.area, ha = full ? 3.1 : kn ? 1.75 : 1.35; const sc = full ? 0xffb52e : kn ? 0x35e0ff : 0x3f9dff; FX.decal({m: 4, x: h.x, z: h.z, y: .95, r: r * 1.08, dir: a, h: ha, c: sc, life: full ? .42 : .34, add: 1, flip: h.n % 2}); FX.decal({m: 4, x: h.x, z: h.z, y: .55, r: r * .8, dir: a, h: ha * .9, c: 0xb46bff, life: .28, add: 1, flip: h.n % 2}); for (let i = 0; i < 9; i++) { const A = a + (i / 8 - .5) * 2 * Math.min(ha, 3); FX.spark(h.x + Math.sin(A) * r, .95, h.z + Math.cos(A) * r, sc, .55, .3, 1.5) } sfx(kn ? 'heavy' : 'swing'); if (!vis) { let c = 0; for (const e of [...g.foes]) { const dx = e.x - h.x, dz = e.z - h.z, l = hyp(dx, dz); if (l < r + e.r && (l < .8 + e.r || Math.abs(angD(a, Math.atan2(dx, dz))) < ha + .25)) { hit(e, S.dmg * (full ? 1.25 : 1), {kn: kn ? 5 : 3}); c++ } } if (c) { FX.shake(kn ? .22 : .1); FX.stop(kn ? .05 : .025) } for (let i = 0; i < m; i++) pr({n: 'wave', a: a + (i - (m - 1) / 2) * .35, v: 13, c: kn ? 0x5fe4ff : 0x9fd4ff, dmg: S.dmg * .6, pierce: 9, r: .8, t: .7}) } } }

function heroTick(dt) {
  const h = g.h, S = g.S, A = g.arena; h.inv -= dt; h.dg = Math.max(0, h.dg - dt); h.scd = Math.max(0, h.scd - dt); h.ub = Math.max(0, (h.ub || 0) - dt); h.blk -= dt; h.lc = Math.min(S.hp * .035, (h.lc || 0) + S.hp * .025 * dt); // Lebensraub ist gedeckelt
  h.fl = Math.max(0, (h.fl || 0) - dt); h.slowT = Math.max(0, (h.slowT || 0) - dt); if (g.comboT > 0 && (g.comboT -= dt) <= 0) g.combo = 0;
  if (h.down) { h.vx = h.vz = 0; const near2 = [...g.mates.values()].some(m => !m.down && !m.stale && hyp(m.x - h.x, m.z - h.z) < 2.3); h.rev = near2 ? h.rev + dt / 3 : Math.max(0, h.rev - dt / 6); if (near2 && R() < .4) FX.spark(h.x + (R() - .5) * 2, .2, h.z + (R() - .5) * 2, 0x8fffd0, .6, .7, 4); if (h.rev >= 1) revive(.4) }
  else {
    let ix = g.input.x, iz = g.input.z, l = hyp(ix, iz); if (l > 1) { ix /= l; iz /= l; l = 1 } const onIce = A.hz.some(z => z.k === 'ice' && hyp(z.x - h.x, z.z - h.z) < z.r), v = S.spd * (h.spin > 0 ? 1.35 : 1) * (h.slowT > 0 ? .6 : 1);
    if (h.dgT > 0) { h.dgT -= dt; if (h.dgT <= 0) { h.vx *= .3; h.vz *= .3 } FX.spark(h.x, .8, h.z, parseInt(h.def.col.slice(1), 16), .9, .25) } else if (h.dsT > 0) { h.dsT -= dt; if (h.dsT <= 0) { h.vx *= .25; h.vz *= .25 } FX.spark(h.x, .8, h.z, parseInt(h.def.col.slice(1), 16), .9, .25) } else { const k = 1 - Math.exp(-dt * (onIce ? 1.7 : 16)); h.vx += (ix * v - h.vx) * k; h.vz += (iz * v - h.vz) * k }
    h.pcd = (h.pcd || 0) - dt; if (!h.jp && h.pcd <= 0) { const p = A.pads.find(p => hyp(p.x - h.x, p.z - h.z) < .85); if (p) { h.jp = {t: 0, x: h.x, z: h.z, tx: p.tx, tz: p.tz}; sfx('swing'); FX.burst(p.x, .3, p.z, 0x57e6ff, 24, 6, .5, .5) } }
    if (h.jp) { const J = h.jp; J.t = Math.min(1, J.t + dt / .7); h.x = J.x + (J.tx - J.x) * J.t; h.z = J.z + (J.tz - J.z) * J.t; h.inv = Math.max(h.inv, .15); if (J.t >= 1) { h.jp = null; h.pcd = 1.4; FX.burst(h.x, .2, h.z, 0x57e6ff, 16, 5, .4, .4); FX.shake(.12) } } else { h.x += h.vx * dt; h.z += h.vz * dt; A.clamp(h, .4) } for (const e of g.foes) if (e.d.boss && !e.air) { const dx = h.x - e.x, dz = h.z - e.z, d = hyp(dx, dz), m = e.r + .4; if (d < m && d > .01) { h.x = e.x + dx / d * m; h.z = e.z + dz / d * m } }
    if (!(h.spin > 0)) h.ult = Math.min(1, h.ult + dt * S.ult / 70); if (h.ult >= 1 && !h.rdy) { h.rdy = 1; sfx('ready'); g.ui?.ready() } if (h.ult < 1) h.rdy = 0; if (S.reg) h.hp = Math.min(S.hp, h.hp + S.hp * S.reg * dt);
    // Angriff
    h.cd -= dt * (h.def.id === 'zara' ? 1 + Math.min(.3, g.combo * .01) : 1); const T_ = near(h.x, h.z, S.rng * (h.def.rng < 4 ? S.area : Math.min(1.4, S.area))); let want = l > .1 ? Math.atan2(ix, iz) : h.rot; if (T_ && h.dgT <= 0) want = Math.atan2(T_.x - h.x, T_.z - h.z);
    h.rot += angD(h.rot, want) * Math.min(1, dt * 16);
    if (T_ && h.cd <= 0 && h.dgT <= 0 && h.spin <= 0) { h.cd = 1 / S.as; h.atl = Math.min(.62, h.cd * .95); h.at = 0; h.alt = !h.alt; h.fired = 0; h.ac++; h.aim = T_ }
    if (h.at >= 0) { h.at += dt / h.atl; if (!h.fired && h.at > (h.def.kind === 'aim' ? .08 : .27)) { h.fired = 1; const t = g.foes.includes(h.aim) ? h.aim : T_, a = t ? Math.atan2(t.x - h.x, t.z - h.z) : h.rot; attack(h, a, false); if (h.perks.echo && R() < .15 * h.perks.echo) later(.12, () => { if (!h.down && g.h === h) { attack(h, a, false); FX.num(h.x, 2.4, h.z, 'Echo', '#c06bff', 14) } }) } if (h.at >= 1) h.at = -1 }
    if (h.lvl >= 30) { h.xt -= dt; if (h.xt <= 0 && near(h.x, h.z, 9) && h.spin <= 0) { h.xt = 9; h.xc++; special(h, false) } }
    // Gefahren am Boden
    for (const z of A.hz) { if (hyp(z.x - h.x, z.z - h.z) > z.r) continue; if (z.k === 'lava' || z.k === 'pool') { h.slowT = Math.max(h.slowT, .1); z.tk = (z.tk || 0) - dt; if (z.tk <= 0) { z.tk = .6; hurt((z.k === 'lava' ? 9 : 6) * (1 + g.fl * .05), z.x, z.z) } } else if (z.up) hurt(12 * (1 + g.fl * .05), z.x, z.z) }
    procs(dt);
  }
  spinTick(h, dt, false); drawHero(h, dt, S.size) }
function spinTick(h, dt, vis) { if (!(h.spin > 0)) return; h.spin -= dt; h.sp = (h.sp || 0) - dt; if (h.sp <= 0) { h.sp = .17; FX.decal({m: 4, x: h.x, z: h.z, y: .8, r: 3.1 * (vis ? 1 : g.S.area), dir: R() * 6, h: 3.1, c: parseInt(h.def.col.slice(1), 16), life: .25, add: 1}); sfx('swing'); if (!vis) { const S = g.S; if (area(h.x, h.z, 3 * S.area, S.dmg * .75, {kn: 2.5})) FX.shake(.12) } } }
function drawHero(h, dt, size) { const m = h.m, v = hyp(h.vx, h.vz); if (h.ward > 0) { h.ward -= dt; for (let i = 0; i < 2; i++) { const a = g.T * 5 + i * 3.14; FX.spark(h.x + Math.sin(a) * .8, .5 + i * .8, h.z + Math.cos(a) * .8, 0xbfe4ff, .7, .3, 1) } } if (h.sk === 2 && !h.down && R() < dt * 14) FX.spark(h.x + (R() - .5) * .8, .3 + R() * 1.4, h.z + (R() - .5) * .8, R() < .5 ? 0x7fe8ff : 0xc88aff, .3, .6, 1); m.g.position.set(h.x, h.down ? .12 : h.jp ? Math.sin(h.jp.t * 3.1416) * 3 : g.arena && !g.arena.inside(h.x, h.z, -.2) ? 1.8 : 0, h.z); m.g.rotation.set(h.down ? -1.45 : 0, h.spin > 0 ? g.T * 17 : h.rot, 0); if (h.dgT > 0) { const u = 1 - h.dgT / .3; m.g.rotation.x = 0; m.g.position.y = Math.sin(u * 3.14) * .5; m.g.children[0].rotation.x = u * PI2; m.g.children[0].position.y = Math.sin(u * 3.14) * .3 } else { m.g.children[0].rotation.x = 0; m.g.children[0].position.y = 0 }
  animate(m, {t: g.T, spd: h.down ? 0 : cl(v / 5, 0, 1.25), atk: h.spin > 0 ? .5 : h.at, kind: h.def.kind, wind: .25, alt: h.alt}, dt); m.mesh.material = h.fl > 0 ? MAT.flash : h.inv > .5 && Math.sin(g.T * 30) > 0 ? MAT.elite : MAT.norm; m.g.scale.setScalar(size); if (h.def.id === 'mage' && R() < .3) FX.spark(h.x + (R() - .5) * .5, 1.5, h.z, 0xff7a1c, .3, .5, 2) }
function procs(dt) {
  const h = g.h, S = g.S, pk = h.perks; if (!g.foes.length) return;
  if (pk.meteor && (h.met -= dt) <= 0) { h.met = 5.5 - pk.meteor; const e = [...g.foes].sort((a, b) => b.hp - a.hp)[0]; meteor(e.x, e.z, S.dmg * 4, 2.3 * S.area) }
  if (pk.nova && (h.nov -= dt) <= 0) { h.nov = 6; const r = 4.4 * S.area; FX.decal({m: 3, x: h.x, z: h.z, r: r * 1.1, c: 0x9fe8ff, life: .5, add: 1, a: 1.4}); FX.burst(h.x, .5, h.z, 0xc8f4ff, 36, 11, .5, .5); sfx('frost'); area(h.x, h.z, r, S.dmg * 1.5 * pk.nova, {frost: 1, kn: 4, col: '#a8ecff'}) }
  if (pk.raven && (h.rav -= dt) <= 0) { h.rav = 1.5 / pk.raven; g.shots.push({n: 'raven', x: h.x, z: h.z, a: R() * 6, v: 10, hom: 8, t: 2.6, r: .5, dmg: S.dmg * .9, c: 0x9fb0ff, trail: 0x7a8aff}) }
}

// ---------- Schüsse, Zonen, Beute ----------
function orbitTick(dt) { const h = g.h, n = h.perks.orbit ? h.perks.orbit + 1 : 0; if (!n || h.down) return; h.orb += dt * 3.4; const r = 2.5 * g.S.area; for (let i = 0; i < n; i++) { const a = h.orb + i / n * PI2, x = h.x + Math.sin(a) * r, z = h.z + Math.cos(a) * r; FX.shot('axe', x, .9, z, g.T * 14 + i, 1, 0x9fd8ff); if (R() < .3) FX.spark(x, .9, z, 0x7fc8ff, .4, .25); for (const e of g.foes) if (hyp(e.x - x, e.z - z) < e.r + .45 && g.T > (e.oh || 0)) { e.oh = g.T + .4; hit(e, g.S.dmg * .7, {np: 1, x: h.x, z: h.z}) } } }
function shotsTick(dt) {
  for (const s of g.shots) { s.t -= dt; if (s.hom) { const e = near(s.x, s.z, 14, x => !s.hs?.has(x)); if (e) s.a += angD(s.a, Math.atan2(e.x - s.x, e.z - s.z)) * Math.min(1, dt * s.hom) } s.x += Math.sin(s.a) * s.v * dt; s.z += Math.cos(s.a) * s.v * dt;
    if (s.n === 'wave') { if ((s.w = (s.w || 0) - dt) <= 0) { s.w = .05; FX.decal({m: 4, x: s.x, z: s.z, y: .8, r: 1.3, dir: s.a, h: 1.1, c: s.c, life: .2, add: 1}) } } else FX.shot(s.n, s.x, 1, s.z, s.a, s.s || 1, s.c); if (s.trail && R() < dt * 45) FX.spark(s.x, 1, s.z, s.trail, s.boom ? .75 : .42, .28);
    let dead = s.t <= 0; if (!s.hom && (g.arena.obs.some(o => hyp(o.x - s.x, o.z - s.z) < o.r * .85) || !g.arena.shot(s.x, s.z))) dead = true;
    if (!dead || s.boom) for (const e of g.foes) if (e.born > .2 && !s.hs?.has(e) && hyp(e.x - s.x, e.z - s.z) < e.r + s.r) { if (s.boom) { dead = true; break } if (!s.vis) hit(e, s.dmg, {...s.ho, x: s.x - Math.sin(s.a), z: s.z - Math.cos(s.a), c: s.c}); (s.hs ||= new Set()).add(e); s.pierce = (s.pierce || 1) - 1; if (s.pierce <= 0) { dead = true; break } }
    if (dead) { s.dead = 1; if (s.boom) { FX.boom(s.x, s.z, s.boom, s.c); sfx('boom'); if (!s.vis) area(s.x, s.z, s.boom, s.dmg, {kn: 3}) } else FX.burst(s.x, 1, s.z, s.c, 4, 3, .35, .25) } } g.shots = g.shots.filter(s => !s.dead);
  const h = g.h; for (const s of g.esh) { s.t -= dt; s.x += s.vx * dt; s.z += s.vz * dt; FX.shot(s.o.n, s.x, .9, s.z, s.a, s.o.n === 'arrow' ? 1.25 : .5 + Math.sin(g.T * 20) * .05, s.o.c); if (s.o.n === 'orb' && R() < dt * 16) FX.spark(s.x, .9, s.z, s.o.c, .8, .3); if (!h.down && hyp(h.x - s.x, h.z - s.z) < s.o.r + .34 && h.dgT <= 0) { hurt(s.dmg, s.x, s.z); s.t = 0 } if (g.arena.obs.some(o => hyp(o.x - s.x, o.z - s.z) < o.r * .8) || !g.arena.shot(s.x, s.z)) s.t = 0; if (s.t <= 0) FX.burst(s.x, .9, s.z, s.o.c, 4, 2, .4, .25) } g.esh = g.esh.filter(s => s.t > 0);
  for (const z of g.zones) { z.t -= dt; if (z.t < .28 && !z.ping && z.dmg >= 18 && z.k < 4) { z.ping = 1; sfx('tap') } if (z.t <= 0) detonate(z) } g.zones = g.zones.filter(z => z.t > 0);
  for (const p of g.pools) { const d = hyp(h.x - p.x, h.z - p.z); if (p.wave) { p.r += p.v * dt; if (!p.hit && Math.abs(d - p.r) < .45) { if (h.dgT > 0) p.hit = 1; else { p.hit = 1; hurt(p.dmg, p.x, p.z) } } p.dead = p.r > p.max } else { p.t -= dt; p.dead = p.t <= 0; if (d < p.r) { h.slowT = Math.max(h.slowT || 0, SK[p.fx]?.slow ? .3 : .1); if ((p.tk = (p.tk || 0) - dt) <= 0) { p.tk = .6; hurt(p.dmg, p.x, p.z) } } } } g.pools = g.pools.filter(p => !p.dead);
  for (const f of g.falls) { f.t -= dt; const u = Math.max(0, f.t / f.l), blade = f.n === 'blade'; FX.shot(f.n, f.x + (blade ? 0 : u * 5), .6 + u * (blade ? 5 : 11), f.z - (blade ? 0 : u * 3), 0, f.s || 1.5, f.c); if (!blade) for (let i = 0; i < 2; i++) FX.spark(f.x + u * 5, .6 + u * 11, f.z - u * 3, f.c, 1.6, .35); if (f.t <= 0) f.f() } g.falls = g.falls.filter(f => f.t > 0);
  for (const t of g.turrets) { t.t -= dt; t.cd -= dt; t.y = Math.max(0, t.y - dt * 22); const e = near(t.x, t.z, 10); if (e) t.aim += angD(t.aim, Math.atan2(e.x - t.x, e.z - t.z)) * Math.min(1, dt * 14); t.m.g.position.set(t.x, t.y, t.z); t.m.g.scale.setScalar(Math.min(1, t.t * 4)); animate(t.m, {t: g.T, spd: 0, atk: -1, aim: t.aim}, dt); if (e && t.cd <= 0 && t.y <= 0) { t.cd = .19; t.k = !t.k; const a = t.aim, sd = t.k ? .2 : -.2; g.shots.push({n: 'orb', x: t.x + Math.sin(a) * .9 + Math.cos(a) * sd, z: t.z + Math.cos(a) * .9 - Math.sin(a) * sd, a: a + (R() - .5) * .1, v: 22, r: .32, t: 1, dmg: t.vis ? 0 : g.S.dmg * .95, vis: t.vis, c: 0x8ff0ff, s: [.14, .14, .6]}); sfx('rivet', .09); FX.burst(t.x + Math.sin(a), 1, t.z + Math.cos(a), 0x8ff0ff, 2, 3, .4, .1) } if (t.t <= 0) { FX.boom(t.x, t.z, 1.6, 0xff9a3a); giveModel(t.m) } } g.turrets = g.turrets.filter(t => t.t > 0);
  for (const l of g.late) { l.t -= dt; if (l.t <= 0) l.f() } g.late = g.late.filter(l => l.t > 0) }
function loot(x, z, n, v, sp = 4) { if (g.loot.length > 130) return; const a = R() * PI2, s = sp * (.4 + R() * .7); g.loot.push({n, v, x, z, y: .6, vx: Math.sin(a) * s, vz: Math.cos(a) * s, vy: 4 + R() * 4, t: 0, r: R() * 6}) }
function lootTick(dt) { const h = g.h; for (const l of g.loot) { l.t += dt; const d = hyp(h.x - l.x, h.z - l.z); if (l.t > .45 && !h.down && (l.mag || d < 2.6 + g.S.mag)) { l.mag = 1; l.v0 = (l.v0 || 4) + dt * 32; l.x += (h.x - l.x) / d * Math.min(d, l.v0 * dt); l.z += (h.z - l.z) / d * Math.min(d, l.v0 * dt); l.y += (.9 - l.y) * dt * 8 } else { l.vy -= 20 * dt; l.y += l.vy * dt; if (l.y < .3) { l.y = .3; l.vy = Math.abs(l.vy) > 2 ? -l.vy * .4 : 0; l.vx *= .5; l.vz *= .5 } l.x += l.vx * dt; l.z += l.vz * dt; g.arena.clamp(l, .3) }
    FX.shot(l.n, l.x, l.y + Math.sin(g.T * 4 + l.r) * .06, l.z, g.T * 3 + l.r, l.n === 'gem' ? [.24, .38, .24] : .42, l.n === 'gem' ? 0x3fe0ff : 0xff4a5a); if (R() < dt * 2) FX.spark(l.x, l.y, l.z, l.n === 'gem' ? 0x8ff0ff : 0xff8a9a, .5, .4); if (l.t > .45 && d < .6 && !h.down) { l.dead = 1; if (l.n === 'gem') { g.coins += l.v * g.S.gold * 4; sfx('coin'); FX.spark(h.x, 1.2, h.z, 0x8ff0ff, .7, .25); g.ui?.coin() } else { heal(g.S.hp * l.v); sfx('heal') } } } g.loot = g.loot.filter(l => !l.dead) }
function hzTick(dt) { for (const z of g.arena.hz) if (z.mesh) { const p = (g.ft + z.ph) % 4.4, warn = p > 3 && p < 3.6; z.up = p > 3.6 && p < 4.25; const ty = z.up ? 0 : warn ? -.86 + Math.sin(g.ft * 50) * .02 : -1.7; z.mesh.position.y += (ty - z.mesh.position.y) * Math.min(1, dt * (z.up ? 30 : 9)); if (z.up && !z.was) { if (hyp(z.x - g.h.x, z.z - g.h.z) < 9) sfx('swing', .3); FX.puff(z.x, .1, z.z, 0x8a8a90, 5, 2, .7) } z.was = z.up } }

// ---------- Gegner ----------
function kill(e, i) { // bei allen: Wirkung, Beute, Buffs
  g.foes.splice(i, 1); e.gone = 1; const q = g.dmgOut.get(e.id), mine = q && g.T - q.t < 1.2, h = g.h, S = g.S, pk = h.perks; g.dmgOut.delete(e.id); g.kills++; count('kill'); g.mkN = g.T - g.mkT < .8 ? g.mkN + 1 : 1; g.mkT = g.T; if (g.mkN === 4) count('multi'); if (g.mkN > 3 && g.mkN % 4 === 0 && g.ph === 'fight') g.ui?.multi(g.mkN); g.combo++; g.comboT = 3.5; if (g.combo % 10 === 0) g.ui?.combo(g.combo);
  FX.debris(e.x, .8, e.z, e.d.c, e.d.boss ? 40 : e.elite ? 16 : 8, e.d.boss ? 9 : 5); FX.burst(e.x, .9, e.z, e.d.boss ? e.d.c : 0xffd0a0, e.d.boss ? 60 : 10, e.d.boss ? 11 : 5, .6, .5); FX.puff(e.x, .4, e.z, 0x3a3444, 5, 2, 1); FX.decal({m: 3, x: e.x, z: e.z, r: 1.4 * e.sc, c: 0xffe0b0, life: .25, add: 1}); sfx('die'); e.dt = e.d.boss ? 1.6 : .4; g.dying.push(e);
  const n = e.d.boss ? 18 : e.elite ? 7 : R() < .55 ? 1 + (e.d.val > 2 ? 1 : 0) : 0; for (let k = 0; k < n; k++) loot(e.x, e.z, 'gem', Math.ceil(1 + (g.fl + g.tw * 5) * .1), e.d.boss ? 7 : 3.5); if (R() < (e.elite ? .6 : .045)) loot(e.x, e.z, 'heart', .14, 3);
  if (e.d.boss) { g.bossKills++; count('boss'); buzz([70, 60, 130]); FX.shake(1.1); FX.stop(.35); sfx('roar'); sfx('boom'); g.slow = 1.1; g.ui?.boss(null); if (g.host) for (const o of g.foes) o.hp = 0 }
  if (mine) { if (!(h.spin > 0)) h.ult = Math.min(1, h.ult + .02 * S.ult); if (pk.shard) for (let k = 0; k < 2 + 2 * pk.shard; k++) g.shots.push({n: 'orb', x: e.x, z: e.z, a: k / (2 + 2 * pk.shard) * PI2 + R(), v: 15, r: .3, t: .5, dmg: S.dmg * .6, c: 0xffe0a0, s: [.12, .12, .5]}); if (pk.soul && e.burnT > 0) { FX.boom(e.x, e.z, 2.6 * S.area, 0xff6a1c); area(e.x, e.z, 2.6 * S.area, S.dmg * 3, {np: 1, burn: 1}); sfx('boom') } } }
function foeDraw(e, dt) {
  const m = e.m, d = e.d; e.born += dt; e.fl = Math.max(0, e.fl - dt); const b = cl(e.born / (d.boss ? .9 : .5), 0, 1), back = 1 + Math.sin(b * 3.14) * .22; if (e.at >= 0) { e.at += dt / e.atl; if (e.at > 1.25) e.at = -1 } e.y += ((e.air ? (d.boss ? 7 : 1.8) : 0) - e.y) * Math.min(1, dt * 7);
  m.g.position.set(e.x, e.y - (1 - b) * 1.6, e.z); m.g.rotation.set(0, e.rot, 0); const sq = e.fl > 0 ? 1 + e.fl * 1.1 : 1; m.g.scale.set(e.sc * b * back * sq, e.sc * b * back / sq, e.sc * b * back * sq); animate(m, {t: g.T, spd: e.iceT > 0 ? 0 : cl(e.spd / 3, 0, 1.2), atk: e.at, kind: d.kind, wind: .62, fly: d.fly || e.air ? 1 : 0}, e.iceT > 0 ? 0 : dt);
  m.mesh.material = e.fl > 0 ? MAT.flash : e.iceT > 0 ? MAT.ice : e.rage ? MAT.rage : e.elite ? MAT.elite : e.burnT > 0 ? MAT.fire : e.slowT > 0 ? MAT.ice : MAT.norm; if (e.elite && R() < .2) FX.spark(e.x + (R() - .5), .2, e.z + (R() - .5), 0xffb02e, .5, .7, 4); if (e.rage && R() < .5) FX.spark(e.x + (R() - .5) * 2 * e.r, .5 + R() * 2, e.z + (R() - .5) * 2 * e.r, d.c, .8, .6, 4);
  if (e.burnT > 0) { e.burnT -= dt; e.bt = (e.bt || 0) - dt; if (R() < .3) FX.spark(e.x + (R() - .5) * e.r * 2, .5 + R(), e.z + (R() - .5) * e.r * 2, 0xff8a2a, .7, .45, 4); if (e.bt <= 0) { e.bt = .5; hit(e, e.burnD * .5, {soft: 1, kn: 0, col: '#ff9a4a'}); if (g.h.perks.burn && g.h.perks.frost && e.slowT > 0) { FX.burst(e.x, 1, e.z, 0xffffff, 8, 4, .5, .3); hit(e, g.S.dmg * .8, {soft: 1, np: 1, kn: 0, col: '#ffe0ff'}) } } } }
function dyingTick(dt) { for (const e of g.dying) { e.dt -= dt; const L = e.d.boss ? 1.6 : .4, u = 1 - e.dt / L; if (e.d.boss) { if (R() < .35) { const x = e.x + (R() - .5) * 3, z = e.z + (R() - .5) * 3; FX.boom(x, z, 1.4, e.d.c, 1 + R() * 2); sfx('boom', .12) } e.m.g.position.x = e.x + (R() - .5) * .15; e.m.mesh.material = R() < .5 ? MAT.flash : MAT.norm } else { e.x += e.kx * dt; e.z += e.kz * dt; e.m.g.position.set(e.x, Math.sin(u * 3.14) * .7, e.z); e.m.mesh.material = MAT.flash } e.m.g.rotation.x = -u * 1.4; const s = e.sc * (u > .6 ? (1 - u) * 2.5 : 1); e.m.g.scale.setScalar(Math.max(.01, s)); if (e.dt <= 0) giveModel(e.m) } g.dying = g.dying.filter(e => e.dt > 0) }

function foeAI(e, dt) { // nur Gastgeber
  e.slowT = Math.max(0, e.slowT - dt); e.iceT = Math.max(0, e.iceT - dt); e.kx *= Math.exp(-dt * 7); e.kz *= Math.exp(-dt * 7); e.x += e.kx * dt; e.z += e.kz * dt; const d = e.d, A = g.arena; if (e.iceT > 0) { A.clamp(e, e.r); return }
  let P = null, bd = 1e9; for (const p of alive()) { const l = hyp(p.x - e.x, p.z - e.z); if (l < bd) { bd = l; P = p } } e.spd = 0; if (!P || e.born < .5) return; const an = Math.atan2(P.x - e.x, P.z - e.z), slow = e.slowT > 0 ? .55 : 1; e.t -= dt;
  const go = (a, v) => { v *= slow; e.x += Math.sin(a) * v * dt; e.z += Math.cos(a) * v * dt; e.spd = v; e.rot += angD(e.rot, a) * Math.min(1, dt * 9) }, face = (k = 9) => e.rot += angD(e.rot, an) * Math.min(1, dt * k), swing = t => { e.ac++; e.at = 0; e.atl = t };
  if (d.boss) { bossAI(e, dt, P, bd, an, go, face); if (!e.air) A.clamp(e, e.r); return }
  // aus dem Weg der anderen gehen
  for (const o of g.foes) if (o !== e) { const dx = e.x - o.x, dz = e.z - o.z, l = hyp(dx, dz), m = (e.r + o.r) * 1.05; if (l < m && l > .01) { e.x += dx / l * (m - l) * .35; e.z += dz / l * (m - l) * .35 } }
  if (e.st === 'w') { if (e.dash && e.t < .22) { e.dash = 0; e.kx = Math.sin(e.da) * 30; e.kz = Math.cos(e.da) * 30 } if (e.t <= 0) { e.st = ''; e.t = d.cd * (.8 + R() * .5); if (d.ai === 'boom') { e.hp = 0; e.self = 1 } } A.clamp(e, e.r); return }
  if (e.st === 'j') { const J = e.jmp, u = 1 - e.t / J.T; if (u > .5) { const k = Math.min(1, (u - .5) * 2); e.x = J.x0 + (J.x1 - J.x0) * k; e.z = J.z0 + (J.z1 - J.z0) * k; e.air = k < 1 } if (e.t <= 0) { e.st = ''; e.air = false; e.t = d.cd } if (!e.air) A.clamp(e, e.r); return }
  const w = d.wind / (e.elite ? 1.1 : 1), atk = () => { e.st = 'w'; e.t = w; swing(w * 1.35); e.rot = an }, D = e.dmg, el = e.elite;
  // um Hindernisse herum
  const wp = A.way(e, P); let mv = wp ? Math.atan2(wp[0] - e.x, wp[1] - e.z) : an; for (const o of A.obs) { const dx = o.x - e.x, dz = o.z - e.z, l = hyp(dx, dz); if (l < o.r + e.r + .7) { const oa = Math.atan2(dx, dz), df = angD(oa, an); if (Math.abs(df) < 1.4) mv = oa + (df >= 0 ? 1.55 : -1.55) } }
  const hop = (T, rad) => { const t = {x: P.x, z: P.z}; A.clamp(t, e.r); atk(); e.st = 'j'; e.t = T; e.jmp = {x0: e.x, z0: e.z, x1: t.x, z1: t.z, T}; emit(1, t.x, t.z, rad * (el ? 1.25 : 1), T, 0, 0, D, 0) };
  if (d.id === 'gob' && e.t <= 0 && bd > 2.6 && bd < 6) hop(.85, 1.5);
  else if (d.ai === 'leap') { if (e.t <= 0 && bd < d.rng) hop(w, 2.7); else if (bd > 1.8) go(mv, d.spd); else face(4) }
  else if (d.ai === 'venom') { if (bd < d.rng && e.t <= 0) { atk(); emit(1, P.x, P.z, 1.5, w, 0, 0, D, 3); emit(6, P.x, P.z, 1.5, w, 0, 3.5, D * .35, 3); if (el) for (const s of [-2.6, 2.6]) { emit(1, P.x + s, P.z, 1.5, w + .2, 0, 0, D, 3) } } else if (bd > d.rng * .85) go(mv, d.spd); else if (bd < d.rng * .6) go(an + Math.PI + Math.sin(e.id) * .7, d.spd); else { go(an + 1.57 * (e.id % 2 ? 1 : -1), d.spd * .4); face() } }
  else if (d.ai === 'melee') { if (bd < d.rng && e.t <= 0) { atk(); emit(2, e.x, e.z, d.rng + .55, w, an, .75, D, 0) } else if (bd > d.rng * .8) go(mv + Math.sin(g.T * 2 + e.id) * .25, d.spd); else face() }
  else if (d.ai === 'slam') { if (bd < d.rng && e.t <= 0) { atk(); emit(1, e.x + Math.sin(an) * 1.5, e.z + Math.cos(an) * 1.5, 2.1 * (el ? 1.25 : 1), w * .84, 0, 0, D, 0); if (el) emit(4, e.x + Math.sin(an) * 1.5, e.z + Math.cos(an) * 1.5, 6, w, 0, 6, D * .6, 0) } else if (bd > 1.6) go(mv, d.spd); else face(4) }
  else if (d.ai === 'boom') { if (bd < d.rng) { atk(); emit(1, e.x, e.z, 2.4 * (el ? 1.4 : 1), w, 0, 0, D, 7) } else go(mv + Math.sin(g.T * 5 + e.id) * .4, d.spd) }
  else if (d.ai === 'dash') { if (bd < d.rng && e.t <= 0) { atk(); e.dash = 1; e.da = an; emit(3, e.x, e.z, 5, w * .75, an, .65, D, 2) } else go(bd < 3.4 ? an + 2 : mv + Math.sin(e.id) * .7, d.spd * (e.t > 0 ? .75 : 1)) }
  else { // Fernkämpfer halten Abstand
    if (bd < d.rng && e.t <= 0) { atk(); if (d.ai === 'shoot') emit(5, e.x, e.z, el ? 3 : 1, w, an, el ? .5 : 0, D, 0); if (d.ai === 'fan') emit(5, e.x, e.z, el ? 7 : 3, w, an, el ? 1.5 : .6, D, 4); if (d.ai === 'cast') { emit(1, P.x, P.z, 1.7, w, 0, 0, D, 6); if (el) for (let i = 0; i < 2; i++) emit(1, P.x + (R() - .5) * 5, P.z + (R() - .5) * 5, 1.5, w + .25, 0, 0, D, 6); if (++e.nc % 3 === 0) e.tp = 1 } }
    else if (e.tp && e.t < d.cd * .6) { e.tp = 0; const [x, z] = A.spot(.8); emit(7, e.x, e.z, 1.2, .1, 0, 0, 0, 0); e.x = x; e.z = z; e.born = .1; emit(7, x, z, 1.2, .1, 0, 0, 0, 0) } else if (bd > d.rng * .8) go(mv, d.spd); else if (bd < d.rng * .5) go(an + Math.PI + Math.sin(e.id) * .6, d.spd * .8); else { go(an + 1.57 * (e.id % 2 ? 1 : -1), d.spd * .45); face() } }
  A.clamp(e, e.r) }

// ---------- Bosse: Muster aus zeitversetzten Angriffen ----------
const BOSS = {
  king: [
    (b, P, an, q) => { for (let i = 0; i < (b.rage ? 3 : 2); i++) q(i * .75, () => { const a = aim(b, P()); b.rot = a; b.sw(1.05); emit(2, b.x, b.z, 5.2, .8, a, 1.15, b.dmg, 1); b.kx = Math.sin(a) * 9; b.kz = Math.cos(a) * 9 }); return 3 },
    (b, P, an, q) => { b.sw(1.2); for (let k = 0; k < (b.rage ? 3 : 2); k++) q(k * .55, () => { const a = aim(b, P()); for (let i = -1; i <= 1; i++) emit(3, b.x, b.z, 14, 1, a + i * .42, .7, b.dmg, 1) }); return 2.9 },
    (b, P, an, q) => { b.sw(1.4); for (let k = 0; k < (b.rage ? 4 : 2); k++) q(.5 + k * .5, () => emit(5, b.x, b.z, 14, .3, k * .22, 6.28, b.dmg * .7, 1)); return 2.8 },
    (b, P, an, q) => { b.sw(1.3); for (let i = 0; i < 4; i++) q(.4 + i * .1, () => sum('bones', b.x + Math.sin(i * 1.57 + .8) * 3, b.z + Math.cos(i * 1.57 + .8) * 3)); return 2.2 },
    (b, P, an, q) => { leap(b, P, q, 3.2, 1); if (b.rage) q(1.7, () => emit(4, b.x, b.z, 13, .1, 0, 7, b.dmg * .8, 1)); return 3 }],
  frost: [
    (b, P, an, q) => { b.sw(1.35); const x = b.x + Math.sin(an) * 2.4, z = b.z + Math.cos(an) * 2.4; emit(1, x, z, 3.1, .95, 0, 0, b.dmg * 1.2, 2); for (let i = 0; i < (b.rage ? 3 : 1); i++) emit(4, x, z, 14, 1 + i * .5, 0, 6.5, b.dmg * .8, 2); return 3.1 },
    (b, P, an, q) => { b.sw(1.5); for (let i = 0; i < (b.rage ? 16 : 10); i++) q(.2 + i * .16, () => { const p = P(), [x, z] = i % 3 ? g.arena.spot(1) : [p.x, p.z]; emit(1, x, z, 1.5, 1, 0, 0, b.dmg * .8, 2) }); return 3.4 },
    (b, P, an, q) => { b.sw(1.3); emit(2, b.x, b.z, 8, 1, an, .62, b.dmg, 2); if (b.rage) q(.55, () => { const a = aim(b, P()); emit(2, b.x, b.z, 8, .9, a, .62, b.dmg, 2) }); return 2.7 },
    (b, P, an, q) => { for (let k = 0; k < (b.rage ? 3 : 1); k++) q(k * 1.05, () => { const a = aim(b, P()); b.rot = a; b.sw(1); emit(3, b.x, b.z, 9, .75, a, 1.35, b.dmg, 2); q.at(.72, () => { b.kx = Math.sin(a) * 58; b.kz = Math.cos(a) * 58 }) }); return b.rage ? 4.2 : 2.3 },
    (b, P, an, q) => { b.sw(1.3); for (let i = 0; i < 2; i++) sum('wolf', b.x + (i ? 3 : -3), b.z); for (let i = 0; i < 3; i++) { const [x, z] = g.arena.spot(2); emit(6, x, z, 1.9, 1, 0, 7, b.dmg * .4, 2) } return 2.3 }],
  weaver: [
    (b, P, an, q) => { for (let k = 0; k < (b.rage ? 3 : 1); k++) q(k * 1.75, () => leap(b, P, q, 2.7, 3)); return b.rage ? 6 : 2.7 },
    (b, P, an, q) => { b.sw(1); for (let k = 0; k < 3; k++) q(k * .4, () => emit(5, b.x, b.z, b.rage ? 9 : 6, .4, aim(b, P()), 1.5, b.dmg * .7, 3)); return 2.6 },
    (b, P, an, q) => { b.sw(1); const p = P(); emit(6, p.x, p.z, 2.1, .95, 0, 6, b.dmg * .4, 3); for (let i = 0; i < (b.rage ? 5 : 3); i++) { const [x, z] = g.arena.spot(2); emit(6, x, z, 1.9, 1.1, 0, 6, b.dmg * .4, 3) } return 2.1 },
    (b, P, an, q) => { b.sw(1.3); for (let k = 0; k < (b.rage ? 3 : 2); k++) q(k * .85, () => { for (let i = 0; i < 8; i++) emit(3, b.x, b.z, 13, 1, i * .7854 + k * .39, .55, b.dmg, 3) }); return b.rage ? 4 : 3.2 },
    (b, P, an, q) => { b.sw(1.2); for (let i = 0; i < 6; i++) q(.2 + i * .1, () => sum('spid', b.x + Math.sin(i * 1.05) * 2.2, b.z + Math.cos(i * 1.05) * 2.2)); return 2 }],
  wyrm: [
    (b, P, an, q) => { b.sw(2.4); const s = R() < .5 ? 1 : -1; for (let k = 0; k < (b.rage ? 7 : 5); k++) emit(2, b.x, b.z, 8.5, .9 + k * .26, an + s * (k - 2.5) * .42, .34, b.dmg, 4); return 3.5 },
    (b, P, an, q) => { b.air = 1; for (let k = 0; k < (b.rage ? 4 : 3); k++) q(.5 + k * .85, () => { const p = P(), a = R() * 6.28; emit(3, cl(p.x - Math.sin(a) * 9, -19, 19), cl(p.z - Math.cos(a) * 9, -19, 19), 18, 1, a, 1.35, b.dmg * 1.1, 4); q.at(.95, () => { b.x = cl(p.x - Math.sin(a) * 9, -11, 11); b.z = cl(p.z - Math.cos(a) * 9, -10, 10); b.rot = a; b.kx = Math.sin(a) * 70; b.kz = Math.cos(a) * 70 }) }); const T0 = b.rage ? 4.6 : 3.8; q(T0, () => { const p = P(); b.x = p.x; b.z = p.z; g.arena.clamp(b, b.r); emit(1, b.x, b.z, 3.3, .8, 0, 0, b.dmg * 1.2, 4); q.at(.6, () => b.air = 0) }); return T0 + 2 },
    (b, P, an, q) => { b.sw(1); for (let k = 0; k < (b.rage ? 4 : 3); k++) q(k * .42, () => emit(5, b.x, b.z, 5, .45, aim(b, P()), 1, b.dmg * .8, 4)); return 2.6 },
    (b, P, an, q) => { b.sw(1.1); emit(2, b.x, b.z, 4.8, .8, an + Math.PI, 1.3, b.dmg, 0); emit(4, b.x, b.z, 12, 1, 0, 7, b.dmg * .7, 4); q(.5, () => b.spinA = 6.28); return 2.4 },
    (b, P, an, q) => { b.sw(1.6); for (let i = 0; i < (b.rage ? 14 : 8); i++) q(.2 + i * .17, () => { const p = P(), [x, z] = i % 3 ? g.arena.spot(1) : [p.x, p.z]; emit(1, x, z, 1.7, 1.05, 0, 0, b.dmg, 4); if (b.rage && i % 4 === 0) emit(6, x, z, 1.5, 1.1, 0, 5, b.dmg * .4, 4) }); return 3.6 }],
  golem: [
    (b, P, an, q) => { b.sw(2); const s = R() < .5 ? 1 : -1, n = b.rage ? 4 : 3; for (let k = 0; k < (b.rage ? 9 : 7); k++) q(k * .33, () => { for (let i = 0; i < n; i++) emit(3, b.x, b.z, 14, .8, an + i / n * 6.283 + s * k * .2, .5, b.dmg, 5) }); return 4.2 },
    (b, P, an, q) => { b.sw(1.5); for (let k = 0; k < (b.rage ? 26 : 18); k++) q(.3 + k * .11, () => emit(5, b.x, b.z, b.rage ? 3 : 2, .1, k * .37, 6.28, b.dmg * .7, 5)); return 4 },
    (b, P, an, q) => { b.sw(1.2); const o = R() < .5 ? 0 : 1; for (const f of [0, 1]) q(f * .95, () => { for (let x = -2; x <= 2; x++) for (let z = -2; z <= 2; z++) if ((x + z + 10 + o + f) % 2 === 0 && g.arena.inside(x * 4, z * 4, -1)) emit(1, x * 4, z * 4, 2.35, 1.15, 0, 0, b.dmg, 5) }); return 3.6 },
    (b, P, an, q) => { b.sw(1.4); for (let i = 0; i < (b.rage ? 4 : 2); i++) emit(4, b.x, b.z, 14, .9 + i * .55, 0, 6.5, b.dmg * .8, 5); emit(1, b.x, b.z, 3.2, .9, 0, 0, b.dmg * 1.3, 5); return 3.4 },
    (b, P, an, q) => { b.sw(1.2); for (let i = 0; i < 3; i++) sum(['cult', 'whelp', 'spid'][i], b.x + Math.sin(i * 2.09) * 3, b.z + Math.cos(i * 2.09) * 3); return 2 }],
};
const aim = (b, p) => Math.atan2(p.x - b.x, p.z - b.z), sum = (id, x, z) => { if (g.foes.length < 9 + nPl() * 2) { const o = {x, z}; g.arena.clamp(o, .6); addFoe(F[id], o.x, o.z) } };
function leap(b, P, q, r, fx) { b.air = 1; q.at(.55, () => { const p = P(), o = {x: p.x, z: p.z}; g.arena.clamp(o, b.r); emit(1, o.x, o.z, r, .95, 0, 0, b.dmg * 1.2, fx); q.at(.35, () => { b.x = o.x; b.z = o.z }); q.at(.72, () => { b.air = 0; b.sw(.8) }) }) }
function bossAI(e, dt, P, bd, an, go, face) {
  e.sw ||= t => { e.ac++; e.at = 0; e.atl = t }; if (!e.rage && e.hp < e.max * (g.fl === 15 || g.tw > 2 ? .8 : .5) && !e.air) { e.rage = 1; e.q.length = 0; e.t = 1.6; emit(8, e.x, e.z, 0, 0, 0, 0, 0, 0); e.sw(1.4) }
  for (const k of [...e.q]) if ((k.t -= dt) <= 0) { e.q.splice(e.q.indexOf(k), 1); k.f() }
  if (e.spinA > 0) { const s = Math.min(e.spinA, dt * 14); e.spinA -= s; e.rot += s } if (e.busy > 0) { e.busy -= dt; return }
  if (e.t > 0) { if (bd > e.r + 1.6) go(an, e.d.spd * (e.rage ? 1.3 : 1)); else face(5); return }
  const l = BOSS[e.d.id]; let k; do k = R() * l.length | 0; while (k === e.lp); e.lp = k; const T0 = P, tgt = () => { const a = alive(); return a.length ? a[R() * a.length | 0] : T0 }, q = (t, f) => e.q.push({t: Math.max(.001, t), f}); q.at = q; e.rot = an; e.busy = l[k](e, tgt, an, q) - (e.rage ? .5 : 0); e.t = e.rage ? .4 : .9 }

// ---------- Netz ----------
let sendT = 0;
function netTick(dt) {
  const n = g.net, h = g.h; if (!n) return; const ps = n.peers(), S = g.S;
  const hp = g.host ? null : ps.find(p => p.id === g.hostId);
  for (const p of ps) { if (!g.pl.includes(p.id) || !p.p) continue; let m = g.mates.get(p.id); if (!m) { const def = HEROES[p.hero]; m = {id: p.id, name: p.name, def, i: p.hero, lv: p.lv, x: p.p[0], z: p.p[1], rot: 0, vx: 0, vz: 0, at: -1, atl: .4, n: 0, spin: 0, dgT: 0, ac: p.p[6], uc: p.p[7], dc: p.p[8], xc: p.p[9], sc: p.p[10], sk: p.sk, m: takeModel(skinned(def, p.sk), g.scene), seen: new Map()}; m.ring = matRing(m); g.mates.set(p.id, m); g.ui?.mates() }
    m.age = p.age; m.stale = p.age > 4000; m.pk = p.pk; [m.tx, m.tz, m.tr, m.hp, m.max] = p.p; const d = !!p.p[5]; if (d !== m.down) { m.down = d; g.ui?.mates(); if (d) FX.num(m.x, 2.4, m.z, m.name + ' liegt am Boden', '#ff8a7a', 17, {l: 2}) }
    if (p.p[6] !== m.ac) { m.ac = p.p[6]; m.at = 0; m.atl = Math.min(.55, .95 / m.def.as); m.alt = !m.alt; m.fired = 0 } if (p.p[7] !== m.uc) { m.uc = p.p[7]; doUlt(m, true) } if (p.p[8] !== m.dc) { m.dc = p.p[8]; m.dgT = .3 } if (p.p[9] !== m.xc) { m.xc = p.p[9]; special(m, true) } if (p.p[10] !== m.sc) { m.sc = p.p[10]; doSkill(m, true) }
    if (g.host) for (const [id, q] of decDmg(p.D)) { const o = m.seen.get(id) || {d: 0, s: 0, f: 0}; const e = g.foes.find(x => x.id === id); if (e) { const dd = q.d - o.d; if (dd > 0) { e.hp -= dd; e.fl = .08; e.t0 = g.T; const a = Math.atan2(e.x - m.x, e.z - m.z), kn = e.d.boss || dd < e.max * .02 ? 0 : 2.4 / (e.d.val > 2.5 ? 2.5 : 1); e.kx += Math.sin(a) * kn; e.kz += Math.cos(a) * kn } if (q.s > o.s) e.slowT = 2; if (q.f > o.f && !e.d.boss) e.iceT = 1.5; m.seen.set(id, {d: Math.max(o.d, q.d), s: q.s, f: q.f}) } } }
  for (const [id, m] of g.mates) { if (!ps.some(p => p.id === id && g.pl.includes(id)) || m.age > 20000) { dropMate(m); g.mates.delete(id); g.ui?.mates(); g.ui?.toast(m.name + ' hat den Turm verlassen') } }
  if (!g.host) { if (!hp || hp.age > 4000) { g.lost += dt; g.ui?.lost(g.lost); if (g.lost > 10) { g.lost = 0; g.hostGone = 1; setPh('over') } } else { if (g.lost) { g.lost = 0; g.ui?.lost(0) } guestSync(Net.hostState(hp.s)) } }
  sendT -= dt; if (sendT <= 0) { sendT = .05; for (const id of g.dmgOut.keys()) if (!g.foes.some(e => e.id === id)) g.dmgOut.delete(id); while (g.ev.length && (g.T * 100 - g.ev[0][2] > 130 || g.ev.length > 40)) g.ev.shift();
    const o = {c: g.host ? 'h' : 'g', n: g.name, h: h.i, lv: h.lvl, sk: h.sk, rn: g.rn, pk: g.picked, p: [r2(h.x), r2(h.z), r2(((h.rot % PI2) + PI2) % PI2), Math.round(h.hp), S.hp, h.down ? 1 : 0, h.ac, h.uc, h.dc, h.xc, h.sc]};
    if (g.host) Object.assign(o, {ph: g.ph, sd: g.seed, tw: g.tw, fl: g.fl, wv: g.wv, ws: g.ws, gw: g.gw, ft: r2(g.ft), T: r2(g.T), tl: Math.ceil(g.tl || 0), pl: g.pl, E: encFoes(g.foes), V: g.ev.slice()}); else o.D = encDmg(g.dmgOut); n.send(o) } }
function guestSync(s) { // Stand des Gastgebers übernehmen
  if (s.rn !== g.rn) return; if (s.fl !== g.fl || !g.arena) { g.fl = s.fl; g.wv = s.wv; g.ws = s.ws; g.gw = s.gw; enterFloor(); if (g.evSeen === 0) g.evSeen = s.V.length ? s.V[0][0] - 1 : 0; setPh(s.ph === 'travel' ? 'fight' : s.ph) } const nw = s.gw !== g.gw; g.wv = s.wv; g.ws = s.ws; g.gw = s.gw; g.tl = s.tl; g.T += cl(s.T - g.T, -1, 1) * .1; if (Math.abs(s.T - g.T) > 1) g.T = s.T; if (Math.abs(s.ft - g.ft) > .3) g.ft = s.ft;
  if (s.E) { const ids = new Set(); for (const q of s.E) { ids.add(q.id); let e = g.foes.find(x => x.id === q.id); if (e && e.type !== q.type) { giveModel(e.m); g.foes.splice(g.foes.indexOf(e), 1); e = null } if (!e) { e = mkFoe({id: q.id, type: q.type, x: q.x, z: q.z, rot: q.rot, elite: q.fl & 1, ac: q.ac, hp: q.hp * 1000, max: 1000}); if (e.d.boss) g.ui?.boss(e) } if (q.hp * 1000 < e.hp - 2) e.fl = Math.max(e.fl, .07); e.hp = q.hp * 1000; e.tx = q.x; e.tz = q.z; e.tr = q.rot; e.slowT = q.fl & 2 ? .5 : 0; e.iceT = q.fl & 4 ? .3 : 0; e.air = q.fl & 8 ? 1 : 0; e.rage = q.fl & 16 ? 1 : 0; if (q.ac !== (e.ac & 63)) { e.ac = q.ac; e.at = 0; e.atl = e.d.boss ? 1.3 : e.d.wind * 1.3 } }
    for (let i = g.foes.length - 1; i >= 0; i--) if (!ids.has(g.foes[i].id)) kill(g.foes[i], i) }
  for (const v of s.V) if (v[0] > g.evSeen) { g.evSeen = v[0]; const age = s.T - v[2] / 100; if (age < 2) applyEv(v, Math.max(0, age)) }
  if (s.ph !== g.ph || nw) { const was = g.ph; if ((s.ph === 'clear' || s.ph === 'pick') && was === 'fight') waveClear(); setPh(s.ph) } if (g.ph !== 'pick' && g.ui.picking()) g.ui.autoPick() }
const matRing = m => FX.decal({m: 5, x: m.x, z: m.z, r: .9, c: m.def.col, life: 1e9, a: .5, add: 1});
function matesTick(dt) { for (const m of g.mates.values()) { if (m.tx === undefined) continue; const k = 1 - Math.exp(-dt * 12), ox = m.x, oz = m.z; if (hyp(m.tx - m.x, m.tz - m.z) > 6) { m.x = m.tx; m.z = m.tz } m.x += (m.tx - m.x) * k; m.z += (m.tz - m.z) * k; m.rot += angD(m.rot, m.tr) * k; m.vx = dt ? (m.x - ox) / dt : 0; m.vz = dt ? (m.z - oz) / dt : 0; m.ring.d.position.x = m.x; m.ring.d.position.z = m.z; m.dgT = Math.max(0, m.dgT - dt); if (m.at >= 0) { m.at += dt / m.atl; if (!m.fired && m.at > .27) { m.fired = 1; attack(m, m.rot, true) } if (m.at >= 1) m.at = -1 } spinTick(m, dt, true); drawHero(m, dt, 1) } }

// ---------- ein Schritt ----------
export function step(dt) {
  if (!g.on || g.paused) return; if (g.slow > 0) { g.slow -= dt; dt *= .4 } g.T += dt; g.ft += dt; g.pt += dt; netTick(dt); if (!g.on || !g.arena) return; if (g.host) hostFlow(dt); if (!g.arena || g.ph === 'over') { if (g.arena) { matesTick(dt); foeLoop(dt, true); drawHero(g.h, dt, g.S.size) } return }
  if (g.ph === 'pick' && g.picked < g.gw && g.ui.free()) g.ui.pick(offer(3, g.arena.boss ? 2 : 0));
  hzTick(dt); heroTick(dt); matesTick(dt); foeLoop(dt); orbitTick(dt); shotsTick(dt); lootTick(dt); chestTick(dt) }
function foeLoop(dt, idle) { for (const e of g.foes) { if (idle) e.spd = 0; else if (g.host) foeAI(e, dt); else { const k = 1 - Math.exp(-dt * 11), ox = e.x, oz = e.z; e.x += ((e.tx ?? e.x) - e.x) * k; e.z += ((e.tz ?? e.z) - e.z) * k; e.rot += angD(e.rot, e.tr ?? e.rot) * k; e.spd = dt ? hyp(e.x - ox, e.z - oz) / dt : 0 } foeDraw(e, dt) } if (g.host && !idle) for (let i = g.foes.length - 1; i >= 0; i--) { const e = g.foes[i]; if (e && e.hp <= 0) kill(e, i) } dyingTick(dt) }
