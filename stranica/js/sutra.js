// Sutra: ogledalo se otvori po sredini, a iza njega čeka 417 žaruljica.
// U pravom muzeju: poluprozirno staklo na dva krila. Dok je iza njega mrak, staklo je ogledalo; čim se ovdje upali jedna žaruljica, kroz vlastito lice vidi se nova soba. Lančić je običan prekidač, a žaruljice su na upravljaču koji ih pali redom.
import { THREE, V, kam, stisni, MIRNO, DODIR, sobe, ucitaj, predmet, kadSpremna } from './svijet.js';
import { ZARULJE } from './zarulje.js';
import { zvuk } from './zvuk.js';
import { st, ja, sad, scena, glas, poruka, zapisi, izgradi, cekaj } from './muzej.js';

const dalj = (x, y) => Math.hypot(ja.x - x, ja.y - y), meko = t => t * t * (3 - 2 * t);

/* ---------- krila ogledala: crna kao zid, prema sobi „Sutra“ ---------- */
export const vrataO = { cilj: 0, od: 0, blijedi: 0, o: 0, L: null, D: null };
kadSpremna('O', S => { for (const [k, x, s] of [['L', 15.803, 1], ['D', 18.197, -1]]) { const g = vrataO[k] = new THREE.Group(); g.position.copy(V(x, 3.08, 0)); const m = predmet(S, new THREE.BoxGeometry(1.1965, 2.755, .03), '#131215', { svj: .16, h: .55, pro: true }); m.material.opacity = 1; m.material.depthWrite = true; m.position.set(s * .5985, 1.3785, 0); g.add(m); S.grupa.add(g); } });
let ceka = false;
/** Otvara se samo kad je zbor gotov; iz sobe „Sutra“ uvijek */
export async function otvoriO() { if (vrataO.cilj || ceka) return; ceka = true; if (!sobe.L?.spremna) await ucitaj('L'); ceka = false; if (ja.soba !== 'O' && ja.soba !== 'L') return; vrataO.cilj = 1; vrataO.od = sad(); setTimeout(() => zvuk.e('vratatram', { poz: [17, 3, 1.4], g: .35 }), 2600); await cekaj(3.9); izgradi(); }

/* ---------- žaruljice ---------- */
const N = ZARULJE.length, MOJA = N - 1, KRAJ = 10.5, kad = new Float32Array(N), jak = new Float32Array(N); let red = null, sire = 74;
{ const m = ZARULJE[MOJA], d = ZARULJE.map(z => Math.hypot(z[0] - m[0], z[1] - m[1], z[2] - m[2])), M = Math.max(...d); let s = 7; const r = () => (s = s * 16807 % 2147483647) / 2147483647;
  ZARULJE.forEach((z, i) => { const gore = z[2] > 2.45; kad[i] = z[3] === 3 ? 0 : z[3] === 1 ? (gore ? 6.2 : 7.7) + (18.4 - z[0]) / 2.8 * 1.5 + r() * .12 : 1.5 + 4.9 * (d[i] / M) ** 1.3 + r() * .5; jak[i] = z[3] === 1 ? 1 : z[3] === 3 ? 1.15 : .42 + r() * .25; }); red = [...kad].sort((a, b) => a - b); }
const u = { t: { value: -1 }, sad: { value: 0 }, am: { value: 0 }, H: { value: 800 } };
const SVJ = `uniform float t,sad;float jacina(float k,float j,float i){float a=t-k;float on=step(0.,t)*smoothstep(0.,.16,a)*(1.+.7*exp(-max(a,0.)*4.5));on*=1.+.05*sin(sad*(1.3+fract(i*.37)*2.)+i);if(i>${MOJA - .5})on=max(on,(.16+.05*sin(sad*2.1))*(1.-step(0.,t)));return on*j;}`;
kadSpremna('L', S => {
  const g = new THREE.SphereGeometry(.0265, DODIR ? 8 : 12, DODIR ? 6 : 9); g.setAttribute('kad', new THREE.InstancedBufferAttribute(kad, 1)); g.setAttribute('jak', new THREE.InstancedBufferAttribute(jak, 1)); g.setAttribute('br', new THREE.InstancedBufferAttribute(Float32Array.from(ZARULJE, (_, i) => i), 1));
  const m = new THREE.InstancedMesh(g, new THREE.ShaderMaterial({ uniforms: u, vertexShader: `attribute float kad,jak,br;varying float s;varying vec3 n,v;${SVJ}void main(){s=jacina(kad,jak,br);vec4 w=modelViewMatrix*instanceMatrix*vec4(position,1.);n=normalize(normalMatrix*normal);v=normalize(-w.xyz);gl_Position=projectionMatrix*w;}`, fragmentShader: `varying float s;varying vec3 n,v;uniform float am;void main(){float f=max(0.,dot(normalize(n),normalize(v)));vec3 c=mix(vec3(.16,.12,.08),vec3(.05,.035,.022),f)*(.06+am*1.2+.6*min(1.,s));c+=mix(vec3(1.5,.62,.16),vec3(3.6,2.5,1.35),f*f)*s;gl_FragColor=vec4(c,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}` }), N); const M = new THREE.Matrix4(); ZARULJE.forEach(([x, y, z], i) => m.setMatrixAt(i, M.makeTranslation(x, z, -y))); m.frustumCulled = false; S.grupa.add(m);
  // sjaj oko žaruljica
  const p = new THREE.BufferGeometry(); p.setAttribute('position', new THREE.BufferAttribute(new Float32Array(ZARULJE.flatMap(([x, y, z]) => [x, z, -y])), 3)); p.setAttribute('kad', new THREE.BufferAttribute(kad, 1)); p.setAttribute('jak', new THREE.BufferAttribute(jak, 1)); p.setAttribute('br', new THREE.BufferAttribute(Float32Array.from(ZARULJE, (_, i) => i), 1));
  const q = new THREE.Points(p, new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexShader: `attribute float kad,jak,br;varying float s;uniform float H;${SVJ}void main(){s=jacina(kad,jak,br);vec4 w=modelViewMatrix*vec4(position,1.);w.xyz*=1.-.045/max(.1,length(w.xyz));gl_Position=projectionMatrix*w;gl_PointSize=min(300.,(.1+.13*min(s,1.4))*2.*projectionMatrix[1][1]*H*.5/max(.1,-w.z));}`, fragmentShader: `varying float s;void main(){float d=length(gl_PointCoord-.5)*2.;float a=max(0.,1.-d);a=a*a*a;gl_FragColor=vec4(vec3(1.,.5,.15)*a*min(s,1.1)*.34,1.);}` })); q.frustumCulled = false; q.renderOrder = 7; const vel = new THREE.Vector2(); q.onBeforeRender = r => { u.H.value = (r.getRenderTarget()?.height) || r.getDrawingBufferSize(vel).y; }; S.grupa.add(q);
});

