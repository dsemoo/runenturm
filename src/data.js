import {KIT, ROLES} from './roles.js';
// Spielinhalte: Helden, Gegner, Bosse, Buffs, dauerhafte Verbesserungen, Stockwerk-Themen
export const HEROES = [
  {id: 'gnome', x30: ['Nietenhagel', 'Ein Ring aus Sprengnieten um dich.'], rig: 'gnome', name: 'Pim Zahnrad', cls: 'Gnomentüftler', col: '#f0a23a', kind: 'aim', price: 0, hp: 100, dmg: 8.8, as: 2.9, rng: 8, spd: 5.1, area: 1.5,
    wep: ['Nietenbüchse', 'Schnellfeuer. Jeder 6. Schuss ist eine Sprengniete.'], ult: ['Kesselturm', 'Stellt ein Geschütz auf, das 12 s lang feuert.'], pas: ['Tüfteleifer', 'Sprengnieten reißen alles im Umkreis mit.']},
  {id: 'shield', x30: ['Runenwurf', 'Schleudert sieben Äxte im Fächer.'], rig: 'shield', name: 'Runa Schildbruch', cls: 'Schildmaid', col: '#5fb4ff', kind: 'slash', price: 0, hp: 140, dmg: 19, as: 1.65, rng: 2.7, spd: 5.2, area: 2.9,
    wep: ['Runenaxt', 'Breite Hiebe. Jeder 3. Schlag trifft rundum.'], ult: ['Schildsturm', 'Wirbelt 4 s lang, schnell, mit 75 % Schild.'], pas: ['Schildwall', 'Blockt alle 9 s einen Treffer komplett.']},
  {id: 'mage', x30: ['Drachenatem', 'Eine Feuerwalze nach vorn.'], rig: 'mage', name: 'Vaela Glutblut', cls: 'Drachenblut-Magierin', col: '#ff6a3a', kind: 'staff', price: 2000, hp: 90, dmg: 18, as: 1.35, rng: 8.5, spd: 5, area: 1.8,
    wep: ['Klauenstab', 'Feuerkugeln, die beim Aufprall explodieren.'], ult: ['Schuppenregen', 'Zwölf Meteore stürzen auf deine Feinde.'], pas: ['Drachenglut', 'Alle Treffer setzen Gegner in Brand.']},
  {id: 'knight', x30: ['Gruftspalte', 'Klingen brechen in einer Linie aus dem Boden.'], rig: 'knight', name: 'Morten Knochentreu', cls: 'Gruftritter', col: '#4fe0ff', kind: 'heavy', price: 5000, hp: 135, dmg: 36, as: 1, rng: 3.1, spd: 4.8, area: 3.4,
    wep: ['Grabgeläut', 'Zweihänder. Langsam, gewaltig, heilt 3 % des Schadens.'], ult: ['Seelenernte', 'Geisterklingen treffen alles im Umkreis und heilen dich.'], pas: ['Eidbruch', 'Steht einmal pro Boss-Etappe von den Toten auf.']},
  {id: 'archer', x30: ['Pfeilregen', 'Pfeile hageln auf das Ziel.'], rig: 'archer', name: 'Isra Rabenruf', cls: 'Rabenschützin', col: '#a77bff', kind: 'aim', price: 9000, hp: 92, dmg: 17, as: 1.75, rng: 9.5, spd: 5.4, area: 1,
    wep: ['Schwingenbogen', 'Pfeile durchbohren zwei Gegner.'], ult: ['Rabenschwarm', 'Zwanzig Geisterraben jagen eure Feinde.'], pas: ['Lauerblick', '+15 % Krit. Nach dem Ausweichen: Dreifachschuss.']},
  {id: 'brokk', x30: ['Himmelsamboss', 'Ein riesiger Amboss zerschmettert das Ziel.'], rig: 'brokk', name: 'Brokk Hammerfaust', cls: 'Zwergenschmied', col: '#ff9f2e', kind: 'heavy', price: 1200, hp: 150, dmg: 27, as: 1.05, rng: 2.8, spd: 4.7, area: 3,
    wep: ['Ambosshammer', 'Schmettert einen Kreis vor sich. Langsam, aber breit.'], ult: ['Donnerschlag', 'Drei Schockwellen, die alles einfrieren.'], pas: ['Schmiedewut', 'Jeder 4. Hammerschlag friert Gegner kurz ein.']},
  {id: 'nia', x30: ['Klingenkranz', '24 Klingen fliegen in alle Richtungen.'], rig: 'nia', name: 'Nia Dolchtanz', cls: 'Schattendiebin', col: '#ff3f9a', kind: 'slash', price: 1800, hp: 92, dmg: 10.5, as: 3, rng: 2.3, spd: 5.8, area: 2.4,
    wep: ['Zwillingsdolche', 'Sehr schnelle, kurze Stiche.'], ult: ['Schattenklingen', 'Springt nacheinander zu 8 Gegnern. Dabei unverwundbar.'], pas: ['Hinterhalt', '+20 % Krit-Chance.']},
  {id: 'tilda', x30: ['Dornenranken', 'Wurzeln brechen unter fünf Gegnern hervor und frieren sie fest.'], rig: 'tilda', name: 'Tilda Dornwurz', cls: 'Hainhüterin', col: '#6fe04a', kind: 'staff', price: 2500, hp: 108, dmg: 10, as: 1.6, rng: 8, spd: 5, area: 1.6,
    wep: ['Dornenstab', 'Drei Blätter, die ihr Ziel suchen.'], ult: ['Lebensbaum', 'Heilt dich und Freunde in der Nähe und schlägt aus dem Boden.'], pas: ['Wurzelkraft', 'Heilt 0,4 % Leben pro Sekunde.']},
  {id: 'oskar', x30: ['Eislanze', 'Drei riesige Eislanzen durchschlagen alles.'], rig: 'oskar', name: 'Oskar Frostnadel', cls: 'Eisrufer', col: '#7fe4ff', kind: 'staff', price: 3000, hp: 90, dmg: 9.5, as: 1.45, rng: 7.5, spd: 4.9, area: 1.8,
    wep: ['Eiszepter', 'Drei Eissplitter im Fächer, sie verlangsamen.'], ult: ['Kältesturz', 'Friert alles im weiten Umkreis ein.'], pas: ['Frostherz', '+35 % Schaden gegen verlangsamte Gegner.']},
  {id: 'rurik', x30: ['Kettenblitz', 'Ein Blitz springt durch acht Gegner.'], rig: 'rurik', name: 'Rurik Blitzspeer', cls: 'Sturmspeerkämpfer', col: '#ffe23a', kind: 'slash', price: 3500, hp: 118, dmg: 23, as: 1.35, rng: 4.2, spd: 5.2, area: 4.4,
    wep: ['Sturmspeer', 'Langer, schmaler Stoß, der durch alle geht.'], ult: ['Gewitterwurf', 'Blitze schlagen in bis zu 14 Gegner.'], pas: ['Funkenspitze', 'Jeder 5. Stoß springt als Blitz weiter.']},
  {id: 'kaz', x30: ['Dicke Berta', 'Eine Riesenbombe mit gewaltiger Explosion.'], rig: 'kaz', name: 'Kazimir Pulverfass', cls: 'Sprengmeister', col: '#ff5a2a', kind: 'aim', price: 4000, hp: 104, dmg: 22, as: 0.95, rng: 7, spd: 4.8, area: 2,
    wep: ['Bombenschleuder', 'Langsame Bomben mit großer Explosion.'], ult: ['Bombenteppich', 'Eine Schneise aus Explosionen nach vorn.'], pas: ['Dicke Lunte', 'Explosionen sind 25 % größer.']},
  {id: 'yuki', x30: ['Wirbelwelle', 'Klingenwellen in alle Richtungen.'], rig: 'yuki', name: 'Yuki Windklinge', cls: 'Windschwertkämpferin', col: '#4affd0', kind: 'slash', price: 5500, hp: 104, dmg: 15, as: 1.9, rng: 3, spd: 5.6, area: 3,
    wep: ['Windklinge', 'Hieb, der eine Klingenwelle nach vorn schickt.'], ult: ['Tausend Schnitte', 'Zwei Sekunden Klingensturm um sie herum.'], pas: ['Rückenwind', 'Jeder 5. Hieb schickt drei Wellen.']},
  {id: 'grimm', x30: ['Seelenkreis', 'Ein Ring aus Seelenexplosionen.'], rig: 'grimm', name: 'Grimm Seelenhirte', cls: 'Totenrufer', col: '#9bff5a', kind: 'staff', price: 6500, hp: 100, dmg: 16, as: 1.5, rng: 8, spd: 4.8, area: 1.6,
    wep: ['Seelenlaterne', 'Langsame Seelen, die Gegner verfolgen.'], ult: ['Geisterwache', 'Zwei Geisterschützen kämpfen 12 s mit.'], pas: ['Seelenernte', 'Heilt 1 % Leben je Treffer mit Krit.']},
  {id: 'freya', x30: ['Sonnensäulen', 'Licht trifft drei Gegner und heilt dich.'], rig: 'freya', name: 'Freya Sonnenlanze', cls: 'Sonnenritterin', col: '#ffd24a', kind: 'heavy', price: 7500, hp: 140, dmg: 25, as: 1.15, rng: 3.2, spd: 4.9, area: 3.3,
    wep: ['Sonnenstreitkolben', 'Weite Hiebe. Jeder 6. heilt 4 % Leben.'], ult: ['Heiliges Licht', 'Lichtschlag um sie herum, heilt dich und Freunde.'], pas: ['Gesegnet', 'Nimmt 8 % weniger Schaden.']},
  {id: 'zara', x30: ['Himmelstritt', 'Eine Druckwelle schleudert alles weg.'], rig: 'zara', name: 'Zara Sturmfaust', cls: 'Kampfmönchin', col: '#c24aff', kind: 'slash', price: 8500, hp: 112, dmg: 10, as: 3.3, rng: 2.2, spd: 6, area: 2.3,
    wep: ['Eisenfäuste', 'Trommelfeuer aus Schlägen.'], ult: ['Faustgewitter', 'Schlägt 3 s lang alles um sich herum weg.'], pas: ['Im Fluss', 'Je länger die Serie, desto schneller (bis +30 %).']},
];

