// Muzej: hodanje, natpisi, vođenje, titlovi, dosje i sučelje. Doživljaji po sobama su u dozivljaji.js.
import { THREE, R, kadar, kam, V, $, stisni, DODIR, MIRNO, sobe, kljuc, ucitaj, pripremi, vidljivo, svjetlina, prilagodi, smanji, kadSpremna, ja3, lik, STEDI, susjedne } from './svijet.js';
import { SOBE, RED, VRATA, IZLOSCI, IZVORI, SEZONE } from './postav.js';
import { EN, IZVORI_EN } from './en.js';
import { PRIJEVOD } from './zid-en.js';
import { VODIC, SCENE, GURANJE } from './scene.js';
import { zvuk, POPIS } from './zvuk.js';
import { RADNJE, POSEBNE, naUlaz, naIzlaz, svaki, FOTO, slikaj, kraj, odGuranja, brava, voznja, kocnica, vrataT, otvoriVrata, vrataC, otvoriC } from './dozivljaji.js';

const TEST = window.__test || {}, spremi = (k, v) => { try { localStorage.setItem('nekultura-' + k, JSON.stringify(v)); } catch { /* bez pamćenja */ } }, procitaj = k => { try { return JSON.parse(localStorage.getItem('nekultura-' + k)); } catch { return null; } };
export { spremi, procitaj };
export const st = { broj: (procitaj('broj') || 0) + 1, karta: false, bezKarte: false, sezona: 1, sezone: new Set([1]), zapisi: [], procitano: new Set(), scene: new Set(), sobe: new Set(['P']), pocetak: 0, vodic: false, cula: new Set(), obrazac: null, slike: 0, guranja: 0, sjedi: null, popeo: false, kraj: false };
export const ja = { x: 2.1, y: 1.0, yaw: -.35, pitch: .03, oko: 1.62, visina: 1.62, soba: 'P', put: null, cilj: null, gleda: 0 };
export const izlozak = id => IZLOSCI.find(q => q.id === id), sad = () => performance.now() / 1000, daljina = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]), smjer = (g, od = [ja.x, ja.y, ja.oko]) => { const dx = g[0] - od[0], dy = g[1] - od[1]; return [Math.atan2(-dx, dy), stisni(Math.atan2((g[2] ?? od[2]) - od[2], Math.hypot(dx, dy)), -1.2, 1)]; }, kut = a => ((a + Math.PI) % 6.283185 + 6.283185) % 6.283185 - Math.PI;

// Redoslijed obilaska: prati narančastu crtu
export const RUTA = ['svi', 'kucni-red', 'red', 'garderoba', 'blagajna', 'auto', 'poruka', 'romobil', 'drek', 'ivana', 'opusak', 'nebo', 'glomazni', 'mural', 'ulaz', 'torba', 'stap', 'nokti', 'halo', 'ruksak', 'kasni', 'partitura', 'koncert', 'snima',
  'hodnik', 'zid', 'lift', 'kaslici', 'nedjelja', 'svedski', 'seljacina', 'mrtva', 'stol', 'rucak', 'obrazac', 'cekaonica', 'veza', 'salter', 'postolje', 'kuverta', 'lapidarij', 'rucnik', 'susjedi', 'vic', 'eanasir', 'izgovori', 'parking', 'zidgraf', 'pompeji', 'dubrovnik', 'nogomet', 'erazmo', 'kava', 'brada', 'franklin', 'mozart', 'hlace', 'tokio', 'budicki', 'centimetar', 'psi', 'fliper', 'skejt',
  'popis', 'tekst', 'rijec', 'oni', 'gumb', 'fontana', 'okvir', 'vozac', 'pas', 'susjed', 'sluzbenica', 'gost', 'strucnjak', 'pusacica', 'majka', 'ogledalo', 'sutra', 'sjela', 'cjenik', 'konobar', 'stolovi', 'rezervirano', 'vani', 'zahod', 'zvake', 'zadruge', 'zasebe'];

/* ---------- poruke, titlovi, dosje ---------- */
let porT; export function poruka(t, s = 3.4) { const p = $('poruka'); p.textContent = t; p.classList.remove('skriveno'); clearTimeout(porT); porT = setTimeout(() => p.classList.add('skriveno'), s * 1000); }
const titlovi = {}; function crtajTitl() { const r = titlovi.glas || titlovi.vodic, e = $('titl'); e.classList.toggle('skriveno', !r); if (r) e.textContent = r[3]; }
const titl = kanal => r => { titlovi[kanal] = r && r[3] ? r : null; crtajTitl(); };
export const vrijeme = () => { const s = Math.max(0, sad() - st.pocetak); return (s / 60 | 0) + ':' + String(s % 60 | 0).padStart(2, '0'); };
export function zapisi(id) { if (!st.zapisi.some(q => q.id === id)) st.zapisi.push({ id, kad: vrijeme() }); }

