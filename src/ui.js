// Oberfläche: Menüs, HUD, Buff-Karten. Fremde Texte nur über textContent.
import {HEROES, PERKS, PERK, RAR, META, metaCost, BIOMES, FOES, PATH, SKINS} from './data.js';
import {g, addPerk, offer, near} from './game.js';
import {FX} from './fx.js';
import {sfx} from './audio.js';
export const $ = id => document.getElementById(id);
export const svg = (p, c = '') => `<svg class="${c}" viewBox="0 0 24 24"><path d="${p}"/></svg>`;
const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e };
export const level = xp => Math.min(50, Math.floor((xp / 250) ** (1 / 1.5) + 1e-9) + 1), xpAt = l => Math.ceil(250 * (l - 1) ** 1.5);
const STAR = 'M12 3l2.5 6 6.5.5-5 4.3 1.6 6.4L12 16.7 6.4 20.2 8 13.8 3 9.5 9.5 9z';
const ULTIC = {brokk: STAR, nia: STAR, tilda: STAR, oskar: STAR, rurik: STAR, kaz: STAR, yuki: STAR, grimm: STAR, freya: STAR, zara: STAR, gnome: 'M5 20l3-6M19 20l-3-6M12 20v-5M7 14h10V9a5 5 0 0 0-10 0zM12 9V4M17 10h5', shield: 'M12 3a9 9 0 1 0 9 9M12 7a5 5 0 1 0 5 5M12 3l4-2M21 12l2 4M12 12h.1', mage: 'M14 14a4 4 0 1 1-.1 0M16 12l6-9M12 13l5-10M18 16l4-6M4 6l3 3M3 14h3', knight: 'M12 2v13M8 12h8M12 15v5M4 6v8M2 12h4M20 6v8M18 12h4', archer: 'M2 9c4 0 5 3 8 3s4-3 8-3c-1 5-4 7-8 7s-7-2-8-7zM14 5c2 0 3 2 4 2s2-2 4-2M9 19l1 3'};
const WAVE = 'M4 9v6h4l5 4V5L8 9zM17 9a4 4 0 0 1 0 6M19.5 6.5a8 8 0 0 1 0 11', MUTE = 'M4 9v6h4l5 4V5L8 9zM17 9l5 6M22 9l-5 6';
export const PORT = [];
let cards = null, chosen = false, bossE = null, lastHp = -1;
export const setMuteIcon = m => document.querySelectorAll('[data-a=mute]').forEach(b => { b.innerHTML = svg(m ? MUTE : WAVE) });
export function show(id) { for (const s of document.querySelectorAll('.scr')) if (s.id !== 'pick' || id !== null) s.hidden = s.id !== id; }
let tt; export function toast(t, ms = 2600) { const e = $('toast'); e.textContent = t; e.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => e.classList.remove('on'), ms) }
export function banner(a, b = '') { const e = $('ban'); e.children[0].textContent = a; e.children[1].textContent = b; e.classList.remove('on'); void e.offsetWidth; e.classList.add('on') }

export const hooks = { // vom Spielkern gerufen
  toast, banner,
  floor() { const th = g.arena.th; $('flo').textContent = `Ebene ${g.fl}/15 · ${th.n}`; $('wipe').classList.remove('on'); if (!g.arena.boss) banner(`Ebene ${g.fl}`, th.n); $('boss').hidden = true; if (g.fl === 1) setTimeout(() => g.on && g.fl === 1 && toast('Lauf mit dem Stick. Angriffe treffen von selbst, sobald ein Gegner nah ist.', 5000), 2300) },
  phase(p) { const w = $('wav'); w.hidden = !!g.arena?.boss; w.replaceChildren(...Array.from({length: g.ws}, (_, i) => el('i', i + 1 < g.wv || (i + 1 === g.wv && p !== 'fight') ? 'on' : i + 1 === g.wv ? 'cu' : ''))); if (p === 'travel') $('wipe').classList.add('on'); if (p !== 'pick' && cards && !chosen) hooks.autoPick(); if (p === 'over') { $('pick').hidden = true; cards = null; hooks.onOver() } },
  boss(e) { bossE = e; $('boss').hidden = !e; if (e) { const n = e.d.name; $('boss').children[0].textContent = n; banner(n, 'Boss') } },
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
  const i = S.sel, h = HEROES[i], lv = level(S.xp[h.id] || 0), own = S.own.includes(h.id), a = xpAt(lv), b = xpAt(lv + 1), n = $('info'); $('mcoin').textContent = Math.floor(S.coins); $('best').textContent = `Fünf Türme · ${Math.min(S.tc, 5)} bezwungen · ${BIOMES[S.tw].n}`; n.style.setProperty('--c', h.col);
  n.innerHTML = `<h2>${h.name}</h2><small>${h.cls} · Stufe ${lv}</small> <button class="bt" id="tpath">Pfad &amp; Skins ›</button><div class="xp"><i style="width:${Math.min(100, ((S.xp[h.id] || 0) - a) / (b - a) * 100)}%"></i></div><dl><dt>${h.wep[0]}</dt><dd>${h.wep[1]}</dd><dt>${h.ult[0]}</dt><dd>${h.ult[1]}</dd><dt>${h.pas[0]}</dt><dd>${h.pas[1]}</dd></dl>`;
  $('tpath').onclick = () => act('path');
  $('hs').replaceChildren(...HEROES.map((q, k) => { const e = el('button', (k === i ? 'sel ' : '') + (S.own.includes(q.id) ? '' : 'lk')); e.style.setProperty('--c', q.col); const im = el('img'); im.src = PORT[k]; im.alt = q.name; e.append(im); if (!S.own.includes(q.id)) e.append(el('span', '', q.price)); e.onclick = () => act(k === S.sel ? 'path' : 'sel', k); return e }));
  const p = document.querySelector('[data-a=play]'); p.textContent = own ? 'Turm wählen' : `Freischalten: ${h.price}`; p.disabled = !own && S.coins < h.price; document.querySelector('[data-a=coop]').disabled = !own }