// Rolle und zweite Attacke anheften, Werte an die Rolle anpassen
for (const h of HEROES) { const k = KIT[h.id], r = ROLES[k.role]; Object.assign(h, {role: k.role, x2: k.x2, dr: r.dr, bk: r.boss || 1, hp: Math.round(h.hp * r.hp), dmg: h.dmg * r.dmg * k.k, spd: h.spd * r.spd}) }

// Stufenpfad jedes Helden; zusätzlich gibt jede Stufe +2 % Leben und Schaden
export const PATH = [[2, 'Flink', '+5 % Lauftempo'], [3, 'Funke', 'Ulti lädt 10 % schneller'], [5, 'Zäh', '+8 % Leben'], [10, 'Meisterwaffe', '+10 % Angriffstempo'], [20, 'Skin: Königsgold', 'Goldene Rüstung mit dunklem Stoff'], [30, 'Neue Attacke', ''], [40, 'Veteran', '+12 % Schaden'], [50, 'Skin: Sternenglut', 'Leuchtet, mit Sternenschweif']];
export const SKINS = [['Original', 1], ['Königsgold', 20], ['Sternenglut', 50]];

export const RAR = [{n: 'Gewöhnlich', c: '#9fb0c4'}, {n: 'Selten', c: '#4fa8ff'}, {n: 'Episch', c: '#c06bff'}, {n: 'Legendär', c: '#ffb43a'}];
const pc = x => Math.round(x * 100) + ' %';
// r: Seltenheit, max: Stapel, d(n): Text bei Stufe n, st: Werte, syn: Verbindungen
export const PERKS = [
  {id: 'dmg', n: 'Scharfe Runen', r: 0, max: 8, d: n => `+${15 * n} % Schaden`, st: (s, n) => s.dmg *= 1 + .15 * n, ic: 'M5 19 16 8M14 5l5 5M16 8l4-4M5 15l4 4M4 20l2-2'},
  {id: 'as', n: 'Blitzhände', r: 0, max: 7, d: n => `+${12 * n} % Angriffstempo`, st: (s, n) => s.as *= 1 + .12 * n, ic: 'M4 8h9M2 12h9M4 16h9M13 5l7 7-7 7'},
  {id: 'hp', n: 'Bärenherz', r: 0, max: 8, d: n => `+${20 * n} % Leben, heilt sofort 20 %`, st: (s, n) => s.hp *= 1 + .2 * n, ic: 'M12 20C5 15 3 11 3 8a4.5 4.5 0 0 1 9-1 4.5 4.5 0 0 1 9 1c0 3-2 7-9 12z'},
  {id: 'spd', n: 'Windstiefel', r: 0, max: 4, d: n => `+${8 * n} % Lauftempo`, st: (s, n) => s.spd *= 1 + .08 * n, ic: 'M9 3v10l-5 4v3h15v-3l-6-3V3zM2 7h4M1 11h4'},
  {id: 'arm', n: 'Eisenhaut', r: 0, max: 6, d: n => `${pc(1 - .91 ** n)} weniger Schaden`, st: (s, n) => s.dr = 1 - (1 - s.dr) * .91 ** n, ic: 'M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z'},
  {id: 'crit', n: 'Falkenauge', r: 0, max: 6, d: n => `+${8 * n} % Krit-Chance`, st: (s, n) => s.crit += .08 * n, syn: ['storm'], ic: 'M2 12c5-8 15-8 20 0-5 8-15 8-20 0zM12 9a3 3 0 1 0 .1 0'},
  {id: 'area', n: 'Weiter Bogen', r: 0, max: 5, d: n => `+${12 * n} % Reichweite und Fläche`, st: (s, n) => s.area *= 1 + .12 * n, ic: 'M12 12V3M12 12l8 5M12 12l-8 5M12 2a10 10 0 1 0 .1 0'},
  {id: 'mag', n: 'Splittergier', r: 0, max: 4, d: n => `+${25 * n} % Runensplitter, größerer Sog`, st: (s, n) => { s.gold *= 1 + .25 * n; s.mag += 1.5 * n }, ic: 'M12 2l6 7-6 13L6 9zM6 9h12'},
  {id: 'reg', n: 'Moosbalsam', r: 0, max: 5, d: n => `Heilt ${(.4 * n).toFixed(1).replace('.', ',')} % Leben pro Sekunde`, st: (s, n) => s.reg += .004 * n, ic: 'M5 19C4 9 10 4 20 4c0 10-5 16-15 15zM5 19l8-8'},
  {id: 'burn', n: 'Flammenzunge', r: 1, max: 4, d: n => `Treffer verbrennen: ${40 * n} % Schaden über 3 s`, syn: ['frost', 'soul'], ic: 'M12 2c1 5 7 7 7 13a7 7 0 0 1-14 0c0-3 2-4 3-7 2 1 3 2 3 4 2-3 1-7 1-10z'},
  {id: 'frost', n: 'Frostbiss', r: 1, max: 4, d: n => `Treffer verlangsamen, ${6 * n} % Chance auf Einfrieren`, syn: ['burn', 'ice'], ic: 'M12 2v20M3 7l18 10M21 7L3 17M9 3l3 3 3-3M9 21l3-3 3 3'},
  {id: 'chain', n: 'Kettenblitz', r: 1, max: 4, d: n => `20 % Chance: Blitz springt auf ${1 + n} Gegner`, syn: ['storm'], ic: 'M13 2L5 13h6l-2 9 9-12h-6z'},
  {id: 'echo', n: 'Echo-Schlag', r: 1, max: 3, d: n => `${15 * n} % Chance, doppelt anzugreifen`, ic: 'M4 20L14 6M10 20L20 6M12 4l4 4M18 4l3 3'},
  {id: 'thorn', n: 'Dornenpanzer', r: 1, max: 3, d: n => `Wirst du getroffen: Dornenstoß mit ${200 * n} % Schaden`, ic: 'M12 6a6 6 0 1 0 .1 0M12 6V1M12 18v5M6 12H1M18 12h5M8 8L4 4M16 8l4-4M8 16l-4 4M16 16l4 4'},
  {id: 'leech', n: 'Blutpakt', r: 1, max: 3, d: n => `${2 * n} % des Schadens heilen dich (max. 2,5 % Leben pro s)`, st: (s, n) => s.leech += .02 * n, syn: ['bers'], ic: 'M12 3c4 6 6 8 6 12a6 6 0 0 1-12 0c0-4 2-6 6-12zM9 15a3 3 0 0 0 3 3'},
  {id: 'orbit', n: 'Kreisende Äxte', r: 1, max: 4, d: n => `${n + 1} Runenäxte umkreisen dich`, ic: 'M12 9a3 3 0 1 0 .1 0M4 7a10 10 0 0 1 8-5M20 7a10 10 0 0 1 0 10M12 22a10 10 0 0 1-8-5M1 6l5 2M20 4v5M11 20l3 3'},
  {id: 'exec', n: 'Henkersrune', r: 1, max: 3, d: n => `+${40 * n} % Schaden gegen Gegner unter 35 % Leben`, ic: 'M6 3v18M6 4c8-2 13 2 13 7-5 0-8 1-13 4'},
  {id: 'mine', n: 'Sprengschritt', r: 1, max: 3, d: n => `Ausweichen hinterlässt eine Explosion (${250 * n} %)`, syn: ['dodge'], ic: 'M10 9a6.5 6.5 0 1 0 .1 0M14 10l3-4M17 6c0-3 3-3 4-1M19 9l3 1M21 2l1-1'},
  {id: 'dodge', n: 'Schattenrolle', r: 1, max: 3, d: n => `Ausweichen und Fähigkeit laden ${pc(1 - .8 ** n)} schneller`, st: (s, n) => { s.dcd *= .8 ** n; s.scd *= .8 ** n }, syn: ['mine'], ic: 'M20 12a8 8 0 1 1-3-6M17 2v5h-5M9 12h6'},
  {id: 'shard', n: 'Splittertod', r: 1, max: 3, d: n => `Besiegte Gegner verschießen ${2 + 2 * n} Splitter`, ic: 'M12 8l4 4-4 4-4-4zM12 1v4M12 19v4M1 12h4M19 12h4M4 4l3 3M17 17l3 3M20 4l-3 3M7 17l-3 3'},
  {id: 'multi', n: 'Zwillingsrune', r: 2, max: 3, d: n => `+${n} Geschoss${n > 1 ? 'e' : ''} (Nahkampf: +${n} Schwertwelle${n > 1 ? 'n' : ''})`, ic: 'M4 20L8 4M12 20V3M20 20L16 4M6 7l2-3 2 2M10 6l2-3 2 3M14 6l2-2 2 3'},
  {id: 'raven', n: 'Geisterrabe', r: 2, max: 3, d: n => `${n} Rabe${n > 1 ? 'n greifen' : ' greift'} mit dir an`, ic: 'M2 8c5 0 6 4 10 4s5-4 10-4c-1 6-5 9-10 9S3 14 2 8zM12 17v4M10 9l2-3 2 3'},
  {id: 'meteor', n: 'Sternenfall', r: 2, max: 3, d: n => `Alle ${(5.5 - n).toFixed(1).replace('.', ',')} s schlägt ein Meteor ein (400 %)`, syn: ['burn', 'soul'], ic: 'M8 11a5 5 0 1 0 .1 0M12 12l9-10M9 10l5-7M14 15l7-5'},
  {id: 'nova', n: 'Frostnova', r: 2, max: 3, d: n => `Alle 6 s eine Eiswelle (${150 * n} %), die verlangsamt`, syn: ['ice', 'burn'], ic: 'M12 8a4 4 0 1 0 .1 0M12 2a10 10 0 1 0 .1 0M12 8v8M8 12h8'},
  {id: 'ult', n: 'Runenfluss', r: 2, max: 3, d: n => `Ultimate lädt ${35 * n} % schneller`, st: (s, n) => s.ult *= 1 + .35 * n, ic: 'M12 2v20M12 6l6 5M12 6L6 11M12 13l6 5M12 13l-6 5'},
  {id: 'giant', n: 'Riesenblut', r: 2, max: 2, d: n => `+${25 * n} % Leben, Schaden und Körpergröße`, st: (s, n) => { s.hp *= 1 + .25 * n; s.dmg *= 1 + .25 * n; s.size += .15 * n }, ic: 'M12 3a3 3 0 1 0 .1 0M5 22v-7l-2-4 5-1h8l5 1-2 4v7M9 22v-5h6v5'},
  {id: 'phoenix', n: 'Phönixfeder', r: 3, max: 1, d: () => 'Beim Tod stehst du einmal mit voller Kraft wieder auf', ic: 'M12 22C4 18 4 9 12 2c8 7 8 16 0 20zM12 22V8M12 12l4-3M12 16l5-3M12 12L8 9M12 16l-5-3'},
  {id: 'soul', n: 'Drachenseele', r: 3, max: 1, d: () => 'Brennende Gegner explodieren beim Tod (300 %)', syn: ['burn', 'meteor'], ic: 'M3 4l5 5h8l5-5-2 10-7 8-7-8zM9 13h1M14 13h1M10 18h4'},
  {id: 'storm', n: 'Sturmkrone', r: 3, max: 1, d: () => 'Jeder kritische Treffer ruft einen Blitz (150 %)', syn: ['crit', 'chain'], ic: 'M3 18h18M4 15L2 6l6 4 4-7 4 7 6-4-2 9zM12 12l-2 3h4l-2 3'},
  {id: 'bers', n: 'Berserkerblut', r: 3, max: 1, d: () => 'Je weniger Leben, desto mehr Schaden (bis +120 %)', syn: ['leech'], ic: 'M4 9l3-6 3 5h4l3-5 3 6-2 8-6 5-6-5zM8 12l3 1M16 12l-3 1M9 17h6'},
  {id: 'ice', n: 'Eisbrecher', r: 3, max: 1, d: () => '+70 % Schaden gegen verlangsamte oder gefrorene Gegner', syn: ['frost', 'nova'], ic: 'M12 2l7 6-3 14H8L5 8zM12 2v8l-7-2M12 10l7-2M12 10l-4 12M12 10l4 12'},
];
export const PERK = Object.fromEntries(PERKS.map(p => [p.id, p]));

