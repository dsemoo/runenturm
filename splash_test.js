// Startbildschirm: erscheint, verschwindet von selbst und auf Tippen, das Menü dahinter reagiert
const {chromium} = require('playwright'), assert = require('assert');
(async () => {
  const b = await chromium.launch({args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']});
  const run = async tap => { const p = await b.newPage({viewport: {width: 844, height: 390}}), errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto('file://' + __dirname + '/index.html#splash', {waitUntil: 'commit'}); await p.waitForSelector('#splash h1', {state: 'attached'});
    await p.waitForFunction(() => document.querySelector('#splash.rdy') || (window.RT && !document.getElementById('splash')), null, {timeout: 90000});
    if (tap) await p.evaluate(() => document.getElementById('splash')?.dispatchEvent(new Event('pointerdown')));
    await p.waitForFunction(() => !document.getElementById('splash'), null, {timeout: 30000}); await p.click('[data-a=set]'); assert(await p.isVisible('#sets')); assert.deepEqual(errs, []); await p.close() };
  await run(false); await run(true); await b.close(); console.log('Startbildschirm ok');
})().catch(e => { console.error(e); process.exit(1) });
