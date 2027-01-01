// Sav zvuk nastaje ovdje, bez snimki. Koncert: La Folia, d-mol.
const TAU = Math.PI * 2;
let ctx, glavni, jeka, nijemo = false;
const izvori = {};

// Rezonator s promjenjivom frekvencijom: isti "grkljan" za glas, podrig i ostalo
function rez(sr) { let a = 0, b = 0; return (x, f, q) => { const r = Math.exp(-Math.PI * f / q / sr), y = (1 - r) * x * 2 + 2 * r * Math.cos(TAU * f / sr) * a - r * r * b; b = a; a = y; return y; }; }
function buf(sek, f) { const sr = ctx.sampleRate, b = ctx.createBuffer(1, Math.ceil(sek * sr), sr), d = b.getChannelData(0); f(d, sr); let m = 0; for (const v of d) m = Math.max(m, Math.abs(v)); if (m) for (let i = 0; i < d.length; i++) d[i] *= .9 / m; return b; }

// Prdež: ventil koji nepravilno propušta zrak, ugođen na ton
function prdez(f0, sek, { pad = .1, kvrc = .12, suho = .5 } = {}) { return buf(sek + .05, (d, sr) => {
  let ph = 0, amp = 1, jit = 1, duty = .5; const r1 = rez(sr), r2 = rez(sr), r3 = rez(sr), N = sek * sr; let lp = 0;
  for (let i = 0; i < N; i++) { const t = i / N, f = f0 * (1 - pad * t * t) * jit; ph += f / sr; if (ph >= 1) { ph -= 1; const kraj = t > .78 ? (t - .78) * 2.2 : 0; jit = 1 + (Math.random() - .5) * (kvrc + kraj * .6); amp = (.72 + Math.random() * .4) * (Math.random() < kraj * .8 ? .1 : 1); duty = .34 + Math.random() * .2; }
    const p = ph < duty ? Math.pow(Math.sin(Math.PI * ph / duty), 1.6) : -.16, n = (Math.random() - .5) * (ph < duty ? .55 : .05) * suho, x = (p + n) * amp;
    const e = Math.min(1, i / (sr * .014)) * Math.pow(1 - t, .32) * (.88 + .12 * Math.sin(t * 31)); lp += (x - lp) * .22;
    d[i] = (lp * .55 + r1(x, 240 + 60 * Math.sin(t * 9), 3) * .9 + r2(x, 560, 4) * .5 + r3(x, 1250, 4) * .22) * e; } }); }

// Glas: niz slogova [trajanje, f0 od, f0 do, F1, F2, F3, glasnoća]
function glas(sl, { sum = .03, hrap = .01, sub = 0 } = {}) { const T = sl.reduce((a, s) => a + s[0], 0); return buf(T + .05, (d, sr) => {
  let ph = 0, j = 1, alt = 1, k = 0, u = 0, F = sl[0].slice(3, 6), A = 0; const r1 = rez(sr), r2 = rez(sr), r3 = rez(sr);
  for (let i = 0; i < T * sr; i++) { const s = sl[k]; u += 1 / sr; const t = Math.min(1, u / s[0]), f = (s[1] + (s[2] - s[1]) * t) * j * (1 + .012 * Math.sin(i / sr * 34)); ph += f / sr; if (ph >= 1) { ph -= 1; j = 1 + (Math.random() - .5) * hrap * 2; alt = alt === 1 ? 1 - sub : 1; }
    for (let q = 0; q < 3; q++) F[q] += (s[3 + q] - F[q]) * .0011; A += (s[6] - A) * .0012; const g = (ph < .6 ? Math.sin(Math.PI * ph / .6) ** 2 : 0) - .27, x = (g * alt + (Math.random() - .5) * sum * 2) * A;
    const e = Math.min(1, i / (sr * .02), (T * sr - i) / (sr * .07)); d[i] = (r1(x, F[0], 9) + r2(x, F[1], 13) * .75 + r3(x, F[2], 15) * .4) * e; if (u >= s[0] && k < sl.length - 1) { k++; u = 0; } } }); }
