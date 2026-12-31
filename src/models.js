// Alle Figuren, komplett aus Code gebaut. Blickrichtung +z, linke Seite +x.
import {Quaternion, Vector3} from 'three';
import {Rig} from './geo.js';
const M = {m: 1}, H = Math.PI / 2;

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
    r.pp('legL', 'legR', 'y', pants, [0, -L * .23, 0], [Math.PI, 0, 0], [w * 1.75, L * .52, w * 1.8]);
    r.pp('shinL', 'shinR', 'Y', boot, [0, -L * .2, 0], undefined, [w * 1.6, L * .42, w * 1.6]).pp('shinL', 'shinR', 'b', boot, [0, -L * .455, .05], undefined, [w * 1.4, .12, .29]).pp('shinL', 'shinR', 't', 0x6b4c30, [0, -L * .03, 0], [H, 0, 0], [w * 1.75, w * 1.75, .5]);
    r.pp('armL', 'armR', 'Y', arm, [0, -A * .45, 0], undefined, [w * 1.35, A * 1.05, w * 1.35]).pp('foreL', 'foreR', 'Y', glove, [0, -F * .42, 0], undefined, [w * 1.15, F * .95, w * 1.15]).pp('foreL', 'foreR', 'b', skin, [0, -F, .02], undefined, [.12 * k, .13 * k, .13 * k]);
    r.p('body', 'Y', cloth, [0, T * .52, 0], undefined, [W * 2.05, T, .37]).p('hip', 'c', cloth, [0, .02, 0], undefined, [W * 1.75, .2, .34]);
    r.p('body', 'c', 0x2a1a12, [0, .05, 0], undefined, [W * 1.85, .09, .37]).p('body', 'b', 0xd8a548, [0, .05, .19], undefined, [.12, .11, .04], M);
    r.p('body', 'c', skin, [0, T + .02, 0], undefined, [.14 * k, .14, .14 * k]).p('head', 'S', skin, [0, head * .75, 0], undefined, [head * 1.62, head * 1.85, head * 1.72], {gr: .18});
    r.p('head', 'b', skin, [0, head * .3, head * .2], undefined, [head * 1.1, head * .75, head * 1.15], {gr: .18}).p('head', 'p', skin, [0, head * .66, head * .92], [.25, .785, 0], [head * .3, head * .5, head * .3], {gr: 0});
    r.pp('head', 'head', 's', 0xf4efe6, [head * .34, head * .85, head * .74], undefined, [head * .34, head * .24, head * .2], {gr: 0}).pp('head', 'head', 's', o.eye || 0x24435c, [head * .32, head * .85, head * .81], undefined, [head * .17, head * .22, head * .14], {gr: 0, g: o.eyeG || 0});
    r.pp('head', 'head', 'B', o.brow || 0x3a2416, [head * .36, head * 1.06, head * .78], [0, .2, -.18], [head * .46, head * .1, head * .14], {gr: 0}).pp('head', 'head', 's', skin, [head * .8, head * .72, 0], undefined, [head * .2, head * .42, head * .3]);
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
    const r = human({L: .36, T: .46, W: .25, A: .22, F: .2, k: 1.05, head: .27, skin: 0xe0a684, cloth: 0x2f5d62, pants: 0x4b3628, boot: 0x3a2417, arm: 0xb9a78a, glove: 0x7a4a25, brow: 0xb4552a, eye: 0x2e6b3f}), l = 0x7a4a25, br = 0xd79a3a;
    r.p('body', 'b', l, [0, .2, .15], undefined, [.36, .32, .12]).p('body', 'b', 0x5c3519, [.1, .13, .22], undefined, [.13, .11, .06]).p('body', 'b', 0x5c3519, [-.1, .13, .22], undefined, [.13, .11, .06]);
    r.pp('body', 'body', 'B', l, [.13, .4, .16], [-.35, 0, .1], [.06, .24, .05]);
    // Bart in Schichten
    r.p('head', 's', 0xc25a28, [0, .02, .13], undefined, [.4, .3, .24]).p('head', 'k', 0xa9481d, [0, -.16, .16], [Math.PI, 0, 0], [.32, .34, .2]).p('head', 'k', 0xd06a33, [.1, -.1, .19], [Math.PI, 0, .3], [.14, .26, .12]).p('head', 'k', 0xd06a33, [-.1, -.1, .19], [Math.PI, 0, -.3], [.14, .26, .12]);
    r.pp('head', 'head', 'k', 0xd06a33, [.1, .11, .25], [0, 0, 1.9], [.09, .24, .09]).p('head', 's', 0xd98c6a, [0, .17, .27], undefined, .13).pp('head', 'head', 's', 0xc25a28, [.2, .16, 0], undefined, [.12, .26, .26]);
    // Kapuze + Zipfel + Schutzbrille
    r.p('head', 'h', 0x8e2f2a, [0, .27, -.02], undefined, [.56, .46, .56]).p('head', 'k', 0x8e2f2a, [0, .56, -.09], [-.45, 0, 0], [.36, .42, .36]).p('head', 'k', 0x74231f, [0, .72, -.27], [-1.25, 0, 0], [.18, .34, .18]).p('head', 's', br, [0, .72, -.43], undefined, .09, M);
    r.p('head', 't', 0x5c3519, [0, .31, -.01], [H, 0, 0], [.57, .57, .9]).pp('head', 'head', 'r', br, [.11, .34, .25], [-.2, .25, 0], [.17, .17, .2], M).pp('head', 'head', 's', 0x57e6ff, [.11, .34, .245], undefined, [.14, .14, .07], {g: .7});
    // Rückentornister mit Kesseln
    r.p('body', 'b', 0x5c3519, [0, .24, -.24], undefined, [.36, .38, .18]).pp('body', 'body', 'c', br, [.12, .3, -.36], undefined, [.15, .4, .15], M).pp('body', 'body', 'h', br, [.12, .5, -.36], undefined, [.15, .13, .15], M).p('body', 'c', 0x8a8f96, [0, .55, -.3], undefined, [.07, .3, .07], M).p('body', 's', 0xff8a2a, [0, .24, -.35], undefined, [.12, .12, .1], {g: 1.4});
    pauldron(r, br, .2, 0x7a4a25);
    // Nietenbüchse
    r.p('wep', 'b', 0x5c3519, [0, .02, -.02], undefined, [.09, .13, .3]).p('wep', 'c', 0x6f7780, [0, .06, .28], [H, 0, 0], [.11, .42, .11], M).p('wep', 'Y', br, [0, .06, .52], [H, 0, 0], [.24, .16, .24], M).p('wep', 'c', 0x1a1412, [0, .06, .605], [H, 0, 0], [.17, .02, .17], {gr: 0}).p('wep', 'r', br, [0, .06, .2], undefined, [.2, .2, .3], M).p('wep', 's', 0x57e6ff, [0, .16, .08], undefined, [.1, .12, .16], {g: 1.2}).p('wep', 'c', br, [.1, .1, .12], [0, 0, H], [.09, .1, .09], M);
    return r;
  },
  shield() {
    const r = human({L: .6, T: .56, W: .29, head: .215, skin: 0xe8b08e, cloth: 0x5a6672, pants: 0x5a4434, boot: 0x4a3222, arm: 0x7d8791, glove: 0x5a3a22, brow: 0xc98a3e, eye: 0x2f7fb8}), st = 0x9aa6b4, go = 0xd9a441, hair = 0xd98f36;
    r.p('body', 'b', st, [0, .38, .1], undefined, [.52, .28, .26], M).p('body', 'd', go, [0, .4, .24], undefined, [.13, .16, .07], M).p('body', 'b', 0x6b3a22, [0, .18, .08], undefined, [.44, .16, .26]);
    // Schuppenrock und Fell
    for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283; r.p('hip', 'b', i % 2 ? 0x8b2f33 : 0x6b3a22, [Math.sin(a) * .25, -.12, Math.cos(a) * .19], [0, a, 0], [.19, .3, .05]); r.p('hip', 'b', st, [Math.sin(a) * .265, -.04, Math.cos(a) * .2], [0, a, 0], [.13, .12, .05], M) }
    for (let i = 0; i < 11; i++) { const a = i / 11 * 6.283; r.p('body', 'I', i % 2 ? 0xb9a184 : 0x8d7458, [Math.sin(a) * .29, .56, Math.cos(a) * .17], [a, a, 0], [.22, .17, .2]) }
    pauldron(r, st, .29, go, .02);
    // Haar, Zöpfe, Flügelhelm
    r.p('head', 'S', hair, [0, .2, -.04], undefined, [.42, .42, .42]).pp('head', 'head', 'c', hair, [.19, -.02, .08], [.1, 0, -.1], [.09, .28, .09]).pp('head', 'head', 's', 0xc27b28, [.2, -.17, .09], undefined, .11).pp('head', 'head', 'k', hair, [.205, -.27, .09], [Math.PI, 0, 0], [.08, .16, .08]).pp('head', 'head', 'c', go, [.2, -.19, .09], undefined, [.1, .04, .1], M);
    r.p('head', 'h', st, [0, .23, -.01], undefined, [.46, .42, .47], M).p('head', 't', go, [0, .23, -.01], [H, 0, 0], [.46, .47, 1], M).p('head', 'b', go, [0, .33, .17], [-.6, 0, 0], [.05, .26, .05], M).p('head', 'k', go, [0, .48, 0], undefined, [.09, .16, .09], M);
    for (let i = 0; i < 4; i++) r.pp('head', 'head', 'b', 0xf0ead8, [.25 + i * .05, .36 + i * .035, -.02 - i * .03], [-.35, .3, -.25 - i * .2], [.1, .34 - i * .05, .035], {gr: .35});
    r.cape(0x8b2f33, .5, .85, {y: .5, z: -.17});
    // Rundschild (liegt nach außen)
    r.p('off', 'C', 0x74331f, [.09, 0, .05], [0, 0, H], [.8, .06, .8], {gr: .2}); for (let i = 0; i < 4; i++) r.p('off', 'B', i % 2 ? 0x2f5f8a : 0xe6d9b8, [.125, 0, .05], [i * .785, 0, 0], [.012, .73, .13], {gr: .1});
    r.p('off', 't', st, [.1, 0, .05], [0, H, 0], [.78, .78, 1.1], M).p('off', 's', st, [.13, 0, .05], undefined, [.16, .27, .27], M).p('off', 's', go, [.21, 0, .05], undefined, .09, M); for (let i = 0; i < 8; i++) r.p('off', 's', go, [.14, Math.sin(i * .785) * .39, .05 + Math.cos(i * .785) * .39], undefined, .06, M);
    // Runenaxt
    r.p('wep', 'c', 0x6b4426, [0, 0, .2], [H, 0, 0], [.055, .95, .055]).p('wep', 'axe', 0xc3ced9, [0, .1, .55], [0, H, 0], [.36, .42, .7], {m: 1, gr: 0}).p('wep', 'axe', 0xc3ced9, [0, -.03, .55], [0, H, Math.PI], [.17, .3, .7], {m: 1, gr: 0}); r.p('wep', 'd', 0x4fd0ff, [0, .035, .55], undefined, [.11, .12, .12], {g: 1.5}).p('wep', 'c', go, [0, 0, .67], [H, 0, 0], [.08, .06, .08], M).p('wep', 'c', 0xb23a34, [0, 0, .02], [H, 0, 0], [.07, .2, .07]);
    return r;
  },
  mage() {
    const r = human({L: .62, T: .56, W: .25, head: .215, skin: 0xb97158, cloth: 0x3b1626, pants: 0x24101a, boot: 0x1d0f14, arm: 0x5a1c28, glove: 0x2a1218, brow: 0x1d1015, eye: 0xffb02e, eyeG: 1.4}), sc = 0xa3271f, go = 0xe0a63c;
    // geschlitzte Robe mit Glutsaum
    r.p('hip', 'Y', 0x4a1826, [0, -.2, -.02], [Math.PI, 0, 0], [.62, .5, .5]).p('hip', 'c', 0xff7a1c, [0, -.44, -.02], undefined, [.63, .025, .51], {g: .9}); r.p('hip', 'b', sc, [0, -.2, .2], [-.16, 0, 0], [.17, .5, .05]).p('hip', 'd', go, [0, -.03, .23], undefined, [.12, .15, .07], M);
    r.p('body', 'b', 0x5a1c28, [0, .36, .04], undefined, [.46, .3, .32]).pp('body', 'body', 'B', go, [.09, .3, .19], [0, 0, .28], [.025, .42, .03], M).p('body', 'd', 0xff8a2a, [0, .39, .22], undefined, [.13, .17, .09], {g: 1.7});
    // Drachenschuppen auf Schultern + Kragen
    for (let i = 0; i < 4; i++) r.pp('armL', 'armR', 'K', sc, [.05 + i * .028, .07 - i * .075, 0], [0, 0, -1.15 - i * .2], [.25 - i * .025, .19, .3 - i * .03]);
    for (let i = -2; i <= 2; i++) r.p('body', 'K', i % 2 ? go : sc, [i * .115, .66 - Math.abs(i) * .035, -.17], [-.35, 0, -i * .16], [.12, .36, .07]);
    r.p('head', 'S', 0x1b1016, [0, .21, -.05], undefined, [.4, .4, .4]); for (let i = 0; i < 6; i++) r.p('head', 'k', 0x1b1016, [(i - 2.5) * .06, .02 - i % 2 * .05, -.2], [2.8, 0, (i - 2.5) * .1], [.13, .46, .1]); r.p('head', 'k', 0xc8321f, [.12, .29, .1], [.7, 0, 2.4], [.08, .3, .06]);
    horns(r, 'head', 0x2c2024, .13, .32, -.02, .42, {rz: -.75, rx: -.4}); r.pp('head', 'head', 't', go, [.17, .365, -.04], [H + .1, .6, 0], [.13, .13, .5], M);
    for (let i = 0; i < 3; i++) r.pp('head', 'head', 'd', sc, [.15 - i * .015, .12 + i * .05, .13], undefined, .055);
    // kleine Drachenflügel
    for (const [s, n] of [[1, 'wingL'], [-1, 'wingR']]) { r.bone(n, 'body', [s * .1, .46, -.17]); r.p(n, 'k', 0x3b1626, [s * .2, .17, -.07], [0, 0, -s * .8], [.07, .55, .07]);
      r.b.poly([[0, 0, 0], [s * .38, .36, -.12], [s * .6, .05, -.16], [s * .4, -.14, -.12], [s * .17, -.24, -.05]], [[0, 1, 2], [0, 2, 3], [0, 3, 4]], 0xb8341f, {shade: i => i ? .8 : .45, g: .12}, r.ix[n], r.bones[r.ix[n]].w) }
    // Stab mit Drachenklaue
    r.p('wep', 'c', 0x3a2219, [0, 0, .12], [H, 0, 0], [.05, 1.35, .05]).p('wep', 'r', go, [0, 0, .7], undefined, [.1, .1, .4], M).p('wep', 'I', 0xff6a14, [0, 0, .9], undefined, .24, {g: 2, gr: 0}); for (let i = 0; i < 4; i++) { const a = i * H; r.p('wep', 'horn', 0x2c2024, [Math.cos(a) * .06, Math.sin(a) * .06, .72], [H, a, 0], [.07, .3, .07]) }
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
    const r = human({L: .64, T: .55, W: .24, head: .205, skin: 0xcf9a7c, cloth: 0x2c3440, pants: 0x24262e, boot: 0x1e1a1a, arm: 0x3b4452, glove: 0x4a3426, brow: 0xd8d8e0, eye: 0x9a6bff, eyeG: .8}), dk = 0x1c2029, vi = 0x7a4fd0;
    r.p('body', 'b', 0x4a3426, [0, .34, .06], undefined, [.42, .26, .28]).p('body', 'B', 0x6b4a30, [0, .3, .14], [0, 0, .75], [.07, .62, .16]).p('body', 'd', 0xb9c0cc, [.05, .36, .235], undefined, [.1, .13, .05], M);
    r.p('hip', 'Y', dk, [0, -.13, 0], [Math.PI, 0, 0], [.52, .36, .4]).pp('hip', 'hip', 'b', 0x4a3426, [.24, -.05, .05], undefined, [.07, .15, .14]);
    // Kapuze mit Rabenschnabel, silbernes Haar
    r.pp('head', 'head', 'c', 0xd8d8e0, [.13, .0, .13], [.15, 0, -.08], [.07, .36, .06]).p('head', 'S', dk, [0, .19, -.045], undefined, [.5, .5, .48]).p('head', 'k', dk, [0, .2, -.28], [-1.75, 0, 0], [.36, .4, .32]).p('head', 'p', 0x343a47, [0, .4, .16], [1.75, .785, 0], [.2, .36, .12]).pp('head', 'head', 's', vi, [.12, .37, .17], undefined, .05, {g: 1.6});
    r.p('head', 'S', 0xcf9a7c, [0, .14, .055], undefined, [.36, .32, .36], {gr: .15}).pp('head', 'head', 's', 0x9a6bff, [.07, .17, .225], undefined, [.055, .045, .03], {g: 1.6}).p('head', 'b', 0x3b4452, [0, .04, .1], undefined, [.34, .16, .3]);
    // Federmantel
    for (let i = 0; i < 9; i++) { const a = -2.4 + i * .6; r.p('body', 'p', i % 2 ? dk : 0x343a47, [Math.sin(a) * .31, .47, Math.cos(a) * -.2], [2.75 * 1, -a, 0], [.18, .36, .07]) }
    for (let j = 0; j < 3; j++) r.pp('armL', 'armR', 'p', j % 2 ? 0x343a47 : dk, [.07 + j * .015, .0 - j * .1, 0], [Math.PI, 0, .35], [.09, .3, .27]);
    r.cape(dk, .46, .95, {torn: 3, y: .5, z: -.17});
    // Köcher + Pfeile
    r.p('body', 'c', 0x4a3426, [-.12, .32, -.27], [.15, 0, .45], [.16, .52, .16]).p('body', 't', 0xb9c0cc, [-.23, .55, -.31], [H, .45, 0], [.17, .17, .8], M); for (let i = 0; i < 4; i++) r.p('body', 'b', i % 2 ? 0xe8e4f4 : vi, [-.28 - (i % 2) * .05, .68, -.3 - (i > 1) * .06], [.15, i, .45], [.03, .17, .07]);
    // Recurvebogen in der rechten Hand, Bogen steht senkrecht zur Schussrichtung
    r.p('wep', 'c', 0x6b4a30, [0, 0, .03], undefined, [.06, .24, .06]); for (const s of [1, -1]) r.p('wep', 'c', 0x343a47, [0, s * .27, .0], [s * -.35, 0, 0], [.05, .38, .045]).p('wep', 'c', 0x343a47, [0, s * .54, -.05], [s * .1, 0, 0], [.04, .26, .04]).p('wep', 'k', 0xb9c0cc, [0, s * .7, -.0], [s > 0 ? .7 : Math.PI - .7, 0, 0], [.045, .17, .045], M).p('wep', 's', vi, [0, s * .43, -.06], undefined, .07, {g: 1.4});
    r.p('wep', 'c', 0xd9c8ff, [0, 0, -.08], undefined, [.012, 1.25, .012], {g: .8});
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

const cache = {};
export const rig = n => cache[n] ||= DEF[n]().done();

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
    const g = S(w * 1.5), q = at >= 0 ? at : -1; rx('fL', g * .8 * sp); rx('fR', S(w * 1.5 + .7) * .8 * sp); rx('bL', -g * .8 * sp); rx('bR', -S(w * 1.5 + .7) * .8 * sp); B.hip.position.y = B.hip.userData.y + Math.abs(g) * .1 * sp - (q > 0 && q < .7 ? .14 : 0); rx('hip', q > 0 && q < .7 ? .15 : S(w * 1.5 + 1) * .08 * sp); rx('head', S(t * 2) * .05 + (q > 0 ? .1 : 0)); rx('jaw', q > 0 ? .55 : .1); rx('tail', .35 + sp * .3, S(t * 3) * .3); rx('tail2', .15, S(t * 3 - 1) * .35);
  } else if (m.kind === 'spider') {
    for (let i = 0; i < 4; i++) for (const sd of [1, -1]) { const p = w * 1.6 + i * 1.7 + (sd > 0 ? 0 : 3.14), lf = Math.max(0, S(p)) * sp, up = at > 0 && i === 0 ? -S(Math.min(1, at * 1.3) * 3.14) * 1.1 : 0; rx('l' + i + (sd > 0 ? 'L' : 'R'), up, C(p) * .32 * sp, sd * (lf * .32 + S(t * 2 + i) * .02)) }
    B.hip.position.y = B.hip.userData.y * (1 + S(t * 2.2) * .04 + (at > 0 ? .15 * S(at * 3.14) : 0)); rx('body', at > 0 ? -.25 * S(at * 3.14) : 0, 0, S(w * 1.6) * .03 * sp); rx('abd', S(t * 2.2) * .06); rx('head', S(t * 1.7) * .06, S(t * .9) * .14); const q = 1 + S(t * 3) * .02; B.abd.scale.set(q, q, q);
  } else if (m.kind === 'dragon') {
    const fl = a.fly ?? 0, fp = S(t * (fl ? 9 : 2)) ; for (const [s, n] of [[1, 'L'], [-1, 'R']]) { rx('wing' + n, 0, s * (fl ? 0 : -.5), s * (fl ? fp * .65 : .55 + fp * .05)); rx('wing' + n + '2', 0, s * (fl ? 0 : -.75), s * (fl ? S(t * 9 - .9) * .55 : -.75 + fp * .04)); const g = S(w * 1.1 + (s > 0 ? 0 : 3.14)); rx('f' + n, fl ? .7 : g * .5 * sp); rx('b' + n, fl ? 1 : -g * .5 * sp) }
    B.hip.position.y = B.hip.userData.y + S(t * (fl ? 9 : 2) + 1) * (fl ? .1 : .03) * B.hip.userData.y; const q = at >= 0 && at <= 1 ? S(Math.min(1, at * 1.2) * 3.14) : 0, back = at >= 0 && at < .5 ? S(at * 6.28) : 0; rx('n1', -back * .55 + q * .25 + S(t * 1.6) * .06, S(t * .8) * .16); rx('n2', -back * .4 + q * .15, S(t * .8 - .7) * .14); rx('head', back * .7 + S(t * 1.6 - 1) * .07, S(t * .8 - 1.4) * .12); rx('jaw', q * .7 + .06); rx('tail', .12, S(t * 1.5) * .22 + (a.tail || 0)); rx('tail2', .08, S(t * 1.5 - .8) * .32 + (a.tail || 0)); rx('tail3', -.1, S(t * 1.5 - 1.6) * .42 + (a.tail || 0));
  } else if (m.kind === 'golem') {
    B.hip.position.y = B.hip.userData.y + S(t * 1.7) * .1; B.ring.rotation.y += dt * (at >= 0 ? 4 : .8); B.ring.position.y = .5 + S(t * 1.2) * .12; B.core.rotation.set(t * .7, t, 0); const z = 1 + S(t * 4) * .08 + (at > 0 ? .25 : 0); B.core.scale.set(z, z, z); const up = at >= 0 && at <= 1 ? (at < .65 ? ease(at / .65) : 1 - ease((at - .65) / .35)) : 0; rx('armL', -up * 2.3, 0, .1 + S(t * 1.7) * .06 + up * .3); rx('armR', -up * 2.3, 0, -.1 - S(t * 1.7) * .06 - up * .3); rx('foreL', -.15 - up * .3); rx('foreR', -.15 - up * .3); rx('body', at > .65 ? .3 * up : -up * .15, S(t * .7) * .06); rx('head', 0, S(t * .6) * .2);
  } else if (m.kind === 'turret') B.head.rotation.y = a.aim || 0;
}
