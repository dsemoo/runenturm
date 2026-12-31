// Alle Figuren, komplett aus Code gebaut. Blickrichtung +z, linke Seite +x.
import {Quaternion, Vector3} from 'three';
import {Rig, Batch} from './geo.js';
import {beasts} from './beasts.js';
const M = {m: 1}, H = Math.PI / 2;

const shade = (c, k) => ((c >> 16 & 255) * k) << 16 | ((c >> 8 & 255) * k) << 8 | (c & 255) * k;
// Haarschopf: glatte Kappe plus Strähnen [x, y, z, rx, rz, Dicke, Länge] in Kopfgrößen
function hair(r, h, col, locks, o = {}) {
  r.p('head', 'head', col, [0, h * (o.y ?? 1.12), -h * .13], [-.12, 0, 0], [h * 2.02, h * 1.62, h * 1.9], {gr: .3});
  for (const [x, y, z, rx, rz, t, l] of locks) r.p('head', 'lock', col, [x * h, y * h, z * h], [rx, x < 0 ? Math.PI : 0, x < 0 ? -rz : rz], [t * h, l * h, t * h * .8], {gr: .42});
}
// Grundkörper für Zweibeiner
function human(o) {
  const {L = .62, T = .58, W = .3, A = .3, F = .27, k = 1, skin = 0xd9a07a, cloth = 0x4a5a78, pants = 0x3a3230, boot = 0x2b211c, glove = skin, arm = cloth, head = .23, bone} = o, r = new Rig('human');
  r.bone('hip', null, [0, L, 0]).bone('body', 'hip', [0, .05, 0]).bone('head', 'body', [0, T + .07, 0]);
  r.bone('armL', 'body', [W + .07, T - .07, 0]).bone('foreL', 'armL', [0, -A, 0]).bone('off', 'foreL', [0, -F, .02]);
  r.bone('armR', 'body', [-W - .07, T - .07, 0]).bone('foreR', 'armR', [0, -A, 0]).bone('wep', 'foreR', [0, -F, .02]);
  r.bone('legL', 'hip', [W * .52, 0, 0]).bone('shinL', 'legL', [0, -L * .48, 0]).bone('legR', 'hip', [-W * .52, 0, 0]).bone('shinR', 'legR', [0, -L * .48, 0]);
  const w = .125 * k, B = bone;
  if (B) { // Skelett
    r.pp('legL', 'legR', 'y', B, [0, -L * .24, 0], [Math.PI, 0, 0], [w * .75, L * .5, w * .75]).pp('legL', 'legR', 's', B, [0, -L * .47, .01], undefined, w * 1.05);
    r.pp('shinL', 'shinR', 'y', B, [0, -L * .22, 0], [Math.PI, 0, 0], [w * .65, L * .46, w * .65]).pp('shinL', 'shinR', 'b', B, [0, -L * .48, .06], undefined, [w * 1.1, .09, .25]);
    r.pp('armL', 'armR', 'y', B, [0, -A / 2, 0], undefined, [w * .65, A, w * .65]).pp('foreL', 'foreR', 's', B, [0, 0, 0], undefined, w * .85).pp('foreL', 'foreR', 'y', B, [0, -F / 2, 0], undefined, [w * .6, F, w * .6]).pp('foreL', 'foreR', 'b', B, [0, -F, .01], undefined, [.1, .11, .1]);
    r.p('hip', 'b', B, [0, .03, 0], undefined, [W * 1.35, .13, .2]).p('body', 'c', B, [0, T * .45, -.05], undefined, [.09, T, .09]);
    for (let i = 0; i < 4; i++) r.p('body', 'rib', B, [0, T * (.4 + i * .17), 0], [.18, 0, 0], [W * (1.5 + i * .2), 1.3, .36 + i * .03]);
    r.p('body', 'b', B, [0, T * .95, -.02], undefined, [W * 2.2, .07, .1]).p('body', 'b', B, [0, T * .62, .17], undefined, [.07, T * .55, .04]);
    r.p('head', 'S', B, [0, head * .62, 0], undefined, [head * 1.75, head * 1.7, head * 1.85]).p('head', 'b', B, [0, head * .08, head * .35], undefined, [head * 1.05, head * .55, head * 1.05]);
    r.pp('head', 'head', 's', 0x120c10, [head * .38, head * .62, head * .74], undefined, [head * .56, head * .56, head * .4], {gr: 0}).p('head', 'p', 0x120c10, [0, head * .3, head * .92], undefined, [head * .22, head * .26, head * .1]);
    for (let i = -2; i <= 2; i++) r.p('head', 'B', 0xf3ead0, [i * head * .19, head * -.02, head * .88], undefined, [head * .14, head * .2, .02]);
    r.pp('head', 'head', 's', o.eye || 0x62ffd0, [head * .38, head * .62, head * .88], undefined, head * .25, {g: 1.6});
  } else {
    const F_ = o.female, q = o.bulk ?? 1, lip = o.lip || (F_ ? 0xc9525a : 0x8a4a3a), hw = head;
    r.pp('legL', 'legR', 'limb', pants, [0, -L * .23, 0], [0, 0, 0], [w * 2.1 * q, L * .6, w * 2.1 * q]);
    r.pp('shinL', 'shinR', 'cuff', boot, [0, -L * .2, 0], undefined, [w * 2 * q, L * .48, w * 2 * q]).pp('shinL', 'shinR', 'S', boot, [0, -L * .44, .07], undefined, [w * 1.75 * q, .15, .33], {gr: .2}).pp('shinL', 'shinR', 't', o.trim || 0xd9a441, [0, L * .03, 0], [H, 0, 0], [w * 2.05 * q, w * 2.05 * q, .55], M);
    r.pp('armL', 'armR', 'limb', arm, [0, -A * .46, 0], undefined, [w * 1.65 * q, A * 1.16, w * 1.65 * q]).pp('foreL', 'foreR', 'cuff', glove, [0, -F * .4, 0], undefined, [w * 1.5 * q, F * .98, w * 1.5 * q]);
    r.pp('foreL', 'foreR', 'S', o.hand || skin, [0, -F * .98, .015], undefined, [w * 1.2 * q, w * 1.3 * q, w * 1.3 * q], {gr: .15}).pp('foreL', 'foreR', 'drop', o.hand || skin, [-.04, -F * .93, .09], [1, 0, .3], [w * .42, w * .9, w * .42]);
    r.p('body', 'torso', cloth, [0, T * .5, 0], undefined, [W * (F_ ? 1.95 : 2.35) * q, T * 1.06, .38 * q], {gr: .25}).p('hip', 'skirt', o.hipC || cloth, [0, -.02, 0], undefined, [W * (F_ ? 1.9 : 1.8) * q, .24, .38 * q]);
    r.p('body', 'C', 0x3a2416, [0, .07, 0], undefined, [W * 1.75 * q, .09, .34 * q]).p('body', 'd', 0xffc542, [0, .07, .18 * q], undefined, [.14, .13, .07], M);
    r.p('body', 'limb', skin, [0, T + .03, 0], undefined, [.15 * k, .17, .15 * k]);
    // Kopf: ein weicher Guss statt Kugelhaufen
    r.p('head', 'head', skin, [0, hw * .82, 0], undefined, [hw * 1.82, hw * 1.86, hw * 1.76], {gr: .13});
    r.pp('head', 'head', 'S', skin, [hw * .9, hw * .72, -hw * .05], [0, 0, -.2], [hw * .24, hw * .42, hw * .3], {gr: .1});
    const ey = hw * .84, ex = hw * .34, ez = hw * .8, es = F_ ? 1.12 : 1;
    r.pp('head', 'head', 'S', 0xffffff, [ex, ey, ez], [0, .2, 0], [hw * .39 * es, hw * .34 * es, hw * .14], {gr: 0, g: .08});
    r.pp('head', 'head', 'S', o.eye || 0x2f6fb0, [ex * .95, ey - hw * .01, ez + hw * .07], [0, .2, 0], [hw * .23 * es, hw * .27 * es, hw * .07], {gr: .5, ...(o.eyeG ? {g: o.eyeG} : {})});
    r.pp('head', 'head', 'S', 0x120c14, [ex * .94, ey - hw * .02, ez + hw * .105], undefined, [hw * .11, hw * .14, hw * .03], {gr: 0});
    r.pp('head', 'head', 's', 0xffffff, [ex * .94 + hw * .05, ey + hw * .06, ez + hw * .125], undefined, hw * .07, {gr: 0, g: 1});
    r.pp('head', 'head', 'b', F_ ? 0x24121a : shade(skin, .62), [ex, ey + hw * .17 * es, ez + hw * .07], [0, .22, F_ ? .1 : .04], [hw * .44 * es, hw * .065, hw * .09], {gr: 0});
    r.pp('head', 'head', 'b', o.brow || 0x3a2416, [ex * 1.05, ey + hw * .36, ez + hw * .02], [0, .25, o.frown ?? (F_ ? .08 : -.2)], [hw * .46, hw * (F_ ? .08 : .14), hw * .13], {gr: 0});
    r.p('head', 'drop', skin, [0, hw * .64, hw * .9], [-.25, 0, 0], [hw * .22, hw * .34, hw * .24], {gr: 0});
    r.p('head', 'smile', lip, [0, hw * .42, hw * .84], [-.3, 0, 0], [hw * .42, hw * (F_ ? .34 : .26), hw * (F_ ? .42 : .3)], {gr: 0});
    if (F_) r.pp('head', 'head', 's', 0xe98a78, [hw * .55, hw * .55, hw * .66], [0, .6, 0], [hw * .24, hw * .14, hw * .06], {gr: 0});
  }
  return r;
}
const pauldron = (r, col, s = .3, trim = 0xd9a441, y = 0) => { r.pp('armL', 'armR', 'h', col, [.03, y - .02, 0], [0, 0, -.25], [s, s * .85, s * 1.1], M).pp('armL', 'armR', 't', trim, [.03, y - .02, 0], [H, .25, 0], [s, s * 1.1, .6], M) };
const blade = (r, b, col, len, w, y0, o = {}) => { // Klinge entlang +z
  r.p(b, 'q', col, [0, 0, y0 + len * .42], [H, 0, 0], [.05, len * .84, w], {m: 1, gr: 0, ...o}).p(b, 'p', col, [0, 0, y0 + len * .84 + w * .45], [H, 0, 0], [.05, w * .95, w], {m: 1, gr: 0, ...o}) };
const horns = (r, bone, col, x, y, z, s, o = {}) => r.pp(bone, bone, 'horn', col, [x, y, z], [o.rx || 0, o.ry || 0, o.rz ?? -.7], [s * .34, s, s * .34], {gr: .5});

