// Musik und Klänge, vollständig erzeugt
let ac, out, mus, rev, noiseB, timer, cur = null, step = 0, next = 0, lvl = 0, muted = false;
const R = Math.random;
export function unlock() {
  if (!ac) { const A = window.AudioContext || window.webkitAudioContext; if (!A) return; ac = new A(); const cp = ac.createDynamicsCompressor(); cp.threshold.value = -16; cp.ratio.value = 5; out = ac.createGain(); out.gain.value = muted ? 0 : .8; out.connect(cp).connect(ac.destination);
    noiseB = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); const d = noiseB.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = R() * 2 - 1;
    const ir = ac.createBuffer(2, ac.sampleRate * 1.8, ac.sampleRate); for (let c = 0; c < 2; c++) { const a = ir.getChannelData(c); for (let i = 0; i < a.length; i++) a[i] = (R() * 2 - 1) * (1 - i / a.length) ** 3.2 }
    rev = ac.createConvolver(); rev.buffer = ir; const rg = ac.createGain(); rg.gain.value = .32; rev.connect(rg).connect(out); mus = ac.createGain(); mus.gain.value = .42; mus.connect(out); mus.connect(rev); timer = setInterval(sched, 60) }
  if (ac.state !== 'running') ac.resume().catch(() => {});
}
export const setMute = m => { muted = m; if (out) out.gain.setTargetAtTime(m ? 0 : .8, ac.currentTime, .03) };
export const suspend = () => ac?.suspend().catch(() => {});
function osc(t, f, f2, d, v, type = 'triangle', dest = out, a = .004) { const o = ac.createOscillator(), g = ac.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (f2 !== f) o.frequency.exponentialRampToValueAtTime(Math.max(20, f2), t + d); g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(v, t + a); g.gain.exponentialRampToValueAtTime(.0001, t + d); o.connect(g).connect(dest); o.start(t); o.stop(t + d + .02) }
function hiss(t, f, f2, d, v, q = 1, type = 'bandpass', dest = out) { const s = ac.createBufferSource(), b = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = noiseB; b.type = type; b.Q.value = q; b.frequency.setValueAtTime(f, t); b.frequency.exponentialRampToValueAtTime(Math.max(30, f2), t + d); g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.0001, t + d); s.connect(b).connect(g).connect(dest); s.start(t, R() * .5); s.stop(t + d + .02) }
const last = {};
const SFX = {
  rivet: t => { hiss(t, 2600, 700, .07, .22); osc(t, 420, 130, .07, .13, 'square') }, boom: t => { osc(t, 150, 32, .42, .55, 'sine'); hiss(t, 900, 90, .4, .42, .7, 'lowpass'); hiss(t, 300, 80, .6, .2, .7, 'lowpass', rev) },
  swing: t => hiss(t, 700, 2300, .13, .2, 1.6), heavy: t => { hiss(t, 380, 1500, .22, .32, 1.3); osc(t, 95, 45, .2, .22, 'sine') }, fire: t => { hiss(t, 500, 1900, .2, .22, .9); osc(t, 260, 90, .18, .12, 'sawtooth') }, bow: t => { osc(t, 760, 210, .08, .18, 'triangle'); hiss(t, 3600, 1500, .09, .13) },
  hit: t => { hiss(t, 1700 + R() * 700, 320, .06, .2, .8); osc(t, 210 + R() * 60, 80, .07, .18) }, crit: t => { hiss(t, 3400, 500, .11, .28, .8); osc(t, 520, 120, .12, .22, 'square'); osc(t, 1568, 1568, .16, .06, 'sine', rev) },
  die: t => { hiss(t, 1100, 160, .2, .2, .7); for (let i = 0; i < 4; i++) osc(t + i * .035, 700 - i * 90 + R() * 160, 260, .05, .07, 'square') }, hurt: t => { osc(t, 180, 55, .22, .42, 'sawtooth'); hiss(t, 500, 130, .2, .32, .8, 'lowpass') }, block: t => { osc(t, 1250, 940, .3, .15, 'square', rev); osc(t, 2100, 2050, .28, .1, 'triangle', rev); hiss(t, 4200, 1800, .07, .22) },
  dodge: t => hiss(t, 420, 2700, .2, .24, 1.3), coin: t => { const f = [1318, 1568, 1760, 2093][R() * 4 | 0]; osc(t, f, f, .1, .07, 'triangle'); osc(t + .035, f * 1.5, f * 1.5, .09, .045, 'sine') }, heal: t => [523, 659, 784].forEach((f, i) => osc(t + i * .06, f, f, .22, .1, 'sine', rev)),
  zap: t => { hiss(t, 5200, 900, .13, .22, 2); osc(t, 1300, 170, .12, .13, 'sawtooth') }, frost: t => { hiss(t, 6200, 2100, .32, .15, 3, 'bandpass', rev); [1760, 2217, 2637].forEach((f, i) => osc(t + i * .025, f, f, .28, .045, 'sine', rev)) }, warn: t => osc(t, 330, 300, .13, .07, 'triangle'),
  ult: t => { [196, 294, 392, 587].forEach((f, i) => osc(t + i * .045, f, f * 1.01, .75, .16, 'sawtooth', rev)); hiss(t, 200, 5200, .55, .3, .9); osc(t, 62, 40, .8, .42, 'sine') }, ready: t => [784, 1175].forEach((f, i) => osc(t + i * .08, f, f, .3, .12, 'triangle', rev)),
  card: t => { hiss(t, 1900, 4200, .1, .11); osc(t, 660, 660, .1, .05, 'sine', rev) }, pick: t => [523, 784, 1047, 1318].forEach((f, i) => osc(t + i * .055, f, f, .4, .13, 'triangle', rev)), legend: t => { [392, 494, 587, 784, 988, 1175].forEach((f, i) => osc(t + i * .07, f, f, .8, .13, 'sawtooth', rev)); osc(t, 98, 98, 1, .22, 'sine') },
  tap: t => osc(t, 520, 760, .06, .1, 'triangle'), nope: t => osc(t, 190, 140, .16, .14, 'square'), buy: t => { osc(t, 220, 220, .4, .16, 'square', rev); [659, 880, 1318].forEach((f, i) => osc(t + .06 + i * .06, f, f, .35, .11, 'triangle', rev)); hiss(t, 5200, 2600, .12, .2) },
  roar: t => { osc(t, 118, 46, 1.15, .5, 'sawtooth', rev, .08); osc(t, 83, 38, 1.2, .42, 'square', rev, .1); hiss(t, 380, 110, 1.15, .5, .7, 'lowpass') }, slam: t => { osc(t, 105, 26, .5, .7, 'sine'); hiss(t, 620, 60, .36, .5, .6, 'lowpass') }, clear: t => [392, 523, 659, 784].forEach((f, i) => { osc(t + i * .09, f, f, .5, .13, 'sawtooth', rev); osc(t + i * .09, f / 2, f / 2, .5, .1, 'square', rev) }),
  chest: t => { hiss(t, 260, 900, .16, .3, 1.2); [784, 988, 1175, 1568, 1976].forEach((f, i) => osc(t + .12 + i * .05, f, f, .42, .1, 'triangle', rev)) }, over: t => [392, 349, 311, 196].forEach((f, i) => osc(t + i * .24, f, f * .985, .9, .19, 'sawtooth', rev)), revive: t => [262, 392, 523, 784].forEach((f, i) => osc(t + i * .08, f, f, .5, .14, 'triangle', rev)),
};
export function sfx(n, gap = .045) { if (!ac || muted || ac.state !== 'running') return; const t = ac.currentTime; if (t - (last[n] || 0) < gap) return; last[n] = t; SFX[n](t) }
// Stimmung: b = Thema, i = Stufe (0 Menü, 1 Kampf, 2 Boss)
export function music(b, i) { if (cur !== b) { cur = b; step = 0 } lvl = i }
const PROG = [[0, 5, 3, 4], [0, 3, 5, 4], [0, 0, 5, 6], [0, 5, 6, 4]], MEL = [0, -1, 2, -1, 4, 2, -1, 1, 0, -1, 4, 5, 4, -1, 2, -1, 7, -1, 5, 4, -1, 2, 4, -1, 2, -1, 1, -1, 0, -1, -1, -1];
function sched() {
  if (!cur || ac.state !== 'running') return; if (next < ac.currentTime) next = ac.currentTime + .05; const s16 = 60 / (cur.bpm * (lvl === 2 ? 1.14 : lvl ? 1 : .78)) / 4;
  while (next < ac.currentTime + .16) { const t = next, s = step % 64, bar = s >> 4, q = s % 16, P = PROG[(step >> 7) % 4], deg = d => cur.root * 2 ** ((cur.scale[((d % 7) + 7) % 7] + 12 * Math.floor(d / 7)) / 12), ch = P[bar];
    if (q === 0) for (const n of [0, 2, 4]) { osc(t, deg(ch + n), deg(ch + n), s16 * 15, lvl ? .045 : .075, 'sawtooth', mus, .3); osc(t, deg(ch + n) * 1.006, deg(ch + n) * 1.006, s16 * 15, .04, 'triangle', mus, .3) }
    if (lvl) { if (q % 4 === 0 || (lvl === 2 && q % 4 === 2)) osc(t, deg(ch) / 4 * (q === 14 ? 2 : 1), deg(ch) / 4, s16 * 2.6, .32, 'sawtooth', mus);
      if (q === 0 || q === 6 || q === 8 || (lvl === 2 && q === 14)) osc(t, 135, 38, .2, .7, 'sine', mus); if (q === 4 || q === 12) { hiss(t, 1900, 900, .13, .28, .8, 'bandpass', mus); osc(t, 210, 120, .1, .2, 'triangle', mus) } if (q % 2 === 0) hiss(t, 8200, 6800, .035, q % 4 ? .1 : .055, 1, 'highpass', mus) }
    else if (q % 4 === 0) osc(t, deg(ch + [0, 2, 4, 7][q >> 2]) * 2, deg(ch + [0, 2, 4, 7][q >> 2]) * 2, s16 * 7, .085, 'sine', mus);
    const m = MEL[(step + (step >> 6 & 1) * 9) % 32]; if (m >= 0 && (step >> 5) % 4 !== 3 && (lvl || q % 4 === 0)) osc(t, deg(m + (bar === 3 ? 1 : 0)) * 2, deg(m + (bar === 3 ? 1 : 0)) * 2, s16 * (lvl ? 2.4 : 6), lvl === 2 ? .12 : .085, lvl === 2 ? 'square' : 'triangle', mus);
    if (lvl === 2 && q % 2) osc(t, deg(ch + q % 7) * 2, deg(ch + q % 7) * 2, s16 * .9, .04, 'square', mus);
    next += s16; step++ }
}
