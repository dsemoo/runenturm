// Rollen: hp/dmg/spd sind Faktoren auf die Grundwerte, dr = Schaden, der immer abgezogen wird, boss = Faktor gegen Bosse
export const ROLES = {
  tank: {n: 'Tank', p: 'Tanks', c: '#5fa8ff', d: 'Hält viel aus und steht vorne. Macht wenig Schaden, bricht aber Bosse: 30 % mehr.', ic: 'M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z', hp: 1.12, dmg: .85, spd: .95, dr: .05, boss: 1.3},
  sup: {n: 'Support', p: 'Support', c: '#6fe08a', d: 'Heilt und schützt sich und das Team.', ic: 'M12 4v16M4 12h16', hp: 1.08, dmg: .9, spd: 1, dr: 0},
  sin: {n: 'Assassin', p: 'Assassins', c: '#ff5f8f', d: 'Wenig Leben, sehr schnell, sehr viel Schaden aus der Nähe.', ic: 'M19 3l-9 11M14 3h5v5M7 12l5 5M9 16l-5 5', hp: 1.22, dmg: 1.2, spd: 1.08, dr: .1},
  mark: {n: 'Marksman', p: 'Marksmen', c: '#ffc04a', d: 'Schießt aus sicherer Entfernung. Hält wenig aus.', ic: 'M12 4a8 8 0 1 0 .1 0M12 1v6M12 17v6M1 12h6M17 12h6', hp: 1.2, dmg: 1, spd: 1, dr: 0},
  mage: {n: 'Elementalist', p: 'Elementalists', c: '#b88aff', d: 'Trifft viele Gegner zugleich: Feuer, Eis und Blitz.', ic: 'M12 2c1 5 7 7 7 13a7 7 0 0 1-14 0c0-3 2-4 3-7 2 1 3 2 3 4 2-3 1-7 1-10z', hp: 1.2, dmg: 1, spd: 1, dr: 0},
};
// je Held: Rolle, zweite Attacke [Name, Text, Abklingzeit in s, Symbol], Feinabgleich des Schadens (k)
export const KIT = {
  shield: {role: 'tank', k: 0.85, x2: ['Shield Bash', 'Stürmt nach vorn, friert Getroffene kurz ein und schützt dich 2 s lang.', 7]},
  brokk: {role: 'tank', k: 1, x2: ['Iron Stance', '4 s lang nur 40 % Schaden, dazu ein Bodenstoß.', 10]},
  knight: {role: 'tank', k: 0.83, x2: ['Grave Grasp', 'Geisterhände halten alles vor dir fest und heilen dich.', 8]},
  bjorn: {role: 'tank', k: .9, x2: ['Skull Leap', 'Springt nach vorn und schmettert die Axt in den Boden.', 7]},
  tilda: {role: 'sup', k: 1.85, x2: ['Healing Spring', 'Blumenkreis, der dich und Freunde 5 s lang heilt.', 11]},
  freya: {role: 'sup', k: 1.12, x2: ['Sun Blessing', 'Schild für dich und Freunde: 3 s lang nur 40 % Schaden.', 11]},
  grimm: {role: 'sup', k: 1.25, x2: ['Soul Bond', 'Saugt fünf Gegner aus und heilt dich und Freunde.', 9]},
  nia: {role: 'sin', k: 1.08, x2: ['Shadow Step', 'Springt hinter den nächsten Gegner und sticht hart zu.', 5]},
  yuki: {role: 'sin', k: 1.2, x2: ['Storm Cut', 'Rast geradeaus und schneidet alles auf dem Weg.', 6]},
  zara: {role: 'sin', k: 1.95, x2: ['Crane Kick', 'Drei Tritte im Vorwärtssprung, der letzte schleudert weg.', 6]},
  gnome: {role: 'mark', k: 1, x2: ['Sticky Mines', 'Wirft drei Minen, die nach kurzer Zeit hochgehen.', 7]},
  archer: {role: 'mark', k: 1.07, x2: ['Raven Leap', 'Springt zurück und schießt dabei sieben Pfeile.', 6]},
  kaz: {role: 'mark', k: 1.80, x2: ['Rocket Jump', 'Sprengt sich in die Luft und fliegt weg.', 8]},
  mage: {role: 'mage', k: 1.02, x2: ['Flame Carpet', 'Der Boden vor dir brennt 4 s lang.', 8]},
  oskar: {role: 'mage', k: 1.84, x2: ['Ice Prison', 'Friert alles um das Ziel ein.', 9]},
  rurik: {role: 'mage', k: 2.0, x2: ['Lightning Leap', 'Wird zum Blitz und schlägt beim Ziel ein.', 7]},
};