const DEF = {
  // ---------- Helden ----------
  gnome() {
    const h = .3, r = human({L: .36, T: .44, W: .26, A: .22, F: .2, k: 1.1, head: h, skin: 0xf0b48c, cloth: 0x0fa3a0, pants: 0x6a4322, boot: 0x4a2a14, arm: 0xffc53d, glove: 0x8a4f22, brow: 0xe0641c, eye: 0x2f9a4a, frown: -.05}), br = 0xffb627, lea = 0x8a4f22, or = 0xff7a1f;
    r.p('head', 'S', 0xf09a7a, [0, h * .6, h * .98], undefined, [h * .48, h * .42, h * .42], {gr: .1});
    // Riesenbart und Schnauzer
    r.p('head', 'drop', or, [0, -h * .2, h * .55], [.22, 0, 0], [h * 1.7, h * 1.55, h * .85], {gr: .4}); for (const sd of [1, -1]) r.p('head', 'lock', or, [sd * h * .42, h * .34, h * .92], [0, sd < 0 ? Math.PI : 0, sd * 1.9], [h * .34, h * .9, h * .34], {gr: .2});
    r.pp('head', 'head', 'lock', or, [h * .7, h * .1, h * .4], [0, 0, .5], [h * .42, h * 1.05, h * .4], {gr: .4});
    // hohe Mütze mit Knick, Brille auf der Stirn
    r.p('head', 'C', 0xfff0d0, [0, h * 1.42, -h * .05], [-.12, 0, 0], [h * 2.02, h * .24, h * 1.96]);
    r.p('head', 'head', 0xe0342c, [0, h * 1.6, -h * .08], [-.12, 0, 0], [h * 1.9, h * .85, h * 1.85]); r.p('head', 'horn', 0xe0342c, [0, h * 1.75, -h * .12], [0, H, -.12], [h * 1.75, h * 1.8, h * 1.7], {gr: .35}).p('head', 'S', 0xfff0d0, [0, h * 3.25, -h * 1.3], undefined, h * .42);
    r.pp('head', 'head', 'r', br, [h * .4, h * 1.38, h * .9], [-.25, .28, 0], [h * .55, h * .55, h * .7], M).pp('head', 'head', 's', 0x57e6ff, [h * .4, h * 1.38, h * .9], [-.25, .28, 0], [h * .42, h * .42, h * .14], {g: 1.1, gr: 0});
    // Kesseltornister
    r.p('body', 'b', lea, [0, .22, -.25], undefined, [.4, .4, .2]).pp('body', 'body', 'C', br, [.13, .3, -.38], undefined, [.19, .42, .19], M).pp('body', 'body', 'S', br, [.13, .52, -.38], undefined, [.19, .14, .19], M).p('body', 's', 0xff5a1f, [0, .2, -.39], undefined, .12, {g: 1.6});
    r.pp('body', 'body', 'b', lea, [.14, .26, .17], [0, 0, .12], [.07, .4, .05]);
    pauldron(r, br, .24, lea);
    // Donnerbüchse mit Trichter
    r.p('wep', 'b', lea, [0, .02, -.04], undefined, [.13, .17, .32]).p('wep', 'C', 0x8fa0b4, [0, .07, .3], [H, 0, 0], [.17, .5, .17], M).p('wep', 'bell', br, [0, .07, .66], [H, 0, 0], [.42, .34, .42], M).p('wep', 'C', 0x1a1412, [0, .07, .81], [H, 0, 0], [.27, .03, .27]).p('wep', 't', br, [0, .07, .12], undefined, [.2, .2, .8], M).p('wep', 's', 0x57e6ff, [0, .17, .2], undefined, .09, {g: 1.8});
    return r;
  },
  shield() {
    const h = .26, r = human({female: 1, L: .64, T: .52, W: .26, A: .31, F: .27, head: h, skin: 0xf3bb95, cloth: 0x8a4a26, pants: 0xf3bb95, boot: 0x6a3418, arm: 0xf3bb95, glove: 0x7a3c1c, hipC: 0x5a2c16, brow: 0xb8401a, eye: 0x1fa0c8, frown: -.1}), st = 0xc4d2e4, go = 0xffc23a, red = 0xff5a1a;
    r.pp('body', 'body', 'S', 0x7a3c1c, [.095, .33, .14], undefined, [.21, .17, .17]).p('body', 'torso', 0xf3bb95, [0, .2, .004], undefined, [.45, .2, .36], {gr: .1}).p('body', 'd', go, [0, .36, .235], undefined, [.08, .1, .05], M);
    for (let i = 0; i < 9; i++) { const a = i / 9 * 6.283 + .35; r.p('hip', 'lock', i % 2 ? 0x6a3418 : 0x9a5228, [Math.sin(a) * .23, -.17, Math.cos(a) * .18], [Math.cos(a) * -.22, a, 0], [.19, .34, .07]) }
    r.pp('armL', 'armR', 't', go, [0, -.17, 0], [H, 0, 0], [.19, .19, .6], M).pp('foreL', 'foreR', 't', st, [0, -.06, 0], [H, 0, 0], [.19, .19, .8], M);
    pauldron(r, st, .25, go, .02);
    // wilde rote Mähne, zwei Zöpfe, Stirnreif mit Flügeln
    hair(r, h, red, [[.62, 1.55, .66, .35, -1.0, .5, 1.15], [.05, 1.68, .72, .42, -1.3, .48, 1.1], [-.6, 1.5, .62, .3, -.85, .5, 1.1], [.95, .85, -.1, 0, .25, .62, 1.6], [-.95, .85, -.1, 0, .25, .62, 1.6], [.55, .45, -.8, .5, .3, .8, 2.1], [-.55, .45, -.8, .5, .3, .8, 2.1], [.05, .3, -.95, .55, .1, .85, 2.3], [.4, 1.7, -.6, -.9, -.7, .6, 1.2], [-.4, 1.7, -.6, -.9, -.7, .6, 1.2]]);
    for (const sd of [1, -1]) { for (let i = 0; i < 4; i++) r.p('head', 'S', i % 2 ? 0xe04a12 : red, [sd * h * (1.02 - i * .05), h * (.35 - i * .42), h * .35], undefined, [h * (.42 - i * .045), h * .48, h * (.42 - i * .045)]); r.p('head', 't', go, [sd * h * .86, -h * 1.12, h * .35], [H, 0, 0], [h * .36, h * .36, h], M) }
    r.p('head', 't', go, [0, h * 1.36, -h * .08], [H - .22, 0, 0], [h * 1.98, h * 1.9, h * .9], M).p('head', 'd', 0x3fd8ff, [0, h * 1.5, h * .9], undefined, [h * .24, h * .34, h * .14], {g: 1.4});
    for (let i = 0; i < 3; i++) r.pp('head', 'head', 'lock', 0xfff4e0, [h * (1.04 + i * .09), h * (1.6 + i * .12), -h * (.05 + i * .2)], [-.45 - i * .25, 0, -2.75 + i * .12], [h * .34, h * (1.05 - i * .2), h * .13], {gr: .2});
    r.cape(0xd8243a, .48, .8, {y: .46, z: -.19});
    // Rundschild
    r.p('off', 'C', 0x8a3a1c, [.09, 0, .05], [0, 0, H], [.76, .07, .76], {gr: .15}); for (let i = 0; i < 4; i++) r.p('off', 'B', i % 2 ? 0x1f7fd0 : 0xffe8b0, [.13, 0, .05], [i * .785, 0, 0], [.012, .7, .14], {gr: .05});
    r.p('off', 't', st, [.1, 0, .05], [0, H, 0], [.76, .76, 1.3], M).p('off', 'S', go, [.14, 0, .05], undefined, [.14, .25, .25], M); for (let i = 0; i < 8; i++) r.p('off', 's', go, [.13, Math.sin(i * .785) * .31, .05 + Math.cos(i * .785) * .31], undefined, .06, M);
    // große Doppelaxt
    r.p('wep', 'C', 0x7a4a26, [0, 0, .25], [H, 0, 0], [.075, 1.15, .075]).p('wep', 'axe', st, [0, .1, .72], [0, H, 0], [.52, .62, 1.1], {m: 1, gr: .1}).p('wep', 'axe', st, [0, -.1, .72], [0, H, Math.PI], [.52, .62, 1.1], {m: 1, gr: .1}).p('wep', 'C', go, [0, 0, .72], [H, 0, 0], [.16, .24, .16], M).p('wep', 'd', 0x3fd8ff, [0, 0, .9], undefined, [.11, .11, .16], {g: 1.8}).p('wep', 'S', go, [0, 0, -.34], undefined, .12, M);
    return r;
  },
  mage() {
    const h = .26, r = human({female: 1, L: .66, T: .52, W: .23, head: h, skin: 0xc98466, cloth: 0xb0142e, pants: 0x4a0d22, boot: 0x2a0a16, arm: 0x3a0d1c, glove: 0xffb62e, brow: 0x1d1015, eye: 0xffa01e, eyeG: 1.1, frown: -.12, lip: 0x8a1a30}), go = 0xffc23a, sc = 0xff4a2a, blk = 0x24101c;
    r.p('hip', 'skirt', 0xb0142e, [0, -.24, -.01], undefined, [.68, .52, .56]).p('hip', 't', 0xff8a1f, [0, -.48, -.01], [H, 0, 0], [.68, .56, .5], {g: .9}).p('hip', 'lock', go, [0, -.22, .25], [-.2, H, 0], [.16, .52, .05]);
    r.p('body', 'torso', blk, [0, .2, .006], undefined, [.45, .24, .37]).pp('body', 'body', 'B', go, [.09, .34, .19], [0, 0, .32], [.03, .34, .03], M).p('body', 'd', 0xff8a1f, [0, .4, .2], undefined, [.11, .15, .09], {g: 1.8});
    for (let i = 0; i < 3; i++) r.pp('armL', 'armR', 'lock', i % 2 ? go : sc, [.08 + i * .03, .08 - i * .07, -.02 * i], [0, 0, -2 - i * .22], [.14, .32 - i * .03, .2]);
    // Stehkragen
    for (let i = -2; i <= 2; i++) r.p('body', 'lock', i % 2 ? go : sc, [i * .11, .66 - Math.abs(i) * .03, -.17], [-.4, i < 0 ? Math.PI : 0, -Math.abs(i) * .25 - Math.PI], [.13, .34, .06]);
    // hochgesteckte Haare mit Glutsträhnen und Hörnern
    hair(r, h, blk, [[.55, 1.5, .7, .3, -.95, .46, 1.05], [-.5, 1.55, .66, .35, -1.1, .42, .95], [.97, .7, .2, 0, .1, .4, 1.9], [-.97, .7, .2, 0, .1, .4, 1.9]]);
    r.p('head', 'S', blk, [0, h * 2.1, -h * .5], undefined, [h * .95, h * .95, h * .95]).p('head', 't', go, [0, h * 1.83, -h * .42], [H - .3, 0, 0], [h * .72, h * .72, h * .9], M);
    for (const sd of [1, -1]) r.p('head', 'lock', sc, [sd * h * .25, h * 2.55, -h * .75], [-.9, sd < 0 ? Math.PI : 0, -2.8], [h * .38, h * 1.3, h * .3], {g: .5});
    horns(r, 'head', 0x3a1820, h * .85, h * 1.75, 0, h * 1.6, {rz: -.55, rx: -.35}); r.pp('head', 'head', 's', go, [h * 1.02, h * .42, -h * .02], undefined, h * .18, M);
    for (const [s, n] of [[1, 'wingL'], [-1, 'wingR']]) { r.bone(n, 'body', [s * .1, .42, -.18]); r.p(n, 'lock', blk, [s * .22, .18, -.07], [0, s < 0 ? Math.PI : 0, -2.3], [.09, .62, .09]);
      r.b.poly([[0, 0, 0], [s * .42, .4, -.12], [s * .68, .08, -.16], [s * .46, -.14, -.12], [s * .18, -.26, -.05]], [[0, 1, 2], [0, 2, 3], [0, 3, 4]], 0xff4a2a, {shade: i => i ? 1 : .5, g: .25}, r.ix[n], r.bones[r.ix[n]].w) }
    // Stab mit Glutkristall
    r.p('wep', 'C', 0x4a2a1a, [0, 0, .12], [H, 0, 0], [.065, 1.4, .065]).p('wep', 'bell', go, [0, 0, .82], [H, 0, 0], [.26, .24, .26], M).p('wep', 'd', 0xff6a14, [0, 0, 1.06], undefined, [.24, .24, .4], {g: 2, gr: 0}); for (let i = 0; i < 4; i++) { const a = i * 1.571; r.p('wep', 'lock', go, [Math.sin(a) * .15, Math.cos(a) * .15, 1], [H, 0, -a], [.06, .3, .06], M) }
    return r;
  },
  knight() {
    const B = 0xe2d8bd, st = 0x5d6675, go = 0xb98a3a, r = human({L: .66, T: .6, W: .31, k: 1.1, head: .22, bone: B, eye: 0x4fe0ff});
    r.p('body', 'Y', st, [0, .4, 0], undefined, [.66, .4, .42], M).p('body', 'b', 0x49515f, [0, .42, .16], [-.12, 0, 0], [.42, .3, .12], M).p('body', 'd', 0x4fe0ff, [0, .42, .235], undefined, [.1, .2, .05], {g: 1.5}).p('body', 't', go, [0, .59, 0], [H, 0, 0], [.52, .34, 1], M);
    r.p('hip', 'c', 0x2a1a12, [0, .08, 0], undefined, [.5, .1, .34]).p('hip', 'b', 0x23415c, [0, -.17, .16], [-.1, 0, 0], [.22, .46, .04]).p('hip', 'b', go, [0, -.13, .19], [-.1, 0, .785], [.09, .09, .03], M).pp('hip', 'hip', 'b', st, [.23, -.08, .02], [0, 0, .2], [.08, .28, .27], M);
    pauldron(r, st, .36, go, .03); r.pp('armL', 'armR', 'p', st, [.1, .14, 0], [0, .785, -.4], [.12, .28, .12], M);
    r.pp('foreL', 'foreR', 'Y', st, [0, -.13, 0], undefined, [.19, .23, .19], M).pp('shinL', 'shinR', 'Y', st, [0, -.13, .01], undefined, [.21, .3, .21], M).pp('shinL', 'shinR', 'd', go, [0, .02, .1], undefined, [.15, .17, .08], M);
    // offener Helm mit Kamm
    r.p('head', 'h', st, [0, .18, -.02], undefined, [.45, .42, .48], M).p('head', 'b', st, [0, .06, -.14], undefined, [.41, .34, .2], M).pp('head', 'head', 'b', st, [.185, .06, .02], undefined, [.05, .32, .3], M).p('head', 'b', go, [0, .235, .2], undefined, [.43, .05, .08], M);
    for (let i = 0; i < 6; i++) r.p('head', 'b', 0x2f7fae, [0, .4 - Math.abs(i - 1.5) * .025, .13 - i * .09], [-i * .28 + .2, 0, 0], [.05, .2, .12]);
    r.cape(0x23415c, .56, 1, {torn: 2, y: .56, z: -.2});
    // Zweihänder
    r.p('wep', 'c', 0x2a1a12, [0, 0, -.02], [H, 0, 0], [.055, .36, .055]).p('wep', 's', go, [0, 0, -.22], undefined, .11, M).p('wep', 'b', go, [0, 0, .17], undefined, [.07, .46, .08], M).p('wep', 'd', 0x4fe0ff, [0, 0, .18], undefined, [.12, .12, .12], {g: 1.5});
    r.p('wep', 'q', 0xb8c4d4, [0, 0, .75], [H, 0, 0], [.06, 1.1, .24], {m: 1, gr: 0}).p('wep', 'p', 0xb8c4d4, [0, 0, 1.4], [H, 0, 0], [.06, .22, .24], {m: 1, gr: 0}); for (let i = 0; i < 4; i++) r.p('wep', 'B', 0x4fe0ff, [0, 0, .42 + i * .22], [.785 * (i % 2 ? 1 : -1), 0, 0], [.075, .035, .1], {g: 1.4});
    return r;
  },
  archer() {
    const h = .25, r = human({female: 1, L: .68, T: .5, W: .22, head: h, skin: 0xb9785a, cloth: 0x5a2fc0, pants: 0x24304a, boot: 0x2a1c4a, arm: 0xb9785a, glove: 0x3a2a6a, brow: 0xe8e0ff, eye: 0xb26bff, eyeG: .9, frown: -.12}), vi = 0x7a3fe0, dk = 0x2a1c58, sil = 0xe8ecff, teal = 0x2ee6c8;
    r.p('body', 'torso', dk, [0, .18, .006], undefined, [.43, .24, .37]).p('body', 'B', teal, [0, .3, .19], [0, 0, .7], [.05, .52, .03], {g: .5}).p('body', 'd', sil, [.02, .39, .2], undefined, [.09, .11, .06], M).p('hip', 'skirt', vi, [0, -.12, 0], undefined, [.5, .3, .4]);
    // silberweißes Haar, langer Pferdeschwanz, Federschmuck
    hair(r, h, sil, [[.5, 1.55, .7, .35, -1.05, .5, 1.2], [-.62, 1.4, .6, .25, -.75, .44, 1.15], [.98, .75, .25, 0, .08, .36, 1.7], [-.98, .75, .25, 0, .08, .36, 1.7]]);
    r.p('head', 't', teal, [0, h * 1.95, -h * .75], [.6, 0, 0], [h * .7, h * .7, h * 1.4], {g: .7}).p('head', 'lock', sil, [0, h * 1.35, -h * 1.45], [.55, H, 0], [h * .95, h * 2.6, h * .85], {gr: .4}).p('head', 'S', sil, [0, h * 2.05, -h * .75], undefined, h * .8);
    for (let i = 0; i < 3; i++) r.p('head', 'lock', i % 2 ? teal : vi, [h * (.95 + i * .04), h * (1.75 + i * .25), -h * .35 * i], [-.5 - i * .3, 0, -2.6], [h * .34, h * (1.2 - i * .2), h * .1], {g: .25});
    for (let i = 0; i < 8; i++) { const a = -2.3 + i * .66; r.p('body', 'lock', i % 2 ? dk : vi, [Math.sin(a) * .25, .46, Math.cos(a) * -.19], [2.8, -a, 0], [.17, .34, .07]) }
    for (let j = 0; j < 3; j++) r.pp('armL', 'armR', 'lock', j % 2 ? vi : dk, [.08 + j * .015, .02 - j * .08, 0], [0, 0, -2.4 - j * .1], [.11, .3, .2]);
    r.cape(dk, .46, .9, {torn: 3, y: .46, z: -.18});
    r.p('body', 'C', 0x5a3424, [-.12, .3, -.27], [.15, 0, .45], [.19, .52, .19]).p('body', 't', sil, [-.23, .53, -.31], [H, .45, 0], [.2, .2, .9], M); for (let i = 0; i < 4; i++) r.p('body', 'lock', i % 2 ? teal : vi, [-.27 - i % 2 * .06, .68 + i * .02, -.33 + (i - 1.5) * .04], [0, 0, -2.6], [.08, .24, .05], {g: .4});
    // großer Rabenbogen
    r.p('wep', 'C', 0x5a3424, [0, 0, .03], undefined, [.08, .24, .08]); for (const s of [1, -1]) r.p('wep', 'C', vi, [0, s * .28, .02], [s * -.3, 0, 0], [.07, .4, .055]).p('wep', 'C', vi, [0, s * .57, -.05], [s * .15, 0, 0], [.055, .24, .045]).p('wep', 'lock', teal, [0, s * .72, -.03], [s > 0 ? .5 : Math.PI - .5, H, 0], [.1, .24, .06], {g: 1});
    r.p('wep', 'C', 0xd9c8ff, [0, 0, -.1], undefined, [.016, 1.34, .016], {g: .9});
    return r;
  },
  brokk() {
    const h = .29, r = human({L: .4, T: .5, W: .33, A: .26, F: .23, k: 1.5, head: h, bulk: 1.25, skin: 0xf0ac84, cloth: 0x8a2a1a, pants: 0x3a2a24, boot: 0x2a1c16, arm: 0xf0ac84, glove: 0x6a3a1c, brow: 0x24140c, eye: 0x6a3a1c, frown: -.3}), ir = 0x9aa8bc, go = 0xffb627, bd = 0x2e1c12;
    r.p('head', 'drop', bd, [0, -h * .15, h * .55], [.2, 0, 0], [h * 1.9, h * 1.7, h * .9], {gr: .3}); for (const sd of [1, -1]) { r.p('head', 'lock', bd, [sd * h * .45, h * .34, h * .92], [0, sd < 0 ? Math.PI : 0, sd * 1.9], [h * .36, h, h * .36]); r.p('head', 'lock', bd, [sd * h * .5, -h * .7, h * .6], [0, 0, sd * .15], [h * .4, h * 1.1, h * .4]); r.p('head', 't', go, [sd * h * .55, -h * 1.05, h * .62], [H, 0, 0], [h * .38, h * .38, h], M) }
    r.p('head', 'head', ir, [0, h * 1.45, -h * .05], undefined, [h * 2.05, h * 1.1, h * 2], M).p('head', 't', go, [0, h * 1.25, -h * .05], [H, 0, 0], [h * 2.02, h * 1.96, h], M); horns(r, 'head', 0xfff0d0, h * .95, h * 1.6, 0, h * 1.3, {rz: -.9});
    pauldron(r, ir, .34, go); r.p('body', 'b', 0x5a3418, [0, .2, .2], undefined, [.46, .44, .08]);
    r.p('wep', 'C', 0x6a4022, [0, 0, .25], [H, 0, 0], [.09, 1, .09]).p('wep', 'b', ir, [0, 0, .82], undefined, [.34, .62, .38], M).p('wep', 'b', go, [0, .2, .82], undefined, [.37, .08, .41], M).p('wep', 'b', go, [0, -.2, .82], undefined, [.37, .08, .41], M).p('wep', 'd', 0xff8a1f, [0, 0, 1.03], undefined, [.18, .26, .08], {g: 1.8});
    return r;
  },
  nia() {
    const h = .25, r = human({female: 1, L: .66, T: .48, W: .21, head: h, skin: 0xe0a078, cloth: 0x24182e, pants: 0x32203e, boot: 0x1a1020, arm: 0xe0a078, glove: 0x24182e, brow: 0x3a1030, eye: 0x2fd070, frown: -.1}), pk = 0xff2f8f, dk = 0x24182e;
    hair(r, h, pk, [[.6, 1.5, .66, .35, -1.15, .55, 1.3], [-.35, 1.62, .7, .4, -.9, .4, .8], [-.9, 1.2, .4, .1, -.3, .5, 1.3], [.98, .8, 0, 0, .15, .45, 1.6], [-.98, .8, 0, 0, .15, .45, 1.6], [0, .8, -.95, .4, 0, .8, 1.6]]);
    r.p('head', 'S', dk, [0, h * .34, h * .34], undefined, [h * 1.55, h * .78, h * 1.35]).p('head', 'lock', 0xff2f8f, [-h * .75, h * .1, -h * .8], [.7, H, -.4], [h * .4, h * 1.5, h * .2]);
    r.p('body', 'limb', pk, [0, .5, 0], [0, 0, H], [.17, .44, .34]).p('body', 'B', 0xffd24a, [0, .25, .19], [0, 0, -.7], [.05, .55, .03], M).pp('hip', 'hip', 'lock', pk, [.18, -.16, .08], [0, 0, .25], [.14, .34, .08]);
    for (const b of ['wep', 'off']) r.p(b, 'C', 0x3a2416, [0, 0, 0], [H, 0, 0], [.07, .2, .07]).p(b, 'b', 0xffd24a, [0, 0, .12], undefined, [.19, .06, .05], M).p(b, 'lock', 0xe8f4ff, [0, 0, .42], [H, 0, 0], [.05, .56, .17], {m: 1, g: .25});
    return r;
  },
  tilda() {
    const h = .26, r = human({female: 1, L: .6, T: .48, W: .22, head: h, skin: 0x9a6448, cloth: 0x3f9a34, pants: 0x6a4a24, boot: 0x4a3018, arm: 0x9a6448, glove: 0x6a4a24, brow: 0x3a2010, eye: 0xd8a010}), lf = 0x58d03a, lf2 = 0x2f9a3a, br = 0x7a5028;
    r.p('hip', 'skirt', lf2, [0, -.2, 0], undefined, [.6, .46, .5]); for (let i = 0; i < 10; i++) { const a = i * .628; r.p('hip', 'lock', i % 2 ? lf : lf2, [Math.sin(a) * .26, -.28, Math.cos(a) * .21], [Math.cos(a) * -.35, a, 0], [.2, .36, .06]) }
    hair(r, h, 0x8a3a10, [[.6, 1.5, .66, .35, -1, .5, 1.1], [-.6, 1.5, .66, .35, -1, .5, 1.1]]); for (const [x, y, z] of [[.95, .9, 0], [-.95, .9, 0], [.75, .7, -.6], [-.75, .7, -.6], [0, .8, -1], [.4, 1.9, -.3], [-.4, 1.9, -.3]]) r.p('head', 'S', 0x8a3a10, [x * h, y * h, z * h], undefined, h * .95);
    for (let i = 0; i < 7; i++) { const a = -1.5 + i * .5; r.p('head', 'lock', i % 2 ? lf : lf2, [Math.sin(a) * h, h * 1.72, Math.cos(a) * h * .8], [.3, a, -Math.sin(a) * .8], [h * .35, h * .75, h * .14]) }
    r.p('head', 'S', 0xff5a9a, [h * .7, h * 1.75, h * .7], undefined, h * .42).p('head', 's', 0xffe04a, [h * .74, h * 1.8, h * .88], undefined, h * .2, {g: .7}); horns(r, 'head', br, h * .75, h * 1.9, -h * .2, h * 1.5, {rz: -.3});
    for (let j = 0; j < 3; j++) r.pp('armL', 'armR', 'lock', j % 2 ? lf : lf2, [.09 + j * .01, .06 - j * .06, 0], [0, 0, -2.2 - j * .2], [.15, .3, .2]);
    r.p('wep', 'C', br, [0, 0, .1], [H, 0, 0], [.07, 1.35, .07]).p('wep', 't', br, [0, 0, .88], [0, H, 0], [.36, .36, 1.4]).p('wep', 'd', 0x8aff5a, [0, 0, .9], undefined, [.2, .2, .28], {g: 1.8}).p('wep', 'lock', lf, [.12, .12, .68], [H, 0, -.8], [.12, .3, .05]);
    return r;
  },
  oskar() {
    const h = .27, r = human({L: .56, T: .52, W: .24, head: h, skin: 0xf2c4ac, cloth: 0x2460c8, pants: 0x18305c, boot: 0x12224a, arm: 0x2460c8, glove: 0xeaf6ff, brow: 0xf0f8ff, eye: 0x20b8ff, eyeG: .7}), wh = 0xf4faff, ic = 0x8fe8ff;
    r.p('hip', 'skirt', 0x2460c8, [0, -.22, 0], undefined, [.64, .48, .52]).p('hip', 't', wh, [0, -.45, 0], [H, 0, 0], [.64, .52, .9]); r.p('head', 'drop', wh, [0, -h * .35, h * .55], [.2, 0, 0], [h * 1.25, h * 1.7, h * .65], {gr: .25}); for (const sd of [1, -1]) r.p('head', 'lock', wh, [sd * h * .4, h * .34, h * .9], [0, sd < 0 ? Math.PI : 0, sd * 2], [h * .26, h * .85, h * .26]);
    for (let i = 0; i < 12; i++) { const a = i * .524; r.p('body', 'S', wh, [Math.sin(a) * .25, .54, Math.cos(a) * .17], undefined, .14) }
    r.p('head', 'C', 0x1a3f94, [0, h * 1.48, -h * .05], [-.1, 0, 0], [h * 2.7, h * .14, h * 2.6]).p('head', 'horn', 0x2460c8, [0, h * 1.5, -h * .1], [0, H, -.1], [h * 1.8, h * 1.75, h * 1.7]).p('head', 't', wh, [0, h * 1.62, -h * .08], [H - .1, 0, 0], [h * 1.85, h * 1.8, h]).p('head', 'd', ic, [0, h * 1.9, h * .7], undefined, [h * .34, h * .5, h * .2], {g: 1.6});
    r.p('wep', 'C', 0xdfeaff, [0, 0, .1], [H, 0, 0], [.065, 1.3, .065], M); for (const [x, y, z, s] of [[0, 0, .95, 1], [.11, .05, .8, .6], [-.11, -.05, .8, .6]]) r.p('wep', 'd', ic, [x, y, z], undefined, [.19 * s, .19 * s, .46 * s], {g: 1.4});
    return r;
  },
  rurik() {
    const h = .25, r = human({L: .7, T: .56, W: .29, head: h, bulk: 1.05, skin: 0xd8925c, cloth: 0x1c4a8a, pants: 0x24304a, boot: 0x5a3a18, arm: 0xd8925c, glove: 0x5a3a18, brow: 0xb07a08, eye: 0x1f70d0, frown: -.25}), go = 0xffc61a, bl = 0x2a66c8;
    r.p('body', 'torso', go, [0, .34, .006], undefined, [.64, .34, .42], M).p('body', 'd', 0x6ff0ff, [0, .4, .23], undefined, [.12, .17, .08], {g: 1.8}); pauldron(r, go, .3, bl);
    hair(r, h, 0xffd21f, [[.3, 1.7, .72, -.2, -.5, .55, 1.2], [-.35, 1.7, .7, -.1, .3, .55, 1.1], [.98, .9, 0, 0, .1, .4, 1.2], [-.98, .9, 0, 0, .1, .4, 1.2]]); for (let i = 0; i < 5; i++) r.p('head', 'lock', 0xffd21f, [(i - 2) * h * .32, h * (2.1 - Math.abs(i - 2) * .12), h * (.2 - i % 2 * .4)], [-.3, 0, Math.PI + (i - 2) * -.35], [h * .5, h * 1.1, h * .4]);
    r.p('head', 't', bl, [0, h * 1.32, -h * .06], [H - .15, 0, 0], [h * 1.98, h * 1.9, h * 1.3]);
    r.cape(bl, .52, .85, {y: .5, z: -.2});
    r.p('wep', 'C', 0x6a4a2a, [0, 0, .35], [H, 0, 0], [.065, 1.7, .065]).p('wep', 'lock', 0xf0fbff, [0, 0, 1.45], [H, 0, 0], [.08, .6, .26], {m: 1, g: .4}).pp('wep', 'wep', 'lock', go, [.12, 0, 1.17], [H, 0, -.7], [.05, .34, .1], M).p('wep', 'S', go, [0, 0, 1.14], undefined, .14, M);
    return r;
  },
  kaz() {
    const h = .28, r = human({L: .48, T: .52, W: .32, A: .27, F: .24, k: 1.35, head: h, bulk: 1.2, skin: 0xb87450, cloth: 0xd8501a, pants: 0x3a3a48, boot: 0x2a1c18, arm: 0xb87450, glove: 0x3a2a20, brow: 0x140c08, eye: 0x3a2010, frown: .1}), lea = 0x6a3c1c, go = 0xffb627, bk = 0x24242e;
    for (const sd of [1, -1]) r.p('head', 'lock', 0x140c08, [sd * h * .45, h * .34, h * .92], [0, sd < 0 ? Math.PI : 0, sd * 2.2], [h * .4, h, h * .4]);
    r.p('head', 'head', 0xe0342c, [0, h * 1.5, -h * .06], [-.1, 0, 0], [h * 2.02, h * .9, h * 1.96]).pp('head', 'head', 'lock', 0xe0342c, [h * .25, h * 1.2, -h * 1.05], [.7, 0, .5], [h * .35, h * .9, h * .2]); r.pp('head', 'head', 'r', go, [h * .38, h * 1.45, h * .86], [-.3, .25, 0], [h * .52, h * .52, h * .7], M).pp('head', 'head', 's', 0xffa02a, [h * .38, h * 1.45, h * .86], [-.3, .25, 0], [h * .4, h * .4, h * .12], {g: 1});
    r.p('body', 'b', lea, [0, .2, .22], undefined, [.44, .46, .08]).p('body', 'C', lea, [0, .3, -.34], [0, 0, H], [.46, .56, .46]).pp('body', 'body', 't', go, [.18, .3, -.34], [0, H, 0], [.47, .47, .8], M);
    for (let i = -1; i <= 1; i++) r.p('body', 'S', bk, [i * .15, .07, .22], undefined, .14);
    r.p('wep', 'C', lea, [0, 0, .1], [H, 0, 0], [.12, .5, .12]).p('wep', 'S', bk, [0, .04, .52], undefined, .46, M).p('wep', 'C', go, [0, .29, .52], undefined, [.14, .09, .14], M).p('wep', 'lock', 0xfff0c0, [.03, .42, .52], [0, 0, -.5], [.05, .2, .05]).p('wep', 'd', 0xff8a1f, [.09, .53, .52], undefined, .12, {g: 2.2});
    return r;
  },
  yuki() {
    const h = .25, r = human({female: 1, L: .68, T: .48, W: .21, head: h, skin: 0xf6cfae, cloth: 0xf4f0ff, pants: 0x1a5a6a, boot: 0x123a48, arm: 0xf4f0ff, glove: 0x1a5a6a, brow: 0x102830, eye: 0x10a890, frown: -.15}), tl = 0x12c8b0, red = 0xff3a5a, dk = 0x14283c;
    r.p('hip', 'skirt', 0x1a5a6a, [0, -.24, 0], undefined, [.58, .52, .46]).p('body', 'C', red, [0, .09, 0], undefined, [.4, .15, .33]).pp('body', 'body', 'B', tl, [.08, .32, .19], [0, 0, .42], [.06, .4, .03]);
    hair(r, h, dk, [[.5, 1.55, .72, .3, -1.05, .48, 1.15], [-.6, 1.45, .66, .3, -.8, .46, 1.15], [.97, .65, .25, 0, .06, .34, 2], [-.97, .65, .25, 0, .06, .34, 2]]);
    r.p('head', 'S', dk, [0, h * 1.95, -h * .7], undefined, h * .85).p('head', 'lock', dk, [0, h * 1.1, -h * 1.5], [.7, H, 0], [h * .9, h * 2.4, h * .7]).p('head', 'C', red, [h * .1, h * 2.2, -h * .75], [.4, 0, -1.1], [h * .12, h * 1.6, h * .12]).p('head', 's', tl, [h * .85, h * 2.55, -h * .6], undefined, h * .28, {g: 1});
    r.pp('foreL', 'foreR', 'cuff', 0xf4f0ff, [0, -.1, 0], [Math.PI, 0, 0], [.27, .24, .27]);
    r.p('wep', 'C', dk, [0, 0, -.02], [H, 0, 0], [.065, .34, .065]).p('wep', 'C', 0xffc542, [0, 0, .16], [H, 0, 0], [.19, .04, .19], M).p('wep', 'lock', 0xe4fffa, [0, .02, .82], [H, 0, 0], [.05, 1.35, .14], {m: 1, g: .5});
    return r;
  },
  grimm() {
    const h = .26, r = human({L: .64, T: .56, W: .22, head: h, skin: 0xb8c8b0, cloth: 0x24202e, pants: 0x14121c, boot: 0x100e16, arm: 0x24202e, glove: 0x8aa080, brow: 0x14121c, eye: 0x8aff3a, eyeG: 1.6, frown: -.3, lip: 0x5a6a50}), gr = 0x8aff4a, rb = 0x2c2840;
    r.p('hip', 'skirt', rb, [0, -.28, 0], undefined, [.66, .62, .54]); for (let i = 0; i < 9; i++) { const a = i * .7; r.p('hip', 'lock', rb, [Math.sin(a) * .28, -.56, Math.cos(a) * .23], [0, a, 0], [.18, .3, .06]) }
    r.p('head', 'head', rb, [0, h * 1.12, -h * .28], [-.15, 0, 0], [h * 2.35, h * 2.1, h * 2]).p('head', 'lock', rb, [0, h * 2.1, -h * 1.1], [-2.2, H, 0], [h * .9, h * 1.4, h * .7]).p('head', 'lock', 0xe8ecf0, [h * .5, h * 1.5, h * .75], [.3, 0, -1], [h * .36, h * .9, h * .3]);
    for (let i = -2; i <= 2; i++) r.p('body', 's', 0xe8e0c8, [i * .09, .5 - Math.abs(i) * -.02, .2], undefined, [.08, .09, .06]); r.pp('armL', 'armR', 'S', 0xe8e0c8, [.04, .02, 0], undefined, [.24, .2, .24]).pp('armL', 'armR', 'lock', 0xe8e0c8, [.13, .12, 0], [0, 0, -2.3], [.07, .26, .07]);
    r.cape(rb, .54, 1, {torn: 3, y: .5, z: -.18});
    r.p('wep', 'C', 0x4a3a2a, [0, 0, .15], [H, 0, 0], [.06, 1.4, .06]).p('wep', 't', 0x8a90a0, [0, -.04, .9], [0, H, 0], [.26, .26, 1], M).p('wep', 'b', 0x3a4050, [0, -.22, .9], undefined, [.22, .06, .22], M).p('wep', 'S', gr, [0, -.36, .9], undefined, .2, {g: 2.2, gr: 0}).p('wep', 'b', 0x3a4050, [0, -.5, .9], undefined, [.2, .05, .2], M);
    return r;
  },
  freya() {
    const h = .255, r = human({female: 1, L: .68, T: .54, W: .27, head: h, bulk: 1.05, skin: 0xe8ac84, cloth: 0xf4f0e4, pants: 0xd8b040, boot: 0xd89a18, arm: 0xf4f0e4, glove: 0xffc023, brow: 0xc88a10, eye: 0x2a80e0, frown: -.1}), go = 0xffc023, wh = 0xfff8ea, bl = 0x2a6ae0;
    r.p('body', 'torso', go, [0, .32, .006], undefined, [.54, .34, .4], M).p('body', 'd', bl, [0, .36, .22], undefined, [.11, .15, .07], {g: 1}).p('hip', 'skirt', wh, [0, -.2, 0], undefined, [.6, .42, .48]).p('hip', 'b', bl, [0, -.2, .23], [-.14, 0, 0], [.16, .44, .04]); pauldron(r, go, .34, wh, .02);
    hair(r, h, 0xffe070, [[.55, 1.55, .7, .35, -1, .55, 1.2], [-.55, 1.55, .7, .35, -1, .55, 1.2], [.98, .5, 0, 0, .12, .55, 2.3], [-.98, .5, 0, 0, .12, .55, 2.3], [0, .3, -.95, .35, 0, 1.3, 2.6]]);
    r.p('head', 't', 0xfff2a0, [0, h * 2.55, -h * .4], [H - .25, 0, 0], [h * 1.6, h * 1.6, h * .9], {g: 1.8}).p('head', 't', go, [0, h * 1.4, -h * .06], [H - .2, 0, 0], [h * 1.98, h * 1.9, h], M);
    r.cape(bl, .54, .95, {y: .5, z: -.2});
    r.p('wep', 'C', wh, [0, 0, .25], [H, 0, 0], [.07, 1, .07]).p('wep', 'S', go, [0, 0, .82], undefined, .3, M); for (let i = 0; i < 6; i++) { const a = i * 1.047; r.p('wep', 'lock', 0xfff0b0, [Math.sin(a) * .21, Math.cos(a) * .21, .82], [0, 0, Math.PI - a], [.11, .28, .11], {g: 1}) }
    r.p('off', 'C', bl, [.09, -.08, .05], [0, 0, H], [.62, .08, .62]).p('off', 't', go, [.11, -.08, .05], [0, H, 0], [.62, .62, 1.5], M).p('off', 'S', 0xffe880, [.14, -.08, .05], undefined, [.12, .24, .24], {g: 1});
    return r;
  },
  zara() {
    const h = .25, r = human({female: 1, L: .66, T: .5, W: .24, head: h, bulk: 1.12, skin: 0x8a5438, cloth: 0x7a24c8, pants: 0x2a1440, boot: 0x1c0e2c, arm: 0x8a5438, glove: 0xffb627, hand: 0xffb627, brow: 0x14080c, eye: 0xffa01e, frown: -.3}), pu = 0xb04aff, go = 0xffc023, wh = 0xf6f0ff;
    r.p('body', 'torso', 0x8a5438, [0, .19, .004], undefined, [.45, .18, .38]).p('hip', 'C', go, [0, .08, 0], undefined, [.45, .13, .36], M).p('hip', 'lock', pu, [.05, -.22, .19], [-.12, H, 0], [.17, .48, .06]);
    for (let i = 0; i < 14; i++) { const a = i * .449; r.p('head', 'S', i % 3 ? wh : pu, [Math.sin(a) * h * .72, h * (1.72 + .2 * Math.cos(i * 2)), Math.cos(a) * h * .65 - h * .25], undefined, h * .9) } r.p('head', 'S', wh, [0, h * 2.15, -h * .2], undefined, h * 1.25);
    r.p('head', 't', go, [0, h * 1.38, -h * .08], [H - .15, 0, 0], [h * 1.98, h * 1.9, h * 1.2], M).pp('head', 'head', 't', go, [h * 1.02, h * .35, 0], [0, H, 0], [h * .45, h * .45, h], M);
    for (const b of ['wep', 'off']) r.p(b, 'S', go, [0, 0, .03], undefined, [.27, .29, .31], M).p(b, 't', pu, [0, 0, -.06], undefined, [.27, .29, 1.6], {g: .8}).p(b, 'd', 0xc87aff, [0, 0, .2], undefined, [.13, .13, .06], {g: 2});
    return r;
  },
  // ---------- Gegner ----------
  bones() { // Knochling
    const r = human({L: .52, T: .48, W: .25, head: .21, bone: 0xd9ceb0, eye: 0x62ffb0});
    r.p('head', 'h', 0x6b5a44, [0, .19, -.01], [0, 0, .1], [.44, .34, .44], M).p('head', 't', 0x8a5a30, [0, .19, -.01], [H, .1, 0], [.44, .44, .8], M).p('hip', 'b', 0x5b2f2a, [.02, -.14, .13], [-.1, 0, .08], [.24, .32, .04]).p('armL', 'h', 0x6b5a44, [.02, 0, 0], [0, 0, -.3], [.26, .2, .26], M);
    r.p('wep', 'c', 0x3a2219, [0, 0, 0], [H, 0, 0], [.05, .22, .05]).p('wep', 'b', 0x8a5a30, [0, 0, .11], undefined, [.06, .24, .05], M); blade(r, 'wep', 0x9a9488, .62, .13, .12);
    r.p('off', 'C', 0x5a3c24, [.06, 0, .03], [0, 0, H], [.44, .05, .44]).p('off', 'r', 0x7a7468, [.07, 0, .03], [0, H, 0], [.44, .44, .35], M).p('off', 's', 0x7a7468, [.09, 0, .03], undefined, .15, M);
    return r;
  },
  bowman() { // Gruftschütze
    const r = human({L: .55, T: .48, W: .22, head: .2, bone: 0xc8c6b4, eye: 0xff5a4a}), c = 0x3d4a35;
    r.p('head', 'S', c, [0, .15, -.06], undefined, [.46, .46, .42]).p('head', 'k', c, [0, .12, -.27], [-2, 0, 0], [.3, .34, .28]).p('head', 'S', 0xc8c6b4, [0, .11, .06], undefined, [.33, .3, .32]).pp('head', 'head', 's', 0xff5a4a, [.07, .13, .2], undefined, .065, {g: 2}).p('body', 'Y', c, [0, .34, -.02], undefined, [.54, .3, .34]);
    r.cape(c, .4, .6, {torn: 3, y: .44, z: -.14}); r.p('wep', 'c', 0x5a3c24, [0, 0, .02], undefined, [.05, .24, .05]); for (const s of [1, -1]) r.p('wep', 'c', 0x7a5a38, [0, s * .28, -.04], [s * -.4, 0, 0], [.04, .4, .04]); r.p('wep', 'c', 0xd8d0b8, [0, 0, -.1], undefined, [.01, .9, .01]).p('body', 'c', 0x5a3c24, [.1, .3, -.2], [0, 0, -.4], [.13, .42, .13]);
    return r;
  },
  gob() { // Grubenkobold
    const g = 0x6f8f3a, r = human({L: .32, T: .36, W: .2, A: .22, F: .22, k: .9, head: .23, skin: g, cloth: 0x4a3324, pants: 0x3a281c, boot: 0x4d6428, arm: g, glove: 0x4a3324, eye: 0xffd23a, eyeG: 1.2, brow: 0x3f5220});
    r.pp('head', 'head', 'k', g, [.32, .2, -.03], [0, .3, -1.35], [.16, .42, .07]).p('head', 'k', 0x7d9e44, [0, .14, .28], [1.9, 0, 0], [.1, .24, .1]).pp('head', 'head', 'k', 0xf0e6c8, [.07, .02, .2], undefined, [.035, .1, .035]).p('head', 'h', 0x5b2f2a, [0, .24, -.03], [-.2, 0, 0], [.42, .3, .42]).p('head', 'k', 0x5b2f2a, [0, .4, -.14], [-.9, 0, 0], [.2, .26, .2]);
    r.p('body', 'b', 0x7a5a38, [0, .2, -.2], undefined, [.28, .28, .16]).p('body', 's', 0xd9a441, [.08, .36, -.22], undefined, .09, M).pp('armL', 'armR', 'K', 0x6b5a44, [.03, .03, 0], [0, 0, -.5], [.17, .16, .17], M); blade(r, 'wep', 0xb8b0a0, .36, .1, .04); r.p('wep', 'c', 0x3a2219, [0, 0, 0], [H, 0, 0], [.05, .14, .05]); blade(r, 'off', 0xb8b0a0, .26, .08, .04);
    return r;
  },
  draugr() {
    const s = 0x5f8a93, r = human({L: .62, T: .72, W: .4, A: .38, F: .34, k: 1.5, head: .25, skin: s, cloth: 0x3d3a40, pants: 0x41352c, boot: 0x5a4a3a, arm: s, glove: 0x4a3a2c, eye: 0x8af4ff, eyeG: 2, brow: 0xcfd8d8});
    r.p('body', 'b', 0x565b64, [0, .5, .1], undefined, [.66, .36, .3], M).p('body', 's', 0x6d99a2, [0, .2, .12], undefined, [.6, .42, .4]); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; r.p('body', 'I', i % 2 ? 0x6a5a48 : 0x4d4034, [Math.sin(a) * .42, .72, Math.cos(a) * .2], [a, 0, a], .28) }
    r.p('head', 'k', 0xb8c4c4, [0, -.1, .17], [Math.PI, 0, 0], [.34, .56, .2]).pp('head', 'head', 'k', 0xcfd8d8, [.1, .06, .23], [0, 0, 2.1], [.09, .26, .08]).p('head', 'h', 0x4a4e56, [0, .22, 0], undefined, [.54, .46, .54], M).p('head', 'r', 0x7a5a30, [0, .23, 0], [H, 0, 0], [.54, .54, .4], M); horns(r, 'head', 0xd8ccb0, .23, .3, 0, .5, {rz: -1.2});
    r.p('wep', 'c', 0x4d3826, [0, 0, .25], [H, 0, 0], [.08, 1.35, .08]).p('wep', 'b', 0x5d6470, [0, 0, .85], undefined, [.3, .56, .32], M).p('wep', 'r', 0x7a5a30, [0, .17, .85], [H, 0, 0], [.4, .4, .5], M).p('wep', 'r', 0x7a5a30, [0, -.17, .85], [H, 0, 0], [.4, .4, .5], M).p('wep', 'd', 0x8af4ff, [0, 0, 1.02], undefined, [.16, .2, .06], {g: 1.6});
    return r;
  },
  cult() { // Hexkultist
    const r = human({L: .58, T: .54, W: .24, head: .2, skin: 0x2a1a2e, cloth: 0x4b1f5c, pants: 0x1d1024, boot: 0x1d1024, arm: 0x5f2a73, glove: 0x2a1a2e, eye: 0xff4fd0, eyeG: 2}), go = 0xc99b3f;
    r.p('hip', 'Y', 0x3a1748, [0, -.22, 0], [Math.PI, 0, 0], [.6, .66, .5]).p('hip', 'b', go, [0, -.18, .22], [-.12, 0, 0], [.12, .55, .03]).p('head', 'k', 0x4b1f5c, [0, .32, -.05], [-.25, 0, 0], [.5, .7, .5]).p('head', 'S', 0x3a1748, [0, .13, -.05], undefined, [.48, .46, .44]).p('head', 'b', 0xe8dcc0, [0, .12, .17], undefined, [.24, .32, .1]).pp('head', 'head', 's', 0xff4fd0, [.06, .16, .22], undefined, [.07, .04, .05], {g: 2.4}).p('head', 'p', go, [0, .32, .2], undefined, [.08, .16, .04], M);
    horns(r, 'head', 0x2a1a2e, .16, .24, 0, .34, {rz: -.9}); r.pp('foreL', 'foreR', 'Y', 0x4b1f5c, [0, -.12, 0], [Math.PI, 0, 0], [.28, .26, .24]).p('body', 't', go, [0, .46, .02], [H, .0, 0], [.5, .36, 1], M).p('body', 'd', 0xff4fd0, [0, .3, .2], undefined, [.09, .13, .06], {g: 1.8});
    r.p('wep', 'c', 0x2a1a12, [0, 0, .1], [H, 0, 0], [.045, 1.2, .045]).p('wep', 'R', go, [0, 0, .85], [0, H, 0], [.34, .34, 1.2], M).p('wep', 'I', 0xff4fd0, [0, 0, .85], undefined, .17, {g: 2});
    return r;
  },
  mush() { // Bombenpilz
    const r = new Rig('mush'); r.bone('hip', null, [0, .2, 0]).bone('body', 'hip', [0, 0, 0]).bone('head', 'body', [0, .4, 0]).bone('legL', 'hip', [.14, .02, 0]).bone('legR', 'hip', [-.14, .02, 0]).bone('armL', 'body', [.24, .24, .02]).bone('armR', 'body', [-.24, .24, .02]);
    r.p('body', 'y', 0xd8c9a8, [0, .2, 0], undefined, [.5, .5, .5]).p('head', 'h', 0x8a2f7a, [0, 0, 0], undefined, [1.02, .86, 1.02]).p('head', 'C', 0xe6c9d8, [0, -.01, 0], undefined, [.98, .07, .98]).p('head', 'r', 0x6d2062, [0, .01, 0], [H, 0, 0], [.98, .98, .5]);
    for (let i = 0; i < 8; i++) { const a = i * 2.4, u = .25 + (i % 3) * .11; r.p('head', 's', 0xffa8f0, [Math.sin(a) * u, .42 - u * u * 1.35, Math.cos(a) * u], undefined, [.17, .1, .17], {g: .9}) }
    r.pp('body', 'body', 's', 0x1a1016, [.1, .27, .2], undefined, [.1, .13, .06]).pp('body', 'body', 's', 0xffe23a, [.1, .27, .225], undefined, .055, {g: 2}).p('body', 's', 0x1a1016, [0, .13, .22], undefined, [.2, .08, .06]); for (let i = -1; i < 2; i++) r.p('body', 'K', 0xf0e6c8, [i * .055, .15, .245], [Math.PI, 0, 0], [.04, .06, .03]);
    r.pp('legL', 'legR', 'b', 0xa8946e, [0, -.12, .03], undefined, [.16, .18, .24]).pp('armL', 'armR', 'y', 0xc8b590, [.05, -.08, 0], [0, 0, .5], [.12, .26, .12]).pp('armL', 'armR', 's', 0x6fdc5a, [.12, -.2, 0], undefined, .11, {g: .6}); return r;
  },
  wolf() {
    const r = quad({c: 0x9fb4c4, d: 0x5f7486, l: .95, h: .62, w: .34}); r.p('head', 'b', 0xb8cbd8, [0, .02, .2], undefined, [.3, .28, .34]).p('head', 'b', 0x8399ab, [0, -.05, .46], undefined, [.17, .15, .3]).p('head', 's', 0x1a2028, [0, 0, .61], undefined, .08).pp('head', 'head', 'p', 0x5f7486, [.11, .24, .12], [-.2, .785, 0], [.12, .26, .08]).pp('head', 'head', 's', 0x6ff0ff, [.1, .07, .36], undefined, .07, {g: 2.2});
    r.p('jaw', 'b', 0x5f7486, [0, -.02, .12], undefined, [.13, .06, .26]).pp('jaw', 'jaw', 'K', 0xffffff, [.045, .05, .2], undefined, [.035, .1, .035]); for (let i = 0; i < 7; i++) r.p('body', 'p', i % 2 ? 0xd4f2ff : 0x7fd0f0, [(i % 2 - .5) * .12, .24 + (i < 4 ? .07 : 0), .42 - i * .15], [-.6, 0, (i % 2 - .5) * -.5], [.12, .36 - i * .02, .12], {g: .25});
    for (let i = 0; i < 7; i++) { const a = i / 7 * 6.28; r.p('body', 'K', 0xc6d6e2, [Math.sin(a) * .2, .02 + Math.cos(a) * .2, .5], [1.9 + Math.cos(a) * .5, 0, -Math.sin(a) * .6], [.2, .36, .16]) } return r;
  },
  whelp() { return dragon({c: 0xc24a1e, d: 0x7a2416, b: 0xf0b060, s: .5, eye: 0xffe23a, mem: 0xff8a2a, small: 1}) },
  spid() { return spider({c: 0x8a4aa8, d: 0x5a3078, g: 0x8affc0, s: .42}) },
  // ---------- Bosse ----------
  king() { // Hrodvar, der Knochenkönig
    const B = 0xd8caa0, st = 0x3d4252, go = 0xe0a83a, gl = 0x5affc0, r = human({L: .8, T: .82, W: .44, A: .42, F: .38, k: 1.55, head: .3, bone: B, eye: gl});
    r.p('body', 'Y', st, [0, .6, -.02], undefined, [1.02, .5, .56], M).p('body', 't', go, [0, .84, -.02], [H, 0, 0], [.95, .54, 1.4], M).p('body', 'I', gl, [0, .42, .02], undefined, .3, {g: 1.9}).p('body', 'b', go, [0, .68, .28], undefined, [.2, .24, .06], M).p('body', 's', B, [0, .69, .33], undefined, [.13, .15, .08]);
    r.pp('armL', 'armR', 'h', st, [.06, 0, 0], [0, 0, -.3], [.56, .46, .58], M).pp('armL', 'armR', 'r', go, [.06, 0, 0], [H, .3, 0], [.56, .58, .5], M); for (let i = 0; i < 3; i++) r.pp('armL', 'armR', 'p', B, [.13 + i * .06, .24 - i * .08, -.12 + i * .12], [i * .3 - .3, 0, -.4 - i * .25], [.11, .44, .11]);
    r.pp('foreL', 'foreR', 'Y', st, [0, -.17, 0], undefined, [.27, .34, .27], M).pp('foreL', 'foreR', 't', go, [0, -.03, 0], [H, 0, 0], [.27, .27, .9], M).pp('shinL', 'shinR', 'Y', st, [0, -.16, .02], undefined, [.29, .4, .29], M).pp('shinL', 'shinR', 'd', go, [0, .04, .15], undefined, [.2, .25, .12], M);
    r.p('hip', 'c', 0x2a1a12, [0, .1, 0], undefined, [.72, .13, .46]).p('hip', 's', go, [0, .1, .23], undefined, [.22, .22, .1], M).p('hip', 'b', 0x5c1f3a, [0, -.28, .22], [-.1, 0, 0], [.32, .7, .05]).pp('hip', 'hip', 'b', st, [.33, -.14, 0], [0, 0, .22], [.1, .42, .4], M); for (const x of [-.24, .24]) r.p('hip', 's', B, [x, -.03, .26], undefined, [.14, .15, .12]).p('hip', 's', 0x120c10, [x, -.02, .32], undefined, [.08, .05, .04]);
    // Krone mit Kristallen
    r.p('head', 'C', go, [0, .39, -.01], undefined, [.52, .13, .54], M); for (let i = 0; i < 9; i++) { const a = i / 9 * 6.283; r.p('head', 'p', go, [Math.sin(a) * .25, .57 + (i % 3 === 0) * .05, Math.cos(a) * .26 - .01], [Math.cos(a) * .2, a, -Math.sin(a) * .2], [.13, .3 + (i % 3 === 0) * .12, .06], M); if (i % 3 === 0) r.p('head', 'd', gl, [Math.sin(a) * .275, .42, Math.cos(a) * .285], undefined, .11, {g: 1.8}) }
    r.p('head', 'k', 0xcfc6b0, [0, -.14, .2], [Math.PI, 0, 0], [.3, .46, .16]); r.cape(0x6b1f3f, 1, 1.5, {torn: 4, y: .8, z: -.32}); for (let i = 0; i < 9; i++) r.p('body', 'I', i % 2 ? 0xd8d0c0 : 0x3a3230, [(i - 4) * .125, .84 - Math.abs(i - 4) * .025, -.28], [i, i, 0], .23);
    r.p('wep', 'c', 0x2a1a12, [0, 0, -.05], [H, 0, 0], [.09, .55, .09]).p('wep', 's', gl, [0, 0, -.36], undefined, .17, {g: 1.4}).p('wep', 'b', go, [0, 0, .24], undefined, [.12, .8, .13], M).pp('wep', 'wep', 's', B, [.0, .0, .28], undefined, [.24, .24, .24]);
    r.p('wep', 'q', 0x8d97ac, [0, 0, 1.12], [H, 0, 0], [.1, 1.65, .42], {m: 1, gr: 0}).p('wep', 'p', 0x8d97ac, [0, 0, 2.12], [H, 0, 0], [.1, .36, .42], {m: 1, gr: 0}); for (let i = 0; i < 6; i++) r.p('wep', 'B', gl, [0, .0, .5 + i * .24], [i % 2 ? .785 : -.785, 0, 0], [.12, .05, .17], {g: 1.8}).p('wep', 'p', 0x6d7488, [0, (i % 2 ? .22 : -.22), .55 + i * .24], [i % 2 ? .3 : Math.PI - .3, 0, 0], [.08, .16, .1], M);
    return r;
  },
  frost() { // Thrymgar Frostbart
    const s = 0x6fa3c8, ice = 0xa8ecff, r = human({L: .7, T: .95, W: .56, A: .5, F: .46, k: 2.2, head: .32, skin: s, cloth: 0x4e7fa6, pants: 0x4a3a30, boot: 0x5f4b3a, arm: s, glove: 0x5a4636, eye: 0xd8fbff, eyeG: 2.2, brow: 0xe8f6ff});
    r.p('body', 's', 0x7fb2d4, [0, .28, .14], undefined, [.98, .72, .72]).pp('body', 'body', 's', 0x7fb2d4, [.22, .7, .16], undefined, [.52, .4, .4]).p('body', 'B', 0x4a3222, [0, .48, .16], [0, 0, .7], [.14, 1.2, .52]).p('body', 'r', 0xb9c4cc, [.03, .5, .45], undefined, [.3, .3, .5], M);
    for (let i = 0; i < 5; i++) r.p('body', 'B', ice, [.25 - i * .02, .3 + i * .085, .5 - i * .02], [0, 0, i % 2 ? .6 : -.6], [.04, .12, .05], {g: 1.1});
    for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283; r.p('body', 'I', [0xe8ecec, 0xb8b4ac, 0x8d8880][i % 3], [Math.sin(a) * .58, .95 - Math.cos(a) * .04, Math.cos(a) * .32], [a, a, 0], .38) }
    // Eisbart
    for (let i = -3; i <= 3; i++) r.p('head', 'p', i % 2 ? ice : 0xe8f6ff, [i * .085, -.12 - (3 - Math.abs(i)) * .07, .24 - Math.abs(i) * .03], [Math.PI, .4, i * .07], [.17, .5 + (3 - Math.abs(i)) * .13, .15], {g: .22}); r.pp('head', 'head', 'p', 0xe8f6ff, [.14, .1, .31], [0, 0, 2], [.12, .36, .1]);
    r.p('head', 'h', 0x4b5a68, [0, .3, -.01], undefined, [.68, .5, .68], M).p('head', 'r', 0xc99b3f, [0, .3, -.01], [H, 0, 0], [.68, .68, .55], M).p('head', 'd', ice, [0, .4, .33], undefined, [.16, .24, .1], {g: 1.7}); horns(r, 'head', 0xe6dcc4, .3, .4, 0, .85, {rz: -1.15});
    for (let i = 0; i < 5; i++) r.pp('armL', 'armR', 'p', i % 2 ? 0x7fd4f4 : ice, [.05 + i * .06, .3 - i * .05, -.14 + (i % 3) * .13], [i * .2 - .3, 0, -.25 - i * .22], [.2, .62 - i * .05, .2], {g: .3});
    r.pp('foreL', 'foreR', 'c', 0x4b5a68, [0, -.2, 0], undefined, [.33, .22, .33], M).pp('foreL', 'foreR', 'r', 0xc99b3f, [0, -.1, 0], [H, 0, 0], [.33, .33, .4], M); for (let i = 0; i < 9; i++) { const a = i / 9 * 6.283; r.p('hip', 'K', i % 2 ? 0xb8b4ac : 0x8d7a64, [Math.sin(a) * .42, -.16, Math.cos(a) * .33], [Math.PI, a, 0], [.34, .56, .16]) }
    r.p('wep', 'c', 0x4d3826, [0, 0, .4], [H, 0, 0], [.13, 2.1, .13]).p('wep', 'I', 0x7fd4f4, [0, 0, 1.4], [.4, 0, 0], [.74, 1.05, .74], {g: .3}).p('wep', 'r', 0x4b5a68, [0, 0, 1.4], [H, 0, 0], [.86, .86, .7], M); for (let i = 0; i < 6; i++) r.p('wep', 'p', ice, [Math.sin(i) * .15, (i % 2 ? .55 : -.55), 1.4 + Math.cos(i * 2) * .2], [i % 2 ? .2 : Math.PI - .2, i, 0], [.24, .5, .24], {g: .45});
    return r;
  },
  weaver() { return spider({c: 0x8a44b0, d: 0x4c2470, g: 0x5affd0, s: 1.25, boss: 1}) },
  wyrm() { return dragon({c: 0x8f1f1a, d: 0x3a1216, b: 0xe0913a, s: 1.35, eye: 0xffe23a, mem: 0xc2381c}) },
  golem() { // Ymrak, Herz des Turms
    const r = new Rig('golem'), st = 0x4b4568, s2 = 0x37325a, go = 0xe8b64a, gl = 0x9a7bff; r.bone('hip', null, [0, 1.15, 0]).bone('body', 'hip', [0, .1, 0]).bone('head', 'body', [0, 1.15, .1]).bone('armL', 'body', [.95, .75, 0]).bone('foreL', 'armL', [.05, -.62, 0]).bone('armR', 'body', [-.95, .75, 0]).bone('foreR', 'armR', [-.05, -.62, 0]).bone('ring', 'body', [0, .5, 0]).bone('core', 'body', [0, .5, .12]);
    r.p('core', 'I', 0xffd27a, [0, 0, 0], undefined, .52, {g: 2.2}).p('core', 'R', go, [0, 0, 0], [.5, 0, 0], [.8, .8, 1.4], M).p('core', 'R', go, [0, 0, 0], [0, 1.1, .4], [.92, .92, 1.4], M);
    r.p('body', 'I', st, [0, .98, -.12], [.3, .2, 0], [1.5, .6, .95]).p('body', 'I', s2, [0, .1, -.12], [0, .6, 0], [.95, .5, .8]).pp('body', 'body', 'I', st, [.52, .52, -.14], [.4, .3, .5], [.55, 1.05, .8]).p('body', 'I', s2, [0, .5, -.42], [1, 0, 0], [1, 1, .5]); r.pp('body', 'body', 'B', go, [.45, .82, .3], [0, .2, .5], [.06, .4, .06], M).pp('body', 'body', 'B', gl, [.55, .4, .27], [0, .3, -.3], [.05, .4, .05], {g: 1.8});
    r.p('hip', 'K', s2, [0, -.42, -.05], [Math.PI, .3, 0], [.85, .95, .75]).p('hip', 'd', gl, [0, -.95, -.05], undefined, [.2, .42, .2], {g: 1.5}); for (let i = 0; i < 5; i++) r.p('hip', 'i', st, [Math.sin(i * 1.26) * .5, -.55 - (i % 2) * .2, Math.cos(i * 1.26) * .45], [i, i, i], .24);
    r.p('head', 'b', st, [0, .2, 0], undefined, [.6, .56, .55]).p('head', 'b', s2, [0, .46, -.02], undefined, [.7, .14, .66]).p('head', 'b', 0x120c1e, [0, .22, .26], undefined, [.46, .16, .1]).pp('head', 'head', 's', 0xffd27a, [.12, .22, .32], undefined, [.13, .08, .06], {g: 2.6}).p('head', 'b', go, [0, .04, .28], undefined, [.36, .07, .05], M); for (let i = 0; i < 5; i++) r.p('head', 'p', i % 2 ? go : gl, [(i - 2) * .15, .68 + (2 - Math.abs(i - 2)) * .11, -.05], [0, .785, (2 - i) * .16], [.15, .45 + (2 - Math.abs(i - 2)) * .16, .15], i % 2 ? M : {g: 1.1});
    r.pp('armL', 'armR', 'I', st, [.08, .05, 0], [.3, .5, .2], [.74, .68, .74]).pp('armL', 'armR', 'I', s2, [.08, -.38, 0], [1, .4, 0], [.4, .5, .4]).pp('armL', 'armR', 'd', gl, [.16, .4, 0], undefined, [.2, .5, .2], {g: 1.3}).pp('armL', 'armR', 'R', go, [.08, .05, 0], [H, .2, 0], [.86, .86, 1.8], M);
    r.pp('foreL', 'foreR', 'I', st, [0, -.32, .05], [.2, .8, 0], [.68, .82, .7]).pp('foreL', 'foreR', 'b', s2, [0, -.78, .1], undefined, [.6, .36, .62]).pp('foreL', 'foreR', 'R', gl, [0, -.52, .07], [H, 0, 0], [.78, .78, 2], {g: 1.5}); for (let i = -1; i < 2; i++) r.pp('foreL', 'foreR', 'b', st, [i * .19, -.98, .2], undefined, [.17, .26, .2]);
    for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283; r.p('ring', 'b', i % 2 ? st : s2, [Math.sin(a) * 1.75, (i % 2) * .16, Math.cos(a) * 1.75], [.1, a, .1], [.34, .52, .16]).p('ring', 'B', i % 2 ? 0xffd27a : gl, [Math.sin(a) * 1.85, (i % 2) * .16, Math.cos(a) * 1.85], [.785, a, 0], [.06, .2, .04], {g: 2}) }
    return r;
  },
  // ---------- Dinge ----------
  chest() { const r = new Rig('chest'), go = 0xe0a83a; r.bone('hip', null, [0, 0, 0]).bone('lid', 'hip', [0, .46, -.32]); r.p('hip', 'b', 0x6b3a1e, [0, .23, 0], undefined, [1.05, .46, .66]).p('hip', 'B', 0xffd76a, [0, .45, 0], undefined, [.94, .02, .55], {g: 1.5, gr: 0}); for (const x of [-.4, .4]) r.p('hip', 'b', go, [x, .23, 0], undefined, [.12, .49, .7], M).p('lid', 'C', go, [x, .0, .32], [0, 0, H], [.7, .12, .7], M);
    r.p('lid', 'C', 0x7a4424, [0, 0, .32], [0, 0, H], [.64, 1.03, .64]).p('hip', 'b', go, [0, .4, .34], undefined, [.2, .24, .07], M).p('hip', 'd', 0x57e6ff, [0, .4, .38], undefined, .11, {g: 1.8}); for (let i = 0; i < 6; i++) r.p('hip', 'i', [0xffd76a, 0x57e6ff, 0xff6ad0][i % 3], [(i - 2.5) * .14, .48, (i % 2 - .5) * .2], [i, i, 0], .15, {g: .7}); return r },
  turret() { const r = new Rig('turret'), br = 0xd79a3a; r.bone('hip', null, [0, .32, 0]).bone('head', 'hip', [0, .3, 0]); for (let i = 0; i < 3; i++) { const a = i * 2.094; r.p('hip', 'c', 0x5c3519, [Math.sin(a) * .25, -.1, Math.cos(a) * .25], [Math.cos(a) * -.6, 0, Math.sin(a) * .6], [.08, .52, .08]) }
    r.p('hip', 'C', 0x6f7780, [0, .12, 0], undefined, [.36, .16, .36], M).p('head', 'S', br, [0, .12, 0], undefined, [.6, .55, .6], M).p('head', 'r', 0x5c3519, [0, .12, 0], [H, 0, 0], [.62, .62, .5]).pp('head', 'head', 'c', 0x6f7780, [.13, .16, .38], [H, 0, 0], [.13, .5, .13], M).pp('head', 'head', 'Y', br, [.13, .16, .64], [H, 0, 0], [.2, .12, .2], M).p('head', 's', 0x57e6ff, [0, .3, .2], undefined, .17, {g: 1.8}).p('head', 'c', 0x6f7780, [0, .46, -.1], undefined, [.1, .3, .1], M).p('head', 'h', 0xff8a2a, [0, .6, -.1], undefined, [.16, .1, .16], {g: 1.5}); return r },
};

