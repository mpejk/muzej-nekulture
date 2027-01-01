// Muzej: učitavanje, prikaz, hodanje, zamke i dosje posjetitelja.
import * as THREE from 'three';
import { Reflector } from 'three/addons/objects/Reflector.js';
import { SOBE, LEGENDE, SEZONE, LED, ISPOVIJED } from './postav.js';
import { plocica, PPM, SLIKAR, znak } from './slike.js';
import { zvuk } from './zvuk.js';

const $ = i => document.getElementById(i), V3 = (...a) => new THREE.Vector3(...a), clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const MIRNO = matchMedia('(prefers-reduced-motion: reduce)').matches, DODIR = matchMedia('(hover: none)').matches, TEST = window.__test;
const spremi = (k, v) => { try { localStorage.setItem('muzej-' + k, v); } catch { /* bez pamćenja */ } }, procitaj = k => { try { return localStorage.getItem('muzej-' + k); } catch { return null; } };

/* ================= STANJE ================= */
const st = { broj: (+procitaj('broj') || 0) + 1, potpis: '', sezona: 1, zapisi: [], procitano: new Set(), pocetak: 0, usluzen: false, trajanje: '0 min', bilanca: [] };
const ja = { x: 6.45, z: 19.45, yaw: .74, pitch: .04, oko: 1.62, soba: 'P', put: null, cilj: null, sjedi: 0 };
window.muzej = { st, ja };

/* ================= UČITAVANJE ================= */
const R = new THREE.WebGLRenderer({ canvas: $('platno'), antialias: true, powerPreference: 'high-performance' });
R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.18;
const kadar = new THREE.Scene(); kadar.background = new THREE.Color('#050507');
const kam = new THREE.PerspectiveCamera(64, 1, .04, 60); kam.rotation.order = 'YXZ';
const anis = Math.min(8, R.capabilities.getMaxAnisotropy());

async function dohvatiJson(url, ukupno, napredak) {
  const r = await fetch(url), c = r.body.getReader(), d = []; let n = 0;
  for (;;) { const { done, value } = await c.read(); if (done) break; d.push(value); n += value.length; napredak(Math.min(1, n / ukupno)); }
  return JSON.parse(await new Blob(d).text());
}
const traka = p => $('traka').firstChild.style.width = Math.round(p * 100) + '%';
{ const fontovi = Promise.race([Promise.all([document.fonts.load('40px Marcellus', 'MAač Čđ'), document.fonts.load('600 20px "Hanken Grotesk"', 'aČđ'), document.fonts.load('400 20px "Hanken Grotesk"', 'aČđ'), document.fonts.load('500 20px "Hanken Grotesk"', 'aČđ')]).catch(() => 0), new Promise(r => setTimeout(r, 4000))]);
  await fontovi; znak($('znak').getContext('2d'), 10, 10, 148, '#f6f5f2', false); }
const M = await dohvatiJson('data/muzej.json', 7.6e6, p => traka(p * .7));
const bin = Uint8Array.from(atob(M.bin.join('')), c => c.charCodeAt(0)).buffer; M.bin = null;
const atlas = await new THREE.TextureLoader().loadAsync('data/svjetlo.png'); atlas.colorSpace = THREE.NoColorSpace; atlas.generateMipmaps = false; atlas.minFilter = THREE.LinearFilter; atlas.flipY = false;
traka(.78);

/* ================= MATERIJALI ================= */
const TILE = { zbuka: 2.4, teraco: 1.3, asfalt: 1.9, beton: 3, mramor: 3.4, kamen: 1.4, drvo: 1.5 }, tex = {};
for (const k in TILE) { const t = tex[k] = new THREE.CanvasTexture(plocica(k, DODIR ? 256 : 512)); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = anis; t.colorSpace = THREE.NoColorSpace; await 0; }
traka(.84);
const okolis = {}; // po sobi: { envMap, min, max, poz }
for (const k in SOBE) { const [a, b, c, d] = SOBE[k].r; okolis[k] = { uMin: { value: V3(a + .12, 0, b + .12) }, uMax: { value: V3(c - .12, SOBE[k].h, d - .12) }, uPoz: { value: V3((a + c) / 2, 1.5, (b + d) / 2) }, mats: [] }; }
const ambijent = {}; // ambijentalna kocka po sobi
for (const k in M.probes) ambijent[k] = { value: Array.from({ length: 6 }, (_, i) => V3(...M.probes[k][1].slice(i * 3, i * 3 + 3))) };

function materijal(ime, soba, nacin, { slika, dvostran, min, natpis } = {}) {
  const [boja, hrap, metal, t] = M.mat[ime], m = new THREE.MeshStandardMaterial({ color: boja, roughness: hrap, metalness: metal, side: dvostran ? THREE.DoubleSide : THREE.FrontSide }), o = okolis[soba];
  m.defines = { ...m.defines, ['N_' + nacin]: 1 }; if (t) m.defines.TRI = 1; if (slika) m.defines.SLIKA = 1; if (natpis) { m.defines.NATPIS = 1; m.transparent = true; m.depthWrite = false; } if (min) m.defines.MINSV = min.toFixed(2);
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, { uLM: { value: atlas }, uRaspon: { value: M.range }, uMin: o.uMin, uMax: o.uMax, uPoz: o.uPoz }); if (t) { s.uniforms.uTri = { value: tex[t] }; s.uniforms.uTile = { value: 1 / TILE[t] }; } if (slika) s.uniforms.uSlika = { value: slika }; if (nacin === 'AMB') s.uniforms.uAmb = ambijent[soba];
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
varying vec3 vWP; varying vec3 vWN;
#ifdef N_LM
attribute vec2 luv; varying vec2 vL;
#endif
#ifdef N_VX
attribute vec3 svj; varying vec3 vL;
#endif
#ifdef SLIKA
attribute vec2 puv; varying vec2 vP;
#endif`).replace('#include <project_vertex>', `#include <project_vertex>
vWP = (modelMatrix * vec4(transformed, 1.)).xyz; vWN = normalize(mat3(modelMatrix) * objectNormal);
#ifdef N_LM
vL = luv;
#endif
#ifdef N_VX
vL = svj;
#endif
#ifdef SLIKA
vP = puv;
#endif`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vWP; varying vec3 vWN; uniform float uRaspon; uniform vec3 uMin, uMax, uPoz;
#ifdef N_LM
uniform sampler2D uLM; varying vec2 vL;
#endif
#ifdef N_VX
varying vec3 vL;
#endif
#ifdef N_AMB
uniform vec3 uAmb[6];
#endif
#ifdef SLIKA
uniform sampler2D uSlika; varying vec2 vP;
#endif
#ifdef TRI
uniform sampler2D uTri; uniform float uTile;
#endif`).replace('#include <color_fragment>', `#include <color_fragment>
float hr = 1.;
#ifdef TRI
{ vec3 an = abs(vWN); vec2 q = an.y > .6 ? vWP.xz : an.x > an.z ? vWP.zy : vWP.xy; vec3 tt = texture2D(uTri, q * uTile).rgb * 2.; diffuseColor.rgb *= tt * tt; hr = mix(1., 2. - tt.g, .55); }
#endif
#ifdef SLIKA
{ vec4 sl = texture2D(uSlika, vP);
#ifdef NATPIS
if (sl.a < .004) discard; diffuseColor = vec4(pow(sl.rgb / sl.a, vec3(2.2)), sl.a);
#else
if (sl.a > .003) { vec3 cc = pow(sl.rgb / sl.a, vec3(2.2)); diffuseColor.rgb = mix(diffuseColor.rgb, cc, sl.a); }
#endif
}
#endif`).replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
roughnessFactor = clamp(roughnessFactor * hr, .05, 1.);`).replace('#include <lights_fragment_maps>', `
vec3 svjetlo = vec3(0.);
#ifdef N_LM
svjetlo = texture2D(uLM, vL).rgb; svjetlo *= svjetlo * uRaspon;
#endif
#ifdef N_VX
svjetlo = vL * vL * uRaspon;
#endif
#ifdef N_AMB
{ vec3 n = normalize(vWN) * faceDirection, n2 = n * n; svjetlo = n2.x * (n.x > 0. ? uAmb[0] : uAmb[1]) + n2.y * (n.y > 0. ? uAmb[2] : uAmb[3]) + n2.z * (n.z > 0. ? uAmb[4] : uAmb[5]); }
#endif
#ifdef MINSV
svjetlo = max(svjetlo, vec3(MINSV));
#endif
irradiance += svjetlo * PI;
#ifdef USE_ENVMAP
{ vec3 wn = inverseTransformDirection(geometryNormal, viewMatrix), r = reflect(-inverseTransformDirection(geometryViewDir, viewMatrix), wn); r = normalize(mix(r, wn, material.roughness * material.roughness));
  vec3 a = (uMax - vWP) / r, b = (uMin - vWP) / r, c = max(a, b); float d = max(.05, min(min(c.x, c.y), c.z)); vec3 pr = vWP + r * d - uPoz;
  float oc = mix(1., smoothstep(0., .22, dot(svjetlo, vec3(.33))), .8);
  radiance += textureCubeUV(envMap, envMapRotation * normalize(pr), material.roughness).rgb * envMapIntensity * oc; }
