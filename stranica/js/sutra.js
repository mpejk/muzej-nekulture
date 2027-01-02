// Zadnja soba: 417 žarulja, sve upaljene od ulaska. Lančić ih ugasi i ponovno upali redom.
// U pravom muzeju: lančić je običan prekidač, a žarulje su na upravljaču koji ih pali redom.
import { THREE, V, kam, MIRNO, DODIR, sobe, kadSpremna } from './svijet.js';
import { ZARULJE } from './zarulje.js';
import { zvuk } from './zvuk.js';
import { ja, sad, glas, zapisi } from './muzej.js';

/* ---------- žarulje ---------- */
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
let val = -1e3; export const valTece = () => sad() - val < KRAJ;
let glz = null, stanka = 0, tise = false, spremna = false;
function sviraj() { glz?.stani(.15); tise = false; glz = zvuk.sviraj('sutra', { kanal: 'efekt', kraj() { glz = null; stanka = sad() + 3; } }); }
/** Glazba kreće od ulaska, stiša se dok netko govori i polako nestane kad se izađe */
function glazba() { if (ja.soba !== 'L') { if (ja.soba === 'O' && !spremna) { spremna = true; zvuk.pripremi('sutra'); } if (glz) { glz.stani(2.2); glz = null; zvuk.otpusti('sutra'); spremna = false; } stanka = 0; return; } if (!glz && sad() > stanka) sviraj(); const g = !!(glas.h || glas.v); if (glz?.g && g !== tise) { tise = g; glz.glasnoca(g ? .38 : 1, .35); } }
export function povuci() { if (valTece()) return; glas.v?.stani(); zvuk.e('prekidac', { poz: [17, 1.15, 1.2] }); sviraj(); zapisi('sutra'); val = sad() - (MIRNO ? KRAJ : 0); }
/** svaki kadar */
export function sutraKadar(dt) {
  glazba();
  // uspravan ekran: pogled se raširi da oba retka slova stanu
  if (innerWidth < innerHeight) { const c = ja.soba === 'L' ? 97 : 74; sire += (c - sire) * Math.min(1, dt * 1.6); if (Math.abs(kam.fov - sire) > .05) { kam.fov = sire; kam.updateProjectionMatrix(); } }
  const S = sobe.L; if (!S?.spremna) return; const t = sad() - val; u.sad.value = sad() % 1000; u.t.value = Math.min(t, 1e3);
  let n = 1; if (t < KRAJ) { let a = 0, b = N; while (a < b) { const c = (a + b) >> 1; if (red[c] < t) a = c + 1; else b = c; } n = a / N; }
  S.uSoba.value += (.07 + .93 * n - S.uSoba.value) * Math.min(1, dt * 5); u.am.value = S.uSoba.value;
  const l = S.cvor.lancic; if (l) l.position.y = (l.userData.y0 ??= l.position.y) - (t < .5 ? Math.sin(t / .5 * Math.PI) * .05 : 0);
}