function quad({c, d, l, h, w}) {
  const r = new Rig('quad'); r.bone('hip', null, [0, h, 0]).bone('body', 'hip', [0, 0, 0]).bone('head', 'body', [0, .16, l * .56]).bone('jaw', 'head', [0, -.13, .3]).bone('tail', 'body', [0, .05, -l * .5]).bone('tail2', 'tail', [0, -.02, -.3]);
  for (const [n, x, z] of [['fL', w * .42, l * .32], ['fR', -w * .42, l * .32], ['bL', w * .42, -l * .36], ['bR', -w * .42, -l * .36]]) { r.bone(n, 'hip', [x, -.02, z]); r.p(n, 'y', c, [0, -h * .22, 0], [Math.PI, 0, 0], [.19, h * .5, .24]).p(n, 'c', d, [0, -h * .66, -.02], undefined, [.09, h * .5, .1]).p(n, 'b', d, [0, -h * .92, .04], undefined, [.15, .1, .21]) }
  r.p('body', 'I', c, [0, .06, l * .22], undefined, [w * 1.35, .56, l * .7]).p('body', 'I', d, [0, .03, -l * .24], undefined, [w * 1.05, .44, l * .6]).p('tail', 'k', c, [0, 0, -.16], [-1.75, 0, 0], [.18, .42, .18]).p('tail2', 'k', d, [0, 0, -.1], [-1.6, 0, 0], [.2, .44, .2]); return r;
}