#endif`);
  };
  m.customProgramCacheKey = () => nacin + (t ? 't' : '') + (slika ? 's' : '') + (min || '') + (natpis ? 'n' : ''); o.mats.push(m); return m;
}

/* ================= GRADNJA ================= */
const grupe = {}; for (const k in SOBE) { grupe[k] = new THREE.Group(); kadar.add(grupe[k]); }
const poSezoni = [], trostruki = []; // objekti vezani za sezonu; objekti s tri inačice svjetla
const dodaj = (soba, o, sezona) => { grupe[soba].add(o); if (sezona) { o.userData.sezona = sezona; poSezoni.push(o); } return o; };
function geo(g) { const b = new THREE.BufferGeometry(), q = new Uint16Array(bin, g.p, g.n * 3), p = new Float32Array(g.n * 3); for (let i = 0; i < p.length; i++) p[i] = q[i] * g.sc + g.mn[i % 3];
  b.setAttribute('position', new THREE.BufferAttribute(p, 3)); b.setAttribute('normal', new THREE.BufferAttribute(new Int8Array(bin, g.nr, g.n * 3), 3, true)); b.setIndex(new THREE.BufferAttribute(g.big ? new Uint32Array(bin, g.i, g.ni) : new Uint16Array(bin, g.i, g.ni), 1)); return b; }
const kes = {}, mat = (...a) => kes[a.join('|')] ||= materijal(a[0], a[1], a[2], { dvostran: a[3] });
const mekano = new Set(['platno', 'barsun', 'zastor', 'pijesak', 'r1', 'r2', 'r3', 'r4', 'r5', 'r6']);
for (const g of M.groups) {
  const b = geo(g); let m;
  if (g.em) { m = new THREE.MeshBasicMaterial({ color: new THREE.Color(g.em[0]).multiplyScalar(g.em[1]) }); }
  else { const L = g.l.map(o => new THREE.BufferAttribute(new Uint8Array(bin, o, g.n * 3), 3, true)); b.setAttribute('svj', L[0]); m = mat(g.mat, g.room, 'VX', g.dbl || mekano.has(g.mat)); if (L.length > 1) trostruki.push(s => b.setAttribute('svj', L[s - 1])); }
  dodaj(g.room, new THREE.Mesh(b, m), g.season);
}
traka(.9);

// Plohe: zidovi, podovi, natpisi
const slike = {}; // ključ → { platno, tekstura, crtaj }
function slika(kljuc, w, h) {
  if (slike[kljuc]) return slike[kljuc]; const [ime, ...arg] = kljuc.split(':'), k = Math.min(PPM[ime] * (DODIR ? .75 : 1), 2048 / Math.max(w, h)), c = document.createElement('canvas'); c.width = Math.round(w * k); c.height = Math.round(h * k);
  const x = c.getContext('2d'), t = new THREE.CanvasTexture(c); t.colorSpace = THREE.NoColorSpace; t.premultiplyAlpha = true; t.anisotropy = anis;
  const o = slike[kljuc] = { t, crtaj() { x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, c.width, c.height); x.save(); SLIKAR[ime](x, c.width, c.height, arg.join(':'), st); x.restore(); t.needsUpdate = true; } }; o.crtaj(); return o;
}
{ const skup = {}; for (const p of M.panels) { const k = [p.room, p.mat, p.season, p.paint || ''].join('|'); (skup[k] ||= []).push(p); }
  for (const k in skup) { const L = skup[k], p0 = L[0], pos = [], nor = [], puv = [], idx = [], luv = p0.l.map(() => []), dbl = p0.paint?.startsWith('obavijest');
    for (const p of L) { const [o, u, v] = [p.o, p.u, p.v], b = pos.length / 3, n = V3(...u).cross(V3(...v)).normalize(), w = p.wall;
      for (const [s, t] of [[0, 0], [1, 0], [1, 1], [0, 1]]) { for (let i = 0; i < 3; i++) pos.push(o[i] + u[i] * s + v[i] * t); nor.push(n.x, n.y, n.z); w ? puv.push((w[0] + (w[2] - w[0]) * s) / w[4], (w[1] + (w[3] - w[1]) * t) / w[5]) : puv.push(s, t);
        p.l.forEach(([x, y, nu, nv], i) => luv[i].push((x + s * nu) / M.atlas[0], (y + t * nv) / M.atlas[1])); }
      idx.push(b, b + 1, b + 2, b, b + 2, b + 3); }
    const g = new THREE.BufferGeometry(), A = (n, a, s) => g.setAttribute(n, new THREE.Float32BufferAttribute(a, s)); A('position', pos, 3); A('normal', nor, 3); g.setIndex(idx); const S = luv.map(l => new THREE.Float32BufferAttribute(l, 2)); g.setAttribute('luv', S[0]); if (S.length > 1) trostruki.push(s => g.setAttribute('luv', S[s - 1]));
    let m; if (p0.paint) { A('puv', puv, 2); const len = a => Math.hypot(...a), w = p0.wall ? p0.wall[4] : len(p0.u), h = p0.wall ? p0.wall[5] : len(p0.v); m = materijal(p0.mat, p0.room, 'LM', { slika: slika(p0.paint, w, h).t, dvostran: dbl, natpis: /^(komentar|postament)/.test(p0.paint), min: { legenda: .5, obavijest: .5, kartica: .5, rezervirano: .6, utijeku: .7, portret: .22, plakat: .4, sitno: .9 }[p0.paint.split(':')[0]] }); } else m = mat(p0.mat, p0.room, 'LM');
    const me = dodaj(p0.room, new THREE.Mesh(g, m), p0.season); if (p0.paint?.startsWith('legenda:')) me.userData.legenda = p0.paint.slice(8); await 0; } }
traka(.95);

/* ================= POKRETNI DIJELOVI ================= */
const dyn = {}; for (const k in M.dyn) dyn[k] = geo(M.dyn[k]);
const sjenaT = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 4, 64, 64, 62); g.addColorStop(0, 'rgba(0,0,0,.62)'); g.addColorStop(.45, 'rgba(0,0,0,.3)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
const sjena = s => { const m = new THREE.Mesh(new THREE.PlaneGeometry(s, s), new THREE.MeshBasicMaterial({ map: sjenaT, transparent: true, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.position.y = .006; return m; };
const lik = (poza, soba, x, z, ry, tlo = 1) => { const g = new THREE.Group(); g.add(new THREE.Mesh(dyn[poza], mat('lik', soba, 'AMB'))); if (tlo) g.add(sjena(1.15)); g.position.set(x, 0, z); g.rotation.y = ry; dodaj(soba, g); return g; };
const blok = []; // pokretne prepreke

// red
const red = [14.45, 15.2, 15.95].map((z, i) => ({ g: lik(['stoji', 'prekrizene', 'stoji'][i], 'P', 1.95, z, Math.PI, 1), z }));
red[2].g.scale.setScalar(.95); let redSat = 0, redIdu = 0;
const natpisRed = (() => { const c = document.createElement('canvas'); c.width = 700; c.height = 120; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.PlaneGeometry(1.5, .257), new THREE.MeshBasicMaterial({ map: t })); m.position.set(1.95, 2.93, 13.135); dodaj('P', m);
  const pisi = (s, boja) => { const x = c.getContext('2d'); x.fillStyle = '#121215'; x.fillRect(0, 0, 700, 120); x.fillStyle = boja; x.font = '600 52px "Hanken Grotesk", sans-serif'; x.textAlign = 'center'; x.fillText(s, 350, 78); t.needsUpdate = true; }; pisi('Molimo pričekajte', '#ffb08f'); return pisi; })();

// žmigavci
const zmig = []; { const [ax, ar, az] = M.anchors.auto3, sj = new THREE.CanvasTexture((() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,170,60,1)'); g.addColorStop(.25, 'rgba(255,120,10,.5)'); g.addColorStop(1, 'rgba(255,90,0,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return c; })());
  const mm = new THREE.MeshBasicMaterial({ color: '#ff8a1c' }), g = new THREE.Group(); g.position.set(ax, 0, az); g.rotation.y = ar; dodaj('U', g);
  for (const [x, z] of [[1.9, .63], [1.9, -.63], [-1.95, .62], [-1.95, -.62]]) { const s = new THREE.Mesh(new THREE.SphereGeometry(.045, 12, 8), mm); s.scale.z = 1.7; s.position.set(x, .74, z); g.add(s); const h = new THREE.Sprite(new THREE.SpriteMaterial({ map: sj, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true })); h.scale.setScalar(.85); h.position.set(x * 1.03, .74, z * 1.05); g.add(h); const f = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 2.4), new THREE.MeshBasicMaterial({ map: sj, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: .34 })); f.rotation.x = -Math.PI / 2; f.position.set(x * 1.28, .008, z * 1.15); g.add(f); zmig.push(h, f); }
  zmig.sfera = mm; }

