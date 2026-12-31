// Zwei echte Seiten ohne claude.ai verbinden sich per WebRTC über einen lokalen Vermittler
const {chromium}=require('playwright'),{PeerServer}=require('peer'),assert=require('assert');
(async()=>{const srv=PeerServer({port:9123,path:'/',host:'127.0.0.1'}),b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-features=WebRtcHideLocalIpsWithMdns']}),errs=[];
const open=async()=>{const c=await b.newContext({viewport:{width:844,height:390},hasTouch:true}),p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));
 await p.addInitScript(()=>{localStorage.getItem('runenturm')||localStorage.setItem('runenturm',JSON.stringify({ts:1,tc:1}))});await p.addInitScript(()=>window.PEER_OPTS={host:'127.0.0.1',port:9123,path:'/',secure:false,config:{iceServers:[]}});await p.goto('file://'+__dirname+'/web/index.html',{timeout:90000})/* zweite Seite lädt ohne Grafikkarte rund 28 s, weil die erste schon rendert */;await p.waitForTimeout(1500);return p};
const A=await open(),B=await open(),wait=ms=>A.waitForTimeout(ms);
await A.tap('[data-a=coop]');await A.fill('#nm','Anna');await A.tap('[data-a=host]');await A.waitForFunction(()=>/^\d{4}$/.test(document.getElementById('lcode').textContent),null,{timeout:20000}).catch(()=>{});const code=await A.textContent('#lcode');assert(/^\d{4}$/.test(code),'kein Code: '+await A.textContent('#cerr'));
await B.tap('[data-a=coop]');await B.fill('#nm','Ben');await B.fill('#code',code);await B.tap('[data-a=join]');await B.waitForFunction(()=>document.querySelectorAll('.sl b').length===2,null,{timeout:30000}).catch(async()=>console.log('Gast:',await B.textContent('#cerr')));await wait(1000);
await A.waitForFunction(()=>document.querySelectorAll('.sl b').length===2,null,{timeout:10000}).catch(()=>{});assert.equal(await A.locator('.sl b').count(),2);assert.equal(await B.locator('.sl b').count(),2);
await A.evaluate(()=>{});await A.tap('#ltw');await A.locator('.tw').nth(1).tap();await A.tap('#tgo');await B.waitForFunction(()=>document.querySelector('#ltw').textContent.includes('Frost Spire'),null,{timeout:15000}).catch(()=>{});assert((await B.textContent('#ltw')).includes('Frost Spire'),'Gast sieht Turm nicht');
await A.tap('[data-a=lgo]');await wait(9000);
for(const p of[A,B])assert(await p.isVisible('#hud'),'kein Spiel');
const t=async p=>(await p.textContent('#mates'))+' | '+(await p.textContent('#flo'));console.log('A:',await t(A),' B:',await t(B));
for(const p of[A,B])assert((await p.textContent('#flo')).includes('Frost Spire'),'falscher Turm');
assert((await A.textContent('#mates')).includes('Ben')&&(await B.textContent('#mates')).includes('Anna'));
await B.screenshot({path:'shots/12_web_gast.png'});
await B.close();await wait(26000);assert(!(await A.textContent('#mates')).includes('Ben'),'Ben noch da');
console.log('Fehler:',errs);assert(!errs.length);console.log('WEB KOOP OK');await b.close();srv.close?.();process.exit(0)})();