function spider({c, d, g, s, boss}) {
  const r = new Rig('spider'), P = (b, geo, col, p, ro, sc, o) => r.p(b, geo, col, p.map(x => x * s), ro, (typeof sc === 'number' ? [sc, sc, sc] : sc).map(x => x * s), o);
  r.bone('hip', null, [0, .75 * s, 0]).bone('body', 'hip', [0, 0, 0]).bone('head', 'body', [0, .05 * s, .52 * s]).bone('abd', 'body', [0, .1 * s, -.4 * s]);
  P('body', 'I', c, [0, 0, 0], undefined, [1, .62, 1.1]); P('abd', 'S', d, [0, .32, -.7], [.25, 0, 0], [1.45, 1.2, 1.75]); P('head', 'I', c, [0, .02, .14], undefined, [.72, .52, .6]);
  for (let i = 0; i < 7; i++) { const x = (i - 3) * .19; P('abd', 'd', g, [x, .9 - Math.abs(x) * .55, -.72 + Math.cos(i * 2) * .32], undefined, [.17, .14, .3], {g: 1.4}) }
  for (let i = 0; i < 3; i++) for (const x of [-1, 1]) P('head', 's', i ? g : 0xff5a8a, [x * (.1 + i * .1), .1 + i * .06, .4 - i * .06], undefined, .15 - i * .03, {g: 2});
  for (const x of [-1, 1]) { P('head', 'k', 0x1a0f22, [x * .14, -.24, .4], [Math.PI - .35, 0, x * .15], [.13, .42, .13]); P('head', 's', c, [x * .14, -.04, .38], undefined, [.24, .28, .24]) }
  if (boss) { // Königinnenkrone, Rückenstacheln, Oberkörper-Panzer, Seidenschleier
    for (let i = 0; i < 7; i++) { const a = (i - 3) * .3; P('head', 'p', i % 2 ? 0xd9b25a : g, [Math.sin(a) * .32, .4 + Math.cos(a) * .12, .08], [-.35, 0, -a], [.11, .55 + (i === 3) * .3, .09], i % 2 ? M : {g: 1.1}) }
    for (let i = 0; i < 9; i++) { const a = i * .7; P('abd', 'p', 0x7d3f96, [Math.sin(a) * .55, .72 - (i % 3) * .1, -.72 + Math.cos(a) * .6], [Math.cos(a) * .5, 0, -Math.sin(a) * .7], [.17, .56, .17]) }
    for (let i = 0; i < 6; i++) P('body', 'K', i % 2 ? 0x7d3f96 : 0xd9b25a, [(i - 2.5) * .17, .33, .05], [-.7, 0, (2.5 - i) * .2], [.2, .42, .1], i % 2 ? {} : M);
    P('abd', 'd', 0xff5a8a, [0, .5, .17], undefined, [.32, .44, .14], {g: 1.6}); for (let i = 0; i < 8; i++) P('abd', 'k', 0xcfc6e6, [(i - 3.5) * .17, -.28 - (i % 2) * .1, -.75], [Math.PI, 0, 0], [.1, .55, .1]);
  }
  for (let i = 0; i < 4; i++) for (const sd of [1, -1]) { const n = 'l' + i + (sd > 0 ? 'L' : 'R'), a = .95 - i * .62; r.bone(n, 'hip', [sd * .4 * s, .05 * s, (.32 - i * .22) * s]); const dx = sd * Math.cos(a), dz = Math.sin(a), ry = -Math.atan2(dz, dx), at = (len, y) => [dx * len, y, dz * len];
    P(n, 'c', c, at(.4, .33), [0, ry, -.86], [.15, 1.05, .15]); P(n, 's', boss ? 0xd9b25a : g, at(.8, .68), undefined, .22, boss ? M : {g: .5}); P(n, 'y', d, at(1.08, .1), [0, ry, .45], [.13, 1.3, .13]); P(n, 'k', 0x1a0f22, at(1.42, -.62), [Math.PI, 0, 0], [.1, .34, .1]); if (boss) P(n, 'p', g, at(.92, .9), [0, ry, -.5], [.1, .42, .1], {g: .9}) }
  return r;
}