// pravi, neodlijeveni
const [dx, , dz] = M.anchors.drek, drek = new THREE.Mesh(dyn.drek, mat('smede', 'U', 'AMB')); drek.position.set(dx, 0, dz); drek.add(Object.assign(sjena(.3), {})); dodaj('U', drek);
const stope = []; { const s = new THREE.Shape(); s.ellipse(0, .075, .042, .07, 0, 7); const g1 = new THREE.ShapeGeometry(s, 10), s2 = new THREE.Shape(); s2.ellipse(0, -.075, .032, .04, 0, 7); const g2 = new THREE.ShapeGeometry(s2, 8); for (let i = 0; i < 26; i++) { const g = new THREE.Group(), m = new THREE.MeshBasicMaterial({ color: '#3d2009', transparent: true, depthWrite: false }); g.add(new THREE.Mesh(g1, m), new THREE.Mesh(g2, m)); g.children.forEach(c => c.rotation.x = -Math.PI / 2); g.visible = false; g.position.y = .007; g.userData.m = m; kadar.add(g); stope.push(g); } }

// stakleni poklopci
for (const [k, soba] of [['staklo1', 'V'], ['staklo2', 'W']]) { const [x, y, z, w, h] = M.anchors[k], m = new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: .03, metalness: 0, transparent: true, opacity: .1, depthWrite: false }); okolis[soba].mats.push(m); m.envMapIntensity = 1.6; const g = new THREE.BoxGeometry(w, h, w), b = new THREE.Mesh(g, m); b.position.set(x, y + h / 2, z); dodaj(soba, b); const e = new THREE.LineSegments(new THREE.EdgesGeometry(g), new THREE.LineBasicMaterial({ color: '#9fb0b5', transparent: true, opacity: .55 })); e.position.copy(b.position); dodaj(soba, e); }

// svjetleći zaslon u tramvaju
const led = { c: document.createElement('canvas'), x: 0 }; { led.c.width = 760; led.c.height = 112; led.g = led.c.getContext('2d'); led.t = new THREE.CanvasTexture(led.c); led.t.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.PlaneGeometry(1.8, .265), new THREE.MeshBasicMaterial({ map: led.t })), [x, y, z] = M.anchors.led; m.position.set(x, y, z); m.rotation.y = -Math.PI / 2; dodaj('T', m); const r = document.createElement('canvas'); r.width = r.height = 8; const q = r.getContext('2d'); q.fillStyle = '#0a0705'; q.fillRect(0, 0, 8, 1.6); q.fillRect(0, 0, 1.6, 8); led.r = led.g.createPattern(r, 'repeat');
  led.crtaj = dt => { const g = led.g; g.globalAlpha = 1; g.fillStyle = '#0a0705'; g.fillRect(0, 0, 760, 112); g.font = '600 78px "Hanken Grotesk", sans-serif'; g.fillStyle = '#ff9d1e'; led.w ||= g.measureText(LED).width; led.x = (led.x + dt * 185) % led.w; g.fillText(LED, -led.x, 83); g.fillText(LED, led.w - led.x, 83); g.fillStyle = led.r; g.fillRect(0, 0, 760, 112); led.t.needsUpdate = true; }; led.crtaj(1.2); }

// orgulje: svirale titraju, solist se nadima
const svirale = [], horna = new THREE.Group(); { const mm = mat('svirala', 'K', 'AMB', 1), crn = new THREE.MeshBasicMaterial({ color: '#120a04' });
  for (const [x, y, z, h, r] of M.pipes) { const g = new THREE.Group(); const c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 22, 1, true), mm); c.position.y = .24 + h / 2; const n = new THREE.Mesh(new THREE.CylinderGeometry(r, r * .28, .24, 22, 1, true), mm); n.position.y = .12; const u = new THREE.Mesh(new THREE.PlaneGeometry(r * 1.25, .07), crn); u.position.set(0, .32, r * .93); const l = new THREE.Mesh(new THREE.CylinderGeometry(r * 1.05, r * 1.05, .02, 22), mm); l.position.y = .25; g.add(c, n, u, l); g.position.set(x, y, z); dodaj('K', g); svirale.push({ g, x, amp: 0 }); }
  const pr = [[.05, 0], [.055, .25], [.075, .5], [.12, .72], [.22, .9], [.38, 1.0], [.47, 1.03], [.48, 1.05], [.46, 1.055], [.37, 1.02], [.21, .91], [.1, .7], [.05, .45], [.03, .1]].map(a => new THREE.Vector2(...a)), zv = new THREE.Mesh(new THREE.LatheGeometry(pr, 40), mm); zv.rotation.x = Math.PI / 2; zv.position.set(0, 1.25, -.35); horna.add(zv);
  const cijev = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0, 0, .1], [0, .28, .08], [-.3, .5, 0], [-.34, .95, 0], [0, 1.18, -.08], [.34, .95, 0], [.32, .55, 0], [.05, .5, -.1], [0, .8, -.32], [0, 1.25, -.34]].map(a => V3(...a))), 90, .055, 14), mm); horna.add(cijev); horna.position.set(...M.horn); dodaj('K', horna); horna.userData.zv = zv; }

// vernisaž: uvijek leđima
const gosti = M.figs.map(([x, z, p]) => { const g = lik(p, 'W', x, z, Math.atan2(x - 19, z - 17), 0); if (p === 'vino') { const c = new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [.03, 0], [.005, .008], [.005, .075], [.03, .1], [.036, .14], [.03, .18]].map(a => new THREE.Vector2(...a)), 18), new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: .05, transparent: true, opacity: .32, side: THREE.DoubleSide })); okolis.W.mats.push(c.material); c.position.set(.17, 1.15, .275); g.add(c); const v = new THREE.Mesh(new THREE.CylinderGeometry(.031, .027, .035, 16), new THREE.MeshBasicMaterial({ color: '#5a0a18' })); v.position.set(.17, 1.265, .275); g.add(v); } return g; });

// tipka za promjenu postava
const tipka = new THREE.Mesh(new THREE.CylinderGeometry(.075, .08, .035, 28), new THREE.MeshBasicMaterial({ color: '#ff3d14' })); tipka.position.set(M.anchors.sezona[0], 1.017, M.anchors.sezona[2]); dodaj('H', tipka);

// ogledalo
const ogl = (() => { const [x, y, z, w, h] = M.anchors.ogledalo, k = DODIR ? 420 : 760, m = new Reflector(new THREE.PlaneGeometry(w, h), { textureWidth: k * w, textureHeight: k * h, color: 0xc4c4c4, multisample: DODIR ? 0 : 4 }); m.position.set(x, y, z); m.rotation.y = Math.PI / 2; const av = new THREE.Mesh(dyn.stoji, mat('lik', 'O', 'AMB')); av.visible = false; grupe.O.add(av); const izv = m.onBeforeRender; m.onBeforeRender = function (...a) { av.visible = true; av.position.set(ja.x, 0, ja.z); av.rotation.y = ja.yaw + Math.PI; izv.apply(this, a); av.visible = false; }; dodaj('O', m); return m; })();

