// Modellierte Figuren: Netz und eingebackene Texturen (Farbe, Relief, Leuchten/Rauheit/Metall) ersetzen die gebaute Fassung, sobald sie geladen sind
import * as T from 'three';
import {MAT, looks} from './geo.js';

export function parse(buf) {
  const n = new DataView(buf).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), g = new T.BufferGeometry(); let o = 4 + n;
  const q = new Uint16Array(buf, o, h.v * 4), p = new Float32Array(h.v * 3); o += h.v * 8; for (let i = 0; i < h.v; i++) for (let k = 0; k < 3; k++) p[i * 3 + k] = h.lo[k] + q[i * 4 + k] / 65535 * (h.hi[k] - h.lo[k]);
  const at = (name, A, s, norm) => { g.setAttribute(name, new T.BufferAttribute(new A(buf, o, h.v * s), s, norm)); o += h.v * s * A.BYTES_PER_ELEMENT };
  g.setAttribute('position', new T.BufferAttribute(p, 3)); at('uv', Uint16Array, 2, true); at('normal', Int8Array, 4, true); at('skinIndex', Uint8Array, 4, false); at('skinWeight', Uint8Array, 4, true);
  g.setIndex(new T.BufferAttribute(new Uint16Array(buf, o, h.i), 1)); return g;
}
const tex = (url, srgb) => new T.TextureLoader().loadAsync(url).then(t => { t.flipY = false; t.anisotropy = 4; if (srgb) t.colorSpace = T.SRGBColorSpace; return t });
export async function load(base, id) {
  const [b, c, n, o] = await Promise.all([fetch(base + id + '.bin').then(r => { if (!r.ok) throw Error(id); return r.arrayBuffer() }), tex(base + id + '_c.webp', 1), tex(base + id + '_n.webp'), tex(base + id + '_o.webp')]);
  return {geo: parse(b), maps: {c, n, o}};
}
// Figuren mit Dateien in fig/. Geladen wird erst, was wirklich zu sehen ist; bis dahin (oder ohne Netz) steht die gebaute Fassung da
export const FIG = new Set('kaz bjorn king wyrm mayor bull gnome shield mage knight archer brokk nia tilda oskar rurik yuki grimm freya zara'.split(' '));
export function preload(r) { if (r.sc !== undefined || !FIG.has(r.id) || globalThis.location?.protocol === 'file:') return; // als lose Datei geöffnet gibt es nichts nachzuladen
  r.sc = 0; load('fig/', r.id).then(a => { r.sc = {geo: a.geo, mats: looks(a.maps)} }, () => {}) }
export function look(m, k) { const r = m.rig; preload(r); if (r.sc) { m.mesh.geometry = r.sc.geo; m.mesh.material = r.sc.mats[k] } else m.mesh.material = MAT[k] }
