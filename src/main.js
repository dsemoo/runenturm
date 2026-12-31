// Start, Bildschleife, Eingabe, Menü- und Koop-Ablauf
import {TRACKS, pick} from './tracks.js';
import * as T from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {MAT} from './geo.js';
import {rig, animate} from './models.js';
import {FX, uLin} from './fx.js';
import {makePost, Q} from './post.js';
import {buildArena, buildAir} from './world.js';
import {buzz} from './haptic.js';
import {HEROES, FOES, BIOMES, metaCost} from './data.js';
import {g, start, end, step, dodge, ult, skill, skinned, str} from './game.js';
import * as UI from './ui.js';
import {$, show, toast} from './ui.js';
import * as U2 from './ui2.js';
import {towerModel} from './tower.js';
import {PAGES} from './codex.js';
import {track, grant, openChest, CHEST} from './rewards.js';
import {unlock, setMute, setVol, music, sfx, suspend} from './audio.js';
import {S, save, onChange} from './save.js';
import {Net, cleanName} from './net.js';

const R = new T.WebGLRenderer({canvas: $('gl'), antialias: true, powerPreference: 'high-performance'}); R.toneMapping = T.NeutralToneMapping; R.toneMappingExposure = 1.08; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFShadowMap;
const scene = new T.Scene(), cam = new T.PerspectiveCamera(34, 2, .5, 120); { const p = new T.PMREMGenerator(R); scene.environment = p.fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .38; p.dispose() }
const sun = new T.DirectionalLight(0xffffff, 2.2), hemi = new T.HemisphereLight(0xffffff, 0x444444, 1), own = new T.PointLight(0xffd8a0, 9, 9, 1.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, {left: -15, right: 15, top: 15, bottom: -15, near: 1, far: 50}); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03; sun.shadow.intensity = .82; scene.add(sun, sun.target, hemi, own);
FX.init(scene, $('ov')); const air = buildAir(scene), post = makePost(R, scene, cam, sun);
// Automatische Tests laufen ohne Grafikkarte, dort bleibt der Shader aus (#shader erzwingt ihn)
const wantQ = () => navigator.webdriver && !location.hash.includes('shader') ? 0 : post.ok ? S.gfx : 0;
Q.on = wantQ(); const dprOf = () => Math.min([2.5, 1.8, 2.5][Q.on], devicePixelRatio || 1);
let dprMax = dprOf(), ratio = dprMax, portrait = false;
function size() { const w = innerWidth, h = innerHeight; R.setPixelRatio(ratio); R.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); FX.W = w; FX.H = h; FX.dpr = dprMax; $('ov').width = w * dprMax; $('ov').height = h * dprMax; FX.uK.value = h * ratio / 2 / Math.tan(cam.fov * Math.PI / 360); const p = h > w; if (p && !portrait) { $('rot').hidden = false; setTimeout(() => $('rot').hidden = true, 5000) } if (!p) $('rot').hidden = true; portrait = p }
addEventListener('resize', size); size();
function setQ(q) { Q.on = q; dprMax = ratio = dprOf(); size(); const a = g.arena || mArena; if (a) theme(a.th) }
function theme(th) { scene.fog = new T.Fog(th.fog, 24, 62); scene.background = new T.Color(th.sky); sun.color.set(th.sun); sun.intensity = th.sunI * (Q.on ? 2.1 : 1); hemi.color.set(th.hemi[0]); hemi.groundColor.set(th.hemi[1]); hemi.intensity = th.hemiI * (Q.on ? .34 : 1); scene.environmentIntensity = Q.on ? .28 : .38; uLin.value = Q.on ? 2.2 : 1; post.theme(th); own.color.set(th.torch).lerp(new T.Color(0xffe0b0), .5); air.set(th) }

// Porträts einmalig aus den echten Figuren
function portraits() { const s = new T.Scene(); s.environment = scene.environment; s.environmentIntensity = .5; const l = new T.DirectionalLight(0xfff0d8, 3); l.position.set(-3, 4, 5); s.add(l, new T.HemisphereLight(0xbcd0ff, 0x503a5a, 1.4)); const c = new T.PerspectiveCamera(22, 1, .1, 30), cv = document.createElement('canvas'); cv.width = cv.height = 256; R.setPixelRatio(1); R.setSize(256, 256, false); R.setClearColor(0, 0);
  for (const h of HEROES) { const m = rig(h.rig).make(MAT.norm); m.ph = 0; animate(m, {t: 1, spd: 0, atk: -1, kind: h.kind}, 0); s.add(m.g); m.g.rotation.y = .4; m.g.updateMatrixWorld(true); const p = m.B.head.getWorldPosition(new T.Vector3()); c.position.set(0, p.y + .35, 3.5); c.lookAt(0, p.y + .06, 0); R.render(s, c); const x = cv.getContext('2d'); x.clearRect(0, 0, 256, 256); x.drawImage(R.domElement, 0, 0); UI.PORT.push(cv.toDataURL()); s.remove(m.g); m.dispose() } size() }

