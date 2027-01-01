// Proračun svjetla unaprijed: izravno svjetlo s mekim sjenama i tri odbijanja.
import {Worker,isMainThread,parentPort,workerData} from 'worker_threads';
import fs from 'fs';import {PNG} from 'pngjs';
import {MeshBVH} from 'three-mesh-bvh';
import {WORLD as W,MAT} from './svijet.mjs';import {THREE,figure,dropping} from './lib.mjs';import {SOBE} from '../stranica/js/postav.js';
const PI=Math.PI,FAST=+process.env.FAST||0,DEF=new URL('../stranica/',import.meta.url).pathname;
const lin=h=>{const c=new THREE.Color(h);return [c.r,c.g,c.b];};
const alb=Object.fromEntries(Object.entries(MAT).map(([k,m])=>[k,lin(m[0]).map(v=>v*(m[2]?.75:1))]));
const L3=a=>Math.hypot(...a);

/* stavke: svaka (panel ili mreža) dobiva svoj raspon u nizu svjetla; u sobi H sve stalno postoji u tri inačice */
const items=[];let off=0;
const vars=o=>o.room==='H'?(o.season?[o.season]:[1,2,3]):[1];
for(const p of W.panels){const nu=Math.max(2,Math.ceil(L3(p.u)/p.res)),nv=Math.max(2,Math.ceil(L3(p.v)/p.res));for(const v of vars(p)){items.push({t:'p',p,v,nu,nv,n:nu*nv,off});off+=nu*nv;}}
for(const s of W.statics){const n=s.g.attributes.position.count;for(const v of vars(s)){items.push({t:'s',s,v,n,off});off+=n;}}
const probes=[];for(const p of W.probes)for(const v of p.id==='H'?[1,2,3]:[1]){probes.push({...p,v,off});off+=6;}
const TOTAL=off;

function soups(){const out={};for(const v of[1,2,3]){const P=[],alb_=[],lid=[],kind=[],uv=[];
  for(const it of items){const o=it.p||it.s;if(o.room==='H'?it.v!==v:false)continue;if(o.noshadow)continue;
    if(it.t==='p'){const {o:a,u,v:w}=o,q=[[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]];for(const [s,t] of q){P.push(a[0]+u[0]*s+w[0]*t,a[1]+u[1]*s+w[1]*t,a[2]+u[2]*s+w[2]*t);uv.push(s,t);lid.push(items.indexOf(it));}kind.push(1,1);}
    else{const a=o.g.attributes.position.array,ix=o.g.index.array;const k=o.em?3:2;for(let i=0;i<ix.length;i++){const j=ix[i];P.push(a[j*3],a[j*3+1],a[j*3+2]);uv.push(j,0);lid.push(items.indexOf(it));}for(let i=0;i<ix.length/3;i++)kind.push(k);}}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(P),3));
  out[v]={bvh:new MeshBVH(g,{indirect:true,maxLeafTris:6}),P:g.attributes.position.array,lid:Int32Array.from(lid),uv:Float32Array.from(uv),kind:Uint8Array.from(kind)};}
  return out;}

