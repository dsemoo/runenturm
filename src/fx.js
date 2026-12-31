// Effekte: Partikel, Trümmer, Bodenzeichen, Geschosse, Schadenszahlen, Kamerawackeln, Zeitlupe
import * as T from 'three';
import {G, MAT} from './geo.js';
const raw = h => new T.Color().setHex(typeof h === 'string' ? parseInt(h.slice(1), 16) : h, T.LinearSRGBColorSpace), R = Math.random;
const dummy = new T.Object3D(), tc = new T.Color(), tv = new T.Vector3();

class Points {
  constructor(n, add) {
    this.n = n; this.i = 0; this.d = Array.from({length: n}, () => ({t: 0})); const g = this.g = new T.BufferGeometry(); this.p = new Float32Array(n * 3); this.c = new Float32Array(n * 4); this.s = new Float32Array(n);
    g.setAttribute('position', new T.BufferAttribute(this.p, 3)); g.setAttribute('col', new T.BufferAttribute(this.c, 4)); g.setAttribute('size', new T.BufferAttribute(this.s, 1));
    this.m = new T.Points(g, new T.ShaderMaterial({transparent: true, depthWrite: false, blending: add ? T.AdditiveBlending : T.NormalBlending, uniforms: {k: FX.uK, lin: uLin},
      vertexShader: 'attribute vec4 col;attribute float size;varying vec4 v;uniform float k;void main(){v=col;vec4 p=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*p;gl_PointSize=min(400.,size*k/-p.z);}',
      fragmentShader: add ? 'uniform float lin;varying vec4 v;void main(){float d=length(gl_PointCoord-.5)*2.;float a=max(0.,1.-d);a=a*a+smoothstep(.45,.1,d)*.7;gl_FragColor=vec4(pow(mix(v.rgb,vec3(1.),smoothstep(.35,0.,d)*.35),vec3(lin))*(lin>1.?1.9:1.),a*v.a);}' : 'uniform float lin;varying vec4 v;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(pow(v.rgb,vec3(lin)),smoothstep(1.,.2,d)*v.a);}'}));
    this.m.frustumCulled = false; this.m.renderOrder = add ? 6 : 5;
  }
  add(x, y, z, vx, vy, vz, life, size, col, o) { const d = this.d[this.i = (this.i + 1) % this.n]; d.x = x; d.y = y + FX.hy(x, z); d.z = z; d.vx = vx; d.vy = vy; d.vz = vz; d.t = d.l = life; d.s = size; d.c = col; d.g = o?.g ?? 0; d.dr = o?.dr ?? 2; d.gr = o?.gr ?? -1; d.a = o?.a ?? 1 }
  tick(dt) { const {p, c, s, d} = this; let any = false; for (let i = 0; i < this.n; i++) { const q = d[i]; if (q.t <= 0) { s[i] = 0; continue } any = true; q.t -= dt; const f = Math.max(0, 1 - q.dr * dt); q.vx *= f; q.vz *= f; q.vy = q.vy * f - q.g * dt; q.x += q.vx * dt; q.y += q.vy * dt; q.z += q.vz * dt; if (q.y < .05 && q.g > 0) { q.y = .05; q.vy *= -.4 }
      const u = Math.max(0, q.t / q.l); p[i * 3] = q.x; p[i * 3 + 1] = q.y; p[i * 3 + 2] = q.z; c[i * 4] = q.c.r; c[i * 4 + 1] = q.c.g; c[i * 4 + 2] = q.c.b; c[i * 4 + 3] = Math.min(1, u * 2) * q.a; s[i] = q.s * (q.gr < 0 ? .3 + .7 * u : 1 + q.gr * (1 - u)) }
    this.m.visible = any; for (const k of ['position', 'col', 'size']) this.g.attributes[k].needsUpdate = true }
}

