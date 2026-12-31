// Bilder mit Shader: node shader_shot.js [Turm] [Ebene] [Held]
const {chromium}=require('playwright');const [tw=0,fl=1,he=0,gfx=2]=process.argv.slice(2).map(Number);
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:844,height:390},deviceScaleFactor:1.5,hasTouch:true});p.setDefaultTimeout(200000);
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>['error','warning'].includes(m.type())&&console.log(m.text().slice(0,1500)));
await p.addInitScript(([g,h])=>localStorage.setItem('runenturm',JSON.stringify({ts:1,sel:h,tc:15,gfx:g,own:['mage','knight','archer','brokk','nia','tilda','oskar','rurik','kaz','yuki','grimm','freya','zara'],coins:9999})),[gfx,he]);
await p.goto('file://'+__dirname+'/index.html#shader',{timeout:90000});await p.waitForTimeout(6000);if(!fl){await p.screenshot({path:`shots/g${tw}_0.png`});return b.close()}
await p.evaluate(([t,f])=>{RT.act('tplay',t);RT.manual=1;const g=RT.g;for(let i=0;i<20;i++)RT.step(1/30);if(f>1)RT.goto?.(f);for(let i=0;i<110;i++){g.h.inv=9;RT.step(1/30)}},[tw,fl]);await p.waitForTimeout(5000);
await p.screenshot({path:`shots/g${tw}_${fl}${gfx?'':'n'}.png`});await b.close()})();
