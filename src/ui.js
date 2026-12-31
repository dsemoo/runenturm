// Oberfläche: Menüs, HUD, Buff-Karten. Fremde Texte nur über textContent.
import {HEROES, PERKS, PERK, RAR, META, metaCost, BIOMES} from './data.js';
import {g, addPerk, offer, near} from './game.js';
import {FX} from './fx.js';
import {sfx} from './audio.js';
export const $ = id => document.getElementById(id);
export const svg = (p, c = '') => `<svg class="${c}" viewBox="0 0 24 24"><path d="${p}"/></svg>`;
const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e };
export const level = xp => Math.floor((xp / 70) ** .62) + 1, xpAt = l => Math.ceil(70 * (l - 1) ** (1 / .62));
const ULTIC = {gnome: 'M5 20l3-6M19 20l-3-6M12 20v-5M7 14h10V9a5 5 0 0 0-10 0zM12 9V4M17 10h5', shield: 'M12 3a9 9 0 1 0 9 9M12 7a5 5 0 1 0 5 5M12 3l4-2M21 12l2 4M12 12h.1', mage: 'M14 14a4 4 0 1 1-.1 0M16 12l6-9M12 13l5-10M18 16l4-6M4 6l3 3M3 14h3', knight: 'M12 2v13M8 12h8M12 15v5M4 6v8M2 12h4M20 6v8M18 12h4', archer: 'M2 9c4 0 5 3 8 3s4-3 8-3c-1 5-4 7-8 7s-7-2-8-7zM14 5c2 0 3 2 4 2s2-2 4-2M9 19l1 3'};
const WAVE = 'M4 9v6h4l5 4V5L8 9zM17 9a4 4 0 0 1 0 6M19.5 6.5a8 8 0 0 1 0 11', MUTE = 'M4 9v6h4l5 4V5L8 9zM17 9l5 6M22 9l-5 6';
export const PORT = [];
let cards = null, chosen = false, bossE = null, lastHp = -1;
export const setMuteIcon = m => document.querySelectorAll('[data-a=mute]').forEach(b => { b.innerHTML = svg(m ? MUTE : WAVE) });
export function show(id) { for (const s of document.querySelectorAll('.scr')) if (s.id !== 'pick' || id !== null) s.hidden = s.id !== id; }
let tt; export function toast(t, ms = 2600) { const e = $('toast'); e.textContent = t; e.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => e.classList.remove('on'), ms) }
export function banner(a, b = '') { const e = $('ban'); e.children[0].textContent = a; e.children[1].textContent = b; e.classList.remove('on'); void e.offsetWidth; e.classList.add('on') }

