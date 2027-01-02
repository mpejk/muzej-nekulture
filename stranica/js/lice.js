// Posjetitelj br. 1: nadzorne kamere, zbor izgovora i zrcalo s ekranom iza stakla.
// U pravom muzeju: prazna crna soba s teškom zavjesom na ulazu, poluprozirno ogledalo na dva krila u ravnini zida, s ekranom iza, zvučnici skriveni u zidovima i jedan reflektor na prigušivaču. Snimke se brišu na izlazu.
// Ovdje: snimke nastaju iz samog prizora, ostaju u memoriji stranice i nestaju kad se ona zatvori.
import { THREE, R, kadar, V, sobe, kljuc, lik, ja3, zrcalo, vidljivo, kadSpremna, SVJETLINA, predmet, stisni } from './svijet.js';
import { SOBE, RED } from './postav.js';
import { st, ja, scena, glas, sad, vrijeme } from './muzej.js';
import { vrataO, otvoriO } from './sutra.js';

// Kamere po prostorijama [x, y, z]; slika se s one koja posjetitelja vidi, a nije mu preblizu
const KAMERE = { P: [[.35, .4, 3.3], [7.6, 6.6, 3.3]], U: [[.4, 21.5, 3.6], [8.6, 7.5, 3.6], [.4, 7.5, 3.6], [8.6, 21.5, 3.6]], T: [[19.6, 21.6, 2.65], [9.4, 21.6, 2.65]], K: [[20.5, 21.5, 3.6], [30.5, 21.5, 3.6]], Z: [[35.6, 13.4, 3.2], [31.4, 21.6, 3.2], [35.6, 21.6, 3.2]], B: [[35.6, 12.6, 3.0], [28.4, 7.4, 3.0]], S: [[28.4, .4, 3.0], [35.6, .4, 3.0], [35.6, 6.6, 3.0]], R: [[19.4, 2.6, 3.3], [27.6, -3.6, 3.3]], H: [[27.6, 12.6, 3.2], [18.4, 7.4, 3.2], [27.6, 3.4, 3.2], [19.4, 3.4, 3.2]], V: [[19.6, 18.6, 3.3], [9.4, 13.4, 3.3], [9.4, 18.6, 3.3]], G: [[9.4, 12.6, 3.3], [17.6, 7.4, 3.3]], C: [[14.6, 6.6, 3.1], [8.4, -3.6, 3.3], [8.4, 6.6, 3.1]], W: [[18.6, -3.7, 2.6], [15.3, -3.7, 2.6]] };
// Što se vidi na snimci. Redoslijed je ujedno i prednost: prvih pet ide u zrcalo.
const DJELA = {
  mjesto: ['Sjedili ste. Gospođa sa štapom je stajala.', 'You sat. The lady with the stick stood.'],
  red: ['Prošli ste preko reda.', 'You jumped the queue.'],
  opusak: ['Bacili ste opušak na pod.', 'You dropped your cigarette butt.'],
  zid: ['Prisluškivali ste susjede.', 'You eavesdropped on the neighbours.'],
  dzep: ['Punili ste džepove.', 'You filled your pockets.'],
  posta: ['Čitali ste tuđu poštu.', 'You read other people’s post.'],
  kuverta: ['Uzeli ste kuvertu.', 'You took the envelope.'],
  gumb: ['Pisalo je „Ne dirati”. Dirali ste.', 'It said “Do not touch”. You touched.'],
  kocnica: ['Zaustavili ste tramvaj iz dosade.', 'You stopped the tram out of boredom.'],
  kanape: ['Pojeli ste zadnji kanape.', 'You ate the last canapé.'],
  rupa: ['Bušili ste nedjeljom u sedam.', 'You drilled at seven on a Sunday.'],
  rucnik: ['Zauzeli ste mjesto na plaži i otišli.', 'You claimed a spot on the beach and left.'],
  zeleno: ['Trubili ste čovjeku ispred sebe.', 'You honked at the driver in front.'],
  truba: ['Trubili ste praznom autu.', 'You honked at an empty car.'],
  guranje: ['Gurali ste se. Niste rekli „oprostite”.', 'You pushed. You didn’t say sorry.'],
  veza: ['Zvali ste preko veze.', 'You rang a friend of a friend.'],
  stanari: ['Potpisali ste se kao „Stanari”.', 'You signed as “The Residents”.'],
  postolje: ['Popeli ste se na postolje.', 'You climbed onto the plinth.'],
  kauc: ['Sjeli ste na tuđi kauč s ceste.', 'You sat on a couch from the street.'],
  popis: ['Niste bili na popisu. Ušli ste.', 'You weren’t on the list. You went in.'],
  kasni: ['Pustili ste zakašnjelog preko svih.', 'You let the latecomer climb over everyone.'],
  drek: ['Vidjeli ste drek i zaobišli ga.', 'You saw the dog mess and walked round it.'],
  foto: ['Slikali ste sami sebe.', 'You took a picture of yourself.'],
};
// Tko ništa nije napravio, taj je gledao: [soba, gdje, natpis]
const GLEDALI = [['T', 14.2, 20.4, 'Gospođa sa štapom je stajala. Vidjeli ste.', 'The lady with the stick stood. You saw.'], ['U', 6.9, 10.6, 'Auto je bio na zebri. Prošli ste.', 'The car was on the zebra crossing. You walked past.'], ['P', 5.0, 3.6, 'Netko je išao preko reda. Šutjeli ste.', 'Somebody jumped the queue. You said nothing.']];
const ZADNJA = ['G', 13.5, 12.0, 'Gledali ste osam portreta i prepoznali druge.', 'You looked at eight portraits and recognised other people.'];
const POZE = { mjesto: 'vi3', kauc: 'vi3', foto: 'vi2', popis: 'vi2', gumb: 'vi2', salter: 'vi2', postolje: 'vi2' };

