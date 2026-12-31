// Balance (Runa, Preise), Türme und Wetter
const {chromium}=require('playwright'),assert=require('assert');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:844,height:390},deviceScaleFactor:2,hasTouch:true}),errs=[];
p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&!/ERR_|manifest|CORS/.test(m.text())&&errs.push(m.text()));
await p.addInitScript(()=>localStorage.getItem('runenturm')||localStorage.setItem('runenturm',JSON.stringify({ts:1,sel:1,coins:6000,best:26})));await p.goto('file://'+__dirname+'/index.html');await p.waitForTimeout(2500);
await p.tap('[data-a=play]');await p.waitForTimeout(600);await p.screenshot({path:'shots/t0.png'});
const lk=await p.$$eval('.tw',l=>l.slice(0,5).map(b=>!b.classList.contains('lk')));assert.deepStrictEqual(lk,[true,true,false,false,false],'alter Stand (Ebene 26): '+lk);
await p.locator('.tw').nth(1).tap();await p.tap('#tgo');await p.waitForTimeout(4000);
assert.strictEqual(await p.evaluate(()=>RT.g.tw),1);
await p.evaluate(()=>{const g=RT.g,h=g.h;g.foes.forEach(e=>e.dmg=0);h.ult=1});await p.keyboard.press('e');await p.waitForTimeout(600);
const s=await p.evaluate(()=>({spin:RT.g.h.spin,ult:RT.g.h.ult}));assert(s.spin>0,'Wirbel aus');assert(s.ult===0,'Ulti lädt im Wirbel');
for(let t=0;t<5;t++){await p.evaluate(t=>{const g=RT.g;g.tw=t;g.fl=14;g.ph='travel';g.pt=99},t);await p.waitForTimeout(1500);await p.evaluate(()=>{RT.manual=1;for(let i=0;i<120;i++){RT.g.h.inv=9;RT.step(1/30)}RT.manual=0});await p.waitForTimeout(1500);
 assert(await p.evaluate(()=>RT.g.foes.some(e=>e.d.boss&&e.d.id===RT.g.arena.th.bosses[2])),'Endboss fehlt in Turm '+t);
 console.log(await p.evaluate(()=>RT.g.arena.th.n+' '+RT.g.arena.wx+' '+RT.g.foes.filter(e=>e.d.boss).map(e=>e.d.id+' '+Math.round(e.max))));await p.screenshot({path:`shots/t${t+1}.png`})}
// Turm 2 gewinnen -> Turm 3 frei
await p.evaluate(()=>{const g=RT.g;g.tw=1;g.h.inv=999});
await p.evaluate(()=>{RT.manual=1;const g=RT.g;g.bossLeft=0;g.bud=0;g.pt=2;g.foes.forEach(e=>e.hp=0);for(let i=0;i<200&&g.ph!=='over';i++){g.h.inv=9;g.h.down=false;RT.step(1/30)}});
await p.waitForTimeout(1800);await p.screenshot({path:'shots/t6.png'});
await p.waitForSelector('#win:not([hidden])',{timeout:20000});assert.strictEqual(await p.textContent('#wt'),'Frostspitze bezwungen!');assert.strictEqual(await p.evaluate(()=>JSON.parse(localStorage.getItem('runenturm')).tc),2);
console.log('Fehler:',errs);assert(!errs.length);console.log('TÜRME OK');await b.close()})();
