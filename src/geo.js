// Geometrie-Baukasten: Grundformen, Sammel-Puffer (Batch) und Knochen-Figuren (Rig)
import {figur, KOPF_V, ECKE, KOPF_F, LICHT} from './stoffe.js';
import * as T from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';

const bend = (g, f) => { const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const v = f(p.getX(i), p.getY(i), p.getZ(i)); p.setXYZ(i, ...v) } g.computeVertexNormals(); return g };
const ext = (pts, d = .12, bevel = .05) => { const s = new T.Shape(); pts.forEach((p, i) => p.length === 2 ? (i ? s.lineTo(...p) : s.moveTo(...p)) : s.quadraticCurveTo(...p));
  const g = new T.ExtrudeGeometry(s, {depth: d, bevelEnabled: true, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 1, curveSegments: 5}); g.translate(0, 0, -d / 2); return g };
const lathe = (pts, n = 20) => new T.LatheGeometry(pts.map(p => new T.Vector2(...p)), n);
// geschliffene Klinge: Stationen [Höhe, halbe Breite, halbe Dicke], Grat in der Mitte, Breite auf z
const edge = st => { const p = [], at = ([y, w, t], k) => [[t, y, 0], [0, y, w], [-t, y, 0], [0, y, -w]][k % 4]; for (let i = 1; i < st.length; i++) for (let k = 0; k < 4; k++) { const [a, b, c, d] = [at(st[i - 1], k), at(st[i - 1], k + 1), at(st[i], k), at(st[i], k + 1)]; p.push(...a, ...c, ...b, ...b, ...c, ...d) } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setIndex(p.slice(0, p.length / 3).map((_, i) => i)); g.computeVertexNormals(); return g };
const LOCK = [[0, -.5], [.2, -.4], [.42, -.15], [.5, .12], [.42, .36], [.22, .47], [0, .5]];
export const G = {
  // Körperteile mit weichem Profil (Höhe 1, Radius .5)
  torso: lathe([[0, -.5], [.34, -.48], [.36, -.3], [.34, -.1], [.43, .12], [.5, .28], [.45, .42], [.22, .5], [0, .5]]),
  limb: lathe([[0, -.5], [.22, -.48], [.31, -.38], [.33, -.15], [.43, .1], [.5, .3], [.42, .45], [0, .5]], 14),
  cuff: lathe([[0, -.5], [.28, -.46], [.34, -.25], [.46, .15], [.5, .36], [.4, .47], [0, .5]], 14),
  head: lathe([[0, -.5], [.22, -.47], [.38, -.34], [.47, -.14], [.5, .08], [.46, .28], [.34, .42], [.17, .49], [0, .5]], 26),
  skirt: lathe([[0, -.45], [.5, -.5], [.45, -.18], [.33, .3], [.3, .5], [0, .5]]),
  bell: lathe([[0, -.5], [.24, -.5], [.27, .15], [.36, .35], [.5, .5], [.4, .5], [0, .42]]),
  lock: bend(lathe(LOCK, 10), (x, y, z) => { const u = .5 - y; return [x * (1 - u * u * .5) + u * u * .42, y, z * (1 - u * u * .5)] }),
  drop: lathe(LOCK, 14),
  smile: new T.TorusGeometry(.5, .11, 6, 14, 2.4).rotateZ(Math.PI + .37),
  b: new RoundedBoxGeometry(1, 1, 1, 1, .14), B: new T.BoxGeometry(1, 1, 1),
  s: new T.SphereGeometry(.5, 12, 9), S: new T.SphereGeometry(.5, 20, 14), h: new T.SphereGeometry(.5, 12, 6, 0, 6.2832, 0, 1.5708),
  c: new T.CylinderGeometry(.5, .5, 1, 9), C: new T.CylinderGeometry(.5, .5, 1, 16), y: new T.CylinderGeometry(.36, .5, 1, 9), Y: new T.CylinderGeometry(.5, .36, 1, 9),
  o: new T.CylinderGeometry(.5, .5, 1, 8).toNonIndexed(), k: new T.ConeGeometry(.5, 1, 9), K: new T.ConeGeometry(.5, 1, 6).toNonIndexed(),
  q: new T.CylinderGeometry(.5, .5, 1, 4, 1).toNonIndexed(), p: new T.ConeGeometry(.5, 1, 4).toNonIndexed(), P: new T.CylinderGeometry(.32, .5, 1, 4).toNonIndexed(),
  t: new T.TorusGeometry(.5, .08, 6, 14), r: new T.TorusGeometry(.5, .16, 6, 12), R: new T.TorusGeometry(.5, .035, 5, 28), u: new T.TorusGeometry(.5, .07, 8, 32),
  i: new T.IcosahedronGeometry(.5, 0), I: new T.IcosahedronGeometry(.5, 1), d: new T.OctahedronGeometry(.5, 0),
  rib: new T.TorusGeometry(.5, .07, 5, 10, 4.4).rotateZ(-.63).rotateX(1.5708),
  horn: bend(new T.ConeGeometry(.5, 1, 7, 6), (x, y, z) => { const u = y + .5; return [x + u * u * .7, u * (1 - u * .15), z] }),
  tail: new T.CylinderGeometry(.3, .5, 1, 8),
  axe: ext([[0, -.22], [.25, -.3], [.42, -.62], [.78, 0, .42, .62], [.25, .3], [0, .22]], .06, .03),
  sword: edge([[0, .13, .05], [.06, .2, .06], [.16, .15, .06], [.7, .17, .055], [1.2, .21, .05], [1.36, .29, .04], [1.39, .2, .045], [1.62, .15, .035], [1.95, .001, .004]]),
  heart: ext([[0, -.5], [.75, .1, .45, .42], [.15, .62, 0, .25], [-.15, .62, -.45, .42], [-.75, .1, 0, -.5]], .2, .08),
};
for (const k of ['o', 'K', 'q', 'p', 'P', 'i', 'I', 'd']) { if (G[k].index) G[k] = G[k].toNonIndexed(); G[k].computeVertexNormals() }