const MJESTO = { drek: ['U', 5.0, 13.2, -.6] }; // zapisano tek na izlazu iz sobe
const dogadaji = new Map(); export const snimke = new Map();
function biljezi(id, tekst) { if (!DJELA[id] || !KAMERE[ja.soba] || dogadaji.has(id) || (id === 'drek' && /Pokupljen/.test(tekst))) return; const m = MJESTO[id] || [ja.soba, ja.x, ja.y, ja.yaw]; dogadaji.set(id, { id, k: kljuc(m[0], st.sezona), s: m[0], x: m[1], y: m[2], yaw: m[3], kad: vrijeme(), t: DJELA[id] }); }

function popis() {
  const L = Object.keys(DJELA).map(i => dogadaji.get(i)).filter(Boolean).slice(0, 5);
  for (const [s, x, y, a, b] of GLEDALI) if (L.length < 3 && st.sobe.has(s)) L.push({ id: 'g' + s, k: s, s, x, y, yaw: 2.4, kad: vrijeme(), t: [a, b] });
  const [s, x, y, a, b] = ZADNJA; L.sort((p, q) => p.kad < q.kad ? -1 : p.kad > q.kad ? 1 : 0); L.push({ id: 'zadnja', k: s, s, x, y, yaw: 0, kad: vrijeme(), t: [a, b] }); return L;
}