// ---------- Menüszene ----------
let mTw = -1, mArena = null, mHero = null, mSel = -1, mRing = null;
function menuScene(on) { if (on) stageOff(); if (!on) { if (mArena) { mArena.dispose(); mArena = null } if (mHero) { scene.remove(mHero.g); mHero.dispose(); mHero = null; mSel = -1 } if (mRing) { FX.drop(mRing); mRing = null } return }
  if (mArena && mTw !== S.tw) { mArena.dispose(); mArena = null; mSel = -1; if (mHero) { scene.remove(mHero.g); mHero.dispose(); mHero = null } }
  if (!mArena) { FX.clear(); mTw = S.tw; mArena = buildArena(scene, 1, 77, true, S.tw); theme(mArena.th); air.weather(mArena.wx); music(TRACKS.menu) }
  if (mSel !== S.sel) { mSel = S.sel; if (mHero) { scene.remove(mHero.g); mHero.dispose() } const h = HEROES[S.sel]; mHero = rig(skinned(h, S.sk[h.id])).make(MAT.norm); mHero.k = h.kind; mHero.t = 0; scene.add(mHero.g); if (mRing) FX.drop(mRing); mRing = FX.decal({m: 5, x: 0, z: 0, r: 1.7, c: h.col, life: 1e9, add: 1}); FX.burst(0, .3, 0, h.col, 26, 3, .5, .8, {g: -4}) } }
// Bühne: Turmmodell (Auswahl, Sieg) oder Truhe statt Held
let mShow = null, halo = null;
const mkHalo = () => { const c = document.createElement('canvas'), x = c.getContext('2d'); c.width = c.height = 512; x.translate(256, 256); const gr = (r, a) => { const q = x.createRadialGradient(0, 0, 0, 0, 0, r); q.addColorStop(0, `rgba(255,255,255,${a})`); q.addColorStop(.45, `rgba(255,255,255,${a * .35})`); q.addColorStop(1, 'rgba(255,255,255,0)'); return q }; x.fillStyle = gr(256, .55); x.fillRect(-256, -256, 512, 512); x.fillStyle = gr(250, .42); for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283; x.beginPath(); x.moveTo(0, 0); x.arc(0, 0, 256, a, a + .22); x.fill() } return new T.Mesh(new T.PlaneGeometry(1, 1), new T.MeshBasicMaterial({map: new T.CanvasTexture(c), transparent: true, depthWrite: false, fog: false, blending: T.AdditiveBlending})) };
function stage(kind, k, side) { menuScene(false); stageOff(); g.arena || FX.clear(); const m = kind === 'tower' ? {g: towerModel(BIOMES[k].id)} : kind === 'foe' ? foeRig(k, S.kl[k] ? MAT.norm : DARK) : rig('chest~c' + k).make(MAT.norm); mShow = {kind, k, side, m, t: 0, r: -.4}; scene.add(m.g); const th = BIOMES[kind === 'tower' ? k : kind === 'foe' ? side : S.tw]; theme(th); air.weather('clear'); air.floor.visible = false; if (kind !== 'chest') { halo ||= mkHalo(); halo.material.color.set(th.torch); scene.add(halo) } if (kind === 'chest') { m.g.position.y = 6; mShow.ring = FX.decal({m: 5, x: 0, z: 0, r: 2, c: CHEST[k].c, life: 1e9, add: 1}) } }
function stageOff() { if (!mShow) return; air.floor.visible = true; scene.remove(mShow.m.g); if (halo) scene.remove(halo); mShow.m.dispose ? mShow.m.dispose() : mShow.m.g.geometry.dispose(); if (mShow.ring) FX.drop(mShow.ring); mShow = null }
function stageTick(rdt) { const s = mShow, m = s.m; s.t += rdt; if (s.kind === 'tower') { m.g.rotation.y = s.r += rdt * .45; const k = Math.min(1, s.t * 1.8), b = 1 - (1 - k) ** 3; m.g.scale.setScalar(.33 * b); m.g.position.set(0, .15 + Math.sin(s.t * .9) * .05, 0); cam.position.set(0, 1.9, portrait ? 13 : 8.2); ct.set(s.side * (portrait ? 0 : 1.55), portrait ? .2 : 1.05, 0); cam.position.x = ct.x; halo.position.set(0, 1.4, -4); halo.scale.setScalar((portrait ? 11 : 12) * b); halo.rotation.z = s.t * .08; return } if (s.kind === 'foe') { const z = 2.35 / m.big, c = s.t % 4, sd = portrait ? 0 : 1.15; m.g.rotation.y = s.r += rdt * .5; m.g.scale.setScalar(z * Math.min(1, s.t * 5)); m.g.position.set(0, 1.25 - m.mid.y * z, 0); animate(m, {t: s.t, spd: 0, atk: c > 2.8 && c < 3.7 ? (c - 2.8) / .9 : -1, kind: m.d.kind, fly: m.d.fly ? 1 : 0}, rdt); cam.position.set(sd, 1.9, portrait ? 9.5 : 6); ct.set(sd, portrait ? 2.1 : 1, 0); halo.position.set(0, 1.3, -3); halo.scale.setScalar(portrait ? 7 : 8); halo.rotation.z = s.t * .08; return }
  const y = s.open ? 0 : Math.max(0, 6 - s.t * s.t * 30); if (y === 0 && !s.land) { s.land = 1; sfx('slam'); FX.shake(.4); FX.puff(0, .2, 0, 0xb0a890, 10, 3, 1) } m.g.position.y = y; const w = s.open ? 0 : Math.max(0, Math.sin(s.t * 2.2)) ** 6; m.g.rotation.set(0, .35 + Math.sin(s.t * 40) * .05 * w, Math.sin(s.t * 46) * .05 * w); m.g.scale.setScalar(1.7);
  if (s.open) { s.open += rdt; m.B.lid.rotation.x += (-1.9 - m.B.lid.rotation.x) * Math.min(1, rdt * 11); for (let i = 0; i < 2; i++) FX.spark((Math.random() - .5) * 1.3, 1, (Math.random() - .5) * .7, new T.Color(CHEST[s.k].c).getHex(), .55, 1, 6) } cam.position.lerp(cp.set(0, 2.5, portrait ? 8.5 : 5.6), .2); ct.set(0, portrait ? .8 : 1.2, 0) }
