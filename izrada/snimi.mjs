// Snimanje kadrova za provjeru: node snimi.mjs izlaz-mapa ime:x,z,cx,cz,cy[,sezona] ...
import fs from 'fs';import {createRequire} from 'module';const {chromium}=createRequire('/')('playwright');
const [,,out,...K]=process.argv;const W=+process.env.W||1200,H=+process.env.H||720,DPR=+process.env.DPR||1;if(process.argv[1].endsWith('snimi.mjs')&&out)fs.mkdirSync(out,{recursive:true});
const S=process.env.FONT||'node_modules/',T={html:'text/html',js:'text/javascript',json:'application/json',png:'image/png',css:'text/css',woff2:'font/woff2'};
export async function otvori(){const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const c=await b.newContext({viewport:{width:W,height:H},deviceScaleFactor:DPR,hasTouch:!!process.env.TOUCH,isMobile:!!process.env.TOUCH});const p=await c.newPage();
  p.on('pageerror',e=>console.log('GREŠKA',e.message));p.on('console',m=>{if(['error','warning'].includes(m.type())&&!/GPU stall|swiftshader|GL Driver/i.test(m.text()))console.log(m.type(),m.text().slice(0,900));});
  await p.route('**/*',r=>{const u=new URL(r.request().url());const f=(path,t)=>r.fulfill({path,contentType:t||T[path.split('.').pop()]});
    if(u.host==='m')return f('../stranica'+(u.pathname==='/'?'/index.html':u.pathname));if(u.host==='cdn.jsdelivr.net')return f('node_modules/three/'+u.pathname.split('three@0.180.0/')[1],T.js);
    if(u.host==='fonts.googleapis.com')return r.fulfill({contentType:T.css,body:[['Marcellus','@fontsource/marcellus/files/marcellus-','400',400],...[400].map(w=>['Hanken Grotesk','@fontsource-variable/hanken-grotesk/files/hanken-grotesk-','wght','100 900'])].flatMap(([n,q,s,w])=>['latin','latin-ext'].map(l=>`@font-face{font-family:"${n}";font-weight:${w};src:url(http://font/${q}${l}-${s}-normal.woff2);${l==='latin-ext'?'unicode-range:U+0100-02BA,U+1E00-1E9F':'unicode-range:U+0000-00FF,U+2000-206F'}}`)).join('')});
    if(u.host==='font')return r.fulfill({path:S+u.pathname.slice(1),contentType:T.woff2,headers:{'access-control-allow-origin':'*'}});return r.abort();});
  if(!process.env.STVARNO)await p.addInitScript(()=>{window.__test=1;});await p.goto('http://m/');await p.waitForFunction('window.spremno',{timeout:50000});return {b,p};}
if(process.argv[1].endsWith('snimi.mjs')&&K.length){console.time('učitano');const {b,p}=await otvori();console.timeEnd('učitano');
  for(const k of K){const [n,q]=k.split(':');if(n==='start'){await p.screenshot({path:`${out}/start.png`});continue;}const a=q.split(',').map(Number);
    await p.evaluate(async a=>{const m=window.muzej;if(!window.__u){document.getElementById('bt-ulaz').click();window.__u=1;document.getElementById('ulaz').hidden=true;window.__stani=1;await new Promise(r=>setTimeout(r,80));document.querySelectorAll('.hud,#palica,#poruka').forEach(e=>e.style.display='none');}
      if(a[5])m.sezona(a[5],true);m.ja.put=m.ja.cilj=null;m.ja.x=a[0];m.ja.z=a[1];const s=m.smjer(a);m.ja.yaw=s[0];m.ja.pitch=s[1];window.__t=(window.__t||performance.now())+3000;for(let i=0;i<2;i++)m.kadriraj(window.__t+=16);document.getElementById('legenda').classList.add('skriveno');},a);
    await p.screenshot({path:`${out}/${n}.png`});}
  console.log('draw',await p.evaluate(()=>JSON.stringify(window.muzej.R.info.render)),await p.evaluate(()=>JSON.stringify(window.muzej.st.zapisi)));await b.close();}
