# Grafik-Standard von Rune Tower

Verbindlich für jede Figur. Maßstab ist seit 6.2 **Thump** (`tools/sculpt/form/thump.py`).

## Ton-Stufe (seit 6.2)
- Figuren werden als Abstandsfelder geformt (`form.py`: verschmelzen, einschneiden, Rillen, Platten mit Dicke), nicht aus Grundkörpern gesteckt. Ablauf: `alles.sh <modell> <id>`, danach `bilder.sh <id>` (Action-Bild und Porträt).
- Große Figuren mit Flügeln rechnet `Ton.bloecke` in Würfeln, nur dort, wo Formen sind (von selbst ab 20 Mio. Gitterpunkten). Federn: `tube` flach mit Kielrille, an der Flügelkante ein Saum kurzer Federn, damit der Arm nie nackt wirkt. Maschinen: `zyl` und `zahnrad`. Fell, Moos, Risse und Knöpfe setzt `Ton.auf(punkt)` genau auf die Oberfläche; nie von Hand schätzen, sonst schweben oder versinken sie.
- Normale Gegner: `mob.py` ist der Baukasten (Arm-/Waffenachsen, Strähnen, Augen mit Lidern, Röhrenknochen, Klingen). Sie werden mit 768er-Textur und 12000 Dreiecken gebacken (`backen.py <modell> <id> 768 12000`), Bosse mit 1024 und 24000.
- Große ruhige Flächen, Farbe in Verläufen. Struktur nur dort, wo das Material sie braucht. Keine Knet-Oberfläche.
- Gesicht: Brauenwulst, Lider mit Dicke, Tränensack, Nase mit Flügeln, offener Mund mit Zähnen. Hände haben einzelne Finger und einen abgesetzten Daumen.
- Metall sind Platten mit abgeschrägten Kanten, Gold nur als Zierreif.
- Nur eigene Entwürfe. Vorbilder geben die Klasse vor, nie die Figur.
- Abwicklung mit xatlas (`pip install xatlas`), Gesicht bekommt 1,55-fache Schärfe. Figuren haben ein eigenes Umgebungslicht (`studio()` in geo.js), die Welt nicht.
- Budget: rund 19.000 Dreiecke und 1024er Texturen für Helden.

1. **Form zuerst.** Eigene Silhouette, die man als schwarzen Schatten erkennt. Nichts darf wie gestapelte Kugeln oder Klötze aussehen. Schwache Form wird neu entworfen, nicht mit Texturen überdeckt.
2. **Proportionen.** Heroisch-stilisiert: großer Kopf, breite Schultern, kräftige Hände und Füße. Schuhe sind Stiefel mit Schaft, Kappe und Sohle, keine Pfoten.
3. **Verschmolzene Körper.** Haut, Fell und Bart sind je eine durchgehende Oberfläche mit weichen Gelenken.
4. **Materialien.** Haut, Schuppen, Fell, Leder, Holz, Stoff, Metall, Knochen, Auge, Leuchten: jedes mit eigener Zeichnung, eigenem Relief und eigenem Glanz.
5. **Augen.** Iris mit Verlauf und dunklem Rand, klare Pupille, Glanzpunkt, Lid mit Ausdruck.
6. **Licht.** Warmes Hauptlicht, violettes Gegenlicht, dunkle Fugen warm-rot statt grau.
7. **Farben.** Dunkles Violett, tiefes Blau, warmes Orange, magisches Türkis, dunkles Grün, rote Akzente.
8. **Kleine Eigenheiten.** Jede Figur hat mindestens drei Dinge, die nur sie hat (Schutzbrille, Goldzahn, Bartringe).

Budget: höchstens 25.000 Punkte und drei Texturen mit 1024 Pixeln je Figur, geladen erst, wenn sie zu sehen ist.