function dragon({c, d, b, s, eye, mem, small}) {
  const r = new Rig('dragon'), P = (bo, geo, col, p, ro, sc, o) => r.p(bo, geo, col, p.map(x => x * s), ro, (typeof sc === 'number' ? [sc, sc, sc] : sc).map(x => x * s), o), Bn = (n, p, q) => r.bone(n, p, q.map(x => x * s));
  Bn('hip', null, [0, small ? 1.6 : 1.05, 0]); Bn('body', 'hip', [0, 0, 0]); Bn('n1', 'body', [0, .28, .62]); Bn('n2', 'n1', [0, .36, .3]); Bn('head', 'n2', [0, .34, .26]); Bn('jaw', 'head', [0, -.08, .18]); Bn('tail', 'body', [0, 0, -.75]); Bn('tail2', 'tail', [0, -.1, -.62]); Bn('tail3', 'tail2', [0, -.05, -.6]);
  P('body', 'S', c, [0, 0, .18], undefined, [1, .98, 1.3]); P('body', 'S', c, [0, -.05, -.4], undefined, [.82, .78, 1.1]); for (let i = 0; i < 6; i++) P('body', 'b', b, [0, -.38 + Math.abs(i - 2.5) * .045, .7 - i * .24], [i * .12 - .35, 0, 0], [.62, .15, .22]);
  P('n1', 'c', c, [0, .16, .14], [.7, 0, 0], [.5, .56, .52]); P('n1', 'b', b, [0, .1, .36], [.7, 0, 0], [.3, .46, .12]); P('n2', 'c', c, [0, .15, .12], [.65, 0, 0], [.4, .52, .42]); P('n2', 'b', b, [0, .1, .3], [.65, 0, 0], [.24, .42, .1]);
  P('head', 'b', c, [0, .08, .12], undefined, [.52, .42, .5]); P('head', 'b', c, [0, .04, .52], [.08, 0, 0], [.36, .26, .55]); P('head', 'b', d, [0, .19, .45], [.12, 0, 0], [.14, .1, .6]); P('jaw', 'b', d, [0, -.08, .26], undefined, [.32, .13, .62]); P('jaw', 'b', 0xff6a14, [0, .0, .2], undefined, [.2, .05, .45], {g: 1.4});
  for (const x of [-1, 1]) { P('head', 's', eye, [x * .22, .16, .27], undefined, [.1, .1, .15], {g: 2.4}); P('head', 'b', d, [x * .2, .25, .27], [.2, 0, x * -.35], [.2, .08, .3]); P('head', 's', 0x120808, [x * .1, .13, .79], undefined, .07); P('head', 'K', d, [x * .28, -.03, -.02], [-1.9, 0, x * -.5], [.14, .42, .1]);
    P('head', 'horn', 0xe6d8b8, [x * .15, .26, -.03], [-1.05, x > 0 ? .3 : Math.PI - .3, x * -.12], [x > 0 ? .17 : .17, small ? .5 : .85, .17], {gr: .5}); for (let i = 0; i < 4; i++) { P('head', 'K', 0xf6ecd2, [x * .14, -.1, .36 + i * .12], [Math.PI, 0, 0], [.055, .13, .055]); P('jaw', 'K', 0xf6ecd2, [x * .11, .02, .2 + i * .11], undefined, [.05, .11, .05]) } }
  if (!small) for (let i = 0; i < 5; i++) P('head', 'p', 0xe6d8b8, [(i - 2) * .1, .33, -.02 - Math.abs(i - 2) * .02], [-.9, 0, (2 - i) * .25], [.07, .28, .07]);
  // Rückenkamm
  for (let i = 0; i < 7; i++) P('body', 'p', i % 2 ? d : b, [0, .54 - Math.abs(i - 1.5) * .045, .55 - i * .24], [-.55, 0, 0], [.09, .4 - Math.abs(i - 2) * .035, .26]); P('n1', 'p', d, [0, .4, -.04], [-.7, 0, 0], [.08, .34, .2]); P('n2', 'p', b, [0, .36, -.08], [-.7, 0, 0], [.08, .32, .2]);
  P('tail', 'y', c, [0, -.03, -.3], [-1.45, 0, 0], [.56, .74, .54]); P('tail2', 'y', c, [0, 0, -.28], [-1.55, 0, 0], [.4, .7, .38]); P('tail3', 'y', c, [0, 0, -.26], [-1.6, 0, 0], [.27, .66, .25]); for (const n of ['tail', 'tail2', 'tail3']) for (let i = 0; i < 2; i++) P(n, 'p', d, [0, n === 'tail' ? .3 : .22, -.12 - i * .28], [-.7, 0, 0], [.07, .28, .17]); P('tail3', 'p', b, [0, .02, -.72], [-1.6, 0, 0], [.46, .5, .1]);
  for (const sd of [1, -1]) { const L = sd > 0 ? 'L' : 'R';
    for (const [n, z, k] of [['f', .42, .88], ['b', -.55, 1.1]]) { Bn(n + L, 'hip', [sd * .42, -.08, z]); P(n + L, 'S', c, [sd * .05, -.18, 0], undefined, [.36 * k, .66 * k, .5 * k]); P(n + L, 'c', c, [sd * .06, -.6, .02], [.2, 0, 0], [.2, .48, .22]); P(n + L, 'b', d, [sd * .06, -.9, .12], undefined, [.32, .16, .42]); for (let i = -1; i < 2; i++) P(n + L, 'K', 0xe6d8b8, [sd * .06 + i * .1, -.92, .36], [1.7, 0, 0], [.07, .2, .07]) }
    // Flügel mit zwei Gelenken
    const w = 'wing' + L, w2 = w + '2', A = [1.05, .42, .1], pr = (bo, pts, tr) => r.b.poly(pts.map(p => [p[0] * sd * s, p[1] * s, p[2] * s]), tr, mem, {g: .16, shade: i => i % 2 ? .62 : 1}, r.ix[bo], r.bones[r.ix[bo]].w), bon = (bo, p, q, t) => { const V = new Vector3((q[0] - p[0]) * sd, q[1] - p[1], q[2] - p[2]), len = V.length(); P(bo, 'y', d, p.map((a, i) => (a + q[i]) / 2 * (i ? 1 : sd)), new Quaternion().setFromUnitVectors(new Vector3(0, 1, 0), V.normalize()), [t, len, t]) };
    Bn(w, 'body', [sd * .34, .38, .25]); Bn(w2, w, [sd * A[0], A[1], A[2]]);
    pr(w, [[0, 0, 0], A, [1.0, .2, -.75], [.45, .05, -.95], [0, -.05, -.6]], [[0, 1, 2], [0, 2, 3], [0, 3, 4]]); bon(w, [0, 0, 0], A, .15);
    const f = [[1.35, .1, -.05], [1.15, -.05, -.65], [.6, -.12, -1.05], [-.05, -.22, -.85]]; pr(w2, [[0, 0, 0], ...f], [[0, 1, 2], [0, 2, 3], [0, 3, 4]]); f.slice(0, 3).forEach((p, i) => bon(w2, [0, 0, 0], p, .09 - i * .015)); P(w2, 'p', 0xe6d8b8, [0, .1, .1], [.8, 0, 0], [.1, .32, .1]);
  }
  return r;
}

