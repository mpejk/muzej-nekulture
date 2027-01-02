// Svijet: učitavanje ispečenih soba, materijali, odsjaji i ono što se vidi.
// Tlocrt je (x istok, y sjever, z gore); three.js koristi (x, z, -y).
import * as THREE from 'three';
import { Reflector } from 'three/addons/objects/Reflector.js';
import { SOBE, RED, VRATA, VANI } from './postav.js';

export const V = (x, y, z) => new THREE.Vector3(x, z, -y), $ = i => document.getElementById(i), stisni = (v, a, b) => Math.min(b, Math.max(a, v));
export const DODIR = matchMedia('(hover: none)').matches, MIRNO = matchMedia('(prefers-reduced-motion: reduce)').matches;
export const R = new THREE.WebGLRenderer({ canvas: $('platno'), antialias: true, powerPreference: 'high-performance' });
R.toneMapping = THREE.AgXToneMapping; R.toneMappingExposure = 1;
/* Mobilni preglednik zatvori stranicu kad joj slike zauzmu previše memorije. Zato se na mobitelu drže samo sobe koje se vide, a vrlo velike slike se smanje. */
export const STEDI = DODIR || /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Mac/.test(navigator.platform)); const NAJVECA = R.capabilities.maxTextureSize, NAJ_MOB = 1024; if (STEDI) R.capabilities.maxTextureSize = NAJ_MOB;
export const kadar = new THREE.Scene(); kadar.background = new THREE.Color('#050507');
export const kam = new THREE.PerspectiveCamera(62, 1, .05, 170); kam.rotation.order = 'YXZ';
const anis = Math.min(DODIR ? 4 : 8, R.capabilities.getMaxAnisotropy()), lin = h => new THREE.Color(h);
export const SVJETLINA = { P: 1.0, U: 2.05, T: 1.0, K: 1.75, Z: 1.15, B: 2.2, S: 1.25, R1: 2.0, R2: .95, R3: 1.15, H: 2.1, V: .98, G: 2.3, O: 2.3, L: .85, C: 1.35, W: 1.3, X: 1.35 };

let MAT = { m: {}, p: {} }; const tex = new Map(), uc = new THREE.TextureLoader(); export const cekanje = { ukupno: 0, gotovo: 0 };
/** svjetleći natpisi koji zadržavaju punu boju: mimo sažimanja tonova, koje neon ispere u pastel */
export const NEON = { minut: 1, minutsjaj: 1, izlozak1: 1, bolje: 1 };
const PROZIRNO = /^(kom\/|svi$|neon$|seljacina$|foto$|pukotine$|mrlje$|saht$|minut$|minutsjaj$|bolje$|izlozak1$|h\/naslov$|otisak$|magla$|papiri[ldp]$|zv\d)/;
function slika(url, { srgb = true, ponavljaj = false, mip = true } = {}) {
  const k = url + srgb + ponavljaj; let t = tex.get(k); if (t) return t; cekanje.ukupno++; t = uc.load(url, () => cekanje.gotovo++, undefined, () => cekanje.gotovo++);
  t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; if (ponavljaj) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = anis; if (!mip) { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; } tex.set(k, t); return t;
}
const BOX = THREE.ShaderChunk.envmap_physical_pars_fragment.replace('reflectVec = inverseTransformDirection( reflectVec, viewMatrix );', `reflectVec = inverseTransformDirection( reflectVec, viewMatrix );
{ vec3 q_ = reflectVec + vec3(1e-5), a_ = (uMax - vWP) / q_, b_ = (uMin - vWP) / q_, m_ = max(a_, b_); reflectVec = normalize(vWP + reflectVec * max(.01, min(min(m_.x, m_.y), m_.z)) - uPoz); }`);
if (BOX === THREE.ShaderChunk.envmap_physical_pars_fragment) console.warn('odsjaji: bez ispravka kutije');