/* ---------- glasovi ---------- */
export const glas = { h: null, v: null };
/** Scena uz izložak. Nova prekida staru. */
export function scena(id, o = {}) { const k = o.snimka || 's/' + id, q = izlozak(id); glas.h?.stani(); glas.v?.glasnoca(.16); glas.sam = false; st.scene.add(id); const h = glas.h = zvuk.sviraj(k, { poz: q ? [q.g[0], q.g[1], Math.max(.8, Math.min(2.6, q.g[2]))] : undefined, titl: titl('glas'), ...o, kraj() { if (glas.h === h) glas.h = null; glas.v?.glasnoca(1); o.kraj?.(); }, prekid() { if (glas.h === h) glas.h = null; glas.v?.glasnoca(1); o.prekid?.(); } }); return h; }
/** Audiovodič. k: 'v/soba' uvod, 'n/izložak' objašnjenje; o: izložak o kojem je riječ; uvijek: gotovo() i nakon preskakanja */
export function vodic(k, { gotovo: g, uvijek, o } = {}) { glas.v?.stani(); glas.o = o || null; if (o) st.cula.add(o); const kraj_ = () => { if (glas.v === h) { glas.v = null; $('bt-preskoci').hidden = true; } gumbPrice(); }; const h = glas.v = zvuk.sviraj(k, { kanal: 'vodic', titl: titl('vodic'), kraj() { kraj_(); g?.(); }, prekid() { kraj_(); if (uvijek) g?.(); } }); $('bt-preskoci').hidden = false; gumbPrice(); }
const objasni = (id, gotovo) => vodic('n/' + id, { o: id, gotovo });
/** Prekidač: uključen kreće odmah, s otvorenim natpisom ili uvodom u sobu; isključen šuti */
export function audiovodic(v = !st.vodic) { st.vodic = v; const b = $('bt-vodic'); b.setAttribute('aria-pressed', v); b.textContent = v ? 'Audiovodič: da' : 'Audiovodič: ne'; if (!v) glas.v?.stani(); else if (usao) { if (zvuk.nijemo) utisaj(false); if (otvoren) { glas.h?.stani(); objasni(otvoren); } else vodic('v/' + ja.soba); } gumbPrice(); }
function gumbPrice() { $('bt-prica').textContent = !st.vodic ? 'Uključi audiovodič' : glas.v && glas.o === otvoren ? 'Zaustavi' : st.cula.has(otvoren) ? 'Poslušaj ponovno' : 'Poslušaj'; }

/* ---------- sudari i put ---------- */
const dijelovi = k => SOBE[k].dod ? [SOBE[k].r, SOBE[k].dod] : [SOBE[k].r];
const ZID = []; for (const k in SOBE) for (const [a, b, c, d] of dijelovi(k)) { for (const [os, pol, od, dok] of [['y', b, a, c], ['y', d, a, c], ['x', a, b, d], ['x', c, b, d]]) { let L = [[od, dok]]; for (const v of VRATA) if (v[0] === os && Math.abs(v[1] - pol) < .01) L = L.flatMap(([p, q]) => v[3] <= p || v[2] >= q ? [[p, q]] : [[p, v[2]], [v[3], q]].filter(([m, n]) => n - m > .01)); for (const [p, q] of L) ZID.push({ r: os === 'y' ? [p, pol - .1, q, pol + .1] : [pol - .1, p, pol + .1, q] }); } }
const spremna = k => sobe[kljuc(k, st.sezona)]?.spremna; export const mekani = []; export const zapreke = {}; // zapreke: pokretne pravokutne prepreke po imenu
const KOR = .125, NX = 290, Y0 = -4.5, NY = 214; let mreza = new Uint8Array(NX * NY), tvrdi = [], cijena = new Uint8Array(NX * NY);
export function izgradi() {
  tvrdi = [...ZID, ...Object.values(zapreke)]; mekani.length = 0;
  for (const v of VRATA) if (!spremna(v[5]) || !spremna(v[6]) || brava(v, ja.soba)) tvrdi.push({ r: v[0] === 'y' ? [v[2], v[1] - .1, v[3], v[1] + .1] : [v[1] - .1, v[2], v[1] + .1, v[3]], vrata: v });
  for (const k in sobe) { const S = sobe[k]; if (!S.spremna || (k[0] === 'R' && k !== kljuc('R', st.sezona))) continue; for (const s of S.sudari) { if (s.cvor) { const o = S.cvor[s.cvor]; if (!o || o.userData.maknut) continue; const m = o.userData.mek ||= { S, o, x: s.c[0], y: s.c[1], r: s.c[2], a: 0, b: 0, va: 0, vb: 0, px: o.position.x, pz: o.position.z, ry: o.rotation.y, k: s.cvor, visi: o.userData.visi }; mekani.push(m); } else tvrdi.push(s); } }
  mreza.fill(0); cijena.fill(0); const r = .27; for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) { const x = (i + .5) * KOR, y = (j + .5) * KOR + Y0, n = j * NX + i; for (const c of tvrdi) if (c.r ? x > c.r[0] - r && x < c.r[2] + r && y > c.r[1] - r && y < c.r[3] + r : Math.hypot(x - c.c[0], y - c.c[1]) < c.c[2] + r) { mreza[n] = 1; break; } if (!mreza[n]) for (const m of mekani) if (Math.hypot(x - m.x, y - m.y) < m.r + .24) { cijena[n] = 3; break; } }
}
const slob = (i, j) => i >= 0 && j >= 0 && i < NX && j < NY && !mreza[j * NX + i];
function najblize(x, y) { const i = x / KOR | 0, j = (y - Y0) / KOR | 0; if (slob(i, j)) return [i, j]; let n = null, nd = 1e9; for (let b = -14; b <= 14; b++) for (let a = -14; a <= 14; a++) { const d = a * a + b * b; if (d < nd && slob(i + a, j + b)) { nd = d; n = [i + a, j + b]; } } return n; }
export function put(x0, y0, x1, y1) {
  const a = najblize(x0, y0), b = najblize(x1, y1); if (!a || !b) return null; const S = a[1] * NX + a[0], E = b[1] * NX + b[0], g = new Float32Array(NX * NY).fill(1e9), od = new Int32Array(NX * NY).fill(-1), gotov = new Uint8Array(NX * NY), hp = [[0, S]]; g[S] = 0; const h = n => Math.hypot(n % NX - b[0], (n / NX | 0) - b[1]);
  const gura = q => { hp.push(q); let i = hp.length - 1; while (i) { const p = (i - 1) >> 1; if (hp[p][0] <= hp[i][0]) break; [hp[p], hp[i]] = [hp[i], hp[p]]; i = p; } }, vadi = () => { const t = hp[0], l = hp.pop(); if (hp.length) { hp[0] = l; let i = 0; for (;;) { let m = i; for (const c of [2 * i + 1, 2 * i + 2]) if (c < hp.length && hp[c][0] < hp[m][0]) m = c; if (m === i) break; [hp[m], hp[i]] = [hp[i], hp[m]]; i = m; } } return t; };
  while (hp.length) { const [, n] = vadi(); if (gotov[n]) continue; gotov[n] = 1; if (n === E) break; const i = n % NX, j = n / NX | 0; for (const [p, q, w] of [[1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1], [1, 1, 1.414], [1, -1, 1.414], [-1, 1, 1.414], [-1, -1, 1.414]]) { if (!slob(i + p, j + q) || (p && q && (!slob(i + p, j) || !slob(i, j + q)))) continue; const m = (j + q) * NX + i + p, c = g[n] + w * (1 + cijena[m]); if (c < g[m]) { g[m] = c; od[m] = n; gura([c + h(m), m]); } } }
  if (od[E] < 0 && E !== S) return null; const T = []; for (let n = E; n >= 0; n = od[n]) { T.push([(n % NX + .5) * KOR, ((n / NX | 0) + .5) * KOR + Y0, cijena[n]]); if (n === S) break; } T.reverse(); if (Math.hypot(T.at(-1)[0] - x1, T.at(-1)[1] - y1) < .12) T[T.length - 1] = [x1, y1, 0];
  const cist = (p, q) => { const d = Math.hypot(q[0] - p[0], q[1] - p[1]), N = Math.ceil(d / .06); for (let i = 1; i <= N; i++) { const t = i / N, u = (p[0] + (q[0] - p[0]) * t) / KOR | 0, v = (p[1] + (q[1] - p[1]) * t - Y0) / KOR | 0; if (!slob(u, v) || (cijena[v * NX + u] && !p[2] && !q[2])) return false; } return true; };
  const O = [T[0]]; let i = 0; while (i < T.length - 1) { let j = Math.min(T.length - 1, i + 160); while (j > i + 1 && !cist(T[i], T[j])) j--; O.push(T[j]); i = j; } return O.slice(1);
}
function guraj(x, y) { const r = .23; for (let it = 0; it < 3; it++) for (const c of tvrdi) { if (c.r) { const a = stisni(x, c.r[0], c.r[2]), b = stisni(y, c.r[1], c.r[3]), d = Math.hypot(x - a, y - b); if (d < r) { if (c.vrata) naVratima(c.vrata); if (d > 1e-4) { x = a + (x - a) / d * r; y = b + (y - b) / d * r; } else { const e = [x - c.r[0] + r, c.r[2] - x + r, y - c.r[1] + r, c.r[3] - y + r], m = e.indexOf(Math.min(...e)); if (m === 0) x = c.r[0] - r; else if (m === 1) x = c.r[2] + r; else if (m === 2) y = c.r[1] - r; else y = c.r[3] + r; } } } else { const d = Math.hypot(x - c.c[0], y - c.c[1]), q = c.c[2] + r; if (d < q && d > 1e-4) { x = c.c[0] + (x - c.c[0]) / d * q; y = c.c[1] + (y - c.c[1]) / d * q; } } } return [x, y]; }
let vrT = 0; function naVratima(v) { if (sad() < vrT) return; vrT = sad() + 3.5; const t = brava(v, ja.soba); poruka(t || 'Sljedeća soba se još učitava.', 3); brava.udar(v); izgradi(); }
function sobaNa(x, y) { for (const k in SOBE) for (const [a, b, c, d] of dijelovi(k)) if (x >= a && x < c && y >= b && y < d) return k; return ja.soba; }

