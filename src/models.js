// Alle Figuren, komplett aus Code gebaut. Blickrichtung +z, linke Seite +x.
import {Quaternion, Vector3} from 'three';
import {poseOf, posture} from './pose.js';
import {Rig, Batch} from './geo.js';
import {beasts} from './beasts.js';
import {heroes} from './heroes.js';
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
  if (B) { // Skelett: Gelenkköpfe an dünnen Schäften, offener Brustkorb, Schädel mit Wangenknochen und Kiefer
    const h = head, d = shade(B, .72), O = {k: 'bone', gr: .3}, E = {k: 'eye', gr: 0}, X = (n, g, c, p, ro, sc, op = O) => r.pp(n + 'L', n + 'R', g, c, p, ro, sc, op), Q = (n, g, c, p, ro, sc, op = O) => r.p(n, g, c, p, ro, sc, op), HP = (g, c, p, ro, sc, op = O) => r.p('head', g, c, p.map(v => v * h), ro, sc.map(v => v * h), op), HH = (g, c, p, ro, sc, op = O) => r.pp('head', 'head', g, c, p.map(v => v * h), ro, sc.map(v => v * h), op);
    const bone_ = (n, len, t) => { X(n, 'c', B, [0, -len / 2, 0], undefined, [t * .62, len * .9, t * .62]); X(n, 's', B, [t * .22, -len * .04, 0], undefined, [t * .95, t * 1.05, t * 1.05]); X(n, 's', B, [t * .28, -len * .95, 0], undefined, [t * .85, t * .95, t * .9]); X(n, 's', B, [-t * .28, -len * .95, 0], undefined, [t * .85, t * .95, t * .9]) };
    bone_('leg', L * .48, w); bone_('shin', L * .46, w * .85); X('leg', 's', B, [0, -L * .48, w * .45], undefined, [w * .8, w * .8, w * .5]); X('shin', 's', B, [0, -L * .49, .03], undefined, [w * 1.1, .08, .17]); for (let i = -1; i < 2; i++) X('shin', 's', B, [i * w * .42, -L * .5, .15], undefined, [w * .42, .055, .15]);
    bone_('arm', A, w * .8); bone_('fore', F * .94, w * .7); X('fore', 'c', d, [w * .36, -F * .5, -.01], undefined, [w * .3, F * .8, w * .3]); X('fore', 's', B, [0, -F, .01], undefined, [w * .7, w * .8, w * 1.05]); for (let i = -1; i < 2; i++) X('fore', 's', B, [w * .06, -F - w * .5, .015 + i * w * .36], undefined, [w * .5, w * .42, w * .3]); X('fore', 's', B, [-w * .42, -F - w * .05, w * .5], [.5, 0, .3], [w * .28, w * .6, w * .28]);
    Q('hip', 's', B, [0, .02, -.02], undefined, [W * .5, .13, .13]); r.pp('hip', 'hip', 's', B, [W * .4, .05, -.02], [.2, .5, -.6], [W * .62, .16, .08], O); for (let i = 0; i < 5; i++) Q('body', 's', i % 2 ? d : B, [0, T * (.08 + i * .19), -.06], undefined, [.11, T * .17, .12]);
    // Rippen als Bögen, vorn offen; Brustbein und Schlüsselbeine
    for (let i = 0; i < 4; i++) { const y = T * (.44 + i * .14), R = W * (.86 + i * .1 - (i === 3) * .16); for (const s of [1, -1]) for (let k = 0; k < 4; k++) { const a0 = 2.75 - k * .62, a1 = a0 - .66, p = a => [s * Math.sin(a) * R, y - (3 - a) * .03 + .03, Math.cos(a) * R * .62], u = p(a0), v = p(a1), V = new Vector3(v[0] - u[0], v[1] - u[1], v[2] - u[2]), l = V.length(); r.p('body', 'c', B, u.map((q, j) => (q + v[j]) / 2), new Quaternion().setFromUnitVectors(new Vector3(0, 1, 0), V.normalize()), [.042, l * 1.12, .042], O) } }
    Q('body', 's', B, [0, T * .66, W * .5], [.1, 0, 0], [.075, T * .5, .05]); r.pp('body', 'body', 's', B, [W * .52, T * .94, W * .26], [0, .5, .12], [W * 1.05, .06, .06], O); r.pp('body', 'body', 's', B, [W * .6, T * .78, -W * .52], [0, 0, .3], [W * .62, T * .36, .05], O);
    HP('S', B, [0, .98, -.06], undefined, [1.72, 1.56, 1.84]); HP('s', B, [0, .52, .42], undefined, [1.12, .62, .9]); HH('s', B, [.58, .56, .5], [0, .5, .2], [.62, .3, .42]); HH('s', B, [.38, .96, .74], [0, .3, .28], [.68, .24, .36]);
    HH('s', 0x120c10, [.37, .74, .7], [0, .25, -.15], [.56, .52, .4], E); HH('s', o.eye || 0x62ffd0, [.37, .74, .86], undefined, [.2, .2, .14], {g: 2.4}); HP('s', 0x120c10, [0, .46, .84], undefined, [.2, .28, .16], E);
    HP('s', B, [0, .02, .36], undefined, [.98, .3, .98]); HH('s', B, [.46, .22, .12], [.3, 0, 0], [.2, .6, .4]); HP('s', 0x120c10, [0, .19, .52], undefined, [.86, .2, .66], E); for (let i = -2; i <= 2; i++) { const z = .86 - Math.abs(i) * .05; HP('s', 0xf3ead0, [i * .19, .27, z], undefined, [.17, .2, .1]); HP('s', 0xf3ead0, [i * .18, .12, z - .01], undefined, [.16, .18, .1]) }
  } else {
    const F_ = o.female, q = o.bulk ?? 1, ck = cloth === skin ? undefined : {k: 'cloth'}, bk = boot === skin ? undefined : {k: 'leather'}, lip = o.lip || (F_ ? 0xc9525a : shade(skin, .52)), h = head, X = (n, g, c, p, ro, sc, op) => r.pp(n + 'L', n + 'R', g, c, p, ro, sc, op), HH = (g, c, p, ro, sc, op) => r.pp('head', 'head', g, c, p.map(v => v * h), ro, (typeof sc === 'number' ? [sc, sc, sc] : sc).map(v => v * h), op), HP = (g, c, p, ro, sc, op) => r.p('head', g, c, p.map(v => v * h), ro, sc.map(v => v * h), op);
    // Beine: Schenkel, Knie, Stiefel mit Schaft, Stulpe, Kappe und Sohle
    const l = w * 2.1 * q, fs = l * .98, g = -L * .52, a = w * 1.62 * q, hs = w * 1.42 * q, S = k < 1.5 ? 's' : 'S', sm = k < 1.5 && head < .3; // kleine Gegner kommen in Scharen: gröbere Kugeln; sm: glattes Wams statt Muskelpaketen, Leder statt Gold
    X('leg', 'limb', pants, [0, -L * .2, 0], undefined, [l * 1.12, L * .7, l * 1.16], ck); X('shin', S, pants, [0, 0, .01], undefined, l * .86, ck); X('shin', 'cuff', boot, [0, -L * .22, 0], undefined, [l * .94, L * .5, l * .98], bk); X('shin', S, boot, [0, -L * .16, -l * .14], undefined, [l * .84, L * .3, l * .8], bk);
    X('shin', S, boot, [0, g + fs * .34, fs * .14], undefined, [fs * .92, fs * .74, fs * 1.1], bk); X('shin', S, boot, [0, g + fs * .28, fs * .54], [.12, 0, 0], [fs * .86, fs * .52, fs * .95], bk); X('shin', S, shade(boot, .5), [0, g + fs * .11, fs * .32], undefined, [fs * .98, fs * .26, fs * 1.62], bk); if (sm && !o.trim) X('shin', 'cuff', shade(boot, 1.35), [0, -L * .05, 0], undefined, [l * 1.08, L * .16, l * 1.12], {k: 'leather'}); else X('shin', 't', o.trim || 0xd9a441, [0, -L * .03, 0], [H, 0, 0], [l * 1.04, l * 1.06, .7], M);
    // Arme: Schulter, Bizeps, Unterarm, Hand mit Fingern und Daumen
    const sg = sm ? .84 : 1; X('arm', S, arm, [-.01, .0, 0], [0, 0, -.2], [a * 1.38 * sg, a * 1.5 * sg, a * 1.4 * sg]); X('arm', 'limb', arm, [0, -A * .5, 0], undefined, [a * 1.02, A * 1.16, a * 1.04]); if (!sm) X('arm', S, arm, [0, -A * .46, a * .1], undefined, [a * 1.02, A * .7, a]); X('fore', S, glove, [0, 0, 0], undefined, a * .86); X('fore', 'cuff', glove, [0, -F * .42, 0], undefined, [a * .98, F * 1.02, a]);
    const hc = o.hand || skin; X('fore', S, hc, [0, -F, .01], undefined, [hs * .8, hs * .92, hs]); for (let i = -1; i < 2; i++) X('fore', S, hc, [hs * .04, -F - hs * .36, .02 + i * hs * .32], undefined, [hs * .6, hs * .44, hs * .35]); X('fore', S, hc, [-hs * .38, -F + hs * .04, hs * .4], [.5, 0, .3], [hs * .34, hs * .6, hs * .34]);
    // Rumpf: Brustkorb, Bauch, Nackenmuskel, Gürtel mit Schnalle
    const tw = W * (F_ ? 1.9 : 2.3) * q, td = .4 * q, bf = sm ? 1.13 : .92; if (sm) r.p('body', 'S', cloth, [0, T * .54, .005], undefined, [tw * 1.02, T * 1.16, td * 1.14], ck).p('body', 'S', cloth, [0, T * .26, .012], undefined, [tw * .94, T * .92, td * 1.15], ck); else r.p('body', S, cloth, [0, T * .66, .01], undefined, [tw * 1.02, T * .76, td * 1.12], ck).p('body', 'torso', cloth, [0, T * .5, 0], undefined, [tw * .96, T * 1.04, td], ck).p('body', S, cloth, [0, T * .26, .02], undefined, [tw * (F_ ? .74 : .84), T * .64, td * 1.04], ck); if (!F_ && !sm) r.pp('body', 'body', S, cloth, [tw * .2, T * .72, td * .34], [.15, 0, 0], [tw * .42, T * .36, td * .5], ck).pp('body', 'body', S, cloth, [tw * .24, T * .95, -.02], [0, 0, -.45], [tw * .5, T * .24, td * .6], ck);
    r.p('hip', 'skirt', o.hipC || cloth, [0, -.02, 0], undefined, [W * 1.84 * q, .26, td]).p('body', 'C', 0x4a2c1a, [0, .07, 0], undefined, [W * (sm ? 2.06 : 1.78) * q, .1, td * bf], {k: 'leather'}).p('body', 'C', sm && !o.trim ? 0x9aa4b4 : 0xffc542, [0, .07, td * bf * .5], [H, 0, 0], [.15 * k ** .5, .05, .15 * k ** .5], M).p('body', 'd', shade(0xffc542, .6), [0, .07, td * bf * .54], undefined, [.07, .09, .04], M); r.p('body', 'limb', skin, [0, T + .02, 0], undefined, [h * .78, .2, h * .78]);
    // Kopf: Schädel, Kiefer, Wangen, Brauenwulst, Nase mit Flügeln, Ohren, Augen mit Lid
    const E = [.37, .88, .7], y = F_ ? .5 : .46, at = (k, dx = 0, dy = 0) => [E[0] + Math.sin(.28) * k * y + dx * y, E[1] + dy * y, E[2] + Math.cos(.28) * k * y], dk = o.eyeG >= 1.6, sd = shade(skin, .86);
    HP('head', skin, [0, .86, 0], undefined, [1.8, 1.8, 1.72], {gr: .13}); HP(S, skin, [0, .42, .3], [.1, 0, 0], F_ ? [1.05, .78, 1.05] : [1.4, .84, 1.2]); HH(S, skin, [.5, .58, .44], undefined, [.62, .56, .6]);
    if (!F_) { HP(S, skin, [0, 1.12, .66], [-.1, 0, 0], [1.3, .3, .5]); HP(S, skin, [0, .14, .72], undefined, [.6, .36, .42]) }
    HH(S, skin, [.92, .78, -.05], [.2, -.4, -.25], [.2, .56, .42]); HH(S, sd, [.98, .79, .02], [.2, -.4, -.25], [.12, .36, .24]);
    HH(S, dk ? 0x1a121e : 0xffffff, E, [0, .28, 0], [y, y * 1.04, y * .8], {gr: 0, g: .08, k: dk ? 'eye' : 'eyew'}); HH(S, o.eye || 0x2f6fb0, at(.2, -.06), [0, .28, 0], [y * .66, y * .7, y * .46], {gr: .4, g: o.eyeG || .12, k: dk ? 'glow' : 'iris'}); if (!dk) HH(S, 0x0d0810, at(.34, -.08), [0, .28, 0], [y * .3, y * .36, y * .22], {gr: 0, k: 'pup'}); HH('s', 0xffffff, at(.44, .04, .16), undefined, y * .17, {gr: 0, g: 1.2});
    HH('h', sd, E, [F_ ? -.36 : -.5, .28, F_ ? .12 : .34], [y * 1.17, y * 1.2, y * 1.04], {gr: .12}); HH(S, o.brow || 0x3a2416, [.4, 1.22 + (F_ ? .04 : 0), .84], [.1, .3, o.frown ?? (F_ ? .1 : .3)], F_ ? [.5, .1, .16] : [.6, .2, .26], {gr: 0, k: 'fur'});
    HP('limb', skin, [0, .76, .88], [-.3, 0, 0], F_ ? [.2, .4, .22] : [.3, .5, .3]); HP(S, skin, [0, .62, F_ ? .98 : 1.04], undefined, F_ ? [.24, .2, .24] : [.4, .32, .38]); if (!F_) HH(S, skin, [.19, .58, .92], undefined, [.22, .2, .26]);
    HP(S, 0x2a1016, [0, .36, F_ ? .76 : .86], [-.15, 0, 0], F_ ? [.36, .1, .12] : [.62, .13, .16], {gr: 0, k: 'eye'}); HP(S, lip, [0, .27, F_ ? .76 : .86], [-.2, 0, 0], F_ ? [.32, .12, .16] : [.56, .13, .2], {gr: 0}); if (F_) HP(S, lip, [0, .42, .78], undefined, [.34, .09, .14], {gr: 0});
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
    const h = .3, r = human({L: .36, T: .44, W: .26, A: .22, F: .2, k: 1.1, head: h, skin: 0xf0b48c, cloth: 0x0fa3a0, pants: 0x6a4322, boot: 0x4a2a14, arm: 0xffc53d, glove: 0x8a4f22, brow: 0xe0641c, eye: 0x2f9a4a, frown: .08}), br = 0xffb627, lea = 0x8a4f22, or = 0xff7a1f;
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
  // ---------- Gegner ----------
  bones() { // Knochling
    const r = human({L: .52, T: .48, W: .25, head: .21, bone: 0xd9ceb0, eye: 0x62ffb0});
    r.p('head', 'h', 0x6b5a44, [0, .245, -.02], [-.08, 0, .1], [.43, .36, .47], M).p('head', 't', 0x8a5a30, [0, .245, -.02], [H - .08, .1, 0], [.43, .47, .5], M).p('head', 'horn', 0xd9ceb0, [.2, .3, 0], [0, .2, -1], [.09, .3, .09], {k: 'bone'}).p('head', 'c', 0xd9ceb0, [-.22, .31, 0], [0, 0, 1.1], [.07, .1, .07], {k: 'bone'}); r.p('hip', 'C', 0x4a2c1a, [0, .03, 0], undefined, [.36, .06, .26], {k: 'leather'}); for (let i = -1; i < 2; i++) r.p('hip', 'limb', i ? 0x6e342c : 0x5b2f2a, [i * .08, -.14 - (i ? 0 : .03), .12], [-.1, 0, i * .12], [.12, .36, .04], {k: 'cloth'}); r.p('armL', 'h', 0x6b5a44, [.0, .02, 0], [0, 0, -.35], [.24, .26, .26], M).p('armL', 'k', 0x8a5a30, [.06, .16, 0], [0, 0, -.35], [.07, .14, .07], M);
    r.p('wep', 'c', 0x3a2219, [0, 0, 0], [H, 0, 0], [.05, .22, .05]).p('wep', 'b', 0x8a5a30, [0, 0, .11], undefined, [.06, .24, .05], M); blade(r, 'wep', 0x9a9488, .62, .13, .12);
    r.p('off', 'C', 0x5a3c24, [.06, 0, .03], [0, 0, H], [.44, .05, .44]).p('off', 'r', 0x7a7468, [.07, 0, .03], [0, H, 0], [.44, .44, .35], M).p('off', 's', 0x7a7468, [.09, 0, .03], undefined, .15, M);
    return r;
  },
  bowman() { // Gruftschütze
    const r = human({L: .55, T: .48, W: .22, head: .2, bone: 0xc8c6b4, eye: 0xff5a4a}), c = 0x3d4a35;
    r.p('head', 'S', c, [0, .15, -.06], undefined, [.46, .5, .42], {k: 'cloth'}).p('head', 'h', c, [0, .22, -.01], [.12, 0, 0], [.47, .44, .5], {k: 'cloth'}).p('head', 'k', c, [0, .12, -.27], [-2, 0, 0], [.3, .34, .28]).p('body', 'S', c, [0, .46, -.02], undefined, [.58, .2, .4], {k: 'cloth'}); for (let i = 0; i < 7; i++) { const a = -1.8 + i * .6; r.p('body', 'lock', c, [Math.sin(a) * .22, .4, Math.cos(a) * .15], [Math.PI + Math.cos(a) * -.35, 0, Math.sin(a) * .5], [.17, .26, .06], {k: 'cloth'}) }
    r.cape(c, .4, .6, {torn: 3, y: .44, z: -.14}); r.p('wep', 'c', 0x5a3c24, [0, 0, .02], undefined, [.05, .24, .05]); for (const s of [1, -1]) r.p('wep', 'c', 0x7a5a38, [0, s * .28, -.04], [s * -.4, 0, 0], [.04, .4, .04]); r.p('wep', 'c', 0xd8d0b8, [0, 0, -.1], undefined, [.01, .9, .01]).p('body', 'c', 0x5a3c24, [.1, .3, -.2], [0, 0, -.4], [.13, .42, .13]);
    return r;
  },
  gob() { // Grubenkobold
    const g = 0x6f8f3a, r = human({L: .32, T: .36, W: .2, A: .22, F: .22, k: .9, head: .23, skin: g, cloth: 0x4a3324, pants: 0x3a281c, boot: 0x4d6428, arm: g, glove: 0x4a3324, eye: 0xffd23a, eyeG: 1.2, brow: 0x3f5220});
    r.pp('head', 'head', 'k', g, [.32, .2, -.03], [0, .3, -1.35], [.16, .42, .07]).p('head', 'k', 0x7d9e44, [0, .14, .28], [1.9, 0, 0], [.1, .24, .1]).pp('head', 'head', 'k', 0xf0e6c8, [.07, .02, .2], undefined, [.035, .1, .035]).p('head', 'h', 0x5b2f2a, [0, .24, -.03], [-.2, 0, 0], [.42, .3, .42]).p('head', 'k', 0x5b2f2a, [0, .4, -.14], [-.9, 0, 0], [.2, .26, .2]);
    r.p('body', 'b', 0x7a5a38, [0, .2, -.2], undefined, [.28, .28, .16]).p('body', 's', 0xd9a441, [.08, .36, -.22], undefined, .09, M).pp('armL', 'armR', 'K', 0x6b5a44, [.03, .03, 0], [0, 0, -.5], [.17, .16, .17], M); blade(r, 'wep', 0xb8b0a0, .36, .1, .04); r.p('wep', 'c', 0x3a2219, [0, 0, 0], [H, 0, 0], [.05, .14, .05]); blade(r, 'off', 0xb8b0a0, .26, .08, .04);
    return r;
  },
  orc() { // Ork: links Eisen, rechts Fell, keine zwei Rüstungsteile gleich
    const s = 0x5f8238, fe = 0x6a7080, le = 0x5a3a24, bo = 0xeee2c4, r = human({L: .5, T: .7, W: .42, A: .44, F: .4, k: 1.6, head: .26, bulk: 1.08, skin: s, cloth: s, pants: 0x4a3426, boot: 0x3a2a20, arm: s, glove: le, eye: 0xff5a2a, eyeG: .6, brow: 0x2c3a1a, trim: fe});
    r.p('head', 'S', shade(s, 1.12), [0, .02, .13], undefined, [.4, .24, .32]).pp('head', 'head', 'horn', bo, [.1, .06, .25], [-.25, 0, -.2], [.09, .26, .09]).pp('head', 'head', 'k', s, [.27, .22, -.02], [0, .3, -1.25], [.15, .34, .07]).p('head', 'r', 0xe0a83a, [0, .115, .31], [.3, 0, 0], [.1, .11, .12], M);
    r.p('head', 'S', 0x1c1620, [0, .46, -.06], undefined, [.2, .16, .3], {k: 'fur'}).p('head', 'r', bo, [0, .56, -.1], [H - .3, 0, 0], [.16, .16, .25]); for (let i = 0; i < 4; i++) r.p('head', 'lock', 0x1c1620, [(i - 1.5) * .05, .56, -.2], [-2.2 - i % 2 * .25, 0, (i - 1.5) * .2], [.13, .5, .1], {k: 'fur'});
    r.p('armL', 'h', fe, [.05, .06, 0], [0, 0, -.35], [.52, .46, .54], M).p('armL', 'r', shade(fe, .6), [.03, .03, 0], [H, -.35, 0], [.5, .5, .5], M); for (let i = 0; i < 3; i++) r.p('armL', 'p', shade(fe, 1.3), [.12 + i * .07, .27 - i * .07, .02], [0, 0, -.5 - i * .45], [.1, .26, .1], M);
    for (let i = 0; i < 7; i++) { const a = i / 7 * 6.283; r.p('armR', 'lock', [0x7a5a3c, 0x5a4230, 0x94724c][i % 3], [-.05 + Math.sin(a) * .15, .16 - Math.sin(a) * -.03, Math.cos(a) * .17], [Math.PI - Math.cos(a) * .7, 0, -Math.sin(a) * .75], [.26, .46, .2], {k: 'fur'}) } for (let i = 0; i < 4; i++) r.p('foreR', 'r', 0xcbb994, [0, -.1 - i * .07, 0], [H + .15 * (i % 2 ? 1 : -1), 0, 0], [.27, .28, .4], {k: 'cloth'});
    r.p('body', 'torso', fe, [0, .5, .12], [.04, 0, 0], [.62, .42, .42], M).p('body', 'd', shade(fe, .5), [0, .5, .33], undefined, [.16, .24, .06], M).pp('body', 'body', 's', 0xb8c0d0, [.18, .6, .26], undefined, .06, M).p('body', 'r', le, [0, .42, 0], [H, .7, 0], [.86, .62, .7], {k: 'leather'});
    r.p('hip', 'S', bo, [.16, -.02, .3], [.2, .3, 0], [.18, .18, .16], {k: 'bone'}).p('hip', 's', 0x120c10, [.15, .0, .385], undefined, .05).p('hip', 's', 0x120c10, [.22, .0, .37], undefined, .05).p('hip', 'b', bo, [.18, -.09, .33], [.2, .3, 0], [.1, .08, .08], {k: 'bone'}); for (let i = -2; i < 3; i++) r.p('hip', 'lock', i % 2 ? 0x6e2a22 : le, [i * .1, -.16, .27 - Math.abs(i) * .03], [Math.PI, 0, i * .12], [.19, .5, .08], {k: 'leather'});
    r.p('wep', 'c', 0x4a3020, [0, 0, .22], [H, 0, 0], [.09, 1.05, .09]).p('wep', 'r', le, [0, 0, -.2], [0, 0, 0], [.13, .13, .2]).p('wep', 'axe', 0xa4acb8, [0, .04, .66], [0, H, 0], [.95, 1, 1.3], M).p('wep', 'p', 0x8a92a0, [0, -.16, .66], [Math.PI, 0, 0], [.16, .3, .12], M).p('wep', 'c', fe, [0, 0, .66], [H, 0, 0], [.17, .26, .17], M); return r;
  },
  hexer() { // Verfluchter Gnom: Runen fressen sich als Risse durch die Haut
    const s = 0x93a890, go = 0x8aff4a, rb = 0x37304e, bd = 0xa8b49a, r = human({L: .28, T: .38, W: .22, A: .21, F: .2, k: 1, head: .27, skin: s, cloth: rb, pants: 0x2a2438, boot: 0x4a3426, arm: rb, glove: 0x5a4a34, eye: go, eyeG: 2.2, brow: bd, bulk: 1.05});
    r.p('head', 'C', 0x2a2440, [0, .33, -.02], [-.1, 0, .05], [.74, .05, .74], {k: 'cloth'}).p('head', 'Y', 0x37304e, [0, .45, -.04], [Math.PI - .12, 0, .05], [.46, .3, .46], {k: 'cloth'}).p('head', 'k', 0x37304e, [-.02, .69, -.09], [-.3, 0, .15], [.34, .5, .34], {k: 'cloth'}).p('head', 'k', 0x37304e, [-.1, .87, -.2], [-1, 0, .7], [.17, .36, .17], {k: 'cloth'}).p('head', 'C', 0x6a4a2c, [0, .37, -.03], [-.1, 0, .05], [.47, .06, .47], {k: 'leather'}).p('head', 'd', go, [0, .39, .21], undefined, [.1, .13, .05], {g: 2});
    for (let i = -3; i < 4; i++) r.p('head', 'lock', i % 2 ? bd : 0x8b9880, [i * .055, .0 - (3 - Math.abs(i)) * .025, .22 - Math.abs(i) * .025], [Math.PI - .12, 0, i * .14], [.13, .34 + (3 - Math.abs(i)) * .07, .1], {k: 'fur'}); r.pp('head', 'head', 'lock', bd, [.1, .07, .27], [0, 0, 1.9], [.09, .22, .07], {k: 'fur'});
    r.p('hip', 'Y', rb, [0, -.1, 0], [Math.PI, 0, 0], [.5, .34, .44], {k: 'cloth'}); for (const [x, y, z, a] of [[.1, .24, .22, .5], [.05, .15, .24, -.6], [.11, .08, .22, .5]]) r.p('body', 'b', go, [x, y, z], [0, .3, a], [.02, .12, .02], {g: 1.8}); for (const [y, a] of [[-.06, .5], [-.13, -.5]]) r.pp('foreL', 'foreR', 'b', go, [.0, y, .085], [0, 0, a], [.018, .1, .02], {g: 1.8});
    r.p('hip', 'S', 0x5aff7a, [.2, -.06, .12], undefined, [.15, .16, .15], {g: .7}).p('hip', 'c', 0xc8a86a, [.2, .04, .12], undefined, [.05, .07, .05]).p('body', 'b', 0x5a3a24, [0, .22, .0], [0, 0, .7], [.05, .56, .42], {k: 'leather'});
    r.p('wep', 'c', 0x8a6a3a, [0, 0, .24], [H, 0, 0], [.075, .95, .075]); for (const z of [-.1, .15, .4, .68]) r.p('wep', 'r', z > .6 ? go : 0x5a3a20, [0, 0, z], undefined, [.1, .1, .14], z > .6 ? {g: 1.6} : {}); r.p('wep', 'lock', 0x4aa03a, [0, -.1, .55], [2.8, 0, .2], [.1, .24, .05]).p('wep', 'lock', 0xd8423a, [.03, -.1, .5], [2.8, 0, -.3], [.08, .2, .05]); return r;
  },
  draugr() {
    const s = 0x5f8a93, r = human({L: .62, T: .72, W: .4, A: .38, F: .34, k: 1.5, head: .25, skin: s, cloth: 0x3d3a40, pants: 0x41352c, boot: 0x5a4a3a, arm: s, glove: 0x4a3a2c, eye: 0x8af4ff, eyeG: 2, brow: 0xcfd8d8});
    r.p('body', 'torso', 0x565b64, [0, .49, .1], undefined, [.72, .46, .38], M).p('body', 's', 0x6d99a2, [0, .2, .12], undefined, [.6, .42, .4]); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; r.p('body', 'lock', i % 2 ? 0x6a5a48 : 0x4d4034, [Math.sin(a) * .36, .74, Math.cos(a) * .2], [Math.PI - Math.cos(a) * .75, 0, -Math.sin(a) * .95], [.28, .42, .18]) }
    r.p('head', 'k', 0xb8c4c4, [0, -.1, .17], [Math.PI, 0, 0], [.34, .56, .2]).pp('head', 'head', 'k', 0xcfd8d8, [.1, .06, .23], [0, 0, 2.1], [.09, .26, .08]).p('head', 'h', 0x4a4e56, [0, .31, -.03], [-.12, 0, 0], [.55, .44, .55], M).p('head', 'r', 0x7a5a30, [0, .31, -.03], [H - .12, 0, 0], [.54, .54, .35], M); horns(r, 'head', 0xd8ccb0, .23, .38, 0, .5, {rz: -1.2});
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
    const c = 0x9fb4c4, d = 0x5f7486, r = quad({c, d, l: .95, h: .62, w: .34}), X = (g, col, p, ro, sc, o) => r.pp('head', 'head', g, col, p, ro, sc, o);
    // Kopf: Schädel, lange Schnauze, Wangenfell, wache Ohren
    r.p('head', 'S', c, [0, .03, .1], undefined, [.34, .31, .38]).p('head', 's', c, [0, -.02, .33], [.12, 0, 0], [.19, .17, .4]).p('head', 's', d, [0, .06, .3], [.2, 0, 0], [.1, .08, .36]).p('head', 's', 0x1a2028, [0, .01, .53], undefined, [.09, .07, .08]); X('s', c, [.1, -.04, .14], undefined, [.18, .2, .24]); X('horn', c, [.17, -.06, .02], [-1.9, 1.2, 0], [.1, .3, .12]);
    X('horn', d, [.1, .23, .02], [-.12, 1.4, -.12], [.13, .3, .08]); X('horn', 0x3a4a5a, [.1, .21, .045], [-.12, 1.4, -.12], [.08, .2, .05]); X('s', 0x14202a, [.105, .075, .245], [0, .5, 0], [.1, .08, .08]); X('s', 0x6ff0ff, [.11, .075, .265], [0, .5, 0], [.07, .06, .06], {g: 2.2}); X('s', d, [.1, .13, .25], [.2, .3, .45], [.15, .06, .1]);
    r.p('jaw', 's', d, [0, .0, .1], [.05, 0, 0], [.13, .08, .34]).p('jaw', 's', 0xc23a4a, [0, .035, .12], undefined, [.08, .03, .24]); r.pp('jaw', 'jaw', 'k', 0xffffff, [.045, .06, .2], undefined, [.035, .1, .035]); for (let i = 0; i < 3; i++) X('k', 0xffffff, [.07 - i * .012, -.1, .3 + i * .07], [Math.PI, 0, 0], [.03, i === 2 ? .11 : .06, .03]);
    // Eisstacheln auf dem Rücken, Halskrause, buschiger Schweif
    for (let i = 0; i < 7; i++) r.p('body', 'horn', i % 2 ? 0xd4f2ff : 0x7fd0f0, [(i % 2 - .5) * .1, .19 + (i < 4 ? .05 : 0), .38 - i * .15], [-.7, -H, 0], [.14, .46 - i * .02, .12], {g: .25}); for (let i = 0; i < 11; i++) { const a = i / 11 * 6.28; r.p('body', 'lock', i % 2 ? 0xd2e0ea : c, [Math.sin(a) * .19, .1 + Math.cos(a) * .2, .5], [1.9 * Math.cos(a) + .4, 0, -Math.sin(a) * 1.9], [.17, .38, .13]) }
    r.p('tail', 's', c, [0, .02, -.14], [-.5, 0, 0], [.17, .17, .4]).p('tail2', 's', c, [0, .02, -.08], [-.3, 0, 0], [.2, .19, .4]).p('tail2', 'drop', 0xd2e0ea, [0, .04, -.28], [-1.7, 0, 0], [.17, .3, .16]); return r;
  },
  whelp() { return dragon({c: 0xc24a1e, d: 0x7a2416, b: 0xf0b060, s: .5, eye: 0xffe23a, mem: 0xff8a2a, small: 1}) },
  spid() { return spider({c: 0x8a4aa8, d: 0x5a3078, g: 0x8affc0, s: .42}) },
  // ---------- Bosse ----------
  frost() { // Thrymgar Frostbart
    const s = 0x6fa3c8, ice = 0xa8ecff, r = human({L: .7, T: .95, W: .56, A: .5, F: .46, k: 2.2, head: .32, skin: s, cloth: 0x4e7fa6, pants: 0x4a3a30, boot: 0x5f4b3a, arm: s, glove: 0x5a4636, eye: 0xd8fbff, eyeG: 2.2, brow: 0xe8f6ff});
    r.p('body', 's', 0x7fb2d4, [0, .28, .14], undefined, [.98, .72, .72]).pp('body', 'body', 's', 0x7fb2d4, [.22, .7, .16], undefined, [.52, .4, .4]).p('body', 'B', 0x4a3222, [0, .48, .16], [0, 0, .7], [.14, 1.2, .52]).p('body', 'r', 0xb9c4cc, [.03, .5, .45], undefined, [.3, .3, .5], M);
    for (let i = 0; i < 5; i++) r.p('body', 'B', ice, [.25 - i * .02, .3 + i * .085, .5 - i * .02], [0, 0, i % 2 ? .6 : -.6], [.04, .12, .05], {g: 1.1});
    for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283; for (const k of [0, 1]) r.p('body', 'lock', [0xe8ecec, 0xb8b4ac, 0x8d8880][(i + k) % 3], [Math.sin(a + k * .2) * (.5 + k * .08), .98 - k * .1, Math.cos(a + k * .2) * (.3 + k * .06)], [Math.PI - Math.cos(a) * .75, 0, -Math.sin(a) * .95], [.3, .5, .2]) }
    // Eisbart
    for (let i = -3; i <= 3; i++) r.p('head', 'p', i % 2 ? ice : 0xe8f6ff, [i * .085, -.12 - (3 - Math.abs(i)) * .07, .24 - Math.abs(i) * .03], [Math.PI, .4, i * .07], [.17, .5 + (3 - Math.abs(i)) * .13, .15], {g: .22}); r.pp('head', 'head', 'p', 0xe8f6ff, [.14, .1, .31], [0, 0, 2], [.12, .36, .1]);
    r.p('head', 'h', 0x4b5a68, [0, .41, -.04], [-.12, 0, 0], [.7, .5, .7], M).p('head', 'r', 0xc99b3f, [0, .41, -.04], [H - .12, 0, 0], [.68, .68, .4], M).p('head', 'd', ice, [0, .52, .29], undefined, [.16, .24, .1], {g: 1.7}); horns(r, 'head', 0xe6dcc4, .3, .5, 0, .85, {rz: -1.15});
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
  for (const [n, x, z] of [['fL', w * .42, l * .32], ['fR', -w * .42, l * .32], ['bL', w * .42, -l * .36], ['bR', -w * .42, -l * .36]]) { r.bone(n, 'hip', [x, -.02, z]); const f = n[0] === 'f'; r.p(n, 's', c, [0, f ? -h * .06 : -h * .1, 0], [f ? .15 : -.3, 0, 0], f ? [w * .5, h * .62, w * .72] : [w * .54, h * .68, w * .95]).p(n, 's', c, [0, -h * .34, f ? -.01 : w * .1], [f ? .1 : .4, 0, 0], [w * .34, h * .5, w * .42]).p(n, 's', d, [0, -h * .56, f ? -.01 : -w * .12], undefined, [w * .24, h * .28, w * .3]).p(n, 'cuff', d, [0, -h * .72, f ? 0 : -w * .06], undefined, [w * .22, h * .42, w * .24]).p(n, 's', d, [0, -h * .92, w * .1], undefined, [w * .36, h * .18, w * .5]); for (let i = -1; i < 2; i++) r.p(n, 's', d, [i * w * .11, -h * .94, w * .31], undefined, [w * .15, h * .13, w * .2]) }
  r.p('body', 'S', c, [0, .05, l * .2], undefined, [w * 1.3, h * .86, l * .74]).p('body', 'S', c, [0, .02, -l * .2], undefined, [w * 1.02, h * .7, l * .76]).p('body', 'S', c, [0, .13, l * .42], [-.5, 0, 0], [w * .92, h * .62, l * .46]).p('tail', 'k', c, [0, 0, -.16], [-1.75, 0, 0], [.18, .42, .18]).p('tail2', 'k', d, [0, 0, -.1], [-1.6, 0, 0], [.2, .44, .2]); return r;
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
  const X = (bo, g, col, p, ro = [0, 0, 0], sc, o) => { for (const x of [1, -1]) P(bo, g, col, [p[0] * x, p[1], p[2]], [ro[0], ro[1] * x, ro[2] * x], [sc[0] * x, sc[1], sc[2]], o) }, Z = {k: 'bone', gr: .5}, ho = 0xe6d8b8;
  // Kette aus Kugeln: verschmilzt beim Modellieren zu Hals und Schwanz
  const chain = (bo, p, q, w0, w1, n = 4) => { for (let i = 0; i <= n; i++) { const u = i / n, w = w0 + (w1 - w0) * u, l = Math.hypot(...q.map((v, k) => v - p[k])) / n; P(bo, 'S', c, p.map((v, k) => v + (q[k] - v) * u), undefined, [w, w * .96, Math.max(w, l * 1.7)]) } };
  P('body', 'S', c, [0, .02, .3], [-.15, 0, 0], [1, 1.08, 1.1]); P('body', 'S', c, [0, -.02, -.12], undefined, [.8, .84, 1.1]); P('body', 'S', c, [0, 0, -.55], undefined, [.8, .78, .8]); X('body', 'S', c, [.3, .22, .34], [0, 0, -.5], [.46, .62, .62]); X('body', 'S', c, [.22, -.14, .56], [.3, 0, 0], [.46, .56, .44]);
  for (let i = 0; i < 7; i++) { const q = Math.min(1.57, .1 + i * .37), z = i > 4 ? (i - 4) * .22 : 0; P('body', 'S', b, [0, .0 - .55 * Math.sin(q) + z * .3, .3 + .56 * Math.cos(q) - z], [q, 0, 0], [.52 - Math.abs(i - 2) * .03, .3, .16], Z) };
  chain('n1', [0, -.12, -.12], [0, .36, .3], .66, .46); chain('n2', [0, 0, 0], [0, .34, .26], .46, .38, 3); for (let i = 0; i < 4; i++) P('n1', 'S', b, [0, -.12 + i * .12, .2 + i * .08], [.75, 0, 0], [.4 - i * .03, .15, .2], Z); for (let i = 0; i < 3; i++) P('n2', 'S', b, [0, .02 + i * .11, .2 + i * .075], [.7, 0, 0], [.3 - i * .03, .13, .17], Z);
  // Kopf: Schädel, Brauenwülste, Schnauze mit Nüstern, Wangen, Kiefer
  P('head', 'S', c, [0, .1, .08], undefined, [.52, .46, .56]); P('head', 'S', c, [0, .07, .42], [.12, 0, 0], [.36, .3, .66]); P('head', 'S', c, [0, .1, .64], undefined, [.34, .25, .32]); X('head', 'S', c, [.1, .2, .7], undefined, [.13, .12, .16]); X('head', 'S', 0x1a0808, [.115, .2, .775], undefined, [.055, .045, .05], {k: 'eye'}); X('head', 'S', c, [.19, .26, .24], [.25, .25, -.3], [.2, .14, .42]); X('head', 'S', c, [.21, -.01, .16], undefined, [.2, .3, .4]); P('head', 'S', d, [0, .24, .34], [.16, 0, 0], [.1, .1, .52]);
  X('head', 'S', 0x1a0808, [.2, .165, .3], [0, .5, 0], [.15, .13, .2], {k: 'eye'}); X('head', 'S', eye, [.225, .165, .325], [0, .6, 0], [.12, .1, .13], {g: 2.2}); X('head', 'S', 0x140404, [.27, .165, .35], [0, .6, 0], [.03, .1, .06], {k: 'eye'});
  P('jaw', 'S', c, [0, -.09, .22], [.04, 0, 0], [.34, .16, .66]); P('jaw', 'S', c, [0, -.08, .46], undefined, [.27, .14, .26]); P('jaw', 'S', 0x5a1016, [0, -.03, .24], undefined, [.25, .07, .54], {k: 'eye'}); P('jaw', 'S', 0xff6a14, [0, .02, .16], [-.1, 0, 0], [.14, .07, .44], {g: 1.4}); P('jaw', 'k', ho, [0, -.18, .46], [2.5, 0, 0], [.08, .22, .08], Z);
  for (let i = 0; i < 6; i++) { X('head', 'k', 0xf6ecd2, [.155 - i * .012, -.075 + (i === 4) * -.03, .26 + i * .09], [Math.PI, 0, .08], [.055, i === 4 ? .2 : .12, .055], Z); if (i < 5) X('jaw', 'k', 0xf6ecd2, [.125 - i * .012, .015, .16 + i * .09], [0, 0, 0], [.05, i === 3 ? .16 : .1, .05], Z) }
  // Hörner und Dornenkragen
  X('head', 'horn', ho, [.17, .27, -.06], [-1.15, .5, 0], [.2, small ? .55 : 1.0, .2], Z); X('head', 'horn', ho, [.25, .1, -.04], [-1.45, .75, -.3], [.13, .5, .13], Z); X('head', 'horn', ho, [.24, -.06, .02], [-1.7, .9, -.3], [.1, .36, .1], Z); if (!small) for (let i = 0; i < 4; i++) X('head', 'horn', ho, [.1 + i * .02, .31 - i * .02, .24 - i * .1], [-.9, 1.5, 0], [.06, .16, .06], Z);
  // Rückenkamm, Schwanz mit Klinge
  const sp = (bo, y, z, h, a = -.75) => P(bo, 'horn', d, [0, y, z], [a, -H, 0], [h * .5, h, h * .22], {...Z, gr: .3}); for (let i = 0; i < 8; i++) sp('body', .5 - Math.abs(i - 1.5) * .025, .62 - i * .2, .38 - Math.abs(i - 2) * .03); for (let i = 0; i < 3; i++) { sp('n1', .2 + i * .14, -.22 + i * .13, .26, -.9); sp('n2', .16 + i * .11, -.14 + i * .09, .24, -.9) }
  chain('tail', [0, 0, .06], [0, -.1, -.62], .62, .44); chain('tail2', [0, 0, 0], [0, -.05, -.6], .44, .29); chain('tail3', [0, 0, 0], [0, .02, -.66], .29, .12, 5); for (const [n, y, h] of [['tail', .22, .3], ['tail2', .14, .25], ['tail3', .08, .18]]) for (let i = 0; i < 3; i++) sp(n, y - i * .03, -.08 - i * .2, h - i * .02, -.95); P('tail3', 'sword', ho, [0, .02, -.6], [-H, 0, H], [.7, .34, .8], Z);
  for (const sd of [1, -1]) { const L = sd > 0 ? 'L' : 'R';
    for (const [n, z, k] of [['f', .42, .9], ['b', -.55, 1.12]]) { Bn(n + L, 'hip', [sd * .42, -.08, z]); const f = n === 'f'; P(n + L, 'S', c, [sd * .06, -.1, 0], [0, 0, sd * .15], [.4 * k, .74 * k, .56 * k]); P(n + L, 'limb', c, [sd * .08, -.52, f ? -.03 : -.08], [f ? .15 : .35, 0, 0], [.27, .56, .29]); P(n + L, 'S', c, [sd * .08, -.62, -.01], undefined, [.24, .4, .26]); P(n + L, 'S', c, [sd * .08, -.78, .03], undefined, [.21, .3, .24]); P(n + L, 'S', c, [sd * .08, -.89, .12], undefined, [.36, .19, .42]);
      for (let i = -1; i < 2; i++) { P(n + L, 'S', c, [sd * .08 + i * .115, -.9, .31], [0, i * .2, 0], [.13, .14, .24]); P(n + L, 'horn', ho, [sd * .08 + i * .125, -.9, .4], [1.35, H, 0], [.085, .24, .085], Z) } P(n + L, 'horn', ho, [sd * .08, -.62, -.16], [-1.1, -H, 0], [.09, .26, .07], Z) }
    // Flügel mit zwei Gelenken
    const w = 'wing' + L, w2 = w + '2', A = [1.05, .42, .1], pr = (bo, raw) => { const R0 = raw[0], pts = [R0], tr = []; for (let i = 1; i < raw.length; i++) { pts.push(raw[i]); if (i < raw.length - 1) for (const u of [.25, .5, .75]) pts.push(raw[i].map((v, k) => { const e = v + (raw[i + 1][k] - v) * u; return e + (R0[k] - e) * (i > 1 || bo === w2 ? .2 : .04) * Math.sin(u * Math.PI) })) } for (let i = 1; i < pts.length - 1; i++) tr.push([0, i, i + 1]); r.b.poly(pts.map(p => [p[0] * sd * s, p[1] * s, p[2] * s]), tr, mem, {g: .16, k: 'leather', shade: i => i % 4 === 1 ? .6 : i ? .85 : 1.05}, r.ix[bo], r.bones[r.ix[bo]].w) }, bon = (bo, p, q, t) => { const V = new Vector3((q[0] - p[0]) * sd, q[1] - p[1], q[2] - p[2]), len = V.length(); P(bo, 'limb', d, p.map((a, i) => (a + q[i]) / 2 * (i ? 1 : sd)), new Quaternion().setFromUnitVectors(new Vector3(0, 1, 0), V.normalize()), [t, len, t]) };
    Bn(w, 'body', [sd * .34, .38, .25]); Bn(w2, w, [sd * A[0], A[1], A[2]]);
    pr(w, [[0, 0, 0], A, [1.0, .2, -.75], [.45, .05, -.95], [0, -.05, -.6]]); bon(w, [0, 0, 0], A, .15);
    const f = [[1.35, .1, -.05], [1.15, -.05, -.65], [.6, -.12, -1.05], [-.05, -.22, -.85]]; pr(w2, [[0, 0, 0], ...f]); f.slice(0, 3).forEach((p, i) => bon(w2, [0, 0, 0], p, .09 - i * .015)); P(w2, 'horn', ho, [0, .06, .04], [.5, -H, 0], [.12, .36, .12], Z); P(w, 'S', c, [0, 0, 0], undefined, [.3, .28, .34]); P(w2, 'S', d, [0, 0, 0], undefined, [.17, .17, .17]);
  }
  return r;
}