Object.assign(DEF, beasts({human, quad, spider, dragon, blade, horns, pauldron}));
const cache = {};
// Skins färben Kleidung und Rüstung um; Haut, Weiß (Augen) und Leuchtteile bleiben erkennbar
const hsl = {}, tone = (c, o) => { c.getHSL(hsl, 'srgb'); return {...hsl, skin: hsl.h > .025 && hsl.h < .11 && hsl.l > .42 && hsl.l < .86 && !o.m} };
const SKIN = [null,
  (c, o) => { const t = tone(c, o); if (t.skin || t.l > .93) return o; if (o.g) c.setHSL(.12, 1, .6, 'srgb'); else if (t.l < .3) c.setHSL(.68, .35, .12, 'srgb'); else c.setHSL(.115, .95, .3 + t.l * .42, 'srgb'); return t.l < .3 ? o : {...o, m: 1} },
  (c, o) => { const t = tone(c, o); if (t.skin) return o; if (o.g) { c.setHSL(.52, 1, .65, 'srgb'); return o } if (o.m || t.l > .75) { c.setHSL(.55, .9, .82, 'srgb'); return {...o, g: .35} } if (t.l < .34) { c.setHSL(.74, .7, .13, 'srgb'); return o } c.setHSL(.78 + (t.h % .5) * .3, .85, .3 + t.l * .35, 'srgb'); return {...o, g: .18} }];