function openIt(i) { show('open'); stage('chest', i); $('open').onclick = () => { if (!mShow?.land || mShow.open) return; const l = openChest(S, i); if (!l) return; mShow.open = .01; save(); sfx('chest'); const c = new T.Color(CHEST[i].c).getHex(); FX.burst(0, 1, 0, c, 70, 8, .8, 1.2); FX.flash(0, 2, 0, c, 90); FX.shake(.5); buzz([30, 40, 60]); setTimeout(() => U2.got(l, CHEST[i].n, () => S.ch[i] ? openIt(i) : act('chest')), 650) } }
let thumbs = 0; function mkThumbs() { if (thumbs++) return; const s = new T.Scene(); s.environment = scene.environment; s.environmentIntensity = .5; const l = new T.DirectionalLight(0xfff0d8, 3); l.position.set(-4, 7, 7); s.add(l, new T.HemisphereLight(0xbcd0ff, 0x503a5a, 1.2)); const c = new T.PerspectiveCamera(24, 1, 1, 60), cv = document.createElement('canvas'); cv.width = cv.height = 160; const u = uLin.value; uLin.value = 1; R.setPixelRatio(1); R.setSize(160, 160, false); R.setClearColor(0, 0); c.position.set(0, 6.5, 27); c.lookAt(0, 3.1, 0);
  for (const b of BIOMES) { const m = towerModel(b.id); m.rotation.y = .35; s.add(m); R.render(s, c); const x = cv.getContext('2d'); x.clearRect(0, 0, 160, 160); x.drawImage(R.domElement, 0, 0); U2.THUMB.push(cv.toDataURL()); s.remove(m); m.geometry.dispose() } uLin.value = u; size() }
function toMenu() { end(); net?.leave(); net = null; $('hud').hidden = true; $('wipe').classList.remove('on'); $('pick').hidden = true; menuScene(true); show('menu'); UI.menu(S, act) }

