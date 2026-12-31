// Koop über den Live-Raum: nur presence, kompakt kodiert, alles Fremde wird geprüft
import {FOES, HEROES} from './data.js';
import {p2p} from './p2p.js';
const A = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_', I = Object.fromEntries([...A].map((c, i) => [c, i])), cl = (v, a, b) => Math.min(b, Math.max(a, v));
const e1 = n => A[cl(Math.round(n) || 0, 0, 63)], e2 = n => { n = cl(Math.round(n) || 0, 0, 4095); return A[n >> 6] + A[n & 63] }, d2 = (s, i) => I[s[i]] * 64 + I[s[i + 1]], pos = v => e2((v + 20.48) * 100);
export const MAXFOES = 24, LIMIT = 4096;
const wait = (p, ms) => Promise.race([p, new Promise((_, r) => setTimeout(() => r(Error('zeit')), ms))]);
export const cap = async (n, ms = 8000) => { try { return await wait(window.claude?.use(n) ?? null, ms) } catch { return null } };

// Gegner: 13 Zeichen pro Stück
export const encFoes = l => l.slice(0, MAXFOES).map(e => e2(e.id) + e2(e.type) + e1((e.elite ? 1 : 0) | (e.slowT > 0 ? 2 : 0) | (e.iceT > 0 ? 4 : 0) | (e.air ? 8 : 0) | (e.rage ? 16 : 0) | (e.small ? 32 : 0)) + pos(e.x) + pos(e.z) + e2(Math.ceil(e.hp / e.max * 4095)) + e1(((e.rot / 6.28318 % 1) + 1) % 1 * 63) + e1(e.ac & 63)).join('');
export function decFoes(s) { if (typeof s !== 'string' || s.length % 13 || s.length > MAXFOES * 13) return null; const o = []; for (let i = 0; i < s.length; i += 13) { const f = {id: d2(s, i), type: d2(s, i + 2), fl: I[s[i + 4]], x: d2(s, i + 5) / 100 - 20.48, z: d2(s, i + 7) / 100 - 20.48, hp: d2(s, i + 9) / 4095, rot: I[s[i + 11]] / 63 * 6.28318, ac: I[s[i + 12]]}; if (!FOES[f.type] || !Object.values(f).every(Number.isFinite)) return null; o.push(f) } return o }
// eigener Schaden je Gegner, aufsummiert: "id.schaden.bremsen.frieren"
export const encDmg = m => [...m].map(([id, d]) => [id, Math.round(d.d), d.s, d.f].map(x => x.toString(36)).join('.')).join(',');
export function decDmg(s) { const m = new Map(); if (typeof s !== 'string' || s.length > 1200) return m; for (const p of s.split(',')) { const q = p.split('.').map(x => parseInt(x, 36)); if (q.length === 4 && q.every(x => Number.isFinite(x) && x >= 0)) m.set(q[0], {d: q[1], s: q[2], f: q[3]}) } return m }
export const okEv = e => Array.isArray(e) && e.length === 11 && e.every(Number.isFinite) && e[1] >= 1 && e[1] <= 11 && Math.abs(e[3]) < 21 && Math.abs(e[4]) < 21 && Math.abs(e[5]) <= 40 && e[6] >= 0 && e[6] < 12 && Math.abs(e[8]) < 40 && e[9] >= 0 && e[9] < 1e6;
const LIM = [[-20, 20], [-20, 20], [-100, 100], [0, 1e7], [1, 1e7], [0, 1], [0, 1e9], [0, 1e9], [0, 1e9], [0, 1e9], [0, 1e9]];
export const okHero = p => Array.isArray(p) && p.length === 11 && p.every((v, i) => Number.isFinite(v) && v >= LIM[i][0] && v <= LIM[i][1]);
export const okId = v => typeof v === 'string' && /^[A-HJ-NP-Z2-9]{8}$/.test(v); // Freundes-Code
// Profilwerte eines Freundes: 12 Zahlen (Reihenfolge wie stats() in ui2.js), sonst nichts
export const cleanStats = l => Array.isArray(l) && l.length === 12 && l.every(v => Number.isFinite(v) && v >= 0) ? l.map(v => Math.min(1e12, Math.round(v))) : null;
export const cleanDay = o => o && [o.d, o.p, o.fl].every(v => Number.isInteger(v) && v >= 0) && o.d < 1e9 && o.p < 1e6 && o.fl < 16 ? {d: o.d, p: o.p, fl: o.fl} : null; // Tagesturm eines Freundes
export const cleanName = n => (typeof n === 'string' ? n.replace(/[^\p{L}\p{N} _.-]/gu, '').trim().slice(0, 12) : '') || 'Gefährte';
export const cleanHero = h => HEROES[h] && Number.isInteger(h) ? h : 0;
const num = (v, a, b, d = a) => Number.isFinite(v) ? cl(v, a, b) : d;

