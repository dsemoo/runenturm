// Belohnungen: Shop, Tagesgeschenk, Aufgaben, Erfolge, Ruhmesweg, Truhen. Reine Logik ohne Oberfläche (rewards_test.mjs).
import {HEROES, PERKS, META, metaCost, level, xpAt, rngOf} from './data.js';
import {roll as teile} from './gear.js';
import {ROLES} from './roles.js';
export const SLOT = 12e5; // Heldenangebote wechseln alle 20 Minuten
export const dayOf = t => { const d = new Date(t); return d.getFullYear() * 1e4 + (d.getMonth() + 1) * 100 + d.getDate() };
export const weekOf = t => { const d = new Date(t); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() - (d.getDay() + 6) % 7); return dayOf(d) }; // Montag der Woche
export const midnight = t => { const d = new Date(t); d.setHours(24, 0, 0, 0); return +d };
const r10 = v => Math.round(v / 10) * 10, HI = Object.fromEntries(HEROES.map((h, i) => [h.id, i]));
export const lvPrice = l => r10(120 + 55 * l ** 1.25);
const shuffle = (l, r) => { l = [...l]; for (let i = l.length - 1; i > 0; i--) { const j = r() * (i + 1) | 0; [l[i], l[j]] = [l[j], l[i]] } return l };

// ---------- Truhen: immer Splitter und Erfahrung, mit Glück mehr. Die Chancen stehen offen im Menü. ----------
export const CHEST = [
  {n: 'Wooden Chest', c: '#c98a4a', g: [80, 180], x: [60, 120], k: 1, rune: .1, hero: 0},
  {n: 'Silver Chest', c: '#b8d0ea', g: [220, 420], x: [150, 300], k: 2, rune: .25, hero: .03},
  {n: 'Golden Chest', c: '#ffc23a', g: [600, 1000], x: [400, 700], k: 3, rune: .5, hero: .1},
  {n: 'Legendary Chest', c: '#c77bff', g: [1600, 2700], x: [1100, 1800], k: 3, rune: 1, hero: .35},
];
const give = { // Belohnung anwenden: ['c', Splitter] ['x', Held, XP] ['r', Rune] ['h', Held] ['t', Truhe]
  c: (S, v) => { S.coins += v }, x: (S, h, v) => { S.xp[h] = Math.min(xpAt(50), S.xp[h] + v) }, r: (S, m) => { S.up[m]++ }, h: (S, h) => { if (!S.own.includes(h)) S.own.push(h) }, t: (S, i) => { S.ch[i]++ } };
export const grant = (S, w) => give[w[0]](S, ...w.slice(1));
export function openChest(S, i, r = Math.random) {
  if (!S.ch[i]) return null; S.ch[i]--; const neu = teile(S, i, r); const c = CHEST[i], out = [], roll = ([a, b]) => a + r() * (b - a); out.push(['c', r10(roll(c.g))]);
  for (const h of shuffle(S.own.filter(h => level(S.xp[h]) < 50), r).slice(0, c.k)) out.push(['x', h, r10(roll(c.x) / c.k)]);
  const m = META.filter(m => m.c < 200 && S.up[m.id] < m.max); if (m.length && r() < c.rune) out.push(['r', m[r() * m.length | 0].id]);
  const no = HEROES.filter(h => !S.own.includes(h.id)); if (no.length && r() < c.hero) out.push(['h', no.sort((a, b) => a.price - b.price)[r() * Math.min(4, no.length) | 0].id]);
  for (const w of out) grant(S, w); out.splice(1, 0, ...neu.map(id => ['g', id, S.gear[id][0] === 1 && !S.gear[id][1] ? 1 : 0])); return out }

// ---------- Shop ---------- Angebot: {k: 'l' Stufen | 'u' Held | 'r' Rune | 'g' Geschenk, id, n, p Preis, w alter Preis, b gekauft}
const heroDeal = (S, h, n, off) => { const l = level(S.xp[h.id]); if (!S.own.includes(h.id)) return {k: 'u', id: h.id, n: 1, w: h.price, p: r10(h.price * (1 - off)), b: 0};
  n = Math.min(n, 50 - l); let w = 0; for (let i = 0; i < n; i++) w += lvPrice(l + i); return {k: 'l', id: h.id, n, w, p: r10(w * (1 - off)), b: 0} };
