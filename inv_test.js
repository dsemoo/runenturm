// Inventar im Browser: verbessern, anlegen, Truhe öffnen, neu laden, Lauf starten. Lauf: node inv_test.js
process.on('unhandledRejection',e=>{console.error(e);process.exit(1)});
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),assert=require('assert');const root=__dirname,D=process.env.BILD;
const sv=http.createServer((q,r)=>{const u=q.url.split(/[?#]/)[0];fs.readFile(root+(u.startsWith('/fig/')?'/src':'')+u,(e,b)=>{r.writeHead(e?404:200,{'content-type':/html/.test(u)?'text/html':/webp/.test(u)?'image/webp':'application/octet-stream'});r.end(b)})}).listen(0,async()=>{
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:390,height:844},hasTouch:true,deviceScaleFactor:1.5});p.setDefaultTimeout(60000);p.on("pageerror",e=>{console.error(e);process.exit(1)});
await p.addInitScript(()=>localStorage.getItem('runenturm')||localStorage.setItem('runenturm',JSON.stringify({ts:1,sel:0,tc:3,gfx:0,coins:4200,ch:[0,0,0,2],gear:{ember:[2,2]},eq:{w:'ember'}})));
await p.goto('http://127.0.0.1:'+sv.address().port+'/index.html');await p.waitForFunction(()=>window.RT);await p.waitForTimeout(2000);
await p.click('#menu [data-a=gear]');await p.waitForTimeout(400);await p.click('#gd .bt.g');const g=await p.evaluate(()=>[RT.S.gear.ember,RT.S.coins]);assert.deepEqual(g,[[3,0],3880]);await p.click('#gd .row .bt:first-child');assert.equal(await p.evaluate(()=>RT.S.eq.w),'');await p.click('#gd .row .bt:first-child');assert.equal(await p.evaluate(()=>RT.S.eq.w),'ember');
await p.evaluate(()=>RT.act('chest'));await p.waitForTimeout(500);D&&await p.screenshot({path:D+'gc0.png'});await p.click('#cl .ce:last-child .bt');await p.waitForTimeout(1500);await p.click('#open');await p.waitForTimeout(3500);D&&await p.screenshot({path:D+'gc1.png'});
const n=await p.evaluate(()=>Object.keys(RT.S.gear).length);assert(n>=2,'keine Teile aus der Truhe');
await p.reload();await p.waitForFunction(()=>window.RT);await p.waitForTimeout(1500);assert.equal(await p.evaluate(()=>Object.keys(RT.S.gear).length),n);
await p.evaluate(()=>RT.act('tplay',0));await p.waitForTimeout(1500);console.log(await p.evaluate(()=>JSON.stringify([RT.g.h.perks,RT.g.gear])));
console.log('INVENTAR OK');await b.close();sv.close()});
