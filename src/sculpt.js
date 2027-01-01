// Modellierte Figuren: Netz und eingebackene Texturen (Farbe, Relief, Leuchten/Rauheit/Metall) ersetzen die gebaute Fassung, sobald sie geladen sind
import * as T from 'three';
import {MAT, looks} from './geo.js';

export function parse(buf) {
  const n = new DataView(buf).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), g = new T.BufferGeometry(); let o = 4 + n;
  const q = new Uint16Array(buf, o, h.v * 4), p = new Float32Array(h.v * 3); o += h.v * 8; for (let i = 0; i < h.v; i++) for (let k = 0; k < 3; k++) p[i * 3 + k] = h.lo[k] + q[i * 4 + k] / 65535 * (h.hi[k] - h.lo[k]);
  const at = (name, A, s, norm) => { g.setAttribute(name, new T.BufferAttribute(new A(buf, o, h.v * s), s, norm)); o += h.v * s * A.BYTES_PER_ELEMENT };
  g.setAttribute('position', new T.BufferAttribute(p, 3)); at('uv', Uint16Array, 2, true); at('normal', Int8Array, 4, true); g.setAttribute('stoff', new T.BufferAttribute(g.attributes.normal.array.filter((_, i) => i % 4 === 3), 1)); /* viertes Byte = Materialklasse */ at('skinIndex', Uint8Array, 4, false); at('skinWeight', Uint8Array, 4, true);
  g.setIndex(new T.BufferAttribute(new Uint16Array(buf, o, h.i + h.f), 1)); // dahinter liegt die sparsame Liste aus tools/sculpt/fern.mjs
  g.setDrawRange(0, h.i); g.userData = {voll: h.i, fern: h.f, hoch: h.hi[1] - h.lo[1]}; return g;
}
// Gegen Ruckler: erst entpacken, dann lädt main.js die Texturen in kleinen Häppchen auf die Grafikkarte; die Figur erscheint, wenn alle oben sind
export const warte = [];
const tex = (url, srgb) => new T.TextureLoader().loadAsync(url).then(async t => { await t.image.decode?.().catch(() => {}); t.flipY = false; t.anisotropy = 4; if (srgb) t.colorSpace = T.SRGBColorSpace; return new Promise(ok => warte.push([t, ok])) });
export async function load(base, name) { const [id, sk = ''] = name.split('~'); // Skins teilen sich Netz und Relief, nur Farbe und Metall sind eigene Karten
  const [b, c, n, o] = await Promise.all([fetch(base + id + '.bin').then(r => { if (!r.ok) throw Error(id); return r.arrayBuffer() }), tex(`${base}${id}_${sk}c.webp`, 1), tex(base + id + '_n.webp'), tex(`${base}${id}_${sk}o.webp`)]);
  return {geo: parse(b), maps: {c, n, o}};
}
// Figuren mit Dateien in fig/. Geladen wird erst, was wirklich zu sehen ist; bis dahin (oder ohne Netz) steht die gebaute Fassung da
export const FIG = new Set('queen phoenix griffin harpy vulture mummy shardling kaz bjorn king wyrm mayor bull gnome shield mage knight archer brokk nia tilda oskar rurik yuki grimm freya zara frost weaver golem ooze widow yeti chimera mammoth plant tortoise djinn owl puffer manta kraken cupcake ginger ram stamper spiderbot clock boar saw treant sockbeast pin bear croc ape cerberus ratking gargoyle scorpion cobra pharao mirror devourer heart bones bowman gob draugr cult mush wolf whelp spid crab jelly fishman urchin gummy ginger1 cane macaron cherub ramling cloudy bot drone springer coil beaver lumber woodling wasp sock button plush needle monkey snake rhino rat guard thief bomber scarab jackal priest shade eye voidling goldi mimic orc hexer'.split(' '));
// Speicherschutz fürs Handy: über MAX geladene Figuren fliegt raus, wer 30 Sekunden nicht zu sehen war
export const MAX = 14, idle = (list, now) => list.length < MAX ? [] : list.filter(r => now - r.seen > 3e4).sort((a, b) => a.seen - b.seen).slice(0, list.length - MAX + 1);
const live = [];
function drop(r) { live.splice(live.indexOf(r), 1); r.sc.geo.dispose(); for (const m of Object.values(r.sc.mats)) m.dispose(); for (const t of Object.values(r.sc.maps)) t.dispose(); r.sc = undefined }
export function preload(r) {
  r.seen = performance.now(); if (r.sc !== undefined || !FIG.has(r.id.split('~')[0]) || globalThis.location?.protocol === 'file:') return; // als lose Datei geöffnet gibt es nichts nachzuladen
  r.sc = 0; load('fig/', r.id).then(a => { idle(live, performance.now()).forEach(drop); r.sc = {geo: a.geo, maps: a.maps, mats: looks(a.maps, r.id.split('~')[0])}; live.push(r) }, () => {});
}
// Schatten und weit entfernte Figuren brauchen nur ein Fünftel der Dreiecke. Das Netz teilen sich alle gleichen Figuren, deshalb gilt die Auswahl nur für den einen Zeichenaufruf
const wp = new T.Vector3(), fern = g => { if (g.userData.fern) g.setDrawRange(g.userData.voll, g.userData.fern) }, voll = g => { if (g.userData.fern) g.setDrawRange(0, g.userData.voll) };
function sparsam(mesh) {
  mesh.onBeforeShadow = (r, o, c, sc, g) => fern(g); mesh.onAfterShadow = (r, o, c, sc, g) => voll(g);
  mesh.onBeforeRender = (r, s, c, g) => { const e = mesh.matrixWorld; if (g.userData.fern && wp.setFromMatrixPosition(e).distanceTo(c.position) > 6 * g.userData.hoch * e.getMaxScaleOnAxis()) fern(g) }; mesh.onAfterRender = (r, s, c, g) => voll(g);
}
export function look(m, k) { const r = m.rig; preload(r); if (r.sc && !m.mesh.spar) sparsam(m.mesh), m.mesh.spar = 1; m.mesh.geometry = r.sc ? r.sc.geo : r.geo; m.mesh.material = r.sc ? r.sc.mats[k] : MAT[k] }
