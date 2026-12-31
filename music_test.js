// 37 Stücke: vollständig, verschieden, passend gewählt und spielbar
const assert=require('assert');
(async()=>{const {TRACKS,pick}=await import('./src/tracks.js'),{BIOMES}=await import('./src/themes.js');const l=Object.values(TRACKS);assert(l.length>=20,l.length);assert.strictEqual(new Set(l.map(t=>t.bass+t.mel+t.bpm)).size,l.length);
for(const t of l){for(const d of[t.k,t.s,t.h])assert.strictEqual(d.length,16,t.n);for(const p of[t.bass,t.mel])assert(/^[0-9.]+$/.test(p)&&p.length%16===0,t.n+' '+p.length);assert(t.ch.length===4,t.n)}
const used=new Set();for(const {id:th} of BIOMES)for(let f=1;f<=15;f++)for(const wx of['clear','rain','fog','storm','snow'])used.add(pick(th,wx,f%5===0,f));used.add('menu');
assert.deepStrictEqual(Object.keys(TRACKS).filter(k=>!used.has(k)),[],'nie gespielt');console.log('MUSIK OK',l.length)})();