export function shop(S, t) { const s = Math.floor(t / SLOT); if (S.shop.t === s && S.shop.o.length) return S.shop.o;
  const r = rngOf(s * 7919 + 5), d = dayShop(S, t)[1].id, l = shuffle(HEROES, r).filter(h => h.id !== d), own = l.filter(h => S.own.includes(h.id) && level(S.xp[h.id]) < 50), no = l.filter(h => !S.own.includes(h.id)), a = [...own.slice(0, no.length ? 2 : 4), ...no]; for (const h of own.slice(2)) if (!a.includes(h)) a.push(h);
  S.shop = {t: s, o: a.slice(0, 4).map((h, i) => heroDeal(S, h, [1, 1, 2, 3][r() * 4 | 0], S.own.includes(h.id) ? [0, .1, .2, .3, .5][r() * 5 | 0] : [.1, .15, .2, .3][r() * 4 | 0]))}; return S.shop.o }
export function dayShop(S, t) { const d = dayOf(t); if (S.ds.d === d) return S.ds.o; const r = rngOf(d * 31 + 7), l = shuffle(HEROES, r), h = l.find(h => !S.own.includes(h.id)) && r() < .5 ? l.find(h => !S.own.includes(h.id)) : l.find(h => S.own.includes(h.id) && level(S.xp[h.id]) < 50) || l[0], ms = shuffle(META.filter(m => S.up[m.id] < m.max), r), o = [{k: 'g', id: '', n: r10(120 + r() * 220), p: 0, w: 0, b: 0}, heroDeal(S, h, 3, .4)];
  for (const m of ms.slice(0, 2)) { const c = metaCost(m, S.up[m.id]); o.push({k: 'r', id: m.id, n: 1, w: c, p: Math.max(5, r10(c * .5)), b: 0}) } S.ds = {d, o}; return o }
export function buy(S, o) { if (o.b || S.coins < o.p) return false; if ((o.k === 'l' || o.k === 'u') && S.own.includes(o.id) !== (o.k === 'l')) return false; // auch aus einer Truhe schon bekommen
  S.coins -= o.p; o.b = 1; if (o.k === 'l') S.xp[o.id] = Math.max(S.xp[o.id], xpAt(Math.min(50, level(S.xp[o.id]) + o.n))); if (o.k === 'u') grant(S, ['h', o.id]); if (o.k === 'r') S.up[o.id] = Math.min(META.find(m => m.id === o.id).max, S.up[o.id] + 1); if (o.k === 'g') S.coins += o.n; return true }

// ---------- Tagesgeschenk: sieben Stationen. Ein verpasster Tag wirft nicht zurück. ----------
export const DAYS = [['c', 200], ['t', 0], ['c', 400], ['t', 1], ['c', 700], ['t', 1], ['t', 2]];
export const dayReady = (S, t) => dayOf(t) > S.day.d;
export function claimDay(S, t) { if (!dayReady(S, t)) return null; const w = DAYS[S.day.i % 7]; S.day = {d: dayOf(t), i: S.day.i + 1}; grant(S, w); return w }

// ---------- Aufgaben ----------
const RL = Object.keys(ROLES);
const Q = { // Zähler: [leicht, mittel, schwer, Woche], Text
  kill: [[60, 120, 220, 900], n => `Besiege ${n} Gegner`], boss: [[1, 2, 3, 12], n => n > 1 ? `Besiege ${n} Bosse` : 'Besiege einen Boss'], floor: [[6, 12, 22, 80], n => `Schaffe ${n} Ebenen`],
  skill: [[20, 40, 70, 300], n => `Nutze ${n}-mal deine zweite Attacke`], ult: [[5, 10, 16, 70], n => `Zünde ${n}-mal deine Ultimate`], rune: [[6, 14, 24, 90], n => `Wähle ${n} Runen-Karten`],
  perf: [[1, 2, 4, 15], n => n > 1 ? `Schaffe ${n} Ebenen ohne Treffer` : 'Schaffe eine Ebene ohne Treffer'], multi: [[3, 8, 15, 60], n => `Besiege ${n}-mal vier Gegner auf einmal`],
  ...Object.fromEntries(RL.map(r => ['r_' + r, [[4, 8, 14, 50], n => `Schaffe ${n} Ebenen als ${ROLES[r].n}`]])) };
const PAY = [['c', 180], ['c', 320], ['t', 1], ['t', 2]];
export function quests(S, t) { const d = dayOf(t), w = weekOf(t);
  if (S.q.d !== d) { const r = rngOf(d * 17 + 3), l = shuffle(Object.keys(Q), r).slice(0, 3); S.q = {d, l: l.map((k, i) => ({k, n: Q[k][0][i], v: 0, c: 0, i})), all: 0} }
  if (S.wk.d !== w) { const r = rngOf(w * 13 + 1), k = ['kill', 'boss', 'floor', 'rune', 'ult'][r() * 5 | 0]; S.wk = {d: w, l: [{k, n: Q[k][0][3], v: 0, c: 0, i: 3}]} }
  return [...S.q.l, ...S.wk.l] }