/* ---------- snimka s kamere: crta se u kut platna, neposredno prije redovitog kadra ---------- */
const zraka = new THREE.Raycaster(); zraka.camera = new THREE.PerspectiveCamera(); const W = 448, H = 280;
function snimi(q) {
  const S = sobe[q.k], O = sobe.O; if (!S?.spremna || !O?.spremna) return null; const l = lik[POZE[q.id] || 'vi'] || lik.vi; if (!l) return null;
  vidljivo(q.s, st.sezona); const cilj = V(q.x, q.y, 1.15); let naj = null, bod = 1e9;
  for (const k of KAMERE[q.s]) { const o = V(...k), d = o.distanceTo(cilj); let b = Math.abs(d - 4.2) + (d < 1.9 ? 9 : 0); for (const z of [1.1, 1.55]) { const c = V(q.x, q.y, z), D = c.distanceTo(o); zraka.set(o, c.clone().sub(o).normalize()); zraka.near = .25; zraka.far = D - .3; if (zraka.intersectObject(S.grupa, true).some(h => h.object.isMesh && h.object.visible && !/staklo|caša/.test(h.object.name))) b += 6; } if (b < bod) { bod = b; naj = k; } }
  const d = V(...naj).distanceTo(cilj), ka = new THREE.PerspectiveCamera(stisni(2 * Math.atan(1.75 / d) * 57.3, 26, 66), W / H, .1, 60); ka.position.copy(V(...naj)); ka.lookAt(V(q.x, q.y, 1.02)); ka.updateMatrixWorld();
  const u = S.uSoba.value, e = R.toneMappingExposure, dom = l.parent, sj = l.userData.sj, sj0 = sj?.value, pr = R.getPixelRatio(); S.uSoba.value = 1; if (sj) sj.value = (SVJETLINA.O || 1) / (SVJETLINA[q.k] || 1) * .8; R.toneMappingExposure = SVJETLINA[q.k] || 1;
  kadar.add(l); l.visible = true; l.position.copy(V(q.x, q.y, 0)); l.rotation.y = q.yaw + Math.PI * 2; l.updateMatrixWorld(true); const tuo = O.uSoba.value; O.uSoba.value = 1;
  R.setViewport(0, 0, W / pr, H / pr); R.render(kadar, ka); const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d', { willReadFrequently: true }), P = R.domElement; x.drawImage(P, 0, P.height - H, W, H, 0, 0, W, H);
  R.setViewport(0, 0, P.width / pr, P.height / pr); dom.add(l); l.visible = false; S.uSoba.value = u; O.uSoba.value = tuo; if (sj) sj.value = sj0; R.toneMappingExposure = e; vidljivo(ja.soba, st.sezona);
  // slika nadzorne kamere: sivo, zrnato, s linijama i oznakom
  const im = x.getImageData(0, 0, W, H), a = im.data; let s = 0; for (let i = 0; i < a.length; i += 4) s += a[i] * .3 + a[i + 1] * .59 + a[i + 2] * .11; const g = stisni(104 / Math.max(8, s / (W * H)), .6, 3.4);
  for (let i = 0; i < a.length; i += 4) { const y = (i >> 2) / W | 0, X = (i >> 2) % W, v = ((X / W - .5) ** 2 + (y / H - .5) ** 2) * .9; let m = (a[i] * .3 + a[i + 1] * .59 + a[i + 2] * .11) * g; m = 255 * (1 - Math.exp(-m / 150)) * 1.16; m = (m - 118) * 1.12 + 118 + (Math.random() - .5) * 22; m *= (y % 3 ? 1 : .86) * (1 - v); a[i] = m * .94; a[i + 1] = m * 1.0; a[i + 2] = m * .97; } x.putImageData(im, 0, 0);
  const pg = z => { const t = V(q.x, q.y, z).project(ka); return [(t.x * .5 + .5) * W, (.5 - t.y * .5) * H]; }, [cx, vrh] = pg(1.86), [, dno] = pg(-.04), sir = Math.max(40, (dno - vrh) * .3); x.strokeStyle = '#ff3d14'; x.lineWidth = 3; const r = 16;
  for (const [X, Y, p, o] of [[cx - sir, vrh, 1, 1], [cx + sir, vrh, -1, 1], [cx - sir, Math.min(dno, H - 6), 1, -1], [cx + sir, Math.min(dno, H - 6), -1, -1]]) { x.beginPath(); x.moveTo(X + p * r, Y); x.lineTo(X, Y); x.lineTo(X, Y + o * r); x.stroke(); }
  x.font = '600 17px ui-monospace, Menlo, Consolas, monospace'; x.fillStyle = '#000a'; x.fillRect(0, 0, W, 25); x.fillStyle = '#fff'; x.fillText(`KAM ${String(RED.indexOf(q.s) + 1).padStart(2, '0')}`, 10, 18); x.textAlign = 'right'; x.fillText(q.kad, W - 10, 18); q.c = c; snimke.set(q.id, q); return q;
}