Ablauf: Entwurf in `src/heroes.js` oder `src/models.js`, dann `tools/sculpt` (Blender) verschmilzt, vergibt Materialien und backt; `pack.py` legt die Dateien in `src/fig/` ab. Fehlt eine Datei, zeigt das Spiel den Entwurf.
Nach jeder Formänderung muss die Figur neu gebacken werden, sonst passen Netz und Skelett nicht zusammen (`fig_test.mjs` prüft das).

## Normale Gegner
- Kleidung ist glatt: Muskelpakete nur bei nackter Haut oder Bossen (`sm` in `human()`).
- Gold nur, wo es zur Figur gehört (`trim`). Sonst Leder und Eisen. Keine zwei Figuren tragen dieselben Beschläge.
- Augen müssen aus der Spielkamera lesbar sein: Helm- und Hutkante liegt über der Braue.
- Jede Gegnerart hat ein eigenes Modell, nie nur eine umgefärbte Kopie.
- Gebacken mit 512er Texturen und rund 4000 Flächen, Helden und Bosse mit 1024 und rund 11000.

## Klang
- Jeder Turm hat ein Rauschbett und zwei seltene Einzelklänge (`AMB` in `audio.js`), Regen und Sturm liegen darüber. Immer deutlich leiser als Treffer.

## Körpersprache
- `src/pose.js` gibt jeder Kreatur Tempo, Haltung und Eigenheiten. Neue Figur = neue Zeile dort, nie der Standardgang.
- Prüffrage: Erkennt man die Kreatur schon am Gang, wenn man nur den Schatten sieht?

## Effekte
- Die Farbe bestimmt die Form (`elem` in src/fx.js): warmes Orange = Flamme, helles Eisblau = Splitter, Gelbgrün = Giftblase, alles andere Lichtpunkt. Neue Effekte nutzen diese Farben, geprüft in fx_test.mjs.

## Leben
- Kleintiere je Turm in src/life.js (`LIFE`): Zierde, klein, flüchtend, nie im Weg, unter 20000 Dreiecke je Raum. Geprüft in life_test.js.
- Wind: `b.sw=[Höhe, Stärke]` vor `b.add`, Stärken in `SWAY` (src/world.js).

## Bossräume
- src/lair.js: jeder Boss hat ein Bühnenbild (`LAIR`) hinter dem hinteren Rand, höchstens 32000 Dreiecke, nie im Laufweg. Geprüft in lair_test.mjs.

**Regel seit 5.6:** Kein Grundraum darf im selben Turm zweimal vorkommen, und kein Raum trägt mehr als vier Bosse. `lair_test.mjs` prüft das.

## Tageszeit
- `mood()` in src/world.js: Ebene 1-5 Tag, 6-10 Dämmerung, 11-15 Nacht. Warme Böden dämmern violett statt orange, damit rote Warnflächen lesbar bleiben.