export function forge(S, buy) { $('fcoin').textContent = Math.floor(S.coins); $('ups').replaceChildren(...META.map(m => { const l = S.up[m.id] || 0, c = metaCost(m, l), full = l >= m.max, e = el('button', 'up' + (full || S.coins < c ? ' no' : '')); e.innerHTML = svg(PERK[m.ic].ic, 'g'); e.append(el('b', '', `${m.n} ${l}/${m.max}`), el('span', 'c', full ? 'Voll' : c), el('small', '', full ? m.d(l) : `${l ? m.d(l) + ' → ' : ''}${m.d(l + 1)}`)); e.onclick = () => buy(m); return e })) }
export function path(S, act) {
  const h = HEROES[S.sel], xp = S.xp[h.id] || 0, lv = level(xp), sk = S.sk[h.id];
  $('pt').textContent = h.name; $('pl').textContent = lv >= 50 ? 'Stufe 50 · Maximum' : `Stufe ${lv} · noch ${Math.ceil(xpAt(lv + 1) - xp)} XP bis ${lv + 1}`;
  $('skins').replaceChildren(...SKINS.map(([n, need], i) => { const b = el('button', 'bt' + (i === sk ? ' p' : ''), lv >= need ? n : `${n} · ab Stufe ${need}`); b.disabled = lv < need; b.onclick = () => act('skin', i); return b }));
  const list = [[1, h.wep[0], h.wep[1]], ...PATH.map(([l, n, d]) => l === 30 ? [l, 'Neu: ' + h.x30[0], h.x30[1] + ' (alle 9 s)'] : [l, n, d])];
  $('nodes').replaceChildren(...list.map(([l, n, d]) => { const e = el('div', 'nd' + (lv >= l ? ' on' : '')); e.style.setProperty('--c', h.col); e.append(el('i', '', l), el('b', '', n), el('small', '', d), el('small', '', lv >= l ? '✓ frei' : `${Math.ceil(xpAt(l) - xp)} XP fehlen`)); return e }));
  const next = [...$('nodes').children].find(e => !e.classList.contains('on')); $('nodes').scrollLeft = next ? Math.max(0, next.offsetLeft - 200) : 0 }
// Turm-Bild je Thema: Schmuck über dem gleichen Turm
const DECO = {crypt: '<circle cx="78" cy="22" r="11" fill="#cfe8e0"/><path d="M8 118v-16h8v16zM84 118v-12h9v12z" fill="#6f8a80"/><path d="M38 34c-2 14 4 20 0 34M62 60c3 12-3 18 1 30" stroke="#3f9a5a" stroke-width="3" fill="none"/>',
  frost: '<path d="M30 30l5 16 4-16 5 22 5-22 5 14 4-14 5 19 4-19z" fill="#e8f8ff"/><path d="M6 118l10-38 8 38zM78 118l9-30 9 30z" fill="#9fe4ff"/><g fill="#fff"><circle cx="14" cy="24" r="2"/><circle cx="82" cy="44" r="2.5"/><circle cx="20" cy="60" r="1.5"/><circle cx="88" cy="14" r="1.5"/></g>',
  wood: '<g fill="#3fbf4a"><path d="M14 118C2 90 6 74 20 66c4 16 2 34-6 52zM86 118c14-24 10-44-6-52-4 18-2 36 6 52z"/><path d="M50 18c-18-12-34-4-38 8 14-6 24-2 38-8zm0 0c18-12 34-4 38 8-14-6-24-2-38-8z"/></g><path d="M34 30c4 20-6 30 0 52M66 30c-4 16 6 26 0 40" stroke="#2f8a3a" stroke-width="3" fill="none"/>',
  forge: '<path d="M32 30c-8-14 8-16 4-28 12 8 10 16 16 18 2-8 8-8 6-16 14 10 12 20 10 26z" fill="#ff7a1c"/><path d="M0 118c14-10 26 2 40-4s30 6 60-2v8H0z" fill="#ff4a10"/><path d="M47 40l5 18-7 14 6 20" stroke="#ffb040" stroke-width="2.5" fill="none"/>',
  star: '<g fill="#8894b0"><ellipse cx="24" cy="18" rx="22" ry="11"/><ellipse cx="72" cy="14" rx="26" ry="12"/></g><path d="M80 22L68 52h10L66 84l24-40H79l9-22z" fill="#ffe86a"/><path d="M12 40l-6 16M26 50l-6 16M14 78l-6 16M90 80l-6 16" stroke="#a8c8ff" stroke-width="2"/>'};
