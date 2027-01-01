// Shader-Paket: HDR-Bild, weiche Umgebungsschatten, Lichtstrahlen, Wolkenschatten, Spiegelungen auf nassem Boden, Leuchten, Farbstimmung
import * as T from 'three';
import {GRAD} from './themes.js';
import {FullScreenQuad} from 'three/examples/jsm/postprocessing/Pass.js';
import {WET} from './geo.js';
import {FX} from './fx.js';

const V = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const mk = (fragmentShader, uniforms, defines) => new T.ShaderMaterial({vertexShader: V, fragmentShader, uniforms, ...(defines && {defines}), depthTest: false, depthWrite: false, toneMapped: false});
const COMMON = `varying vec2 u;uniform highp sampler2D tD;uniform mat4 iVP,VP;uniform vec3 cp,sd,sc;uniform float t,cl;uniform vec2 px;
float ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
vec3 wpos(vec2 q,float d){vec4 p=iVP*vec4(vec3(q,d)*2.-1.,1.);return p.xyz/p.w;}
float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
float vn(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+1.),f.x),f.y);}
// Wolkenlöcher, entlang der Sonnenstrahlen projiziert
float cloud(vec3 p){vec2 q=p.xz-sd.xz/sd.y*p.y;float n=vn(q*.16+t*.09)*.62+vn(q*.38-t*.05)*.38;return mix(1.,smoothstep(.3,.62,n),cl);}`;
// halbe Auflösung: r = Umgebungsschatten, g = Lichtstrahlen
const LIGHT = COMMON + `uniform highp sampler2DShadow tS;uniform mat4 sm;uniform float rad;
void main(){float d=texture2D(tD,u).r;vec3 p=wpos(u,d);float j=ign(gl_FragCoord.xy);
float ao=0.;if(d<1.){vec3 n=normalize(cross(dFdx(p),dFdy(p)));if(dot(n,cp-p)<0.)n=-n;float R=.75,a0=j*6.283;
for(int i=0;i<AO;i++){float f=(float(i)+.5)/float(AO),a=a0+float(i)*2.4;vec2 q=u+vec2(cos(a),sin(a)*px.y/px.x)*rad*sqrt(f);vec3 v=wpos(q,texture2D(tD,q).r)-p;float l=dot(v,v);ao+=max(0.,dot(v,n)-.02)/(sqrt(l)+.01)*max(0.,1.-l/(R*R));}
ao=clamp(1.-ao*2.1/float(AO),0.,1.);}else ao=1.;
vec3 e=d<1.?p:cp+normalize(p-cp)*26.,r=e-cp;float top=(6.5-cp.y)/r.y,s0=cp.y>6.5?clamp(top,0.,1.):0.,s1=cp.y<6.5&&r.y>0.?min(top,1.):1.,v=0.;
for(int i=0;i<VS;i++){vec3 q=cp+r*mix(s0,s1,(float(i)+j)/float(VS));vec4 s=sm*vec4(q,1.);s.xyz/=s.w;float l=1.;if(all(greaterThan(s.xyz,vec3(0.)))&&all(lessThan(s.xyz,vec3(1.))))l=texture(tS,vec3(s.xy,s.z-.001));v+=l*cloud(q)*smoothstep(-6.,1.,q.y);}
gl_FragColor=vec4(ao,v/float(VS)*min((s1-s0)*length(r),9.)*.11,0.,1.);}`;
// halbe Auflösung: bis zu 16 farbige Lichter (Fackeln, Blumen, Geschosse) strahlen Boden, Wände und Figuren wirklich an
const TORCH = COMMON + `uniform vec4 lp[16];uniform vec3 lc[16];uniform int ln;
void main(){float d=texture2D(tD,u).r;if(d>=1.){gl_FragColor=vec4(0.);return;}vec3 p=wpos(u,d),n=normalize(cross(dFdx(p),dFdy(p)));if(dot(n,cp-p)<0.)n=-n;vec3 s=vec3(0.);
for(int i=0;i<16;i++){if(i>=ln)break;vec3 v=lp[i].xyz-p;float l=length(v),q=max(0.,1.-l/lp[i].w);if(q<=0.)continue;s+=lc[i]*q*q*(.25+.75*max(0.,dot(n,v/l)))*(1.+2.2*exp(-l*l*.9));}
gl_FragColor=vec4(s,1.);}`;
const DOWN = `varying vec2 u;uniform sampler2D t0;uniform vec2 px;uniform float th;vec3 g(float x,float y){vec3 c=min(texture2D(t0,u+vec2(x,y)*px).rgb,vec3(14.));if(th>0.){float m=max(c.r,max(c.g,c.b));c*=smoothstep(th*.6,th*1.6,m);}return c;}
void main(){vec3 c=g(0.,0.)*4.+g(-1.,-1.)+g(1.,-1.)+g(-1.,1.)+g(1.,1.);gl_FragColor=vec4(c/8.,1.);}`;
const UP = `varying vec2 u;uniform sampler2D t0,t1;uniform vec2 px;vec3 g(float x,float y){return texture2D(t0,u+vec2(x,y)*px).rgb;}
void main(){vec3 c=g(-2.,0.)+g(2.,0.)+g(0.,-2.)+g(0.,2.)+(g(-1.,1.)+g(1.,1.)+g(1.,-1.)+g(-1.,-1.))*2.;gl_FragColor=vec4(c/12.*.85+texture2D(t1,u).rgb,1.);}`;
const FINAL = COMMON + `uniform sampler2D tC,tL,tB,tT,tS1,tS2;uniform float wet,ex,vol,bl,tk,df,fz,ab,tf;uniform vec3 sky,cool,warm,gs,gw,gt;// Farbprofil des Turms: gs Sättigung, Kontrast, Randabdunklung · gw Weißabgleich · gt Farbe der Schatten
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 c=texture2D(tC,u).rgb;float d=texture2D(tD,u).r;vec3 p=wpos(u,d);
vec3 sh=c-texture2D(tS1,u).rgb;c=max(c+clamp(sh*.45,-.18*c,.22*c+.01),0.);// nachschärfen, ohne helle Säume
float z1=length(p-cp),bz=d>=1.?1.:max(smoothstep(-1.2,-7.,p.y)*tf,df>.5?smoothstep(1.6,6.,z1-fz):smoothstep(12.,24.,z1-fz)*.6);if(bz>.01)c=mix(c,texture2D(tS2,u).rgb,bz);
vec2 L=vec2(0.);float w=0.,z0=length(p-cp);for(int i=0;i<NB;i++){int j=NB<9?i*2:i;vec2 q=u+vec2(float(j%3)-1.,float(j/3)-1.)*px*2.;float dz=abs(length(wpos(q,texture2D(tD,q).r)-cp)-z0),k=1./(.05+dz);L+=texture2D(tL,q).rg*k;w+=k;}L/=w;
float hi=max(c.r,max(c.g,c.b));
float lit=1.;if(d<1.){float ao=mix(L.r,1.,smoothstep(1.,3.,hi));c*=mix(cool*.55,vec3(1.),ao);lit=cloud(p);c*=mix(cool*.5,warm,lit);vec3 T=texture2D(tT,u).rgb;c=c*(1.+T*tk)+T*.012;c=mix(c,sky*vec3(.4,.42,.46)*(.7+.6*vn(p.xz*.16+t*.05))+T*.03,smoothstep(-.6,-9.,p.y)*.8*ab*tf);}
// nasser Boden: Strahl an der Ebene spiegeln und durch das Bild verfolgen
if(p.y>-.14&&p.y<.13&&d<1.&&wet>.02){float pud=smoothstep(.42,.62,vn(p.xz*.55+3.)*.65+vn(p.xz*1.7)*.35)*.8+.2;
vec2 rp=(vec2(vn(p.xz*5.+t*1.3),vn(p.xz*5.-t*1.1))-.5)*.09;vec3 v=normalize(p-cp),r=reflect(v,normalize(vec3(rp.x,1.,rp.y)*vec3(clamp(-v.y*2.,.2,1.),1.,clamp(-v.y*2.,.2,1.))));float s=.12+ign(gl_FragCoord.xy)*.05,s0=0.;vec3 rc=sky*.55;
for(int i=0;i<RS;i++){vec3 q=p+r*s;vec4 e=VP*vec4(q,1.);vec2 k=e.xy/e.w*.5+.5;if(k.x<0.||k.x>1.||k.y>1.||k.y<0.)break;float dd=texture2D(tD,k).r;vec3 h=wpos(k,dd);float df=length(q-cp)-length(h-cp);if(df>0.&&df<.3+s*.35&&h.y>.12){// Treffer einkreisen und weich abtasten, sonst rastert die Spiegelung
float a=s0,b=s;for(int j=0;j<5;j++){float m=(a+b)*.5;q=p+r*m;e=VP*vec4(q,1.);vec2 g=e.xy/e.w*.5+.5;if(length(q-cp)>length(wpos(g,texture2D(tD,g).r)-cp)){b=m;k=g;}else a=m;}
vec2 E=smoothstep(vec2(0.),vec2(.06),k)*smoothstep(vec2(0.),vec2(.06),1.-k);vec3 bl4=(texture2D(tS1,k+px*vec2(2.,1.)).rgb+texture2D(tS1,k+px*vec2(-2.,-1.)).rgb+texture2D(tS1,k+px*vec2(1.,-3.)).rgb+texture2D(tS1,k+px*vec2(-1.,3.)).rgb)*.25;rc=mix(rc,min(bl4,vec3(4.)),E.x*E.y);break;}s0=s;s*=1.33;s+=.04;}
float gl=pow(max(0.,dot(r,normalize(sd))),60.);float f=.1+.9*pow(1.-max(0.,-v.y),2.5);c=mix(c,rc,clamp(wet*pud*f*1.5,0.,.75))+sc*gl*wet*pud*1.6*lit;}
c+=sc*max(0.,L.g-.12)*vol*ab;
c+=texture2D(tB,u).rgb*bl;
c/=1.+max(0.,dot(texture2D(tS2,u).rgb,vec3(.3,.59,.11))*ex-.22)*1.3;// große helle Flächen abdunkeln, feine Zeichnung bleibt: kein Turm und kein Wetter überstrahlt
c=aces(c*gw*ex);
float y=dot(c,vec3(.299,.587,.114));c*=mix(gt,vec3(1.),smoothstep(0.,.5,y));c=mix(vec3(y),c,gs.x);c=mix(c,c*c*(3.-2.*c),gs.y);c+=cool*.022*(1.-y);
vec2 q=(u-.5)*vec2(1.05,1.);c*=1.-dot(q,q)*gs.z;
c=pow(max(c,0.),vec3(1./2.2));c+=(ign(gl_FragCoord.xy)-.5)/255.;gl_FragColor=vec4(c,1.);}`;