export const hooks = { // vom Spielkern gerufen
  toast, banner,
  floor() { const th = g.arena.th, cyc = Math.floor((g.fl - 1) / 25); $('flo').textContent = `Ebene ${g.fl} · ${th.n}`; $('wipe').classList.remove('on'); if (!g.arena.boss) banner(`Ebene ${g.fl}`, (cyc ? 'Verflucht: ' : '') + th.n); $('boss').hidden = true; if (g.fl === 1) setTimeout(() => g.on && g.fl === 1 && toast('Lauf mit dem Stick. Angriffe treffen von selbst, sobald ein Gegner nah ist.', 5000), 2300) },
  phase(p) { const w = $('wav'); w.hidden = !!g.arena?.boss; w.replaceChildren(...Array.from({length: g.ws}, (_, i) => el('i', i + 1 < g.wv || (i + 1 === g.wv && p !== 'fight') ? 'on' : i + 1 === g.wv ? 'cu' : ''))); if (p === 'travel') $('wipe').classList.add('on'); if (p !== 'pick' && cards && !chosen) hooks.autoPick(); if (p === 'over') { $('pick').hidden = true; cards = null; hooks.onOver() } },
  boss(e) { bossE = e; $('boss').hidden = !e; if (e) { const cyc = Math.floor((g.fl - 1) / 25); const n = (cyc ? ['Verfluchter ', 'Ewiger '][Math.min(1, cyc - 1)] : '') + e.d.name; $('boss').children[0].textContent = n; banner(n, 'Boss') } },
  perks() { const w = $('perks'); w.replaceChildren(...PERKS.filter(p => g.h.perks[p.id]).map(p => { const e = el('div', 'pi'); e.style.setProperty('--c', RAR[p.r].c); e.innerHTML = svg(p.ic); if (g.h.perks[p.id] > 1) e.append(el('b', '', g.h.perks[p.id])); return e })) },
  coin() { $('coin').textContent = Math.floor(g.coins) },
  combo(n) { const e = $('combo'); e.textContent = `${n}er Serie`; e.style.opacity = 1; clearTimeout(e.t); e.t = setTimeout(() => e.style.opacity = 0, 1500); g.coins += n / 10; hooks.coin() },
  hurt() { $('vig').style.setProperty('--hurt', 1); setTimeout(() => $('vig').style.setProperty('--hurt', 0), 130) },
  ready() { toast('Ultimate bereit', 1300) }, lost(t) { t ? toast('Verbindung zum Gastgeber unterbrochen …', 900) : 0 },
  mates() { $('mates').replaceChildren(...[...g.mates.values()].map(m => { const e = el('div', 'mt' + (m.down ? ' dn' : '')), i = el('img'), d = el('div'); i.src = PORT[m.i]; i.alt = ''; const b = el('div', 'bar hp'); b.append(el('i', 'fi')); d.append(el('div', '', m.down ? m.name + ' braucht dich' : m.name), b); e.append(i, d); m.bar = b.firstChild; return e })) },
  picking: () => !!cards && !chosen, free: () => !cards,
  autoPick() { if (cards && !chosen) take(Math.random() * cards.length | 0) },
  pick(list) { cards = list; chosen = false; $('pick').hidden = false; draw(); sfx(list.some(p => p.r === 3) ? 'legend' : 'card') },
};
function draw() {
  $('cards').replaceChildren(...cards.map((p, i) => { const n = (g.h.perks[p.id] || 0) + 1, b = el('button', 'cd r' + p.r); b.style.setProperty('--c', RAR[p.r].c); b.style.animationDelay = i * .09 + 's'; const sy = (p.syn || []).filter(s => g.h.perks[s] || (s === 'burn' && g.h.def.id === 'mage')); b.innerHTML = svg(p.ic); b.append(el('h3', '', p.n), el('small', '', RAR[p.r].n + (n > 1 ? ` · Stufe ${n}` : '')), el('p', '', p.d(n))); if (sy.length) b.append(el('em', '', 'Verstärkt ' + PERK[sy[0]].n)); b.onclick = () => take(i); return b }));
  const r = $('reroll'); r.textContent = `Neu würfeln (${g.rerolls})`; r.hidden = !g.rerolls }
$('reroll').onclick = () => { if (!g.rerolls || chosen || !cards) return; g.rerolls--; cards = offer(3, g.arena.boss ? 2 : 0); draw(); sfx('card') };
export function take(i) { if (!cards || chosen || !cards[i]) return; chosen = true; const p = cards[i]; $('cards').children[i]?.classList.add('ch'); addPerk(p.id); sfx(p.r > 2 ? 'legend' : 'pick'); setTimeout(() => { if (chosen) { cards = null; if (g.net && g.ph === 'pick') { $('cards').replaceChildren(el('p', '', 'Warte auf deine Gefährten …')); $('reroll').hidden = true } else $('pick').hidden = true } }, 380) }

