// Symbole für Menü, Shop und Belohnungen: in Blender modelliert (tools/ui/ui3d.py), als ein Streifen in src/art/ico.webp. Reihenfolge wie in tools/ui/atlas.py
export const ICO = 'gem shop quest road chest chest0 chest1 chest2 chest3 forge coop gear news gift xp star lock check skull crown kampf'.split(' ');
export const ico = (k, c = '') => `<u class="ico ${c}" style="--n:${ICO.indexOf(k)}" aria-hidden="true"></u>`;