// ---------- Lauf ----------
let banked = 0, xpB = 0;
function bank() { if (!g.h) return; const c = Math.floor(g.coins) - banked; const x = Math.round(g.kills + (g.fl - 1) * 12 * (1 + g.tw * .5) + g.bossKills * 60) - xpB; banked += c; xpB += x; S.coins += c; S.xp[g.h.def.id] += Math.max(0, x); S.best = Math.max(S.best, g.fl); for (const k in g.kl) S.kl[k] = (S.kl[k] || 0) + g.kl[k]; g.kl = {}; track(S, g.st, Date.now()); g.st = {}; S.tb[g.tw] = Math.max(S.tb[g.tw], g.fl); save() }
function run(o) { menuScene(false); stageOff(); banked = 0; xpB = 0; g.hostGone = 0; g.ui = UI.hooks; UI.hooks.bank = bank; UI.hooks.onOver = over; const h = HEROES[S.sel]; show(null); $('menu').hidden = true; start({scene, hero: S.sel, skin: S.sk[h.id], lvl: UI.level(S.xp[h.id]), up: S.up, seed: Math.random() * 1e9 | 0, tw: S.tw, ...o}); UI.hudStart(); if (g.arena) theme(g.arena.th) }
function over() { const lv0 = UI.level(S.xp[g.h.def.id]), won = g.fl >= 15 && !!g.chest; bank(); if (won) { const first = S.tc <= g.tw, p = (800 + 250 * g.tw) * (first ? 2 : 1); S.tc = Math.max(S.tc, g.tw + 1); S.coins += p; banked += p; g.first = first; track(S, {win: 1}, Date.now()) } const box = won ? g.first ? 3 : 2 : g.fl > 10 ? 1 : g.fl > 5 ? 0 : -1; if (box >= 0) grant(S, ['t', box]); S.runs++; save(true); const lv = UI.level(S.xp[g.h.def.id]); setTimeout(() => { if (!g.on || g.ph !== 'over') return; $('hud').hidden = true; const st = [[g.kills, 'Gegner'], [g.bossKills, g.bossKills === 1 ? 'Boss' : 'Bosse'], [Math.round(g.dealt).toLocaleString('de'), 'Schaden'], ['+' + banked.toLocaleString('de'), 'Runensplitter', 'c'], ...(box >= 0 ? [['1', CHEST[box].n, 't' + box]] : [])], xp = `${g.h.def.name}: +${xpB} Erfahrung${lv > lv0 ? `, jetzt Stufe ${lv}` : ''}`;
  if (won) { const i = g.tw, last = i >= BIOMES.length - 1; end(); stage('tower', i, 1); show('win'); U2.win({n: BIOMES[i].n, st, xp, next: last ? 'Du hast alle Türme bezwungen!' : g.first ? `Neuer Turm frei: ${BIOMES[i + 1].n}` : 'Wieder ganz oben'}); $('wag').textContent = net && !g.hostGone ? 'Zur Lobby' : 'Weiter'; return }
  UI.over({t: g.hostGone ? 'Der Gastgeber ist weg' : 'Der Turm hat gesiegt', s: g.hostGone ? 'Deine Beute ist gesichert.' : g.fl >= S.best ? `Neue Bestmarke: Ebene ${g.fl}` : `Du bist bis Ebene ${g.fl} gekommen.`, st: [[g.fl, 'Ebene'], ...st], xp}); document.querySelector('#over [data-a=oagain]').textContent = net && !g.hostGone ? 'Zur Lobby' : 'Nochmal' }, won ? 3000 : 900) }

// ---------- Koop ----------
let net = null, rn = 0, lastRn = -1, joinT = 0, order = [];
const myName = () => cleanName(S.name || $('nm').value);
async function open(host) {
  unlock(); S.name = $('nm').value.trim() ? cleanName($('nm').value) : ''; save(); const code = host ? String(1000 + Math.random() * 9000 | 0) : $('code').value.replace(/\D/g, ''); if (code.length !== 4) { $('cerr').textContent = 'Der Code hat vier Ziffern.'; return } $('cerr').textContent = 'Verbinde …'; const bs = document.querySelectorAll('#coop .bt'); bs.forEach(b => b.disabled = true);
  try { const n = await Net.open(code, host); if ($('coop').hidden) { n.leave(); return } if (host) { await new Promise(r => setTimeout(r, 500)); if (n.peers().some(p => p.host && p.age < 4000)) { n.leave(); bs.forEach(b => b.disabled = false); return open(true) } } net = n; rn = Date.now() % 1e9 | 0; lastRn = -1; joinT = 0; order = []; $('cerr').textContent = ''; show('lobby'); menuScene(true); net.iv = setInterval(lobbyTick, 150); lobbyTick() } catch (e) { $('cerr').textContent = e.message } bs.forEach(b => b.disabled = false) }
function lobbyTick() {
  if (!net || g.on || document.hidden) return; const ps = net.peers().filter(p => p.age < 5000), me = {id: net.me, name: myName(), hero: S.sel, lv: UI.level(S.xp[HEROES[S.sel].id]), host: net.host}; const base = {n: me.name, sk: S.sk[HEROES[S.sel].id], h: S.sel, lv: me.lv, p: null, D: null};
  if (net.host) { order = order.filter(i => ps.some(p => p.id === i)); for (const p of ps) if (!p.host && !order.includes(p.id)) order.push(p.id); const l = order.slice(0, 2).map(i => ps.find(p => p.id === i)); net.send({...base, c: 'h', ph: 'lobby', rn, pl: [net.me, ...order.slice(0, 2)].filter(Boolean), tw: S.tw, E: '', V: [], pk: 0}); if (!$('lobby').hidden) UI.lobby([me, ...l], net.code, true, l.length ? 'Alle da? Dann los.' : 'Gib deinen Freunden den Code.', S.tw) }
  else { net.send({...base, c: 'g', rn: 0, pk: 0}); const h = ps.find(p => p.host); if (!h) { joinT += .15; if (!$('lobby').hidden) UI.lobby([me], net.code, false, joinT > 6 ? 'Unter diesem Code ist gerade kein Spiel offen.' : 'Suche den Gastgeber …', null); return } joinT = 0; const s = Net.hostState(h.s), mine = s.pl.includes(net.me); if (!$('lobby').hidden) UI.lobby([h, me, ...ps.filter(p => p !== h && s.pl.includes(p.id))], net.code, false, s.ph !== 'lobby' ? 'Der Lauf ist schon unterwegs. Beim nächsten bist du dabei.' : s.pl.length >= 3 && !mine ? 'Die Gruppe ist voll.' : 'Warte, bis der Gastgeber startet.', s.tw);
    if (s.ph !== 'lobby' && s.ph !== 'over' && mine && s.rn !== lastRn) { lastRn = s.rn; g.pl = s.pl; g.slot = s.pl.indexOf(net.me); g.hostId = h.id; g.rn = s.rn; g.name = me.name; run({net, host: false, seed: s.sd, tw: s.tw}) } } }
