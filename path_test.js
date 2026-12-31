// Stufenpfad, Skins, Attacke ab Stufe 30
const {chromium}=require('playwright'),assert=require('assert');
const IDS=['gnome','shield','mage','knight','archer','brokk','nia','tilda','oskar','rurik','kaz','yuki','grimm','freya','zara','bjorn'];
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:844,height:390},deviceScaleFactor:2,hasTouch:true}),errs=[];
p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&!/ERR_|manifest|CORS/.test(m.text())&&errs.push(m.text()));
await p.addInitScript(ids=>localStorage.getItem('runenturm')||localStorage.setItem('runenturm',JSON.stringify({ts:1,sel:1,own:ids,xp:{shield:2860,mage:90000,gnome:40000}})),IDS);
await p.goto('file://'+__dirname+'/index.html',{timeout:90000});await p.waitForTimeout(2500);
assert((await p.textContent('#info')).includes('Stufe 6'),'alte XP geben jetzt Stufe 6');
await p.screenshot({path:'shots/p0.png'});await p.tap('#tpath');await p.waitForTimeout(500);await p.screenshot({path:'shots/p1.png'});
assert.deepStrictEqual(await p.$$eval('#skins button',l=>l.map(b=>b.disabled)),[false,true,true]);
await p.evaluate(()=>{RT.act('sel',2);RT.act('path')});await p.locator('#skins button').nth(2).tap();await p.waitForTimeout(500);
assert.strictEqual(await p.evaluate(()=>JSON.parse(localStorage.getItem('runenturm')).sk.mage),2);
for(const [i,sk] of [[2,2],[0,1]]){await p.evaluate(([i,sk])=>{RT.act('sel',i);RT.act('path');RT.act('skin',sk);RT.act('back')},[i,sk]);await p.waitForTimeout(2500);await p.screenshot({path:`shots/sk${sk}.png`,clip:{x:272,y:20,width:300,height:370}})}
// jede Stufe-30-Attacke macht Schaden
await p.evaluate(ids=>{for(const id of ids)RT.S.xp[id]=90000},IDS);
for(let i=0;i<16;i++){await p.evaluate(i=>{RT.S.sel=i;RT.act('tplay',0)},i);await p.waitForTimeout(400);
 const r=await p.evaluate(()=>{RT.manual=1;const g=RT.g;const run=n=>{for(let k=0;k<n;k++){g.h.inv=9;g.foes.forEach(e=>e.hp=e.max=1e7);RT.step(1/30)}};run(120);for(let k=0;k<300&&!g.foes.length;k++)run(1);
  const set=()=>g.foes.forEach((e,j)=>{const a=g.h.rot+(j%3-1)*.15;const d=1.6+j%4;e.x=g.h.x+Math.sin(a)*d;e.z=g.h.z+Math.cos(a)*d;e.hp=e.max=1e7;e.dmg=0;e.born=1});
  set();run(2);g.h.xt=0;const n=g.h.xc;for(let k=0;k<60;k++){set();run(1)}RT.manual=0;return{id:g.h.def.id,lvl:g.h.lvl,casts:g.h.xc-n}});
 console.log(JSON.stringify(r),errs.join('|'));assert(r.lvl===50&&r.casts>=1,r.id);await p.evaluate(()=>RT.act('quit'))}
assert(!errs.length,errs);console.log('PFAD OK');await b.close()})();