export const Q = {on: 0, lo: 0}; // on: 0 aus, 1 an, 2 Ultra (Einstellung) · lo: sparsamer rechnen bei gleichem Aussehen
export function makePost(R, scene, cam, sun) {
  const ok = R.extensions.has('EXT_color_buffer_float') || R.extensions.has('EXT_color_buffer_half_float'), v2 = () => new T.Vector2(), sz = v2();
  const hf = o => new T.WebGLRenderTarget(4, 4, {type: T.HalfFloatType, depthBuffer: false, ...o});
  const torch = hf(), S1 = hf(), S2 = hf(), main = hf({depthBuffer: true, samples: 4}), light = hf(), B = Array.from({length: 5}, () => hf()), U = Array.from({length: 4}, () => hf());
  main.depthTexture = new T.DepthTexture(4, 4, T.UnsignedIntType); main.depthTexture.minFilter = main.depthTexture.magFilter = T.NearestFilter;
  const m4 = () => ({value: new T.Matrix4()}), v3 = () => ({value: new T.Vector3()}), col = () => ({value: new T.Color()});
  const c = {tD: {value: main.depthTexture}, iVP: m4(), VP: m4(), cp: v3(), sd: v3(), sc: col(), t: FX.uT, cl: {value: .75}, px: {value: v2()}};
  const lm = [0, 1, 2, 3].map(i => i && mk(LIGHT, {...c, px: {value: v2()}, tS: {value: null}, sm: m4(), rad: {value: .05}}, {AO: [0, 8, 14, 5][i], VS: [0, 6, 12, 4][i]}));
  const fm = [0, 1, 2, 3].map(i => i && mk(FINAL, {...c, tC: {value: main.texture}, tL: {value: light.texture}, tB: {value: U[0].texture}, tT: {value: torch.texture}, tS2: {value: S2.texture}, tS1: {value: S1.texture}, tk: {value: 5}, df: {value: 0}, fz: {value: 20}, ab: {value: 1}, tf: {value: 1}, wet: {value: 0}, ex: {value: .82}, vol: {value: .2}, bl: {value: .3}, sky: col(), cool: col(), warm: col(), gs: v3(), gw: v3(), gt: v3()}, {RS: [0, 9, 14, 5][i], NB: i > 2 ? 5 : 9}));
  const tm = mk(TORCH, {...c, lp: {value: Array.from({length: 16}, () => new T.Vector4())}, lc: {value: Array.from({length: 16}, () => new T.Vector3())}, ln: {value: 0}});
  const dn = mk(DOWN, {t0: {value: null}, px: {value: v2()}, th: {value: 0}}), up = mk(UP, {t0: {value: null}, t1: {value: null}, px: {value: v2()}}), fs = new FullScreenQuad(); let W = 0, H = 0, wetB = 0;
  const pass = (m, to) => { fs.material = m; R.setRenderTarget(to); fs.render(R) };
  const px = (m, w, h) => m.uniforms.px.value.set(1 / w, 1 / h);
  return {ok,
    theme(th) { const s = new T.Color(th.sun), lum = th.floor.reduce((a, h) => { const q = new T.Color(h); return a + (q.r * .3 + q.g * .59 + q.b * .11) / th.floor.length }, 0), dim = Math.min(1, .14 / lum); // helle Böden: Licht, Strahlen und Belichtung zurücknehmen, sonst überstrahlt das Bild
      const [sa, ko, vi, wb, ts] = GRAD[th.gr || th.id] || GRAD.crypt; c.sc.value.copy(s).lerp(new T.Color(1, .82, .55), .35); for (const f of fm) if (f) { f.uniforms.gs.value.set(sa, ko, vi); f.uniforms.gw.value.set(...wb); f.uniforms.gt.value.set(...ts); f.uniforms.sky.value.set(th.fog).lerp(new T.Color(1, 1, 1), .04).multiplyScalar(1.7); const k = f.uniforms.cool.value.set(th.hemi[0]); k.multiplyScalar(1 / Math.max(k.r, k.g, k.b)).lerp(new T.Color(.62, .74, 1), .45); f.uniforms.warm.value.copy(c.sc.value).lerp(new T.Color(1, 1, 1), .45).multiplyScalar(1.16); f.uniforms.vol.value = Math.min(.5, th.vol ?? .13) * dim; f.uniforms.ex.value = Math.min(th.ex ?? .9, .9 * dim ** .55); f.uniforms.tf.value = th.tf ?? 1; f.uniforms.tk.value = (th.tk ?? 5) * dim } c.cl.value = th.cl ?? .75; wetB = th.wet ?? .14 },
    // l = [x, y, z, Farbe, Größe, flackert]
    lights(l, x, z) { const t = FX.uT.value, q = l.map(a => [a, (a[0] - x) ** 2 + (a[2] - z) ** 2 - (a[6] || 0)]).sort((a, b) => a[1] - b[1]).slice(0, 16), k = new T.Color(); q.forEach(([a], i) => { tm.uniforms.lp.value[i].set(a[0], a[1] + .25, a[2], 1.4 + a[4] * 1.45); k.set(a[3]); const f = a[5] ? .88 + .12 * Math.sin(t * 9 + a[0] * 7) * Math.sin(t * 13.7 + a[2] * 3) : 1; tm.uniforms.lc.value[i].set(k.r, k.g, k.b).multiplyScalar(f * (a[7] || 1)) }); tm.uniforms.ln.value = q.length },
    render(menu, stage) { // stage: Figur vor Strahlen, dort gibt es weder Abgrund im Nebel noch Sonnenstrahlen am Boden
      R.getDrawingBufferSize(sz); if (sz.x !== W || sz.y !== H) { W = sz.x; H = sz.y; main.setSize(W, H); light.setSize(W >> 1, H >> 1); torch.setSize(W >> 1, H >> 1); S1.setSize(W >> 1, H >> 1); S2.setSize(W >> 2, H >> 2); B.forEach((b, i) => b.setSize(Math.max(2, W >> i + 1), Math.max(2, H >> i + 1))); U.forEach((b, i) => b.setSize(Math.max(2, W >> i + 1), Math.max(2, H >> i + 1))) }
      const k = Q.lo ? 3 : Q.on, l = lm[k], f = fm[k], ac = R.autoClear; R.setRenderTarget(main); R.render(scene, cam);
      c.VP.value.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); c.iVP.value.copy(c.VP.value).invert(); c.cp.value.copy(cam.position); c.sd.value.copy(sun.position).sub(sun.target.position).normalize();
      const s = sun.shadow.map; if (s) { l.uniforms.tS.value = s.depthTexture; l.uniforms.sm.value.copy(sun.shadow.matrix); l.uniforms.rad.value = .5 / cam.position.distanceTo(sun.target.position) * 1.1; px(l, W >> 1, H >> 1); pass(l, light) }
      px(tm, W >> 1, H >> 1); pass(tm, torch); dn.uniforms.th.value = 0; dn.uniforms.t0.value = main.texture; px(dn, W, H); pass(dn, S1); dn.uniforms.t0.value = S1.texture; px(dn, W >> 1, H >> 1); pass(dn, S2);
      f.uniforms.df.value = menu ? 1 : 0; f.uniforms.ab.value = stage ? 0 : 1; f.uniforms.fz.value = menu ? cam.position.length() : cam.position.distanceTo(sun.target.position);
      let src = main; B.forEach((b, i) => { dn.uniforms.t0.value = src.texture; dn.uniforms.th.value = i ? 0 : 1.05; px(dn, src.width, src.height); pass(dn, b); src = b });
      for (let i = 3; i >= 0; i--) { up.uniforms.t0.value = src.texture; up.uniforms.t1.value = B[i].texture; px(up, src.width, src.height); pass(up, U[i]); src = U[i] }
      f.uniforms.bl.value = menu ? .12 : .3; f.uniforms.wet.value = Math.min(1, wetB + WET.value * .75); px(f, W, H); pass(f, null); R.autoClear = ac },
  };
}