/* ---------- natpis izloška ---------- */
let otvoren = null, vodT = 0; export const citanje = q => Math.max(2.5, (q.n + ' ' + q.o + ' ' + q.t).trim().split(/\s+/).length / 3); // 180 riječi u minuti
export function otvori(id) { const q = izlozak(id); if (!q) return; otvoren = id; st.procitano.add(id); const e = $('legenda'); ispisi(q); e.classList.remove('skriveno'); vodT = sad() + .5; if (glas.o && glas.o !== id) glas.v?.stani(); zvuk.pripremi('i/' + id); if (st.vodic) zvuk.pripremi('n/' + id); gumbPrice(); $('bt-legenda').hidden = true; napredak(); }
/** Otvoreni natpis: hrvatski i pokraj njega engleski */
function ispisi(q) { const e = $('legenda'), [n, t, o, i] = EN[q.id] || ['', '', '', '']; for (const [d, N, T, O, Z] of [[e.querySelector('.hr'), q.n, q.t, q.o, IZVORI[q.id] && 'Izvor: ' + IZVORI[q.id]], [e.querySelector('.en'), n, t, o, IZVORI_EN[q.id] && 'Source: ' + IZVORI_EN[q.id]]]) { d.querySelector('h2').textContent = N; const l = d.querySelector('.t'); l.textContent = T; l.hidden = !T; d.querySelector('.o').textContent = O; const z = d.querySelector('.z'); z.textContent = Z || ''; z.hidden = !Z; } const P = PRIJEVOD[q.id], u = e.querySelector('ul'); u.textContent = ''; u.hidden = !P; for (const r of P || []) { const l = document.createElement('li'); l.textContent = r; u.append(l); } const [h, g] = $('izgovor').children; h.textContent = '„' + q.i + '”'; g.textContent = '“' + i + '”'; e.scrollTop = 0; }
export const zatvori = () => { otvoren = null; $('legenda').classList.add('skriveno'); };
let izg = null; $('izgovor').onclick = () => { if (!otvoren) return; izg?.stani(); glas.v?.stani(); izg = zvuk.sviraj('i/' + otvoren, { kanal: 'vodic' }); };
$('bt-prica').onclick = () => { if (!otvoren) return; if (!st.vodic) return audiovodic(true); if (glas.v && glas.o === otvoren) return glas.v.stani(); glas.h?.stani(); objasni(otvoren); };
const napredak = () => { $('broj').textContent = `${st.procitano.size} / ${IZLOSCI.length}`; };