function hostGo() { if (!net?.host) return; rn++; g.pl = [net.me, ...order.slice(0, 2)].filter(Boolean); g.slot = 0; g.rn = rn; g.name = myName(); run({net, host: true}) }

// ---------- Knöpfe ----------
// Bestiarium: Seite p, Gegner i. Unbekannte stehen als schwarzer Umriss da.
const DARK = new T.MeshBasicMaterial({color: 0x0a0714}), FT = {}; let bkP = 0, bkI = 0;
function foeThumbs(l) { const w = l.filter(id => !FT[id]); if (!w.length) return FT; const s = new T.Scene(); s.environment = scene.environment; s.environmentIntensity = .5; const d = new T.DirectionalLight(0xfff0d8, 3); d.position.set(-3, 4, 5); s.add(d, new T.HemisphereLight(0xbcd0ff, 0x503a5a, 1.4)); const c = new T.PerspectiveCamera(22, 1, .1, 60), cv = document.createElement('canvas'); cv.width = cv.height = 128; const u = uLin.value; uLin.value = 1; R.setPixelRatio(1); R.setSize(128, 128, false); R.setClearColor(0, 0);
  for (const id of w) { const m = foeRig(id, MAT.norm); m.g.rotation.y = .45; m.g.position.set(-m.mid.x, -m.mid.y, 0); s.add(m.g); c.position.set(0, .6, m.big * 2.9); c.lookAt(0, 0, 0); R.render(s, c); const x = cv.getContext('2d'); x.clearRect(0, 0, 128, 128); x.drawImage(R.domElement, 0, 0); FT[id] = cv.toDataURL(); s.remove(m.g); m.dispose() } uLin.value = u; size(); return FT }