/** Zakrpa: ispečeno svjetlo (mapa ili vrhovi) umjesto svjetala, odsjaj iz panorame sobe */
function zakrpa(m, S, nacin, sj, kip = false) {
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, { uSj: sj, uSoba: S.uSoba, uMin: S.uMin, uMax: S.uMax, uPoz: S.uPoz, uRas: { value: nacin === 'lm' ? S.H.raspon : S.H.rasponV }, uLM: S.uLM });
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
varying vec3 vWP;${nacin === 'lm' ? 'attribute vec2 luv; varying vec2 vLu;' : 'attribute vec3 svj; varying vec3 vSv;'}`).replace('#include <project_vertex>', `#include <project_vertex>
vWP = (modelMatrix * vec4(transformed, 1.)).xyz; ${nacin === 'lm' ? 'vLu = luv;' : 'vSv = svj;'}`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vWP; uniform vec3 uMin, uMax, uPoz; uniform float uSj, uSoba, uRas; uniform sampler2D uLM;${nacin === 'lm' ? 'varying vec2 vLu;' : 'varying vec3 vSv;'}`).replace('#include <envmap_physical_pars_fragment>', BOX)
      .replace('#include <lights_fragment_maps>', `
vec3 pec_ = pow(max(${nacin === 'lm' ? 'texture2D(uLM, vLu).rgb' : 'vSv'}, 0.), vec3(2.2)) * uRas * uSj * uSoba;
#ifdef USE_NORMALMAP_TANGENTSPACE
{ vec3 gore_ = normalize((viewMatrix * vec4(vec3(uPoz.x, uMax.y, uPoz.z) - vWP, 0.)).xyz); pec_ *= max(.3, 1. + 1.25 * (dot(normal, gore_) - dot(nonPerturbedNormal, gore_))); }
#endif
${kip ? `{ vec3 wn_ = inverseTransformDirection(normal, viewMatrix); float k_ = dot(wn_, normalize(vec3(.55, .62, .5))); pec_ *= mix(.5, 1.14, smoothstep(-.75, .8, k_)) * mix(.8, 1., smoothstep(-.9, .3, wn_.y)); }` : ''}
irradiance += pec_ * PI;
#if defined(USE_ENVMAP) && defined(RE_IndirectSpecular)
float zas_ = mix(clamp(dot(pec_, vec3(.45)) / (uRas * .16 * uSoba + .02), .12, 1.), .92, max(step(.5, metalnessFactor), step(dot(pec_, vec3(1.)), 1e-4)));
radiance += getIBLRadiance(geometryViewDir, geometryNormal, material.roughness) * uSoba * zas_;
#endif`);
  };
  m.customProgramCacheKey = () => 'muzej-' + nacin + (m.normalMap ? 'n' : '') + (kip ? 'k' : ''); return m;
}
const jedan = { value: 1 }, POJACAJ = {};
function materijal(nm, S, nacin, sj = jedan) {
  const k = nm + '|' + nacin; if (sj === jedan && S.mat.has(k)) return S.mat.get(k); let m; const v = nm[0], ime = nm.slice(2);
  if (v === 'e') { const [, b, j] = nm.split(':'); m = new THREE.MeshBasicMaterial({ color: lin(b).multiplyScalar(+j) }); }
  else if (v === 's') { const pro = PROZIRNO.test(ime), sv = /^(neon|seljacina|minut|minutsjaj|tram|sat612|more|izlozak1|bolje)$/.test(ime), t = /^(racun|kat)$/.test(ime) ? null : slika('s/' + ime + '.webp'); if (sv) { m = new THREE.MeshBasicMaterial({ map: t, transparent: pro, depthWrite: !pro, color: lin('#fff').multiplyScalar(NEON[ime] || (pro ? 2.6 : 1.5)) }); if (pro) { m.polygonOffset = true; m.polygonOffsetFactor = -2; } if (NEON[ime]) m.toneMapped = false; } else m = zakrpa(new THREE.MeshStandardMaterial({ map: t, roughness: ime.startsWith('port/') ? .42 : ime.startsWith('kom/') ? .9 : .7, transparent: pro, depthWrite: !pro, polygonOffset: pro, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }), S, nacin, sj); }
  else if (ime === 'casastaklo' || ime === 'casarub') m = zakrpa(new THREE.MeshStandardMaterial({ color: ime === 'casarub' ? '#f4fbfa' : '#c9dedb', roughness: .05, metalness: 0, envMapIntensity: 1.6, transparent: true, opacity: ime === 'casarub' ? .72 : .3, depthWrite: ime === 'casarub', side: THREE.DoubleSide }), S, nacin, sj);
  else if (/^staklo$|^caša$/.test(ime) || /_glass$/.test(ime)) m = zakrpa(new THREE.MeshStandardMaterial({ color: '#cfe0e0', roughness: .04, metalness: 0, transparent: true, opacity: .13, depthWrite: false, side: THREE.DoubleSide }), S, nacin, sj);
  else if (v === 'm') { const d = MAT.m[ime] || { b: '#999999', h: .8 }; m = new THREE.MeshStandardMaterial({ color: d.b, roughness: d.h, metalness: d.m || 0 }); if (d.t) { m.map = slika(`t/${d.t}_b.webp`, { ponavljaj: true }); m.color.set(1, 1, 1).copy(lin(d.b)); m.color.r /= d.sr[0]; m.color.g /= d.sr[1]; m.color.b /= d.sr[2]; m.normalMap = slika(`t/${d.t}_n.webp`, { srgb: false, ponavljaj: true }); m.normalScale.set(d.n || .8, d.n || .8); } if (/^lisce/.test(ime)) m.side = THREE.DoubleSide; zakrpa(m, S, nacin, sj, ime === 'gips'); }
  else { const d = MAT.p[ime] || {}; m = new THREE.MeshStandardMaterial({ color: d.b || '#ffffff', roughness: d.h ?? .8, metalness: d.m ?? 0, side: d.list ? THREE.DoubleSide : THREE.FrontSide }); if (POJACAJ[ime]) m.color.multiplyScalar(POJACAJ[ime]); if (d.list) m.alphaTest = .45; if (d.tb) m.map = slika(`t/${d.tb}.webp`, { ponavljaj: true }); if (d.tn) m.normalMap = slika(`t/${d.tn}.webp`, { srgb: false, ponavljaj: true }); if (d.tr) { m.roughnessMap = m.metalnessMap = slika(`t/${d.tr}.webp`, { srgb: false, ponavljaj: true }); m.roughness = 1; m.metalness = d.met ? 1 : 0; } zakrpa(m, S, nacin, sj); }
  m.name = nm; if (S.env && m.isMeshStandardMaterial) m.envMap = S.env; if (sj === jedan) S.mat.set(k, m); else S.svoji.push(m); return m;
}