/* ---------- postav koji se mijenja ---------- */
export async function sezona(n) { if (n === st.sezona) return; if (!sobe['R' + n]?.spremna) { poruka('Učitavam drugu izložbu…'); await ucitaj('R' + n); } $('tama').classList.add('da'); zvuk.e('prekidac'); await cekaj(.3); st.sezona = n; st.sezone.add(n); zatvori(); glas.h?.stani(); izgradi();[ja.x, ja.y] = guraj(ja.x, ja.y); vidljivo(ja.soba, n); svjetlina(kljuc(ja.soba, n), true); zvuk.ambijent(kljuc(ja.soba, n)); $('tama').classList.remove('da'); poruka(SEZONE[n]); }
export const cekaj = s => new Promise(r => setTimeout(r, s * 1000));

/* ---------- hod do mjesta ---------- */
export function idi(x, y, gledaj, gotovo) { if (st.sjedi) ustani(); const p = put(ja.x, ja.y, x, y); if (!p) { gotovo?.(false); return false; } ja.cilj = { gledaj, gotovo }; ja.put = p; if (MIRNO) { const e = p.at(-1); tama(() => { ja.x = e[0]; ja.y = e[1]; ja.put = null; if (gledaj) [ja.yaw, ja.pitch] = smjer(gledaj); const g = ja.cilj?.gotovo; ja.cilj = null; g?.(true); }); } return true; }
export function tama(f) { $('tama').classList.add('da'); setTimeout(() => { f(); $('tama').classList.remove('da'); }, 240); }
export function skoci(k, id) { const q = id ? izlozak(id) : IZLOSCI.find(l => l.s === k && (!l.z || l.z === st.sezona)); const radi = () => tama(() => { if (st.sjedi) ustani(); ja.put = ja.cilj = null; if (k !== 'P' && !st.karta && !st.bezKarte) st.bezKarte = true; izgradi(); const m = najblize(q.p[0], q.p[1]); ja.x = (m[0] + .5) * KOR; ja.y = (m[1] + .5) * KOR + Y0; [ja.yaw, ja.pitch] = smjer(q.g); korak = RUTA.indexOf(q.id) - 1; zatvori(); }); const kl = kljuc(k, st.sezona); if (sobe[kl]?.spremna) radi(); else { poruka('Učitavam: ' + SOBE[k].ime, 20); ucitaj(kl).then(() => { $('poruka').classList.add('skriveno'); radi(); }); } }
export function sjedni(x, y, z, yaw, naslov) { ja.put = ja.cilj = null; st.sjedi = { od: [ja.x, ja.y], t: sad(), naslov }; ja.x = x; ja.y = y; ja.yaw = yaw; ja.pitch = 0; ja.visina = z; }
export function ustani() { if (!st.sjedi) return; const s = st.sjedi;[ja.x, ja.y] = s.od; ja.visina = 1.62; st.sjedi = null; s.ustao?.(Math.round(sad() - s.t)); }

/* ---------- Dalje i vođenje ---------- */
let korak = -1, vodi = null;
function iduci() { return korak = (korak + 1) % RUTA.length; }
async function doIzloska(id) { const q = izlozak(id); if (ja.soba === 'U' && !vrataT.cilj && RED.indexOf(q.s) > 1) { await new Promise(r => idi(8.2, 19.95, [8.77, 19.9, 1.2], r)); await otvoriVrata(); } if ((ja.soba === 'L' || ja.soba === 'O') && !vrataC.cilj && /[CWP]/.test(q.s)) { await new Promise(r => idi(15.85, 1.5, [15, 1.5, 1.4], r)); otvoriC(); await cekaj(1); } if (ja.soba === 'T' && q.s !== 'T') { if (vodi) while (vodi && voznja()) await cekaj(.3); else kocnica(); } if (q.z && q.z !== st.sezona) { if (ja.soba === 'R' || ja.soba === 'S' || ja.soba === 'H') { if (ja.soba !== 'R') await new Promise(r => idi(25.6, -1.4, null, r)); await sezona(q.z); } else st.sezona = q.z; } const kl = kljuc(q.s, st.sezona); if (!sobe[kl]?.spremna) { poruka('Učitavam: ' + SOBE[q.s].ime, 30); await ucitaj(kl); izgradi(); $('poruka').classList.add('skriveno'); } return new Promise(r => { if (!idi(q.p[0], q.p[1], q.g, r)) r(false); }); }
async function dalje() { zatvori(); const id = RUTA[iduci()], stigao = await doIzloska(id); if (stigao === false) { skoci(izlozak(id).s, id); await cekaj(.4); korak = RUTA.indexOf(id); } otvori(id); }
/** Automatska šetnja: sama hoda, čeka da se pročita i presluša, pa ide dalje. Ručni hod je zaustavlja. */
export async function vodenje(ukljuci = !vodi) {
  if (!ukljuci) { vodi = null; $('bt-vodi').hidden = true; return; }
  const ja_ = vodi = {}, radi = () => vodi === ja_, tiho = async (max = 60) => { const k = sad() + max; while (radi() && (glas.h || glas.v || st.koncert) && sad() < k) await cekaj(.2); }; $('bt-vodi').hidden = false;
  if (korak < 0) korak = -1; while (radi()) {
    if (korak >= RUTA.length - 1) break; const id = RUTA[korak + 1], q = izlozak(id), novaSoba = q.s !== ja.soba; TEST.zapis?.({ t: sad() - st.pocetak, id, faza: 'kreće' });
    const stigao = await doIzloska(id); if (!radi()) return; korak++; if (stigao === false) { skoci(q.s, id); await cekaj(.5); } if (novaSoba) await cekaj(1); await tiho(70); if (!radi()) return; otvori(id); const t0 = sad(), tr = citanje(q); TEST.zapis?.({ t: t0 - st.pocetak, id, faza: 'čita', tr });
    if (st.vodic) { await cekaj(.8); if (!radi()) return; objasni(id); await tiho(60); if (!radi()) return; await cekaj(.4); } while (radi() && sad() - t0 < tr) await cekaj(.1); if (radi() && SCENE[id]?.a && !st.scene.has(id) && !POSEBNE[id]) { scena(id); await tiho(90); } if (!radi()) return;
    const r = RADNJE.filter(a => a.uz === id && a.sama); for (const a of r) { if (!radi()) return; zatvori(); if (a.kad && !a.kad()) continue; TEST.zapis?.({ t: sad() - st.pocetak, id, faza: a.ime }); await a.sama(); await cekaj(.5); await tiho(160); }
    await cekaj(1.2); zatvori();
  }
  if (radi()) { vodenje(false); idi(6.9, 1.7, [4, 2, 1.5]); }
}

