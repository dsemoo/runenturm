// Bestiarium: jeder Gegner hat Text und Seite, Sterne zahlen genau einmal. Lauf: node codex_test.mjs
import assert from 'assert'; import {execSync} from 'child_process';
execSync('npx esbuild src/codex.js --bundle --format=esm --outfile=.build/cx.mjs --log-level=error'); execSync('npx esbuild src/data.js --bundle --format=esm --outfile=.build/dt.mjs --log-level=error');
const C = await import('./.build/cx.mjs'), {FOES} = await import('./.build/dt.mjs'), all = new Set(C.PAGES.flatMap(p => p.l)), num = (v, m = 1e12) => Number.isFinite(v) && v > 0 ? Math.min(v, m) : 0;
for (const f of FOES) { const e = C.foe(f.id); assert(all.has(f.id), 'keine Seite ' + f.id); assert(e.n, 'kein Name ' + f.id); if (f.boss) assert(e.atk.length >= 4 && e.atk.every(Boolean), f.id); else assert(e.ai, 'kein Verhalten ' + f.id) }
assert.equal(new Set(FOES.map(f => C.foe(f.id).n)).size, FOES.length, 'Name doppelt');
const s = {coins: 0}; C.cleanCodex({kl: {rat: 30, king: 1, xx: 5}, kc: {rat: 9}}, s, num); assert.deepEqual(s.kc, {rat: 2}); assert.equal(s.kl.xx, undefined); assert.equal(C.open(s), 1); assert.equal(C.claimStar(s, 'king'), 40); assert.equal(C.claimStar(s, 'king'), 0); assert.equal(s.coins, 40);
C.cleanCodex({}, s, num); assert.equal(C.open(s), 0); const {INFO} = {INFO: [...(await import('fs')).readFileSync('src/mech.js', 'utf8').match(/INFO = {([^}]*)}/)[1].matchAll(/(\w+): \[/g)].map(m => m[1])}; for (const k of INFO) assert(C.HINT[k] || ['blitz', 'wind'].includes(k), 'kein Hinweis ' + k); console.log('BESTIARIUM OK', FOES.length);