/* ================= ODSJAJI ================= */
function vidljivo(k) { const s = new Set([k, ...SOBE[k].susjedi.split(' ')]); if (k === 'P') s.add('T'); for (const q in grupe) grupe[q].visible = s.has(q); }
{ const pm = new THREE.PMREMGenerator(R), rt = new THREE.WebGLCubeRenderTarget(DODIR ? 64 : 128, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }), ck = new THREE.CubeCamera(.05, 60, rt), vis = { T: 1.3, K: 2, V: 2.2, U: 1.6 }, mj = { U: [4.6, 6.4], T: [13, 3], V: [22.8, 16], W: [18.6, 15.6], S: [25.4, 8.2], O: [10, 15.8], H: [9.6, 9.6] }; ogl.visible = false;
  for (const k in SOBE) { const q = mj[k] || [(SOBE[k].r[0] + SOBE[k].r[2]) / 2, (SOBE[k].r[1] + SOBE[k].r[3]) / 2]; okolis[k].uPoz.value.set(q[0], vis[k] || 1.5, q[1]); ck.position.copy(okolis[k].uPoz.value); vidljivo(k); ck.update(R, kadar); okolis[k].env = pm.fromCubemap(rt.texture).texture; await 0; }
  for (const k in SOBE) for (const m of okolis[k].mats) { m.envMap = okolis[k].env; if (k === 'K' && m.metalness > .8) m.envMapIntensity = 2.6; m.needsUpdate = true; } ogl.visible = true; rt.dispose(); }
traka(1);

/* ================= KRETANJE ================= */
const aktivni = () => M.colliders.filter(c => !c.soft && (!c.season || c.season === st.sezona));
const KOR = .125, NX = 240, NZ = 160; let mreza, prep;
function izgradiMrezu() { prep = aktivni(); mreza = new Uint8Array(NX * NZ); const r = .27; for (let j = 0; j < NZ; j++) for (let i = 0; i < NX; i++) { const x = (i + .5) * KOR, z = (j + .5) * KOR; for (const c of prep) if (c.r ? x > c.r[0] - r && x < c.r[2] + r && z > c.r[1] - r && z < c.r[3] + r : Math.hypot(x - c.c[0], z - c.c[1]) < c.c[2] + r) { mreza[j * NX + i] = 1; break; } } }
function prepreke() { const o = []; if (!st.usluzen) red.forEach(f => o.push([f.g.position.x, f.g.position.z, .27])); return o; }
function slobodno(i, j, P) { if (i < 0 || j < 0 || i >= NX || j >= NZ || mreza[j * NX + i]) return false; const x = (i + .5) * KOR, z = (j + .5) * KOR; for (const p of P) if (Math.hypot(x - p[0], z - p[1]) < p[2] + .24) return false; return true; }
function najblize(i, j, P) { if (slobodno(i, j, P)) return [i, j]; for (let r = 1; r < 14; r++) for (let a = -r; a <= r; a++) for (const [p, q] of [[a, -r], [a, r], [-r, a], [r, a]]) if (slobodno(i + p, j + q, P)) return [i + p, j + q]; return null; }
function put(x0, z0, x1, z1) { const P = prepreke(); if (drek.visible) P.push([dx, dz, .05]); const uC = (x, z) => Math.max(Math.abs(x - 17), Math.abs(z - 16.5)) < 1.05; if (!uC(x0, z0) && !uC(x1, z1)) for (const a of [-.55, 0, .55]) for (const b of [-.55, 0, .55]) P.push([17 + a, 16.5 + b, .32]); const a = najblize(x0 / KOR | 0, z0 / KOR | 0, P), b = najblize(x1 / KOR | 0, z1 / KOR | 0, P); if (!a || !b) return null;
  const S = a[1] * NX + a[0], E = b[1] * NX + b[0], g = new Float64Array(NX * NZ).fill(1e9), gotov = new Uint8Array(NX * NZ), od = new Int32Array(NX * NZ).fill(-1), hp = [[0, S]]; g[S] = 0; const h = n => Math.hypot(n % NX - b[0], (n / NX | 0) - b[1]);
  const gura = q => { hp.push(q); let i = hp.length - 1; while (i) { const p = (i - 1) >> 1; if (hp[p][0] <= hp[i][0]) break; [hp[p], hp[i]] = [hp[i], hp[p]]; i = p; } }, vadi = () => { const t = hp[0], l = hp.pop(); if (hp.length) { hp[0] = l; let i = 0; for (;;) { let m = i; for (const c of [2 * i + 1, 2 * i + 2]) if (c < hp.length && hp[c][0] < hp[m][0]) m = c; if (m === i) break; [hp[m], hp[i]] = [hp[i], hp[m]]; i = m; } } return t; };
  while (hp.length) { const [, n] = vadi(); if (gotov[n]) continue; gotov[n] = 1; if (n === E) break; const i = n % NX, j = n / NX | 0; for (const [p, q, w] of [[1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1], [1, 1, 1.414], [1, -1, 1.414], [-1, 1, 1.414], [-1, -1, 1.414]]) { if (!slobodno(i + p, j + q, P) || (p && q && (!slobodno(i + p, j, P) || !slobodno(i, j + q, P)))) continue; const m = (j + q) * NX + i + p, c = g[n] + w; if (c < g[m]) { g[m] = c; od[m] = n; gura([c + h(m), m]); } } }
  if (od[E] < 0 && E !== S) return null; const T = []; for (let n = E; n >= 0; n = od[n]) { T.push([(n % NX + .5) * KOR, ((n / NX | 0) + .5) * KOR]); if (n === S) break; } T.reverse();
  const cist = (p, q) => { const d = Math.hypot(q[0] - p[0], q[1] - p[1]), N = Math.ceil(d / .07); for (let i = 0; i <= N; i++) { const t = i / N; if (!slobodno((p[0] + (q[0] - p[0]) * t) / KOR | 0, (p[1] + (q[1] - p[1]) * t) / KOR | 0, P)) return false; } return true; };
  const O = [T[0]]; let i = 0; while (i < T.length - 1) { let j = T.length - 1; while (j > i + 1 && !cist(T[i], T[j])) j--; O.push(T[j]); i = j; } return O.slice(1); }
function guraj(x, z) { const r = .23; for (let it = 0; it < 3; it++) { for (const c of prep) { if (c.r) { const a = clamp(x, c.r[0], c.r[2]), b = clamp(z, c.r[1], c.r[3]), d = Math.hypot(x - a, z - b); if (d < r) { if (d > 1e-4) { x = a + (x - a) / d * r; z = b + (z - b) / d * r; } else { const e = [x - c.r[0] + r, c.r[2] - x + r, z - c.r[1] + r, c.r[3] - z + r], m = e.indexOf(Math.min(...e)); if (m === 0) x = c.r[0] - r; else if (m === 1) x = c.r[2] + r; else if (m === 2) z = c.r[1] - r; else z = c.r[3] + r; } } } else { const d = Math.hypot(x - c.c[0], z - c.c[1]), R0 = c.c[2] + r; if (d < R0 && d > 1e-4) { x = c.c[0] + (x - c.c[0]) / d * R0; z = c.c[1] + (z - c.c[1]) / d * R0; } } }
    if (!st.usluzen) for (const [a, b, q] of prepreke()) { const d = Math.hypot(x - a, z - b), R0 = q + .2; if (d < R0 && d > 1e-4) { x = a + (x - a) / d * R0; z = b + (z - b) / d * R0; } } } return [x, z]; }
function sobaNa(x, z) { for (const k in SOBE) { const [a, b, c, d] = SOBE[k].r; if (x >= a && x < c && z >= b && z < d) return k; } return ja.soba; }

/* ================= DOSJE ================= */
const sat = () => { const s = Math.max(0, (performance.now() - st.pocetak) / 1000); return (s / 60 | 0) + ':' + String(s % 60 | 0).padStart(2, '0'); };
function zapisi(id, tekst) { let z = st.zapisi.find(q => q.id === id); if (z) { z.tekst = tekst; return; } st.zapisi.push({ id, vrijeme: sat(), tekst }); }
const brisi = id => st.zapisi = st.zapisi.filter(z => z.id !== id), ZAMKI = 6;
function dosje() { const m = Math.max(1, Math.round((performance.now() - st.pocetak) / 60000)), n = st.zapisi.length, sad = LEGENDE.filter(l => !l.sezona || l.sezona === st.sezona).length, pro = +procitaj('zadnje'); st.trajanje = m + ' min'; st.bilanca = [`Pročitano legendi: ${st.procitano.size} od ${Math.max(sad, st.procitano.size)}`, n < ZAMKI ? `Neiskorištenih prilika: ${ZAMKI - n}` : 'Iskorištene su sve prilike.']; if (st.broj > 1 && !isNaN(pro) && procitaj('zadnje') !== null) st.bilanca.push(`Prošli posjet: ${pro}`); slike.dosje.crtaj(); }

