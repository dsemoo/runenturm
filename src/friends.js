// Freundesliste ohne Server: Jedes Handy meldet sich mit seinem festen Code beim Vermittler, Freunde verbinden sich direkt.
// Wer etwas schickt, steht in c.peer (vergibt der Vermittler), nie in der Nachricht selbst.
import {Peer} from 'peerjs';
import {BIOMES, HEROES} from './data.js';
import {cleanName, okId, cleanStats, cleanDay} from './net.js';
import {S, save} from './save.js';
import {PORT, toast} from './ui.js';
// Heldengruppe für sonst leere Seiten: der gewählte Held in der Mitte
export const trio = () => { const e = document.createElement('div'), n = HEROES.length; e.className = 'trio'; for (const i of [S.sel + 5, S.sel, S.sel + 10]) { const m = document.createElement('img'); m.src = PORT[i % n]; m.alt = ''; m.style.setProperty('--c', HEROES[i % n].col); e.append(m) } return e };
import {stats, dur, big} from './ui2.js';
import {sfx} from './audio.js';
const $ = id => document.getElementById(id), PRE = 'runenturm-f-', ABC = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', MAX = 20, BEAT = 4000, GONE = 13000;
export const on = !window.claude, norm = v => String(v).toUpperCase().replace(/[^A-Z0-9]/g, '');
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e }, now = () => Date.now(), num = (v, m) => Number.isInteger(v) && v >= 0 && v <= m ? v : 0;
const con = new Map(), live = new Map(), sent = new Map(), ask = new Map(), no = new Set(); let beat = 0, vsId = '', peer = null, up = false, cb, inv = null, dialT = 0, key = '', del = '';
const find = id => S.fr.find(f => f.id === id), nm = f => f.n || 'Neuer Freund', isOn = id => now() - (live.get(id)?.t || 0) < GONE;
export const onlineCount = () => S.fr.filter(f => isOn(f.id)).length, known = id => id === S.fid || !!find(id);
export const ago = ms => { const m = ms / 6e4 | 0, h = m / 60 | 0, d = h / 24 | 0; return m < 2 ? 'gerade eben' : m < 60 ? `vor ${m} Minuten` : h < 24 ? `vor ${h} ${h > 1 ? 'Stunden' : 'Stunde'}` : `vor ${d} ${d > 1 ? 'Tagen' : 'Tag'}` };

const out = (c, d) => { if (c?.open) try { c.send(d) } catch {} };
const hi = t => ({t, n: cleanName(S.name), h: S.sel, ...cb.status()});
function hook(c, id) {
  const t0 = now(); c.t0 = t0; con.has(id) || con.set(id, c);
  c.on('open', () => { con.get(id)?.open || con.set(id, c); if (find(id)) out(c, hi(find(id).ok ? 'hi' : 'add')) });
  c.on('data', d => { try { get(id, c, d) } catch {} }); const end = () => { if (con.get(id) === c) con.delete(id) }; c.on('close', end); c.on('error', end) }
function get(id, c, d) {
  if (!d || typeof d !== 'object' || JSON.stringify(d).length > 400) return; const f = find(id), n = cleanName(d.n);
  if (!f) { if (d.t === 'add' && !no.has(id) && ask.size < 5 && S.fr.length < MAX && !ask.has(id)) { ask.set(id, n); sfx('pick'); pop(); draw() } return }
  if (d.t === 'bye') { live.delete(id); draw(); return }
  if (d.t === 'inv' && /^\d{4}$/.test(d.code)) { inv = {id, code: d.code, t: now(), n: nm(f)}; sfx('legend'); if (cb.busy()) toast(`${nm(f)} lädt dich ein. Nach dem Lauf kannst du beitreten.`, 3500); pop(); return }
  if (d.t === 'no') return toast(`${nm(f)} kann gerade nicht.`);
  if (d.t === 'st') { const v = cleanStats(d.v); if (v) { f.st = v; f.dy = cleanDay(d.dy); save(); cb.day(); if (!$('vs').hidden) versus(vsId) } return }
  if (d.t !== 'hi' && d.t !== 'add') return; const was = isOn(id), neu = !f.ok;
  live.set(id, {t: now(), s: num(d.s, 2), fl: num(d.fl, 15), tw: num(d.tw, 14)}); f.n = n; f.h = HEROES[num(d.h, 99)] ? num(d.h, 99) : 0; f.ok = 1;
  if (!was || neu || now() - f.at > 6e4) { f.at = now(); save() } if (!was || neu) { out(c, hi('hi')); out(c, {t: 'st', v: stats(), dy: S.dy}); if (!cb.busy()) toast(neu ? `${n} ist jetzt dein Freund!` : `${n} ist online`) } draw() }
