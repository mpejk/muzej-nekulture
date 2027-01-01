// Provjera: node obilazak.mjs ruta|zamke [sezona]
import fs from 'fs';import {otvori} from './snimi.mjs';const nacin=process.argv[2]||'ruta',sez=+process.argv[3]||1,out='/tmp/sn/r'+sez;fs.mkdirSync(out,{recursive:true});
const {b,p}=await otvori();
await p.evaluate(async sez=>{const m=window.muzej;document.getElementById('bt-ulaz').click();window.__stani=1;await new Promise(r=>setTimeout(r,600));document.getElementById('ulaz').hidden=true;if(sez>1)m.sezona(sez,true);
  window.T0=performance.now();window.pravi=m.R.render.bind(m.R);m.R.render=()=>{};
  // simulacija bez crtanja; vraća broj sekundi
  window.sim=(uvjet,max=60)=>{let t=0;while(t<max&&!uvjet()){window.T0+=50;m.kadriraj(window.T0);t+=.05;}return t<max?+t.toFixed(1):-1;};
  window.hodaj=(x,z)=>{const q=m.put(m.ja.x,m.ja.z,x,z);if(!q)return 'NEMA PUTA';m.ja.put=q;m.ja.cilj={s:[x,z,x,z-1,1.6],bezPogleda:true};m.ja.duljina=9;return sim(()=>!m.ja.put,60);};},sez);
if(nacin==='ruta'){for(let i=0;i<22;i++){const r=await p.evaluate(()=>{const m=window.muzej;m.dalje();const c=m.ja.cilj&&[...m.ja.cilj.s];const t=sim(()=>!m.ja.cilj&&!m.ja.put,90);sim(()=>false,.6);return {t,soba:m.ja.soba,x:+m.ja.x.toFixed(2),z:+m.ja.z.toFixed(2),odmak:c&&+Math.hypot(m.ja.x-c[0],m.ja.z-c[1]).toFixed(2),naslov:document.querySelector('#legenda h2')?.textContent,skr:document.getElementById('legenda').className};});
    await p.evaluate(()=>{const m=window.muzej;m.R.render=window.pravi;window.T0+=16;m.kadriraj(window.T0);m.R.render=()=>{};});await p.waitForTimeout(350);await p.screenshot({path:`${out}/${String(i).padStart(2,'0')}.png`});console.log(i,JSON.stringify(r));}
  console.log(await p.evaluate(()=>JSON.stringify(window.muzej.st.zapisi)));}
if(nacin==='zamke'){const r=await p.evaluate(async()=>{const m=window.muzej,R={},Z=()=>m.st.zapisi.map(z=>z.id+': '+z.tekst),cist=()=>{m.st.zapisi.length=0;};
  const gumb=()=>document.getElementById('bt-radnja').hidden?null:document.getElementById('bt-radnja').textContent;
  // pristojan posjetitelj: čeka red, ne gazi, odsluša, ne sjeda, ne prelazi crtu, ne prisluškuje
  R.doRepa=hodaj(2,17);R.cekanje=sim(()=>m.st.usluzen,60);await new Promise(r=>setTimeout(r,1600));sim(()=>m.st.usluzen,5);R.usluzen=m.st.usluzen;
  // lažni sat koncerta da se ne čeka u stvarnom vremenu
  const pk=m.zvuk.svirajKoncert;m.zvuk.svirajKoncert=()=>{const q=m.zvuk.partitura(),t0=window.T0;return {...q,sat:()=>(window.T0-t0)/1000,glasno(){},stani(){}};};
  R.ulica=hodaj(5.9,12);R.red=Z();R.glas=hodaj(3.3,3.1);R.tram=hodaj(14,3);R.ulicaZapis=Z();
  R.koncertDo=hodaj(24.9,6.1);R.koncert=sim(()=>m.koncert.odsvirano,80);R.poslijeKoncerta=Z();
  R.vecera=hodaj(26.2,8.3);R.H=hodaj(10,10.2);R.V=hodaj(22.5,14.5);R.W=hodaj(18.1,15.3);R.W2=hodaj(15,18.5);R.O=hodaj(11,15.7);R.og=hodaj(9.3,15.4);sim(()=>false,.5);R.gumbOgledalo=gumb();R.pristojan=Z();
  m.izjava();R.dosjeCist=document.querySelector('#izjava ol').innerText;document.getElementById('izjava').hidden=true;cist();
  // zamke redom
  m.ja.x=17.9;m.ja.z=16.5;sim(()=>false,.3);R.crta=Z();cist();
  hodaj(12.1,16.8);sim(()=>false,.3);R.gumbIspovijed=gumb();document.getElementById('bt-radnja').click();await new Promise(r=>setTimeout(r,1100));sim(()=>false,9);R.ispovijed=Z();cist();hodaj(9,15.5);cist();
  hodaj(15.75,3.1);sim(()=>false,.3);R.gumbMjesto=gumb();document.getElementById('bt-radnja').click();await new Promise(r=>setTimeout(r,1100));sim(()=>false,.5);document.getElementById('bt-radnja').click();sim(()=>false,.3);R.mjesto=Z();cist();
  return R;});for(const k in r)console.log(k,JSON.stringify(r[k]));
  await p.evaluate(()=>{const m=window.muzej;m.zapisi('red','Zaobiđen red. Troje ljudi još čeka.');m.zapisi('folija','Dvorana napuštena usred koncerta, u 3. taktu.');['auto','oni','folija'].forEach(i=>m.otvori(i));m.izjava();});await p.waitForTimeout(300);await p.screenshot({path:'/tmp/sn/izjava.png'});
  const t=await p.evaluate(async()=>{const m=window.muzej,g=[...document.querySelectorAll('#izjava .g button')];const ime=g.map(x=>x.textContent);g[1]?.click();await new Promise(r=>setTimeout(r,500));document.getElementById('izjava').hidden=true;return {ime,potpis:m.st.potpis};});console.log('potpis',JSON.stringify(t));
  await p.evaluate(()=>{const m=window.muzej;m.ja.x=4.9;m.ja.z=17.9;const s=m.smjer([0,0,0,16.6,2.3]);m.ja.yaw=s[0];m.ja.pitch=s[1];m.R.render=window.pravi;window.T0+=16;m.kadriraj(window.T0);document.getElementById('legenda').classList.add('skriveno');});await p.waitForTimeout(400);await p.screenshot({path:'/tmp/sn/potpisano.png'});
  await p.evaluate(()=>document.getElementById('bt-tlocrt').click());await p.waitForTimeout(200);await p.screenshot({path:'/tmp/sn/tlocrt.png'});}
await b.close();
