// Leistungsregler: a = mittlere Bildzeit, lvl 0 volle Güte, 1-3 immer sparsamer, 4 = volle Güte und fest
export function tune(a, lvl, base) {
  if (lvl >= 4 || a <= .027) return {lvl, base};
  if (!lvl) return {lvl: 1, base: a};
  if (lvl < 3) return {lvl: lvl + 1, base};
  return {lvl: a > base * .88 ? 4 : 3, base}; // kaum schneller geworden: die Bremse ist nicht die Grafik
}
