// Bestien, Türme und Truhen im Menü müssen auf jeder Grafikstufe ohne Fehler und sichtbar erscheinen. node stage_test.js
const {chromium} = require('playwright');
(async () => { const b = await chromium.launch({args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']}), bad = [];
  await Promise.all([0, 1, 2].map(async q => { const p = await b.newPage({viewport: {width: 600, height: 277}}); p.on('pageerror', e => bad.push(q + ' ' + e.message));
    await p.addInitScript(q => localStorage.setItem('runenturm', JSON.stringify({ts: 1, gfx: q, tc: 3, ch: [1, 0, 0, 0], kl: {rat: 40, ooze: 3, bones: 30}})), q);
    await p.goto('file://' + __dirname + '/index.html#shader'); await p.waitForTimeout(2000);
    for (const a of ['book', 'play', 'chest']) { await p.evaluate(a => { RT.act('back'); RT.act(a) }, a); if (a === 'chest') await p.evaluate(() => [...document.querySelectorAll('#cl button')].find(b => /öffnen/i.test(b.textContent)).click()); await p.waitForTimeout(2500);
      // hellste Stelle der Leinwand: schwarz heißt, dass nichts gezeichnet wurde
      const m = await p.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => { const c = document.createElement('canvas'); c.width = 60; c.height = 28; const x = c.getContext('2d'); x.drawImage(RT.R.domElement, 0, 0, 60, 28); const d = x.getImageData(0, 0, 60, 28).data; let m = 0; for (let i = 0; i < d.length; i += 4) m = Math.max(m, d[i] + d[i + 1] + d[i + 2]); r(m) }))));
      console.log(q, a, m); if (m < 200) bad.push(`${q} ${a} dunkel ${m}`); await p.screenshot({path: `shots/st_${a}${q}.png`, timeout: 60000}) } }));
  await b.close(); if (bad.length) { console.log('FEHLER', [...new Set(bad)].slice(0, 6)); process.exit(1) } console.log('BÜHNE OK') })();