// dauerhafte Verbesserungen
export const META = [
  {id: 'hp', n: 'Lebensrune', d: n => `+${6 * n} % Leben`, max: 15, c: 30, ic: 'hp'}, {id: 'dmg', n: 'Kampfrune', d: n => `+${6 * n} % Schaden`, max: 15, c: 35, ic: 'dmg'},
  {id: 'as', n: 'Eilrune', d: n => `+${3 * n} % Angriffstempo`, max: 10, c: 45, ic: 'as'}, {id: 'arm', n: 'Schutzrune', d: n => `${3 * n} % weniger Schaden`, max: 10, c: 45, ic: 'arm'},
  {id: 'crit', n: 'Schicksalsrune', d: n => `+${2 * n} % Krit-Chance`, max: 10, c: 45, ic: 'crit'}, {id: 'ult', n: 'Kraftrune', d: n => `Ultimate lädt ${8 * n} % schneller`, max: 10, c: 40, ic: 'ult'},
  {id: 'gold', n: 'Gierrune', d: n => `+${10 * n} % Runensplitter`, max: 10, c: 50, ic: 'mag'}, {id: 'luck', n: 'Glücksrune', d: n => `Seltene Buffs ${12 * n} % häufiger`, max: 10, c: 60, ic: 'phoenix'},
  {id: 'roll', n: 'Wandelrune', d: n => `${n}× Buff-Auswahl neu würfeln pro Lauf`, max: 5, c: 90, ic: 'dodge'}, {id: 'start', n: 'Ahnenrune', d: n => `Starte mit ${n} zufälligen Buff${n === 1 ? '' : 's'}`, max: 3, c: 400, ic: 'multi'},
];
export const level = xp => Math.min(50, Math.floor((xp / 250) ** (1 / 1.5) + 1e-9) + 1), xpAt = l => Math.ceil(250 * (l - 1) ** 1.5);
export const rngOf = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 };
export const metaCost = (m, l) => Math.round(m.c * 1.42 ** l / 5) * 5;