/* ---------- unos ---------- */
const tipke = new Set(), palica = { x: 0, y: 0 }; let vuce = null, usao = false; const zauzet = () => !!document.querySelector('.prozor:not([hidden])');
addEventListener('keydown', e => { if (e.key === 'Escape') { document.querySelectorAll('.prozor').forEach(p => p.hidden = true); zatvori(); return; } if (!usao || zauzet() || e.ctrlKey || e.metaKey || e.altKey || /^(INPUT|TEXTAREA)$/.test(e.target.tagName)) return; const k = e.code; if (/^(Arrow|Space)/.test(k) && e.target.tagName !== 'BUTTON') e.preventDefault(); tipke.add(k); if (e.repeat) return; const kl = { KeyE: 'bt-radnja', KeyF: 'bt-foto', KeyP: 'bt-preskoci' }[k]; if (kl && !$(kl).hidden) $(kl).click(); if (k === 'KeyL') st.sjedi?.ustani ? ustani() : otvoren ? zatvori() : $('bt-legenda').hidden || $('bt-legenda').click(); if (k === 'KeyN') $('bt-dalje').click(); if (k === 'KeyM') $('bt-tlocrt').click(); });
addEventListener('keyup', e => tipke.delete(e.code)); addEventListener('blur', () => tipke.clear());
const pl = $('platno');
pl.addEventListener('pointerdown', e => { if (!usao) return; pl.focus({ preventScroll: true }); try { pl.setPointerCapture(e.pointerId); } catch { /* */ } vuce = { id: e.pointerId, x: e.clientX, y: e.clientY, d: 0, t: performance.now() }; });
pl.addEventListener('pointermove', e => { if (!vuce || e.pointerId !== vuce.id) return; const a = e.clientX - vuce.x, b = e.clientY - vuce.y; vuce.d += Math.abs(a) + Math.abs(b); vuce.x = e.clientX; vuce.y = e.clientY; if (vuce.d > 6) { const k = (DODIR ? 2.9 : 2.3) / innerHeight; ja.yaw += a * k; ja.pitch = stisni(ja.pitch + b * k, -1.3, 1.2); ja.gleda = performance.now(); } });
const pusta = e => { if (!vuce || e.pointerId !== vuce.id) return; if (vuce.d <= 6 && performance.now() - vuce.t < 450 && e.type === 'pointerup') dodir(e.clientX, e.clientY); vuce = null; }; pl.addEventListener('pointerup', pusta); pl.addEventListener('pointercancel', pusta);
const zraka = new THREE.Raycaster();
function dodir(x, y) { zraka.setFromCamera(new THREE.Vector2(x / innerWidth * 2 - 1, 1 - y / innerHeight * 2), kam); const d = zraka.ray.direction, o = zraka.ray.origin, L = []; for (const a of RADNJE) { if (!a.klik || a.soba !== ja.soba || (a.kad && !a.kad())) continue; const c = V(a.klik[0], a.klik[1], a.klik[2]); if (zraka.ray.distanceToPoint(c) > a.klik[3] || c.distanceTo(o) > 7) continue; const P = a.poz || izlozak(a.uz).p; prekini(); if (st.sjedi || daljina([ja.x, ja.y], P) < (a.d || 1.5)) return a.cin(); return idi(...(a.stani || P), a.klik, () => a.cin()); } for (const k in sobe) if (sobe[k].grupa.visible) for (const s in sobe[k].slike) if (s.startsWith('n/')) L.push(sobe[k].slike[s]); const n = zraka.intersectObjects(L, false)[0]; if (n && n.distance < 9) { const id = n.object.name.slice(4), q = izlozak(id); if (q) { prekini(); return n.distance < 2.6 ? otvori(id) : idi(q.p[0], q.p[1], q.g, () => { otvori(id); korak = RUTA.indexOf(id); }); } }
  const pod = d.y < -.02 ? -o.y / d.y : 1e9; zraka.far = Math.min(14, pod); const G = Object.values(sobe).filter(S => S.grupa.visible).map(S => S.grupa), p = zraka.intersectObjects(G, true).find(q => q.point.y > .1 && !/staklo/.test(q.object.name)); zraka.far = Infinity; const t = p ? p.distance : pod; if (t > 14) return; const ho = Math.hypot(d.x, d.z) || 1, nat = p ? Math.min(.7, t * ho * .9) : 0, X = o.x + d.x * t - d.x / ho * nat, Y = -(o.z + d.z * t - d.z / ho * nat); prekini(); idi(X, Y, null); }
const prekini = () => { if (vodi) { vodenje(false); poruka('Šetnja je zaustavljena.'); } };
{ const p = $('palica'), i = p.firstElementChild; let id = null; const m = e => { const r = p.getBoundingClientRect(); let a = (e.clientX - r.left - r.width / 2) / 42, b = (e.clientY - r.top - r.height / 2) / 42; const l = Math.hypot(a, b); if (l > 1) { a /= l; b /= l; } palica.x = a; palica.y = b; i.style.transform = `translate(${a * 34}px,${b * 34}px)`; }, k = () => { id = null; palica.x = palica.y = 0; i.style.transform = ''; }; p.addEventListener('pointerdown', e => { id = e.pointerId; p.setPointerCapture(id); m(e); }); p.addEventListener('pointermove', e => { if (e.pointerId === id) m(e); }); p.addEventListener('pointerup', k); p.addEventListener('pointercancel', k); }
$('bt-dalje').onclick = () => { if (vodi) vodenje(false); dalje(); }; $('bt-vodi').onclick = prekini; $('bt-setnja').onclick = () => { $('tlocrt').hidden = true; vodenje(true); }; $('bt-vodic').onclick = () => audiovodic(); $('bt-zatvori').onclick = zatvori; $('bt-preskoci').onclick = () => glas.v?.stani();
function utisaj(v) { zvuk.utisaj(v); $('bt-zvuk').setAttribute('aria-pressed', !v); $('bt-zvuk').textContent = v ? 'Zvuk: ne' : 'Zvuk: da'; }
$('bt-zvuk').onclick = () => utisaj(!zvuk.nijemo);
document.querySelectorAll('.prozor').forEach(p => { p.querySelector('.x').onclick = () => p.hidden = true; p.addEventListener('pointerdown', e => { if (e.target === p) p.hidden = true; }); });

