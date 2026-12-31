// Balance (Runa, Preise) und Wetter
const {chromium}=require('playwright'),assert=require('assert');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:844,height:390},deviceScaleFactor:2,hasTouch:true}),errs=[];
p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&!/ERR_|manifest|CORS/.test(m.text())&&errs.push(m.text()));
await p.addInitScript(()=>localStorage.setItem('runenturm',JSON.stringify({ts:1,sel:1,coins:6000})));await p.goto('file://'+__dirname+'/index.html');await p.waitForTimeout(2500);
await p.evaluate(()=>RT.act('play'));await p.waitForTimeout(4000);
const r=await p.evaluate(()=>{const g=RT.g,h=g.h;g.foes.forEach(e=>e.dmg=0);h.blk=99;h.inv=0;h.dgT=0;h.ult=1;return import0()||0;function import0(){}});
await p.keyboard.press('e');await p.waitForTimeout(600);
const s=await p.evaluate(()=>{const h=RT.g.h;return{spin:h.spin,ult:h.ult,dr:RT.g.S.dr}});assert(s.spin>0,'Wirbel aus');assert(s.ult===0,'Ulti lädt im Wirbel: '+s.ult);
await p.waitForFunction(()=>!(RT.g.h.spin>0),null,{timeout:60000});await p.waitForTimeout(2500);assert(await p.evaluate(()=>RT.g.h.ult>0),"Ulti lädt danach nicht");
await p.screenshot({path:'shots/13_wetter.png'});
const w=await p.evaluate(()=>RT.g.arena.wx);console.log('Wetter:',w,'dr',s.dr);
for(const f of[1,6,11,16,21]){await p.evaluate(f=>{RT.g.fl=f-1;RT.g.ph='travel';RT.g.pt=99;RT.g.foes.forEach(e=>e.hp=0)},f);await p.waitForTimeout(3500);
 console.log(await p.evaluate(()=>RT.g.fl+' '+RT.g.arena.wx));await p.screenshot({path:`shots/w${f}.png`})}
console.log('Fehler:',errs);assert(!errs.length);console.log('BALANCE OK');await b.close()})();