function foeRig(id, mat) { const d = FOES.find(f => f.id === id), m = rig(d.m || id).make(mat); m.d = d; m.ph = 0; animate(m, {t: 1, spd: 0, atk: -1, kind: d.kind, fly: d.fly ? 1 : 0}, 0); m.g.updateMatrixWorld(true); const b = new T.Box3().setFromObject(m.g, true), s = b.getSize(new T.Vector3()); m.mid = b.getCenter(new T.Vector3()); m.big = Math.max(s.y, s.x * .8, 1); return m }
function book(p = bkP, i = 0) { bkP = p; bkI = i; const pg = PAGES[p], id = pg.l[i]; stage('foe', id, pg.tw); const th = foeThumbs(pg.l); show('book'); U2.book(p, i, th, book) }
function towers(i = S.tw) { mkThumbs(); show('towers'); stage('tower', i, 1); U2.towers(act, !!net, i) }
const HUBS = {shop: U2.shop, quest: U2.quest, road: () => { U2.road(); U2.roadTo() }, book: () => book(bkP, bkI), chest: () => { if (mShow) menuScene(true); U2.chests(openIt) }};
function applySet() { setMute(S.mute); UI.setMuteIcon(S.mute); setVol(S.mv, S.sv); FX.shakeK = S.shk / 2; FX.showNum = S.num; document.body.classList.toggle('left', S.left); if (Q.on !== wantQ()) setQ(wantQ()) }
const setChange = (k, v) => { S[k] = v; save(); applySet(); sfx('tap'); if (k === 'vib' && v) buzz(60); UI.settings(S, setChange) };
// echter Schalter über dem Ulti-Knopf: nur so vibriert ein iPhone ab iOS 26.5
// Ulti sofort beim Berühren; der Schalter bleibt noch kurz liegen, damit das Loslassen ihn umlegt (= Vibration)
const ux = $('ux'); let uxT = 0; ux.addEventListener('pointerdown', () => { uxT = performance.now(); ult() });
setInterval(() => { const on = S.vib && g.on && (g.h?.ult >= 1 || performance.now() - uxT < 1500) && !g.h.down && !$('hud').hidden && !navigator.vibrate; ux.hidden = !on; if (on) { const r = $('bU'); Object.assign(ux.style, {left: r.offsetLeft + 'px', top: r.offsetTop + 'px', width: r.offsetWidth + 'px', height: r.offsetHeight + 'px'}) } }, 150);
function act(a, k) {
  sfx('tap'); const h = HEROES[S.sel];
  if (a === 'sel') { S.sel = k; menuScene(true); UI.menu(S, act) }
  if (HUBS[a]) { show(a); HUBS[a]() } if (a === 'tview') towers(k);
  if (a === 'play') { if (!S.own.includes(h.id)) { if (S.coins >= h.price) { S.coins -= h.price; S.own.push(h.id); save(); sfx('legend'); FX.burst(0, 1, 0, h.col, 60, 7, .7, 1); UI.menu(S, act) } } else towers() }
  if (a === 'towers' && net?.host) towers(); if (a === 'tplay' && k <= S.tc) { S.tw = k; save(); if (net) { show('lobby'); menuScene(true) } else run({}) }
  if (a === 'path') { show('path'); UI.path(S, act) }
  if (a === 'skin') { S.sk[h.id] = k; save(); mSel = -1; menuScene(true); UI.path(S, act) }
  if (a === 'forge') { show('forge'); UI.forge(S, buy) } if (a === 'set') { $('pause').hidden = true; show('set'); UI.settings(S, setChange) } if (a === 'news') { S.seen = UI.news(); save(); show('news') }
  if (a === 'back') { if (g.on) { $('set').hidden = true; act('pause') } else if (net) { menuScene(true); show('lobby') } else { menuScene(true); show('menu'); UI.menu(S, act) } }
  if (a === 'coop') { $('nm').value = S.name; $('cerr').textContent = ''; show('coop') } if (a === 'host') open(true); if (a === 'join') open(false); if (a === 'leave') toMenu(); if (a === 'lgo') hostGo();
  if (a === 'hprev' || a === 'hnext') { let i = S.sel; do i = (i + (a === 'hnext' ? 1 : HEROES.length - 1)) % HEROES.length; while (!S.own.includes(HEROES[i].id)); S.sel = i; save(); menuScene(true); lobbyTick() }
  if (a === 'full') full();
  if (a === 'mute') { S.mute = !S.mute; setMute(S.mute); UI.setMuteIcon(S.mute); save() }
  if (a === 'pause' && g.on && g.ph !== 'over') { if (!net) g.paused = true; UI.pause() } if (a === 'resume') { g.paused = false; $('pause').hidden = true }
  if (a === 'quit') { g.paused = false; $('pause').hidden = true; bank(); S.runs++; save(true); toMenu() } if (a === 'omenu') toMenu();
  if (a === 'oagain') { if (net && !g.hostGone) { end(); $('hud').hidden = true; menuScene(true); show('lobby'); lobbyTick() } else if (net) toMenu(); else if (mShow) { S.tw = Math.min(S.tw + 1, S.tc, BIOMES.length - 1); save(); towers() } else { end(); run({}) } } }
// iPhone kennt im Browser oft kein Vollbild für Seiten, dann sagen wir es statt nichts zu tun
// als Web-App vom Home-Bildschirm ist schon alles Vollbild
if (navigator.standalone || matchMedia('(display-mode: standalone)').matches) document.querySelectorAll('[data-a=full]').forEach(b => b.hidden = true);
function full() { const d = document, e = d.documentElement, no = () => UI.toast('Das iPhone erlaubt hier kein Vollbild. In Safari: Symbolleiste ausblenden.', 4500);
  if (d.fullscreenElement || d.webkitFullscreenElement) return (d.exitFullscreen || d.webkitExitFullscreen).call(d);
  const q = e.requestFullscreen || e.webkitRequestFullscreen; if (!q) return no(); try { q.call(e)?.catch(no) } catch { no() } }
function buy(m) { const l = S.up[m.id] || 0, c = metaCost(m, l); if (l >= m.max || S.coins < c) { sfx('nope'); return } S.coins -= c; S.up[m.id] = l + 1; save(); sfx('buy'); UI.forge(S, buy) }
document.addEventListener('click', e => { const b = e.target.closest('[data-a]'); if (b && !b.disabled) act(b.dataset.a) }); $('code').addEventListener('keydown', e => { if (e.key === 'Enter') act('join') });