/* ================= LEGENDE I RADNJE ================= */
let otvorena = null, porukaT;
const poruka = (t, s = 3.2) => { $('poruka').textContent = t; $('poruka').classList.remove('skriveno'); clearTimeout(porukaT); porukaT = setTimeout(() => $('poruka').classList.add('skriveno'), s * 1000); };
function otvori(id) { const l = LEGENDE.find(q => q.id === id); if (!l) return; otvorena = id; st.procitano.add(id); const e = $('legenda'), i = e.querySelector('.i'); e.querySelector('h2').textContent = l.naslov; e.querySelector('.t').textContent = l.tehnika; e.querySelector('.o').textContent = l.tekst; i.textContent = ''; const s = document.createElement('span'); s.textContent = 'Izgovor'; i.append(s, '„' + l.izgovor + '“'); e.classList.remove('skriveno'); }
const zatvori = () => { otvorena = null; $('legenda').classList.add('skriveno'); };

const slusam = { t: 0, n: -1, da: false }, koncert = { sv: null, odsvirano: false, i: 0 };
const RADNJE = [
  { soba: 'U', uz: [dx, dz], d: 1.5, kad: () => drek.visible, ime: 'Pokupi', cin() { drek.visible = false; brisi('drek'); zvuk.sad('vreca', .5); poruka('Pokupljeno. Nitko nije vidio.'); } },
  { soba: 'T', uz: [15.75, 3.4], d: 1.25, kad: () => !ja.sjedi, ime: 'Sjedni', cin() { ja.sjedi = performance.now(); ja.put = null; ja.natrag = [ja.x, ja.z]; ja.x = 15.75; ja.z = 3.72; ja.yaw = 0; ja.pitch = .02; zapisi('mjesto', 'Zauzeto slobodno mjesto. Gospođa je stajala.'); } },
  { soba: 'T', uz: [15.75, 3.72], d: 2, kad: () => ja.sjedi, ime: 'Ustani', cin() { ustani(); } },
  { soba: 'O', uz: [12.1, 18.0], d: 1.3, kad: () => !slusam.da && slusam.n < ISPOVIJED.length, ime: 'Prisloni uho', cin() { slusam.da = true; slusam.t = 0; slusam.n = 0; slusam.od = performance.now(); poruka(ISPOVIJED[0], 2.8); zapisi('ispovijed', 'Prislonjeno uho na tuđu ispovijed.'); } },
  { soba: 'O', uz: [8.5, 16.1], d: 1.75, kad: () => true, ime: 'Otvori dosje', cin: izjava },
  { soba: 'H', uz: [9, 7.9], d: 1.5, kad: () => true, ime: 'Promijeni postav', cin() { sezona(st.sezona % 3 + 1); } },
  { soba: 'K', uz: [24.9, 3.3], d: 2.2, kad: () => !koncert.sv && koncert.odsvirano, ime: 'Ponovi koncert', cin() { pocniKoncert(); } },
];
function ustani() { if (!ja.sjedi) return; const s = Math.round((performance.now() - ja.sjedi) / 1000); zapisi('mjesto', `Zauzeto slobodno mjesto. Gospođa je stajala još ${s} s.`); ja.sjedi = 0; ja.x = 15.75; ja.z = 3.0; }
function izjava() { dosje(); const o = $('izjava').querySelector('ol'); o.textContent = ''; for (const z of st.zapisi) { const l = document.createElement('li'), b = document.createElement('b'); b.textContent = z.vrijeme; l.append(b, z.tekst); o.append(l); } if (!st.zapisi.length) { const l = document.createElement('li'); l.textContent = 'Nijedan zapis. Vjerojatno ste znali da vas netko gleda.'; o.append(l); } $('izjava').querySelector('h2').textContent = 'Posjetitelj br. ' + st.broj; $('izjava').querySelector('.b').textContent = st.bilanca.join('. ').replace('..', '.') + (/\.$/.test(st.bilanca.at(-1)) ? '' : '.'); const g = $('izjava').querySelector('.g'); g.textContent = ''; const L = [...st.procitano].map(i => LEGENDE.find(l => l.id === i).izgovor); if (L.length < 3) L.push('Ma to nije ništa.', 'Svi tako rade.', 'Samo ovaj put.'); L.push('Nemam izgovor.'); for (const t of [...new Set(L)]) { const b = document.createElement('button'); b.textContent = '„' + t + '“'; b.onclick = () => { st.potpis = t; spremi('broj', st.broj); spremi('zadnje', st.zapisi.length); dosje(); slike.svi.crtaj(); $('izjava').hidden = true; poruka('Potpisano. Dosje visi na zidu, izlaz je lijevo.', 4.5); }; g.append(b); } $('izjava').hidden = false; }
function sezona(n, tiho) { const radi = () => { st.sezona = n; for (const o of poSezoni) o.visible = o.userData.sezona === n; for (const f of trostruki) f(n); ambijent.H.value.forEach((v, i) => v.set(...M.probes.H[n].slice(i * 3, i * 3 + 3))); slike.sezona.crtaj(); izgradiMrezu(); [ja.x, ja.z] = guraj(ja.x, ja.z); }; if (tiho) return radi(); zvuk.sad('tik', .5, .6); $('tama').classList.add('da'); setTimeout(() => { radi(); $('tama').classList.remove('da'); poruka('Novi postav: ' + SEZONE[n]); zatvori(); }, 260); }
function pocniKoncert() { koncert.sv = zvuk.svirajKoncert() || (() => { const p = zvuk.partitura(), t = performance.now() / 1000; return { ...p, sat: () => performance.now() / 1000 - t, glasno() {}, stani() {} }; })(); koncert.i = 0; }

/* ================= OBILAZAK ================= */
const RUTA = ['svi', 'rjesenje', 'red', 'auto', 'dozivanje', 'bez-vlasnika', 'glas', 'linija', 'mjesto', 'folija', 'vecera', '*', 'postament', 'salter', 'oni', 'kuverta', 'bez-naziva', 'vernisaz', 'drugi', 'ispovijed', 'ogledalo', 'izlaz'];
const POSEBNO = { ogledalo: [9.35, 15.45, 7.1, 15.4, 1.45], izlaz: [4.9, 17.9, 0, 16.6, 2.3] }; let korak = -1;
function idi(s, gotovo) { ustani(); const p = put(ja.x, ja.z, s[0], s[1]); if (!p) return; ja.cilj = { s, gotovo }; if (MIRNO) { const e = p[p.length - 1]; prijelaz(() => { ja.x = e[0]; ja.z = e[1]; ja.put = null; const g = smjer(s); ja.yaw = g[0]; ja.pitch = g[1]; gotovo?.(); }); } else { ja.put = p; ja.duljina = p.reduce((a, q, i) => a + Math.hypot(q[0] - (i ? p[i - 1][0] : ja.x), q[1] - (i ? p[i - 1][1] : ja.z)), 0); } }
function smjer(s) { const ddx = s[2] - ja.x, ddz = s[3] - ja.z; return [Math.atan2(-ddx, -ddz), clamp(Math.atan2(s[4] - ja.oko, Math.hypot(ddx, ddz)), -1.1, 1)]; }
function dalje() { zatvori(); korak = (korak + 1) % RUTA.length; let id = RUTA[korak]; if (id === '*') id = LEGENDE.find(l => l.sezona === st.sezona).id; const l = LEGENDE.find(q => q.id === id); idi(l ? l.stop : POSEBNO[id], () => { if (l) otvori(id); else if (id === 'izlaz') poruka(st.potpis ? 'Ista rečenica. Sad je potpisana.' : 'Ista rečenica. Još čeka potpis.', 5); }); }
const prijelaz = f => { $('tama').classList.add('da'); setTimeout(() => { f(); $('tama').classList.remove('da'); }, 240); };
function skoci(k) { const l = LEGENDE.find(q => q.soba === k && (!q.sezona || q.sezona === st.sezona)), s = k === 'P' ? [5.75, 18.6, 2, 13, 1.7] : k === 'O' ? POSEBNO.ogledalo : l.stop; prijelaz(() => { ustani(); ja.put = null; if (k !== 'P' && !st.usluzen) usluzi(true); const P = najblize(s[0] / KOR | 0, s[1] / KOR | 0, prepreke()); ja.x = (P[0] + .5) * KOR; ja.z = (P[1] + .5) * KOR; [ja.yaw, ja.pitch] = smjer(s); ja.prosla = null; korak = Math.max(0, RUTA.indexOf(l.id)); if (k === 'O') korak = RUTA.indexOf('ogledalo'); zatvori(); }); }
function usluzi(tiho) { st.usluzen = true; redIdu = 3; natpisRed('Sljedeći', '#8ff0b4'); if (tiho) red.forEach((f, i) => f.g.position.set(.58, 0, 12.45 - i * .62)); else zvuk.zvonce(); }