// Gröbere Formen für die Welt: Kleines und Fernes braucht weniger Dreiecke. fein: 1 = Arena, 2 = ferne Inseln
const KL = new T.SphereGeometry(.5, 8, 6), MI = new T.SphereGeometry(.5, 14, 10), RK = new T.TorusGeometry(.5, .07, 6, 18), RD = new T.TorusGeometry(.5, .035, 4, 16);
const grob = (g, s, f) => { const d = Math.max(...s) / f; return g === 'S' || g === 's' ? d < .4 ? KL : g === 's' || d < 1 ? f > 1 ? KL : G.s : MI : g === 'u' && d < 1.6 ? RK : g === 'R' && d < 1.2 ? RD : g === 'b' && (f > 1 || d < .16) ? G.B : g === 'C' && d < 1.2 ? G.c : G[g] };
const m = new T.Matrix4(), nm = new T.Matrix3(), v = new T.Vector3(), q = new T.Quaternion(), eu = new T.Euler(), c = new T.Color(), pv = new T.Vector3(), sv = new T.Vector3();
export class Batch {
  constructor() { this.P = []; this.N = []; this.C = []; this.X = []; this.S = []; this.W = []; this.I = []; this.xf = null; this.sw = null }
  // g: Form, col: Farbe, opt: {g: Leuchten, m: Metall, gr: Verlauf}; sw: [Höhe, Stärke] weht im Wind, steht als negatives Metall im Puffer
  add(g, col, pos = [0, 0, 0], rot = [0, 0, 0], scl = 1, opt = {}, bone = 0, off) {
    const s = typeof scl === 'number' ? [scl, scl, scl] : scl, geo = typeof g !== 'string' ? g : this.fein ? grob(g, s, this.fein) : G[g];
    m.compose(pv.set(...pos), rot.isQuaternion ? rot : q.setFromEuler(eu.set(...rot)), sv.set(...s)); if (this.xf) m.premultiply(this.xf);
    nm.getNormalMatrix(m); c.set(col); if (Batch.tint) opt = Batch.tint(c, opt); const base = this.P.length / 3, P = geo.attributes.position, N = geo.attributes.normal, gr = opt.gr ?? .3;
    const j = 1 + (Math.random() - .5) * .06, flip = m.determinant() < 0; let lo = 1e9, hi = -1e9;
    for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).applyMatrix4(m); this.P.push(v.x + (off ? off[0] : 0), v.y + (off ? off[1] : 0), v.z + (off ? off[2] : 0)); lo = Math.min(lo, v.y); hi = Math.max(hi, v.y);
      v.fromBufferAttribute(N, i).applyMatrix3(nm).normalize(); this.N.push(v.x, v.y, v.z); this.X.push(opt.g || 0, this.sw ? -Math.max(0, Math.abs(this.P[this.P.length - 2] - this.sw[0]) - .1) * this.sw[1] : opt.m || 0); this.S.push(bone, 0, 0, 0); this.W.push(1, 0, 0, 0) }
    const oy = off ? off[1] : 0;
    for (let i = 0; i < P.count; i++) { const u = (this.P[(base + i) * 3 + 1] - oy - lo) / (hi - lo || 1), k = j * (1.06 - gr * (1 - u)); this.C.push(c.r * k, c.g * k, c.b * k) }
    const n = geo.index ? geo.index.count : P.count; for (let i = 0; i < n; i += 3) { const a = [0, 1, 2].map(o => base + (geo.index ? geo.index.getX(i + o) : i + o)); this.I.push(a[0], a[flip ? 2 : 1], a[flip ? 1 : 2]) }
    return this;
  }
  // beidseitige Fläche aus Punkten; w(i) -> [[knochen,gewicht],...]
  poly(pts, tris, col, opt = {}, bone = 0, off = [0, 0, 0], w) {
    c.set(col); if (Batch.tint) opt = {...opt, ...Batch.tint(c, {})}; for (const side of [1, -1]) for (const t of tris) { const [A, B, D] = t.map(i => new T.Vector3(...pts[i])); const n = B.clone().sub(A).cross(D.clone().sub(A)).normalize().multiplyScalar(side); const base = this.P.length / 3;
      t.forEach((i, o) => { const p = pts[i], k = opt.shade ? opt.shade(i) : 1; this.P.push(p[0] + off[0], p[1] + off[1], p[2] + off[2]); this.N.push(n.x, n.y, n.z); this.C.push(c.r * k, c.g * k, c.b * k); this.X.push(opt.g || 0, 0);
        const ws = w ? w(i) : [[bone, 1]]; this.S.push(ws[0][0], ws[1] ? ws[1][0] : 0, 0, 0); this.W.push(ws[0][1], ws[1] ? ws[1][1] : 0, 0, 0) });
      this.I.push(base, base + (side > 0 ? 1 : 2), base + (side > 0 ? 2 : 1)) }
    return this;
  }
  build(skin) {
    const g = new T.BufferGeometry(), f = (n, a, s) => g.setAttribute(n, new T.Float32BufferAttribute(a, s));
    f('position', this.P, 3); f('normal', this.N, 3); f('color', this.C, 3); f('fx', this.X, 2);
    if (skin) { g.setAttribute('skinIndex', new T.Uint16BufferAttribute(this.S, 4)); f('skinWeight', this.W, 4) }
    g.setIndex(this.I); return g;
  }
}