/* ---------- sobe ---------- */
export const sobe = {}; export const kljuc = (k, z) => k === 'R' ? 'R' + z : k;
async function raspakiraj(url, napredak) {
  const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status); const uk = +r.headers.get('content-length') || 1.5e6, c = r.body.getReader(), d = []; let n = 0;
  for (;;) { const { done, value } = await c.read(); if (done) break; d.push(value); n += value.length; napredak?.(Math.min(1, n / uk)); }
  return new Response(new Blob(d).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
}
const pm = new THREE.PMREMGenerator(R);
function panorama([p, w, h], bin) { const a = new Uint8Array(bin, p, w * h * 4), o = new Uint16Array(w * h * 4), H = THREE.DataUtils.toHalfFloat; for (let i = 0; i < w * h; i++) { const e = 2 ** (a[i * 4 + 3] - 128) / 255; for (let c = 0; c < 3; c++) o[i * 4 + c] = H(Math.min(60, a[i * 4 + c] * e)); o[i * 4 + 3] = H(1); } const t = new THREE.DataTexture(o, w, h, THREE.RGBAFormat, THREE.HalfFloatType); t.mapping = THREE.EquirectangularReflectionMapping; t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; const e = pm.fromEquirectangular(t).texture; t.dispose(); return e; }
const POSEBAN = /^(p\d\d|dirigent|kasni|snima|li\d|mob\d\d|vi\d?)$/; // čvorovi s vlastitom svjetlinom
export function ucitaj(k, napredak) {
  if (sobe[k]) return sobe[k].obecanje; const S = sobe[k] = { k, spremna: false, mat: new Map(), svoji: [], cvor: {}, grupa: new THREE.Group(), slike: {} }; S.grupa.visible = false;
  return S.obecanje = (async () => {
    const buf = await raspakiraj(`d/${k}.bin.gz`, napredak), n = new DataView(buf).getUint32(0, true), H = S.H = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), bin = buf.slice(4 + n), q0 = SOBE[k[0]] || VANI[k[0]], dd = q0.dod || q0.r, r = [Math.min(q0.r[0], dd[0]), Math.min(q0.r[1], dd[1]), Math.max(q0.r[2], dd[2]), Math.max(q0.r[3], dd[3])];
    Object.assign(S, { uMin: { value: new THREE.Vector3(r[0] + .1, 0, -r[3] + .1) }, uMax: { value: new THREE.Vector3(r[2] - .1, q0.h, -r[1] - .1) }, uPoz: { value: V(...H.proba) }, uSoba: { value: 1 }, uLM: { value: null } });
    const t = S.uLM.value = await uc.loadAsync(`d/${k}_lm.webp`); t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; S.env = panorama(H.env, bin); S.sudari = H.sudari;
    for (const d of H.dijelovi) { if (d.m === 's:foto') continue;
      const g = new THREE.BufferGeometry(), q = new Uint16Array(bin, d.p[0], d.n * 4), p = new Float32Array(d.n * 3); for (let i = 0; i < d.n; i++) for (let c = 0; c < 3; c++) p[i * 3 + c] = d.p[1][c] + q[i * 4 + c] / 65535 * d.p[2][c];
      g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(new Int8Array(bin, d.no, d.n * 4), 4), 3, 0, true));
      const uq = new Uint16Array(bin, d.u[0], d.n * 2), u = new Float32Array(d.n * 2); for (let i = 0; i < d.n; i++) for (let c = 0; c < 2; c++) u[i * 2 + c] = d.u[1][c] + uq[i * 2 + c] / 65535 * d.u[2][c]; g.setAttribute('uv', new THREE.BufferAttribute(u, 2));
      const nacin = d.l !== undefined ? 'lm' : 'vx'; if (nacin === 'lm') g.setAttribute('luv', new THREE.BufferAttribute(new Uint16Array(bin, d.l, d.n * 2), 2, true)); else if (d.c !== undefined) g.setAttribute('svj', new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(bjelje(new Uint8Array(bin, d.c, d.n * 4), d.m), 4), 3, 0, true));
      g.setIndex(new THREE.BufferAttribute(d.i[2] === 16 ? new Uint16Array(bin, d.i[0], d.i[1]) : new Uint32Array(bin, d.i[0], d.i[1]), 1)); g.computeBoundingSphere(); g.computeBoundingBox();
      let dom = S.grupa, sj = jedan; if (d.cvor) { dom = S.cvor[d.cvor]; if (!dom) { dom = S.cvor[d.cvor] = new THREE.Group(); dom.position.set(...d.piv); dom.name = d.cvor; dom.userData.sj = POSEBAN.test(d.cvor) ? { value: 1 } : jedan; S.grupa.add(dom); } sj = dom.userData.sj; }
      const m = new THREE.Mesh(g, materijal(d.m, S, nacin, sj)); m.name = d.m; m.userData.cvor = d.cvor; m.matrixAutoUpdate = !!d.cvor; if (!d.cvor) m.updateMatrix(); if (d.m[0] === 's') S.slike[d.m.slice(2)] = m; if (m.material.transparent) m.renderOrder = d.m.includes('staklo') ? 5 : 2; dom.add(m); await 0;
    }
    kadar.add(S.grupa); if (k === 'O') ogledalo(S); if (!STEDI) R.initTexture?.(t); S.spremna = true; S.priSpremi?.forEach(f => f(S)); zaSobu[k]?.forEach(f => f(S)); return S;
  })();
}
/** tanjuri leže na stolnjaku: vrhovi koji ga dodiruju ispekli su se crni */
const bjelje = (a, m) => { if (m === 'm:porculan') for (let c = 0; c < 3; c++) { let M = 0; for (let i = c; i < a.length; i += 4) M = Math.max(M, a[i]); M *= .74; for (let i = c; i < a.length; i += 4) if (a[i] < M) a[i] = M + (a[i] - M) * .12; } return a; };
const zaSobu = {}; export const kadSpremna = (k, f) => sobe[k]?.spremna ? f(sobe[k]) : (zaSobu[k] ||= []).push(f);
export const pripremi = async () => { MAT = await (await fetch('d/mat.json')).json(); };

