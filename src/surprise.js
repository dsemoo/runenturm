// Jede normale Ebene bringt eine Überraschung mit, je Lauf jede höchstens einmal (16 Räume für 12 Ebenen). Alles Gemeinsame hängt nur an Seed und Ebene.
import {Batch, MAT} from './geo.js';
import {Mesh} from 'three';
export const SUR = {
  gems: ['Shard Rain', 'Es regnet Splitter. Sammle, was du kriegen kannst!'], dark: ['Darkness', 'Die Lichter sind aus. Achte auf die roten Flächen.'], spring: ['Healing Spring', 'Stell dich ins Wasser, um dich zu heilen.'],
  giant: ['Giant Growth', 'Weniger Gegner, dafür doppelt so groß.'], swarm: ['Swarm', 'Winzige Gegner in Massen.'], goldi: ['Treasure Goblin', 'Fang ihn, bevor er mit der Beute verschwindet!'],
  mimic: ['False Chest', 'Eine dieser Truhen hat Zähne.'], shrine: ['Power Shrine', 'Berühre den Schrein: 25 Sekunden lang 50 % mehr Schaden.'], wind: ['Tailwind', 'Du läufst auf dieser Ebene ein Viertel schneller.'],
  shop: ['Merchant', 'Ein Händler rastet hier. Nach der letzten Welle verkauft er dir Waren gegen Splitter.'],
  stars: ['Shooting Stars', 'Sterne stürzen herab. Sie treffen Gegner härter als dich.'], elite: ['Duel of the Best', 'Jede Welle beginnt mit einem Elitegegner. Er lässt viel fallen.'], luck: ['Lucky Cat', 'Alle Runen dieser Ebene sind mindestens selten.'],
  charge: ['Overcharge', 'Die Luft knistert: Deine Ultimate lädt hier von selbst.'], blood: ['Blood Moon', 'Jeder Kill heilt dich. Dafür schlagen Gegner ein Viertel härter zu.'],
  obelisk: ['Rune Obelisk', 'Der alte Obelisk schleudert Blitze auf deine Gegner.'], chill: ['Cold Snap', 'Alle 8 Sekunden friert eine Kältewelle die Gegner kurz ein.'],
};
const K = Object.keys(SUR).filter(k => k !== 'shop');
export function surOf(seed, fl) { if (fl % 5 === 0) return null; let s = seed * 48271 % 2147483647 || 1; const rnd = () => (s = s * 48271 % 2147483647) / 2147483647, l = [...K]; for (let i = l.length - 1; i > 0; i--) { const j = rnd() * (i + 1) | 0; [l[i], l[j]] = [l[j], l[i]] }
  const n = l.indexOf('elite'), first = l.findIndex(x => !['elite', 'giant', 'dark', 'blood'].includes(x)); if (n < 2) [l[n], l[first + (first < 2 ? 2 : 0)]] = [l[first + (first < 2 ? 2 : 0)], l[n]]; return l[(fl - 1 - Math.floor(fl / 5)) % l.length] }
