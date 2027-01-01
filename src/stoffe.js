// Materialbaukasten der Figuren: eine Tabelle je Stoff, kleine Shader-Bausteine, Feinabstimmung je Figur. Beschrieben in STIL.md
import * as T from 'three';

export const ZEIT = {value: 0}; // läuft mit dem Spiel, hält also in der Pause an
// weich: Licht läuft um Rundungen · tiefe: Haut schimmert an der Schattengrenze in der eigenen, kräftigeren Farbe · flaum: heller Saum wie bei Fell und Stoff
// glanz, schaerfe: Stärke und Größe des Spitzlichts · straehne: 1 = Lichtband quer über Haar statt Punkt · rand: Randlicht · rau: Zuschlag auf die Rauheit
// Reihenfolge = Klasse im vierten Byte der Normalen (tools/sculpt/klassen.py)
export const STOFFE = {
  glatt:    {weich: 0.06, tiefe: 0.35, flaum: 0, glanz: 0.3, schaerfe: 45, straehne: 0, rand: 1.1, rau: -0.05},
  haut:     {weich: 0.16, tiefe: 0.95, flaum: 0.03, glanz: 0.34, schaerfe: 30, straehne: 0, rand: 1.35, rau: -0.06},
  leder:    {weich: 0.04, tiefe: 0.25, flaum: 0.03, glanz: 0.34, schaerfe: 18, straehne: 0, rand: 0.8, rau: -0.08},
  holz:     {weich: 0.04, tiefe: 0.25, flaum: 0, glanz: 0.12, schaerfe: 14, straehne: 0, rand: 0.7, rau: 0},
  eisen:    {weich: 0, tiefe: 0, flaum: 0, glanz: 1.5, schaerfe: 70, straehne: 0, rand: 1.5, rau: -0.08},
  gold:     {weich: 0, tiefe: 0, flaum: 0, glanz: 2, schaerfe: 55, straehne: 0, rand: 1.4, rau: -0.1},
  stoff:    {weich: 0.12, tiefe: 0.5, flaum: 0.4, glanz: 0, schaerfe: 8, straehne: 0, rand: 0.8, rau: 0.08},
  haar:     {weich: 0.1, tiefe: 0.7, flaum: 0.25, glanz: 0.85, schaerfe: 48, straehne: 1, rand: 1.3, rau: 0},
  horn:     {weich: 0.1, tiefe: 0.6, flaum: 0, glanz: 0.45, schaerfe: 36, straehne: 0, rand: 1.1, rau: -0.08},
  schuppen: {weich: 0.06, tiefe: 0.7, flaum: 0, glanz: 0.7, schaerfe: 46, straehne: 0, rand: 1.5, rau: -0.12},
  glut:     {weich: 0.2, tiefe: 0.6, flaum: 0, glanz: 0.3, schaerfe: 40, straehne: 0, rand: 1, rau: 0},
  auge:     {weich: 0.2, tiefe: 0, flaum: 0, glanz: 2.6, schaerfe: 240, straehne: 0, rand: 0.3, rau: -0.2},
  stein:    {weich: 0.02, tiefe: 0.15, flaum: 0.05, glanz: 0.1, schaerfe: 12, straehne: 0, rand: 1, rau: 0.1},
};
// Abweichungen je Figur; was fehlt, kommt aus BASIS (streu: Farbunterschiede in der Fläche, 0 = aus)
const BASIS = {farbe: 1.1, rau: 1, metall: 1, relief: 1, glanz: 1, rand: 1, leuchten: 1, streu: .06};
export const FIGUR = {
  nia: {glanz: .8},   frost: {glanz: 1.5, rand: 1.3}, ooze: {glanz: 1.8, rand: 1.2}, grimm: {glanz: 1.2}, mage: {leuchten: 1.15},
  bones: {glanz: .7}, mirror: {glanz: 1.6}, knight: {leuchten: 1.15}, golem: {leuchten: 2.6},
};
const K = {value: Object.values(STOFFE).flatMap(s => [new T.Vector4(s.weich, s.tiefe, s.flaum, s.glanz), new T.Vector4(s.schaerfe, s.straehne, s.rand, s.rau)])};
export const figur = id => { const f = {...BASIS, ...FIGUR[id]}; return {f, u: {uK: K, uT: ZEIT, uF: {value: new T.Vector4(f.rau, f.metall, f.glanz, f.rand)}, uG: {value: new T.Vector3(f.leuchten, f.farbe, f.streu)}}} };