// Eine Figur = ein SkinnedMesh = ein Draw-Call, egal wie viele Teile sie hat
export class Rig {
  constructor(kind) { this.kind = kind; this.b = new Batch(); this.bones = []; this.ix = {} }
  bone(n, par, pos) { const p = par ? this.bones[this.ix[par]] : null; this.ix[n] = this.bones.length; this.bones.push({n, par: p ? this.ix[par] : -1, pos, w: p ? p.w.map((a, i) => a + pos[i]) : [...pos]}); return this }
  p(bone, g, col, pos, rot, scl, opt) { this.b.add(g, col, pos, rot, scl, opt, this.ix[bone], this.bones[this.ix[bone]].w); return this }
  // spiegelt ein Teil auf beide Seiten (x -> -x)
  pp(bl, br, g, col, pos, rot = [0, 0, 0], scl, opt) { this.p(bl, g, col, pos, rot, scl, opt); return this.p(br, g, col, [-pos[0], pos[1], pos[2]], [rot[0], -rot[1], -rot[2]], scl, opt) }
  // weicher Umhang über drei Knochen
  cape(col, w, len, o = {}) {
    const R = 6, K = 5, pts = [], tr = [], z0 = o.z ?? -.2, y0 = o.y ?? .55; this.bone('cape', 'body', [0, y0, z0]).bone('cape2', 'cape', [0, -len * .5, 0]);
    for (let r = 0; r <= R; r++) for (let k = 0; k <= K; k++) { const u = r / R, s = k / K - .5; pts.push([s * w * (1 + u * .55), -u * len + (r === R ? (k % 2 ? .09 : -.03) * (o.torn || .5) : 0), -Math.cos(s * 3) * .07 - u * .12 + Math.sin(k * 2.3) * .035 * u]) }
    for (let r = 0; r < R; r++) for (let k = 0; k < K; k++) { const a = r * (K + 1) + k; tr.push([a, a + K + 1, a + 1], [a + 1, a + K + 1, a + K + 2]) }
    const a = this.ix.cape, b = this.ix.cape2; this.b.poly(pts, tr, col, {shade: i => 1.05 - Math.floor(i / (K + 1)) / R * .5 + (i % (K + 1) % 2) * .12}, 0, this.bones[a].w, i => { const u = Math.floor(i / (K + 1)) / R, f = Math.min(1, Math.max(0, (u - .3) / .4)); return [[a, 1 - f], [b, f]] });
    return this;
  }
  done() { this.geo = this.b.build(true); this.b = null; return this }
  // neue Instanz (teilt sich die Geometrie)
  make(mat) {
    const bs = this.bones.map(d => { const b = new T.Bone(); b.position.set(...d.pos); return b }); this.bones.forEach((d, i) => { if (d.par >= 0) bs[d.par].add(bs[i]) });
    const mesh = new T.SkinnedMesh(this.geo, mat), g = new T.Group(); bs.forEach((b, i) => { if (this.bones[i].par < 0) mesh.add(b) });
    const inv = this.bones.map(d => new T.Matrix4().makeTranslation(-d.w[0], -d.w[1], -d.w[2])); mesh.bind(new T.Skeleton(bs, inv), new T.Matrix4());
    mesh.castShadow = true; mesh.receiveShadow = true; mesh.frustumCulled = false; g.add(mesh);
    const B = {}; this.bones.forEach((d, i) => { B[d.n] = bs[i]; bs[i].userData.y = d.pos[1] }); return {rig: this, g, mesh, B, kind: this.kind, mv: this.mv, ph: Math.random() * 6, dispose() { mesh.skeleton.dispose() }};
  }
}