Object.assign(DEF, heroes, beasts({human, quad, spider, dragon, blade, horns, pauldron}));
const cache = {};
// Skins färben Kleidung und Rüstung um; Haut, Weiß (Augen) und Leuchtteile bleiben erkennbar
const hsl = {}, tone = (c, o) => { c.getHSL(hsl, 'srgb'); return {...hsl, skin: hsl.h > .025 && hsl.h < .11 && hsl.l > .42 && hsl.l < .86 && !o.m} };
const SKIN = [null,
  (c, o) => { const t = tone(c, o); if (t.skin || t.l > .93) return o; if (o.g) c.setHSL(.12, 1, .6, 'srgb'); else if (t.l < .3) c.setHSL(.68, .35, .12, 'srgb'); else c.setHSL(.115, .95, .3 + t.l * .42, 'srgb'); return t.l < .3 ? o : {...o, m: 1} },
  (c, o) => { const t = tone(c, o); if (t.skin) return o; if (o.g) { c.setHSL(.52, 1, .65, 'srgb'); return o } if (o.m || t.l > .75) { c.setHSL(.55, .9, .82, 'srgb'); return {...o, g: .35} } if (t.l < .34) { c.setHSL(.74, .7, .13, 'srgb'); return o } c.setHSL(.78 + (t.h % .5) * .3, .85, .3 + t.l * .35, 'srgb'); return {...o, g: .18} }];
