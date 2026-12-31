// Oberfläche: Menüs, HUD, Buff-Karten. Fremde Texte nur über textContent.
import {HINT} from './codex.js';
import {S as SV} from './save.js';
import {SUR} from './surprise.js';
import {HEROES, PERKS, PERK, RAR, META, metaCost, BIOMES, PATH, SKINS, level, xpAt} from './data.js';
export {level};
import {ROLES} from './roles.js';
import {NEWS} from './news.js';
import {g, addPerk, offer, near} from './game.js';
import {FX} from './fx.js';
import {sfx} from './audio.js';
import {ico, ICO} from './icons.js';
import {praise, multi, badges} from './ui2.js';
export const $ = id => document.getElementById(id);
export const svg = (p, c = '') => `<svg class="${c}" viewBox="0 0 24 24"><path d="${p}"/></svg>`;
const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e };
const STAR = 'M12 3l2.5 6 6.5.5-5 4.3 1.6 6.4L12 16.7 6.4 20.2 8 13.8 3 9.5 9.5 9z';
const ULTIC = {brokk: STAR, nia: STAR, tilda: STAR, oskar: STAR, rurik: STAR, kaz: STAR, yuki: STAR, grimm: STAR, freya: STAR, zara: STAR, gnome: 'M5 20l3-6M19 20l-3-6M12 20v-5M7 14h10V9a5 5 0 0 0-10 0zM12 9V4M17 10h5', shield: 'M12 3a9 9 0 1 0 9 9M12 7a5 5 0 1 0 5 5M12 3l4-2M21 12l2 4M12 12h.1', mage: 'M14 14a4 4 0 1 1-.1 0M16 12l6-9M12 13l5-10M18 16l4-6M4 6l3 3M3 14h3', knight: 'M12 2v13M8 12h8M12 15v5M4 6v8M2 12h4M20 6v8M18 12h4', archer: 'M2 9c4 0 5 3 8 3s4-3 8-3c-1 5-4 7-8 7s-7-2-8-7zM14 5c2 0 3 2 4 2s2-2 4-2M9 19l1 3'};
// Symbole der zweiten Attacken
const SKIC = {gnome: 'M12 9a5 5 0 1 0 .1 0M12 9V5M9 5h6M5 20l2-2M19 20l-2-2', shield: 'M4 5l8-2 8 2v6c0 5-4 8-8 10-4-2-8-5-8-10zM8 11h8M13 8l3 3-3 3', mage: 'M12 3c1 4 5 6 5 10a5 5 0 0 1-10 0c0-3 3-4 5-10zM3 21h18', knight: 'M7 21v-8l-2-4M10 21V6M13 21V5M16 21V7M19 13l-3 5M7 13l3 1', archer: 'M20 5L9 16M20 5h-6M20 5v6M4 20l3-3M3 12l4 1M11 21l1-4', brokk: 'M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6zM12 8v8M8 12h8', nia: 'M4 20L17 7M17 7l-1-4 5 5zM4 12c4-1 7-5 8-9M12 21c1-4 5-7 9-8', tilda: 'M12 21v-8M12 13c-6 0-8-4-8-9 5 0 8 3 8 9zM12 13c6 0 8-4 8-9-5 0-8 3-8 9M4 21h16', oskar: 'M12 2v20M3 7l18 10M21 7L3 17M12 6l3-2M12 6L9 4M12 18l3 2M12 18l-3 2', rurik: 'M13 2L5 13h6l-2 9 10-13h-6l3-7z', kaz: 'M12 3c3 3 4 7 3 12H9C8 10 9 6 12 3zM9 12l-4 4 4-1M15 12l4 4-4-1M10 18l2 4 2-4', yuki: 'M2 9h13a3 3 0 1 0-3-3M2 14h17a3 3 0 1 1-3 3M2 19h8', grimm: 'M12 3a7 7 0 0 0-7 7v10l3-2 2 2 2-2 2 2 2-2 3 2V10a7 7 0 0 0-7-7zM9 10h.1M15 10h.1', freya: 'M12 7a5 5 0 1 0 .1 0M12 1v3M12 20v3M1 12h3M20 12h3M4 4l2 2M18 18l2 2M4 20l2-2M18 6l2-2', zara: 'M4 20c4 0 6-3 8-7l8-9M12 13l6 3M14 5l6-1-1 6M4 8l4 2'};
const WAVE = 'M4 9v6h4l5 4V5L8 9zM17 9a4 4 0 0 1 0 6M19.5 6.5a8 8 0 0 1 0 11', MUTE = 'M4 9v6h4l5 4V5L8 9zM17 9l5 6M22 9l-5 6';
export const PORT = [];
for (const k in ICO) document.querySelectorAll('.i-' + k).forEach(e => { e.outerHTML = ico(k) });
let cards = null, chosen = false, bossE = null, lastHp = -1;
export const setMuteIcon = m => document.querySelectorAll('[data-a=mute]').forEach(b => { b.innerHTML = svg(m ? MUTE : WAVE) });
export function show(id) { for (const s of document.querySelectorAll('.scr')) if (s.id !== 'pick' || id !== null) s.hidden = s.id !== id; }
let tt; export function toast(t, ms = 2600) { const e = $('toast'); e.textContent = t; e.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => e.classList.remove('on'), ms) }
export function banner(a, b = '') { const e = $('ban'); e.children[0].textContent = a; e.children[1].textContent = b; e.classList.remove('on'); void e.offsetWidth; e.classList.add('on') }