// ---------- pro Bild ----------
const ring = (b, v) => { const s = (283 * (1 - v)).toFixed(0); if (b._s !== s) { b._s = s; b.querySelector('.v').style.strokeDashoffset = s } };
export function hud() {
  const h = g.h; if (!h) return; const f = Math.max(0, h.hp / g.S.hp), k = Math.round(h.hp) + '/' + g.S.hp; if (k !== lastHp) { lastHp = k; const b = document.querySelector('#me .bar'); b.classList.toggle('lo', f < .3); b.children[0].style.transform = b.children[1].style.transform = `scaleX(${f})`; b.children[2].textContent = Math.ceil(h.hp) + ' / ' + g.S.hp }
  ring($('bD'), 1 - h.dg / (2.1 * g.S.dcd)); ring($('bU'), h.ult); $('bU').classList.toggle('rdy', h.ult >= 1 && !h.down); if (bossE) { const u = Math.max(0, bossE.hp / bossE.max), b = $('boss').children[1]; b.children[0].style.transform = b.children[1].style.transform = `scaleX(${u})` } for (const m of g.mates.values()) if (m.bar) m.bar.style.transform = `scaleX(${m.max ? Math.min(1, m.hp / m.max) : 0})`;
  if (!$('pick').hidden) { $('ptime').textContent = g.net ? `${Math.ceil(g.tl ?? 25)} s` : ''; if (!cards && g.ph !== 'pick') $('pick').hidden = true } }
export function bars(cam) { return c => { if (!g.h || !g.arena) return; const bar = (x, y, w, f, col) => { c.fillStyle = 'rgba(8,6,14,.8)'; c.fillRect(x - w / 2 - 1.5, y - 1.5, w + 3, 7); c.fillStyle = col; c.fillRect(x - w / 2, y, w * Math.max(0, f), 4) };
  for (const e of g.foes) if (!e.d.boss && e.hp < e.max && e.born > .5) { const [x, y] = FX.proj(cam, e.x, 1.55 * e.sc + (e.d.fly ? 1.1 : .35), e.z); bar(x, y, e.elite ? 46 : 28, e.hp / e.max, e.elite ? '#ffb43a' : '#ff5a48') }
  const h = g.h; { const [x, y] = FX.proj(cam, h.x, 2.35 * g.S.size, h.z); if (h.down) { c.font = '800 15px Alegreya'; c.fillStyle = '#ffb0a0'; c.fillText(g.net ? 'Ein Gefährte muss neben dir stehen' : '', x, y - 8); if (h.rev > 0) bar(x, y, 60, h.rev, '#8fffd0') } else if (h.hp < g.S.hp) bar(x, y, 40, h.hp / g.S.hp, '#6fe07a') }
  c.font = '800 13px Alegreya'; for (const m of g.mates.values()) { const [x, y] = FX.proj(cam, m.x, 2.4, m.z); c.fillStyle = m.down ? '#ff8a7a' : m.def.col; c.lineWidth = 3; c.strokeStyle = '#0d0b14cc'; const t = m.down ? 'Hilf mir!' : m.name; c.strokeText(t, x, y - 5); c.fillText(t, x, y - 5); arrow(c, x, y + 25, m.def.col) }
  if (g.foes.length && g.foes.length < 5) for (const e of g.foes) { const [x, y] = FX.proj(cam, e.x, .8, e.z); arrow(c, x, y, '#ff5a48') } } }
function arrow(c, x, y, col) { const W = FX.W, H = FX.H; if (x > 0 && x < W && y > 0 && y < H) return; const X = Math.min(W - 22, Math.max(22, x)), Y = Math.min(H - 22, Math.max(22, y)), a = Math.atan2(y - Y, x - X); c.save(); c.translate(X, Y); c.rotate(a); c.fillStyle = col; c.beginPath(); c.moveTo(12, 0); c.lineTo(-8, 9); c.lineTo(-3, 0); c.lineTo(-8, -9); c.fill(); c.restore() }