/* ================= UNOS ================= */
const tipke = new Set(), palica = { x: 0, y: 0 }; let vuce = null, usao = false;
const zauzet = () => !$('tlocrt').hidden || !$('izjava').hidden;
addEventListener('keydown', e => { if (e.key === 'Escape') { $('tlocrt').hidden = $('izjava').hidden = true; zatvori(); return; } if (!usao || zauzet() || e.ctrlKey || e.metaKey || e.altKey) return; const k = e.code; if (/^Arrow/.test(k)) e.preventDefault(); tipke.add(k); if (e.repeat) return; if (k === 'KeyE') $('bt-radnja').hidden ? 0 : $('bt-radnja').click(); if (k === 'KeyL') $('bt-legenda').hidden ? zatvori() : $('bt-legenda').click(); if (k === 'KeyN') dalje(); if (k === 'KeyM') $('bt-tlocrt').click(); });
addEventListener('keyup', e => tipke.delete(e.code)); addEventListener('blur', () => tipke.clear());
const pl = $('platno');
pl.addEventListener('pointerdown', e => { if (!usao) return; pl.focus({ preventScroll: true }); try { pl.setPointerCapture(e.pointerId); } catch {} vuce = { id: e.pointerId, x: e.clientX, y: e.clientY, d: 0, t: performance.now() }; });
pl.addEventListener('pointermove', e => { if (!vuce || e.pointerId !== vuce.id) return; const a = e.clientX - vuce.x, b = e.clientY - vuce.y; vuce.d += Math.abs(a) + Math.abs(b); vuce.x = e.clientX; vuce.y = e.clientY; if (vuce.d > 6) { const k = (DODIR ? 2.9 : 2.3) / innerHeight; ja.yaw += a * k; ja.pitch = clamp(ja.pitch + b * k, -1.25, 1.1); ja.gleda = performance.now(); } });
const pusta = e => { if (!vuce || e.pointerId !== vuce.id) return; if (vuce.d <= 6 && performance.now() - vuce.t < 450 && e.type === 'pointerup') dodir(e.clientX, e.clientY); vuce = null; }; pl.addEventListener('pointerup', pusta); pl.addEventListener('pointercancel', pusta);
const zraka = new THREE.Raycaster();
function dodir(x, y) { zraka.setFromCamera(new THREE.Vector2(x / innerWidth * 2 - 1, 1 - y / innerHeight * 2), kam); const L = []; for (const k in grupe) if (grupe[k].visible) grupe[k].traverseVisible(o => { if (o.userData.legenda) L.push(o); }); const h = zraka.intersectObjects(L, false)[0]; if (h && h.distance < 7) { const l = LEGENDE.find(q => q.id === h.object.userData.legenda); return h.distance < 2.4 ? otvori(l.id) : idi(l.stop, () => otvori(l.id)); }
  const d = zraka.ray.direction, o = zraka.ray.origin, pod = d.y < -.02 ? -o.y / d.y : 1e9; zraka.far = Math.min(14, pod); const V = []; for (const k in grupe) if (grupe[k].visible) V.push(grupe[k]);
  const p = zraka.intersectObjects(V, true).find(q => q.object.visible && !q.object.userData.legenda && q.point.y > .1); zraka.far = Infinity; let t = p ? p.distance : pod; if (t > 14) return; const ho = Math.hypot(d.x, d.z) || 1, nat = p ? Math.min(.5, t * ho * .9) : 0, X = o.x + d.x * t - d.x / ho * nat, Z = o.z + d.z * t - d.z / ho * nat;
  idi([X, Z, X + (X - ja.x), Z + (Z - ja.z), ja.oko]); if (ja.cilj) ja.cilj.bezPogleda = true; if (ja.put && ja.duljina > 2 * Math.hypot(X - ja.x, Z - ja.z) + 2.5) ja.put = ja.cilj = null; }
{ const p = $('palica'), i = p.firstElementChild; let id = null; const m = e => { const r = p.getBoundingClientRect(); let a = (e.clientX - r.left - r.width / 2) / 42, b = (e.clientY - r.top - r.height / 2) / 42; const l = Math.hypot(a, b); if (l > 1) { a /= l; b /= l; } palica.x = a; palica.y = b; i.style.transform = `translate(${a * 34}px,${b * 34}px)`; }, k = () => { id = null; palica.x = palica.y = 0; i.style.transform = ''; }; p.addEventListener('pointerdown', e => { id = e.pointerId; p.setPointerCapture(id); m(e); }); p.addEventListener('pointermove', e => { if (e.pointerId === id) m(e); }); p.addEventListener('pointerup', k); p.addEventListener('pointercancel', k); }
$('bt-dalje').onclick = dalje; $('bt-zatvori').onclick = zatvori; $('bt-zvuk').onclick = e => { const v = e.target.getAttribute('aria-pressed') === 'true'; zvuk.nijemo(v); e.target.setAttribute('aria-pressed', !v); e.target.textContent = v ? 'Zvuk: ne' : 'Zvuk: da'; };
for (const w of ['tlocrt', 'izjava']) { $(w).querySelector('.x').onclick = () => $(w).hidden = true; $(w).addEventListener('pointerdown', e => { if (e.target === $(w)) $(w).hidden = true; }); }

// tlocrt
{ const B = { P: '#e6e6e3', U: '#2b3a6b', T: '#1557b0', K: '#7d1720', S: '#1a5a41', V: '#8f8e8a', W: '#ffffff', O: '#2a1f2e', H: '#f2c9b8' }, s = $('tlocrt').querySelector('svg'), ns = 'http://www.w3.org/2000/svg', el = (t, a, p) => { const e = document.createElementNS(ns, t); for (const k in a) e.setAttribute(k, a[k]); p.append(e); return e; };
  for (const k in SOBE) { const [a, b, c, d] = SOBE[k].r, g = el('g', { tabindex: 0, role: 'button', 'aria-label': SOBE[k].ime }, s), sv = 'PWHV'.includes(k) ? '#16161a' : '#fff'; el('rect', { x: a + .06, y: b + .06, width: c - a - .12, height: d - b - .12, fill: B[k], stroke: '#16161a', 'stroke-width': .07 }, g); const R0 = SOBE[k].ime.split(' '); R0.forEach((r, i) => el('text', { x: (a + c) / 2, y: (b + d) / 2 + (i - (R0.length - 1) / 2) * 1.05 - .15, fill: sv, 'font-size': .95, 'text-anchor': 'middle', 'font-family': 'Marcellus, serif' }, g).textContent = r); el('text', { x: (a + c) / 2, y: (b + d) / 2 + R0.length * .52 + .72, fill: sv, 'font-size': .68, 'text-anchor': 'middle', opacity: .85 }, g).textContent = Math.round((c - a) * (d - b)) + ' m²'; const f = () => { $('tlocrt').hidden = true; skoci(k); }; g.onclick = f; g.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); f(); } }; }
  for (const [o, p, a, b] of M.doors) o === 'z' ? el('rect', { x: a, y: p - .14, width: b - a, height: .28, fill: '#fff' }, s) : el('rect', { x: p - .14, y: a, width: .28, height: b - a, fill: '#fff' }, s);
  const t = el('path', { d: 'M0-.62 .44.5 0 .24-.44.5Z', fill: '#ff3d14', stroke: '#fff', 'stroke-width': .1 }, s); $('bt-tlocrt').onclick = () => { t.setAttribute('transform', `translate(${ja.x} ${ja.z}) rotate(${-ja.yaw * 180 / Math.PI})`); $('tlocrt').hidden = false; $('tlocrt').querySelector('.x').focus(); }; }