/* ---------- tlocrt ---------- */
{ const B = { P: '#a33a22', U: '#24365e', T: '#e9e6dc', K: '#6e1420', Z: '#b98a4a', B: '#1f4a37', S: '#8b9a86', R: '#171614', H: '#7c2f27', V: '#ffffff', G: '#1d3f33', O: '#101014', L: '#f0a35e', C: '#c8401c', W: '#eef0ea' }, tam = new Set(['T', 'V', 'S', 'Z', 'W', 'L']), s = $('tlocrt').querySelector('svg'), el = (t, a, p = s) => { const e = document.createElementNS('http://www.w3.org/2000/svg', t); for (const k in a) e.setAttribute(k, a[k]); p.append(e); return e; }, Y = y => 22 - y;
  [...RED].forEach((k, i) => { const [a, b, c, d] = SOBE[k].r, g = el('g', { tabindex: 0, role: 'button', 'aria-label': SOBE[k].ime }), f = tam.has(k) ? '#16161a' : '#fff', w = c - a, L = SOBE[k].ime.split(' '), q = []; for (const r of L) { if (q.length && (q.at(-1) + ' ' + r).length * .5 < w - .6) q[q.length - 1] += ' ' + r; else q.push(r); } const D = SOBE[k].dod, o = .06, obrub = D ? [[a + o, d - o], [c - o, d - o], [c - o, D[1] + o], [D[0] + o, D[1] + o], [D[0] + o, b + o], [a + o, b + o]] : [[a + o, d - o], [c - o, d - o], [c - o, b + o], [a + o, b + o]]; el('path', { d: 'M' + obrub.map(([x, y]) => x + ' ' + Y(y)).join('L') + 'Z', fill: B[k], stroke: '#16161a', 'stroke-width': .08 }, g); q.forEach((r, j) => el('text', { x: (a + c) / 2, y: Y((b + d) / 2) + (j - (q.length - 1) / 2) * 1.02 + .55, fill: f, 'font-size': .86, 'text-anchor': 'middle', 'font-family': 'Marcellus, serif' }, g).textContent = r); el('text', { x: a + .4, y: Y(d) + 1.05, fill: f, 'font-size': .8, 'font-weight': 700 }, g).textContent = i + 1; const r = () => { $('tlocrt').hidden = true; if (vodi) vodenje(false); skoci(k); }; g.onclick = r; g.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); r(); } }; });
  for (const [o, p, a, b, , iz, u] of VRATA) if (iz !== u) el('rect', o === 'y' ? { x: a, y: Y(p) - .15, width: b - a, height: .3, fill: '#ff3d14' } : { x: p - .15, y: Y(b), width: .3, height: b - a, fill: '#ff3d14' });
  const t = el('path', { d: 'M0-.7 .5.56 0 .27-.5.56Z', fill: '#ff3d14', stroke: '#fff', 'stroke-width': .12 }); $('bt-tlocrt').onclick = () => { t.setAttribute('transform', `translate(${ja.x} ${Y(ja.y)}) rotate(${-ja.yaw * 180 / Math.PI})`); $('tlocrt').hidden = false; $('tlocrt').querySelector('.x').focus(); }; }