const podrig = s => glas([[s * .25, 92, 104, 420, 900, 2200, .7], [s * .45, 104, 88, 720, 1180, 2400, 1], [s * .3, 88, 66, 430, 820, 2100, .6]], { sum: .22, hrap: .24, sub: .55 });

const V = [[800, 1250, 2600], [500, 1900, 2600], [320, 2200, 2900], [480, 900, 2500], [340, 800, 2400]];
function zamor(n, sek, lo, hi) { const sr = ctx.sampleRate, out = ctx.createBuffer(1, sek * sr, sr), o = out.getChannelData(0); for (let k = 0; k < n; k++) { const f = lo + Math.random() * (hi - lo), sl = []; let t = 0; while (t < sek - .4) { const pa = Math.random() < .17, L = pa ? .25 + Math.random() * .5 : .09 + Math.random() * .13, v = V[Math.random() * 5 | 0], g = f * (.88 + Math.random() * .3); sl.push([L, g, g * (.92 + Math.random() * .16), ...v, pa ? 0 : .5 + Math.random() * .5]); t += L; } const b = glas(sl, { sum: .07, hrap: .03 }).getChannelData(0), s = Math.random() * o.length | 0; for (let i = 0; i < b.length; i++) o[(i + s) % o.length] += b[i] / Math.sqrt(n); } return out; }
const sum = (sek, f) => buf(sek, (d, sr) => { let a = 0; for (let i = 0; i < d.length; i++) { const t = i / d.length; a += ((Math.random() * 2 - 1) - a) * f(t, 0); d[i] = a * f(t, 1); } });

function pusti(b, { g = 1, dok = glavni, kad = 0, petlja = false, brzina = 1 } = {}) { const s = ctx.createBufferSource(), a = ctx.createGain(); s.buffer = b; s.loop = petlja; s.playbackRate.value = brzina; a.gain.value = g; s.connect(a).connect(dok); s.start(ctx.currentTime + kad); return { s, a }; }
function izvor(ime, x, y, z, { ref = 1.2, roll = 1.3, filtar } = {}) { const p = ctx.createPanner(); p.panningModel = 'equalpower'; p.distanceModel = 'inverse'; p.refDistance = ref; p.rolloffFactor = roll; p.positionX.value = x; p.positionY.value = y; p.positionZ.value = z; const g = ctx.createGain(); g.gain.value = 0; if (filtar) { const f = ctx.createBiquadFilter(); f.type = filtar[0]; f.frequency.value = filtar[1]; f.Q.value = filtar[2] || .7; g.connect(f).connect(p); } else g.connect(p); p.connect(glavni); return izvori[ime] = { g, p }; }

