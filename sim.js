// Simuliert ganze Läufe mit dem Testspieler: node sim.js "Türme" "Helden" [Ausbau 0-10] [Stufe] [Läufe] [Können 0-1]
// Ausgabe: erreichte Ebene je Lauf, Siege, Spielzeit. Beispiel: node sim.js 0,1 0,1,2 2 5 3 .8
const {chromium}=require('playwright'),bot=require('./bot.js');
const [,,tw='0',he='0,1',up='0',lv='1',n='2',sk='.85']=process.argv,L=s=>s.split(',').map(Number);
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),jobs=[],res={};let F=0,N=0;
const ids=[...require('fs').readFileSync(__dirname+'/src/data.js','utf8').matchAll(/{id: '(\w+)', x30/g)].map(m=>m[1]);
const print=([t,h])=>{const l=res[[t,h]],w=l.filter(r=>r.ph==='over'&&r.boss>2).length;l.forEach(r=>{F+=r.fl;N++});console.log('T'+t,ids[h].padEnd(7),'Ø'+(l.reduce((a,r)=>a+r.fl,0)/l.length).toFixed(1).padStart(5),'Siege',w+'/'+l.length,'Ebenen',l.map(r=>r.fl).join(' '),'Splitter',l.map(r=>r.c).join(' '),'Zeit Ø',Math.round(l.reduce((a,r)=>a+r.T,0)/l.length))};
for(const t of L(tw))for(const h of L(he))for(let k=0;k<+n;k++)jobs.push([t,h]);
await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage({viewport:{width:320,height:160}});p.on('pageerror',e=>console.log('FEHLER',e.message));await p.addInitScript(()=>{const st=window.setTimeout;window.setTimeout=(f,t,...a)=>st(f,t>300&&t<600?0:t,...a)});await p.goto('file://'+__dirname+'/index.html',{timeout:90000});await p.waitForTimeout(1500);await p.evaluate(bot);
for(let j;j=jobs.shift();){await p.evaluate(([t,h,up,lv,sk])=>{const S=RT.S;S.sel=h;S.tc=99;S.xp[Object.keys(S.xp)[h]]=250*(lv-1)**1.5+1;for(const k in S.up)S.up[k]=k==='start'||k==='roll'?0:up;window.botSkill=sk;window.__c=S.coins;RT.manual=1;RT.noRender=1;RT.act('tplay',t)},[...j,+up,+lv,+sk]);
 let r,i=0;for(;i<600;i++){r=await p.evaluate(()=>{for(let k=0;k<6;k++){const r=botRun(400);if(RT.g.ph==='pick'){const c=document.querySelectorAll('#cards button');if(c.length)c[0].click();RT.g.ph==='pick'&&RT.step(1/30)}if(RT.g.ph==='over'||!RT.g.on)return{...r,ph:'over'}}return botRun(1)});if(r.ph==='over'||r.T>1500)break;await p.waitForTimeout(8)}
 (res[j]??=[]).push(r);r.c=await p.evaluate(()=>{RT.act('quit');return Math.round(RT.S.coins-window.__c)});await p.waitForTimeout(20);if(res[j].length==+n)print(j)}}));
console.log('Schnitt',(F/N).toFixed(1));await b.close()})();
