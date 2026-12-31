// Schaden je Held gegen Gruppe und Einzelziel (nur grobe Ausreißer). Die echte Balance misst sim.js mit ganzen Läufen.
const {chromium}=require('playwright'),assert=require('assert');
const T={tank:.8,sup:.82,sin:1.22,mark:1,mage:1}; // Ziel-Schaden je Rolle, 1 = Durchschnitt
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),out=[];
await Promise.all([0,1,2,3].map(async w=>{const p=await b.newPage({viewport:{width:320,height:160}});p.on('pageerror',e=>{throw e});await p.goto('file://'+__dirname+'/index.html',{timeout:90000});await p.waitForTimeout(2500);
for(let q=w;q<30;q+=4){const i=q%15;out.push(await p.evaluate(i=>{RT.S.sel=i;RT.S.own=[...new Set([...RT.S.own])];RT.act('tplay',0);RT.manual=1;RT.noRender=1;const g=RT.g,key=k=>{dispatchEvent(new KeyboardEvent('keydown',{key:k}));dispatchEvent(new KeyboardEvent('keyup',{key:k}))};const st=()=>{g.h.inv=9;RT.step(1/30)};
 for(let k=0;k<100;k++){g.foes.forEach(e=>e.hp=e.max=1e8);st()}const res=[],sk0=g.h.sc;let heal=0;
 for(const n of [6,1]){while(g.foes.length>n)g.foes.pop();while(g.foes.length<n)g.foes.push({...g.foes[0],id:900+g.foes.length,m:g.foes[0].m});g.h.ult=0;g.h.scd=0;g.dealt=0;
  g.arena.obs.length=g.arena.hz.length=0;for(let k=0;k<720;k++){g.bud=0;if(k%30==0){g.h.x=g.h.z=0}while(g.foes.length>n)g.foes.pop();g.foes.forEach((e,j)=>{const d=g.h.def.rng<4.5?1.7:4.2,a=j?j*1.05:0,q=j?1.7:0;e.x=g.h.x+Math.sin(g.h.rot)*d+Math.sin(a)*q;e.z=g.h.z+Math.cos(g.h.rot)*d+Math.cos(a)*q;e.hp=e.max=1e8;e.dmg=0;e.born=1;e.st=0});
   if(g.h.scd<=0)key('q');if(g.h.ult>=1)key('e');g.h.hp=g.S.hp*.5;st();heal+=Math.max(0,g.h.hp-g.S.hp*.5)/g.S.hp}res.push(g.dealt/24)}
 const r={i,id:g.h.def.id,role:g.h.def.role,g:res[0],s:res[1],hp:Math.round(g.S.hp/(1-g.S.dr)),heal:+(heal/48*100).toFixed(2),casts:g.h.sc-sk0};RT.act('quit');return r},i))}}));
// Gruppe zählt 40 %, Einzelziel 60 % (Bosse); zwei Läufe je Held gemittelt
const mix=r=>r.g**.4*r.s**.6;for(let i=0;i<15;i++){const [a,c]=out.filter(r=>r.i===i);for(const k of ['g','s','heal'])a[k]=(a[k]+c[k])/2;out.splice(out.indexOf(c),1)}
const avg=out.reduce((a,r)=>a+Math.log(mix(r)/T[r.role]),0)/15;let bad=[];
for(const r of out.sort((a,b)=>a.role<b.role?-1:1)){const q=mix(r)/Math.exp(avg)/T[r.role];console.log(r.role.padEnd(5),r.id.padEnd(7),'Gruppe',r.g.toFixed(0).padStart(4),'Einzel',r.s.toFixed(0).padStart(4),'Leben',r.hp,'Heilung %/s',r.heal,'×'+q.toFixed(2),'k*='+(1/q).toFixed(3));if(q<.45||q>2)bad.push(r.id);assert(r.casts>4,r.id+' nutzt Attacke 2 nicht')}
await b.close();assert(!bad.length,'aus der Balance: '+bad);console.log('STÄRKE OK')})();