export const zvuk = {
  get radi() { return !!ctx; },
  async pokreni() {
    if (ctx) return ctx.resume(); ctx = new (window.AudioContext || window.webkitAudioContext)(); glavni = ctx.createGain(); glavni.gain.value = nijemo ? 0 : .8; const k = ctx.createDynamicsCompressor(); k.threshold.value = -14; glavni.connect(k).connect(ctx.destination);
    jeka = ctx.createConvolver(); const sr = ctx.sampleRate, ir = ctx.createBuffer(2, sr * 2.6, sr); for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); let l = 0; for (let i = 0; i < d.length; i++) { const t = i / d.length; l += ((Math.random() * 2 - 1) - l) * (.5 - .36 * t); d[i] = l * Math.pow(1 - t, 3.2); } } jeka.buffer = ir; const jg = ctx.createGain(); jg.gain.value = .5; jeka.connect(jg).connect(glavni);
    await ctx.resume();
    this.b = { korak: [0, 1, 2].map(() => sum(.09, (t, a) => a ? Math.pow(1 - t, 5) : .2)), tik: sum(.018, (t, a) => a ? Math.pow(1 - t, 4) : .8), vreca: sum(.5, (t, a) => a ? (Math.random() < .2 ? 1 : .15) * Math.sin(Math.PI * t) : .9), la: glas([[.07, 300, 320, 340, 1100, 2700, .35], [.95, 335, 318, 860, 1380, 2850, 1]], { sum: .05, hrap: .02 }),
      ivana: glas([[.24, 400, 430, 300, 2300, 3000, .9], [.05, 430, 430, 300, 900, 2300, .2], [.2, 440, 430, 820, 1300, 2700, 1], [.07, 440, 500, 300, 1100, 2500, .4], [1.25, 560, 505, 860, 1320, 2800, 1]], { sum: .05, hrap: .02 }), kasalj: buf(.62, (d, sr) => { const a = rez(sr), b = rez(sr); for (let i = 0; i < d.length; i++) { const t = i / sr, e = Math.exp(-Math.max(0, t) * 17) + (t > .27 ? .8 * Math.exp(-(t - .27) * 14) : 0), x = (Math.random() - .5) * e; d[i] = a(x, 620, 4) + b(x, 1500, 4) * .6; } }) };
    izvor('zmigavac', 2.95, .7, 9.75, { ref: .9 }); izvor('glas', 1.05, 2.2, 1.05, { ref: 1.6, filtar: ['bandpass', 1300, .6] }); izvor('ivana', .7, 4.9, 6.1, { ref: 2.2 }); izvor('telefon', 13.6, 1.5, 2.3, { ref: 1.5 }); izvor('tram', 14, .3, 3, { ref: 4 }); izvor('zid1', 27, 2, 12.3, { ref: 2, filtar: ['bandpass', 1500, 1] }); izvor('zid2', 27, 2, 19.7, { ref: 2, filtar: ['bandpass', 1500, 1] }); izvor('gosti', 17, 1.6, 16.5, { ref: 2 }); izvor('kabina', 12.1, 1.5, 19, { ref: .8, filtar: ['lowpass', 900] });
    const pet = (n, b) => pusti(b, { dok: izvori[n].g, petlja: true }); pet('telefon', zamor(1, 9, 150, 160)); const m = zamor(5, 5, 100, 170); pet('zid1', m); pet('zid2', m); pet('gosti', zamor(8, 7, 90, 230)); pet('kabina', zamor(1, 7, 105, 120)); pet('tram', buf(4, (d, sr) => { let a = 0; for (let i = 0; i < d.length; i++) { a += ((Math.random() * 2 - 1) - a) * .02; d[i] = a * 2 + .12 * Math.sin(i / sr * TAU * 62) + .05 * Math.sin(i / sr * TAU * 186); } }));
  },
  nijemo(v) { nijemo = v; if (ctx) glavni.gain.setTargetAtTime(v ? 0 : .8, ctx.currentTime, .05); },
  // glasnoća izvora prema sobi, pogledu i položaju
  slusaj(x, y, z, yaw, cilj) { if (!ctx) return; const L = ctx.listener, t = ctx.currentTime, fx = -Math.sin(yaw), fz = -Math.cos(yaw); if (L.positionX) { L.positionX.value = x; L.positionY.value = y; L.positionZ.value = z; L.forwardX.value = fx; L.forwardZ.value = fz; } else { L.setPosition(x, y, z); L.setOrientation(fx, 0, fz, 0, 1, 0); } for (const k in cilj) izvori[k]?.g.gain.setTargetAtTime(cilj[k], t, .25); },
  u(ime, b, g = 1) { if (ctx && izvori[ime] && this.b?.[b]) pusti(this.b[b], { dok: izvori[ime].g, g }); },
  sad(b, g = .5, brzina = 1) { if (ctx && this.b?.[b]) pusti(Array.isArray(this.b[b]) ? this.b[b][Math.random() * 3 | 0] : this.b[b], { g, brzina }); },
  zvonce() { if (!ctx) return; for (const [f, t] of [[880, 0], [660, .22]]) { const o = ctx.createOscillator(), g = ctx.createGain(); o.frequency.value = f; g.gain.setValueAtTime(0, ctx.currentTime + t); g.gain.linearRampToValueAtTime(.22, ctx.currentTime + t + .01); g.gain.exponentialRampToValueAtTime(.001, ctx.currentTime + t + .9); o.connect(g).connect(glavni); o.start(ctx.currentTime + t); o.stop(ctx.currentTime + t + 1); } },

  /* ---------- Folija za tijelo i orgulje ---------- */
  partitura() {
    const q = 60 / 66, N = { D: 73.42, E: 82.41, F: 87.31, G: 98, C: 65.41, Cs: 69.3 }, ak = { Dm: [0, 3, 7], A: [-5, -1, 2], C: [-2, 2, 5], F: [3, 7, 10], D: [0, 4, 7] }, red = ['Dm', 'A', 'Dm', 'C', 'F', 'C', 'Dm', 'A', 'Dm', 'A', 'Dm', 'C', 'F', 'C', 'A', 'D'];
    const mel = { 0: [['D', 1], ['D', 1.5], ['E', .5]], 1: [['Cs', 1], ['Cs', 2]], 2: [['D', 1], ['D', 1.5], ['E', .5]], 3: [['E', 1], ['E', 2]], 4: [['F', 1], ['F', 1.5], ['G', .5]], 5: [['E', 1], ['E', 2]], 6: [['D', 1], ['E', 1.5], ['D', .5]], 7: [['Cs', 1], ['Cs', 2]], 14: [['D', 1], ['Cs', 1.5], ['Cs', .5]], 15: [['D', 3]] }, ev = [];
    red.forEach((a, b) => { const t0 = b * 3 * q; for (const s of ak[a]) ev.push({ v: 'org', t: t0, d: 3 * q * (b === 15 ? 1.5 : .98), f: 146.83 * 2 ** (s / 12) }); ev.push({ v: 'org', t: t0, d: 3 * q * (b === 15 ? 1.5 : .98), f: 73.42 * 2 ** ((ak[a][0] < 0 && a !== 'C' ? ak[a][0] : ak[a][0]) / 12), bas: 1 });
      const m = mel[b] || mel[b - 8]; let t = t0; m.forEach(([n, l], i) => { const kad = b === 7 || b === 3 || b === 11 || b === 13; if (kad && i === 1) { ev.push({ v: 'pod', t: t + .02, d: .9 }); ev.push({ v: 'prd', t: t + 1.05 * q, f: N[n], d: .5, n }); } else if (b > 7 && b < 13 && l === 1.5) for (let k = 0; k < 3; k++) ev.push({ v: 'prd', t: t + k * .5 * q, f: N[n], d: .3 - .05 * (k === 1), n }); else ev.push({ v: 'prd', t, f: N[n], d: b === 15 ? 3.1 : Math.min(l * q * .86, 1.25), n, zadnji: b === 15 }); t += l * q; }); });
    return { ev: ev.sort((a, b) => a.t - b.t), takt: 3 * q, kraj: 16 * 3 * q + 4.2 };
  },
  svirajKoncert() {
    if (!ctx) return null; const p = this.partitura(), van = ctx.createGain(); van.gain.value = 1; van.connect(glavni); van.connect(jeka); const t0 = ctx.currentTime + .4;
    const val = ctx.createPeriodicWave(new Float32Array(9), new Float32Array([0, 1, .62, .2, .42, .05, .16, 0, .14]));
    for (const e of p.ev) if (e.v === 'org') { const o = ctx.createOscillator(), g = ctx.createGain(); o.setPeriodicWave(val); o.frequency.value = e.f * (1 + (Math.random() - .5) * .002); g.gain.setValueAtTime(0, t0 + e.t); g.gain.linearRampToValueAtTime(e.bas ? .085 : .05, t0 + e.t + .09); g.gain.setValueAtTime(e.bas ? .085 : .05, t0 + e.t + e.d - .1); g.gain.linearRampToValueAtTime(0, t0 + e.t + e.d + .12); o.connect(g).connect(van); o.start(t0 + e.t); o.stop(t0 + e.t + e.d + .2); }
      else pusti(e.v === 'pod' ? podrig(.85) : prdez(e.f, e.d, e.zadnji ? { pad: .3, kvrc: .2, suho: .8 } : {}), { dok: van, g: e.v === 'pod' ? .4 : .5, kad: t0 + e.t - ctx.currentTime });
    pusti(this.b.kasalj, { dok: van, g: .25, kad: t0 + p.kraj - 1.3 - ctx.currentTime });
    return { ...p, sat: () => ctx.currentTime - t0, glasno: v => van.gain.setTargetAtTime(v, ctx.currentTime, .3), stani() { van.gain.setTargetAtTime(0, ctx.currentTime, .25); setTimeout(() => van.disconnect(), 1500); } };
  },
};