// ---------- Eingabe ----------
const keys = {}; let stick = null, ox = 0, oy = 0; const st = $('stick'), kn = st.firstElementChild;
function setIn() { if (stick !== null) return; g.input.x = (keys.d || keys.arrowright ? 1 : 0) - (keys.a || keys.arrowleft ? 1 : 0); g.input.z = (keys.s || keys.arrowdown ? 1 : 0) - (keys.w || keys.arrowup ? 1 : 0) }
addEventListener('keydown', e => { if (e.target.tagName === 'INPUT') return; const k = e.key.toLowerCase(); if (!keys[k]) { if (k === ' ') { dodge(); e.preventDefault() } if (k === 'e') ult(); if (k === 'q') skill(); if (k === 'escape' && g.on) act(g.paused ? 'resume' : 'pause'); if ('123'.includes(k) && UI.hooks.picking()) UI.take(+k - 1) } keys[k] = 1; unlock(); setIn() }); addEventListener('keyup', e => { keys[e.key.toLowerCase()] = 0; setIn() });
$('gl').addEventListener('pointerdown', e => { if (!g.on || stick !== null || (S.left ? innerWidth - e.clientX : e.clientX) > innerWidth * .55) return; stick = e.pointerId; ox = e.clientX; oy = e.clientY; st.style.cssText = `left:${ox - 58}px;top:${oy - 58}px;bottom:auto;border-color:#ffffff70` });
addEventListener('pointermove', e => { if (e.pointerId !== stick) return; let dx = e.clientX - ox, dy = e.clientY - oy; const l = Math.hypot(dx, dy); if (l > 50) { dx *= 50 / l; dy *= 50 / l } kn.style.transform = `translate(${dx}px,${dy}px)`; const v = l < 7 ? 0 : 1 / Math.max(30, Math.min(50, l)); g.input.x = dx * v; g.input.z = dy * v });
const up = e => { if (e.pointerId !== stick) return; stick = null; g.input.x = g.input.z = 0; kn.style.transform = st.style.cssText = ''; setIn() }; addEventListener('pointerup', up); addEventListener('pointercancel', up);
$('bD').addEventListener('pointerdown', e => { e.preventDefault(); dodge() }); $('bS').addEventListener('pointerdown', e => { e.preventDefault(); if (!skill()) sfx('nope') }); $('bU').addEventListener('pointerdown', e => { e.preventDefault(); if (g.h?.ult < 1) sfx('nope'); ult() });
for (const n of ['pointerdown', 'touchend', 'click']) addEventListener(n, unlock, {passive: true}); for (const n of ['gesturestart', 'contextmenu', 'dblclick']) document.addEventListener(n, e => e.preventDefault()); document.addEventListener('touchmove', e => { if (!e.target.closest('#ups,#plist,#hs,#tl,#nodes,#info,#sets,#nl,.scb,#rl,#cl')) e.preventDefault() }, {passive: false});
document.addEventListener('visibilitychange', () => { if (document.hidden) { stick = null; for (const k in keys) keys[k] = 0; g.input.x = g.input.z = 0; kn.style.transform = st.style.cssText = ''; suspend(); if (g.on && !net && g.ph !== 'over' && !g.paused) act('pause'); save(true) } else unlock() }); addEventListener('pagehide', () => { if (g.on && g.h) bank(); save(true) });

