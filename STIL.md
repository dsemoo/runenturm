# Grafik-Standard von Rune Tower

Verbindlich für jede Figur. Maßstab sind Fuse (Goblin), Cleave (Wikinger) und Skullking.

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
