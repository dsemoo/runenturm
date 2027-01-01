const {chromium}=require('playwright'),assert=require('assert');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:772,height:300},deviceScaleFactor:2,hasTouch:true}),errs=[];
p.on('pageerror',e=>errs.push(e.message));await p.goto('file://'+__dirname+'/index.html');await p.waitForTimeout(2500);
await p.click('[data-a=more]');await p.click('#more [data-a=full]');await p.waitForTimeout(800);assert(await p.evaluate(()=>!!document.fullscreenElement),'nicht im Vollbild');
await p.click('[data-a=more]');await p.click('#more [data-a=full]');await p.waitForTimeout(800);assert(await p.evaluate(()=>!document.fullscreenElement));
// ohne Vollbild-Unterstützung (iPhone) kommt der Hinweis
await p.evaluate(()=>{document.documentElement.requestFullscreen=undefined;document.documentElement.webkitRequestFullscreen=undefined});
await p.click('[data-a=more]');await p.click('#more [data-a=full]');await p.waitForTimeout(600);assert(await p.evaluate(()=>document.getElementById('toast').textContent.includes('Safari')));await p.screenshot({path:'shots/11_vollbild.png'});
assert(!errs.length,errs);console.log('VOLLBILD OK');await b.close()})();
