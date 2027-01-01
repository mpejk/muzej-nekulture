// Sve što je u muzeju naslikano ili napisano crta se ovdje, na platno.
import { LEGENDE, KOMENTARI, OBAVIJESTI, GESTE, SEZONE } from './postav.js';

const SERIF = 'Marcellus, "Times New Roman", serif', SANS = '"Hanken Grotesk", system-ui, sans-serif', SPREJ = '#ff3d14';
function rng(s) { return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; }

/* ---------- pločice tekstura (0.5 = bez promjene) ---------- */
export function plocica(ime, n = 512) {
  const c = document.createElement('canvas'); c.width = c.height = n;
  const x = c.getContext('2d'), im = x.createImageData(n, n), d = im.data, r = rng(ime.length * 977 + ime.charCodeAt(0));
  const grid = k => { const a = new Float32Array(k * k); for (let i = 0; i < a.length; i++) a[i] = r(); return (u, v) => {
    u = ((u % 1) + 1) % 1 * k; v = ((v % 1) + 1) % 1 * k; const i = u | 0, j = v | 0; let f = u - i, g = v - j; f = f * f * (3 - 2 * f); g = g * g * (3 - 2 * g);
    const I = (i + 1) % k, J = (j + 1) % k; return (a[j * k + i] * (1 - f) + a[j * k + I] * f) * (1 - g) + (a[J * k + i] * (1 - f) + a[J * k + I] * f) * g; }; };
  const g4 = grid(4), g9 = grid(9), g23 = grid(23), g61 = grid(61), g140 = grid(140), glat = (u, v) => g4(u, v) * .62 + g9(u, v) * .38, fbm = (u, v) => g4(u, v) * .42 + g9(u, v) * .26 + g23(u, v) * .18 + g61(u, v) * .14;
  const cells = []; if (ime === 'teraco') for (let i = 0; i < 520; i++) cells.push([r(), r(), .006 + r() * r() * .022, r(), r() * 3.14]);
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
    const u = i / n, v = j / n, q = (j * n + i) * 4; let R = .5, G = .5, B = .5, H = .5;
    if (ime === 'zbuka') { const t = (fbm(u, v) - .5) * .09 + (g140(u, v) - .5) * .05; R = G = B = .5 + t; }
    else if (ime === 'asfalt') { const t = (r() - .5) * .3 + (fbm(u, v) - .5) * .28; R = G = B = .5 + t; H = .5 + (fbm(u + .3, v) - .5) * .9; }
    else if (ime === 'beton') { const t = (fbm(u, v) - .5) * .3 + (g140(u, v) - .5) * .07; R = .5 + t; G = R; B = .5 + t * .96; H = .5 + (g9(u, v) - .5) * .6;
      const lx = Math.min(Math.abs((u * 2) % 1 - .5), 1), ly = Math.abs((v * 2) % 1 - .5); if (lx < .004 || ly < .004) { R *= .72; G *= .72; B *= .72; }
      const hx = (u * 4) % 1 - .5, hy = (v * 4) % 1 - .5; if (Math.hypot(hx, hy) < .022) { R *= .5; G *= .5; B *= .5; } }
    else if (ime === 'mramor') { const w = g4(u, v) * .7 + g9(u, v) * .1, p = Math.abs(Math.sin((u + v + w) * Math.PI * 2)), b = Math.abs(Math.sin((u - v + g4(v, u) * .8 + g23(u, v) * .03) * Math.PI * 2));
      const t = -.17 * Math.pow(1 - p, 11) * (.35 + g9(v, u)) - .1 * Math.pow(1 - b, 18) - (glat(u + .4, v) - .5) * .07; R = .5 + t; G = .5 + t * .97; B = .5 + t * .9; }
    else if (ime === 'kamen') { const t = (fbm(u, v) - .5) * .22 + (g140(u, v) > .74 ? -.1 : 0) + (r() - .5) * .05; R = .5 + t; G = .5 + t; B = .5 + t * 1.1; }
    else if (ime === 'drvo') { const red = Math.floor(v * 10), s = (Math.sin(red * 127.1) * 43758.5) % 1, uu = u + Math.abs(s), br = Math.floor(uu * 2), t2 = Math.abs((Math.sin(red * 31.7 + (br % 2) * 78.2) * 9631.3) % 1);
      const gr = g140(u * .25 + s, v * 2.2) * .5 + g61(u * .12 + s, v * 3) * .5, e1 = (v * 10) % 1, e2 = (uu * 2) % 1, seam = e1 < .03 || e2 < .004 ? .55 : 1; const t = (t2 - .5) * .22 + (gr - .5) * .3;
      R = (.5 + t) * seam; G = (.5 + t * 1.06) * seam; B = (.5 + t * 1.12) * seam; H = .5 + (gr - .5) * .5; }
    d[q] = R * 255; d[q + 1] = G * 255; d[q + 2] = B * 255; d[q + 3] = 255;
  }
  x.putImageData(im, 0, 0);
  if (ime === 'teraco') { x.fillStyle = 'rgb(128,128,128)'; x.fillRect(0, 0, n, n);
    for (const [u, v, s, t, a] of cells) for (const ox of [-1, 0, 1]) for (const oy of [-1, 0, 1]) { const X = (u + ox) * n, Y = (v + oy) * n; if (X < -20 || Y < -20 || X > n + 20 || Y > n + 20) continue;
      const g = t < .4 ? 150 + t * 60 : t < .75 ? 96 + t * 30 : 118; x.fillStyle = t > .9 ? 'rgb(138,112,92)' : `rgb(${g},${g},${g - 4})`; x.beginPath(); x.ellipse(X, Y, s * n, s * n * (.5 + t * .4), a, 0, 7); x.fill(); } }
  return c;
}