const hex = v => '#' + v.toString(16).padStart(6, '0');
const art = th => `<svg viewBox="0 0 100 120" aria-hidden="true"><rect width="100" height="120" fill="${hex(th.sky)}"/><ellipse cx="50" cy="118" rx="60" ry="30" fill="${hex(th.fog)}"/><path d="M32 118l3-84h30l3 84zM29 36v-12h7v5h9v-5h10v5h9v-5h7v12z" fill="${hex(th.wall)}"/><path d="M33 62h34M33 90h34" stroke="${hex(th.trim)}" stroke-width="3"/><path d="M45 52v-6q5-6 10 0v6zM45 80v-6q5-6 10 0v6zM43 118v-13q7-9 14 0v13z" fill="${hex(th.torch)}"/>${DECO[th.id]}</svg>`;
export function towers(S, act, inLobby) {
  $('tl').replaceChildren(...BIOMES.map((th, i) => { const open = i <= S.tc, e = el('div', 'tw' + (open ? '' : ' lk')), boss = FOES.find(f => f.id === th.bosses[2]).name; e.style.setProperty('--c', hex(th.trim)); e.innerHTML = art(th); e.append(el('h3', '', `${i + 1}. ${th.n}`), el('small', '', `${'★'.repeat(i + 1)}${'☆'.repeat(4 - i)} · 15 Ebenen`), el('small', '', `Endboss: ${boss}`), el('small', '', i < S.tc ? '✓ Bezwungen' : S.tb[i] ? `Beste Ebene ${S.tb[i]} / 15` : open ? 'Noch nicht versucht' : `Erst ${BIOMES[i - 1].n} bezwingen`)); const b = el('button', 'bt p', open ? (inLobby ? 'Wählen' : 'Besteigen') : 'Gesperrt'); b.disabled = !open; b.onclick = () => act('tplay', i); e.append(b); return e })); }
export function lobby(list, code, host, msg, tw) { $('lcode').textContent = code; const t = $('ltw'); t.textContent = tw == null ? 'Turm: …' : `Turm: ${BIOMES[tw].n}${host ? ' ›' : ''}`; t.disabled = !host; $('slots').replaceChildren(...[0, 1, 2].map(i => { const p = list[i], e = el('div', 'sl'); if (!p) { e.textContent = 'Freier Platz'; return e } const h = HEROES[p.hero], im = el('img'); e.style.setProperty('--c', h.col); im.src = PORT[p.hero]; im.alt = ''; e.append(im, el('b', '', p.name + (p.host ? ' (Gastgeber)' : '')), el('span', '', `${h.name} · Stufe ${p.lv}`)); return e })); $('lmsg').textContent = msg; const b = document.querySelector('[data-a=lgo]'); b.hidden = !host; b.disabled = list.length < 1 }
export function over(o) { $('ot').textContent = o.t; $('os').textContent = o.s; $('ost').replaceChildren(...o.st.map(([a, b, c]) => { const e = el('div', c || ''); e.append(el('b', '', a), el('small', '', b)); return e })); $('oxp').textContent = o.xp; show('over') }
export function pause() { $('plist').replaceChildren(...PERKS.filter(p => g.h.perks[p.id]).map(p => { const e = el('div', 'pl'), d = el('div'); e.style.setProperty('--c', RAR[p.r].c); e.innerHTML = svg(p.ic); d.append(el('b', '', p.n), el('div', '', p.d(g.h.perks[p.id]))); e.append(d); return e })); $('pause').hidden = false }
export function hudStart() { cards = null; bossE = null; lastHp = -1; $('pick').hidden = true; $('hud').hidden = false; const h = g.h.def; $('meP').src = PORT[g.h.i]; $('meN').textContent = h.name; $('bU').style.setProperty('--hc', h.col); $('bU').querySelector('.ic').innerHTML = `<path d="${ULTIC[h.id]}"/>`; hooks.perks(); hooks.coin(); hooks.mates() }
