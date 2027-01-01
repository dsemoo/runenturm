// Gebackene Welten (tools/welt/karte.py): Netze mit fertigem Licht in der Textur. Im Spiel kommen nur noch die Schatten der Figuren dazu
import * as T from 'three';
import {FX} from './fx.js';
import {warte} from './sculpt.js';
import {MAPS} from './maps.js';
// Himmel und Licht für die Figuren, passend zu LICHT in karte.py: Tag, Abend, Nacht. lampe = Größe der Lichtscheine
export const STIMMUNG = [
  {sky: 0x8fc0ea, fog: 0x9cc48a, sun: 0xffe6c0, sunI: 1.65, hemi: [0xcfe0ff, 0x6a7a4a], hemiI: .95, torch: 0xffb050, pt: 0xfff0b0, lampe: 1.1, zeit: 0},
  {sky: 0x8a5a9a, fog: 0xa86a5a, sun: 0xffb884, sunI: 1.8, hemi: [0xd0a8d8, 0x6a5040], hemiI: .9, torch: 0xffa040, pt: 0xffc070, lampe: 2, zeit: 1},
  {sky: 0x141a44, fog: 0x1a2650, sun: 0x8fb0ff, sunI: 1.5, hemi: [0x7a94f0, 0x2a2a50], hemiI: 1, torch: 0xffa040, pt: 0xffe08a, lampe: 2.8, zeit: 2}];
const held = {value: new T.Vector3()}; // Häuser zwischen Kamera und Held werden durchlässig
export const schau = (x, y, z) => held.value.set(x, y, z);
const wind = FX.uT, mat = (map, o = {}) => { const sh = T.ShaderLib.shadow, u = T.UniformsUtils.merge([T.UniformsLib.lights, T.UniformsLib.fog]); Object.assign(u, {map: {value: map}, held, wind});
  return new T.ShaderMaterial({lights: true, fog: true, uniforms: u, defines: {...(map && {BILD: ''}), ...(o.weg && {WEG: ''})}, side: o.side ?? T.FrontSide,
    vertexShader: sh.vertexShader.replace('#include <common>', `#include <common>
varying vec3 wp;uniform float wind;
#ifdef BILD
varying vec2 vU;
#else
attribute vec4 farbe;varying vec3 vC;
#endif`).replace('#include <beginnormal_vertex>', 'vec3 objectNormal=vec3(0.,1.,0.);').replace('#include <begin_vertex>', `#include <begin_vertex>
#ifdef BILD
vU=uv;
#else
vC=pow(farbe.rgb,vec3(2.2));{float a=wind*1.6+position.x*.35+position.z*.5;transformed.xz+=farbe.a*.05*vec2(sin(a)+.4*sin(a*2.7),.7*cos(a*1.3));}
#endif
wp=(modelMatrix*vec4(transformed,1.)).xyz;`),
    fragmentShader: sh.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 wp;uniform vec3 held;
#ifdef BILD
uniform sampler2D map;varying vec2 vU;
#else
varying vec3 vC;
#endif`).replace(/gl_FragColor = vec4\( color.*/, `
#ifdef WEG
{vec3 d=held-cameraPosition,a=wp-cameraPosition;float t=dot(a,d)/dot(d,d);if(t<.93&&wp.y>held.y-.5){float r=length(a-d*t),n=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))));float k=1.+max(0.,.9-t)*3.;if(n>smoothstep(k,k+.7,r))discard;}}
#endif
#ifdef BILD
vec3 c=texture2D(map,vU).rgb;
#else
vec3 c=vC;
#endif
c*=mix(mix(vec3(.72,.76,.9),vec3(.42,.46,.66),smoothstep(.04,.3,dot(c,vec3(.3,.6,.1)))),vec3(1.),getShadowMask());gl_FragColor=vec4(c*1.6,1.);`)}) };
// Bäche, Wasserfälle und See: fließende Streifen und Schaum, Licht je Ecke aus Blender. uv.x > 50 = See, farbe.a = Gefälle oder Ufernähe
const wasser = () => new T.ShaderMaterial({transparent: true, fog: true, side: T.DoubleSide, uniforms: Object.assign(T.UniformsUtils.clone(T.UniformsLib.fog), {wind}),
  vertexShader: `#include <common>
#include <fog_pars_vertex>
attribute vec4 farbe;varying vec4 vC;varying vec2 vU;varying vec3 wp;
void main(){vC=vec4(pow(farbe.rgb,vec3(2.2)),farbe.a);vU=uv;wp=position;vec4 mvPosition=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*mvPosition;
#include <fog_vertex>
}`,
  fragmentShader: `#include <common>
