// Gegnermuster: Goblin und Sturmbock springen, Giftschütze legt Pfützen, Vibration lässt sich abschalten
const {chromium}=require('playwright'),assert=require('assert');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:844,height:390},deviceScaleFactor:2}),errs=[];
p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&!/ERR_|manifest|CORS/.test(m.text())&&errs.push(m.text()));
await p.goto('file://'+__dirname+'/index.html');await p.waitForTimeout(2500);
await p.evaluate(()=>{RT.manual=1;RT.act('play');RT.act('tplay',0)});
const seen=await p.evaluate(()=>{const g=RT.g,out={jump:{},pool:0,max:0};for(let i=0;i<3600;i++){g.h.inv=9;g.h.ult=0;if(g.ph==='pick'){g.picked=g.gw;g.ph='fight'}if(g.wv<50&&g.ph!=='fight')g.ph='fight';g.ws=99;g.fl=10;g.bud=Math.max(g.bud,3);g.foes.forEach(e=>{if(e.born>5)e.hp=0;if(e.st==='j')out.jump[e.d.id]=1});if(g.pools.some(q=>!q.wave))out.pool=1;RT.step(1/30)}return out});
console.log(JSON.stringify(seen));assert(seen.jump.gob,'Goblin springt nie');assert(seen.pool,'keine Giftpfütze');
const t=await p.evaluate(()=>{const g=RT.g;const V=i=>[...document.querySelectorAll('.se')].find(x=>x.textContent.includes('Vibration')).querySelectorAll('button')[i].click();RT.act('set');const a=RT.S.vib;V(1);const b=RT.S.vib;V(0);const r=[a,b,RT.S.vib].map(Boolean);RT.act('back');RT.act('resume');return r});assert.deepStrictEqual(t,[true,false,true]);
await p.evaluate(()=>{RT.manual=0});await p.waitForTimeout(2500);await p.screenshot({path:'shots/mob.png'});
await p.evaluate(()=>{RT.manual=1;RT.g.h.n=1;RT.g.h.cd=0;RT.g.foes.forEach(e=>e.hp=e.max=1e6);const e=RT.g.foes[0];if(e){e.x=RT.g.h.x+1.5;e.z=RT.g.h.z}for(let i=0;i<8;i++){RT.g.h.inv=9;RT.step(1/30);RT.FX.tick(1/30,1/30)}RT.manual=0});await p.waitForTimeout(60);await p.screenshot({path:'shots/hieb.png'});
console.log('Fehler:',errs);assert(!errs.length);console.log('GEGNER OK');await b.close()})();
