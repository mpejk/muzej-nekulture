// Zvuk: snimke iz mape z/, popis trajanja i rečenica u z/zvuk.json.
// Sve radi i bez zvuka: tada titlovi teku po istom satu, samo se ništa ne čuje.
let ctx = null, glavni, jekaS, nijemo = false, zaRadnju = null;
const bus = {}, kesh = new Map(), zivi = new Set(), petlje = {}; export let POPIS = {};
const JEKA = { P: .16, U: .07, T: .05, K: .34, Z: .3, B: .12, S: .14, R: .16, H: .16, V: .22, G: .22, O: .1, L: .12, C: .09, W: .3 };
const RAZINA = { vodic: 1, glas: 1, efekt: .9, amb: .55 };
// Zapis s oznakom n nema snimku (glas još nije snimljen): titlovi teku po satu, ništa se ne učitava
const sat0 = () => performance.now() / 1000;

/* iPhone i iPad: bez ovoga tihi način (prekidač sa strane) utiša sve što ide kroz Web Audio. Tiha snimka u petlji i vrsta „playback“ prebacuju zvuk na medijski kanal. */
const IOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Mac/.test(navigator.platform)); let tihi = null;
function medijski() { try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch { /* stariji Safari */ } if (!IOS) return; if (!tihi) { tihi = new Audio('z/tiho.mp3'); tihi.loop = true; tihi.setAttribute('playsinline', ''); } tihi.play().catch(() => 0); }
/* Zvuk se zna zaustaviti (poziv, druga aplikacija, zaključan zaslon): svaki dodir ga vraća */
const probudi = () => { if (!ctx || document.hidden) return; if (ctx.state !== 'running') ctx.resume().catch(() => 0); if (tihi?.paused) tihi.play().catch(() => 0); };
for (const d of ['touchend', 'pointerup', 'click', 'keydown']) addEventListener(d, probudi, { capture: true, passive: true });
document.addEventListener('visibilitychange', () => { if (!ctx) return; if (document.hidden) { tihi?.pause(); ctx.suspend().catch(() => 0); } else probudi(); });
const budan = () => ctx.state === 'running' ? 0 : Promise.race([ctx.resume().catch(() => 0), new Promise(r => setTimeout(r, 1500))]);
/* Otpakiran zvuk je velik (minuta stereo snimke oko 23 MB). Na mobitelu se zadnje korištene snimke drže do granice, a starije se otpuste i po potrebi ponovno učitaju. */
const GRANICA = IOS || matchMedia('(hover: none)').matches ? 48e6 : Infinity, teret = new Map();
function otpustiZvuk(osim) { const rabi = new Set(['e', osim, ...[...zivi].map(h => h.k), ...Object.values(petlje).map(a => a.k)]); let n = 0; for (const [, q] of teret) n += q.b; for (const [k] of [...teret].sort((a, b) => a[1].t - b[1].t)) { if (n <= GRANICA) return; if (rabi.has(k)) continue; n -= teret.get(k).b; teret.delete(k); kesh.delete(k); } }
async function snimka(k) { if (teret.has(k)) teret.get(k).t = sat0(); if (kesh.has(k)) return kesh.get(k); const p = (async () => { const r = await fetch('z/' + k + '.mp3'); if (!r.ok) throw new Error(k); return ctx.decodeAudioData(await r.arrayBuffer()); })(); kesh.set(k, p); p.then(b => { teret.set(k, { b: b.length * b.numberOfChannels * 4, t: sat0() }); otpustiZvuk(k); }, () => kesh.delete(k)); return p; }
function mjesto([x, y, z = 1.5], ref = 1.7, roll = 1.15) { const p = ctx.createPanner(); p.panningModel = 'equalpower'; p.distanceModel = 'inverse'; p.refDistance = ref; p.rolloffFactor = roll; p.positionX.value = x; p.positionY.value = z; p.positionZ.value = -y; return p; }

