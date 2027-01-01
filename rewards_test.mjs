// Belohnungen: Shop, Tage, Aufgaben, Truhen, Ruhm. Lauf: node rewards_test.mjs
import assert from 'assert'; import {readFileSync, writeFileSync, mkdtempSync} from 'fs'; import {execSync} from 'child_process';
execSync('npx esbuild src/rewards.js --bundle --format=esm --outfile=.build/rw.mjs --log-level=error');
const R = await import('./.build/rw.mjs'), num = (v, m = 1e12) => Number.isFinite(v) && v > 0 ? Math.min(v, m) : 0;
const ids = [...readFileSync('src/data.js', 'utf8').matchAll(/{id: '(\w+)', x30/g)].map(m => m[1]), metas = ['hp', 'dmg', 'as', 'arm', 'crit', 'ult', 'gold', 'luck', 'roll', 'start'];
const fresh = (o = {}) => { const s = {gear: {}, eq: {}, coins: 1e6, own: ['gnome', 'shield'], up: Object.fromEntries(metas.map(k => [k, 0])), xp: Object.fromEntries(ids.map(k => [k, 0]))}; R.cleanRewards(o, s, num); return s };
const t = +new Date(2026, 11, 31, 10), D = 864e5, RW_D = 864e5 / 3, S = fresh();
const o = R.shop(S, t); assert.equal(o.length, 4); assert.equal(new Set(o.map(q => q.id)).size, 4); assert.equal(o.filter(q => q.k === 'l').length, 2); assert.strictEqual(R.shop(S, t + 1000), o);
for (const q of o) { assert(q.p > 0 && q.p <= q.w); const c = S.coins; assert(R.buy(S, q)); assert.equal(S.coins, c - q.p); assert(!R.buy(S, q), 'doppelt gekauft'); if (q.k === 'l') assert(S.xp[q.id] > 0); else assert(S.own.includes(q.id)) }
for (let i = 0; i < 60; i++) { const z = fresh(), u = t + i * RW_D; assert(!R.shop(z, u).some(q => q.id === R.dayShop(z, u)[1].id), 'Held doppelt im Shop') }
let neu = 0; for (let i = 1; i < 30; i++) neu += JSON.stringify(R.shop(S, t + i * R.SLOT).map(q => q.id)) !== JSON.stringify(o.map(q => q.id)); assert(neu > 26, 'Shop wechselt nicht');
const arm = fresh(); arm.coins = 0; assert(!R.buy(arm, R.shop(arm, t)[0])); assert(R.buy(arm, R.dayShop(arm, t)[0])); assert(arm.coins >= 120);
assert(R.claimDay(S, t)); assert(!R.claimDay(S, t + 3600e3)); assert(R.claimDay(S, t + 5 * D)); assert.equal(S.day.i, 2, 'verpasste Tage werfen nicht zurück'); assert(!R.claimDay(S, t), 'Uhr zurückgestellt');
const q = R.quests(S, t); assert.equal(q.length, 4); assert(q.every(x => R.qText(x).length > 5)); assert(!R.claimQuest(S, q[0])); R.track(S, {[q[0].k]: 1e4}, t); const ch = [...S.ch]; assert(R.claimQuest(S, q[0])); assert(!R.claimQuest(S, q[0])); R.track(S, {[q[1].k]: 1e4, [q[2].k]: 1e4}, t); R.claimQuest(S, q[1]); R.claimQuest(S, q[2]); assert(S.ch[1] >= ch[1] + 2, 'Truhe für alle drei'); assert(R.quests(S, t + D)[0].v === 0);
S.ch = [50, 50, 50, 50]; let l = 0; for (let i = 0; i < 4; i++) for (let k = 0; k < 50; k++) l += R.openChest(S, i).length; assert(l > 500); assert.equal(R.openChest(S, 0), null); assert(metas.every(k => S.up[k] <= 15)); assert.equal(new Set(S.own).size, S.own.length);
S.st.fame = 1e5; let n = 0; while (R.claimRoad(S)) n++; assert.equal(n, 40); assert(S.own.includes('brokk')); for (let i = 1; i < 40; i++) assert(R.ROAD[i].at > R.ROAD[i - 1].at);
for (const a of R.ACH) while (R.claimAch(S, a)); assert(R.ACH.some(a => R.achTier(S, a) >= 1)); assert(R.todo(S, t).shop === 1);
const b = fresh(JSON.parse(JSON.stringify(S))); assert.deepEqual(b.st, S.st); assert.deepEqual(b.ds, S.ds); fresh({shop: {o: [{k: 'l', id: 'xx'}, null, 3]}, q: 5, st: 'x', ch: 'a', wk: {l: [{}]}}); console.log('BELOHNUNGEN OK');