export const qText = q => Q[q.k][1](q.n), qPay = q => PAY[q.i], qDone = q => q.v >= q.n;
export function claimQuest(S, q) { if (!qDone(q) || q.c) return null; q.c = 1; grant(S, PAY[q.i]); if (!S.q.all && S.q.l.every(q => q.c)) { S.q.all = 1; grant(S, ['t', 1]) } return PAY[q.i] }
// Fortschritt aus einem Lauf: {kill: 3, floor: 1, …}
export function track(S, d, t) { quests(S, t); for (const k in d) { if (!d[k]) continue; S.st[k] = (S.st[k] || 0) + d[k]; for (const q of [...S.q.l, ...S.wk.l]) if (q.k === k) q.v = Math.min(q.n, q.v + d[k]) } }

// ---------- Erfolge ----------
export const ACH = [
  ['kill', 'Reaper', n => `Besiege ${n} Gegner`, [100, 1000, 5000, 20000]], ['boss', 'Kingslayer', n => `Besiege ${n} Bosse`, [3, 20, 75, 250]], ['floor', 'Stair Climber', n => `Schaffe ${n} Ebenen`, [15, 100, 400, 1500]],
  ['win', 'Tower Conqueror', n => `Bezwinge ${n}-mal einen Turm`, [1, 5, 15, 50]], ['perf', 'Untouchable', n => `Schaffe ${n} Ebenen ohne Treffer`, [3, 25, 100, 400]], ['multi', 'Thunderstorm', n => `Besiege ${n}-mal vier Gegner auf einmal`, [10, 80, 300, 1000]],
  ['ult', 'Unleashed', n => `Zünde ${n} Ultimates`, [20, 150, 600, 2500]], ['skill', 'Second Nature', n => `Nutze ${n}-mal eine zweite Attacke`, [50, 500, 2500, 10000]], ['rune', 'Rune Reader', n => `Wähle ${n} Runen-Karten`, [25, 200, 800, 3000]],
  ['coop', 'Side by Side', n => `Schaffe ${n} Ebenen im Koop`, [5, 40, 150, 600]], ['own', 'Followers', n => `Besitze ${n} Helden`, [4, 8, 12, 15]], ['lvl', 'Master', n => `Bringe einen Helden auf Stufe ${n}`, [5, 15, 30, 50]],
];
const APAY = [['c', 300], ['t', 1], ['t', 2], ['t', 3]];
export const achVal = (S, k) => k === 'own' ? S.own.length : k === 'lvl' ? Math.max(...HEROES.map(h => level(S.xp[h.id]))) : S.st[k] || 0;
export const achTier = (S, a) => S.ac[a[0]] || 0, achReady = (S, a) => achTier(S, a) < 4 && achVal(S, a[0]) >= a[3][achTier(S, a)], achPay = i => APAY[i];
export function claimAch(S, a) { if (!achReady(S, a)) return null; const i = achTier(S, a); S.ac[a[0]] = i + 1; grant(S, APAY[i]); return APAY[i] }

// ---------- Ruhmesweg ---------- Ruhm: je Ebene 1 + Turm, je Boss 5 dazu. Verfällt nie.
export const RANKS = [[0, 'Apprentice'], [40, 'Climber'], [120, 'Tower Runner'], [300, 'Rune Knight'], [650, 'Conqueror'], [1200, 'Tower Lord'], [2200, 'Master'], [4000, 'Legend']];
export const rank = f => RANKS.filter(r => f >= r[0]).pop()[1];
export const ROAD = Array.from({length: 40}, (_, k) => { const i = k + 1; return {at: Math.round(6 * i + 2.1 * i ** 1.75), w: i === 5 ? ['h', 'brokk'] : i === 15 ? ['h', 'kaz'] : i === 30 ? ['h', 'yuki'] : i % 10 === 0 ? ['t', 3] : i % 5 === 0 ? ['t', 2] : i % 3 === 0 ? ['t', 1] : i % 2 ? ['c', 140 + i * 40] : ['t', 0]} });
export const roadReady = S => S.rw < ROAD.length && (S.st.fame || 0) >= ROAD[S.rw].at;
export function claimRoad(S) { if (!roadReady(S)) return null; let {w} = ROAD[S.rw++]; if (w[0] === 'h' && S.own.includes(w[1])) w = ['c', HEROES[HI[w[1]]].price]; grant(S, w); return w }