/* ---------- lančić ---------- */
export const upaljeno = () => !!st.upaljeno;
export function povuci() {
  if (st.upaljeno) return; st.upaljeno = sad(); glas.v?.stani(); zvuk.e('prekidac', { poz: [17, 1.15, 1.2] }); zvuk.sviraj('sutra', { kanal: 'efekt' });
  zapisi('sutra', 'Upaljena jedna žaruljica. Za početak dosta.'); setTimeout(() => ja.soba === 'L' && !glas.h && scena('sutra', { poz: undefined }), 11500); if (MIRNO) st.upaljeno -= KRAJ;
}
/** svaki kadar */
export function sutraKadar(dt) {
  const v = vrataO, S = sobe.L; if (v.L) {
    if (v.cilj && ja.soba !== 'O' && ja.soba !== 'L') { v.cilj = 0; v.o = v.blijedi = 0; izgradi(); }
    if (v.cilj) { const t = MIRNO ? 9 : sad() - v.od; v.blijedi = meko(stisni(t / 2.4, 0, 1)); v.o = meko(stisni((t - 2.6) / 2.6, 0, 1)); }
    const a = v.o * 2.09; v.L.rotation.y = -a; v.D.rotation.y = a; for (const g of [v.L, v.D]) { const m = g.children[0].material; m.opacity = 1 - .9 * v.blijedi * (1 - stisni(v.o * 1.6, 0, 1)); m.depthWrite = m.opacity > .99; }
  }
  // uspravan ekran: pogled se raširi da oba retka stanu
  if (innerWidth < innerHeight) { const c = ja.soba === 'L' ? 97 : 74; sire += (c - sire) * Math.min(1, dt * 1.6); if (Math.abs(kam.fov - sire) > .05) { kam.fov = sire; kam.updateProjectionMatrix(); } }
  if (!S?.spremna) return; u.sad.value = sad() % 1000; const t = st.upaljeno ? sad() - st.upaljeno : -1; u.t.value = t;
  let n = 0; if (t >= KRAJ) n = 1; else if (t >= 0) { let a = 0, b = N; while (a < b) { const c = (a + b) >> 1; if (red[c] < t) a = c + 1; else b = c; } n = a / N; }
  const c = t < 0 ? (ja.soba === 'O' ? .008 : ja.soba === 'L' ? .03 : .5) : .07 + .93 * n; if (ja.soba === 'O' && !v.cilj) S.grupa.visible = false; u.am.value = S.uSoba.value;
  // kad se pale slova, pogled se sam digne, osim ako ga posjetitelj vodi drugamo
  if (t > 4.6 && t < 9 && ja.soba === 'L' && !st.sjedi) { if (v.pog === undefined) v.pog = ja.pitch; if (Math.abs(ja.pitch - v.pog) < .004) { ja.pitch += (.27 - ja.pitch) * Math.min(1, dt * .9); v.pog = ja.pitch; } }
  S.uSoba.value += (c - S.uSoba.value) * Math.min(1, dt * 5); if (t < 0 && ja.soba === 'O' && !v.cilj) S.uSoba.value = .008;
  const l = S.cvor.lancic; if (l) l.position.y = (l.userData.y0 ??= l.position.y) - (t >= 0 && t < .5 ? Math.sin(t / .5 * Math.PI) * .05 : 0);
  if (!st.upaljeno && ja.soba === 'L' && !st.reklo && dalj(17, 2.2) < .9) { st.reklo = true; if (!glas.v) poruka('Povucite lančić.', 3); }
}