/* ---------- predmeti dodani tijekom posjeta ---------- */
export function predmet(S, geo, boja, { svj = .5, h = .7, m = 0, map, pro } = {}) { const n = geo.attributes.position.count, c = new Uint8Array(n * 3).fill(Math.round(stisni((svj / S.H.rasponV) ** (1 / 2.2), 0, 1) * 255)); geo.setAttribute('svj', new THREE.BufferAttribute(c, 3, true)); const mt = zakrpa(new THREE.MeshStandardMaterial({ color: boja, roughness: h, metalness: m, map: map || null, transparent: !!pro, side: THREE.DoubleSide }), S, 'vx', jedan); mt.envMap = S.env; const o = new THREE.Mesh(geo, mt); S.grupa.add(o); return o; }
/** Ploča s vlastitim crtežom preko zaslona ili natpisa koji se mijenja */
export function ekran(S, cvor, w, h, crtaj, { jak = 1.5, sjaji = true } = {}) { const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = anis; const o = S.cvor[cvor], me = o.children.find(c => /^[se]:/.test(c.name)) || o.children[0]; if (me.geometry.attributes.uv) { const b = me.geometry.boundingBox, s = b.getSize(new THREE.Vector3()), p = me.geometry.attributes.position, n = me.geometry.attributes.normal, u = new Float32Array(p.count * 2); const naX = s.x > s.z, lezi = s.y < .004; for (let i = 0; i < p.count; i++) { if (lezi) { u[i * 2] = 1 - (p.getX(i) - b.min.x) / s.x; u[i * 2 + 1] = 1 - (p.getZ(i) - b.min.z) / s.z; continue; } let a = naX ? (p.getX(i) - b.min.x) / s.x : (p.getZ(i) - b.min.z) / s.z; if (naX ? n.getZ(i) < 0 : n.getX(i) > 0) a = 1 - a; u[i * 2] = a; u[i * 2 + 1] = (p.getY(i) - b.min.y) / s.y; } me.geometry.setAttribute('uv', new THREE.BufferAttribute(u, 2)); } if (sjaji) me.material = new THREE.MeshBasicMaterial({ map: t, color: lin('#fff').multiplyScalar(jak) }); else { me.material = me.material.clone(); zakrpa(me.material, S, 'vx', jedan); me.material.map = t; me.material.envMap = S.env; } const f = (...a) => { const x = c.getContext('2d'); x.save(); x.clearRect(0, 0, w, h); crtaj(x, w, h, ...a); x.restore(); t.needsUpdate = true; }; f.platno = c; return f; }