if(!isMainThread){
  const {dir,ind,id,nw}=workerData,D=new Float32Array(dir),G=new Float32Array(ind);const _ix=new Map(items.map((i,k)=>[i,k]));items.indexOf=i=>_ix.get(i);
  const SP=soups(),ray=new THREE.Ray(),o=ray.origin,d=ray.direction;
  const halton=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b);}return r;};
  const H2=[];for(let i=0;i<512;i++)H2.push([halton(i+1,2),halton(i+1,3)]);
  let seed=1+id*7919;const rnd=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296;};
  const near={};for(const k in SOBE)near[k]=k+' '+SOBE[k].susjedi;
  const Lrun=W.lights.map(l=>{const c=lin(l.c&&typeof l.c==='string'?l.c:l.col);const m={...l,C:c};
    if(l.k==='spot'){const dd=[l.t[0]-l.p[0],l.t[1]-l.p[1],l.t[2]-l.p[2]],n=L3(dd);m.d=dd.map(v=>v/n);m.I=l.e*n*n;m.co=Math.cos(l.ang);m.ci=Math.cos(l.ang*(1-l.pen));}
    if(l.k==='rect'){const u=l.u,v=l.v,n=l.dir||[0,-1,0];m.n=n;m.A=4*L3(u)*L3(v);m.N=l.n?l.n*1.5|0:22;}return m;});
  const blocked=(sp,far)=>!!sp.bvh.raycastFirst(ray,THREE.DoubleSide,0,far);
  const e=[0,0,0];
  function direct(px,py,pz,nx,ny,nz,room,v){e[0]=e[1]=e[2]=0;const sp=SP[room==='H'?v:1];
    for(const l of Lrun){if(l.season&&l.season!==v)continue;let ok=0;for(const r of l.rooms)if(near[room].includes(r)){ok=1;break;}if(!ok)continue;
      if(l.k==='rect'){const N=FAST?4:l.N,r0=rnd(),r1=rnd();let s=0;for(let i=0;i<N;i++){let a=(H2[i][0]+r0)%1*2-1,b=((i+.5)/N+r1/N)%1*2-1;if(l.v[2]<l.u[0]){const t=a;a=b;b=t;}
          const x=l.c instanceof Array?l.c:0,lx=x[0]+l.u[0]*a+l.v[0]*b-px,ly=x[1]+l.u[1]*a+l.v[1]*b-py,lz=x[2]+l.u[2]*a+l.v[2]*b-pz,q=lx*lx+ly*ly+lz*lz,ds=Math.sqrt(q),c=(lx*nx+ly*ny+lz*nz)/ds,c2=-(lx*l.n[0]+ly*l.n[1]+lz*l.n[2])/ds;
          if(c<=0||c2<=0)continue;const w=l.e*l.A*c*c2/(Math.max(q,.02)*PI*N);if(w*N<.002)continue;o.set(px,py,pz);d.set(lx/ds,ly/ds,lz/ds);if(!blocked(sp,ds-.01))s+=w;}
        for(let k=0;k<3;k++)e[k]+=s*l.C[k];continue;}
      const N=l.r>.1?6:3;let lx=l.p[0]-px,ly=l.p[1]-py,lz=l.p[2]-pz,q=lx*lx+ly*ly+lz*lz,ds=Math.sqrt(q);const c=(lx*nx+ly*ny+lz*nz)/ds;if(c<=0)continue;
      let w=(l.k==='spot'?l.I:l.e)*c/Math.max(q,.03);if(l.k==='spot'){const a=-(lx*l.d[0]+ly*l.d[1]+lz*l.d[2])/ds;if(a<=l.co)continue;const t=Math.min(1,(a-l.co)/(l.ci-l.co));w*=t*t*(3-2*t);}
      if(w<.002)continue;let s=0;for(let i=0;i<N;i++){const jx=lx+(rnd()-.5)*2*l.r,jy=ly+(rnd()-.5)*2*l.r,jz=lz+(rnd()-.5)*2*l.r,dd=Math.sqrt(jx*jx+jy*jy+jz*jz);o.set(px,py,pz);d.set(jx/dd,jy/dd,jz/dd);if(!blocked(sp,dd-.07-l.r*.5*(l.k==='ball')))s++;}
      w*=s/N;for(let k=0;k<3;k++)e[k]+=w*l.C[k];}
    return e;}
  const g3=[0,0,0];let E; // zračenje iz prošlog kruga
  function look(sp,h,dx,dy,dz,out){const f=h.faceIndex,k=sp.kind[f];if(k===3)return;const a=f*3,it=items[sp.lid[a]],P=sp.P;
    const ax=P[a*3],ay=P[a*3+1],az=P[a*3+2],ux=P[a*3+3]-ax,uy=P[a*3+4]-ay,uz=P[a*3+5]-az,vx=P[a*3+6]-ax,vy=P[a*3+7]-ay,vz=P[a*3+8]-az,wx=h.point.x-ax,wy=h.point.y-ay,wz=h.point.z-az;
    const uu=ux*ux+uy*uy+uz*uz,uv=ux*vx+uy*vy+uz*vz,vv=vx*vx+vy*vy+vz*vz,wu=wx*ux+wy*uy+wz*uz,wv=wx*vx+wy*vy+wz*vz,D0=uv*uv-uu*vv;if(!D0)return;const s=Math.min(1,Math.max(0,(uv*wv-vv*wu)/D0)),t=Math.min(1-s,Math.max(0,(uv*wu-uu*wv)/D0));
    if(k===1){const nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;if(nx*dx+ny*dy+nz*dz>0)return;const U=sp.uv,q=(1-s-t),x=U[a*2]*q+U[a*2+2]*s+U[a*2+4]*t,y=U[a*2+1]*q+U[a*2+3]*s+U[a*2+5]*t;
      const fx=Math.min(it.nu-1.001,Math.max(0,x*it.nu-.5)),fy=Math.min(it.nv-1.001,Math.max(0,y*it.nv-.5)),ix=fx|0,iy=fy|0,tx=fx-ix,ty=fy-iy,b=(it.off+iy*it.nu+ix)*3,c=b+it.nu*3,A=alb[it.p.mat];
      for(let j=0;j<3;j++)out[j]+=A[j]*((E[b+j]*(1-tx)+E[b+3+j]*tx)*(1-ty)+(E[c+j]*(1-tx)+E[c+3+j]*tx)*ty);}
    else{const U=sp.uv,i0=(it.off+U[a*2])*3,i1=(it.off+U[a*2+2])*3,i2=(it.off+U[a*2+4])*3,A=alb[it.s.mat]||[.5,.5,.5],q=1-s-t;for(let j=0;j<3;j++)out[j]+=A[j]*(E[i0+j]*q+E[i1+j]*s+E[i2+j]*t);}}
  function gather(px,py,pz,nx,ny,nz,room,v,N){g3[0]=g3[1]=g3[2]=0;const sp=SP[room==='H'?v:1];let tx,ty,tz;if(Math.abs(ny)<.9){tx=nz;ty=0;tz=-nx;}else{tx=0;ty=-nz;tz=ny;}let l=Math.hypot(tx,ty,tz);tx/=l;ty/=l;tz/=l;const bx=ny*tz-nz*ty,by=nz*tx-nx*tz,bz=nx*ty-ny*tx;
    const r0=rnd(),r1=rnd();for(let i=0;i<N;i++){const a=2*PI*((H2[i][0]+r0)%1),q=(i+r1)/N,r=Math.sqrt(q),z=Math.sqrt(1-q),x=Math.cos(a)*r,y=Math.sin(a)*r;const dx=tx*x+bx*y+nx*z,dy=ty*x+by*y+ny*z,dz=tz*x+bz*y+nz*z;
      o.set(px,py,pz);d.set(dx,dy,dz);const h=sp.bvh.raycastFirst(ray,THREE.DoubleSide,0,40);if(h)look(sp,h,dx,dy,dz,g3);}
    for(let k=0;k<3;k++)g3[k]/=N;return g3;}
  function* pts(){let c=0;for(const it of items){if(it.t==='p'){const {o:a,u,v:w}=it.p;let nx=u[1]*w[2]-u[2]*w[1],ny=u[2]*w[0]-u[0]*w[2],nz=u[0]*w[1]-u[1]*w[0];const l=Math.hypot(nx,ny,nz);nx/=l;ny/=l;nz/=l;
      for(let j=0;j<it.nv;j++){if((c++)%nw!==id)continue;for(let i=0;i<it.nu;i++){const s=(i+.5)/it.nu,t=(j+.5)/it.nv;yield [it.off+j*it.nu+i,a[0]+u[0]*s+w[0]*t+nx*.005,a[1]+u[1]*s+w[1]*t+ny*.005,a[2]+u[2]*s+w[2]*t+nz*.005,nx,ny,nz,it.p.room,it.v,0];}}}
    else if(!it.s.em&&!0){const p=it.s.g.attributes.position.array,n=it.s.g.attributes.normal.array;for(let i=0;i<it.n;i++){if((i>>6)%nw!==id)continue;const nx=n[i*3],ny=n[i*3+1],nz=n[i*3+2];yield [it.off+i,p[i*3]+nx*.009,p[i*3+1]+ny*.009,p[i*3+2]+nz*.009,nx,ny,nz,it.s.room,it.v,it.s.mat==='platno'||it.s.mat==='barsun'||it.s.dbl||it.s.mat==='zastor'];}}}
    if(id===0)for(const p of probes){const N=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]];for(let i=0;i<6;i++)yield [p.off+i,...p.p,...N[i],p.id,p.v,0];}}
  const A=[...pts()];
  parentPort.on('message',({job,N,src})=>{const O=job==='dir'?D:new Float32Array(src);if(job!=='dir'){E=new Float32Array(TOTAL*3);const pv=new Float32Array(src);for(let i=0;i<E.length;i++)E[i]=D[i]+pv[i];}
    const dst=job==='dir'?D:new Float32Array(workerData.out);
    for(const q of A){let r;if(job==='dir'){r=[...direct(...q.slice(1,9))];if(q[9]){const b=direct(q[1]-q[4]*.02,q[2]-q[5]*.02,q[3]-q[6]*.02,-q[4],-q[5],-q[6],q[7],q[8]);if(b[0]+b[1]>r[0]+r[1])r=[...b];}}
      else{r=[...gather(...q.slice(1,9),N)];if(q[9]){const b=gather(q[1]-q[4]*.02,q[2]-q[5]*.02,q[3]-q[6]*.02,-q[4],-q[5],-q[6],q[7],q[8],N);if(b[0]+b[1]>r[0]+r[1])r=[...b];}}
      dst[q[0]*3]=r[0];dst[q[0]*3+1]=r[1];dst[q[0]*3+2]=r[2];}
    parentPort.postMessage('ok');});
  parentPort.postMessage('spreman');
}else{
  const SB=()=>new SharedArrayBuffer(TOTAL*12),dir=SB(),ind=SB(),out=SB(),nw=4;console.log('točaka',TOTAL);console.time('ukupno');
  const ws=[];for(let i=0;i<nw;i++)ws.push(new Worker(new URL(import.meta.url),{workerData:{dir,ind,out,id:i,nw},resourceLimits:{maxOldGenerationSizeMb:4000}}));
  const wait=()=>Promise.all(ws.map(w=>new Promise((r,x)=>{w.once('message',r);w.once('error',x);})));await wait();
  const run=async m=>{console.time(m.job+m.N);const p=wait();ws.forEach(w=>w.postMessage(m));await p;console.timeEnd(m.job+m.N);};
  const I=new Float32Array(ind),O=new Float32Array(out),D=new Float32Array(dir);
  await run({job:'dir',N:0});for(const N of FAST?[24,32]:[48,64,220]){await run({job:'ind',N,src:ind});I.set(O);}
  for(const w of ws)w.terminate();
  // zaglađivanje na plohama
  const blur=(A,it,r,s)=>{const {nu,nv,off}=it;if(nu<5||nv<5)return;const t=new Float32Array(nu*nv*3);for(const ax of[0,1]){for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){let w=0,a=0,b=0,c=0;for(let k=-r;k<=r;k++){const x=ax?i:i+k,y=ax?j+k:j;if(x<0||y<0||x>=nu||y>=nv)continue;const g=Math.exp(-k*k/(2*s*s)),q=(off+y*nu+x)*3;w+=g;a+=A[q]*g;b+=A[q+1]*g;c+=A[q+2]*g;}const q=(j*nu+i)*3;t[q]=a/w;t[q+1]=b/w;t[q+2]=c/w;}A.set(t,off*3);}};
  for(const it of items)if(it.t==='p'){blur(I,it,FAST?4:3,FAST?2.2:1.5);blur(D,it,2,.8);}
  const F=new Float32Array(TOTAL*3);for(let i=0;i<F.length;i++)F[i]=D[i]+I[i];
  console.timeEnd('ukupno');
  /* ---------- pakiranje ---------- */
  const RANGE=4,enc=v=>Math.round(Math.sqrt(Math.min(1,Math.max(0,v)/RANGE))*255);
  const ps=items.filter(i=>i.t==='p').sort((a,b)=>b.nv-a.nv||b.nu-a.nu),AW=1024;let x=0,y=0,rh=0;for(const it of ps){if(it.nu+2>AW)throw 'preširoko';if(x+it.nu+2>AW){x=0;y+=rh;rh=0;}it.ax=x+1;it.ay=y+1;x+=it.nu+2;rh=Math.max(rh,it.nv+2);}const AH=Math.ceil((y+rh)/4)*4;
  const png=new PNG({width:AW,height:AH,colorType:2});png.data.fill(255);
  for(const it of ps)for(let j=-1;j<=it.nv;j++)for(let i=-1;i<=it.nu;i++){const a=Math.min(it.nu-1,Math.max(0,i)),b=Math.min(it.nv-1,Math.max(0,j)),q=(it.off+b*it.nu+a)*3,r=((it.ay+j)*AW+it.ax+i)*4;for(let k=0;k<3;k++)png.data[r+k]=enc(F[q+k]);}
  fs.writeFileSync(DEF+'data/svjetlo.png',PNG.sync.write(png,{colorType:2,deflateLevel:9}));
  // mreže
  const chunks=[];let bo=0;const put=b=>{const u=new Uint8Array(b.buffer,b.byteOffset,b.byteLength);const pad=(4-u.length%4)%4;chunks.push(u,new Uint8Array(pad));const o=bo;bo+=u.length+pad;return o;};
  const quant=P=>{const mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];for(let i=0;i<P.length;i++){mn[i%3]=Math.min(mn[i%3],P[i]);mx[i%3]=Math.max(mx[i%3],P[i]);}const sc=Math.max(mx[0]-mn[0],mx[1]-mn[1],mx[2]-mn[2])/65535||1;return {mn,sc,q:Uint16Array.from(P,(v,i)=>Math.round((v-mn[i%3])/sc))};};
  const groups=new Map();
  for(const it of items){if(it.t!=='s'||it.s.proxy)continue;if(it.s.room==='H'&&!it.s.season&&it.v!==1)continue;const s=it.s,key=[s.room,s.mat,s.season||0,s.dbl?1:0].join('|');if(!groups.has(key))groups.set(key,[]);groups.get(key).push(it);}
  const G=[];const same=(it,v)=>items.find(o=>o.s===it.s&&o.v===v);
  for(const [key,list] of groups){const [room,mat,season,dbl]=key.split('|');let cur=null;const flush=()=>{if(!cur)return;const {mn,sc,q}=quant(cur.P);const big=cur.P.length/3>65535;const g={room,mat,season:+season,dbl:+dbl,n:cur.P.length/3,ni:cur.X.length,mn,sc,p:put(q),nr:put(Int8Array.from(cur.N,v=>Math.round(v*127))),i:put(big?Uint32Array.from(cur.X):Uint16Array.from(cur.X)),big:+big,l:cur.L.map(l=>put(Uint8Array.from(l,enc)))};if(cur.em)g.em=cur.em;G.push(g);cur=null;};
    for(const it of list){const n=it.n;if(cur&&cur.P.length/3+n>65535)flush();cur=cur||{P:[],N:[],X:[],L:room==='H'&&!+season?[[],[],[]]:[[]],em:it.s.em};const b=cur.P.length/3,ga=it.s.g;for(const v of ga.attributes.position.array)cur.P.push(v);for(const v of ga.attributes.normal.array)cur.N.push(v);for(const v of ga.index.array)cur.X.push(v+b);
      cur.L.forEach((l,k)=>{const q=cur.L.length>1?same(it,k+1):it;for(let i=q.off*3;i<(q.off+n)*3;i++)l.push(F[i]);});}flush();}
  const P=items.filter(i=>i.t==='p'&&(i.p.room!=='H'||i.p.season||i.v===1)).map(it=>({room:it.p.room,mat:it.p.mat,season:it.p.season||0,o:it.p.o,u:it.p.u,v:it.p.v,paint:it.p.paint,wall:it.p.wall,l:(it.p.room==='H'&&!it.p.season?[1,2,3].map(v=>items.find(o=>o.p===it.p&&o.v===v)):[it]).map(q=>[q.ax,q.ay,q.nu,q.nv])}));
  const dyn={};for(const [n,g] of Object.entries({stoji:figure('stoji'),vino:figure('vino'),prekrizene:figure('prekrizene'),drek:dropping()})){const {mn,sc,q}=quant(g.attributes.position.array),n2=g.attributes.position.count;dyn[n]={n:n2,ni:g.index.count,mn,sc,p:put(q),nr:put(Int8Array.from(g.attributes.normal.array,v=>Math.round(v*127))),i:put(Uint16Array.from(g.index.array))};}
  const pr={};for(const p of probes)(pr[p.id]=pr[p.id]||{})[p.v]=Array.from(F.slice(p.off*3,p.off*3+18),v=>+v.toFixed(4));
  const u8=new Uint8Array(bo);let w=0;for(const c of chunks){u8.set(c,w);w+=c.length;}
  const r3=(k,v)=>typeof v==='number'?+v.toFixed(5):v;
  const meta={atlas:[AW,AH],range:RANGE,mat:MAT,groups:G,panels:P,dyn,probes:pr,colliders:W.colliders,doors:W.doors,anchors:W.anchors,pipes:W.pipes,horn:W.horn,figs:W.figs,stele:W.stele};
  const b64=Buffer.from(u8).toString('base64'),lines=b64.match(/.{1,20000}/g);
  fs.writeFileSync(DEF+'data/muzej.json',JSON.stringify(meta,(k,v)=>k==='sc'?v:r3(k,v)).slice(0,-1)+',\n"bin":[\n'+lines.map(l=>'"'+l+'"').join(',\n')+'\n]}');
  console.log('atlas',AW,AH,'bin',(bo/1e6).toFixed(2)+'MB','json',(fs.statSync(DEF+'data/muzej.json').size/1e6).toFixed(2)+'MB','grupa',G.length,'png',(fs.statSync(DEF+'data/svjetlo.png').size/1e3|0)+'kB');
  let mx={};for(const k in SOBE){let s=0,n=0;for(const it of items)if(it.t==='p'&&it.p.room===k&&it.v===1)for(let i=it.off;i<it.off+it.n;i++){s+=F[i*3+1];n++;}mx[k]=+(s/n).toFixed(3);}console.log('prosjek svjetla',mx);process.exit(0);
}