// ---------- Menüs ----------
export function menu(S, act) {
  const i = S.sel, h = HEROES[i], lv = level(S.xp[h.id] || 0), own = S.own.includes(h.id), a = xpAt(lv), b = xpAt(lv + 1), n = $('info'); $('mcoin').textContent = Math.floor(S.coins); $('best').textContent = S.best ? `Höchste Ebene ${S.best}` : 'Fünf Reiche, fünf Bosse, ein Turm'; n.style.setProperty('--c', h.col);
  n.innerHTML = `<h2>${h.name}</h2><small>${h.cls} · Stufe ${lv}</small><div class="xp"><i style="width:${Math.min(100, ((S.xp[h.id] || 0) - a) / (b - a) * 100)}%"></i></div><dl><dt>${h.wep[0]}</dt><dd>${h.wep[1]}</dd><dt>${h.ult[0]}</dt><dd>${h.ult[1]}</dd><dt>${h.pas[0]}</dt><dd>${h.pas[1]}</dd></dl>`;
  $('hs').replaceChildren(...HEROES.map((q, k) => { const e = el('button', (k === i ? 'sel ' : '') + (S.own.includes(q.id) ? '' : 'lk')); e.style.setProperty('--c', q.col); const im = el('img'); im.src = PORT[k]; im.alt = q.name; e.append(im); if (!S.own.includes(q.id)) e.append(el('span', '', q.price)); e.onclick = () => act('sel', k); return e }));
  const p = document.querySelector('[data-a=play]'); p.textContent = own ? 'Turm besteigen' : `Freischalten: ${h.price}`; p.disabled = !own && S.coins < h.price; document.querySelector('[data-a=coop]').disabled = !own }
export function forge(S, buy) { $('fcoin').textContent = Math.floor(S.coins); $('ups').replaceChildren(...META.map(m => { const l = S.up[m.id] || 0, c = metaCost(m, l), full = l >= m.max, e = el('button', 'up' + (full || S.coins < c ? ' no' : '')); e.innerHTML = svg(PERK[m.ic].ic, 'g'); e.append(el('b', '', `${m.n} ${l}/${m.max}`), el('span', 'c', full ? 'Voll' : c), el('small', '', full ? m.d(l) : `${l ? m.d(l) + ' → ' : ''}${m.d(l + 1)}`)); e.onclick = () => buy(m); return e })) }
export function lobby(list, code, host, msg) { $('lcode').textContent = code; $('slots').replaceChildren(...[0, 1, 2].map(i => { const p = list[i], e = el('div', 'sl'); if (!p) { e.textContent = 'Freier Platz'; return e } const h = HEROES[p.hero], im = el('img'); e.style.setProperty('--c', h.col); im.src = PORT[p.hero]; im.alt = ''; e.append(im, el('b', '', p.name + (p.host ? ' (Gastgeber)' : '')), el('span', '', `${h.name} · Stufe ${p.lv}`)); return e })); $('lmsg').textContent = msg; const b = document.querySelector('[data-a=lgo]'); b.hidden = !host; b.disabled = list.length < 1 }
export function over(o) { $('ot').textContent = o.t; $('os').textContent = o.s; $('ost').replaceChildren(...o.st.map(([a, b, c]) => { const e = el('div', c || ''); e.append(el('b', '', a), el('small', '', b)); return e })); $('oxp').textContent = o.xp; show('over') }
export function pause() { $('plist').replaceChildren(...PERKS.filter(p => g.h.perks[p.id]).map(p => { const e = el('div', 'pl'), d = el('div'); e.style.setProperty('--c', RAR[p.r].c); e.innerHTML = svg(p.ic); d.append(el('b', '', p.n), el('div', '', p.d(g.h.perks[p.id]))); e.append(d); return e })); $('pause').hidden = false }
export function hudStart() { cards = null; bossE = null; lastHp = -1; $('pick').hidden = true; $('hud').hidden = false; const h = g.h.def; $('meP').src = PORT[g.h.i]; $('meN').textContent = h.name; $('bU').style.setProperty('--hc', h.col); $('bU').querySelector('.ic').innerHTML = `<path d="${ULTIC[h.id]}"/>`; hooks.perks(); hooks.coin(); hooks.mates() }