// Wegwahl: vor manchen Ebenen stehen drei Räume zur Auswahl. Weg 0 ist der Raum, der ohnehin käme, Weg 2 bleibt geheim. Nichts davon bringt mehr Splitter als Weg 0
const CALM = ['spring', 'shrine', 'luck', 'wind', 'charge', 'obelisk', 'chill'], SECRET = ['luck', 'shrine', 'spring', 'swarm', 'stars', 'giant', 'dark', 'blood', 'charge', 'chill'];
export function waysOf(seed, fl) { if (![2, 4].includes(fl % 5)) return null; const d = surOf(seed, fl), at = (l, n) => { const m = l.filter(k => k !== d); return m[(seed * 31 + fl * 17 + n) % 9973 % m.length] }; return [d, fl % 5 === 4 ? 'shop' : at(CALM, 3), at(SECRET, 7)] }
export const roomOf = (seed, fl, way) => waysOf(seed, fl)?.[way] ?? surOf(seed, fl);
const S = Math.sin, C = Math.cos, H = Math.PI / 2;
export function surMesh(k, x, z) {
  const b = new Batch(); if (k === 'spring') { b.add('o', 0xe8e4dc, [0, .2, 0], [0, 0, 0], [3.6, .4, 3.6]).add('o', 0x3ad0e0, [0, .38, 0], [0, 0, 0], [3, .06, 3], {g: .9, gr: 0}).add('y', 0xe8e4dc, [0, .8, 0], [0, 0, 0], [.5, 1.1, .5]).add('Y', 0xd8d2c8, [0, 1.4, 0], [0, 0, 0], [1.3, .3, 1.3]).add('S', 0x8affe0, [0, 1.7, 0], [0, 0, 0], .5, {g: 1.8}); for (let i = 0; i < 8; i++) b.add('y', 0x6ae8f0, [S(i * .785) * .62, .95, C(i * .785) * .62], [C(i * .785) * .18, 0, -S(i * .785) * .18], [.12, 1, .12], {g: 1}).add('d', 0xffd86a, [S(i * .785) * 1.72, .5, C(i * .785) * 1.72], [0, 0, 0], [.2, .34, .2], {g: .8}) }
  else if (k === 'shop') { // Marktstand: Tisch, gestreiftes Dach, Tränke, Truhe und Laternen
    b.add('b', 0x6b3f22, [0, .85, 0], [0, 0, 0], [3, .14, 1.2]).add('b', 0x4a2a16, [0, .42, 0], [0, 0, 0], [2.7, .8, .95]).add('b', 0xc23a4a, [0, .5, .5], [0, 0, 0], [2.8, .55, .05]); for (const x of [-1.45, 1.45]) for (const q of [-.7, .7]) b.add('c', 0x5a3420, [x, 1.35, q], [0, 0, 0], [.12, 2.7, .12]);
    for (let i = 0; i < 7; i++) b.add('b', i % 2 ? 0xf4e8d0 : 0x7a3ad0, [(i - 3) * .48, 2.78, 0], [0, 0, 0], [.48, .1, 2]).add('S', i % 2 ? 0xf4e8d0 : 0x7a3ad0, [(i - 3) * .48, 2.68, 1], [0, 0, 0], [.48, .4, .1]);
    [0xff4a6a, 0x57e6ff, 0x8aff4a, 0xffc83a].forEach((c, i) => b.add('S', c, [-1.05 + i * .42, 1.08, .15], [0, 0, 0], [.27, .3, .27], {g: 1.2}).add('c', 0xe8dcc0, [-1.05 + i * .42, 1.28, .15], [0, 0, 0], [.09, .16, .09])); b.add('b', 0x8a4f22, [.95, 1.08, .05], [0, .2, 0], [.6, .34, .42]).add('d', 0x57e6ff, [.95, 1.36, .05], [0, .4, 0], [.24, .34, .24], {g: 1.8}); for (const x of [-1.45, 1.45]) b.add('b', 0xe0a83a, [x, 2.2, .9], [0, 0, 0], [.24, .32, .24], {m: 1}).add('s', 0xffc86a, [x, 2.2, .9], [0, 0, 0], .3, {g: 2.6}) }
  else if (k === 'obelisk') { // Steinnadel mit leuchtenden Runen, Goldbändern und schwebender Spitze
    b.add('o', 0x4a4468, [0, .15, 0], [0, 0, 0], [2.6, .3, 2.6]).add('o', 0x67608c, [0, .42, 0], [0, 0, 0], [1.9, .3, 1.9]); [[.85, 1.05], [1.75, .92], [2.6, .78], [3.35, .64]].forEach(([y, w], i) => { b.add('b', i % 2 ? 0x5c5680 : 0x524c74, [0, y, 0], [0, 0, 0], [w, .84 - i * .03, w]).add('b', 0xe0a83a, [0, y + .42, 0], [0, 0, 0], [w * 1.04, .09, w * 1.04], {m: 1}); for (let j = 0; j < 4; j++) b.add('d', 0x57e6ff, [S(j * H) * w * .5, y, C(j * H) * w * .5], [0, j * H, 0], [.26, .46, .08], {g: 2}) });
    b.add('d', 0x57e6ff, [0, 4.45, 0], [0, 0, 0], [.62, 1.15, .62], {g: 2.2}).add('d', 0xe8fbff, [0, 4.45, 0], [0, .785, 0], [.36, .8, .36], {g: 2.8}); for (let i = 0; i < 4; i++) b.add('horn', 0xe0a83a, [S(i * H + .785) * 1.05, .5, C(i * H + .785) * 1.05], [0, i * H + H + .785, 0], [.28, 1.1, .28], {m: 1}) }
  else { b.add('o', 0x5a5470, [0, .15, 0], [0, 0, 0], [2.4, .3, 2.4]).add('o', 0x746c90, [0, .38, 0], [0, 0, 0], [1.7, .24, 1.7]).add('d', 0xffb43a, [0, 1.7, 0], [0, 0, 0], [.8, 1.7, .8], {g: 1.8}).add('d', 0xfff0c0, [0, 1.7, 0], [0, .785, 0], [.5, 1.2, .5], {g: 2.4}); for (let i = 0; i < 4; i++) b.add('horn', 0xe0a83a, [S(i * H) * .8, .45, C(i * H) * .8], [0, i * H + H, 0], [.3, 1.3, .3], {m: 1}) }
  const m = new Mesh(b.build(), MAT.world); m.position.set(x, 0, z); m.castShadow = m.receiveShadow = true; return m }
