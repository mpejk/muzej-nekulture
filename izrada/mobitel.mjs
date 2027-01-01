import {otvori} from './snimi.mjs';const {b,p}=await otvori();const o='/tmp/sn2/mob';
await p.screenshot({path:o+'0.png'});await p.tap('#bt-ulaz');await p.evaluate(()=>{window.__stani=1;});await p.waitForTimeout(900);
const kad=async(n,x,z,c,leg)=>{await p.evaluate(([x,z,c,leg])=>{const m=window.muzej;m.ja.put=m.ja.cilj=null;m.ja.x=x;m.ja.z=z;const s=m.smjer([0,0,...c]);m.ja.yaw=s[0];m.ja.pitch=s[1];window.__t=(window.__t||performance.now())+500;for(let i=0;i<4;i++)m.kadriraj(window.__t+=60);if(leg)m.otvori(leg);},[x,z,c,leg]);await p.waitForTimeout(350);await p.screenshot({path:o+n+'.png'});};
await kad(1,5.9,12.2,[2.9,8.5,.9],'auto');await kad(2,9.3,15.45,[7.1,15.6,1.45]);await p.evaluate(()=>{document.getElementById('legenda').classList.add('skriveno');window.muzej.izjava();});await p.waitForTimeout(300);await p.screenshot({path:o+'3.png'});
await p.evaluate(()=>{document.getElementById('izjava').hidden=true;document.getElementById('bt-tlocrt').click();});await p.waitForTimeout(300);await p.screenshot({path:o+'4.png'});
const pre=await p.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]);console.log('širina',pre);await b.close();