/* ---------- pomoćno ---------- */
function prelomi(x, t, w) { const o = []; for (const red of t.split('\n')) { let l = ''; for (const r of red.split(' ')) { const p = l ? l + ' ' + r : r; if (x.measureText(p).width > w && l) { o.push(l); l = r; } else l = p; } o.push(l); } return o; }
function stane(x, t, font, w, max) { let s = max; do { x.font = font(s); s *= .96; } while (x.measureText(t).width > w && s > 4); return s / .96; }

// Sprejano NE: potez, magla i curenje
export function sprej(x, X, Y, s, seed = 7) {
  const r = rng(seed * 131), P = [[[0, 1], [.03, .5], [.02, .04], [.26, .5], [.5, .97], [.52, .45], [.5, -.02]], [[1.16, .0], [.9, .05], [.84, .1], [.83, .5], [.84, .92], [1.0, .98], [1.2, .93]], [[.84, .5], [1.0, .47], [1.13, .5]]];
  x.save(); x.fillStyle = x.strokeStyle = SPREJ; x.lineCap = x.lineJoin = 'round';
  const pt = (p, t) => { const k = t * (p.length - 1), i = Math.min(p.length - 2, k | 0), f = k - i; return [X + (p[i][0] + (p[i + 1][0] - p[i][0]) * f) * s, Y + (p[i][1] + (p[i + 1][1] - p[i][1]) * f) * s]; };
  for (const p of P) { for (let i = 0; i < 900; i++) { const [a, b] = pt(p, r()), d = (r() + r() + r() - 1.5) * s * .2, e = (r() + r() + r() - 1.5) * s * .2; x.globalAlpha = .5 * r(); const q = s * .0065 * (.4 + r()); x.fillRect(a + d, b + e, q, q); }
    for (const [w, al] of [[.15, .28], [.125, .5], [.1, 1]]) { x.globalAlpha = al; x.lineWidth = s * w; x.beginPath(); for (let i = 0; i <= 50; i++) { const [a, b] = pt(p, i / 50); i ? x.lineTo(a, b) : x.moveTo(a, b); } x.stroke(); } }
  x.globalAlpha = .95; for (const [a, b, l] of [[.03, .98, .42], [.5, .96, .2], [.86, .9, .3], [1.1, .96, .55]]) { x.lineWidth = s * .022; x.beginPath(); x.moveTo(X + a * s, Y + b * s); x.lineTo(X + a * s, Y + (b + l) * s); x.stroke(); x.beginPath(); x.arc(X + a * s, Y + (b + l) * s, s * .019, 0, 7); x.fill(); }
  x.restore();
}
export function znak(x, X, Y, s, boja, sjena = true) { // s = visina slova
  x.save(); x.textBaseline = 'alphabetic'; x.fillStyle = boja; x.font = `${s * 1.42}px ${SERIF}`;
  if (sjena) { x.shadowColor = 'rgba(0,0,0,.45)'; x.shadowBlur = s * .09; x.shadowOffsetY = s * .07; x.shadowOffsetX = s * .03; }
  x.fillText('MUZEJ', X + s * 1.34, Y + s); x.fillText('KULTURE', X + s * 1.34, Y + s * 2.45); x.restore(); sprej(x, X, Y + s * 1.36, s * 1.13);
}
const nadji = id => LEGENDE.find(l => l.id === id);