for (const [k, hs] of [['c0', [.075, .5, 1]], ['c1', [.6, .25, 1.9]], ['c2', [.115, .9, 1.7]], ['c3', [.76, .75, 1.3]]]) SKIN[k] = (c, o) => { if (o.g || o.m) return o; tone(c, o); c.setHSL(hs[0], hs[1], Math.min(.8, hsl.l * hs[2]), 'srgb'); return k === 'c2' ? {...o, m: 1} : o };
export const rig = n => { if (cache[n]) return cache[n]; const [id, sk] = n.split('~'); Batch.tint = SKIN[sk] || null; try { return cache[n] = Object.assign(DEF[id]().done(), {id: n}) } finally { Batch.tint = null } };

// ---------- Animation ----------
const S = Math.sin, C = Math.cos, lerp = (a, b, t) => a + (b - a) * t, ease = t => t * t * (3 - 2 * t);
// a: {spd 0..1, atk 0..1 (Fortschritt, <0 aus), kind, wind, down 0..1, t, vy}
export function animate(m, a, dt) {
  const B = m.B, po = poseOf(m), qz = po.qz, t = qz ? Math.floor((a.t + m.ph) * qz) / qz : a.t + m.ph; m.w = (m.w || 0) + dt * (5 + 6 * a.spd) * (po.c || 1); const w = qz ? Math.floor(m.w * qz * .12) / (qz * .12) : m.w, sp = a.spd, at = a.atk;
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
    // Helden ohne Waffe: ausholen (q = -1), zuschlagen (q = 1), zurück; der Treffer fällt bei .27
    let hx = 0, q = 0; if (m.mv) { if (at >= 0 && at <= 1) q = at < .22 ? -ease(at / .22) : at < .4 ? lerp(-1, 1, ease((at - .22) / .18)) : 1 - ease((at - .4) / .6);
      const s = a.alt ? 1 : -1, bk = Math.max(0, -q), go = Math.max(0, q); bx = S(t * 2) * .02 + sp * .08; by = S(w) * .16 * sp; wp = 0; aR = [-.3 + S(w) * .5 * sp, 0, -.28]; aL = [-.3 - S(w) * .5 * sp, 0, .28]; fR = fL = -.55;
      if (m.mv === 'breath') { hx = -bk * .55 + go * .2; bx += -bk * .3 + go * .38; aR[0] += go * .9; aL[0] += go * .9; aR[2] -= go * .5; aL[2] += go * .5; B.fire.scale.setScalar(Math.max(.001, go * 1.15)) }
      if (m.mv === 'fling') { aR[0] += -bk * 2.4 - go * 1; aL[0] += -bk * 2.4 - go * 1; fR = fL = -.55 + go * .45; bx += -bk * .28 + go * .42; hx = go * -.25 }
      if (m.mv === 'flap') { bx += -bk * .2 + go * .3; aR[0] -= go * 1.1; aL[0] -= go * 1.1; aR[2] -= bk * .9; aL[2] += bk * .9 }
      if (m.mv === 'tail') { by += q * .5; bx += bk * -.12 + go * .22; aR[2] -= go * .6; aL[2] += go * .6 }
      if (m.mv === 'legs') { bx += -bk * .28 + go * .42; hx = go * .15; aR[0] -= go * .8; aL[0] -= go * .8 }
      if (m.mv === 'claw' && q) { const u = [-1.5 - bk * 1.2 + go * .5, 0, s * (bk * .5 - go * .75)], f = -.35 - bk * .7; s > 0 ? (aR = u.map((v, i) => i === 2 ? -v : v), fR = f) : (aL = u.map((v, i) => i === 2 ? -v : v), fL = f); by += -s * q * .85; bx += go * .22 }
      if (m.mv === 'punch' && q) { const u = [-1.45 + bk * 1, 0, 0], f = -.05 - bk * 1.9; s > 0 ? (aR = u, fR = f, aL = [-.9, 0, .1], fL = -1.6) : (aL = u, fL = f, aR = [-.9, 0, -.1], fR = -1.6); by += s * q * .75; bx += go * .15 } }
    rx('body', bx, by, 0); rx('armR', ...aR); rx('foreR', fR); rx('wep', wp, m.mv || a.kind === 'aim' ? 0 : -.42 * (at < 0 || at > 1 ? 1 : Math.max(0, 1 - at / .12, (at - .8) / .2))); rx('armL', ...aL); rx('foreL', fL); rx('head', -bx * .6 + hx, -by * .6, 0);
    if (B.wirb) { B.wirb.rotation.y -= dt * (5 + sp * 4 + (at >= 0 ? 6 : 0)); B.wirb2.rotation.y -= dt * 3; B.wirb.position.x = S(t * 1.6) * .03; B.wirb2.position.x = S(t * 1.6 - 1) * .07 } // Wirbelsturm statt Beinen
    if (B.cape) { rx('cape', .12 + sp * .75 + S(t * 3 + w) * .07, 0, S(t * 2.1) * .05); rx('cape2', .06 + sp * .35 + S(t * 3.3 + w * 1.2 - 1) * .14) }
    // Schweif, Ohren und Spinnenbeine der Helden
    const sw = S(w) * .2 * sp; rx('tl', S(t * 1.7) * .05, S(t * 1.9) * .16 + sw); rx('tl2', S(t * 1.9 - .7) * .07, S(t * 1.9 - .8) * .22 + sw); rx('tl3', S(t * 2.1 - 1.4) * .1, S(t * 1.9 - 1.6) * .28 + sw);
    if (B.sp0L) for (let i = 0; i < 4; i++) for (const sd of [1, -1]) { const p = w * 1.5 + i * 1.7 + (sd > 0 ? 0 : 3.14); rx('sp' + i + (sd > 0 ? 'L' : 'R'), 0, C(p) * .3 * sp, sd * (Math.max(0, S(p)) * .3 * sp + S(t * 2 + i) * .02)) }
    if (m.mv === 'legs') for (const sd of [1, -1]) { const b = 'sp0' + (sd > 0 ? 'L' : 'R'), k = sd > 0 === !!a.alt ? 1 : .6; if (q) rx(b, (q < 0 ? q * 1.5 : -.75 * q) * k, -sd * .45 * Math.abs(q)); B[b].scale.setScalar(1 + Math.max(0, q) * .55 * k) }
    if (m.mv === 'tail') { const u = at >= 0 && at <= 1 ? ease(Math.min(1, at / .55)) : 0; rx('coil', 0, u * 6.2832); const k = 1 + Math.sin(u * 3.14159) * 1.5; B.tl.scale.set(k, k, k); rx('tl2', 0, 0, -1.1 * (k - 1)) }
    if (B.wingL) { const f = a.fly ? S(t * 12) * .8 : S(t * 2.4) * .16 - .1 - sp * .25, y = .25 + (m.mv === 'flap' ? -q * .9 : 0); rx('wingL', 0, y, f); rx('wingR', 0, -y, -f) }
  } else if (m.kind === 'mush') {
    const h = Math.abs(S(w * .9)) * sp; B.hip.position.y = .2 + h * .3; B.body.scale.setScalar(1); /* das Brüllen in pose.js vergrößert ihn */ rx('body', sp * .15, 0, S(w * .9) * .2 * sp); rx('legL', S(w * .9) * .9 * sp); rx('legR', -S(w * .9) * .9 * sp); rx('armL', -h * 2, 0, .3 + h); rx('armR', -h * 2, 0, -.3 - h); const p = at >= 0 ? 1 + S(at * 40) * .12 * at + at * .35 : 1 + S(t * 3) * .025; B.head.scale.set(p, 1 / p + (at > 0 ? at * .4 : 0), p);
  } else if (m.kind === 'quad') {
    const g = S(w * 1.5), q = at >= 0 ? at : -1, kn = q > 0 && q < .7 ? Math.min(1, q / .14, (.7 - q) / .14) : 0; rx('body', 0); /* sonst summiert sich das Atmen aus pose.js auf */ rx('fL', g * .8 * sp - kn * .62); rx('fR', S(w * 1.5 + .7) * .8 * sp - kn * .38); rx('bL', -g * .8 * sp + kn * .5); rx('bR', -S(w * 1.5 + .7) * .8 * sp + kn * .3); B.hip.position.y = B.hip.userData.y + Math.abs(g) * .1 * sp - kn * .2 * B.hip.userData.y; rx('hip', kn * .12 + S(w * 1.5 + 1) * .08 * sp * (1 - kn)); rx('head', S(t * 2) * .05 + (q > 0 ? .1 : 0)); rx('jaw', q > 0 ? .55 : .1); const tr = Math.max(kn, a.roar ? Math.min(1, a.roar * 5, (1 - a.roar) * 4) : 0); rx('tr', -tr * 1.5 + S(t * 1.3) * .1, S(t * .9) * .16); rx('tr2', -tr * .7 + S(t * 1.3 - .8) * .14, S(t * .9 - .7) * .18); rx('tr3', -tr * .5 + S(t * 1.3 - 1.6) * .2 + .1); /* Rüssel */ rx('tail', .35 + sp * .3, S(t * 3) * .3); rx('tail2', .15, S(t * 3 - 1) * .35); rx('head2', S(t * 2.2) * .08, S(t * 1.3) * .2); rx('headL', S(t * 2.3) * .08 + (q > 0 ? .1 : 0), .25 + S(t * 1.4) * .12); rx('headR', S(t * 2.6 + 1) * .08 + (q > 0 ? .1 : 0), -.25 + S(t * 1.2) * .12); if (B.wingL) { const f = S(t * (a.fly ? 9 : 2)) * (a.fly ? .6 : .08) - .25 * (a.fly ? 0 : 1); rx('wingL', 0, .3, -f); rx('wingR', 0, -.3, f) }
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
    if (B.jaw) { const s = at >= 0 && at <= 1 ? (at < .55 ? ease(at / .55) : Math.max(0, 1 - (at - .55) / .1)) : .12 + S(t * 2.1) * .08; rx('head', -s * .5 + S(t * 1.5) * .07, S(t * .8) * .2, S(t * 1.1) * .06); rx('jaw', s * .75) } // Fangpflanze klappt auf und schnappt zu
    const z = 1 + S(t * 3.4) * .04 + q * .1; B.body.scale.set(z, 2 - z, z); if (B.ring) B.ring.rotation.y += dt * (1.2 + q * 6) * (B.t2 && !B.core ? 12 : 1); if (B.core) { const u = 1 + Math.max(0, S(t * 5)) ** 6 * .14 + q * .1; B.core.scale.set(u, u, u) } rx('armL', -q * 2 - .2 + S(t * 2) * .1, 0, .2); rx('armR', -q * 2 - .2 - S(t * 2) * .1, 0, -.2);
  } else if (m.kind === 'snake') {
    const q = at >= 0 && at <= 1 ? (at < .55 ? -ease(at / .55) * .5 : lerp(-.5, 1, Math.min(1, (at - .55) / .12)) * (at > .75 ? 1 - (at - .75) / .25 : 1)) : 0; for (let i = 0; B['b' + i]; i++) rx('b' + i, 0, S(w * .9 - i * .75 + t * .8) * (.16 + sp * .26) + (i ? 0 : S(t) * .1)); rx('n1', .12 + q * .5 + S(t * 1.7) * .05, S(t * 1.1) * .14); rx('n2', -.18 + q * .55 + S(t * 1.7 - .7) * .06, S(t * 1.1 - .6) * .16); rx('head', .1 - q * .9, S(t * 1.1 - 1.2) * .15); rx('jaw', .08 + Math.abs(q) * .6);
  } else if (m.kind === 'golem') {
    B.hip.position.y = B.hip.userData.y + S(t * 1.7) * .1; const rd = dt * (at >= 0 ? 4 : .8); if (po.uhr) { B.ring.rotation.z -= rd * .5; B.core.rotation.z = -t * (at >= 0 ? 6 : .9) } else { B.ring.rotation.y += rd; if (!po.fest) { B.ring.position.y = .5 + S(t * 1.2) * .12; B.core.rotation.set(t * .7, t, 0) } } const z = 1 + S(t * 4) * .08 + (at > 0 ? .25 : 0); B.core.scale.set(z, z, z); const up = at >= 0 && at <= 1 ? (at < .65 ? ease(at / .65) : 1 - ease((at - .65) / .35)) : 0; rx('armL', -up * 2.3, 0, .1 + S(t * 1.7) * .06 + up * .3); rx('armR', -up * 2.3, 0, -.1 - S(t * 1.7) * .06 - up * .3); rx('foreL', -.15 - up * .3); rx('foreR', -.15 - up * .3); rx('body', at > .65 ? .3 * up : -up * .15, S(t * .7) * .06); rx('head', 0, S(t * .6) * .2);
  } else if (m.kind === 'turret') B.head.rotation.y = a.aim || 0;
  posture(m, a, t, w);
}