/* ---------- svaki kadar ---------- */
const okreni = ([y, p], k) => { const d = kut(y - ja.yaw), t = 1 - Math.exp(-k); ja.yaw += d * t; ja.pitch += (p - ja.pitch) * t; return Math.abs(d) + Math.abs(p - ja.pitch); };
let hodano = 0, zadKorak = 0, kontakt = 0, gurT = 0;
function kretanje(dt) {
  const s = (tipke.has('ArrowRight') ? 1 : 0) - (tipke.has('ArrowLeft') ? 1 : 0); if (s) ja.yaw -= s * dt * 1.9;
  const f = (tipke.has('KeyW') || tipke.has('ArrowUp') ? 1 : 0) - (tipke.has('KeyS') || tipke.has('ArrowDown') ? 1 : 0) - palica.y, b = (tipke.has('KeyD') ? 1 : 0) - (tipke.has('KeyA') ? 1 : 0) + palica.x, l = Math.hypot(f, b);
  if (st.sjedi) { if (l > .3) ustani(); else return; } const x0 = ja.x, y0 = ja.y, koci = kontakt > 0 ? .42 : 1;
  if (l > .08) { if (vodi) prekini(); const g = ja.cilj?.gotovo; ja.put = ja.cilj = null; g?.(null); const v = (tipke.has('ShiftLeft') ? 3.4 : 2) * Math.min(1, l) / l * koci, c = Math.cos(ja.yaw), n = Math.sin(ja.yaw); [ja.x, ja.y] = guraj(ja.x + (-n * f + c * b) * v * dt, ja.y + (c * f + n * b) * v * dt); }
  else if (ja.put) { let d = (vodi ? 1.15 : 2.1) * koci * dt; while (d > 0 && ja.put.length) { const [a, q] = ja.put[0], r = Math.hypot(a - ja.x, q - ja.y); if (r <= d) { ja.x = a; ja.y = q; d -= r; ja.put.shift(); } else { ja.x += (a - ja.x) / r * d; ja.y += (q - ja.y) / r * d; d = 0; } }
    const smije = performance.now() - ja.gleda > 900, G = ja.cilj?.gledaj; if (ja.put.length) { const [a, q] = ja.put[0], dd = Math.hypot(a - ja.x, q - ja.y), zad = G && ja.put.length === 1 && dd < 1.2; if (smije && (dd > .25 || zad)) okreni(zad ? smjer(G) : [Math.atan2(ja.x - a, q - ja.y), 0], dt * (zad ? 2.6 : 3)); } else ja.put = null; }
  else if (ja.cilj) { const G = ja.cilj.gledaj; if (!G || performance.now() - ja.gleda < 900 || okreni(smjer(G), dt * 4) < .012) { const g = ja.cilj.gotovo; ja.cilj = null; g?.(true); } }
  const k = Math.hypot(ja.x - x0, ja.y - y0); hodano += k; if (hodano - zadKorak > .74) { zadKorak = hodano; zvuk.e('korak', { g: .34, brzina: .92 + Math.random() * .16 }); }
  // mekani ljudi: odmaknu se, zanjišu i vrate
  kontakt = 0; for (const m of mekani) { const dx = m.x + m.a - ja.x, dy = m.y + m.b - ja.y, d = Math.hypot(dx, dy), R0 = m.r + .24; const kv = m.visi ? 15 : 26, gu = Math.exp(-dt * (m.visi ? 1.5 : 5)); let fx = -m.a * kv, fy = -m.b * kv; if (d < R0) { kontakt = Math.max(kontakt, 1 - d / R0); const p = (R0 - d) * 210, u = d > .01 ? d : 1; fx += dx / u * p; fy += dy / u * p; if (k > .001 && !m.dodir) { m.dodir = sad(); st.guranja++; odGuranja(m); if (sad() > gurT && !glas.h && POPIS['g']) { gurT = sad() + 2.6; zvuk.sviraj('g', { redak: Math.random() * GURANJE.length | 0, poz: [m.x, m.y, 1.5], titl: titl('glas') }); } } } else if (m.dodir && sad() - m.dodir > 3) m.dodir = 0;
    if (Math.abs(m.a) + Math.abs(m.b) + Math.abs(m.va) + Math.abs(m.vb) < .0004 && d >= R0) continue; m.va = (m.va + fx * dt) * gu; m.vb = (m.vb + fy * dt) * gu; if (m.visi) { m.a = stisni(m.a + m.va * dt, -.15, .15); m.b = stisni(m.b + m.vb * dt, -.4, .4); if (Math.abs(m.b) === .4) m.vb *= -.3; if (Math.abs(m.a) === .15) m.va *= -.3; m.visi.value.set(m.a, -m.b); continue; } m.a = stisni(m.a + m.va * dt, -.42, .42); m.b = stisni(m.b + m.vb * dt, -.42, .42); m.o.position.x = m.px + m.a; m.o.position.z = m.pz - m.b; m.o.rotation.set(-m.b * .28, m.o.rotation.y, -m.a * .28, 'ZXY'); }
}


let prosla = null, ulazT = 0; function soba() {
  const s = sobaNa(ja.x, ja.y); if (s === prosla) return; const od = prosla; prosla = ja.soba = s; $('soba').textContent = SOBE[s].ime; vidljivo(s, st.sezona); svjetlina(kljuc(s, st.sezona)); zvuk.ambijent(kljuc(s, st.sezona)); if (od) { naIzlaz(od, s); glas.h?.stani(.5); if (otvoren && izlozak(otvoren).s !== s) zatvori(); } naUlaz(s, od); izgradi();
  if (!st.sobe.has(s) || (s === 'P' && !od)) { st.sobe.add(s); ulazT = sad() + .9; } ucitavaj(); }
function glasovi() { if (ulazT && sad() > ulazT) { ulazT = 0; const k = ja.soba; if (st.vodic) vodic('v/' + k); }
  if (st.vodic && otvoren && !vodi && !glas.h && !glas.v && !st.koncert && sad() > vodT && !st.cula.has(otvoren)) objasni(otvoren);
  if (!glas.h && !glas.v && !vodi && !st.koncert) { let n = null, nd = 9; for (const q of IZLOSCI) { if (q.s !== ja.soba || (q.z && q.z !== st.sezona) || !SCENE[q.id]?.a || st.scene.has(q.id)) continue; const d = Math.min(daljina([ja.x, ja.y], q.p), daljina([ja.x, ja.y], q.g) * .8); if (d < 1.5 && d < nd) { nd = d; n = q; } } if (n) { (POSEBNE[n.id] || scena)(n.id); glas.sam = true; } }
  zvuk.stisaj(glas.h || glas.v || st.koncert ? .45 : 1); }