/* ---------- slikari: (x, W, H, argument, stanje) ---------- */
export const PPM = { logo: 210, svi: 170, oni: 150, sezona: 150, ulica: 120, legenda: 1500, kartica: 1300, ubrus: 620, portret: 620, dosje: 900, komentar: 420, obavijest: 760, plakat: 620, rjesenje: 620, postament: 420, salter: 460, utijeku: 900, rezervirano: 1000, sitno: 4200 };
export const SLIKAR = {
  logo(x, W, H) { const k = W / 6.76; znak(x, 2.82 * k, H - 3.72 * k, .46 * k, '#26262b'); },
  svi(x, W, H, _, st) { const k = W / 6.76, c = W / 2; x.fillStyle = '#1b1b1f'; x.textAlign = 'center'; const t1 = 'Svi drugi su', t2 = 'nekulturni.'; const s = stane(x, t2, z => `${z}px ${SERIF}`, 4.5 * k, 1.5 * k); x.font = `${s}px ${SERIF}`;
    x.fillText(t1, c, H - 2.66 * k); x.fillText(t2, c, H - 1.72 * k); if (st.potpis) { x.textAlign = 'right'; x.font = `500 ${.15 * k}px ${SANS}`; x.fillText('posjetitelj br. ' + st.broj, c + 2.2 * k, H - 1.36 * k); } },
  oni(x, W, H, strana) { const k = W / 9.76, s = 1.05 * k; x.fillStyle = '#c8261b'; x.font = `${s * 1.1}px ${SERIF}`; x.textAlign = 'center'; const zid = W; x.save(); const cx = zid * .5 + (strana === 'j' ? -2.2 : 2.2) * k; x.fillText('ONI', cx, H - 4.15 * k); x.restore(); },
  sezona(x, W, H, _, st) { const k = W / 11.76; x.fillStyle = '#1b1b1f'; x.textAlign = 'left'; x.font = `${.62 * k}px ${SERIF}`; x.fillText(SEZONE[st.sezona], 2.3 * k, H - 3.45 * k); x.font = `500 ${.2 * k}px ${SANS}`; x.fillText('Promjenjivi postav, ' + st.sezona + ' od 3', 2.34 * k, H - 3.08 * k); },
  ulica(x, W, H) { const k = W / 7.76, r = rng(5); x.lineCap = 'butt';
    x.fillStyle = 'rgba(240,238,230,.86)'; for (let i = 0; i < 6; i++) x.fillRect((3.9 + i * .62) * k, 1.0 * k, .36 * k, 2.1 * k);
    x.strokeStyle = 'rgba(238,182,20,.92)'; x.lineWidth = .11 * k; x.beginPath(); const y0 = 11.0 * k; for (let i = 0; i <= 10; i++) { const X = (.55 + i * .46) * k, Y = y0 + (i % 2 ? .42 : 0) * k; i ? x.lineTo(X, Y) : x.moveTo(X, Y); } x.stroke(); x.beginPath(); x.moveTo(.5 * k, 8.3 * k); x.lineTo(5.3 * k, 8.3 * k); x.stroke();
    x.fillStyle = 'rgba(150,148,142,.5)'; x.fillRect(0, 0, 1.3 * k, H); x.strokeStyle = 'rgba(30,30,34,.5)'; x.lineWidth = .012 * k; for (let i = 0; i < 32; i++) { x.beginPath(); x.moveTo(0, i * .42 * k); x.lineTo(1.3 * k, i * .42 * k); x.stroke(); } for (const a of [.43, .86, 1.3]) { x.beginPath(); x.moveTo(a * k, 0); x.lineTo(a * k, H); x.stroke(); }
    x.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 5200; i++) { x.globalAlpha = r() * .55; const s = r() * r() * .05 * k; x.fillRect(r() * W, r() * H, s, s); } x.globalAlpha = 1; x.globalCompositeOperation = 'source-over';
    x.fillStyle = 'rgba(12,12,16,.35)'; for (const [a, b, s] of [[3, 9.9, .42], [5.9, 7.1, .2], [2.4, 5.4, .16]]) { x.beginPath(); x.ellipse(a * k, b * k, s * 1.4 * k, s * k, .3, 0, 7); x.fill(); } },
  rjesenje(x, W, H) { x.fillStyle = 'rgba(0,0,0,.16)'; x.font = `500 ${W * .05}px ${SANS}`; x.textAlign = 'center'; x.beginPath(); x.arc(W / 2, H * .2, W * .008, 0, 7); x.fill(); },
  legenda(x, W, H, id) { const l = nadji(id); if (!l) return; const p = W * .075; x.fillStyle = '#16161a'; x.textBaseline = 'alphabetic'; const s = stane(x, l.naslov, z => `${z}px ${SERIF}`, W - 2 * p, W * .1); x.font = `${s}px ${SERIF}`; x.fillText(l.naslov, p, p + s * .8); let y = p + s * 1.5;
    x.font = `500 ${W * .036}px ${SANS}`; x.fillStyle = '#5b5b62'; for (const r of prelomi(x, l.tehnika, W - 2 * p)) { x.fillText(r, p, y); y += W * .047; } y += W * .02; x.fillStyle = '#16161a'; x.font = `400 ${W * .039}px ${SANS}`; for (const r of prelomi(x, l.tekst, W - 2 * p)) { x.fillText(r, p, y); y += W * .053; }
    x.fillStyle = SPREJ; x.font = `600 ${W * .045}px ${SANS}`; x.fillText('„' + l.izgovor + '“', p, H - p * .8); },
  sitno(x, W, H) { x.fillStyle = '#222'; x.font = `500 ${H * .17}px ${SANS}`; x.textAlign = 'center'; x.fillText('Bez naziva. Ne prelaziti crtu.', W / 2, H * .4, W * .94); x.fillText('Da biste ovo pročitali, već jeste.', W / 2, H * .68, W * .94); },
  kartica(x, W, H, a) { const [i, s] = a.split(':').map(Number), g = GESTE[i], q = g[1 + s], ok = q[2]; x.fillStyle = ok ? '#1c6b46' : '#b8261a'; x.fillRect(0, 0, W, H * .31); x.fillStyle = '#fff'; x.font = `600 ${H * .15}px ${SANS}`; x.fillText(q[0], W * .06, H * .215, W * .88); x.fillStyle = '#16161a'; const t = stane(x, q[1], z => `${z}px ${SERIF}`, W * .88, H * .25); x.font = `${t}px ${SERIF}`; x.fillText(q[1], W * .06, H * .6); x.fillStyle = '#5b5b62'; x.font = `500 ${H * .115}px ${SANS}`; x.fillText(g[0], W * .06, H * .87, W * .88); },
  ubrus(x, W, H, a) { const r = rng(31 + +a); x.fillStyle = 'rgba(0,0,0,.03)'; for (let i = 0; i < W; i += 5) x.fillRect(i, 0, 1, H); const m = (X, Y, s, c) => { x.fillStyle = c; x.beginPath(); for (let i = 0; i <= 20; i++) { const t = i / 20 * 6.283, q = s * (.8 + .35 * r()); x.lineTo(X + Math.cos(t) * q, Y + Math.sin(t) * q * .7); } x.fill(); };
    if (a === '0') { m(W * .45, H * .42, W * .2, 'rgba(150,20,26,.55)'); m(W * .62, H * .6, W * .1, 'rgba(190,90,20,.5)'); m(W * .3, H * .66, W * .05, 'rgba(150,20,26,.5)'); } else { x.strokeStyle = 'rgba(96,52,20,.6)'; for (let i = 0; i < 3; i++) { x.lineWidth = W * .016 * (1 + r()); x.beginPath(); x.ellipse(W * .5 + i * 4, H * .5, W * .27, W * .26, 0, .3 + i, 5.6 + i); x.stroke(); } m(W * .72, H * .74, W * .03, 'rgba(96,52,20,.6)'); } },
  plakat(x, W, H) { x.fillStyle = '#5e1016'; x.fillRect(0, 0, W, H); x.fillStyle = '#f0d9a8'; x.textAlign = 'center'; const c = W / 2; x.font = `${W * .18}px ${SERIF}`; x.fillText('Folija', c, H * .2); x.font = `${W * .07}px ${SERIF}`; x.fillText('za tijelo i orgulje, d-mol', c, H * .28);
    x.lineWidth = W * .006; x.strokeStyle = '#f0d9a8'; for (let i = 0; i < 5; i++) { x.beginPath(); x.moveTo(W * .1, H * (.4 + i * .026)); x.lineTo(W * .9, H * (.4 + i * .026)); x.stroke(); } [[.2, .5], [.3, .49], [.42, .47], [.55, .445], [.66, .46], [.78, .48]].forEach(([a, b], i) => { x.beginPath(); x.ellipse(W * a, H * b, W * .028, W * .02, -.4, 0, 7); x.fill(); x.fillRect(W * a + W * .022, H * b - H * .085, W * .007, H * .085); });
    x.font = `${W * .066}px ${SERIF}`; ['Grave', 'Allegro con aria', 'Largo, poi sforzato'].forEach((t, i) => x.fillText(t, c, H * (.64 + i * .07))); x.font = `500 ${W * .042}px ${SANS}`; x.fillText('Molimo ostanite do kraja.', c, H * .92); },
  postament(x, W, H) { const t = ['ZNATE', 'LI VI', 'TKO SAM', 'JA?'], s = H * .2; x.textAlign = 'center'; x.font = `${s}px ${SERIF}`; t.forEach((r, i) => { const Y = H * .23 + i * s * 1.12; x.fillStyle = 'rgba(255,255,255,.35)'; x.fillText(r, W / 2 + 1.5, Y + 2); x.fillStyle = 'rgba(30,30,32,.86)'; x.fillText(r, W / 2, Y); }); },
  salter(x, W, H) { x.fillStyle = '#e9c67f'; x.textAlign = 'center'; x.font = `${H * .72}px ${SERIF}`; x.fillText('DOĐITE SUTRA', W / 2, H * .76, W * .96); },
  utijeku(x, W, H) { x.fillStyle = '#8d1218'; x.fillRect(0, 0, W, H); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `${H * .52}px ${SERIF}`; x.fillText('Ispovijed u tijeku', W / 2, H * .68); },
  rezervirano(x, W, H) { x.fillStyle = '#1557b0'; x.fillRect(0, 0, W, H); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `600 ${H * .21}px ${SANS}`; x.fillText('Mjesto za starije osobe', W / 2, H * .44, W * .9); x.font = `400 ${H * .17}px ${SANS}`; x.fillText('i sve koji teže stoje', W / 2, H * .7, W * .9); },
  komentar(x, W, H, i) { const t = KOMENTARI[i]; let s = H * .24, L; do { x.font = `${s}px ${SERIF}`; L = prelomi(x, t, W); s *= .94; } while ((L.length * s * 1.3 > H || L.some(l => x.measureText(l).width > W)) && s > 8); s /= .94; x.textAlign = 'center'; const y = H / 2 - (L.length - 1) * s * .6; L.forEach((l, j) => { x.fillStyle = 'rgba(255,250,235,.7)'; x.fillText(l, W / 2 + s * .03, y + j * s * 1.2 + s * .38); x.fillStyle = 'rgba(58,42,24,.9)'; x.fillText(l, W / 2, y + j * s * 1.2 + s * .35); }); },
  obavijest(x, W, H, i) { const t = OBAVIJESTI[i].split('\n'), hand = i % 3 === 1; x.fillStyle = '#23232a'; x.font = hand ? `italic 500 ${W * .083}px Georgia, serif` : `500 ${W * .074}px ${SANS}`; t.forEach((r, j) => x.fillText(r, W * .1, H * .2 + j * W * .112)); x.fillStyle = 'rgba(190,175,130,.55)'; x.save(); x.translate(W / 2, H * .03); x.rotate(.04); x.fillRect(-W * .14, -H * .035, W * .28, H * .07); x.restore(); if (i % 4 === 2) { x.strokeStyle = '#c8261b'; x.lineWidth = W * .012; x.beginPath(); x.moveTo(W * .1, H * .235); x.lineTo(W * .78, H * .23); x.stroke(); } },
  portret(x, W, H, n) { const r = rng(n.length * 97 + n.charCodeAt(1)), bg = { vozac: ['#3a4a5c', '#11161d'], vlasnik: ['#4a5a3a', '#12170d'], susjed: ['#5c4a30', '#18110a'], sluzbenik: ['#54323a', '#170c10'] }[n]; const g = x.createRadialGradient(W * .58, H * .32, W * .05, W * .5, H * .5, H * .72); g.addColorStop(0, bg[0]); g.addColorStop(1, bg[1]); x.fillStyle = g; x.fillRect(0, 0, W, H);
    for (let i = 0; i < 700; i++) { x.globalAlpha = .05; x.strokeStyle = r() > .5 ? '#fff' : '#000'; x.lineWidth = 1 + r() * 4; const a = r() * W, b = r() * H; x.beginPath(); x.moveTo(a, b); x.quadraticCurveTo(a + 20 * r(), b + 10, a + 40 * (r() - .3), b + 30 * (r() - .5)); x.stroke(); } x.globalAlpha = 1;
    const c = W / 2, tijelo = '#1a1a1e'; x.fillStyle = tijelo; x.beginPath(); x.moveTo(W * .08, H); x.bezierCurveTo(W * .1, H * .66, W * .28, H * .62, W * .41, H * .58); x.lineTo(W * .59, H * .58); x.bezierCurveTo(W * .74, H * .62, W * .9, H * .66, W * .92, H); x.fill(); x.fillRect(W * .42, H * .45, W * .16, H * .16); x.beginPath(); x.ellipse(c, H * .36, W * .145, W * .2, 0, 0, 7); x.fill();
    const lg = x.createLinearGradient(W * .3, 0, W * .8, 0); lg.addColorStop(0, 'rgba(0,0,0,0)'); lg.addColorStop(1, 'rgba(255,236,200,.28)'); x.fillStyle = lg; x.beginPath(); x.ellipse(c, H * .36, W * .145, W * .2, 0, 0, 7); x.fill(); x.beginPath(); x.moveTo(W * .6, H * .6); x.bezierCurveTo(W * .74, H * .62, W * .9, H * .66, W * .92, H); x.lineTo(W * .7, H); x.fill();
    x.strokeStyle = '#c9c4b4'; x.fillStyle = '#c9c4b4'; x.lineWidth = W * .02; if (n === 'vozac') { x.strokeStyle = '#8f8b80'; x.lineWidth = W * .035; x.beginPath(); x.arc(c, H * .93, W * .27, Math.PI * 1.08, Math.PI * 1.92); x.stroke(); } if (n === 'vlasnik') { x.lineWidth = W * .014; x.strokeStyle = '#b5301f'; x.beginPath(); x.moveTo(W * .7, H * .86); x.quadraticCurveTo(W * .86, H * .84, W, H * .97); x.stroke(); } if (n === 'susjed') { x.fillStyle = '#d98a1d'; x.fillRect(W * .6, H * .76, W * .2, H * .07); x.fillRect(W * .6, H * .8, W * .07, H * .11); x.fillStyle = '#b9b9b9'; x.fillRect(W * .8, H * .785, W * .14, H * .016); } if (n === 'sluzbenik') { x.strokeStyle = '#a79a78'; x.lineWidth = W * .012; for (let i = 0; i < 7; i++) { x.beginPath(); x.moveTo(W * (.08 + i * .14), H * .5); x.lineTo(W * (.08 + i * .14), H); x.stroke(); } } },
  dosje(x, W, H, _, st) { const p = W * .07; x.fillStyle = '#16161a'; x.font = `${W * .088}px ${SERIF}`; x.fillText('Posjetitelj br. ' + st.broj, p, p + W * .06); let y = p + W * .13; x.font = `500 ${W * .033}px ${SANS}`; x.fillStyle = '#44444a'; for (const r of prelomi(x, 'Mješovita tehnika: meso, kosti, uvjerenje. Trajanje: ' + st.trajanje, W - 2 * p)) { x.fillText(r, p, y); y += W * .045; } y += W * .035;
    x.fillStyle = '#16161a'; if (!st.zapisi.length) { x.font = `400 ${W * .04}px ${SANS}`; for (const r of prelomi(x, 'Nijedan zapis. Vjerojatno ste znali da vas netko gleda.', W - 2 * p)) { x.fillText(r, p, y); y += W * .056; } }
    for (const z of st.zapisi) { x.font = `600 ${W * .036}px ${SANS}`; x.fillText(z.vrijeme, p, y); x.font = `400 ${W * .037}px ${SANS}`; for (const r of prelomi(x, z.tekst, W - 2 * p - W * .13)) { x.fillText(r, p + W * .13, y); y += W * .05; } y += W * .022; }
    x.font = `400 ${W * .034}px ${SANS}`; x.fillStyle = '#44444a'; let b = H - p * 2.3; for (const r of st.bilanca.slice().reverse()) { x.fillText(r, p, b); b -= W * .048; } x.fillStyle = SPREJ; x.font = `600 ${W * .043}px ${SANS}`; x.fillText(st.potpis ? '„' + st.potpis + '“' : 'Izjava autora: čeka se', p, H - p); },
};
