// Jede normale Ebene bringt eine Überraschung mit, je Lauf jede genau einmal. Alles Gemeinsame hängt nur an Seed und Ebene.
import {Batch, MAT} from './geo.js';
import {Mesh} from 'three';
export const SUR = {
  gems: ['Splitterregen', 'Es regnet Splitter. Sammle, was du kriegen kannst!'], dark: ['Finsternis', 'Die Lichter sind aus. Achte auf die roten Flächen.'], spring: ['Heilquelle', 'Stell dich ins Wasser, um dich zu heilen.'],
  giant: ['Riesenwuchs', 'Weniger Gegner, dafür doppelt so groß.'], swarm: ['Gewimmel', 'Winzige Gegner in Massen.'], goldi: ['Schatzkobold', 'Fang ihn, bevor er mit der Beute verschwindet!'],
  mimic: ['Falsche Truhe', 'Eine dieser Truhen hat Zähne.'], shrine: ['Kraftschrein', 'Berühre den Schrein: 25 Sekunden lang 50 % mehr Schaden.'], wind: ['Rückenwind', 'Du läufst auf dieser Ebene ein Viertel schneller.'],
  stars: ['Sternschnuppen', 'Sterne stürzen herab. Sie treffen Gegner härter als dich.'], elite: ['Duell der Besten', 'Jede Welle beginnt mit einem Elitegegner. Er lässt viel fallen.'], luck: ['Glückskatze', 'Alle Runen dieser Ebene sind mindestens selten.'],
};
const K = Object.keys(SUR);
export function surOf(seed, fl) { if (fl % 5 === 0) return null; let s = seed * 48271 % 2147483647 || 1; const rnd = () => (s = s * 48271 % 2147483647) / 2147483647, l = [...K]; for (let i = l.length - 1; i > 0; i--) { const j = rnd() * (i + 1) | 0; [l[i], l[j]] = [l[j], l[i]] }
  const n = l.indexOf('elite'), first = l.findIndex(x => !['elite', 'giant', 'dark'].includes(x)); if (n < 2) [l[n], l[first + (first < 2 ? 2 : 0)]] = [l[first + (first < 2 ? 2 : 0)], l[n]]; return l[(fl - 1 - Math.floor(fl / 5)) % l.length] }
const S = Math.sin, C = Math.cos, H = Math.PI / 2;
export function surMesh(k, x, z) {
  const b = new Batch(); if (k === 'spring') { b.add('o', 0xe8e4dc, [0, .2, 0], [0, 0, 0], [3.6, .4, 3.6]).add('o', 0x3ad0e0, [0, .38, 0], [0, 0, 0], [3, .06, 3], {g: .9, gr: 0}).add('y', 0xe8e4dc, [0, .8, 0], [0, 0, 0], [.5, 1.1, .5]).add('Y', 0xd8d2c8, [0, 1.4, 0], [0, 0, 0], [1.3, .3, 1.3]).add('S', 0x8affe0, [0, 1.7, 0], [0, 0, 0], .5, {g: 1.8}); for (let i = 0; i < 8; i++) b.add('y', 0x6ae8f0, [S(i * .785) * .62, .95, C(i * .785) * .62], [C(i * .785) * .18, 0, -S(i * .785) * .18], [.12, 1, .12], {g: 1}).add('d', 0xffd86a, [S(i * .785) * 1.72, .5, C(i * .785) * 1.72], [0, 0, 0], [.2, .34, .2], {g: .8}) }
  else { b.add('o', 0x5a5470, [0, .15, 0], [0, 0, 0], [2.4, .3, 2.4]).add('o', 0x746c90, [0, .38, 0], [0, 0, 0], [1.7, .24, 1.7]).add('d', 0xffb43a, [0, 1.7, 0], [0, 0, 0], [.8, 1.7, .8], {g: 1.8}).add('d', 0xfff0c0, [0, 1.7, 0], [0, .785, 0], [.5, 1.2, .5], {g: 2.4}); for (let i = 0; i < 4; i++) b.add('horn', 0xe0a83a, [S(i * H) * .8, .45, C(i * H) * .8], [0, i * H + H, 0], [.3, 1.3, .3], {m: 1}) }
  const m = new Mesh(b.build(), MAT.world); m.position.set(x, 0, z); m.castShadow = m.receiveShadow = true; return m }
