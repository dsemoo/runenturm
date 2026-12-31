// Startbildschirm: alle drei Szenen; ohne Start kommt man nicht ins Spiel, die Einstellungen führen zurück
const {chromium} = require('playwright'), assert = require('assert');
(async () => {
  const b = await chromium.launch({args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']});
  for (const n of [0, 1, 2]) {
    const p = await b.newPage({viewport: {width: 844, height: 390}}), errs = []; p.on('pageerror', e => errs.push(e.message)); const tap = q => p.evaluate(q => document.querySelector(q).click(), q);
    await p.goto('file://' + __dirname + '/index.html#splash' + n, {waitUntil: 'commit'}); await p.waitForSelector('#splash.s' + n + ' .bg', {state: 'attached'});
    await p.waitForFunction(() => document.querySelector('#splash.rdy'), null, {timeout: 90000}); assert(await p.evaluate(() => [...document.querySelectorAll('#splash img')].every(i => i.complete && i.naturalWidth)));
    await p.mouse.click(420, 60); await p.keyboard.press('Enter'); await p.waitForTimeout(700); assert(await p.isVisible('#splash'), 'nur Start führt ins Spiel');
    await tap('#gs'); assert(await p.isVisible('#sets')); assert(!await p.isVisible('#splash h1')); await tap('#set [data-a=back]'); assert(await p.isVisible('#splash h1'), 'zurück zum Startbildschirm');
    await tap('#sgo'); await p.waitForFunction(() => !document.getElementById('splash'), null, {timeout: 30000}); assert(await p.isVisible('#menu')); assert.deepEqual(errs, []); await p.close();
  }
  await b.close(); console.log('Startbildschirm ok');
})().catch(e => { console.error(e); process.exit(1) });