// rote Punkte im Menü
export const todo = (S, t) => { const q = quests(S, t); return {shop: (S.shop.t !== Math.floor(t / SLOT) || S.ds.d !== dayOf(t) || !S.ds.o[0].b) ? 1 : 0, quest: q.filter(q => qDone(q) && !q.c).length + ACH.filter(a => achReady(S, a)).length + (dayReady(S, t) ? 1 : 0), chest: S.ch.reduce((a, b) => a + b, 0), road: ROAD.filter((r, i) => i >= S.rw && (S.st.fame || 0) >= r.at).length} };

// Spielstand prüfen: alles Unbekannte fliegt raus
// ---------- Tagesturm: am selben Tag für alle gleich, Held geliehen, ohne Schmiede ----------
export const DAILY = {lvl: 10, pay: [[5, 10], [10, 20], [15, 40]]}; // geschaffte Ebenen → Ruhm, je einmal am Tag
export function daily(t) { const d = dayOf(t), r = rngOf(d * 31 + 7); r(); const hero = r() * HEROES.length | 0, tw = r() * 15 | 0, l = shuffle(PERKS.filter(p => p.r === 1 || p.r === 2), r); return {d, hero, tw, runes: l.slice(0, 3).map(p => p.id)} }
export const dayBest = (S, t) => S.dy.d === dayOf(t) ? S.dy : {d: dayOf(t), p: 0, fl: 0, n: 0};
export function dayScore(S, d, cleared, kills) { if (S.dy.d !== d) S.dy = {d, p: 0, fl: 0, n: 0}; let fame = 0; for (const [fl, f] of DAILY.pay) if (cleared >= fl && S.dy.fl < fl) fame += f; S.dy.fl = Math.max(S.dy.fl, cleared); S.dy.p = Math.max(S.dy.p, cleared * 100 + kills); S.st.fame += fame; return fame }

export function cleanRewards(o, s, n) {
  const offer = q => q && 'lurg'.includes(q.k) && (q.k === 'g' || (q.k === 'r' ? META.some(m => m.id === q.id) : HI[q.id] !== undefined)) ? [{k: q.k, id: q.id || '', n: q.k === 'g' ? n(q.n, 500) : Math.max(1, n(q.n, 3) | 0), p: n(q.p, 1e6), w: n(q.w, 1e6), b: q.b ? 1 : 0}] : [], list = l => Array.isArray(l) ? l : [];
  const quest = q => q && Q[q.k] ? [{k: q.k, n: n(q.n, 1e5) || 1, v: n(q.v, 1e5), c: q.c ? 1 : 0, i: Math.min(3, n(q.i) | 0)}] : [];
  s.shop = {t: n(o.shop?.t), o: list(o.shop?.o).flatMap(offer).slice(0, 4)}; s.ds = {d: n(o.ds?.d), o: list(o.ds?.o).flatMap(offer).slice(0, 4)}; if (s.ds.o[0]?.k !== 'g') s.ds = {d: 0, o: []};
  s.day = {d: n(o.day?.d), i: n(o.day?.i) | 0}; s.q = {d: n(o.q?.d), l: list(o.q?.l).flatMap(quest).slice(0, 3), all: o.q?.all ? 1 : 0}; if (s.q.l.length < 3) s.q.d = 0; s.wk = {d: n(o.wk?.d), l: list(o.wk?.l).flatMap(quest).slice(0, 1)}; if (!s.wk.l.length) s.wk.d = 0;
  s.st = {}; for (const k of [...Object.keys(Q), 'win', 'coop', 'fame', 'time', 'dmg', 'gem', 'roll', 'parry', ...HEROES.map(h => 't_' + h.id)]) s.st[k] = n(o.st?.[k]); s.dy = {d: n(o.dy?.d, 1e9) | 0, p: n(o.dy?.p, 1e6) | 0, fl: n(o.dy?.fl, 15) | 0, n: n(o.dy?.n, 1e6) | 0}; s.rec = {hit: n(o.rec?.hit), combo: n(o.rec?.combo)}; s.ac = {}; for (const a of ACH) s.ac[a[0]] = Math.min(4, n(o.ac?.[a[0]]) | 0); s.rw = Math.min(ROAD.length, n(o.rw) | 0); s.ch = CHEST.map((_, i) => n(o.ch?.[i], 999) | 0) }
