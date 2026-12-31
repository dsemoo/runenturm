// Einladungslink: füllt den Code, räumt die Adresse auf, falsche Links tun nichts
const {chromium} = require('playwright'), http = require('http'), fs = require('fs');
(async () => {
  const srv = http.createServer((q, r) => { r.setHeader('content-type', 'text/html'); r.end(fs.readFileSync(__dirname + '/web/index.html')) }).listen(0); const u = `http://127.0.0.1:${srv.address().port}/`;
  const b = await chromium.launch({args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']}), bad = [];
  for (const [h, want] of [['#koop4711', '4711'], ['#koop47', null], ['#koop4711<b>', null], ['', null]]) {
    const p = await b.newPage({viewport: {width: 844, height: 390}}); p.on('pageerror', e => bad.push(e.message)); await p.goto(u + h); await p.waitForFunction(() => window.RT); await p.waitForTimeout(600);
    const o = await p.evaluate(() => ({open: !document.getElementById('coop').hidden, code: document.getElementById('code').value, hash: location.hash})); if (o.open !== !!want || o.code !== (want || '') || (want && o.hash)) bad.push(h + JSON.stringify(o)); await p.close() }
  await b.close(); srv.close(); if (bad.length) { console.log('FEHLER', bad); process.exit(1) } console.log('EINLADUNG OK') })();
