// Wegwahl, Händler, Geheimraum und Parade
const {chromium}=require('playwright'),assert=require('assert');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),errs=[];
const p=await b.newPage({viewport:{width:844,height:390},hasTouch:true});p.on('pageerror',e=>errs.push(e.stack));await p.goto('file://'+__dirname+'/index.html');await p.waitForTimeout(2000);await p.evaluate(()=>{RT.act('tplay',0);RT.manual=1;RT.noRender=1});
const step=n=>p.evaluate(n=>{for(let i=0;i<n;i++){RT.g.h.inv=0;RT.step(1/30)}return{ph:RT.g.ph,fl:RT.g.fl,sur:RT.g.sur,way:RT.g.way}},n);
// bis zur Wegwahl vor Ebene fl
const toWay=async fl=>{await p.evaluate(fl=>{const g=RT.g;g.fl=fl-1;g.wv=g.ws;g.picked=g.gw;g.foes.length=0;g.bud=0;g.bossLeft=0;g.ph='pick';g.pt=0},fl);return step(2)};
await step(60);let s=await toWay(4);assert.equal(s.ph,'way');assert.equal(await p.locator('#ways .cd').count(),3);assert(/Merchant/.test(await p.textContent('#ways')));assert(/Secret Room/.test(await p.textContent('#ways')));await p.waitForTimeout(700);await p.screenshot({path:'shots/way.png'});
await p.locator('#ways .cd').nth(1).tap();s=await step(45);assert.deepEqual([s.fl,s.sur,s.way],[4,'shop',1]);assert(await p.isHidden('#way'));
// Händler: erst nach der letzten Welle, jede Ware einmal, nur mit genug Splittern
await p.evaluate(()=>{const g=RT.g;g.coins=500;g.h.hp=20;g.wv=g.ws;g.gw=g.picked+1;g.foes.length=0;g.bud=0;g.ph='pick';g.pt=0});await step(2);await p.waitForTimeout(600);assert.equal(await p.locator('.wr').count(),3);await p.screenshot({path:'shots/shop.png'});
const v=()=>p.evaluate(()=>({c:RT.g.coins,hp:RT.g.h.hp,r:RT.g.rerolls,n:Object.values(RT.g.h.perks).reduce((a,b)=>a+b,0),pk:RT.g.picked}));let a=await v();await p.locator('.wr').nth(0).tap();let c=await v();assert(c.hp>a.hp&&c.c===a.c-80,JSON.stringify([a,c]));assert(await p.locator('.wr').nth(0).isDisabled());
await p.locator('.wr').nth(1).tap();let d=await v();assert(d.n===c.n+1&&d.pk===c.pk&&d.c===c.c-220);await p.locator('.wr').nth(2).tap();let e=await v();assert(e.r===d.r+2&&e.c===d.c-60);
await p.locator('#cards .cd').first().tap();await p.waitForTimeout(600);await step(4);
// Zeit läuft ab: es geht von selbst auf Weg 0 weiter; geheimer Raum ist nie der geplante
s=await toWay(7);assert.equal(s.ph,'way');s=await step(30*17);assert.deepEqual([s.fl,s.way],[7,0]);s=await toWay(9);await p.locator('#ways .cd').nth(2).tap();s=await step(45);assert.equal(s.way,2);assert.notEqual(s.sur,'shop');s=await toWay(10);assert.equal(s.ph,'travel');
// Parade: früh in der Rolle kein Schaden plus Gegenschlag, danach nur ausgewichen, Pfützen zählen nicht
await step(60);const q=await p.evaluate(()=>{const g=RT.g,h=g.h;h.inv=0;h.ult=0;h.dg=0;h.hp=50;dispatchEvent(new KeyboardEvent('keydown',{key:' '}));dispatchEvent(new KeyboardEvent('keyup',{key:' '}));const o=[h.dgT>.1];RT.hurt(10,0,0,true);o.push(h.pf);RT.hurt(10,0,0);o.push(h.pf,h.ult);RT.hurt(10,0,0);o.push(h.ult,h.hp);return o});assert.deepEqual(q,[true,0,1,.08,.08,50]);
assert.deepEqual(errs,[]);await b.close();console.log('WEGE OK')})().catch(e=>{console.error(e);process.exit(1)});
