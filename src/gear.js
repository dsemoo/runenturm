// Ausrüstung: je ein Teil für Waffe, Rüstung und Relikt, gilt für alle Helden. Reine Logik ohne Oberfläche (gear_test.mjs).
// st: Werte ändern (Stufe 1 bis 5) · pk: Rune, mit der jeder Lauf beginnt
export const SLOTS = [['w', 'Waffe'], ['a', 'Rüstung'], ['r', 'Relikt']];
const z = (v, n = 1) => v.toFixed(n).replace('.', ',').replace(/,0$/, '');
export const GEAR = [
  {id: 'whet', s: 'w', r: 0, n: 'Whetstone', d: l => `+${3 + 2 * l} % Schaden`, st: (s, l) => { s.dmg *= 1 + (3 + 2 * l) / 100 }},
  {id: 'edge', s: 'w', r: 0, n: 'Serrated Edge', d: l => `+${2 + l} % Krit-Chance`, st: (s, l) => { s.crit += (2 + l) / 100 }},
  {id: 'grip', s: 'w', r: 0, n: 'Quick Grip', d: l => `+${2 + 2 * l} % Angriffstempo`, st: (s, l) => { s.as *= 1 + (2 + 2 * l) / 100 }},
  {id: 'ember', s: 'w', r: 1, n: 'Ember Oil', pk: 'burn', d: l => `+${2 * l} % Schaden`, st: (s, l) => { s.dmg *= 1 + 2 * l / 100 }},
  {id: 'rime', s: 'w', r: 1, n: 'Frost Oil', pk: 'frost', d: l => `+${2 * l} % Reichweite und Fläche`, st: (s, l) => { s.area *= 1 + 2 * l / 100 }},
  {id: 'coil', s: 'w', r: 2, n: 'Storm Coil', pk: 'chain', d: l => `+${l + 1} % Krit-Chance`, st: (s, l) => { s.crit += (l + 1) / 100 }},
  {id: 'hook', s: 'w', r: 2, n: 'Reaper Hook', pk: 'exec', d: l => `+${2 * l} % Schaden`, st: (s, l) => { s.dmg *= 1 + 2 * l / 100 }},
  {id: 'twin', s: 'w', r: 3, n: 'Twin Blade', pk: 'multi', d: l => `+${2 * l} % Schaden`, st: (s, l) => { s.dmg *= 1 + 2 * l / 100 }},
  {id: 'vest', s: 'a', r: 0, n: 'Leather Vest', d: l => `+${4 + 2 * l} % Leben`, st: (s, l) => { s.hp *= 1 + (4 + 2 * l) / 100 }},
  {id: 'plate', s: 'a', r: 0, n: 'Iron Plate', d: l => `${l + 1} % weniger Schaden`, st: (s, l) => { s.dr = 1 - (1 - s.dr) * (1 - (l + 1) / 100) }},
  {id: 'boots', s: 'a', r: 0, n: 'Swift Boots', d: l => `+${2 + l} % Lauftempo`, st: (s, l) => { s.spd *= 1 + (2 + l) / 100 }},
  {id: 'mail', s: 'a', r: 1, n: 'Thorn Mail', pk: 'thorn', d: l => `+${2 * l} % Leben`, st: (s, l) => { s.hp *= 1 + 2 * l / 100 }},
  {id: 'cape', s: 'a', r: 1, n: 'Shadow Cape', pk: 'mine', d: l => `Ausweichen lädt ${2 * l} % schneller`, st: (s, l) => { s.dcd *= 1 - 2 * l / 100 }},
  {id: 'fur', s: 'a', r: 2, n: 'Yeti Fur', pk: 'reg', d: l => `+${3 + 2 * l} % Leben`, st: (s, l) => { s.hp *= 1 + (3 + 2 * l) / 100 }},
  {id: 'belt', s: 'a', r: 2, n: 'Axe Belt', pk: 'orbit', d: l => `${l} % weniger Schaden`, st: (s, l) => { s.dr = 1 - (1 - s.dr) * (1 - l / 100) }},
  {id: 'titan', s: 'a', r: 3, n: 'Titan Heart', pk: 'giant', d: l => `+${2 * l} % Leben`, st: (s, l) => { s.hp *= 1 + 2 * l / 100 }},
  {id: 'clover', s: 'r', r: 0, n: 'Lucky Clover', d: l => `Seltene Runen ${8 + 4 * l} % häufiger`, st: (s, l) => { s.luck += (8 + 4 * l) / 100 }},
  {id: 'glass', s: 'r', r: 0, n: 'Hourglass', d: l => `Zweite Attacke lädt ${3 + 2 * l} % schneller`, st: (s, l) => { s.scd *= 1 - (3 + 2 * l) / 100 }},
  {id: 'orb', s: 'r', r: 0, n: 'Rune Orb', d: l => `Ultimate lädt ${4 + 3 * l} % schneller`, st: (s, l) => { s.ult *= 1 + (4 + 3 * l) / 100 }},
  {id: 'eye', s: 'r', r: 1, n: 'Hawk Eye', pk: 'crit', d: l => `+${l} % Krit-Chance`, st: (s, l) => { s.crit += l / 100 }},
  {id: 'cup', s: 'r', r: 1, n: 'Blood Cup', pk: 'leech', d: l => `+${z(.2 * l)} % Leben aus Schaden`, st: (s, l) => { s.leech += .002 * l }},
  {id: 'skull', s: 'r', r: 2, n: 'Raven Skull', pk: 'raven', d: l => `+${2 * l} % Angriffstempo`, st: (s, l) => { s.as *= 1 + 2 * l / 100 }},
  {id: 'star', s: 'r', r: 2, n: 'Fallen Star', pk: 'meteor', d: l => `+${2 * l} % Schaden`, st: (s, l) => { s.dmg *= 1 + 2 * l / 100 }},
  {id: 'egg', s: 'r', r: 3, n: 'Phoenix Egg', pk: 'phoenix', d: l => `+${2 * l} % Leben`, st: (s, l) => { s.hp *= 1 + 2 * l / 100 }},
];
export const GI = Object.fromEntries(GEAR.map(g => [g.id, g])), TOP = 5;
// Verbessern kostet doppelte Teile und Splitter: [Teile] für Stufe 2, 3, 4, 5
const NEED = [1, 2, 4, 8], COST = [80, 180, 400, 900];
export const needOf = l => NEED[l - 1] || 0, costOf = (g, l) => Math.round(COST[g.r] * [1, 1.8, 3.2, 5.5][l - 1] / 10) * 10 || 0;
const all = NEED.reduce((a, b) => a + b, 0), open = (S, id) => { const q = S.gear[id]; if (!q) return all + 1; let n = -q[1]; for (let l = q[0]; l < TOP; l++) n += needOf(l); return n }; // wie viele Teile noch nützen
export const worn = S => SLOTS.map(([s]) => S.eq[s]).filter(id => S.gear[id]).map(id => [id, S.gear[id][0]]);
export const canUp = (S, id) => { const q = S.gear[id]; return !!q && q[0] < TOP && q[1] >= needOf(q[0]) }, todo = S => GEAR.filter(g => canUp(S, g.id) && S.coins >= costOf(g, S.gear[g.id][0])).length;
export function add(S, id) { const g = GI[id], q = S.gear[id]; if (!q) { S.gear[id] = [1, 0]; if (!S.eq[g.s]) S.eq[g.s] = id } else q[1]++ }
export function wear(S, id) { const g = GI[id]; if (!S.gear[id]) return false; S.eq[g.s] = S.eq[g.s] === id ? '' : id; return true }
export function upgrade(S, id) { const q = S.gear[id]; if (!canUp(S, id)) return false; const c = costOf(GI[id], q[0]); if (S.coins < c) return false; S.coins -= c; q[1] -= needOf(q[0]); q[0]++; return true }
// Truhen: [Chance auf ein Teil, Gewichte Common bis Legendary]
export const DROP = [[.35, [80, 18, 2, 0]], [.7, [62, 28, 9, 1]], [1, [42, 36, 18, 4]], [2, [15, 40, 33, 12]]];
export function roll(S, i, r = Math.random) { const [n, w] = DROP[i], out = []; for (let k = n; k > 0; k--) { if (r() >= k) continue; const l = GEAR.filter(g => open(S, g.id) > 0 && w[g.r]), t = l.reduce((a, g) => a + w[g.r], 0); let q = r() * t; const g = l.find(g => (q -= w[g.r]) < 0) || l[l.length - 1]; if (g) { out.push(g.id); add(S, g.id) } } return out }
export function cleanGear(o, s) { s.gear = {}; for (const g of GEAR) { const q = o.gear?.[g.id]; if (Array.isArray(q) && q[0] >= 1) s.gear[g.id] = [Math.min(TOP, q[0] | 0), Math.max(0, Math.min(99, q[1] | 0))] } s.eq = {}; for (const [k] of SLOTS) { const id = o.eq?.[k]; s.eq[k] = typeof id === 'string' && Object.hasOwn(GI, id) && GI[id].s === k && s.gear[id] ? id : '' } }