export const KOPF_V = `attribute float stoff;uniform vec4 uK[${K.value.length}];varying vec4 vA,vB;`;
export const ECKE = `{int k=int(stoff+.5)*2;vA=uK[k];vB=uK[k+1];}`;
export const KOPF_F = `varying vec4 vA,vB;uniform vec4 uF;uniform vec3 uG;uniform float uT;
float puls(float y){return 1.12+.22*sin(uT*2.3+y*3.1)+.08*sin(uT*5.7+y*7.);}
vec3 satt(vec3 c){return c*c/(max(c.r,max(c.g,c.b))+.02);}
vec3 farbe(vec3 c,float n){float y=dot(c,vec3(.3,.59,.11));return max(mix(vec3(y),c,uG.y),0.)*(1.+(n-.5)*uG.z*2.);}
// Lichtkante statt hartem Umbruch, dazu der Schimmer der Haut
vec3 weich(float l,vec3 c){float w=saturate((l+vA.x)/(1.+vA.x))-saturate(l),b=smoothstep(-.35,.05,l)*(1.-smoothstep(.05,.5,l));return c*w+satt(c)*b*vA.y;}
vec3 flaum(float nv,float l,vec3 c){return (c*.8+.06)*pow(1.-nv,2.5)*vA.z*(.35+.65*saturate(l+.4));}
// Spitzlicht als Punkt, bei Haar als Band quer zu den Strähnen
float spitz(vec3 N,vec3 H,vec3 auf){float p=pow(saturate(dot(N,H)),vB.x);vec3 t=normalize(auf-N*dot(auf,N)+1e-4);float h=dot(normalize(t+N*.12),H);return mix(p,pow(max(1.-h*h,0.),vB.x),vB.y);}
`;
// nach der Lichtrechnung von three: dort liegen Richtung, Farbe und Schatten der Sonne schon vor
export const LICHT = `
#if NUM_DIR_LIGHTS > 0
{vec3 L=directionalLights[0].direction,S=directionalLights[0].color,H=normalize(L+geometryViewDir),c=diffuseColor.rgb;float l=dot(geometryNormal,L),nv=saturate(dot(geometryNormal,geometryViewDir));
vec3 voll=saturate(l)*S*c*(1.-metalnessFactor)*RECIPROCAL_PI;float frei=saturate(dot(reflectedLight.directDiffuse,vec3(1.))/(dot(voll,vec3(1.))+.004));
float offen=mix(.35,1.,max(frei,1.-smoothstep(0.,.25,l)));
reflectedLight.directDiffuse+=S*RECIPROCAL_PI*(1.-metalnessFactor)*offen*(weich(l,c)+flaum(nv,l,c));
reflectedLight.indirectDiffuse*=mix(vec3(.66,.74,1.06),vec3(1.),saturate(l)*frei);
/* Porträtlicht: neutral aus Blickrichtung, damit Gesichter abends und nachts lesbar bleiben */
reflectedLight.indirectDiffuse+=c*(1.-metalnessFactor)*dot(S,vec3(RECIPROCAL_PI/3.))*.95*nv*(1.-.7*saturate(l)*frei);
reflectedLight.directSpecular+=S*mix(vec3(1.),c*1.6+.07,max(metalnessFactor,vB.y))*spitz(geometryNormal,H,(viewMatrix*vec4(0.,1.,0.,0.)).xyz)*vA.w*uF.z*frei*smoothstep(0.,.2,l)*.5;}
#endif
`;