// ein Shader für alle flachen Zeichen: 0 Kreis-Warnung, 1 Kegel, 2 Linie, 3 Welle, 4 Hieb, 5 Runenkreis, 6 Schein, 7 Flüssigkeit
export const uLin = {value: 1}; // 1 = direkt auf den Schirm, 2.2 = ins HDR-Bild
// Bogenbrücken: Zeichen am Boden legen sich über den Bogen (a: Mitte+Richtung, b: halbe Länge, Breite, Höhe)
const BR = {a: {value: [0, 1, 2].map(() => new T.Vector4())}, b: {value: [0, 1, 2].map(() => new T.Vector3())}};
const DV = 'varying vec2 v;varying vec3 w;uniform vec4 bA[3];uniform vec3 bB[3];void main(){v=position.xz;w=(modelMatrix*vec4(position,1.)).xyz;float y=0.;for(int i=0;i<3;i++){vec2 d=w.xz-bA[i].xy;float u=dot(d,bA[i].zw),s=abs(d.x*bA[i].w-d.y*bA[i].z);if(bB[i].z>0.&&abs(u)<bB[i].x&&s<bB[i].y+.3){float t=u/bB[i].x;y=max(y,bB[i].z*pow(1.-t*t,1.4));}}w.y+=y*1.02;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}';
const DF = `varying vec2 v;varying vec3 w;uniform float m,p,h,a,ad,t,lin;uniform vec3 c;
float n2(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);vec4 s=fract(sin(vec4(0.,1.,57.,58.)+dot(i,vec2(1.,57.)))*43758.5);return mix(mix(s.x,s.y,f.x),mix(s.z,s.w,f.x),f.y);}
void main(){float r=length(v),al=0.;vec3 k=c;float an=atan(v.x,v.y);
if(m<.5){if(r>1.)discard;al=.16+.3*step(r,p)+.65*smoothstep(.9,.97,r)+.35*smoothstep(p-.12,p,r)*step(r,p);}
else if(m<1.5){float e=h-abs(an);if(r>1.||e<0.)discard;al=.15+.3*step(r,p)+.6*max(smoothstep(.93,.98,r),smoothstep(.05/max(r,.1),0.,e))+.3*smoothstep(p-.12,p,r)*step(r,p);}
else if(m<2.5){float z=v.y*.5+.5;al=.16+.32*step(z,p)+.6*smoothstep(.82,.95,abs(v.x));al*=smoothstep(1.,.96,z);}
else if(m<3.5){float d=abs(r-p);al=smoothstep(h,0.,d)*step(r,1.)*(1.-p*p*.7)+smoothstep(.3,0.,p-r)*step(r,p)*.25*(1.-p);k=mix(c,vec3(1.),smoothstep(h*.4,0.,d)*.6);}
else if(m<4.5){float e=h-abs(an);if(r>1.||e<0.)discard;float q=clamp(.5-an*sign(ad-5.)/(2.*h),0.,1.),tl=p*2.3-q;float lit=step(0.,tl)*smoothstep(1.25,0.,tl);
float th=.1+.55*smoothstep(.9,0.,tl),b=smoothstep(1.-th,1.-th*.35,r)*smoothstep(1.,.975,r),core=smoothstep(.055,0.,abs(r-.94))*lit;
al=min(1.,(b*lit*1.35+core*.8)*(1.-p*p))*smoothstep(0.,.1,e);k=mix(c.gbr*.55+c*.45,c*1.5,smoothstep(1.-th,.93,r));k=mix(k,vec3(1.),core);}
else if(m<5.5){if(r>1.)discard;float s=an+t*.6,s2=an-t*.9;al=smoothstep(.035,.0,abs(r-.95))+smoothstep(.02,.0,abs(r-.74))+step(.5,fract(s*3.8197))*step(.2,fract(s*3.8197*4.))*smoothstep(.07,.05,abs(r-.845))*.8;al+=smoothstep(.03,0.,abs(r*cos(mod(s2,2.0944)-1.0472)-.36))*step(r,.73)*.8+.1*(1.-r);}
else if(m<6.5){al=pow(max(0.,1.-r),2.);}
else if(m>7.5){float i=h+(1.-h)*p;if(r>1.||r<h)discard;al=.16+.3*step(r,i)+.65*smoothstep(.95,.985,r)+.65*smoothstep(h+.05,h+.015,r)+.35*smoothstep(i-.1,i,r)*step(r,i);}
else{float q=n2(w.xz*1.4+t*vec2(.25,.12))*.6+n2(w.xz*3.1-t*vec2(.2,.35))*.4;float e=r+(q-.5)*.28;if(e>1.)discard;al=smoothstep(1.,.86,e)*.92;k=mix(c*.42,c*1.15,smoothstep(.35,.75,q));k=mix(k,vec3(1.,.96,.8),smoothstep(.72,.86,q)*.6);k=mix(k,c*.25,smoothstep(.82,.95,e)*.7);}
if(m<2.5||m>7.5){float f=smoothstep(.7,.78,p),bl=step(.5,fract(p*13.));al+=f*(.14+.22*bl);k=mix(k,vec3(1.,.93,.7),f*bl*.75);}
al*=a;if(lin>1.)k=pow(max(k,0.),vec3(lin))*(ad>.5?1.7:m>6.5?1.25:1.);gl_FragColor=vec4(k*al,al*(ad>.5?0.:1.));}`;
const plane = new T.PlaneGeometry(2, 2, 14, 14).rotateX(-Math.PI / 2); // lokale z zeigt nach +z
{ const p = plane.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, 0) }

