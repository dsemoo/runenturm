// Spielstand: lokal + Cloud (falls angemeldet). Die Cloud wird nie überschrieben, bevor sie gelesen wurde.
import {HEROES, META} from './data.js';
import {cap, okId, cleanStats, cleanDay} from './net.js';
import {cleanRewards} from './rewards.js';
import {cleanGear} from './gear.js';
import {cleanCodex, HINT} from './codex.js';
const KEY = 'runenturm', n = (v, m = 1e12) => Number.isFinite(v) && v > 0 ? Math.min(v, m) : 0;
const lvl = (v, d, m = 10) => Number.isFinite(v) && v >= 0 ? Math.min(m, v | 0) : d;
function clean(o) { o = o && typeof o === 'object' ? o : {}; const s = {sk: {}, ts: n(o.ts, 1e15), coins: n(o.coins), up: {}, xp: {}, own: ['gnome', 'shield'], sel: 0, best: n(o.best, 9999) | 0, runs: n(o.runs) | 0, mute: !!o.mute, vib: o.vib !== false, mv: lvl(o.mv, 7), sv: lvl(o.sv, 8), shk: lvl(o.shk, 2, 2), num: o.num !== false, cd: lvl(o.cd, 1, 2), res: lvl(o.res, 1, 2), left: !!o.left, seen: typeof o.seen === 'string' ? o.seen.slice(0, 8) : '', gfx: o.gfx === undefined ? 1 : Math.min(2, n(o.gfx) | 0), name: typeof o.name === 'string' ? o.name.slice(0, 12) : ''}; for (const m of META) s.up[m.id] = Math.min(m.max, n(o.up?.[m.id]) | 0); for (const h of HEROES) { s.xp[h.id] = n(o.xp?.[h.id]); s.sk[h.id] = Math.min(2, n(o.sk?.[h.id]) | 0); if (Array.isArray(o.own) && o.own.includes(h.id) && !s.own.includes(h.id)) s.own.push(h.id) } if (HEROES[o.sel]) s.sel = o.sel; s.tc = o.tc === undefined ? Math.min(4, Math.max(0, Math.floor((s.best - 1) / 15))) : Math.min(15, n(o.tc) | 0); s.tw = Math.min(s.tc, 14, n(o.tw) | 0); s.tb = Array.from({length: 15}, (_, i) => n(o.tb?.[i], 15) | 0); cleanRewards(o, s, n); cleanGear(o, s); cleanCodex(o, s, n); s.fid = okId(o.fid) ? o.fid : ''; s.fr = (Array.isArray(o.fr) ? o.fr : []).filter(f => okId(f?.id)).slice(0, 20).map(f => ({id: f.id, n: typeof f.n === 'string' ? f.n.slice(0, 12) : '', h: HEROES[f.h] ? f.h : 0, at: n(f.at, 1e15), ok: f.ok ? 1 : 0, st: cleanStats(f.st), dy: cleanDay(f.dy)})); s.hk = Array.isArray(o.hk) ? o.hk.filter(k => HINT[k]) : []; return s }
const local = () => { try { return clean(JSON.parse(localStorage.getItem(KEY))) } catch { return clean() } };
export const S = local(); const ts0 = S.ts, base = JSON.parse(JSON.stringify(S)); let doc = null, tm, changed;
const wr = () => { try { localStorage.setItem(KEY, JSON.stringify(S)) } catch {} };
const push = () => { clearTimeout(tm); if (doc) doc.set({j: JSON.stringify(S)})?.catch?.(() => {}) };
export function save(now) { S.ts = Date.now(); wr(); clearTimeout(tm); now ? push() : tm = setTimeout(push, 1500) }
// Sicherung als Text: überlebt das Löschen des Symbols vom Home-Bildschirm (iOS löscht dabei den Speicher)
export const exportSave = () => 'RT1.' + btoa(String.fromCharCode(...new TextEncoder().encode(JSON.stringify(S))));
export function readSave(t) { try { t = t.replace(/\s/g, ''); if (!t.startsWith('RT1.')) return null; const o = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(t.slice(4)), c => c.charCodeAt(0)))); return o?.xp && Array.isArray(o.own) ? clean(o) : null } catch { return null } }
export function loadSave(c) { Object.assign(S, c); save(true) }
export const onChange = f => changed = f;
(async () => { try { const [u, db] = await Promise.all([cap('user', 20000), cap('db', 20000)]); if (!u || !db) return; const id = await u.id(); if (!id) return; const d = db.doc(`data/users/${id}/save`), sn = await d.get();
  let need = true; if (sn.exists) { const c = clean(JSON.parse(sn.data()?.j || 'null')); if (c.ts > ts0) { const add = Math.max(0, S.coins - base.coins); for (const h of HEROES) c.xp[h.id] += Math.max(0, S.xp[h.id] - base.xp[h.id]); c.coins += add; c.best = Math.max(c.best, S.best); c.tc = Math.max(c.tc, S.tc); c.tb = c.tb.map((v, i) => Math.max(v, S.tb[i])); Object.assign(S, c); need = add > 0; if (add) S.ts = Date.now(); wr() } else need = S.ts > c.ts }
  doc = d; if (need) push(); changed?.() } catch {} })();