function dial() { if (!up) return; dialT = now(); for (const f of S.fr) { const c = con.get(f.id); if (c && (c.open ? now() - Math.max(c.t0, live.get(f.id)?.t || 0) < GONE : now() - c.t0 < 1e4)) continue; if (c) { con.delete(f.id); c.close() } hook(peer.connect(PRE + f.id, {reliable: true, serialization: 'json'}), f.id) } }
function connect() {
  if (peer || !on || !S.fid) return; const p = peer = new Peer(PRE + S.fid, window.PEER_OPTS), again = ms => { if (peer !== p) return; peer = null; up = false; con.clear(); p.destroy(); draw(); setTimeout(connect, ms) };
  p.on('open', () => { up = true; dial(); draw() });
  p.on('connection', c => { const id = c.peer.startsWith(PRE) ? c.peer.slice(PRE.length) : ''; if (!okId(id) || !find(id) && con.size > MAX + 8) return c.close(); hook(c, id) });
  p.on('error', e => { if (!['peer-unavailable', 'webrtc'].includes(e.type)) again(6000) }); // auch „Code belegt“ kurz nach dem Neuladen
  p.on('disconnected', () => { if (peer === p && !p.destroyed) { up = false; setTimeout(() => { try { if (peer === p) p.reconnect() } catch { again(3000) } }, 2000) } }) }
export const share = () => tell({t: 'st', v: stats(), dy: S.dy});
const tell = d => { for (const f of S.fr) out(con.get(f.id), d) };
export function init(c) {
  cb = c; if (!on) return; if (S.fid) connect();
  setInterval(() => { if (document.hidden) return; for (const f of S.fr) if (f.ok) out(con.get(f.id), hi('hi')); if (++beat % 15 === 0) tell({t: 'st', v: stats(), dy: S.dy}); if (now() - dialT > 2e4) dial(); draw(); pop() }, BEAT);
  document.addEventListener('visibilitychange', () => { if (document.hidden) tell({t: 'bye'}); else { tell(hi('hi')); if (peer) dial(); else connect() } }); addEventListener('pagehide', () => tell({t: 'bye'})) }

export function add(raw) { const id = norm(raw); if (!okId(id)) return 'Der Code hat acht Zeichen.'; if (id === S.fid) return 'Das ist dein eigener Code.'; if (find(id)) return 'Ihr seid schon verbunden.'; if (S.fr.length >= MAX) return 'Deine Liste ist voll.';
  mine(); S.fr.push({id, n: ask.get(id) || '', h: 0, at: 0, ok: ask.has(id) ? 1 : 0}); ask.delete(id); no.delete(id); save(); const c = con.get(id); if (c?.open) out(c, hi('add')); else dial(); draw(); pop(); return '' }
export const mine = () => { if (!S.fid) { S.fid = [...crypto.getRandomValues(new Uint8Array(8))].map(b => ABC[b % 32]).join(''); save() } connect(); return S.fid };
function remove(id) { S.fr = S.fr.filter(f => f.id !== id); no.add(id); con.get(id)?.close(); con.delete(id); live.delete(id); save(); draw() }
export function invite(id, code) { const c = con.get(id); if (!isOn(id) || !c?.open) return false; out(c, {t: 'inv', code}); sent.set(id, now()); draw(); return true }

