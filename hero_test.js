// Jeder Held: Angriff und Ulti machen Schaden, keine Fehler
const {chromium}=require('playwright'),assert=require('assert');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:640,height:300},hasTouch:true}),errs=[];
p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&!/ERR_|manifest|CORS/.test(m.text())&&errs.push(m.text()));
await p.goto('file://'+__dirname+'/index.html',{timeout:90000});await p.waitForTimeout(2500);
for(let i=0;i<16;i++){await p.evaluate(i=>{RT.S.sel=i;RT.S.own=['gnome','shield','mage','knight','archer','brokk','nia','tilda','oskar','rurik','kaz','yuki','grimm','freya','zara','bjorn'];RT.act('tplay',0)},i);
 await p.waitForTimeout(600);
 const r=await p.evaluate(()=>{RT.manual=1;const g=RT.g;const run=n=>{for(let k=0;k<n;k++){g.h.inv=9;RT.step(1/30)}};
  run(120);const set=()=>g.foes.forEach((e,j)=>{const a=j*.7;e.x=g.h.x+Math.sin(a)*1.8;e.z=g.h.z+Math.cos(a)*1.8;e.hp=e.max=1e6;e.dmg=0;e.born=1});
  set();g.h.ult=0;g.dealt=0;for(let k=0;k<90;k++){set();run(1)}const atk=g.dealt;g.dealt=0;g.h.ult=1;RT.g.h.ult=1;dispatchEvent(new KeyboardEvent('keydown',{key:'e'}));dispatchEvent(new KeyboardEvent('keyup',{key:'e'}));for(let k=0;k<90;k++){set();run(1)}RT.manual=0;return{n:g.h.def.id,foes:g.foes.length,atk:Math.round(atk),ult:Math.round(g.dealt)}});
 console.log(JSON.stringify(r),errs.join('|'));assert(r.foes&&r.atk>0&&r.ult>0,r.n);await p.evaluate(()=>RT.act('quit'))}
assert(!errs.length,errs);console.log('HELDEN OK');await b.close()})();
