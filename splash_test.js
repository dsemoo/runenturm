// Startbildschirm: Abend und Nacht; ohne Start kommt man nicht ins Spiel, die Einstellungen führen zurück
const {chromium} = require('playwright'), assert = require('assert');
(async () => {
  const b = await chromium.launch({args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']});
  for (const n of [0, 1]) {
    const p = await b.newPage({viewport: {width: 844, height: 390}}), errs = []; p.on('pageerror', e => errs.push(e.message)); const tap = q => p.evaluate(q => document.querySelector(q).click(), q);
    await p.goto('file://' + __dirname + '/index.html#splash' + n, {waitUntil: 'commit'}); await p.waitForSelector('#splash.s' + 'ab'[n] + ' .bu.quer.da', {state: 'attached', timeout: 60000});
    await p.waitForFunction(() => document.querySelector('#splash.rdy'), null, {timeout: 90000}); assert(await p.evaluate(() => [...document.querySelectorAll('#splash img')].every(i => i.complete && i.naturalWidth)));
    for (const v of [{width: 390, height: 844}, {width: 844, height: 390}]) { await p.setViewportSize(v); await p.waitForSelector('#splash .bu.da.' + (v.width < v.height ? 'hoch' : 'quer') + ':not([hidden])', {timeout: 60000}); assert.equal(await p.locator('#splash .bu:not([hidden])').count(), 1); await p.waitForTimeout(600); // kein Menükasten hinter den Figuren, Bild füllt alles, Knopf frei sichtbar
      assert.deepEqual(await p.evaluate(() => { const r = []; for (const i of document.querySelectorAll('#splash img')) { const c = getComputedStyle(i); if (c.backgroundImage !== 'none' || c.backgroundColor !== 'rgba(0, 0, 0, 0)' || c.borderTopWidth !== '0px') r.push(i.className) } const q = s => document.querySelector(s).getBoundingClientRect(), b = q('#splash .bu:not([hidden])'), k = q('#sgo'); if (b.left > 0 || b.top > 0 || b.right < innerWidth || b.bottom < innerHeight) r.push('Rand'); if (k.left < 0 || k.right > innerWidth || k.bottom > innerHeight) r.push('Knopf'); return r }), []) }
    await p.mouse.click(420, 60); await p.keyboard.press('Enter'); await p.waitForTimeout(700); assert(await p.isVisible('#splash'), 'nur Start führt ins Spiel');
    await tap('#gs'); assert(await p.isVisible('#sets')); assert(!await p.isVisible('#splash h1')); await tap('#set [data-a=back]'); assert(await p.isVisible('#splash h1'), 'zurück zum Startbildschirm');
    await tap('#sgo'); await p.waitForFunction(() => !document.getElementById('splash'), null, {timeout: 30000}); assert(await p.isVisible('#menu'));
    await p.waitForSelector('#lob.s' + 'ab'[n] + ' .bu.quer.da'); await p.evaluate(() => RT.act('play')); assert(!await p.isVisible('#lob'), 'Turmauswahl zeigt den Turm'); await p.evaluate(() => RT.act('back')); assert(await p.isVisible('#lob .bu:not([hidden]) .e-mitte'), 'Dorfplatz wieder da'); await p.evaluate(() => { RT.S.sel = 7; RT.act('sel', 7) }); assert(!await p.isVisible('#lob .bu:not([hidden]) .e-tilda'), 'Heldin steht nicht doppelt da'); await p.evaluate(() => RT.act('tplay', 0)); assert(!await p.isVisible('#lob'), 'im Kampf kein Dorfplatz'); assert.deepEqual(errs, []); await p.close();
  }
  await b.close(); console.log('Startbildschirm ok');
})().catch(e => { console.error(e); process.exit(1) });