// gemeinsames Material: Eckfarben + Leuchten/Metall pro Ecke + Randlicht
let noise;
function noiseTex() { if (noise) return noise; const n = 512, d = new Uint8Array(n * n * 4), h = (x, y, s) => { x = ((x % s) + s) % s; y = ((y % s) + s) % s; const a = Math.sin(x * 127.1 + y * 311.7 + s) * 43758.5; return a - Math.floor(a) };
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { let a = 0, w = .5; for (const s of [8, 16, 32, 64, 128, 256]) { const u = x / n * s, t = y / n * s, i = Math.floor(u), j = Math.floor(t), f = u - i, g = t - j, F = f * f * (3 - 2 * f), H = g * g * (3 - 2 * g); a += w * ((h(i, j, s) * (1 - F) + h(i + 1, j, s) * F) * (1 - H) + (h(i, j + 1, s) * (1 - F) + h(i + 1, j + 1, s) * F) * H); w *= .55 } d.fill(Math.min(255, a * 235), (y * n + x) * 4, (y * n + x) * 4 + 4) }
  noise = new T.DataTexture(d, n, n); noise.wrapS = noise.wrapT = T.RepeatWrapping; noise.magFilter = T.LinearFilter; noise.minFilter = T.LinearMipmapLinearFilter; noise.generateMipmaps = true; noise.anisotropy = 8; noise.needsUpdate = true; return noise }
