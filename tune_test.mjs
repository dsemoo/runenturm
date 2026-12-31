// Leistungsregler: Shader wird nie abgeschaltet, 30-Bilder-Grenze führt zurück auf volle Güte
import assert from 'assert';
import {tune} from './src/tune.js';
const run = f => { let s = {lvl: 0, base: 0}; const l = []; for (let i = 0; i < 12; i++) { s = tune(f(s.lvl), s.lvl, s.base); l.push(s.lvl) } return l };
assert(run(() => .0167).every(x => x === 0)); // flüssig: nichts ändern
assert.equal(run(() => .0333).at(-1), 4); // Stromsparmodus: volle Güte
assert.equal(run(l => [.04, .034, .026, .022, .04][l]).at(-1), 2); // Stufe 2 reicht
assert.equal(run(l => [.06, .05, .042, .034, .06][l]).at(-1), 3); // langsames Handy: sparsamste Stufe bleibt
console.log('Leistungsregler ok');