/* ---------- zid koji je cijelo vrijeme bio ogledalo ---------- */
const PX = 600, KR = 34, PRVA = 5, OTKRIJ = KR + 2.4; let platno = null, T_ = null, staklo = null, mrak = null, L = [], tok = null, zadnji = '', otkriveno = false;
kadSpremna('O', S => {
  platno = document.createElement('canvas'); platno.width = 2.4 * PX; platno.height = 2.7 * PX; T_ = new THREE.CanvasTexture(platno); T_.colorSpace = THREE.SRGBColorSpace; T_.anisotropy = 8;
  staklo = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 2.7), new THREE.MeshBasicMaterial({ map: T_, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, color: new THREE.Color().setScalar(.4) }));
  // reflektor osvjetljava samo lice: sve izvan kruga ostaje crno kao zid
  mrak = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 2.7), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { c: { value: new THREE.Vector2() }, r: { value: 0 }, j: { value: 0 } }, vertexShader: 'varying vec2 p;void main(){vec4 w=modelMatrix*vec4(position,1.);p=w.xy;gl_Position=projectionMatrix*viewMatrix*w;}', fragmentShader: 'varying vec2 p;uniform vec2 c;uniform float r,j;void main(){vec2 d=(p-c)*vec2(1.12,p.y<c.y?.72:1.);gl_FragColor=vec4(0.,0.,0.,1.-j*(1.-smoothstep(r*.35,r,length(d))));}' }));
  mrak.onBeforeRender = (_, __, k) => mrak.material.uniforms.c.value.set((ja3.x + k.position.x) / 2, (1.6 + k.position.y) / 2);
  for (const [o, y, n] of [[mrak, 3.116, 5], [staklo, 3.12, 6]]) { o.position.copy(V(17, y, 1.41)); o.rotation.y = Math.PI; o.renderOrder = n; o.visible = false; S.grupa.add(o); }
});
const sred = (x, t, y, f, w = 1300) => { let a = f; do { x.font = x.font.replace(/[\d.]+px/, a + 'px'); a -= 2; } while (x.measureText(t).width > w && a > 20); x.fillText(t, 1.2 * PX, y); };
function crtaj(t) {
  const x = platno.getContext('2d'), kor = (KR - PRVA - 1) / L.length, i = Math.floor((t - PRVA) / kor), u = t - PRVA - i * kor, q = t < KR && t >= PRVA ? L[i] : null, a = q ? stisni(u / .5, 0, 1) * stisni((kor - u) / .45, 0, 1) : 0, B = stisni((t - OTKRIJ - 4.5) / 2, 0, 1), opis = t < KR ? i + ' ' + a.toFixed(2) + !!q?.c : 'k' + B.toFixed(2); if (opis === zadnji) return; zadnji = opis;
  x.clearRect(0, 0, platno.width, platno.height); staklo.visible = true; x.textAlign = 'center'; x.fillStyle = '#fff';
  if (q?.c && a) { x.globalAlpha = a; const w = innerWidth < innerHeight ? 900 : 1360, h = w / 1.6, y = 1010 - h; x.drawImage(q.c, 720 - w / 2, y, w, h); x.font = '700 72px "Hanken Grotesk"'; sred(x, q.t[0], 1100, 72, w); x.globalAlpha = a * .7; x.font = '500 46px "Hanken Grotesk"'; sred(x, q.t[1], 1168, 46, w); }
  else if (B) { const g = new Date().getFullYear(); if (innerWidth < innerHeight) x.translate(0, -70); x.globalAlpha = B; x.font = '400 92px Marcellus'; sred(x, 'Nekulturan čovjek', 1268, 92, 1060); x.font = '500 40px "Hanken Grotesk"'; sred(x, `Zagreb, ${g}. Koža, kosti i izgovor.`, 1330, 40, 1060); x.globalAlpha = B * .7; x.font = '500 32px "Hanken Grotesk"'; sred(x, `Uncultured human being. Zagreb, ${g}. Skin, bones and an excuse.`, 1380, 32, 1060); }
  x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; T_.needsUpdate = true;
}
const dalj = () => Math.hypot(ja.x - 17, ja.y - 5.75);
export const zborTece = () => !!tok && !tok.gotov;
export function pustiZbor() { const S = sobe.O; if (!S?.spremna || zborTece()) return; glas.v?.stani(); st.zbor = true; otkriveno = false; L = popis(); for (const q of L) q.c ||= snimke.get(q.id)?.c; zadnji = ''; const moj = tok = { gotov: false }, gotovo = () => { moj.gotov = true; }; moj.h = scena('ogledalo', { snimka: 'zbor', poz: undefined, kanal: 'glas', kraj: gotovo, prekid: gotovo }); }
let prvo = true, ceka = 0, svj = .5, ceka2 = 0;
/** svaki kadar, prije crtanja */
export function liceKadar(dt) {
  if (prvo) { prvo = false; st.naZapis = biljezi; }
  const S = sobe.O; if (!S?.spremna || !staklo) return;
  // snimke nastaju jedna po jedna dok se gledaju portreti (ili čim se uđe ovamo)
  if ((ja.soba === 'G' || ja.soba === 'O') && (ceka -= dt) < 0) { const q = popis().find(q => !snimke.has(q.id) && sobe[q.k]?.spremna); if (q) { try { snimi(q) || snimke.set(q.id, q); } catch (e) { console.warn('snimka', q.id, e); snimke.set(q.id, q); } ceka = ja.soba === 'O' ? .05 : 1.1; const i = L.find(z => z.id === q.id); if (i) { i.c = q.c; zadnji = ''; } } else ceka = 2; }
  if (ja.soba !== 'O') { ceka2 = 0; if (zborTece()) { tok.h.stani(.4); otkriveno = true; } staklo.visible = mrak.visible = zrcalo.visible = false; svj = S.uSoba.value = .5; for (const k in lik) if (lik[k].userData.sj) lik[k].userData.sj.value = 1; return; }
  if (!st.zbor && !glas.h && (dalj() < 1.5 || (!glas.v && dalj() < 3.2))) pustiZbor();
  let c = .5, p = otkriveno ? 1 : 0;
  if (zborTece()) { const t = Math.max(0, tok.h.sat()); crtaj(t); c = t < KR ? .5 - .44 * stisni(t / 5, 0, 1) : .05; if (t < KR) tok.h.glasnoca(stisni(1.35 - dalj() * .18, .45, 1.15), .25); p = stisni((t - OTKRIJ) / 6, 0, 1); if (t > KR + 8.6) otkriveno = true; }
  else if (otkriveno) { c = .42; if (tok) crtaj(1e3); }
  // tko je pročitao što je, vidi i ono iza sebe: odraz izblijedi, a ogledalo se otvori
  if (otkriveno && !vrataO.cilj && !document.querySelector('.prozor:not([hidden])') && (ceka2 += dt) > 9) otvoriO();
  if (vrataO.cilj) { p *= 1 - vrataO.blijedi; c = .5 - .25 * vrataO.blijedi; staklo.material.color.setScalar(.4 * (1 - vrataO.blijedi)); } else staklo.material.color.setScalar(.4);
  svj += (c - svj) * Math.min(1, dt * (zborTece() ? 3 : 1)); S.uSoba.value = svj; const g = p * p * (3 - 2 * p), U = mrak.material.uniforms; zrcalo.visible = mrak.visible = p > 0; if (vrataO.blijedi === 1) staklo.visible = false; U.j.value = stisni(p * 2.2, 0, 1); U.r.value = .2 + g * .95;
  for (const k in lik) if (lik[k].userData.sj) lik[k].userData.sj.value = 1.9 / Math.max(.04, svj);
}
/* ---------- kupole kamera u kutovima ---------- */
for (const k in KAMERE) for (const kl of k === 'R' ? ['R1', 'R2', 'R3'] : [k]) kadSpremna(kl, S => { for (const [x, y, z] of KAMERE[k]) { const r = SOBE[k].r, sx = x < (r[0] + r[2]) / 2 ? -1 : 1, sy = y < (r[1] + r[3]) / 2 ? -1 : 1; for (const [g, b, o, h] of [[new THREE.BoxGeometry(.13, .09, .13), '#e9e6de', .6, 0], [new THREE.SphereGeometry(.062, 20, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), '#0c0c0e', .05, -.045]]) { const m = predmet(S, g, b, { svj: .55, h: o }); m.position.copy(V(x + sx * .2, y + sy * .2, z + .1 + h)); m.updateMatrix(); } } });
