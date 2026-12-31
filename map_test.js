// Kartenformen: Held und Gegner bleiben auf dem Boden, Gegner finden den Weg, Sprungfeld trägt hinüber
const {chromium}=require('playwright'),assert=require('assert');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:844,height:390},deviceScaleFactor:2,hasTouch:true}),errs=[];
p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&!/ERR_|manifest|CORS/.test(m.text())&&errs.push(m.text()));
await p.goto('file://'+__dirname+'/index.html',{timeout:90000});await p.waitForTimeout(2500);
await p.evaluate(()=>RT.act('tplay',0));await p.waitForTimeout(500);
const seen={};
for(let fl=1;fl<60&&Object.keys(seen).length<4;fl++){if(fl%5===0)continue;
 const r=await p.evaluate(fl=>{RT.manual=1;RT.noRender=1;const g=RT.g;g.fl=fl-1;g.ph='travel';g.pt=99;for(let i=0;i<3&&g.fl!==fl;i++)RT.step(1/30);
  const A=g.arena;if(!A.pads.length&&!(A.rx===11))return{plain:1,key:''};const key=A.rx+'/'+A.rz+'/'+A.pads.length;
  const h=g.h;for(let i=0;i<60;i++){h.inv=9;RT.step(1/30)}
  // Held ganz hinten abstellen: kommen die Gegner an?
  let far=null;for(let i=0;i<300;i++){const [x,z]=A.spot(1);if(!far||z<far[1])far=[x,z]}
  h.x=far[0];h.z=far[1];const st=g.foes.filter(e=>e.d.ai==='melee');for(const e of g.foes){const [x,z]=[0,4];e.x=x;e.z=z;e.hp=e.max=1e9;e.dmg=0;e.born=1}
  let off=0,best=99;for(let i=0;i<360;i++){h.inv=9;h.x=far[0];h.z=far[1];h.jp=null;h.pcd=9;RT.step(1/30);g.foes.forEach(e=>{if(!e.air&&!A.inside(e.x,e.z,-.05))off++;if(e.d.ai==="melee"||e.d.ai==="slam"||e.d.ai==="leap"||e.d.ai==="boom")best=Math.min(best,Math.hypot(e.x-far[0],e.z-far[1]))})}
  // Sprungfeld
  let jumped=null;if(A.pads.length){const q=A.pads[0];h.x=q.x;h.z=q.z;h.pcd=0;g.input.x=g.input.z=0;for(let i=0;i<40;i++){h.inv=9;RT.step(1/30)}jumped=Math.hypot(h.x-q.tx,h.z-q.tz)<1}
  return{key,far,off,near:Math.round(best),melee:g.foes.filter(e=>["melee","slam","leap","boom"].includes(e.d.ai)).length,n:g.foes.length,jumped}},fl);
 if(r.plain)continue;if(seen[r.key])continue;seen[r.key]=1;console.log(fl,JSON.stringify(r));
 assert.strictEqual(r.off,0,'Gegner neben der Karte');assert(!r.melee||r.near<4,'Gegner kommen nicht an');assert(r.jumped!==false,'Sprung');
 await p.evaluate(()=>{const g=RT.g;g.h.x=0;g.h.z=2;g.cam.d=17;RT.noRender=0;RT.manual=0});await p.waitForTimeout(2600);await p.screenshot({path:`shots/m${Object.keys(seen).length}.png`})}
console.log('Formen:',Object.keys(seen),errs);assert(Object.keys(seen).length>=3&&!errs.length);console.log('KARTEN OK');await b.close()})();