export function calcStats(hero, up, lvl, perks) {
  const h = HEROES[hero], u = k => up[k] || 0, m = 1 + .02 * (lvl - 1), at = l => lvl >= l;
  const s = {hp: h.hp * m * (1 + .06 * u('hp')), dmg: h.dmg * m * (1 + .06 * u('dmg')), as: h.as * (1 + .03 * u('as')), dr: h.dr + (h.id === 'freya' ? .08 : 0) + .03 * u('arm'), crit: .05 + (h.id === 'archer' ? .15 : h.id === 'nia' ? .2 : 0) + .02 * u('crit'),
    ult: 1 + .08 * u('ult'), gold: .6 * (1 + .1 * u('gold')), rng: h.rng, spd: h.spd, area: 1, reg: h.id === 'tilda' ? .004 : 0, leech: h.id === 'knight' ? .03 : 0, dcd: 1, scd: 1, mag: 0, size: 1};
  if (at(2)) s.spd *= 1.05; if (at(3)) s.ult *= 1.1; if (at(5)) s.hp *= 1.08; if (at(10)) s.as *= 1.1; if (at(40)) s.dmg *= 1.12;
  for (const p of PERKS) if (p.st && perks[p.id]) p.st(s, perks[p.id]);
  s.hp = Math.round(s.hp); s.crit = Math.min(1, s.crit); return s;
}