/* ---------- ogledalo ---------- */
export const lik = {}; export let zrcalo = null; export const ja3 = { x: 17, y: 3, yaw: 0, poza: 'vi' };
function ogledalo(S) {
  for (const k of ['vi', 'vi2', 'vi3', 'vi4']) { const o = S.cvor[k]; if (o) { o.visible = false; lik[k] = o; } } if (S.cvor.ogledalo) S.cvor.ogledalo.visible = false;
  const k = DODIR ? 380 : 560; zrcalo = new Reflector(new THREE.PlaneGeometry(1.9, 2.2), { textureWidth: k * 1.9, textureHeight: k * 2.2, color: 0xd2d2d2, multisample: DODIR ? 0 : 4 }); zrcalo.position.copy(V(16.4, 3.118, 1.52)); zrcalo.rotation.y = Math.PI; zrcalo.visible = false;
  const izv = zrcalo.onBeforeRender; zrcalo.onBeforeRender = function (...a) { const l = lik[ja3.poza] || lik.vi; if (l) { l.visible = true; l.position.copy(V(ja3.x, ja3.y, 0)); l.rotation.y = ja3.yaw + Math.PI; l.updateMatrixWorld(true); } const t = R.toneMapping; izv.apply(this, a); R.toneMapping = t; if (l) l.visible = false; }; S.grupa.add(zrcalo);
}