/* ================= SVAKI KADAR ================= */
let prije = performance.now(), put0 = 0, zadKorak = 0, relej = false, ivanaT = 3, laT = 0, prljav = 0, uCrti = false, ledT = 0;
function kretanje(dt) {
  const s = (tipke.has('ArrowRight') ? 1 : 0) - (tipke.has('ArrowLeft') ? 1 : 0); if (s) { ja.yaw -= s * dt * 1.9; }
  let f = (tipke.has('KeyW') || tipke.has('ArrowUp') ? 1 : 0) - (tipke.has('KeyS') || tipke.has('ArrowDown') ? 1 : 0) - palica.y, b = (tipke.has('KeyD') ? 1 : 0) - (tipke.has('KeyA') ? 1 : 0) + palica.x; const l = Math.hypot(f, b);
  if (ja.sjedi) { if (l > .3) ustani(); return; }
  const x0 = ja.x, z0 = ja.z;
  if (l > .08) { ja.put = null; ja.cilj = null; const v = (tipke.has('ShiftLeft') ? 3.6 : 2.3) * Math.min(1, l) / l, c = Math.cos(ja.yaw), n = Math.sin(ja.yaw); [ja.x, ja.z] = guraj(ja.x + (-n * f + c * b) * v * dt, ja.z + (-c * f - n * b) * v * dt); }
  else if (ja.put) { let d = 2.5 * dt * Math.min(1, .35 + ja.duljina); while (d > 0 && ja.put.length) { const [a, q] = ja.put[0], r = Math.hypot(a - ja.x, q - ja.z); if (r <= d) { ja.x = a; ja.z = q; d -= r; ja.put.shift(); } else { ja.x += (a - ja.x) / r * d; ja.z += (q - ja.z) / r * d; d = 0; } }
    const slob = performance.now() - (ja.gleda || 0) > 900; if (ja.put.length) { const [a, q] = ja.put[0], dd = Math.hypot(a - ja.x, q - ja.z), zad = ja.put.length === 1 && dd < 1.3 && !ja.cilj?.bezPogleda; const Y = zad ? smjer(ja.cilj.s) : [Math.atan2(ja.x - a, ja.z - q), 0]; if (slob && (dd > .25 || zad)) okreni(Y, dt * (zad ? 3.2 : 3)); } else ja.put = null; }
  else if (ja.cilj) { const Y = smjer(ja.cilj.s); if (ja.cilj.bezPogleda || performance.now() - (ja.gleda || 0) < 900 || okreni(Y, dt * 4) < .012) { const g = ja.cilj.gotovo; ja.cilj = null; g?.(); } }
  const k = Math.hypot(ja.x - x0, ja.z - z0); put0 += k; if (put0 - zadKorak > .72) { zadKorak = put0; zvuk.sad('korak', .16, .8 + Math.random() * .3); if (prljav > 0) { const g = stope[prljav % 26], str = prljav % 2 ? 1 : -1; prljav--; const a = Math.atan2(x0 - ja.x, z0 - ja.z); g.position.set(ja.x + Math.cos(a) * .09 * str, .007, ja.z - Math.sin(a) * .09 * str); g.rotation.y = a; g.userData.m.opacity = clamp(prljav / 26 + .12, 0, .92); g.visible = true; stope.sobe.add(ja.soba); zapisi('drek', stope.sobe.size > 1 ? `Ugaženo i razneseno kroz ${stope.sobe.size} prostorije.` : 'Ugaženo.'); } }
}
function okreni([y, p], k) { let d = ((y - ja.yaw + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI; const t = 1 - Math.exp(-k); ja.yaw += d * t; ja.pitch += (p - ja.pitch) * t; return Math.abs(d) + Math.abs(p - ja.pitch); }

function dogadaji(dt, T) {
  const s = sobaNa(ja.x, ja.z);
  if (s !== ja.soba || ja.prosla === undefined) { const od = ja.soba; ja.soba = s; $('soba').textContent = SOBE[s].ime; vidljivo(s); if (ja.prosla !== undefined) {
    if (od === 'P' && s === 'U' && !st.usluzen && ja.prosla !== null) { zapisi('red', 'Zaobiđen red. ' + ['Troje ljudi još čeka.', 'Dvoje ljudi još čeka.', 'Jedna osoba još čeka.'][Math.min(2, redIdu)]); usluzi(true); zvuk.sad('kasalj', .35); }
    if (od === 'U' && (s === 'T' || s === 'H') && drek.visible && ja.vidioDrek && !st.zapisi.find(z => z.id === 'drek')) zapisi('drek', 'Viđeno, zaobiđeno, ostavljeno.');
    if (od === 'K' && koncert.sv) { const t = koncert.sv.sat(); if (t < koncert.sv.kraj - 1.5) zapisi('folija', `Dvorana napuštena usred koncerta, u ${clamp(Math.ceil(t / koncert.sv.takt), 1, 16)}. taktu.`); koncert.sv.stani(); koncert.sv = null; koncert.odsvirano = true; }
    if (s === 'O') dosje(); if (otvorena && LEGENDE.find(l => l.id === otvorena).soba !== s) zatvori(); } ja.prosla = s; }
  // red
  if (s === 'P' || redIdu) { const uRedu = ja.x > 1.15 && ja.x < 2.75 && ja.z > 13.6 && ja.z < 17.9; if (!st.usluzen && uRedu) { redSat += dt; if (redSat > 4.2) { redSat = 0; redIdu++; zvuk.sad('korak', .2, .6); if (redIdu === 3) setTimeout(() => usluzi(), 1400); } }
    red.forEach((f, i) => { const p = f.g.position; if (i < redIdu) { const c = [[1.95, 12.75], [.58, 12.45 - i * .62]], q = p.z > 12.8 ? c[0] : c[1], d = Math.hypot(q[0] - p.x, q[1] - p.z); if (d > .03) { const v = Math.min(d, dt * 1.35); p.x += (q[0] - p.x) / d * v; p.z += (q[1] - p.z) / d * v; if (p.z < 13 && f.g.parent !== grupe.U) grupe.U.add(f.g); } else f.g.rotation.y += (.0 - f.g.rotation.y) * Math.min(1, dt * 2); } else { const z = f.z - redIdu * .75; if (p.z > z) p.z = Math.max(z, p.z - dt * .8); } }); }
  // pločnik
  if (s === 'U') { const d = Math.hypot(ja.x - dx, ja.z - dz); if (d < 2.6) ja.vidioDrek = true; if (drek.visible && d < .17 && !prljav && !stope.sobe) { stope.sobe = new Set(); prljav = 26; drek.scale.y = .35; drek.scale.x = drek.scale.z = 1.35; zvuk.sad('vreca', .4, .5); zapisi('drek', 'Ugaženo.'); } }
  // koncert
  if (s === 'K' && !koncert.sv && !koncert.odsvirano && ja.x > 21.3) pocniKoncert();
  if (koncert.sv) { const t = koncert.sv.sat(), ev = koncert.sv.ev; while (koncert.i < ev.length && ev[koncert.i].t <= t) { const e = ev[koncert.i++]; if (e.v === 'org') { const n = Math.round(12 * Math.log2(e.f / 55)) % 16; for (const k of [n, (n + 7) % 16]) svirale[k].amp = 1; } else { horna.userData.a = e.v === 'pod' ? 1.5 : 1; horna.userData.d = e.d; horna.userData.t = t; } } if (t > koncert.sv.kraj) { koncert.sv = null; koncert.odsvirano = true; if (s === 'K') poruka('Hvala što ste ostali do kraja.'); } }
  if (s === 'K') { for (const p of svirale) { p.amp *= Math.exp(-dt * 1.6); p.g.position.x = p.x + Math.sin(T * 90 + p.x * 9) * .0035 * p.amp; } const h = horna.userData, q = koncert.sv ? koncert.sv.sat() - (h.t || -9) : 9, a = q < h.d ? h.a * (1 - q / h.d * .5) : 0; h.v = (h.v || 0) + (a - (h.v || 0)) * Math.min(1, dt * 22); const w = 1 + h.v * (.055 + .035 * Math.sin(T * 120)); h.zv.scale.set(w, 1 + h.v * .05, w); horna.position.x = M.horn[0] + Math.sin(T * 100) * .006 * h.v; }
  // crta na vernisažu
  if (s === 'W') { const a = Math.max(Math.abs(ja.x - 17), Math.abs(ja.z - 16.5)); if (a < .97) { const cm = Math.max(1, Math.round((a - .22) * 100)); ja.crta = Math.min(ja.crta || 999, cm); zapisi('crta', `Prijeđena crta. Do izloška je ostalo ${ja.crta} cm.`); if (!uCrti) { uCrti = true; zvuk.sad('kasalj', .6); } } else if (a > 1.2) uCrti = false; }
  if (grupe.W.visible) for (const g of gosti) { const c = Math.atan2(g.position.x - ja.x, g.position.z - ja.z); let d = ((c - g.rotation.y + Math.PI) % 6.2832 + 6.2832) % 6.2832 - Math.PI; g.rotation.y += clamp(d * 2.2, -1.3, 1.3) * dt; }
  // ispovijed
  if (slusam.da) { slusam.t += dt; const blizu = s === 'O' && Math.hypot(ja.x - 12.1, ja.z - 18) < 1.5, sek = Math.round((performance.now() - slusam.od) / 1000); zapisi('ispovijed', `Prislonjeno uho na tuđu ispovijed, ${sek} s.`); if (!blizu) { slusam.da = false; $('poruka').classList.add('skriveno'); } else if (slusam.t > 2.9) { slusam.t = 0; slusam.n++; if (slusam.n < ISPOVIJED.length) poruka(ISPOVIJED[slusam.n], 2.8); else slusam.da = false; } }
  // žmigavci
  if (grupe.U.visible) { const on = T * 1.45 % 1 < .5; if (on !== relej) { relej = on; zmig.forEach(z => z.visible = on); zmig.sfera.color.set(on ? '#ffb04a' : '#5a2a08'); if (on) zmig.sfera.color.multiplyScalar(3); zvuk.u('zmigavac', 'tik', .5); } laT -= dt; if (laT < 0) { laT = 2.3; zvuk.u('glas', 'la', .8); } ivanaT -= dt; if (ivanaT < 0) { ivanaT = 13 + Math.random() * 7; zvuk.u('ivana', 'ivana', .8); } }
  if (grupe.T.visible && (ledT += dt) > .04) { led.crtaj(ledT); ledT = 0; }
  // zvuk prostora: glas utihne kad ga se gleda
  const g = Math.atan2(ja.x - 1.05, ja.z - 1.05); let gd = Math.abs(((g - ja.yaw + Math.PI) % 6.2832 + 6.2832) % 6.2832 - Math.PI); zvuk.slusaj(ja.x, 1.6, ja.z, ja.yaw, { zmigavac: s === 'U' ? .55 : s === 'P' ? .25 : 0, glas: s === 'U' ? .95 * clamp((gd - .5) / 1.6, 0, 1) : .12 * ('PT'.includes(s)), ivana: s === 'U' ? .8 : s === 'P' ? .35 : s === 'T' ? .2 : 0, telefon: s === 'T' ? .75 : 0, tram: s === 'T' ? .5 : s === 'U' ? .08 : 0, zid1: s === 'V' ? .5 : 0, zid2: s === 'V' ? .5 : 0, gosti: s === 'W' ? (ja.soba === 'W' ? .05 : 0) : 'VO'.includes(s) ? .7 : 0, kabina: s === 'O' ? (slusam.da ? .9 : .22) : 0 });
}
let uiT = 0; function gumbi() {
  if (ja.put || ja.cilj?.s && !ja.cilj.bezPogleda) { $('bt-radnja').hidden = true; $('bt-legenda').hidden = true; return; }
  let r = null, rd = 9; for (const q of RADNJE) { if (q.soba !== ja.soba || !q.kad()) continue; const d = Math.hypot(ja.x - q.uz[0], ja.z - q.uz[1]); if (d < q.d && d < rd) { r = q; rd = d; } } const b = $('bt-radnja'); if (r) { if (b.dataset.r !== r.ime) { b.textContent = r.ime; const k = document.createElement('kbd'); k.textContent = 'E'; b.append(k); b.dataset.r = r.ime; } b.onclick = () => { r.cin(); uiT = 0; pl.focus({ preventScroll: true }); }; } b.hidden = !r;
  let l = null, ld = 1e9; for (const q of LEGENDE) { if (q.soba !== ja.soba || (q.sezona && q.sezona !== st.sezona) || q.id === otvorena) continue; const a = M.anchors[q.id], tocke = [[q.stop[0], q.stop[1], 1.15], a && [a[0], a[2], 1.9]].filter(Boolean); for (const [x, z, d0] of tocke) { const d = Math.hypot(ja.x - x, ja.z - z); if (d > d0) continue; const c = smjer([0, 0, a ? a[0] : q.stop[2], a ? a[2] : q.stop[3], 1.4])[0]; const k = Math.abs(((c - ja.yaw + Math.PI) % 6.2832 + 6.2832) % 6.2832 - Math.PI), w = d + k * 1.2; if (w < ld) { ld = w; l = q; } } }
  const e = $('bt-legenda'); if (l && e.dataset.l !== l.id) { e.textContent = 'Legenda: ' + l.naslov; const k = document.createElement('kbd'); k.textContent = 'L'; e.append(k); e.dataset.l = l.id; e.onclick = () => { otvori(l.id); pl.focus({ preventScroll: true }); }; } e.hidden = !l;
}
function velicina() { const w = innerWidth, h = innerHeight; R.setPixelRatio(Math.min(devicePixelRatio || 1, DODIR ? 1.6 : 2) * kval); R.setSize(w, h, false); kam.aspect = w / h; kam.fov = w > h ? 62 : 76; kam.updateProjectionMatrix(); }
let kval = 1, spori = 0, br = 0; addEventListener('resize', velicina); velicina();
function kadriraj(t) {
  if (!window.__stani) requestAnimationFrame(kadriraj);
  const dt = Math.min(.06, (t - prije) / 1000); const stvarno = t - prije; prije = t;
  if (usao && !zauzet()) { kretanje(dt); dogadaji(dt, t / 1000); if ((uiT -= dt) <= 0) { uiT = .12; gumbi(); } if (ja.soba === 'O' && (br % 90) === 0) dosje(); } else if (!usao) { ja.yaw = (innerWidth > innerHeight ? .74 : .3) + Math.sin(t / 5200) * .035; ja.pitch = .045 + Math.sin(t / 7000) * .012; if (grupe.U.visible) dogadajiTiho(t / 1000); }
  const oko = ja.sjedi ? 1.16 : 1.62; ja.oko += (oko - ja.oko) * Math.min(1, dt * 6); const hod = MIRNO ? 0 : Math.sin(put0 * 8.7) * .011; kam.position.set(ja.x, ja.oko + hod, ja.z); kam.rotation.set(ja.pitch, ja.yaw, 0); R.render(kadar, kam); br++;
  if (!TEST && usao && br > 40) { spori += stvarno > 30 ? 1 : -1; spori = Math.max(0, spori); if (spori > 50 && kval > .55) { kval *= .8; spori = 0; velicina(); } }
}
function dogadajiTiho(T) { const on = T * 1.45 % 1 < .5; zmig.forEach(z => z.visible = on); }
window.muzej = { st, ja, skoci, dalje, sezona, otvori, usluzi, kadar, kam, R, grupe, zapisi, dosje, put, RADNJE, koncert, zvuk, kadriraj, izjava, slike, smjer, get mreza() { return mreza; } };

sezona(1, true); vidljivo('P'); $('traka').hidden = true; $('znak').hidden = true; $('start').hidden = false; $('upute').textContent = DODIR ? 'Povucite prstom za pogled, lijevom palicom hodajte ili dodirnite pod. „Dalje“ vodi od eksponata do eksponata. Najbolje je sa zvukom.' : 'Povucite mišem za pogled, hodajte tipkama WASD ili strelicama, ili kliknite na pod. „Dalje“ vodi od eksponata do eksponata. Najbolje je sa zvukom.';
$('bt-ulaz').onclick = () => { if (usao) return; usao = true; st.pocetak = performance.now(); ja.prosla = undefined; $('ulaz').classList.add('ide'); setTimeout(() => $('ulaz').hidden = true, 650); for (const i of ['soba', 'alati', 'palica', 'dolje']) $(i).classList.remove('skriveno'); pl.focus({ preventScroll: true }); if (!TEST) zvuk.pokreni().catch(() => 0); };
requestAnimationFrame(kadriraj); window.spremno = true;