// Fotostudio nur für die Figuren: Lichtflächen, die sich in Gold und Eisen spiegeln. Die Welt behält ihr eigenes Umgebungslicht
export const STUDIO = {t: null, p: .56};
export function studio(R) { const s = new T.Scene(), add = (c, k, w, h, x, y, z) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({color: new T.Color(c).multiplyScalar(k), side: T.DoubleSide})); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m) };
  const r = new T.Mesh(new T.SphereGeometry(20, 24, 16), new T.MeshBasicMaterial({side: T.BackSide, vertexColors: true})), n = r.geometry.attributes.position, c = [], a = new T.Color(0x2a1f3a), b = new T.Color(0xb9c4ff), q = new T.Color(); for (let i = 0; i < n.count; i++) { q.lerpColors(a, b, (n.getY(i) / 20 + 1) / 2); c.push(q.r, q.g, q.b) } r.geometry.setAttribute('color', new T.Float32BufferAttribute(c, 3)); s.add(r);
  add(0xffe9c8, 9, 7, 5, 6, 8, 7); add(0xfff4e4, 6, 2, 9, -9, 3, 5); add(0xa58bff, 7, 2.5, 10, -7, 3, -8); add(0x8fd0ff, 5, 2.5, 10, 9, 2, -6); add(0xffa766, 1.6, 9, 4, 0, -8, 5);
  const p = new T.PMREMGenerator(R); STUDIO.t = p.fromScene(s, .02).texture; p.dispose(); s.traverse(o => { o.geometry?.dispose(); o.material?.dispose() }) }