for (const [k, hs] of [['c0', [.075, .5, 1]], ['c1', [.6, .25, 1.9]], ['c2', [.115, .9, 1.7]], ['c3', [.76, .75, 1.3]]]) SKIN[k] = (c, o) => { if (o.g || o.m) return o; tone(c, o); c.setHSL(hs[0], hs[1], Math.min(.8, hsl.l * hs[2]), 'srgb'); return k === 'c2' ? {...o, m: 1} : o };
export const rig = n => { if (cache[n]) return cache[n]; const [id, sk] = n.split('~'); Batch.tint = SKIN[sk] || null; try { return cache[n] = DEF[id]().done() } finally { Batch.tint = null } };

// ---------- Animation ----------
const S = Math.sin, C = Math.cos, lerp = (a, b, t) => a + (b - a) * t, ease = t => t * t * (3 - 2 * t);
// a: {spd 0..1, atk 0..1 (Fortschritt, <0 aus), kind, wind, down 0..1, t, vy}
export function animate(m, a, dt) {
  const B = m.B, t = a.t + m.ph; m.w = (m.w || 0) + dt * (5 + 6 * a.spd); const w = m.w, sp = a.spd, at = a.atk;
  const rx = (b, x, y = 0, z = 0) => { if (B[b]) B[b].rotation.set(x, y, z) };
  if (m.kind === 'human') {
    const st = S(w) * .85 * sp; rx('legL', st); rx('legR', -st); rx('shinL', Math.max(0, C(w)) * 1.1 * sp); rx('shinR', Math.max(0, -C(w)) * 1.1 * sp);
    B.hip.position.y = B.hip.userData.y + Math.abs(C(w)) * .07 * sp + S(t * 2) * .012; B.hip.rotation.set(sp * .1, 0, S(w) * .05 * sp);
    let by = S(w) * .16 * sp, bx = S(t * 2) * .02 + sp * .08, aR = [-.35 + S(w) * .5 * sp, 0, -.12], fR = -.55, wp = -.35, aL = [-.2 - S(w) * .6 * sp, 0, .14], fL = -.45;
    if (a.kind === 'aim') { aR = [-1.25, .25, 0]; fR = -.25; wp = 1.5; aL = [-1.1, -.55, 0]; fL = -.7; by += .25 }
    if (a.kind === 'staff') { aR = [-.75 + S(t * 2) * .04, 0, -.2]; fR = -.6; wp = .05 }
    if (a.kind === 'heavy') { aR = [-.5 + S(w) * .3 * sp, 0, -.1]; fR = -.9; wp = -.25 }
    if (at >= 0 && at <= 1) { const k = a.kind;
      if (k === 'aim') { const rc = at < .3 ? at / .3 : 1 - (at - .3) / .7; aR[0] -= rc * .35; bx -= rc * .16; wp += rc * .1 }
      else if (k === 'staff') { const q = at < .35 ? at / .35 : 1 - (at - .35) / .65; aR = [-.9 - q * 1.1, 0, -.3]; fR = -.35; wp = .2 + q * 1.1; aL = [-1.2 * q - .2, 0, .4 * q]; bx += q * .12 }
      else if (k === 'slam') { const q = at < .62 ? ease(at / .62) : 1 - (at - .62) / .1, z = at < .62 ? 0 : Math.min(1, (at - .62) / .1); aR = [lerp(-.5, -2.9, Math.max(0, q)), 0, 0]; if (z) aR[0] = lerp(-2.9, -.9, z); fR = -.25; aL = [aR[0], -.35, .3]; fL = -.4; wp = z ? 1.1 : -.2; bx = z ? .5 * z : -.28 * q }
      else { const sgn = a.alt ? -1 : 1; let q = at < (a.wind || .25) ? -ease(at / (a.wind || .25)) : lerp(-1, 1, ease(Math.min(1, (at - (a.wind || .25)) / .3))); by = -q * 1.25 * sgn; aR = [-1.45, q * .5 * -sgn, 0]; fR = -.12; wp = 1.5; if (k === 'heavy') { aL = [-1.4, -.5, 0]; fL = -.4 } if (at > .75) { const u = (at - .75) / .25; by *= 1 - u; aR[0] = lerp(aR[0], -.5, u); wp = lerp(wp, -.3, u) } }
    }
    rx('body', bx, by, 0); rx('armR', ...aR); rx('foreR', fR); rx('wep', wp); rx('armL', ...aL); rx('foreL', fL); rx('head', -bx * .6, -by * .6, 0);
    if (B.cape) { rx('cape', .12 + sp * .75 + S(t * 3 + w) * .07, 0, S(t * 2.1) * .05); rx('cape2', .06 + sp * .35 + S(t * 3.3 + w * 1.2 - 1) * .14) }
    if (B.wingL) { const f = a.fly ? S(t * 12) * .8 : S(t * 2.4) * .16 - .1 - sp * .25; rx('wingL', 0, .25, f); rx('wingR', 0, -.25, -f) }
  } else if (m.kind === 'mush') {
    const h = Math.abs(S(w * .9)) * sp; B.hip.position.y = .2 + h * .3; rx('body', sp * .15, 0, S(w * .9) * .2 * sp); rx('legL', S(w * .9) * .9 * sp); rx('legR', -S(w * .9) * .9 * sp); rx('armL', -h * 2, 0, .3 + h); rx('armR', -h * 2, 0, -.3 - h); const p = at >= 0 ? 1 + S(at * 40) * .12 * at + at * .35 : 1 + S(t * 3) * .025; B.head.scale.set(p, 1 / p + (at > 0 ? at * .4 : 0), p);
  } else if (m.kind === 'quad') {
    const g = S(w * 1.5), q = at >= 0 ? at : -1; rx('fL', g * .8 * sp); rx('fR', S(w * 1.5 + .7) * .8 * sp); rx('bL', -g * .8 * sp); rx('bR', -S(w * 1.5 + .7) * .8 * sp); B.hip.position.y = B.hip.userData.y + Math.abs(g) * .1 * sp - (q > 0 && q < .7 ? .14 : 0); rx('hip', q > 0 && q < .7 ? .15 : S(w * 1.5 + 1) * .08 * sp); rx('head', S(t * 2) * .05 + (q > 0 ? .1 : 0)); rx('jaw', q > 0 ? .55 : .1); rx('tail', .35 + sp * .3, S(t * 3) * .3); rx('tail2', .15, S(t * 3 - 1) * .35); rx('head2', S(t * 2.2) * .08, S(t * 1.3) * .2); rx('headL', S(t * 2.3) * .08 + (q > 0 ? .1 : 0), .25 + S(t * 1.4) * .12); rx('headR', S(t * 2.6 + 1) * .08 + (q > 0 ? .1 : 0), -.25 + S(t * 1.2) * .12); if (B.wingL) { const f = S(t * (a.fly ? 9 : 2)) * (a.fly ? .6 : .08) - .25 * (a.fly ? 0 : 1); rx('wingL', 0, .3, -f); rx('wingR', 0, -.3, f) }
  } else if (m.kind === 'spider') {
    for (let i = 0; i < 4; i++) for (const sd of [1, -1]) { const p = w * 1.6 + i * 1.7 + (sd > 0 ? 0 : 3.14), lf = Math.max(0, S(p)) * sp, up = at > 0 && i === 0 ? -S(Math.min(1, at * 1.3) * 3.14) * 1.1 : 0; rx('l' + i + (sd > 0 ? 'L' : 'R'), up, C(p) * .32 * sp, sd * (lf * .32 + S(t * 2 + i) * .02)) }
    B.hip.position.y = B.hip.userData.y * (1 + S(t * 2.2) * .04 + (at > 0 ? .15 * S(at * 3.14) : 0)); rx('body', at > 0 ? -.25 * S(at * 3.14) : 0, 0, S(w * 1.6) * .03 * sp); rx('abd', S(t * 2.2) * .06); rx('head', S(t * 1.7) * .06, S(t * .9) * .14); const q = 1 + S(t * 3) * .02; B.abd.scale.set(q, q, q);
  } else if (m.kind === 'dragon') {
    const fl = a.fly ?? 0, fp = S(t * (fl ? 9 : 2)) ; for (const [s, n] of [[1, 'L'], [-1, 'R']]) { rx('wing' + n, 0, s * (fl ? 0 : -.5), s * (fl ? fp * .65 : .55 + fp * .05)); rx('wing' + n + '2', 0, s * (fl ? 0 : -.75), s * (fl ? S(t * 9 - .9) * .55 : -.75 + fp * .04)); const g = S(w * 1.1 + (s > 0 ? 0 : 3.14)); rx('f' + n, fl ? .7 : g * .5 * sp); rx('b' + n, fl ? 1 : -g * .5 * sp) }
    B.hip.position.y = B.hip.userData.y + S(t * (fl ? 9 : 2) + 1) * (fl ? .1 : .03) * B.hip.userData.y; const q = at >= 0 && at <= 1 ? S(Math.min(1, at * 1.2) * 3.14) : 0, back = at >= 0 && at < .5 ? S(at * 6.28) : 0; rx('n1', -back * .55 + q * .25 + S(t * 1.6) * .06, S(t * .8) * .16); rx('n2', -back * .4 + q * .15, S(t * .8 - .7) * .14); rx('head', back * .7 + S(t * 1.6 - 1) * .07, S(t * .8 - 1.4) * .12); rx('jaw', q * .7 + .06); rx('tail', .12, S(t * 1.5) * .22 + (a.tail || 0)); rx('tail2', .08, S(t * 1.5 - .8) * .32 + (a.tail || 0)); rx('tail3', -.1, S(t * 1.5 - 1.6) * .42 + (a.tail || 0));
  } else if (m.kind === 'blob') { // Schleim, Kugelfisch, Gebäck: hüpfen und stauchen
    const h = Math.abs(S(w * .9)) * sp, q = at >= 0 && at <= 1 ? S(at * 9.42) * (1 - at) * .28 + at * .12 : 0, k = 1 + S(t * 2.6) * .035 - h * .1 + q; B.hip.position.y = B.hip.userData.y * (1 + h * .45); B.body.scale.set(k, 1 / k, k); rx('body', sp * .12 + (at >= 0 ? at * .2 : 0), 0, S(w * .9) * .12 * sp); rx('head', S(t * 1.7) * .05, S(t * .9) * .12); rx('armL', 0, 0, S(t * 9) * .4); rx('armR', 0, 0, -S(t * 9) * .4); rx('tail', 0, S(t * 5) * .4);
  } else if (m.kind === 'float') { // Schwebende mit Fangarmen
    B.hip.position.y = B.hip.userData.y * (1 + S(t * 1.9) * .07); rx('hip', sp * .22, 0, S(t * 1.3) * .06); const q = at >= 0 && at <= 1 ? S(at * 3.14) : 0; for (let i = 0; B['t' + i]; i++) { const a = t * 2.3 + i * 1.3, b = B['t' + i].position, l = Math.hypot(b.x, b.z) || 1, out = q * .9 + sp * .1, dx = b.z / l, dz = -b.x / l; for (const [k, j] of [['', 0], ['b', 1], ['c', 2]]) rx('t' + i + k, -out * dx * (j ? .8 : 1) + S(a - j * .9) * .16 + sp * .25, 0, -out * dz * (j ? .8 : 1) + C(a * .8 - j * .9) * .16) }
    const z = 1 + S(t * 3.4) * .04 + q * .1; B.body.scale.set(z, 2 - z, z); if (B.ring) B.ring.rotation.y += dt * (1.2 + q * 6) * (B.t2 && !B.core ? 12 : 1); if (B.core) { const u = 1 + Math.max(0, S(t * 5)) ** 6 * .14 + q * .1; B.core.scale.set(u, u, u) } rx('armL', -q * 2 - .2 + S(t * 2) * .1, 0, .2); rx('armR', -q * 2 - .2 - S(t * 2) * .1, 0, -.2);
  } else if (m.kind === 'snake') {
    const q = at >= 0 && at <= 1 ? (at < .55 ? -ease(at / .55) * .5 : lerp(-.5, 1, Math.min(1, (at - .55) / .12)) * (at > .75 ? 1 - (at - .75) / .25 : 1)) : 0; for (let i = 0; B['b' + i]; i++) rx('b' + i, 0, S(w * .9 - i * .75 + t * .8) * (.16 + sp * .26) + (i ? 0 : S(t) * .1)); rx('n1', .12 + q * .5 + S(t * 1.7) * .05, S(t * 1.1) * .14); rx('n2', -.18 + q * .55 + S(t * 1.7 - .7) * .06, S(t * 1.1 - .6) * .16); rx('head', .1 - q * .9, S(t * 1.1 - 1.2) * .15); rx('jaw', .08 + Math.abs(q) * .6);
  } else if (m.kind === 'golem') {
    B.hip.position.y = B.hip.userData.y + S(t * 1.7) * .1; B.ring.rotation.y += dt * (at >= 0 ? 4 : .8); B.ring.position.y = .5 + S(t * 1.2) * .12; B.core.rotation.set(t * .7, t, 0); const z = 1 + S(t * 4) * .08 + (at > 0 ? .25 : 0); B.core.scale.set(z, z, z); const up = at >= 0 && at <= 1 ? (at < .65 ? ease(at / .65) : 1 - ease((at - .65) / .35)) : 0; rx('armL', -up * 2.3, 0, .1 + S(t * 1.7) * .06 + up * .3); rx('armR', -up * 2.3, 0, -.1 - S(t * 1.7) * .06 - up * .3); rx('foreL', -.15 - up * .3); rx('foreR', -.15 - up * .3); rx('body', at > .65 ? .3 * up : -up * .15, S(t * .7) * .06); rx('head', 0, S(t * .6) * .2);
  } else if (m.kind === 'turret') B.head.rotation.y = a.aim || 0;
}