function gumb(e, ime, tipka, f) { if (e.dataset.r !== ime) { e.dataset.r = ime; e.textContent = ime; if (tipka) { const k = document.createElement('kbd'); k.textContent = tipka; e.append(k); } } e.onclick = () => { f(); uiT = 0; pl.focus({ preventScroll: true }); }; e.hidden = false; }
let uiT = 0; function gumbi() {
  if (ja.put && !st.sjedi) { $('bt-radnja').hidden = $('bt-legenda').hidden = true; return; } const J = [ja.x, ja.y];
  let r = null, rd = 9; for (const a of RADNJE) { if (a.samoKlik || a.soba !== ja.soba || (a.kad && !a.kad())) continue; const d = a.uvijek ? 0 : daljina(J, (typeof a.poz === 'function' ? a.poz() : a.poz) || izlozak(a.uz).p); const q = izlozak(a.uz), w = a.uvijek ? -9 : d + Math.abs(kut(smjer(a.gled || q.g)[0] - ja.yaw)) * .7 - (a.uz === otvoren ? 2 : 0); if (d < (a.d || 1.5) && w < rd) { r = a; rd = w; } } if (r) gumb($('bt-radnja'), typeof r.ime === 'function' ? r.ime() : r.ime, 'E', () => r.cin()); else $('bt-radnja').hidden = true;
  let l = null, ld = 1e9; for (const q of IZLOSCI) { if (q.s !== ja.soba || (q.z && q.z !== st.sezona) || q.id === otvoren) continue; for (const [t, m] of [[q.p, 1.25], [q.g, 2.1]]) { const d = daljina(J, t); if (d > m) continue; const w = d + Math.abs(kut(smjer(q.g)[0] - ja.yaw)) * 1.3; if (w < ld) { ld = w; l = q; } } } if (l) gumb($('bt-legenda'), 'Pročitaj: ' + l.n, 'L', () => { otvori(l.id); korak = RUTA.indexOf(l.id); }); else $('bt-legenda').hidden = true;
  if (st.sjedi?.ustani) gumb($('bt-legenda'), 'Ustani', 'L', ustani);
}
/* ---------- učitavanje u pozadini ---------- */
let puni = false; async function ucitavaj() { if (puni) return; puni = true; try { for (;;) { const i = RED.indexOf(ja.soba), L = []; for (let j = 0; j < RED.length; j++) { const k = RED[(i + j) % RED.length]; if (k === 'R') L.push(...(st.sezona === 1 ? ['R1', 'R2', 'R3'] : ['R' + st.sezona, 'R1', 'R2', 'R3'])); else if (k === 'C') L.push('C', 'X'); else L.push(k); if (j === 2 && !L.includes('O')) L.push('O', 'L'); if (STEDI && j === 3) { for (const q of susjedne(ja.soba)) if (q !== 'C') L.push(kljuc(q, st.sezona)); else if (ja.soba !== 'P' || st.sobe.has('C')) L.push('C', 'X'); break; } } const k = L.find(q => !sobe[q]); if (!k) break; try { await ucitaj(k); izgradi(); vidljivo(ja.soba, st.sezona); } catch (e) { console.warn('soba', k, e); delete sobe[k]; await cekaj(3); } const q = L[0]; zvuk.pripremi('s/' + RUTA[Math.max(0, korak + 1)], ...(st.vodic ? ['v/' + q] : [])); await cekaj(TEST.brzo ? 0 : .15); } } finally { puni = false; } }

let prije = performance.now(), spori = 0, br = 0, gotovo = false;
export function kadriraj(t) {
  if (!TEST.rucno) requestAnimationFrame(kadriraj); const stv = t - prije, dt = Math.min(TEST.dt || .06, stv / 1000); prije = t; const T = t / 1000;
  if (usao) { if (!zauzet()) { kretanje(dt); soba(); glasovi(); if ((uiT -= dt) <= 0) { uiT = .12; gumbi(); } } svaki(dt, T); zvuk.korak(); zvuk.slusaj(ja.x, ja.y, ja.yaw); } else { ja.yaw = -.35 + Math.sin(T / 5) * .04; ja.pitch = .05 + Math.sin(T / 7) * .01; svaki(dt, T); }
  ja.oko += (ja.visina - ja.oko) * Math.min(1, dt * 6); const hod = MIRNO ? 0 : Math.sin(hodano * 8.5) * .011; kam.position.copy(V(ja.x, ja.y, ja.oko + hod)); kam.rotation.set(ja.pitch, ja.yaw, ja.nagib || 0); ja3.x = ja.x; ja3.y = ja.y; ja3.yaw = ja.yaw; prilagodi(dt); if (!TEST.bezSlike) R.render(kadar, kam); br++;
  if (!TEST.stalno && usao && br > 60) { spori = Math.max(0, spori + (stv > 32 ? 1 : -1)); if (spori > 50) { smanji(); spori = 0; } }
}
Object.assign(window, { muzej: { st, ja, sobe, skoci, dalje, vodenje, sezona, otvori, zatvori, scena, put, idi, RADNJE, FOTO, slikaj, zvuk, glas, kam, kadar, R, RUTA, IZLOSCI, izgradi, kadriraj, zapisi, mekani, THREE, lik, kraj, doIzloska, audiovodic, get otvoren() { return otvoren; }, get mreza() { return { mreza, cijena, NX, NY, KOR, Y0 }; } } });

/* ---------- početak ---------- */
const traka = p => $('traka').firstElementChild.style.width = Math.round(p * 100) + '%';
await Promise.all([pripremi(), zvuk.ucitaj().catch(() => 0)]); traka(.08);
await ucitaj('P', p => traka(.08 + p * .5)); izgradi(); vidljivo('P', 1); svjetlina('P', true); R.compile(kadar, kam); traka(.66); requestAnimationFrame(kadriraj);
await ucitaj('U', p => traka(.66 + p * .34)); izgradi(); vidljivo('P', 1); traka(1); gotovo = true; $('traka').hidden = true; $('start').hidden = false;
$('upute').textContent = DODIR ? 'Povucite prstom za pogled. Hodajte palicom lijevo ili dodirnite pod. Sa slušalicama je bolje.' : 'Povucite mišem za pogled. Hodajte tipkama WASD ili strelicama, ili kliknite na pod. Sa slušalicama je bolje.';
function udi(saVodicem) { if (usao || !gotovo) return; usao = true; st.pocetak = sad(); $('ulaz').classList.add('ide'); setTimeout(() => $('ulaz').hidden = true, 650); for (const i of ['soba', 'alati', 'palica', 'dolje']) $(i).classList.remove('skriveno'); pl.focus({ preventScroll: true }); napredak(); if (saVodicem) { st.vodic = true; $('bt-vodic').setAttribute('aria-pressed', true); $('bt-vodic').textContent = 'Audiovodič: da'; } if (!TEST.bezZvuka) zvuk.pokreni().catch(() => 0); ucitavaj(); }
$('bt-foto').onclick = () => { slikaj(); pl.focus({ preventScroll: true }); }; $('bt-ulaz').onclick = () => udi(false); $('bt-ulaz2').onclick = () => udi(true); window.spremno = true;
void kadSpremna;
