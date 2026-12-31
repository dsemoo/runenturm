import {BIOMES} from './themes.js';
// 37 Musikstücke als Noten-Rezepte. sc: Tonleiter, ch: Akkordfolge (Stufen), drum: k=Bassdrum s=Snare h=Hi-Hat (16 Schritte),
// bass/mel: Tonstufen je Sechzehntel ('.' = Pause, 0-9 = Stufe im Akkord), pad/lead/low: Klangfarbe
const dur = [0, 2, 4, 5, 7, 9, 11], moll = [0, 2, 3, 5, 7, 8, 10], dor = [0, 2, 3, 5, 7, 9, 10], phry = [0, 1, 3, 5, 7, 8, 10], lyd = [0, 2, 4, 6, 7, 9, 11], harm = [0, 2, 3, 5, 7, 8, 11], mix = [0, 2, 4, 5, 7, 9, 10], penta = [0, 2, 4, 7, 9], blues = [0, 3, 5, 6, 7, 10];
const T = (n, bpm, root, sc, ch, k, s, h, bass, mel, o = {}) => ({n, bpm, root, sc, ch, k, s, h, bass, mel, pad: 'sawtooth', low: 'sawtooth', lead: 'triangle', swing: 0, sev: 0, pv: .04, mv: .085, ...o});
export const TRACKS = {
  menu: T('Runenhalle', 92, 146.8, dor, [0, 3, 4, 3], 'x.......x.......', '....x.......x...', '..x...x...x...x.', '0.....0...4.....', '4...2...7.....4.....5...4.......', {pv: .06}),
  // Arcade und Retro
  arcade: T('Münzregen', 138, 196, dur, [0, 4, 5, 3], 'x...x...x...x...', '....x.......x...', 'x.x.x.x.x.x.x.x.', '0.0.7.0.0.0.7.4.', '0.2.4.7.4.2.0...4.5.4.2.1.......', {lead: 'square', low: 'square', pv: .02, mv: .07}),
  retro: T('Turmsprinter', 150, 220, moll, [0, 5, 6, 4], 'x..x..x.x..x..x.', '....x.......x..x', 'xxxxxxxxxxxxxxxx', '0.7.0.7.0.7.0.7.', '7.4.2.4.7.9.7.4.2.0.2.4.7...4...', {lead: 'square', low: 'square', pv: .015, mv: .065}),
  pixel: T('Pixelhelden', 126, 261.6, penta, [0, 2, 3, 1], 'x.......x.x.....', '....x.......x...', '..x...x...x...x.', '0...4...0...4...', '0.1.2...4.2.1...2.4.5...4.......', {lead: 'square', low: 'triangle', mv: .075}),
  // House, Jazz, Funk, Lofi
  house: T('Kellerclub', 124, 174.6, dor, [0, 0, 3, 3], 'x...x...x...x...', '....x.......x...', '..x...x...x...x.', '..0...0...0..40.', '....4..4..2.........7..5..4.....', {sev: 1, pv: .05, lead: 'sine', mv: .1}),
  deep: T('Tiefgang', 120, 146.8, moll, [0, 5, 2, 6], 'x...x...x...x...', '....x.......x..x', '..x...x...x...xx', '0..0..0...0..4..', '......7.....4.........2...0.....', {sev: 1, low: 'sine', pv: .055}),
  jazz: T('Mitternachtsschmiede', 112, 174.6, dor, [1, 4, 0, 5], 'x.........x.....', '....x.......x...', 'x...x..xx...x..x', '0...2...4...5...', '2..4..6.7....4....5.4..2....1...', {swing: .32, sev: 1, pad: 'triangle', low: 'triangle', lead: 'sine', mv: .12, pv: .05}),
  swing: T('Koboldswing', 140, 196, blues, [0, 0, 1, 0], 'x.......x.......', '....x.......x.x.', 'x..xx..xx..xx..x', '0...1...2...4...', '0..2..3.2..0....4..3..2.0.......', {swing: .34, pad: 'triangle', low: 'triangle', lead: 'square', mv: .06}),
  funk: T('Goldgräber', 106, 164.8, mix, [0, 6, 3, 0], 'x.....x..x......', '....x.......x..x', 'x.xxx.xxx.xxx.xx', '0..0..4...7.0.6.', '..4.4...7..6.4......2.4..0......', {sev: 1, low: 'square', lead: 'sawtooth', mv: .06}),
  lofi: T('Lagerfeuer', 78, 174.6, dur, [3, 2, 1, 0], 'x......x..x.....', '....x.......x...', '..x...x...x...x.', '0.......0..4....', '4.....2.....0...5.....4.....2...', {swing: .2, sev: 1, pad: 'triangle', low: 'sine', lead: 'sine', pv: .065, mv: .1}),
  // melodisch: Blumen, Licht, Schnee
  bloom: T('Blütengarten', 98, 261.6, lyd, [0, 1, 4, 3], 'x.......x.......', '................', '..x...x...x...x.', '0.......4.......', '4.2.0.2.4...7...8.7.4.2.4.......', {pad: 'triangle', low: 'sine', lead: 'sine', pv: .06, mv: .12}),
  meadow: T('Morgentau', 110, 220, penta, [0, 1, 2, 1], 'x.......x.......', '............x...', '..x...x...x...x.', '0...4...5...4...', '0.2.4.5.7...5.4.2...4...0.......', {pad: 'triangle', low: 'triangle', lead: 'triangle', mv: .11}),
  frost: T('Kristallgipfel', 88, 196, lyd, [0, 4, 1, 0], 'x...............', '........x.......', '....x.......x...', '0...............', '7...4...9...7...11..9...7.......', {pad: 'sine', low: 'sine', lead: 'sine', pv: .07, mv: .1}),
  // Techno und Druck
  techno: T('Stahlwerk', 134, 110, phry, [0, 0, 1, 0], 'x...x...x...x...', '....x.......x...', 'xxxxxxxxxxxxxxxx', '.000.000.000.010', '7.......7..8....7.......4..5....', {low: 'sawtooth', lead: 'square', pv: .02, mv: .05}),
  lava: T('Glutofen', 128, 123.5, harm, [0, 0, 5, 4], 'x..x..x.x..x....', '....x.......x...', 'x.x.x.x.x.x.x.x.', '0..0..0.0..0..6.', '0.....2.3.....2.0.....6.5.4.....', {lead: 'sawtooth', mv: .07}),
  // düster: Nacht, Regen, Nebel
  gloom: T('Gruftregen', 68, 130.8, moll, [0, 5, 0, 4], 'x.........x.....', '................', '................', '0...............', '4.......................2.......', {pad: 'sawtooth', low: 'sine', lead: 'sine', pv: .06, mv: .09}),
  abyss: T('Nebelschlund', 62, 98, phry, [0, 1, 0, 6], 'x...............', '........x.......', '................', '0.......0.......', '................7...........8...', {low: 'sine', lead: 'triangle', pv: .08, mv: .07}),
  // Bosse
  boss: T('Knochenthron', 140, 130.8, harm, [0, 5, 3, 4], 'x..xx...x..xx.x.', '....x.......x...', 'x.x.x.x.x.x.x.x.', '00.000.000.000.4', '7.6.7...4...2...7.6.7...9.8.7...', {lead: 'sawtooth', low: 'sawtooth', pv: .045, mv: .1}),
  storm: T('Sturmherz', 156, 146.8, harm, [0, 0, 5, 6], 'x.x.x.x.x.x.x.x.', '....x.......x...', 'xxxxxxxxxxxxxxxx', '0000000000000046', '0247024770427420', {lead: 'square', pv: .04, mv: .055}),
  dread: T('Frostfürst', 128, 116.5, phry, [0, 1, 0, 1], 'x.....x.x.....x.', '....x.......x.x.', '..x...x...x...x.', '0.0...0.0.0...1.', '4.......5.......4...2...1.......', {lead: 'square', pv: .06, mv: .09}),
  finale: T('Herz des Turms', 148, 123.5, moll, [0, 5, 2, 6], 'x...x.x.x...x.x.', '....x.......x.xx', 'x.xxx.xxx.xxx.xx', '0.7.0.7.0.7.0.4.', '4...7...9.7.4...5...9...11..9...', {lead: 'sawtooth', sev: 1, pv: .05, mv: .1}),
  // Türme ab der Korallentiefe
  sea: T('Korallentanz', 100, 174.6, lyd, [0, 4, 1, 5], 'x.....x...x.....', '....x.......x...', '..x...x...x...x.', '0...4...2...4...', '4..5..7...4.2...4..5..9...7.....', {pad: 'sine', low: 'sine', lead: 'triangle', pv: .07, mv: .1}),
  tide: T('Acht Arme', 138, 110, phry, [0, 1, 5, 4], 'x..x..x.x..x..x.', '....x.......x...', 'x.x.x.x.x.x.x.x.', '0..0..1.0..0..4.', '0...1.0...4.5.4.1...0.....7.8.7.', {lead: 'sawtooth', pv: .055, mv: .075}),
  candy: T('Zuckerrausch', 132, 261.6, dur, [0, 3, 1, 4], 'x...x...x...x...', '..x...x...x...x.', 'x.x.x.x.x.x.x.x.', '0...7...4...7...', '4.4.5.4.2...0.2.4.4.5.7.9...7...', {pad: 'triangle', low: 'triangle', lead: 'square', pv: .03, mv: .055}),
  waltz: T('Tanz der Königin', 146, 196, harm, [0, 3, 4, 0], 'x.....x.....x...', '..x.x...x.x...x.', 'x.x.x.x.x.x.x.x.', '0.....4.....7...', '7.....6.7.9.....8.7.....4.2.....', {pad: 'triangle', low: 'square', lead: 'triangle', pv: .05, mv: .11}),
  heaven: T('Über den Wolken', 104, 220, lyd, [0, 1, 4, 0], 'x.......x.......', '............x...', '..x...x...x...x.', '0.......4.......', '4...7.9.11..9.7.6...4...2...4...', {pad: 'sine', low: 'sine', lead: 'sine', pv: .08, mv: .11, sev: 1}),
  heavenly: T('Sturmkralle', 144, 174.6, dor, [0, 6, 3, 4], 'x...x.x.x...x.x.', '....x.......x.x.', 'x.x.x.x.x.x.x.x.', '0.0.4.0.0.0.7.4.', '4..7..9.11..9...7..4..2.4...7...', {lead: 'sawtooth', pv: .055, mv: .07}),
  clockwork: T('Tick und Tack', 120, 196, dor, [0, 3, 0, 4], 'x.......x.......', '....x.......x...', 'x.xxx.x.x.xxx.x.', '0...4...0...4...', '0.4.2.4.0.4.2.4.1.5.3.5.4.2.1...', {pad: 'triangle', low: 'square', lead: 'square', pv: .025, mv: .045}),
  machine: T('Zwölfschlag', 150, 123.5, moll, [0, 0, 5, 6], 'x.x.x.x.x.x.x.x.', '....x..x....x..x', 'xxxxxxxxxxxxxxxx', '0.0.0.7.0.0.0.4.', '7...4...7...4...9.7.6.4.2...0...', {lead: 'square', pv: .04, mv: .055}),
  timber: T('Harz und Späne', 118, 164.8, mix, [0, 3, 0, 4], 'x.......x...x...', '....x.......x...', 'x..xx..xx..xx..x', '0...4...0...5...', '4.2.0.2.4.4.4...5.4.2.0.2.......', {swing: .22, pad: 'triangle', low: 'triangle', lead: 'sawtooth', mv: .055}),
  lullaby: T('Unterm Sofa', 84, 261.6, dur, [0, 5, 3, 4], 'x...............', '........x.......', '....x.......x...', '0.......4.......', '4...2...4...7...5...4...2.......', {pad: 'sine', low: 'sine', lead: 'triangle', pv: .06, mv: .1, sev: 1}),
  safari: T('Staub und Fell', 116, 146.8, penta, [0, 0, 3, 2], 'x..x..x...x.x...', '....x..x....x...', 'x.xxx.xxx.xxx.xx', '0..0..4.0..0..2.', '0...2.4.2.0.....4...5.7.5.4.....', {pad: 'triangle', low: 'triangle', lead: 'square', mv: .055}),
  hunt: T('Drei Köpfe', 148, 116.5, harm, [0, 0, 3, 4], 'x..x..x...x.x...', '....x..x....x..x', 'x.xxx.xxx.xxx.xx', '0..0..7.0..0..6.', '7.6.7...0...7.8.7.6.4...2...0...', {lead: 'sawtooth', pv: .045, mv: .075}),
  town: T('Laternengasse', 108, 174.6, dor, [0, 3, 6, 4], 'x.......x.......', '....x.......x...', 'x..xx..xx..xx..x', '0...4...2...5...', '4..5..4.2.0.....2..4..5.7...4...', {swing: .26, pad: 'triangle', low: 'triangle', lead: 'square', mv: .05}),
  oasis: T('Oase der Schatten', 102, 146.8, [0, 1, 4, 5, 7, 8, 10], [0, 1, 0, 6], 'x.....x...x.....', '....x.......x.x.', 'x..xx.x.x..xx.x.', '0.....0...4.....', '0.1.2.1.0...4...5.4.2.1.0.......', {pad: 'triangle', low: 'sine', lead: 'sawtooth', pv: .05, mv: .055}),
  pharaoh: T('Goldmaske', 140, 130.8, [0, 1, 4, 5, 7, 8, 11], [0, 1, 0, 5], 'x..xx...x..xx.x.', '....x.......x.xx', 'x.xxx.xxx.xxx.xx', '0..00..00..00.1.', '4.5.7...8.7.5.4.2.1.2...0...1...', {lead: 'sawtooth', pv: .05, mv: .075}),
  rift: T('Zwischen den Runen', 96, 116.5, phry, [0, 5, 1, 0], 'x.........x.....', '........x.......', 'x.x...x.x.x...x.', '0.....0.....1...', '7.....8.4.....5.1.......0.......', {pad: 'sawtooth', low: 'sine', lead: 'sine', pv: .06, mv: .1, sev: 1}),
  heartbeat: T('Herzschlag', 152, 110, harm, [0, 5, 3, 6], 'x.x.....x.x.....', '....x.......x.xx', 'x.xxx.xxx.xxx.xx', '0.0.7.0.0.0.6.4.', '4.7.9...11..9.7.8.7.4...6.7.....', {lead: 'sawtooth', pv: .055, mv: .085, sev: 1}),
};
// je Turm passende Stücke; Wetter 'fog'/'rain' wählt das düstere
const NEW = new Set(['tide', 'waltz', 'heavenly', 'machine', 'hunt', 'pharaoh', 'heartbeat']);
export function pick(th, wx, boss, floor = 1) {
  const b = BIOMES.find(t => t.id === th) || BIOMES[0]; if (boss) return floor >= 15 && !NEW.has(b.bm) ? 'finale' : b.bm;
  if (['crypt', 'frost', 'forge', 'star', 'city'].includes(th) && (wx === 'fog' || wx === 'rain' || wx === 'storm')) return ['gloom', 'abyss'][floor % 2];
  const l = b.tr; return l[(floor - 1 >> 1) % l.length]; // alle zwei Ebenen ein anderes
}