#include <fog_pars_fragment>
varying vec4 vC;varying vec2 vU;varying vec3 wp;uniform float wind;
float h2(vec2 p){p=fract(p*vec2(.1234,.3117));p+=dot(p,p+34.23);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float zell(vec2 p){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 g=vec2(x,y),o=vec2(h2(i+g),h2(i+g+7.7));o=.5+.38*sin(wind*.9+6.28*o);float d=length(g+o-f);if(d<a){b=a;a=d;}else b=min(b,d);}return b-a;}
void main(){float t=wind,F=vC.a;vec3 c;float a;
if(vU.x>50.){vec2 p=wp.xz;float n=vn(p*.35+t*.12),k=zell(p*.62+n*.8);c=mix(vec3(.02,.26,.42),vec3(.05,.47,.58),n);c+=vec3(.10,.26,.28)*smoothstep(.10,.02,k)*(.35+.65*n);
float w=F+.1*sin(t*1.3+n*7.)+.22*(vn(p*2.2+t*.25)-.5);c=mix(c,vec3(.80,.95,1.),smoothstep(.56,.62,w)*.85+.28*smoothstep(.30,.35,w)*step(w,.44));a=.94;}
else{float v=mix(1.5,5.5,F),l=vU.y-t*v,q=vU.x;float s=vn(vec2(q*5.5,l*mix(.9,.32,F)))*.6+vn(vec2(q*12.+3.,l*mix(1.6,.55,F)))*.4;
c=mix(vec3(.04,.42,.58),vec3(.22,.68,.86),s);float weiss=mix(smoothstep(.68,.74,s)*.6,smoothstep(.44,.60,s),F);weiss=max(weiss,smoothstep(.74,.92,abs(q)+.16*(s-.5))*.9);c=mix(c,vec3(.84,.96,1.),weiss);a=mix(.86,.95,F)*smoothstep(1.,.93,abs(q)+.06*s);}
gl_FragColor=vec4(c*min(vC.rgb*2.,vec3(1.5)),a);
#include <fog_fragment>
}`});
const bild = url => new T.TextureLoader().loadAsync(url).then(async t => { await t.image.decode?.().catch(() => {}); t.colorSpace = T.SRGBColorSpace; t.generateMipmaps = false; t.minFilter = T.LinearFilter; return new Promise(ok => warte.push([t, ok])) });
const roh = url => fetch(url).then(r => { if (!r.ok) throw Error(url); return r.arrayBuffer() });
function netz(b, farbe, uv) { const [n, m] = new Uint32Array(b, 0, 2), g = new T.BufferGeometry(); let o = 8; g.setAttribute('position', new T.BufferAttribute(new Float32Array(b, o, n * 3), 3)); o += n * 12; if (farbe) g.setAttribute('farbe', new T.BufferAttribute(new Uint8Array(farbe), 4, true)); if (!farbe || uv) { g.setAttribute('uv', new T.BufferAttribute(new Float32Array(b, o, n * 2), 2)); o += n * 8 } 
  // in Kacheln von 7 m, damit nur gezeichnet wird, was im Bild ist (im Hochformat rund ein Viertel)
  const I = new Uint32Array(b, o, m), P = g.attributes.position.array, K = new Map(); for (let i = 0; i < m; i += 3) { const a = I[i] * 3, k = Math.floor(P[a] / 7) * 99 + Math.floor(P[a + 2] / 7); let l = K.get(k); if (!l) K.set(k, l = []); l.push(I[i], I[i + 1], I[i + 2]) }
  return [...K.values()].map(l => { const q = new T.BufferGeometry(), v = new T.Vector3(), box = new T.Box3(); for (const n in g.attributes) q.setAttribute(n, g.attributes[n]); q.setIndex(new T.BufferAttribute(new Uint32Array(l), 1)); for (const i of l) box.expandByPoint(v.fromArray(P, i * 3)); q.boundingSphere = box.getBoundingSphere(new T.Sphere()); return q }) }
let da = null; // nur eine Welt im Speicher
// Fass, Kiste, Krug mit gebackenem Licht: je eins in der Mitte einer 7-m-Kachel, netz() trennt sie. null ohne Netz, dann gibt es keine
export const ladeDinge = zeit => globalThis.location?.protocol === 'file:' ? Promise.resolve(null) : Promise.all([roh('fig/dinge/netz.bin'), bild(`fig/dinge/koerper_${zeit}.webp`)]).then(([b, t]) => { const m = mat(t), geo = netz(b).sort((a, b) => a.boundingSphere.center.x - b.boundingSphere.center.x);
  return {bau(k) { const q = new T.Mesh(geo[k], m), g = new T.Group(); q.position.set(3.5 - k * 7, 0, -3.5); q.castShadow = true; return g.add(q) }, weg() { geo.forEach(q => q.dispose()); t.dispose(); m.dispose() }} }, () => null);
// liefert die Gruppe {g} oder wirft ohne Netz; dann bleibt der einfache Boden stehen
export function ladeWelt(id, zeit) { const k = id + zeit; if (da?.k === k) return da.p; if (globalThis.location?.protocol === 'file:') return Promise.reject(Error('lose Datei')); const alt = da, u = `fig/${id}/`, neu = da = {k};
  neu.p = Promise.all([...['netz', 'boden', 'weit', 'laub'].map(n => roh(u + n + '.bin')), roh(`${u}laub_${zeit}.bin`), ...['koerper', 'boden', 'weit'].map(n => bild(`${u}${n}_${zeit}.webp`)), ...(MAPS[id].nass ? ['wasser', 'wasser_' + zeit] : []).map(n => roh(u + n + '.bin'))]).then(([n, b, w, l, lf, tk, tb, tw, na, nf]) => { const g = new T.Group(); g.userData.welt = 1; for (const [geo, m] of [[netz(w), mat(tw)], [netz(b), mat(tb)], [netz(n), mat(tk, {weg: 1})], [netz(l, lf), mat(null, {weg: 1, side: T.DoubleSide})], ...(na ? [[netz(na, nf, 1), wasser()]] : [])]) for (const k of geo) { const q = new T.Mesh(k, m); q.receiveShadow = true; g.add(q) } return {g} });
  neu.p.catch(() => { if (da === neu) da = null }); alt?.p.then(({g}) => { const weg = () => g.traverse(o => { o.geometry?.dispose(); o.material?.uniforms.map?.value?.dispose(); o.material?.dispose() }); g.parent ? g.userData.weg = weg : weg() }, () => {}); return neu.p }