export class Net {
  static async open(code, host) {
    const room = window.claude ? await cap('room') : p2p; if (!room) throw Error('Online-Koop gibt es nur auf der veröffentlichten Seite mit Anmeldung.');
    let r; try { r = await wait(room.join('runenturm-' + code, host), 10000) } catch { throw Error('Der Raum lässt sich gerade nicht öffnen. Versuch es gleich nochmal.') }
    const n = new Net(); n.r = r; n.code = code; n.host = host; n.k = 0; n.max = 0; n.seen = new Map(); n.first = []; return n;
  }
  leave() { clearInterval(this.iv); try { this.r.presence({c: null}); this.r.leave() } catch {} }
  send(o) {
    o.k = this.k = (this.k + 1) % 1e6; let j = JSON.stringify(o); const size = () => new TextEncoder().encode(j).length;
    while (size() > 3900 && o.V?.length) { o.V.shift(); j = JSON.stringify(o) } this.max = Math.max(this.max, size()); console.assert(size() <= LIMIT, 'Presence zu groß', size());
    try { this.r.presence(o)?.catch?.(() => {}) } catch {}
  }
  // geprüfte Liste der anderen Spieler
  peers() {
    let l; try { l = this.r.peers() } catch { return [] } if (!Array.isArray(l)) return []; const out = [];
    for (const p of l) { const s = p?.presence; if (p?.sameTab) { this.me = p.peer; continue } if (!s || typeof s !== 'object' || (s.c !== 'h' && s.c !== 'g') || typeof p.peer !== 'string') continue;
      out.push({id: p.peer, host: s.c === 'h', age: Math.max(0, Date.now() - num(p.updatedAt, 0, 1e15, 0)), name: cleanName(s.n), fr: okId(s.f) ? s.f : '', hero: cleanHero(s.h), lv: num(s.lv, 1, 999) | 0, sk: num(s.sk, 0, 2, 0) | 0, p: okHero(s.p) ? s.p : null, pk: num(s.pk, 0, 1e6), em: num(s.em, 0, 8e6) | 0, D: s.D, rn: num(s.rn, 0, 1e9), s}) }
    return out;
  }
  static hostState(s) { return {ph: ['lobby', 'fight', 'clear', 'pick', 'way', 'travel', 'over'].includes(s.ph) ? s.ph : 'lobby', rn: num(s.rn, 0, 1e9), sd: num(s.sd, 0, 1e9), tw: num(s.tw, 0, 14) | 0, wy: num(s.wy, 0, 2) | 0, fl: num(s.fl, 1, 9999) | 0, wv: num(s.wv, 1, 99) | 0, ws: num(s.ws, 1, 99) | 0, gw: num(s.gw, 0, 1e6), ft: num(s.ft, 0, 1e6), T: num(s.T, 0, 1e7), tl: num(s.tl, 0, 60), pl: Array.isArray(s.pl) ? s.pl.filter(x => typeof x === 'string').slice(0, 3) : [], E: decFoes(s.E), V: Array.isArray(s.V) ? s.V.slice(0, 60).filter(okEv) : []} }
}