export const zvuk = {
  get radi() { return !!ctx && ctx.state === 'running'; }, get nijemo() { return nijemo; },
  async ucitaj() { POPIS = await (await fetch('z/zvuk.json')).json(); },
  async pokreni() {
    medijski(); if (ctx) return ctx.resume(); ctx = new (window.AudioContext || window.webkitAudioContext)(); glavni = ctx.createGain(); glavni.gain.value = nijemo ? 0 : 1; const k = ctx.createDynamicsCompressor(); k.threshold.value = -10; k.ratio.value = 5; glavni.connect(k).connect(ctx.destination);
    for (const b in RAZINA) { bus[b] = ctx.createGain(); bus[b].gain.value = RAZINA[b]; bus[b].connect(glavni); }
    const sr = ctx.sampleRate, ir = ctx.createBuffer(2, sr * 2.2, sr); for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); let l = 0; for (let i = 0; i < d.length; i++) { const t = i / d.length; l += ((Math.random() * 2 - 1) - l) * (.55 - .42 * t); d[i] = l * (1 - t) ** 3.4; } }
    const j = ctx.createConvolver(); j.buffer = ir; jekaS = ctx.createGain(); jekaS.gain.value = .1; jekaS.connect(j).connect(glavni); bus.glas.connect(jekaS); bus.efekt.connect(jekaS);
    await ctx.resume(); snimka('e').catch(() => 0); if (zaRadnju) this.ambijent(...zaRadnju);
  },
  utisaj(v) { nijemo = v; if (ctx) glavni.gain.setTargetAtTime(v ? 0 : 1, ctx.currentTime, .06); },
  pripremi(...L) { if (ctx) for (const k of L) if (POPIS[k] && !POPIS[k].n) snimka(k).catch(() => 0); },
  /** Duga snimka iz memorije kad se iz sobe izađe (mobiteli) */
  otpusti(...L) { for (const k of L) { kesh.delete(k); teret.delete(k); } }, get teret() { let n = 0; for (const [, q] of teret) n += q.b; return n; },
  trajanje(k) { return POPIS[k]?.d || 0; },

  /** Pušta snimku k. o: poz [x,y,z], kanal, g, redak (samo jedna rečenica), titl(redak), dogadaj(redak), kraj() */
  sviraj(k, o = {}) {
    const P = POPIS[k] || { d: 2, r: [] }, R = o.redak === undefined ? null : P.r[o.redak], od = R ? R[0] : 0, d = R ? R[1] - R[0] : P.d, h = { k, d, o, t0: null, i: -1, gotov: false, cekam: sat0() }; zivi.add(h);
    h.sat = () => h.t0 === null ? -1 : h.now() - h.t0; h.now = sat0;
    const kreni = b => { if (h.gotov) return; if (b && ctx.state === 'running') { h.now = () => ctx.currentTime; const s = ctx.createBufferSource(); s.buffer = b; if (o.brzina) s.playbackRate.value = o.brzina; const g = h.g = ctx.createGain(); g.gain.value = o.g ?? 1; let q = s.connect(g); if (o.poz) q = q.connect(h.p = mjesto(o.poz, o.ref, o.roll)); q.connect(bus[o.kanal || 'glas']); s.start(ctx.currentTime + .02, od, d + (R ? .05 : .5)); h.s = s; } h.t0 = h.now() + .02; };
    if (ctx && POPIS[k] && !POPIS[k].n) Promise.all([snimka(k), budan()]).then(([b]) => kreni(b), () => kreni(null)); else kreni(null);
    h.stani = (u = .18) => { if (h.gotov) return; h.gotov = true; zivi.delete(h); if (h.g) { h.g.gain.setTargetAtTime(0, ctx.currentTime, u / 3); const s = h.s; setTimeout(() => { try { s.stop(); } catch { /* već stoji */ } }, u * 1000 + 60); } o.titl?.(null); o.prekid?.(); };
    h.glasnoca = (v, u = .3) => h.g?.gain.setTargetAtTime(v, ctx.currentTime, u); return h;
  },
  /** Poziva se svaki kadar: titlovi, događaji i krajevi */
  korak() { for (const h of [...zivi]) { const t = h.sat(); if (t < 0) { if (sat0() - h.cekam > 12) { h.now = sat0; h.t0 = sat0(); } continue; } const P = POPIS[h.k], r = P?.r || []; if (h.o.redak === undefined) { while (h.i + 1 < r.length && r[h.i + 1][0] <= t) { h.i++; h.o.titl?.(r[h.i]); h.o.dogadaj?.(r[h.i]); } } else if (h.i < 0) { h.i = h.o.redak; h.o.titl?.(r[h.i]); } if (t >= h.d) { h.gotov = true; zivi.delete(h); h.o.titl?.(null); h.o.kraj?.(); } } },
  /** Kratki efekt iz zajedničke snimke */
  e(ime, o = {}) { const P = POPIS.e; if (!P) return null; const L = P.r.map((q, i) => [q, i]).filter(([q]) => q[2] === ime || q[2].startsWith(ime + '#')); if (!L.length || !ctx) return null; const [q, i] = L[Math.random() * L.length | 0]; return this.sviraj('e', { kanal: 'efekt', ...o, redak: i, titl: undefined, d: q[1] - q[0] }); },

  ambijent(k, sad = {}) { zaRadnju = [k, sad]; if (!ctx) return; jekaS.gain.setTargetAtTime(JEKA[k] ?? .1, ctx.currentTime, .4); this.petlja('soba', POPIS['a/' + k] ? 'a/' + k : null, { g: 1 }); },
  /** Petlja pod imenom; novo ime snimke pretapa staru */
  petlja(ime, k, { g = 1, poz, u = .8 } = {}) { if (!ctx) return; const a = petlje[ime]; if (a && a.k === k) { a.g.gain.setTargetAtTime(g, ctx.currentTime, u / 2); return; } if (a) { a.g.gain.setTargetAtTime(0, ctx.currentTime, u / 2); const s = a.s; setTimeout(() => { try { s?.stop(); } catch { /* */ } }, u * 2500); delete petlje[ime]; } if (!k || !POPIS[k]) return; const n = petlje[ime] = { k, g: ctx.createGain(), s: null }; n.g.gain.value = 0; let q = n.g; if (poz) q = q.connect(mjesto(poz, 2)); q.connect(bus.amb); snimka(k).then(b => { if (petlje[ime] !== n) return; n.s = ctx.createBufferSource(); n.s.buffer = b; n.s.loop = true; n.s.loopStart = .1; n.s.loopEnd = Math.min(b.duration, .1 + POPIS[k].d); n.s.connect(n.g); n.s.start(0, .1 + Math.random() * POPIS[k].d * .9); n.g.gain.setTargetAtTime(g, ctx.currentTime, u / 2); }, () => 0); },
  stisaj(v) { if (ctx) bus.amb.gain.setTargetAtTime(RAZINA.amb * v, ctx.currentTime, .4); },
  slusaj(x, y, yaw) { if (!ctx) return; const L = ctx.listener, fx = -Math.sin(yaw), fz = -Math.cos(yaw); if (L.positionX) { L.positionX.value = x; L.positionY.value = 1.6; L.positionZ.value = -y; L.forwardX.value = fx; L.forwardZ.value = fz; } else { L.setPosition(x, 1.6, -y); L.setOrientation(fx, 0, fz, 0, 1, 0); } },
};