export const WIND = {value: 0}, WET = {value: 0}, SNOW = {value: 0};
export function mkMat({rim = 0x8fb4ff, rimP = .5, flash = 0, tint = 0xffffff, tintP = 0, world = false, maps, id} = {}) {
  const M = new T.MeshStandardMaterial(maps ? {map: maps.c, normalMap: maps.n, normalScale: new T.Vector2(1, -1), roughnessMap: maps.o, roughness: 1} : {vertexColors: true, roughness: .78}), u = {uRim: {value: new T.Color(rim).multiplyScalar(rimP)}, uFlash: {value: flash}, uTint: {value: new T.Color(tint)}, uTintP: {value: tintP}, uNoise: {value: noiseTex()}, uWet: WET, uSnow: SNOW, uWind: WIND}, F = maps && figur(id);
  if (F) { Object.assign(u, F.u); M.normalScale.multiplyScalar(F.f.relief) }
  if (maps && STUDIO.t) { M.envMap = STUDIO.t; M.envMapIntensity = STUDIO.p }
  M.userData.u = u; if (maps) M.defines = {...M.defines, SCULPT: 1}; if (world) M.defines = {...M.defines, WORLDN: 1};
  M.onBeforeCompile = s => {
    Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n\n#ifdef SCULPT\n' + KOPF_V + '\n#else\nattribute vec2 fx;varying vec2 vFx;\n#endif\nvarying vec3 vWp;uniform float uWind;').replace('#include <begin_vertex>', '#include <begin_vertex>\n#ifdef SCULPT\n' + ECKE + '\n#else\nvFx=vec2(fx.x,max(fx.y,0.));\n#endif\n#ifdef WORLDN\nif(fx.y<0.){float wa=uWind*1.7+position.x*.35+position.z*.5;transformed.xz-=fx.y*vec2(sin(wa)+.45*sin(wa*2.7),.7*cos(wa*1.3)+.35*sin(wa*3.1));}\n#endif\nvWp=(modelMatrix*vec4(position,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n#ifdef SCULPT\nvec2 vFx;\n' + KOPF_F + '\n#else\nvarying vec2 vFx;\n#endif\nvarying vec3 vWp;uniform vec3 uRim,uTint;uniform float uFlash,uTintP;uniform sampler2D uNoise;uniform float uWet,uSnow;')
      .replace('#include <color_fragment>', `#include <color_fragment>
        #ifdef SCULPT
        vFx=texture2D(roughnessMap,vRoughnessMapUv).rb*vec2(1.8*uG.x*puls(vWp.y),uF.y);diffuseColor.rgb=farbe(diffuseColor.rgb,texture2D(uNoise,vRoughnessMapUv*3.).r);
        #endif
        #ifdef WORLDN
        float nz=texture2D(uNoise,vWp.xz*.17+vWp.y*.13).r+texture2D(uNoise,vWp.xz*.61+vWp.y*.37).r;diffuseColor.rgb*=mix(.62+nz*.42,1.,vFx.x);
        float flo=(1.-smoothstep(.12,.3,vWp.y))*smoothstep(-.12,-.04,vWp.y)*(1.-step(.05,vFx.x));
        float grain=texture2D(uNoise,vWp.xz*1.9).r-.5,crk=1.-smoothstep(.004,.022,abs(texture2D(uNoise,vWp.xz*.23+.37).r-.47));
        float pud=smoothstep(.45,.6,texture2D(uNoise,vWp.xz*.11).r);
        diffuseColor.rgb*=1.+flo*(grain*.55-crk*.42);
        vec3 fn=normalize(cross(dFdx(vWp),dFdy(vWp)));vec2 wp=abs(fn.y)>.7?vWp.xz:vec2(vWp.x+vWp.z,vWp.y);
        float wall=(1.-flo)*(1.-step(.05,vFx.x));
        float wg=texture2D(uNoise,wp*1.3).r-.5,wc=1.-smoothstep(.004,.02,abs(texture2D(uNoise,wp*.31+.61).r-.47));
        diffuseColor.rgb*=1.+wall*(wg*.45-wc*.3);
        diffuseColor.rgb*=1.-flo*uWet*(.18+.22*pud);
        diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.82,.89,1.),flo*uSnow*smoothstep(.42,.62,texture2D(uNoise,vWp.xz*.29).r)*.75);
        #endif
        diffuseColor.rgb=mix(diffuseColor.rgb,uTint*(.65+1.3*dot(diffuseColor.rgb,vec3(.3,.55,.15))),uTintP);diffuseColor.rgb*=1.-min(vFx.x*.6,.85);`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n#ifdef SCULPT\nroughnessFactor=clamp(roughnessFactor*uF.x+vB.w,.22,1.);\n#else\nroughnessFactor=mix(roughnessFactor,.34,vFx.y);\n#endif\n#ifdef WORLDN\nroughnessFactor=mix(roughnessFactor,.12,uWet*(1.-smoothstep(.12,.3,vWp.y))*smoothstep(.45,.6,texture2D(uNoise,vWp.xz*.11).r));\n#endif')
      .replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor=vFx.y*.8;')
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
        #ifdef SCULPT
        vec3 gc=diffuseColor.rgb*4.;
        #define RIMK (.16+.34*saturate(.55+.6*dot(normal,(viewMatrix*vec4(0.,1.,0.,0.)).xyz)))*vB.z*uF.w
        #else
        vec3 gc=vColor.rgb;
        #define RIMK 1.
        #endif
        float rm=pow(1.-saturate(dot(normal,normalize(vViewPosition))),3.);totalEmissiveRadiance+=gc*min(vFx.x*.62,1.05)+uRim*rm*RIMK+uFlash*vec3(1.,.93,.85);`).replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n#ifdef SCULPT\n' + LICHT + '#endif').replace('#include <opaque_fragment>', 'outgoingLight=clamp(outgoingLight,0.,12.);\n#include <opaque_fragment>');
  };
  return M;
}
const LOOK = {norm: {}, flash: {flash: .85}, ice: {rim: 0xbdf3ff, rimP: 1.5, tint: 0x7fd6ff, tintP: .85}, fire: {rim: 0xff7a1c, rimP: 1.7}, elite: {rim: 0xffb02e, rimP: 2.2}, rage: {rim: 0xff2a2a, rimP: 1.9}};
export const looks = (maps, id) => Object.fromEntries(Object.entries(LOOK).map(([k, o]) => [k, mkMat({...o, maps, id})]));
export const MAT = {...looks(), world: mkMat({rimP: 0, world: true})};