// Gegner: val = Kosten im Wellenbudget
export const FOES = [
  {id: 'bones', hp: 26, dmg: 9, spd: 2.7, r: .42, val: 1, ai: 'melee', kind: 'slash', rng: 1.7, wind: .6, cd: 1, c: 0xe2d8bd},
  {id: 'bowman', hp: 20, dmg: 9, spd: 2.4, r: .4, val: 1.4, ai: 'shoot', kind: 'aim', rng: 8, wind: .75, cd: 2.1, c: 0xc8c6b4},
  {id: 'gob', hp: 15, dmg: 7, spd: 4.3, r: .36, val: .8, ai: 'melee', kind: 'slash', rng: 1.4, wind: .42, cd: .9, c: 0x6f8f3a},
  {id: 'draugr', hp: 85, dmg: 20, spd: 1.8, r: .65, val: 3, ai: 'slam', kind: 'slam', rng: 2.6, wind: 1.05, cd: 1.8, c: 0x5f8a93},
  {id: 'cult', hp: 30, dmg: 13, spd: 2.2, r: .42, val: 2.2, ai: 'cast', kind: 'staff', rng: 9, wind: 1.1, cd: 2.6, c: 0x8a3aa8},
  {id: 'mush', hp: 28, dmg: 22, spd: 3.6, r: .46, val: 1.6, ai: 'boom', kind: 'mush', rng: 1.7, wind: .8, cd: 1, c: 0xb84aa0},
  {id: 'wolf', hp: 34, dmg: 13, spd: 4.2, r: .5, val: 1.8, ai: 'dash', kind: 'quad', rng: 5.5, wind: .75, cd: 2, c: 0x9fd4ea},
  {id: 'whelp', hp: 36, dmg: 11, spd: 3, r: .5, val: 2.2, ai: 'fan', kind: 'dragon', rng: 6.5, wind: .7, cd: 2.3, fly: 1, c: 0xff7a2a},
  {id: 'spid', hp: 12, dmg: 6, spd: 4.6, r: .4, val: .6, ai: 'melee', kind: 'spider', rng: 1.3, wind: .4, cd: .8, c: 0x8affc0},
  // Bosse
  {id: 'king', boss: 1, name: 'Hrodvar, der Knochenkönig', hp: 850, dmg: 17, spd: 2.2, r: 1.05, kind: 'heavy', c: 0x5affc0, sc: 1.15},
  {id: 'frost', boss: 1, name: 'Thrymgar Frostbart', hp: 1250, dmg: 19, spd: 1.9, r: 1.25, kind: 'slam', c: 0x8fe4ff, sc: 1.2},
  {id: 'weaver', boss: 1, name: 'Szira, die Nachtweberin', hp: 1250, dmg: 17, spd: 2.8, r: 1.3, kind: 'spider', c: 0x9a5aff, sc: 1},
  {id: 'wyrm', boss: 1, name: 'Aschflügel Vharok', hp: 1500, dmg: 23, spd: 2.1, r: 1.45, kind: 'dragon', c: 0xff5a1c, sc: 1},
  {id: 'golem', boss: 1, name: 'Ymrak, Herz des Turms', hp: 1650, dmg: 20, spd: 1.7, r: 1.4, kind: 'golem', c: 0xb79bff, sc: 1.1},
  // m = geliehene Figur
  {id: 'dart', m: 'bowman', hp: 26, dmg: 9, spd: 2.8, r: .4, val: 1.7, ai: 'venom', kind: 'aim', rng: 7.5, wind: .9, cd: 2.8, c: 0x8aff4a, sc: 1.08},
  {id: 'brute', m: 'draugr', hp: 100, dmg: 22, spd: 2.1, r: .75, val: 3.4, ai: 'leap', kind: 'slam', rng: 6.5, wind: 1.25, cd: 3.4, c: 0xff6a3a, sc: 1.18},
  // Bewohner der neuen Türme. fx: Farbe, split: teilt sich, block: Schild vorn, hr: Sprungradius
  {id: 'crab', hp: 24, dmg: 9, spd: 3, r: 0.5, val: 1, ai: 'melee', kind: 'spider', rng: 1.5, wind: 0.55, cd: 1, c: 0xff6a4a, fx: 9},
  {id: 'jelly', hp: 26, dmg: 10, spd: 2, r: 0.45, val: 1.6, ai: 'ring', kind: 'float', rng: 3.4, wind: 0.9, cd: 2.6, c: 0xb08aff, fx: 9},
  {id: 'fishman', hp: 24, dmg: 10, spd: 2.7, r: 0.42, val: 1.5, ai: 'shoot', kind: 'heavy', rng: 7.5, wind: 0.75, cd: 2.2, c: 0x3fa8a0},
  {id: 'urchin', hp: 34, dmg: 18, spd: 2.6, r: 0.5, val: 1.8, ai: 'boom', kind: 'blob', rng: 1.8, wind: 0.85, cd: 1, c: 0x7a4ac8, fx: 9},
  {id: 'gummy', hp: 22, dmg: 8, spd: 3.3, r: 0.42, val: 1.2, ai: 'melee', kind: 'mush', rng: 1.4, wind: 0.5, cd: 1, c: 0xff4a6a, fx: 8, split: 1},
  {id: 'ginger1', hp: 30, dmg: 10, spd: 2.8, r: 0.44, val: 1.3, ai: 'melee', kind: 'slash', rng: 1.7, wind: 0.6, cd: 1, c: 0xc87a3a, fx: 8},
  {id: 'cane', hp: 28, dmg: 12, spd: 2.3, r: 0.42, val: 2, ai: 'fan', kind: 'staff', rng: 7, wind: 0.8, cd: 2.5, c: 0xff7ae0, fx: 8},
  {id: 'macaron', hp: 32, dmg: 13, spd: 3.6, r: 0.5, val: 1.8, ai: 'dash', kind: 'blob', rng: 5.2, wind: 0.75, cd: 2, c: 0xb48af0, fx: 8},
  {id: 'harpy', hp: 26, dmg: 11, spd: 3.8, r: 0.45, val: 1.6, ai: 'dash', kind: 'dragon', rng: 5.5, wind: 0.75, cd: 2, c: 0x5a8ad8, fly: 1, fx: 15},
  {id: 'cherub', hp: 22, dmg: 9, spd: 2.5, r: 0.38, val: 1.8, ai: 'heal', kind: 'aim', rng: 7.5, wind: 0.8, cd: 2.6, c: 0xffd86a, fly: 1, fx: 15},
  {id: 'ramling', hp: 32, dmg: 12, spd: 3.6, r: 0.46, val: 1.6, ai: 'dash', kind: 'quad', rng: 5, wind: 0.75, cd: 2.2, c: 0xf4f6ff, fx: 15},
  {id: 'cloudy', hp: 30, dmg: 13, spd: 2.2, r: 0.5, val: 2, ai: 'cast', kind: 'float', rng: 8, wind: 1.05, cd: 2.6, c: 0x8a9ac0, fly: 1, fx: 5},
  {id: 'bot', hp: 30, dmg: 9, spd: 2.6, r: 0.44, val: 1.1, ai: 'melee', kind: 'slash', rng: 1.7, wind: 0.6, cd: 1, c: 0xc08a4a, fx: 13},
  {id: 'drone', hp: 22, dmg: 9, spd: 2.8, r: 0.42, val: 1.6, ai: 'shoot', kind: 'float', rng: 8, wind: 0.75, cd: 2, c: 0xe0b060, fly: 1, fx: 13},
  {id: 'springer', hp: 28, dmg: 12, spd: 3, r: 0.42, val: 1.7, ai: 'leap', kind: 'mush', rng: 5.5, wind: 0.95, cd: 2.4, c: 0xd8483a, fx: 13, hr: 1.7},
  {id: 'coil', hp: 44, dmg: 12, spd: 0.9, r: 0.5, val: 2.2, ai: 'ring', kind: 'blob', rng: 5, wind: 1.1, cd: 2.8, c: 0x5af0ff, fx: 13},
  {id: 'beaver', hp: 26, dmg: 9, spd: 3.2, r: 0.44, val: 1, ai: 'melee', kind: 'slash', rng: 1.5, wind: 0.5, cd: 0.9, c: 0x9a5a2c, fx: 10},
  {id: 'lumber', hp: 80, dmg: 19, spd: 1.9, r: 0.62, val: 3, ai: 'slam', kind: 'slam', rng: 2.6, wind: 1.05, cd: 1.8, c: 0xc83a34, fx: 10},
  {id: 'woodling', hp: 20, dmg: 8, spd: 3.4, r: 0.4, val: 0.9, ai: 'melee', kind: 'mush', rng: 1.4, wind: 0.5, cd: 0.9, c: 0x8a5e34, fx: 10},
  {id: 'wasp', hp: 22, dmg: 10, spd: 3.8, r: 0.4, val: 1.6, ai: 'venom', kind: 'dragon', rng: 7, wind: 0.9, cd: 2.8, c: 0xffc22a, fly: 1, fx: 10},
  {id: 'sock', hp: 22, dmg: 9, spd: 3.2, r: 0.42, val: 1, ai: 'melee', kind: 'snake', rng: 1.6, wind: 0.55, cd: 1, c: 0x3f8ad0, fx: 14},
  {id: 'button', hp: 38, dmg: 10, spd: 2.5, r: 0.46, val: 1.7, ai: 'dash', kind: 'mush', rng: 4.6, wind: 0.8, cd: 2.2, c: 0x3fb0a0, fx: 14, block: 1},
  {id: 'plush', hp: 70, dmg: 17, spd: 2.1, r: 0.55, val: 2.6, ai: 'slam', kind: 'slam', rng: 2.4, wind: 1, cd: 1.8, c: 0xf0a8c0, fx: 14},
  {id: 'needle', hp: 24, dmg: 11, spd: 2.6, r: 0.4, val: 1.6, ai: 'shoot', kind: 'aim', rng: 8.5, wind: 0.8, cd: 2.2, c: 0xdfe8f4, fx: 0},
  {id: 'monkey', hp: 24, dmg: 10, spd: 3.4, r: 0.42, val: 1.5, ai: 'lob', kind: 'slash', rng: 7, wind: 0.9, cd: 2.2, c: 0x7a4a2a, fx: 10},
  {id: 'snake', hp: 26, dmg: 10, spd: 2.8, r: 0.42, val: 1.7, ai: 'venom', kind: 'snake', rng: 6.5, wind: 0.9, cd: 2.8, c: 0x6ab04a, fx: 10},
  {id: 'rhino', hp: 85, dmg: 20, spd: 2.6, r: 0.7, val: 3, ai: 'dash', kind: 'quad', rng: 6, wind: 1, cd: 2.4, c: 0x8a8f9c, fx: 10},
  {id: 'vulture', hp: 26, dmg: 11, spd: 3.8, r: 0.45, val: 1.6, ai: 'dash', kind: 'dragon', rng: 5.8, wind: 0.75, cd: 2, c: 0x5a4650, fly: 1, fx: 10},
  {id: 'rat', hp: 11, dmg: 6, spd: 4.7, r: 0.36, val: 0.6, ai: 'melee', kind: 'quad', rng: 1.3, wind: 0.4, cd: 0.8, c: 0x6a6470},
  {id: 'guard', hp: 55, dmg: 13, spd: 2.1, r: 0.5, val: 2.2, ai: 'melee', kind: 'heavy', rng: 2.4, wind: 0.75, cd: 1.2, c: 0x9aa4b4, block: 1},
  {id: 'thief', hp: 24, dmg: 11, spd: 3.9, r: 0.4, val: 1.6, ai: 'leap', kind: 'slash', rng: 5.5, wind: 0.85, cd: 2.2, c: 0x3a3a48, hr: 1.5},
  {id: 'bomber', hp: 34, dmg: 15, spd: 2.2, r: 0.46, val: 2, ai: 'lob', kind: 'slash', rng: 7.5, wind: 1.05, cd: 2.6, c: 0xffc83a, fx: 4},
  {id: 'mummy', hp: 42, dmg: 11, spd: 2.2, r: 0.46, val: 1.4, ai: 'melee', kind: 'slash', rng: 1.8, wind: 0.65, cd: 1, c: 0xe4d8b8, fx: 11},
  {id: 'scarab', hp: 14, dmg: 7, spd: 4.3, r: 0.4, val: 0.7, ai: 'melee', kind: 'spider', rng: 1.3, wind: 0.42, cd: 0.8, c: 0x2a7a9a, fx: 11},
  {id: 'jackal', hp: 36, dmg: 14, spd: 3.1, r: 0.46, val: 1.9, ai: 'dash', kind: 'heavy', rng: 5.2, wind: 0.75, cd: 2.1, c: 0xffc84a, fx: 11},
  {id: 'priest', hp: 28, dmg: 10, spd: 2.3, r: 0.42, val: 2.2, ai: 'heal', kind: 'staff', rng: 7.5, wind: 0.9, cd: 2.8, c: 0x4af0e0, fx: 11},
  {id: 'shade', hp: 30, dmg: 12, spd: 3, r: 0.45, val: 1.6, ai: 'blink', kind: 'float', rng: 7, wind: 0.7, cd: 2.4, c: 0x6a3ac0, fx: 12},
  {id: 'eye', hp: 28, dmg: 11, spd: 2.4, r: 0.46, val: 2, ai: 'fan', kind: 'float', rng: 7.5, wind: 0.8, cd: 2.4, c: 0x5af0ff, fly: 1, fx: 12},
  {id: 'voidling', hp: 22, dmg: 9, spd: 3.6, r: 0.42, val: 1.2, ai: 'melee', kind: 'mush', rng: 1.4, wind: 0.48, cd: 0.9, c: 0x5a2a9a, fx: 12, split: 1},
  {id: 'shardling', hp: 40, dmg: 12, spd: 1.8, r: 0.5, val: 2.2, ai: 'ring', kind: 'blob', rng: 4.6, wind: 1, cd: 2.6, c: 0xff5ad8, fx: 12},
  // Bosse der neuen Türme
  {id: 'ooze', boss: 1, name: 'Glibbermutter Quabba', hp: 900, dmg: 16, spd: 2.1, r: 1.35, kind: 'blob', c: 0x6fd84a, sc: 1},
  {id: 'widow', boss: 1, name: 'Elvira, die Laternenwitwe', hp: 1150, dmg: 20, spd: 2.3, r: 1, kind: 'staff', c: 0x7ff0ff, sc: 1.25},
  {id: 'yeti', boss: 1, name: 'Hrimgar Zottelfaust', hp: 950, dmg: 18, spd: 2.3, r: 1.25, kind: 'slam', c: 0x9ad8ff, sc: 1.05},
  {id: 'chimera', boss: 1, name: 'Khymara Dreimaul', hp: 1300, dmg: 18, spd: 2.7, r: 1.35, kind: 'quad', c: 0xffa03a, sc: 1},
  {id: 'bull', boss: 1, name: 'Asterok Glutaxt', hp: 1300, dmg: 20, spd: 2.4, r: 1.25, kind: 'heavy', c: 0xff7a1c, sc: 1.1},
  {id: 'puffer', boss: 1, name: 'Bolwin Stachelbauch', hp: 1000, dmg: 14, spd: 2.2, r: 1.4, kind: 'blob', c: 0xffc23a, sc: 1},
  {id: 'manta', boss: 1, name: 'Serenja Tiefenschwinge', hp: 1300, dmg: 18, spd: 2.6, r: 1.4, kind: 'dragon', c: 0x5af0ff, sc: 1, fly: 1},
  {id: 'kraken', boss: 1, name: 'Ulthorak, Herr der Arme', hp: 1700, dmg: 20, spd: 1.6, r: 1.6, kind: 'float', c: 0xc83a6a, sc: 1.05},
  {id: 'cupcake', boss: 1, name: 'Mampfred Sahnehaube', hp: 1000, dmg: 17, spd: 2.1, r: 1.35, kind: 'mush', c: 0xff8ac4, sc: 0.95},
  {id: 'ginger', boss: 1, name: 'Krümelix der Bäckerknecht', hp: 1300, dmg: 20, spd: 2.2, r: 1.2, kind: 'heavy', c: 0xc87a3a, sc: 1.12},
  {id: 'queen', boss: 1, name: 'Königin Karamella', hp: 1650, dmg: 19, spd: 2, r: 1.25, kind: 'staff', c: 0xff5aa8, sc: 1.05},
  {id: 'ram', boss: 1, name: 'Donnerbock Astor', hp: 1050, dmg: 17, spd: 2.6, r: 1.3, kind: 'quad', c: 0x7ae8ff, sc: 0.95},
  {id: 'phoenix', boss: 1, name: 'Ignara Morgenglut', hp: 1300, dmg: 22, spd: 2.6, r: 1.35, kind: 'dragon', c: 0xff6a1c, sc: 0.8, fly: 1},
  {id: 'griffin', boss: 1, name: 'Aurelion Sturmkralle', hp: 1700, dmg: 24, spd: 2.6, r: 1.45, kind: 'quad', c: 0xffd86a, sc: 1.05},
  {id: 'stamper', boss: 1, name: 'Kesselfritz', hp: 1100, dmg: 18, spd: 1.8, r: 1.35, kind: 'golem', c: 0xff8a2a, sc: 1},
  {id: 'spiderbot', boss: 1, name: 'Arachnex 8', hp: 1300, dmg: 18, spd: 2.7, r: 1.4, kind: 'spider', c: 0x5af0ff, sc: 0.95},
  {id: 'clock', boss: 1, name: 'Chronos Zwölfschlag', hp: 1750, dmg: 20, spd: 1.7, r: 1.45, kind: 'golem', c: 0xf0c050, sc: 1},
  {id: 'boar', boss: 1, name: 'Borstenreiter Grom', hp: 1100, dmg: 18, spd: 2.7, r: 1.3, kind: 'quad', c: 0xff8a3a, sc: 1},
  {id: 'saw', boss: 1, name: 'Sägemeister Holger Zahn', hp: 1350, dmg: 22, spd: 2.3, r: 1.2, kind: 'heavy', c: 0xffa82a, sc: 1.05},
  {id: 'treant', boss: 1, name: 'Uralt Wurzelbart', hp: 1800, dmg: 20, spd: 1.6, r: 1.5, kind: 'slam', c: 0x5fa03a, sc: 1.05},
  {id: 'sockbeast', boss: 1, name: 'Das Sockenmonster', hp: 1100, dmg: 14, spd: 2.6, r: 1.25, kind: 'snake', c: 0xe8574a, sc: 0.85},
  {id: 'pin', boss: 1, name: 'Stichfried Nadelkissen', hp: 1300, dmg: 18, spd: 2.4, r: 1.35, kind: 'spider', c: 0xc83256, sc: 0.9},
  {id: 'bear', boss: 1, name: 'Brummgar der Vergessene', hp: 1750, dmg: 20, spd: 2.2, r: 1.4, kind: 'slam', c: 0xb07a48, sc: 1.05},
  {id: 'croc', boss: 1, name: 'Schnapphelm Sumpfkiefer', hp: 1150, dmg: 18, spd: 2.4, r: 1.35, kind: 'quad', c: 0x5a8a3a, sc: 1.05},
  {id: 'ape', boss: 1, name: 'Silberrücken Kongar', hp: 1400, dmg: 19, spd: 2.4, r: 1.35, kind: 'slam', c: 0x8a6a5a, sc: 1.05},
  {id: 'cerberus', boss: 1, name: 'Kerbaros Höllenrachen', hp: 1800, dmg: 20, spd: 2.6, r: 1.5, kind: 'quad', c: 0xff6a1c, sc: 1},
  {id: 'ratking', boss: 1, name: 'Rattenkönig Nagobert', hp: 1100, dmg: 17, spd: 2.4, r: 1.2, kind: 'heavy', c: 0xffc83a, sc: 1.05},
  {id: 'gargoyle', boss: 1, name: 'Granit, Wächter der Dächer', hp: 1400, dmg: 23, spd: 2.4, r: 1.25, kind: 'slam', c: 0xffd23a, sc: 1.08},
  {id: 'mayor', boss: 1, name: 'Bürgermeister Nimmersatt', hp: 1800, dmg: 20, spd: 2.1, r: 1.3, kind: 'heavy', c: 0x8aff4a, sc: 1.1},
  {id: 'scorpion', boss: 1, name: 'Skarra Giftstachel', hp: 1200, dmg: 21, spd: 2.8, r: 1.35, kind: 'spider', c: 0x8aff4a, sc: 0.95},
  {id: 'cobra', boss: 1, name: 'Zahira Goldhaube', hp: 1400, dmg: 21, spd: 2.6, r: 1.25, kind: 'snake', c: 0x4af0e0, sc: 0.9},
  {id: 'pharao', boss: 1, name: 'Pharao Amunkhet', hp: 1850, dmg: 20, spd: 1.9, r: 1.25, kind: 'staff', c: 0xffc84a, sc: 1.15},
  {id: 'mirror', boss: 1, name: 'Der Spiegelritter', hp: 1300, dmg: 15, spd: 2.8, r: 1.15, kind: 'heavy', c: 0x5af0ff, sc: 1.15},
  {id: 'devourer', boss: 1, name: 'Nihilon, der Verschlinger', hp: 1500, dmg: 25, spd: 2.6, r: 1.35, kind: 'snake', c: 0xff5ad8, sc: 0.85},
  {id: 'heart', boss: 1, name: 'Das Runenherz', hp: 2100, dmg: 21, spd: 1.4, r: 1.6, kind: 'float', c: 0xff3a9a, sc: 1},
  // Überraschungsgäste
  {id: 'goldi', hp: 90, dmg: 0, spd: 5.6, r: .5, val: 0, ai: 'flee', kind: 'slash', rng: 0, wind: 1, cd: 1, c: 0xffd23a, sc: 1.25},
  {id: 'mimic', hp: 190, dmg: 17, spd: 3.2, r: .7, val: 0, ai: 'leap', kind: 'mush', rng: 6, wind: .95, cd: 1.7, c: 0xe0a83a, hr: 2.4},
];
export const F = Object.fromEntries(FOES.map((f, i) => [f.id, i]));

import {BIOMES} from './themes.js';
export {BIOMES};