// ---------- Anzeige ----------
export const show4 = id => id.slice(0, 4) + '-' + id.slice(4);
export function open(pre = '') { $('fid').textContent = show4(mine()); $('fnm').value = S.name; if (pre) $('fin').value = pre; $('ferr').textContent = pre ? 'Tippe auf Hinzufügen, um die Anfrage zu schicken.' : ''; key = ''; draw() }
function draw() {
  const b = $('bdF'), k = onlineCount() || (ask.size ? '!' : 0); b.hidden = !k; b.textContent = k; b.classList.toggle('gr', !ask.size); if ($('friends').hidden) return;
  const rows = [...[...ask].map(([id, n]) => ({id, n, q: 1})), ...S.fr.map(f => ({...f, o: isOn(f.id), l: live.get(f.id)})).sort((a, b) => b.o - a.o || b.at - a.at)].map(f => ({...f, w: now() - (sent.get(f.id) || 0) < 15000,
    s: f.q ? 'Möchte dein Freund sein' : f.o ? ['Online, im Menü', 'Online, in einer Gruppe', `Spielt gerade: ${BIOMES[f.l.tw].n}, Ebene ${f.l.fl}`][f.l.s] : !f.ok ? 'Anfrage läuft. Dein Freund muss das Spiel öffnen.' : up ? `Zuletzt gesehen ${ago(now() - f.at)}` : 'Verbinde …'}));
  const j = JSON.stringify([rows.map(f => [f.id, f.n, f.h, f.s, f.w, f.o, !!f.st]), del]); if (j === key) return; key = j; // nur bei Änderung neu bauen
  $('fl').replaceChildren(...(rows.length ? rows.map(f => { const e = el('div', 'frd pnl' + (f.o ? ' on' : '')), p = el('div', 'fp'), t = el('div', 'ft'), im = el('img'), bt = (x, c, fn) => { const q = el('button', c, x); q.onclick = fn; return q }; im.src = PORT[f.h || 0]; im.alt = ''; p.append(im, el('i')); t.append(el('b', '', nm(f)), el('small', '', f.s)); e.append(p, t);
    if (f.q) e.append(bt('Nein', 'bt m', () => { no.add(f.id); ask.delete(f.id); draw(); pop() }), bt('Annehmen', 'bt m p', () => add(f.id)));
    else if (del === f.id) e.append(bt('Behalten', 'bt m', () => { del = ''; draw() }), bt('Entfernen', 'bt m p', () => { del = ''; remove(f.id) }));
    else { if (f.o) { const q = bt(f.w ? 'Eingeladen' : 'Einladen', 'bt m p', () => cb.invite(f.id)); q.disabled = f.w; e.append(q) } if (f.st) { p.onclick = t.onclick = () => cb.versus(f.id); p.className += ' tp'; t.className += ' tp'; e.append(bt('Profil', 'bt m', () => cb.versus(f.id))) } const x = bt('×', 'fx', () => { del = f.id; draw() }); x.setAttribute('aria-label', nm(f) + ' entfernen'); e.append(x) } return e }) : [trio(), el('p', 'hint trt', 'Zu dritt klettert es sich besser. Schick deinen Code oder gib den deines Freundes ein.')])) }
// Vergleich: links du, rechts dein Freund, der bessere Wert leuchtet
export function versus(id) { const f = find(vsId = id); if (!f?.st) return; const a = stats(), b = f.st, L = ['Spielzeit', 'Schaden gesamt', 'Gegner besiegt', 'Bosse besiegt', 'Stärkster Treffer', 'Längste Serie', 'Läufe', 'Siege', 'Türme bezwungen', 'Helden', 'Ruhm'];
  const head = (n, h) => { const e = el('div', 'vh pnl'), im = el('img'), d = HEROES[h] || HEROES[0]; e.style.setProperty('--c', d.col); im.src = PORT[HEROES[h] ? h : 0]; im.alt = ''; const t = el('div'); t.append(el('b', '', n), el('small', '', d.name)); e.append(im, t); return e };
  $('vsb').replaceChildren(head(cleanName(S.name), a[11]), head(nm(f), b[11]), ...L.flatMap((n, i) => { const x = i ? big : dur, r = el('div', 'vr pnl'); r.append(el('b', a[i] > b[i] ? 'w' : '', x(a[i])), el('small', '', n), el('b', b[i] > a[i] ? 'w' : '', x(b[i]))); return r })) }
// Einladung oder Anfrage, die in jedem Menü oben erscheint
let popK = ''; export function pop() {
  if (inv && now() - inv.t > 18e4) inv = null; const a = [...ask][0], m = cb.busy() ? null : inv && !cb.group() ? {k: 'i' + inv.t, x: `${inv.n} lädt dich ein`, y: 'Beitreten', f: () => { const c = inv.code; inv = null; cb.join(c) }, n: () => { out(con.get(inv.id), {t: 'no'}); inv = null }} : a && $('friends').hidden ? {k: 'a' + a[0], x: `${a[1]} möchte dein Freund sein`, y: 'Annehmen', f: () => add(a[0]), n: () => { no.add(a[0]); ask.delete(a[0]) }} : null;
  if ((m?.k || '') === popK) return; popK = m?.k || ''; const e = $('fpop'); e.hidden = !m; if (!m) return; const bt = (x, c, f) => { const q = el('button', c, x); q.onclick = () => { f(); pop(); draw() }; return q }; e.replaceChildren(el('b', '', m.x), bt('Nein', 'bt m', m.n), bt(m.y, 'bt m p', m.f)) }