## Oberfläche (seit 8.0)
- Knöpfe sind glatt gezeichnet (CSS `.bt`), nie modelliert oder rissig: dunkler Umriss `--o`, zwei Farbstufen, Glanz oben, dicke Unterkante. Arten: blau = weiter, `.p` gold = Hauptaktion und Belohnung, `.g` grün = bestätigen, `.r` rot = Gefahr, grau = gesperrt. Gedrückt sinkt der Knopf ein.
- Schrift: Lilita One für Knöpfe, Titel, Zahlen (mit Umriss `--ol`), Alegreya Sans für Fließtext, das Logo ist ein Bild (Klasse `.lg`).
- Flächen: Blauviolett (#4a4f94 bis #34376f), Umriss #140f20, Felder #191a3a. Kein Braun-Schwarz. Türkis = Splitter und Magie.
- Symbole: modelliert in `tools/ui/ui3d.py` (Blender), mit Umriss gepackt von `atlas.py` nach `src/art/ico.webp`. Reihenfolge in `src/icons.js` und `atlas.py` muss gleich sein.
- Runen, Attacken, Ultimates, Rollen und Räume: modelliert in `tools/ui/runen.py` (83 Stück), gepackt von `runenbogen.py` nach `src/art/sym.webp`. Namen und Reihenfolge stehen nur in `SYM` in `src/icons.js`. Neues Symbol: Funktion in `runen.py`, Name hinten an `SYM`, rendern, packen. Aufruf im Spiel: `sym('r_hp')`. Strichzeichnungen nur noch für reine Bedienzeichen (Pfeile, Ton, Vollbild).
- Variablen in `.bt` heißen `--ba --bb --lp`, weil `--l --r --t --b` die Ränder des Bildschirms sind.

Nach jedem Lauf zeigt `xpUp()` (src/ui.js) die Erfahrung Stufe für Stufe und danach Karten mit dem Freigeschalteten; Ende und Sieg nutzen dieselbe Funktion. Einstellungen stehen in `SETS`, ein einfacher Text darin ist eine Gruppenüberschrift.

## Materialien der Figuren (src/stoffe.js)

Porträtlicht (in `LICHT`): eine neutrale Aufhellung aus Blickrichtung, nur auf Figuren und vor allem im Schatten. Sie hält Gesichter abends und nachts lesbar.
- Kein Shader für alles: dreizehn Stoffe (glatt, haut, leder, holz, eisen, gold, stoff, haar, horn, schuppen, glut, auge, stein) mit eigener Zeile in `STOFFE`. Jede Ecke einer Figur trägt ihre Klasse im vierten Byte der Normalen. Die Werte werden im Eckshader nachgeschlagen und laufen weich ineinander.
- Bausteine: `weich` (Licht läuft um Rundungen, Hautschimmer), `flaum` (Saum von Fell und Stoff), `spitz` (Spitzlicht, bei Haar als Band), `puls` (Runen atmen), `farbe` (Sättigung und Streuung). Neue Wirkung = neuer Baustein, nicht Sonderfälle im Hauptteil.
- Feinabstimmung je Figur in `FIGUR`: farbe, rau, metall, relief, glanz, rand, leuchten, streu. Fehlende Werte kommen aus `BASIS`.
- Farbe, Rauheit, Metall und Leuchten kommen weiter aus den gebackenen Texturen `_c`, `_n`, `_o`. Keine zusätzlichen Texturen je Stoff, keine zusätzlichen Zeichenaufrufe.
- Neue oder neu gebackene Figur: nach `pack.py` immer `tools/sculpt/klassen.py <id>` laufen lassen. Figuren ohne Klassen gelten als `glatt`.
- Kein Comic-Umriss, kein harter Stufenschatten.

## Farbprofile (seit 9.0)
- `GRAD` in src/themes.js: je Turm Sättigung, Kontrast, Randabdunklung, Weißabgleich und Schattenfarbe. post.js rechnet damit im letzten Durchgang, ohne zusätzlichen Pass.
- Regel: Hat der Boden eine kräftige Farbe, geht der Weißabgleich leicht in die Gegenrichtung und die Sättigung runter. Prüffrage: Hebt sich jeder Gegner des Turms vom Boden ab?

## Inventar (seit 9.0)
- src/gear.js: 24 Teile, je Platz 3 Common, 2 Rare, 2 Epic, 1 Legendary. `st` ändert Werte, `pk` ist die Startrune. Ein Teil darf für sich höchstens 16 % Stärke bringen (gear_test.mjs).
- Gezogen wird nur aus Truhen (`DROP`), nie Teile, die nichts mehr nützen. Im Tagesturm wirkt es nicht.
- Symbole `g_<id>` in tools/ui/runen.py. Rahmenfarbe = Seltenheit (`RAR`).

## Magie-Effekte (seit 9.1)
- Bodenzeichen `m: 9` Portalstrudel, `m: 10` Boss-Aura (fx.js, `FX.decal`). Auren nie rein additiv: Auf hellen Böden wären sie unsichtbar. Warnflächen liegen immer darüber.
- `FX.dome` zeichnet Schutzblasen, höchstens 4 in einem Aufruf. Blau = Schild, Gold = Support. `ward` voll, Bulwarks bereiter Block schwächer.
- Treffer-Blitz bei Bossen höchstens alle 0,34 s (`blitz` in game.js).

## Lobby und Angriffssymbole (seit 9.2)
- Lobby-Karte `.sl`: Action-Figur `fig/<held>_a.webp`, `.me` ist die eigene Karte mit den Pfeilen. Je Spieler genau ein `<b>` (coop_test zählt sie).
- Angriffssymbol `a_<held>` im Bogen `sym.webp`: 10 Spalten, 13 Zeilen. Neue Zeile = Zahl in runenbogen.py und `.sy` in style.css anpassen.

## Bildschirme aus einem Guss (9.3)
- Kopfzeile: Zurück, Titel, rechts Splitter/Reiter/Name. Ein Untertitel steht im Hochformat unter dem Titel, im Querformat rechts.
- Helden groß: immer `aktion(i)` aus `src/ui.js` (Action-Figur, ohne Netz das Porträt), ohne weiche Kante. Brustbilder nur in kleinen Kacheln.
- Karten mit Held oder Seltenheit setzen `--c`, der Verlauf kommt aus der Regel für `.of.pnl,.ce.pnl`.
- Liegt ein Bildschirm über dem Lauf, geht `#hud` auf 30 %.

## Heldenjubel (9.4)
- `jubel(held, titel, text, kacheln, skin)` in `src/ui2.js` zeigt einen Helden auf dem ganzen Bildschirm: Stufenaufstieg (Laufende, Shop) und neuer Held. Farbe kommt aus `h.col`.
- `aktion.py` rahmt die ganze Figur ein. Kein Action-Bild darf den Rand berühren.

## Leistung, gemessen (9.4)
Alle 15 Türme, Ebene 14 (7 bis 17 Gegner) und 15 (Boss), ein ganzes Bild mit Schatten und Nachbearbeitung:

| Qualität | Kampf: Aufrufe (Mittel / max) | Kampf: Dreiecke (Mittel / max) | Boss: Aufrufe (max) | Boss: Dreiecke (max) |
|---|---|---|---|---|
| Normal | 72 / 87 | 511k / 824k | 50 | 386k |
| Shader | 80 / 98 | 460k / 730k | 72 | 338k |
| Ultra | 92 / 124 | 504k / 737k | 67 | 331k |

- Grenze für neue Inhalte: höchstens 150 Zeichenaufrufe und 900k Dreiecke pro Bild.
- Texturspeicher: höchstens 14 Figuren mit je drei Karten bleiben geladen (`MAX` in `src/sculpt.js`). Bei 768er-Karten sind das rund 140 MB. Nach sechs Türmen am Stück gemessen: die großen Karten wachsen nicht mit, nur winzige Knochentabellen (8×8 Pixel).
- Nicht gemessen: Bildrate auf einem echten iPhone. Hier läuft nur Software-Grafik, deren Bildzeiten nichts über das Handy sagen.

### Sparsame Fassung (9.8)
- Jede Figur trägt in ihrer `.bin` eine zweite Dreiecksliste über dieselben Punkte (rund 22 %). Sie gilt für alle Schatten und ab sechs Körperhöhen Kamera-Abstand, also im Kampf. Menü und Boss-Auftritt zeigen die volle Fassung. Code: `sparsam()` in `src/sculpt.js`.
- Qualität „Shader“ nachher, alle Figuren geladen: Kampf 224k im Mittel, 411k höchstens (vorher 460k / 730k). Boss höchstens 303k (vorher 338k).
- Neue Figur: nach `pack.py` und `klassen.py` auch `tools/sculpt/fern.mjs <id>` laufen lassen. `fig_test.mjs` schlägt sonst an.

## Jeder Turm hat drei eigene Bosse (9.5)
- 45 Bosse, keiner doppelt. Wer einen Turm baut, baut auch seine Bosse; `fig_test.mjs` prüft das.
- Neu: `mammoth` Avalanche, `plant` Snapvine, `tortoise` Cinderback, `djinn` Tempest, `owl` Noctis. Modelle in `tools/sculpt/form/` unter dem Namen des Bosses.
- Eigene Gelenke in `animate()`: Rüssel `tr`, `tr2`, `tr3` (Vierbeiner), Wirbelsturm `wirb`, `wirb2` (dreht statt Beinen), Kiefer `jaw` bei Schwebern (Fangpflanze klappt auf und schnappt zu).
- Ansehen: `node tools/bosse.js <von> <bis> [Ebenen]` fotografiert Bosse im echten Kampf.
- Nach jedem neuen Boss `node tools/duell.js`: eingesteckter Schaden soll im Rahmen der anderen Bosse derselben Ebene liegen (9.6: Ebene 5 zwischen 155 und 320 %, Ebene 10 zwischen 140 und 500 %).

## Kampfanzeige (9.6)
- Höchstens sieben Runensymbole, danach die sechs seltensten und `+N`. Geprüft auf 320×568, 568×320, 390×844 und 844×390, jeweils mit zwei Mitspielern.

## Räume (9.9)
- 16 Überraschungen in `src/surprise.js`, pro Lauf 12 davon, jede höchstens einmal. Wirkung in `surTick()` (`src/game.js`), Zeichen für neue Räume in `WSYM` (`src/ui.js`).
- Was Gegnern schadet oder sie einfriert, rechnet nur der Gastgeber. Effekte zeigt jeder selbst. Kein Raum bringt mehr Splitter.

## Startbildschirm (10.0)
- Die runden Knöpfe Aufgaben und Tagesturm sitzen neben dem Namen, nicht neben dem Oberkörper: Dort ragen Hände und Waffen hin.
- Prüfen mit 390×844, 375×667, 360×740 und 320×568. Unter 340 px Breite werden Kopfzeile und Kämpfen-Knopf kleiner.

## Start (10.1)
- Start-Knopf: glatte Fläche über dunklem Sockel, sinkt beim Drücken 8 px ein (`.zu` hält ihn unten), Töne `druck` und `start`.
- `size()` misst nach Start und Drehen mehrmals nach, weil iPhones die neue Größe verspätet melden. Gleiche Größe ändert nichts.

## Startbild (10.2)
- Vier Stapel in `src/fig/<start|platz>/<a|b>_<hoch|quer>/`: a = Abend (7 bis 18 Uhr), b = Nacht. Je Ebene eine WebP, Lage in Prozent in `lage.json` (kommt beim Bauen in `index.html`).
- Lebendes Licht (11.4): `pc.py start_a 1170 2532 96 feuer` rechnet Embers Flamme als Streifen mit 16 Bildern (`feuer.webp`, Lage im sechsten Feld von lage.json). `tools/welt/glut.py src/fig` schneidet Fenster und Laternen als Leuchtmasken aus (`glut_*.webp`), style.css `.e-glut` lässt sie flackern. Nach jedem neuen Rendern beide Schritte wiederholen.
- Gerechnet mit `tools/welt/ebenen.py` (Szenen in `orte.py`, feine Modelle im privaten Modell-Repo, `pc.py` für die Grafikkarte). Reihenfolge der Ebenen = Reihenfolge der `marke()`-Aufrufe, hinten zuerst.
- `#splash0` und `#splash1` zeigen Abend und Nacht zum Testen.

## Logo und Start-Knopf (10.3)
- `tools/logo/logo.py <Breite> <Proben>` rechnet das Logo (Skranji, freie Lizenz OFL liegt daneben) in Cycles: Abstandsfeld je Zeile wird zum Relief, Kristallkrone aus `tools/welt/kit.py`. Ergebnis als `src/art/logo.webp`, 1500 48 dauert gut eine Minute.
- Startbild und Menü nutzen beide `.lg`. Bei neuer Bildgröße `aspect-ratio` anpassen.
- `#sgo`: Umriss, Sockel, Goldrahmen, Fläche, Glanz und zwei Edelsteine, alles glattes CSS. Höhe über `--h`, sinkt 9 px ein.

## Dorfplatz im Menü (10.4)
- `#lob` liegt hinter allen Menüs, `stapel(el, 'platz')` aus `index.html` baut ihn genauso wie das Startbild. Lagen aller Stapel stehen in `src/fig/lage.json`.
- Szenen `platz_a` (Abend) und `platz_b` (Nacht) in `tools/welt/orte.py`. Dorfbewohner rückt `style.css` je Format zurecht; wer gerade gewählt ist, steht nicht noch einmal im Bild.
- Solange `#lob` zu sehen ist, wird kein 3D-Bild gerechnet. Turmauswahl, Truhen und Bestien nutzen weiter die 3D-Bühne.

## Gebackene Welten (11.0)
- Werkzeug `tools/welt/karte.py <Karte> <Proben> <Anteil> <0 Tag|1 Abend|2 Nacht>` in Blender. Eine Karte ist eine Funktion (`dorf1`), die Höhe, Wege, Treppen und Körper aus dem Baukasten `kit.py` zurückgibt. Ergebnis liegt in `src/fig/<karte>/`.
- Cycles rechnet Licht, Schatten und Stoff fertig in die Texturen. Der Boden wird aus Blickrichtung der Spielkamera fotografiert, alle Körper teilen sich eine Textur, Laub trägt Farbe je Ecke und weht im Wind.
- Flächen, die die Spielkamera nie sieht, fallen weg. Fernes bekommt weniger Bildpunkte. Runde Körper werden nach sechs Richtungen zerlegt, sonst entstehen schwarze Löcher.
- `plan.json` enthält Abstand zum Rand und Höhe im Halbmeterraster; `src/maps.js` liest daraus Wege, Klemmen und `height`. Zeichen am Boden biegen sich über dieselbe Höhenkarte (`FX.setBridges`).
- `src/welt.js` lädt und zeichnet in Kacheln von 7 m. Im Spiel kommen nur die Schatten der Figuren dazu. Was zwischen Kamera und Held steht, wird ausgestanzt. Ohne Netz bleibt ein einfacher Boden stehen.
- Sonne beim Backen und im Spiel müssen gleich stehen (`SONNE` in karte.py, `sun.position` in main.js). Himmel und Figurenlicht: `STIMMUNG` in welt.js, Farbprofil `dorf0` bis `dorf2` in themes.js.
- Welche Ebene welche Welt hat: `WELTEN` in world.js. Mechaniken stehen bisher nur auf dem untersten Platz.
- Wasser (11.1): `D['wasser']` (Linien mit Breite) und `D['see']` (Höhe). Gebacken wird nur das Licht je Ecke, `wasser()` in welt.js lässt es fließen; farbe.a ist Gefälle oder Ufernähe, uv.x über 50 heißt See. `gischt` in plan.json sprüht Nebel.
- `karte.py <Karte> 48 1 0 schau` rendert in einer Minute fünf Vorschaubilder aus der Spielkamera. Immer zuerst ansehen, dann backen. Alle drei Tageszeiten müssen mit demselben Stand gebacken werden, weil sie sich die Netze teilen.
- Gebackene Welten haben eigene Lichtwerte (11.2, world.js: `tf` Tiefendunst, `vol`, `ex`, `tk`, `cl`, `wet`), damit der Dunst des Turms sie nicht verschleiert.
- Hafen (11.2): `hafen1()` setzt Inseln als Überellipsen; die Kaisteine folgen der Rundung. Wasserecken unter dem Ufer übernehmen das Licht der nächsten nassen Ecke, sonst wird der Rand schwarz.
- Zerbrechliche Dinge (11.3): `dinge()` in karte.py (Fass, Kiste, Krug, je Tageszeit gebacken), `stellen()` in maps.js legt die Plätze fest, auf allen Geräten gleich. `brich()` in game.js lässt sie bei Berührung, Schuss und Hieb zerspringen; jedes Gerät rechnet das selbst. Keine Kristalle darin, sonst stiege das Einkommen.
- Je Welt in maps.js: `nass` (hat Wasser), `life` (Kleintiere), `fog` (Dunst für Tag, Abend, Nacht).
