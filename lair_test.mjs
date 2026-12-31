// Jeder Boss hat ein Bühnenbild mit gültigen Punkten, sparsam und nicht im Weg
import assert from 'assert'; import {buildSync} from 'esbuild';
const lade = async n => { buildSync({entryPoints: [`src/${n}.js`], bundle: true, format: 'esm', outfile: `.build/l_${n}.mjs`, logLevel: 'error'}); return import(`./.build/l_${n}.mjs`) };
const {lair, LAIR} = await lade('lair'), {Batch} = await lade('geo'), {FOES} = await lade('data'); let max = 0;
for (const f of FOES.filter(f => f.boss)) { assert(LAIR[f.id], f.id + ' ohne Bühne'); const b = new Batch(), gl = []; b.fein = 1; lair(b, f.id, f.c, Math.random, gl); const tri = b.I.length / 3; max = Math.max(max, tri); assert(b.P.every(Number.isFinite) && gl.length && gl.every(q => q.slice(0, 5).every(Number.isFinite)), f.id); assert(tri > 1500 && tri < 32000, f.id + ' ' + tri); let z = -9; for (let i = 2; i < b.P.length; i += 3) z = Math.max(z, b.P[i]); assert(z < 3, f.id + ' ragt vor: ' + z) }
const zahl = {}, themen = await lade('themes'); for (const f of FOES.filter(f => f.boss)) { const k = LAIR[f.id][0]; zahl[k] = (zahl[k] || 0) + 1; assert(zahl[k] <= 4, k + ' trägt zu viele Bosse') }
const turm = Object.values(themen).flatMap(v => v && typeof v === 'object' ? Object.values(v) : []).filter(t => t?.bosses); assert(turm.length > 14, 'Türme gefunden: ' + turm.length); for (const t of turm) assert.equal(new Set(t.bosses.map(id => LAIR[id][0])).size, t.bosses.length, t.id + ': gleicher Raum doppelt');
console.log('BOSSRÄUME OK, höchstens', max, 'Dreiecke');