export const FX = {
  hy: () => 0, setBridges(l) { for (let i = 0; i < 3; i++) { const q = l[i]; q ? (BR.a.value[i].set(q.x, q.z, q.ux, q.uz), BR.b.value[i].set(q.L, q.w, q.h)) : BR.b.value[i].set(1, 1, 0) } this.hy = !l.length ? () => 0 : (x, z) => { let y = 0; for (const b of l) { const u = (x - b.x) * b.ux + (z - b.z) * b.uz, v = Math.abs((x - b.x) * b.uz - (z - b.z) * b.ux); if (Math.abs(u) < b.L && v < b.w + .3) { const t = u / b.L; y = Math.max(y, b.h * (1 - t * t) ** 1.4) } } return y } },
  uK: {value: 600}, uT: {value: 0}, shakeV: 0, stopT: 0, nums: [], decals: [], shots: {}, time: 0,
  init(scene, ov) {
    this.scene = scene; this.ov = ov; this.cx = ov.getContext('2d'); this.glow = new Points(1100, true); this.smoke = new Points(260, false); scene.add(this.smoke.m, this.glow.m);
    this.deb = new T.InstancedMesh(inst('i'), new T.MeshStandardMaterial({roughness: .7}), 170); this.deb.castShadow = true; this.db = Array.from({length: 170}, () => ({t: 0})); this.di = 0;
    this.light = new T.PointLight(0xffffff, 0, 14, 1.6); scene.add(this.light);
    const gm = new T.MeshStandardMaterial({vertexColors: false, emissive: 0xffffff, emissiveIntensity: 0, roughness: .4}); gm.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance+=diffuseColor.rgb*.55;') };
    const mk = (n, g, c) => { const m = this.shots[n] = new T.InstancedMesh(g, gm, c); m.n = 0; m.castShadow = false };
    mk('orb', G.I, 180); mk('arrow', arrowGeo(), 90); mk('axe', axeGeo(), 24); mk('raven', ravenGeo(), 60); mk('gem', G.d, 140); mk('heart', G.heart, 20); mk('blade', bladeGeo(), 60);
    for (const m of [this.deb, ...Object.values(this.shots)]) { m.setColorAt(0, tc.set(0xffffff)); m.count = 0; m.frustumCulled = false; scene.add(m) }
  },
  // ---------- Partikel ----------
  burst(x, y, z, col, n = 10, sp = 5, size = .5, life = .5, o) { const c = raw(col); for (let i = 0; i < n; i++) { const a = R() * 6.283, u = R() * 1.6 - .5, s = sp * (.35 + R() * .75); this.glow.add(x, y, z, Math.cos(a) * s, u * s * .8 + 1, Math.sin(a) * s, life * (.5 + R() * .7), size * (.5 + R() * .8), c, o || {g: 7}) } },
  puff(x, y, z, col, n = 6, sp = 2, size = 1, life = .7) { const c = raw(col); for (let i = 0; i < n; i++) { const a = i / n * 6.283 + R(); this.smoke.add(x + Math.cos(a) * .2, y + R() * .2, z + Math.sin(a) * .2, Math.cos(a) * sp, .5 + R(), Math.sin(a) * sp, life * (.7 + R() * .5), size * (.6 + R() * .6), c, {gr: 1.1, a: .26, dr: 3}) } },
  spark(x, y, z, col, size = .4, life = .35, vy = .6) { this.glow.add(x, y, z, (R() - .5) * .8, vy * R(), (R() - .5) * .8, life, size, raw(col), {dr: 1}) },
  debris(x, y, z, col, n = 7, sp = 5) { for (let i = 0; i < n; i++) { const d = this.db[this.di = (this.di + 1) % 170], a = R() * 6.283, s = sp * (.3 + R() * .8); Object.assign(d, {x, y: y + R() * .5, z, vx: Math.cos(a) * s, vy: 3 + R() * 5, vz: Math.sin(a) * s, r: R() * 6, w: (R() - .5) * 18, t: .9 + R() * .6, s: .1 + R() * .17}); this.deb.setColorAt(this.di, tc.set(col).multiplyScalar(.7 + R() * .5)) } this.deb.instanceColor.needsUpdate = true },
  boom(x, z, r, col, y = .5) { this.decal({m: 3, x, z, r: r * 1.25, c: col, life: .38, add: 1}); this.decal({m: 6, x, z, r: r * 1.3, c: col, life: .3, add: 1, a: 1.2}); this.burst(x, y, z, col, 12 + r * 5, 3 + r * 2.2, .55 + r * .12, .55); this.puff(x, .3, z, 0x6a6078, 4, r * 1.5, r * .7); this.flash(x, 1.4, z, col, 26 + r * 8) },
  bolt(x1, z1, x2, z2, col = 0x9fd8ff) { const c = raw(col), l = Math.hypot(x2 - x1, z2 - z1), n = Math.min(34, 8 + l * 5 | 0); let ox = 0, oz = 0; for (let i = 0; i <= n; i++) { const u = i / n, e = Math.sin(u * 3.14); if (i % 3 === 0) { ox = (R() - .5) * .8 * e; oz = (R() - .5) * .8 * e } this.glow.add(x1 + (x2 - x1) * u + ox, 1 + (R() - .5) * .25, z1 + (z2 - z1) * u + oz, 0, 0, 0, .14 + R() * .12, .55, c) } this.burst(x2, 1, z2, col, 5, 4, .4, .25) },
  flash(x, y, z, col, p) { if (p < this.light.intensity) return; this.light.position.set(x, y, z); this.light.color.set(col); this.light.intensity = p },
  shakeK: 1, showNum: true,
  shake(a) { this.shakeV = Math.min(1.1, Math.max(this.shakeV, a * this.shakeK)) },
  stop(s) { this.stopT = Math.max(this.stopT, s) },
  // ---------- Bodenzeichen ----------
  decal(o) {
    let d = this.free?.pop(); if (!d) { d = new T.Mesh(plane, new T.ShaderMaterial({vertexShader: DV, fragmentShader: DF, transparent: true, depthWrite: false, side: T.DoubleSide, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, uniforms: {bA: BR.a, bB: BR.b, m: {value: 0}, p: {value: 0}, h: {value: 1}, a: {value: 1}, ad: {value: 0}, t: this.uT, lin: uLin, c: {value: new T.Color()}}})); d.frustumCulled = false; this.scene.add(d) }
    const u = d.material.uniforms; u.m.value = o.m; u.p.value = 0; u.h.value = o.m === 3 ? Math.min(.14, .5 / o.r) : o.h ?? 1; u.a.value = o.a ?? 1; u.ad.value = o.add ? (o.flip ? 4 : 6) : 0; u.c.value.copy(raw(o.c)); d.position.set(o.x, o.y ?? .05 + this.decals.length % 9 * .004, o.z); d.rotation.set(0, o.dir || 0, 0);
    if (o.m === 2) { d.scale.set(o.w, 1, o.l / 2); d.position.x += Math.sin(o.dir) * o.l / 2; d.position.z += Math.cos(o.dir) * o.l / 2 } else d.scale.set(o.r, 1, o.r);
    d.renderOrder = o.m === 7 ? 1 : o.add ? 4 : 3; d.visible = true; const e = {d, t: 0, life: o.life, m: o.m, a: o.a ?? 1, ...(o.ex || {})}; this.decals.push(e); return e },
  drop(e) { const i = this.decals.indexOf(e); if (i >= 0) { this.decals.splice(i, 1); e.d.visible = false; (this.free ||= []).push(e.d) } },
  // ---------- Geschosse und Beute (Instanzen) ----------
  shot(n, x, y, z, ry, sc, col, rx = 0, rz = 0) { const m = this.shots[n]; if (m.n >= m.instanceMatrix.count) return; dummy.position.set(x, y + this.hy(x, z), z); dummy.rotation.set(rx, ry, rz, 'YXZ'); if (sc.length) dummy.scale.set(...sc); else dummy.scale.setScalar(sc); dummy.updateMatrix(); m.setMatrixAt(m.n, dummy.matrix); m.setColorAt(m.n++, tc.set(col)) },
  // ---------- Zahlen ----------
  num(x, y, z, s, col, size = 17, o) { if (!this.showNum && typeof s === 'number') return; if (this.nums.length > 46) this.nums.shift(); this.nums.push({x: x + (R() - .5) * .5, y: y + this.hy(x, z), z, s: String(s), c: col, k: size, t: 0, l: o?.l || .75, vx: (R() - .5) * 1.4, o}) },
  tick(dt, rdt) {
    this.time += dt; this.uT.value = this.time; this.glow.tick(dt); this.smoke.tick(dt); this.light.intensity *= Math.exp(-dt * 9); if (this.light.intensity < .05) this.light.intensity = 0; this.shakeV *= Math.exp(-rdt * 7); this.stopT = Math.max(0, this.stopT - rdt);
    let n = 0; for (let i = 0; i < 170; i++) { const d = this.db[i]; if (d.t > 0) { d.t -= dt; d.vy -= 20 * dt; d.x += d.vx * dt; d.y += d.vy * dt; d.z += d.vz * dt; if (d.y < .1) { d.y = .1; d.vy *= -.42; d.vx *= .6; d.vz *= .6; d.w *= .5 } d.r += d.w * dt; n = i + 1 } const s = d.t > 0 ? d.s * Math.min(1, d.t * 3) : 0; dummy.position.set(d.x || 0, d.y || 0, d.z || 0); dummy.rotation.set(d.r || 0, (d.r || 0) * .7, 0); dummy.scale.set(s * 1.5, s, s); dummy.updateMatrix(); this.deb.setMatrixAt(i, dummy.matrix) } this.deb.count = n; this.deb.instanceMatrix.needsUpdate = true;
    for (const e of [...this.decals]) { e.t += dt; const u = e.d.material.uniforms, p = Math.min(1, e.t / e.life); u.p.value = p; if (e.m === 6 || e.m === 5) u.a.value = e.a * Math.min(1, (1 - p) * (e.m === 5 ? 4 : 1), e.m === 5 ? e.t * 4 : 1); if (e.m === 7) u.a.value = Math.min(1, e.t * 3, (e.life - e.t) * 2); if (e.t >= e.life) this.drop(e) }
  },
  flush() { for (const m of Object.values(this.shots)) { m.count = m.n; m.n = 0; if (m.count) { m.instanceMatrix.needsUpdate = true; m.instanceColor.needsUpdate = true } } },
  proj(cam, x, y, z) { tv.set(x, y, z).project(cam); return [(tv.x * .5 + .5) * this.W, (-tv.y * .5 + .5) * this.H, tv.z] },
  // 2D-Ebene: Zahlen und Balken
  overlay(cam, dt, bars) {
    const c = this.cx; c.setTransform(this.dpr, 0, 0, this.dpr, 0, 0); c.clearRect(0, 0, this.W, this.H); c.textAlign = 'center'; c.lineJoin = 'round'; bars(c);
    for (const n of this.nums) { n.t += dt; n.x += n.vx * dt; n.y += dt * 1.9 * (1 - n.t / n.l * .6); const [x, y] = this.proj(cam, n.x, n.y, n.z), u = n.t / n.l, k = n.k * (u < .16 ? .5 + u * 5.6 : 1.4 - Math.min(.4, (u - .16) * 1.6)); c.globalAlpha = Math.min(1, (1 - u) * 3); c.font = `800 ${k | 0}px Alegreya,sans-serif`; c.lineWidth = Math.max(3, k * .2); c.strokeStyle = 'rgba(12,8,18,.85)'; c.strokeText(n.s, x, y); c.fillStyle = n.c; c.fillText(n.s, x, y) }
    c.globalAlpha = 1; this.nums = this.nums.filter(n => n.t < n.l) },
  clear() { for (const e of [...this.decals]) this.drop(e); this.nums.length = 0; for (const p of [this.glow, this.smoke]) for (const d of p.d) d.t = 0; for (const d of this.db) d.t = 0 },
};
function inst(k) { return G[k] }
function merge(parts) { const P = [], N = []; for (const [g, m] of parts) { const q = (g.index ? g.toNonIndexed() : g.clone()).applyMatrix4(m); P.push(...q.attributes.position.array); N.push(...q.attributes.normal.array) } const o = new T.BufferGeometry(); o.setAttribute('position', new T.Float32BufferAttribute(P, 3)); o.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); return o }
const mx = (p, r, s) => new T.Matrix4().compose(new T.Vector3(...p), new T.Quaternion().setFromEuler(new T.Euler(...r)), new T.Vector3(...s)), H = Math.PI / 2;
const arrowGeo = () => merge([[G.c, mx([0, 0, 0], [H, 0, 0], [.05, .8, .05])], [G.p, mx([0, 0, .5], [H, 0, 0], [.16, .28, .16])], [G.B, mx([0, 0, -.36], [0, 0, 0], [.2, .02, .2])], [G.B, mx([0, 0, -.36], [0, 0, H], [.2, .02, .2])]]);
const axeGeo = () => merge([[G.c, mx([0, 0, 0], [H, 0, 0], [.07, 1, .07])], [G.axe, mx([.02, 0, .32], [H, 0, 0], [.45, .5, .8])], [G.axe, mx([-.02, 0, .32], [H, Math.PI, 0], [.45, .5, .8])]]);
const ravenGeo = () => merge([[G.d, mx([0, 0, 0], [0, 0, 0], [.22, .2, .7])], [G.K, mx([.32, .08, -.05], [H, 0, -1.25], [.3, .7, .05])], [G.K, mx([-.32, .08, -.05], [H, 0, 1.25], [.3, .7, .05])], [G.K, mx([0, 0, -.42], [H, 0, 0], [.24, .3, .05])]]);
const bladeGeo = () => merge([[G.q, mx([0, .2, 0], [0, 0, 0], [.22, 1.1, .06])], [G.p, mx([0, -.45, 0], [Math.PI, 0, 0], [.22, .3, .06])], [G.B, mx([0, .78, 0], [0, 0, 0], [.5, .08, .1])], [G.c, mx([0, .95, 0], [0, 0, 0], [.07, .3, .07])]]);