/* ---------- što se vidi ---------- */
const SUS = {}; VRATA.forEach(([, , , , , a, b]) => { (SUS[a] ||= []).push(b); (SUS[b] ||= []).push(a); }); export const susjedne = k => SUS[k];
// kafić i ulica pred njim crtaju se iz predvorja tek kad posjetitelj izađe; prije toga su ondje zatvorena vrata
let bioC = false;
export function vidljivo(k, z) { const s = new Set([k, ...SUS[k]].map(q => kljuc(q, z))); bioC ||= k === 'C'; if (k === 'P' && !bioC) s.delete('C'); if (s.has('C')) s.add('X'); let ista = false; for (const q in sobe) if (sobe[q].spremna) { const g = sobe[q].grupa; if (g.visible && s.has(q)) ista = true; g.visible = s.has(q); } if (STEDI) stedi(ista); }
/* ---------- štednja memorije na mobitelu ----------
   Soba koja se više ne vidi otpušta slike i mreže iz grafičke memorije. Podaci ostaju spremni, pa se sama vrati kad se opet crta. */
function slikeSobe(S, f) { f(S.uLM.value); S.grupa.traverse(o => { for (const m of o.material ? [].concat(o.material) : []) { for (const k in m) if (m[k]?.isTexture) f(m[k]); for (const k in m.uniforms || {}) if (m.uniforms[k].value?.isTexture) f(m.uniforms[k].value); } }); }
function otpustiSobe() { const treba = new Set(), L = Object.values(sobe).filter(S => S.spremna); for (const S of L) if (S.grupa.visible) slikeSobe(S, t => treba.add(t)); for (const S of L) if (!S.grupa.visible) { slikeSobe(S, t => { if (!treba.has(t) && !t.isRenderTargetTexture) t.dispose(); }); S.grupa.traverse(o => { o.geometry?.dispose(); if (o.isInstancedMesh) o.dispose(); }); } }
let tOtp = 0; function stedi(ista) {
  if (!ista) otpustiSobe(); else tOtp ||= setTimeout(() => { tOtp = 0; otpustiSobe(); }, 4000);
  // ispečeno svjetlo se ne smanjuje
  R.capabilities.maxTextureSize = NAJVECA; for (const q in sobe) if (sobe[q].spremna && sobe[q].grupa.visible) R.initTexture(sobe[q].uLM.value); R.capabilities.maxTextureSize = NAJ_MOB;
}
let eks = 1, eksC = 1; export function svjetlina(k, odmah) { eksC = SVJETLINA[k] || 1; if (odmah) eks = eksC; } export function prilagodi(dt) { eks += (eksC - eks) * Math.min(1, dt * 1.8); R.toneMappingExposure = eks; }
export let kval = 1; export function velicina() { const w = innerWidth, h = innerHeight; R.setPixelRatio(Math.min(devicePixelRatio || 1, DODIR ? 1.6 : 2) * kval); R.setSize(w, h, false); kam.aspect = w / h; kam.fov = w > h ? 60 : 74; kam.updateProjectionMatrix(); }
export function smanji() { if (kval > .5) { kval *= .82; velicina(); } } addEventListener('resize', velicina); velicina();
export { THREE, materijal };