// ---------- Bildschleife ----------
let last = 0, acc = 0, cnt = 0, slow = 0, thm = null, sky = null, bolt = 0; const cp = new T.Vector3(), ct = new T.Vector3(0, 1, 0); cam.position.set(0, 4, 9);
function frame(now) {
  requestAnimationFrame(frame); const raw = (now - last) / 1000; last = now; const rdt = Math.min(.05, Math.max(0, raw || .016)), dt = FX.stopT > 0 ? rdt * .06 : rdt;
  if (raw < .2) { acc += raw; if (++cnt === 100) { const a = acc / cnt; cnt = 0; acc = 0; if (a > .027 && ratio > Math.min(1.75, dprMax)) { ratio = Math.max(Math.min(1.75, dprMax), ratio - .25); size() } else if (a > .03 && Q.on && !document.hidden && ++slow > 1) { slow = 0; if (ratio > 1.3) { ratio -= .25; size() } else { setQ(Q.on - 1); toast('Grafik angepasst, damit es flüssig bleibt', 2600) } } } }
  if (!window.RT.manual) step(dt); if (g.arena && thm !== g.arena) { thm = g.arena; theme(thm.th); sky = air.weather(thm.wx); if (sky[9]) { scene.fog.near = 15; scene.fog.far = 40 } if (g.h && sky[1]) UI.toast(sky[0] + ' zieht auf', 1800) }
  if (g.arena && sky?.[10]) { if (bolt <= 0 && Math.random() < rdt / 5) { bolt = .28; sfx('boom') } bolt -= rdt; hemi.intensity = g.arena.th.hemiI * (Q.on ? .34 : 1) + (bolt > 0 && (bolt * 14 | 0) % 2 ? 3.5 : 0) } if (!g.arena) thm = null; if (!g.paused) FX.tick(dt, rdt);
  if (g.h && g.arena) { const f = g.h.down ? [...g.mates.values()].find(m => !m.down && !m.stale) || g.h : g.h, D = (portrait ? 23 : 15.8) * [.86, 1, 1.18][S.cd] + (g.arena.boss ? 2.6 : 0), k = 1 - Math.exp(-rdt * 7); B = g.arena.boss && g.foes.find(e => e.d.boss && !e.gone), cl = (v, a, b) => Math.max(a, Math.min(b, v)), bx = B ? cl((B.x - f.x) * .4, -3, 3) : 0, bz = B ? cl((B.z - f.z) * .45 - 1.2, -4, 1.2) : 0; g.cam.x += (f.x * .92 + bx - g.cam.x) * k * (B ? .5 : 1); g.cam.z += (f.z * .92 + bz - g.cam.z) * k * (B ? .5 : 1); const s = FX.shakeV * FX.shakeV * .9, q = now / 1000; ct.set(g.cam.x + Math.sin(q * 61) * s, .6, g.cam.z - .3 + Math.sin(q * 73) * s); cp.set(g.cam.x + Math.sin(q * 53) * s, D * .81, g.cam.z + D * .6); cam.position.copy(cp); own.position.set(g.h.x, 2.6, g.h.z + .6); UI.hud() }
  else if (mShow) stageTick(rdt); else if (mHero) { const t = now / 1000; mHero.t += rdt; cam.position.lerp(cp.set(Math.sin(t * .25) * .5, portrait ? 2.5 : 1.75, portrait ? 8.6 : 5.3), .08); ct.set(0, portrait ? .6 : .92, 0); mHero.g.rotation.y = Math.sin(t * .4) * .35 + .15; const c = mHero.t % 5; animate(mHero, {t, spd: 0, atk: c > 3.5 && c < 4.3 ? (c - 3.5) / .8 : -1, kind: mHero.k}, rdt); own.position.set(1.4, 2.4, 2.4) }
  if (window.RT.far) { cam.position.set(0, 30, 15); ct.set(0, 0, 0) } cam.lookAt(ct); const lx = g.h ? g.cam.x : 0, lz = g.h ? g.cam.z : 0; Q.on ? sun.position.set(lx - 13, 15, lz + 5) : sun.position.set(lx - 8, 17, lz + 7); sun.target.position.set(lx, 0, lz); air.tick(lx, lz); FX.flush(); cam.updateMatrixWorld(); if (!window.RT.noRender) Q.on ? (post.lights(lamps(), lx, lz), post.render(!g.h)) : R.render(scene, cam); FX.overlay(cam, rdt, UI.bars(cam)) }
// Lichter für den Shader: Kulisse, Geschosse, Explosion, Held
function lamps() { const a = g.arena || mArena, l = a ? [...a.gl] : []; if (FX.light.intensity > 1) l.push([FX.light.position.x, FX.light.position.y, FX.light.position.z, FX.light.color.getHex(), 2.6, 0, 400, Math.min(2, FX.light.intensity / 25)]);
  if (g.h) { l.push([g.h.x, 1.6, g.h.z + .3, g.h.def.col, 1.3, 0, 900, .55]); for (const s of g.shots.slice(0, 5)) l.push([s.x, .9, s.z, s.c || 0xffc070, 1.1, 0, 40, .8]); for (const s of g.esh.slice(0, 5)) l.push([s.x, .9, s.z, s.o.c, 1.1, 0, 40, .8]); for (const p of g.pools.slice(0, 3)) l.push([p.x, .5, p.z, 0xff6a2a, 1.4, 1, 20, .7]) } else if (mShow) { const c = mShow.kind === 'tower' ? BIOMES[mShow.k].torch : CHEST[mShow.k].c; l.push([1.8, 2.6, 2.6, 0xffd8a8, 2.4, 0, 99, .8], [-2, 1.2, 1.6, c, 2, 0, 99, .8]) } else if (mHero) l.push([1.6, 2.2, 2.6, 0xffd8a8, 2.2, 0, 99, .9], [-1.8, 1.4, -1.2, HEROES[S.sel].col, 1.8, 0, 99, 1.1]); return l }
window.RT = {g, str, S, FX, R, step, act, get net() { return net }, size: r => { ratio = dprMax = r; size() }};
applySet(); portraits(); toMenu(); R.compile(scene, cam); onChange(() => { applySet(); if (!g.on) { if (!$('shop').hidden) U2.shop(); if (!$('menu').hidden) { menuScene(true); UI.menu(S, act) } if (!$('forge').hidden) UI.forge(S, buy) } }); requestAnimationFrame(frame);
{ let i = 0; const l = [...FOES.map(f => f.m || f.id), 'chest', 'turret'], f = () => { if (i < l.length) { rig(l[i++]); setTimeout(f, 40) } }; setTimeout(f, 600) } // Figuren vorab bauen, damit im Kampf nichts ruckelt