export const hooks = { // vom Spielkern gerufen
  toast, banner, praise, multi,
  hint(k) { if (!HINT[k] || SV.hk.includes(k)) return; SV.hk.push(k); toast(HINT[k], 3400) },
  floor() { const th = g.arena.th; $('flo').textContent = `Ebene ${g.fl}/15 · ${th.n}`; $('wipe').classList.remove('on'); if (!g.arena.boss) banner(`Ebene ${g.fl}`, g.sur ? SUR[g.sur][0] : th.n); $('boss').hidden = true; if (g.fl === 1) setTimeout(() => g.on && g.fl === 1 && toast('Lauf mit dem Stick. Angriffe treffen von selbst, sobald ein Gegner nah ist.', 5000), 2300); else if (g.sur) { const f = g.fl; setTimeout(() => g.on && g.fl === f && toast(SUR[g.sur][1], 3800), 1500) } },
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
$('reroll').onclick = () => { if (!g.rerolls || chosen || !cards) return; g.rerolls--; cards = offer(3, g.arena.boss ? 2 : g.sur === 'luck' ? 1 : 0); draw(); sfx('card') };
export function take(i) { if (!cards || chosen || !cards[i]) return; chosen = true; const p = cards[i]; $('cards').children[i]?.classList.add('ch'); addPerk(p.id); sfx(p.r > 2 ? 'legend' : 'pick'); setTimeout(() => { if (chosen) { cards = null; if (g.net && g.ph === 'pick') { $('cards').replaceChildren(el('p', '', 'Warte auf deine Gefährten …')); $('reroll').hidden = true } else $('pick').hidden = true } }, 380) }

// ---------- pro Bild ----------
const ring = (b, v) => { const s = (283 * (1 - v)).toFixed(0); if (b._s !== s) { b._s = s; b.querySelector('.v').style.strokeDashoffset = s } };
export function hud() {
  const h = g.h; if (!h) return; const f = Math.max(0, h.hp / g.S.hp), k = Math.round(h.hp) + '/' + g.S.hp; if (k !== lastHp) { lastHp = k; const b = document.querySelector('#me .bar'); b.classList.toggle('lo', f < .3); b.children[0].style.transform = b.children[1].style.transform = `scaleX(${f})`; b.children[2].textContent = Math.ceil(h.hp) + ' / ' + g.S.hp }
  ring($('bD'), 1 - h.dg / (2.1 * g.S.dcd)); ring($('bU'), h.ult); { const b = $('bS'), t = h.scd > 0 ? Math.ceil(h.scd) : ''; ring(b, 1 - h.scd / (h.def.x2[2] * g.S.scd)); b.classList.toggle('rdy', !t && !h.down); if (b._t !== t) { b._t = t; b.lastChild.textContent = t } } $('bU').classList.toggle('rdy', h.ult >= 1 && !h.down); if (bossE) { const u = Math.max(0, bossE.hp / bossE.max), b = $('boss').children[1]; b.children[0].style.transform = b.children[1].style.transform = `scaleX(${u})` } for (const m of g.mates.values()) if (m.bar) m.bar.style.transform = `scaleX(${m.max ? Math.min(1, m.hp / m.max) : 0})`;
  if (!$('pick').hidden) { $('ptime').textContent = g.net ? `${Math.ceil(g.tl ?? 25)} s` : ''; if (!cards && g.ph !== 'pick') $('pick').hidden = true } }
export function bars(cam) { return c => { if (!g.h || !g.arena) return; const bar = (x, y, w, f, col) => { c.fillStyle = 'rgba(8,6,14,.8)'; c.fillRect(x - w / 2 - 1.5, y - 1.5, w + 3, 7); c.fillStyle = col; c.fillRect(x - w / 2, y, w * Math.max(0, f), 4) };
  for (const e of g.foes) if (!e.d.boss && e.hp < e.max && e.born > .5) { const [x, y] = FX.proj(cam, e.x, 1.55 * e.sc + (e.d.fly ? 1.1 : .35), e.z); bar(x, y, e.elite ? 46 : 28, e.hp / e.max, e.elite ? '#ffb43a' : '#ff5a48') }
  const h = g.h; { const [x, y] = FX.proj(cam, h.x, 2.35 * g.S.size, h.z); if (h.down) { c.font = '800 15px Alegreya'; c.fillStyle = '#ffb0a0'; c.fillText(g.net ? 'Ein Gefährte muss neben dir stehen' : '', x, y - 8); if (h.rev > 0) bar(x, y, 60, h.rev, '#8fffd0') } else if (h.hp < g.S.hp) bar(x, y, 40, h.hp / g.S.hp, '#6fe07a') }
  c.font = '800 13px Alegreya'; for (const m of g.mates.values()) { const [x, y] = FX.proj(cam, m.x, 2.4, m.z); c.fillStyle = m.down ? '#ff8a7a' : m.def.col; c.lineWidth = 3; c.strokeStyle = '#0d0b14cc'; const t = m.down ? 'Hilf mir!' : m.name; c.strokeText(t, x, y - 5); c.fillText(t, x, y - 5); arrow(c, x, y + 25, m.def.col) }
  if (g.foes.length && g.foes.length < 5) for (const e of g.foes) { const [x, y] = FX.proj(cam, e.x, .8, e.z); arrow(c, x, y, '#ff5a48') } } }
function arrow(c, x, y, col) { const W = FX.W, H = FX.H; if (x > 0 && x < W && y > 0 && y < H) return; const X = Math.min(W - 22, Math.max(22, x)), Y = Math.min(H - 22, Math.max(22, y)), a = Math.atan2(y - Y, x - X); c.save(); c.translate(X, Y); c.rotate(a); c.fillStyle = col; c.beginPath(); c.moveTo(12, 0); c.lineTo(-8, 9); c.lineTo(-3, 0); c.lineTo(-8, -9); c.fill(); c.restore() }

// ---------- Menüs ----------
let tab = 0;
const stat = (n, v) => `<div class="st"><span>${n}</span><i><b style="width:${Math.round(Math.min(1, Math.max(.08, v)) * 100)}%"></b></i></div>`;
export const ORDER = Object.keys(ROLES).flatMap(r => HEROES.map((h, i) => [h, i]).filter(([h]) => h.role === r).map(([, i]) => i));
export function menu(S, act) {
  const i = S.sel, h = HEROES[i], ro = ROLES[h.role], lv = level(S.xp[h.id] || 0), own = S.own.includes(h.id), a = xpAt(lv), b = xpAt(lv + 1), n = $('info'); $('mcoin').textContent = Math.floor(S.coins); $('best').textContent = `${BIOMES[S.tw].n} · ${Math.min(S.tc, BIOMES.length)} von ${BIOMES.length} Türmen bezwungen`; $('nb').hidden = S.seen === NEWS[0].v; badges(); n.style.setProperty('--c', h.col); n.style.setProperty('--rc', ro.c);
  const ab = [['Angriff', h.wep, 'M4 20l3-3M7 14l3 3M9 15L20 4M20 4h-4M20 4v4'], [`Fähigkeit · ${h.x2[2]} s`, h.x2, SKIC[h.id]], ['Ultimate', h.ult, ULTIC[h.id]], ['Passiv', h.pas, 'M12 4v16M4 12h16M7 7l10 10M17 7L7 17']], t = ab[tab];
  n.innerHTML = `<div class="hd"><span class="role">${svg(ro.ic)}${ro.n}</span><button class="bt m" id="tpath">Pfad &amp; Skins</button></div><h2>${h.name}</h2><div class="lv"><small>${h.cls}</small><b>Stufe ${lv}</b><div class="xp"><i style="width:${Math.min(100, ((S.xp[h.id] || 0) - a) / (b - a) * 100)}%"></i></div></div><div class="sts">${stat('Leben', h.hp / 215)}${stat('Schaden', h.dmg * h.as / 38)}${stat('Tempo', (h.spd - 4) / 2.5)}${stat('Reichweite', h.rng / 9.5)}</div><div class="abs">${ab.map((q, k) => `<button class="${k === tab ? 'on' : ''}" aria-label="${q[0]}: ${q[1][0]}">${svg(q[2])}</button>`).join('')}</div><p class="ad"><b>${t[1][0]}</b> <em>${t[0]}</em><br>${t[1][1]}</p>`;
  n.querySelectorAll('.abs button').forEach((e, k) => e.onclick = () => { tab = k; sfx('tap'); menu(S, act) });
  $('tpath').onclick = () => act('path');
  $('hs').replaceChildren(...ORDER.map(k => { const q = HEROES[k], ok = S.own.includes(q.id), e = el('button', (k === i ? 'sel ' : '') + (ok ? '' : 'lk')); e.style.setProperty('--c', q.col); e.style.setProperty('--rc', ROLES[q.role].c); const im = el('img'); im.src = PORT[k]; im.alt = `${q.name}, ${ROLES[q.role].n}`; e.innerHTML = svg(ROLES[q.role].ic, 'ri'); e.prepend(im); if (!ok) e.append(el('span', '', q.price)); e.onclick = () => act(k === S.sel ? 'path' : 'sel', k); return e }));
  const p = document.querySelector('[data-a=play]'); p.textContent = own ? 'Turm wählen' : `Freischalten: ${h.price}`; p.disabled = !own && S.coins < h.price; document.querySelector('[data-a=coop]').disabled = !own }
// ---------- Einstellungen und Updates ----------
const SETS = [['gfx', 'Grafik', 'Ultra braucht ein starkes Handy.', ['Normal', 'Shader', 'Ultra']], ['mute', 'Ton', 'Alles stumm schalten.', [['An', false], ['Aus', true]]], ['mv', 'Musik', 'Lautstärke der Musik.', 10], ['sv', 'Effekte', 'Lautstärke von Treffern und Fähigkeiten.', 10], ['vib', 'Vibration', 'Bei Ultis und großen Treffern.', [['An', true], ['Aus', false]]], ['shk', 'Kamerawackeln', 'Bei harten Treffern und Explosionen.', ['Aus', 'Wenig', 'Voll']], ['num', 'Schadenszahlen', 'Zahlen über getroffenen Gegnern.', [['An', true], ['Aus', false]]], ['cd', 'Kamera-Abstand', 'Weit zeigt mehr von der Karte.', ['Nah', 'Normal', 'Weit']], ['left', 'Steuerung', 'Linkshänder tauscht Stick und Knöpfe.', [['Rechts', false], ['Links', true]]]];
export function settings(S, set) {
  const top = $('sets').scrollTop; $('sets').replaceChildren(...SETS.map(([k, n, d, o]) => { const e = el('div', 'se'), t = el('div'), c = el('div', 'sc'); t.append(el('b', '', n), el('small', '', d));
    if (o === 10) { const r = el('input'); r.type = 'range'; r.min = 0; r.max = 10; r.value = S[k]; r.setAttribute('aria-label', n); r.style.setProperty('--v', S[k] * 10 + '%'); r.oninput = () => r.style.setProperty('--v', r.value * 10 + '%'); r.onchange = () => set(k, +r.value); c.append(r) }
    else c.append(...o.map((q, i) => { const [l, v] = Array.isArray(q) ? q : [q, i], b = el('button', S[k] === v ? 'on' : '', l); b.setAttribute('aria-pressed', S[k] === v); b.onclick = () => set(k, v); return b }));
    e.append(t, c); return e })); $('sets').scrollTop = top }
export function news() { $('nl').replaceChildren(...NEWS.map((n, i) => { const e = el('section', i ? '' : 'new'), h = el('h3', '', n.t); h.prepend(el('i', '', n.v)); const u = el('ul'); u.append(...n.l.map(([a, b]) => { const l = el('li', '', b); l.prepend(el('b', '', a)); return l })); e.append(h, u); return e })); return NEWS[0].v }
const RC = {hp: '#ff5f7a', dmg: '#ff8a3a', as: '#ffd23a', arm: '#5fa8ff', crit: '#ff5fd0', ult: '#6fe08a', gold: '#3fe0ff', luck: '#9be04a', roll: '#b88aff', start: '#ffb43a'};
export function forge(S, buy) { $('fcoin').textContent = Math.floor(S.coins).toLocaleString('de'); $('ups').replaceChildren(...META.map(m => { const l = S.up[m.id] || 0, c = metaCost(m, l), full = l >= m.max, e = el('button', 'up' + (full ? ' full' : S.coins < c ? ' no' : '')), t = el('div'), pips = el('div', 'pip'), p = el('span', 'c'); e.style.setProperty('--c', RC[m.id]); e.innerHTML = `<span class="med">${svg(PERK[m.ic].ic, 'g')}</span>`;
  t.append(el('b', '', m.n), el('small', '', full ? m.d(l) : `${l ? m.d(l).match(/\+?\d+/)[0] + ' → ' : ''}${m.d(l + 1)}`)); pips.append(...Array.from({length: m.max}, (_, k) => el('i', k < l ? 'on' : ''))); pips.setAttribute('aria-label', `Stufe ${l} von ${m.max}`); if (full) p.textContent = 'Voll'; else { p.innerHTML = ico('gem'); p.append(c.toLocaleString('de')) } e.append(t, p, pips); e.onclick = () => buy(m); return e })) }
export function path(S, act) {
  const h = HEROES[S.sel], xp = S.xp[h.id] || 0, lv = level(xp), sk = S.sk[h.id];
  $('pt').textContent = h.name; $('pl').textContent = lv >= 50 ? 'Stufe 50 · Maximum' : `Stufe ${lv} · noch ${Math.ceil(xpAt(lv + 1) - xp)} XP bis ${lv + 1}`;
  $('skins').replaceChildren(...SKINS.map(([n, need], i) => { const b = el('button', 'bt' + (i === sk ? ' p' : ''), lv >= need ? n : `${n} · ab Stufe ${need}`); b.disabled = lv < need; b.onclick = () => act('skin', i); return b }));
  const list = [[1, h.wep[0], h.wep[1]], ...PATH.map(([l, n, d]) => l === 30 ? [l, 'Neu: ' + h.x30[0], h.x30[1] + ' (alle 9 s)'] : [l, n, d])];
  const PIC = {2: 'spd', 3: 'ult', 5: 'hp', 10: 'as', 40: 'dmg'}, nx = list.find(q => lv < q[0])?.[0];
  $('nodes').replaceChildren(...list.map(([l, n, d], i) => { const on = lv >= l, e = el('div', 'nd' + (on ? ' on' : l === nx ? ' nx' : '')), prev = i ? xpAt(list[i - 1][0]) : 0, f = on ? 1 : Math.max(0, (xp - prev) / (xpAt(l) - prev)), pic = el('div', 'npic s' + l), bar = el('div', 'nbar'); e.style.setProperty('--c', h.col);
    if (l === 20 || l === 50) { const im = el('img'); im.src = PORT[S.sel]; im.alt = ''; pic.append(im) } else pic.innerHTML = l === 1 || l === 30 ? svg(l === 1 ? SKIC[h.id] : ULTIC[h.id]) : svg(PERK[PIC[l]]?.ic || PERK.dmg.ic); pic.append(el('i', '', l)); bar.style.setProperty('--f', f * 100 + '%'); e.append(pic, el('b', '', n), el('small', '', d), bar, el('small', 'nst', on ? 'Freigeschaltet' : l === nx ? `noch ${Math.ceil(xpAt(l) - xp).toLocaleString('de')} XP` : `ab Stufe ${l}`)); return e }));
  const next = [...$('nodes').children].find(e => !e.classList.contains('on')); $('nodes').scrollLeft = next ? Math.max(0, next.offsetLeft - 200) : 0 }
export function lobby(list, code, host, msg, tw) { $('lcode').textContent = code; const t = $('ltw'); t.textContent = tw == null ? 'Turm: …' : `Turm: ${BIOMES[tw].n}${host ? ' ›' : ''}`; t.disabled = !host; $('slots').replaceChildren(...[0, 1, 2].map(i => { const p = list[i], e = el('div', 'sl'); if (!p) { e.textContent = 'Freier Platz'; return e } const h = HEROES[p.hero], im = el('img'); e.style.setProperty('--c', h.col); im.src = PORT[p.hero]; im.alt = ''; e.append(im, el('b', '', p.name + (p.host ? ' (Gastgeber)' : '')), el('span', '', `${ROLES[h.role].n} · ${h.name} · Stufe ${p.lv}`)); return e })); $('lmsg').textContent = msg; const b = document.querySelector('[data-a=lgo]'); b.hidden = !host; b.disabled = list.length < 1 }
export function over(o) { $('ot').textContent = o.t; $('os').textContent = o.s; $('ost').replaceChildren(...o.st.map(([a, b, c]) => { const e = el('div', c || ''); e.append(el('b', '', a), el('small', '', b)); return e })); $('oxp').textContent = o.xp; show('over') }
export function pause() { $('plist').replaceChildren(...PERKS.filter(p => g.h.perks[p.id]).map(p => { const e = el('div', 'pl'), d = el('div'); e.style.setProperty('--c', RAR[p.r].c); e.innerHTML = svg(p.ic); d.append(el('b', '', p.n), el('div', '', p.d(g.h.perks[p.id]))); e.append(d); return e })); $('pause').hidden = false }
export function hudStart() { cards = null; bossE = null; lastHp = -1; $('pick').hidden = true; $('hud').hidden = false; const h = g.h.def; $('meP').src = PORT[g.h.i]; $('meN').textContent = h.name; $('bU').style.setProperty('--hc', h.col); $('bU').querySelector('.ic').innerHTML = `<path d="${ULTIC[h.id]}"/>`; $('bS').style.setProperty('--hc', h.col); $('bS').querySelector('.ic').innerHTML = `<path d="${SKIC[h.id]}"/>`; hooks.perks(); hooks.coin(); hooks.mates() }
