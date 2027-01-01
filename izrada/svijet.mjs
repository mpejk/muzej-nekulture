// Svijet: zidovi, podovi, eksponati i svjetla. Sve mjere su u metrima.
import {THREE,xf,box,cyl,lathe,tube,sphere,curtain,frame,figure,dropping,car,sdfMesh,rbox,smin,smax} from './lib.mjs';
import {SOBE,LEGENDE,GESTE,KOMENTARI,OBAVIJESTI} from '../stranica/js/postav.js';
const PI=Math.PI,T=.12;

export const MAT={ // boja, hrapavost, metal, tekstura, jačina teksture
  zbuka:['#e6e6e3',.95,0,'zbuka'], teraco:['#b4b3ae',.34,0,'teraco'], strop:['#efefec',1,0], 
  noc:['#26366e',.95,0,'zbuka'], nocstrop:['#10183a',1,0], asfalt:['#5d5d62',.82,0,'asfalt'], oker:['#e6bd62',.95,0,'zbuka'], vapno:['#efe4cc',.9,0,'zbuka'],
  mramor:['#eceae6',.32,0,'mramor'], bronca:['#8a5a2a',.3,.55], smede:['#4d2b10',.4,0], zeljezo:['#1b1d20',.5,.6], staklotamno:['#0b1018',.12,0],
  crno:['#1a1c26',.9,0], tpod:['#2a2c34',.35,0,'asfalt'], tramplavo:['#1557b0',.3,0], tramkrem:['#efe7cf',.5,0], zuto:['#f0b400',.4,0], sjedalo:['#c23a24',.45,0], guma:['#4b4d53',.8,0], alu:['#c4c7cb',.3,.5],
  bordo:['#8a1a22',.9,0,'zbuka'], barsun:['#a81420',.95,0], hrast:['#7c4f2b',.38,0,'drvo'], orah:['#3d2314',.42,0,'drvo'], bstrop:['#3a1012',1,0], mesing:['#dcae58',.2,.5], svirala:['#e2b25a',.2,.9], 
  zelena:['#1d6547',.92,0,'zbuka'], zstrop:['#174a36',1,0], parket:['#5a371f',.4,0,'drvo'], platno:['#f3f1ec',.9,0], porculan:['#fafafa',.14,0], srebro:['#d9dadd',.16,.4], ubrus:['#b8121c',.9,0],
  beton:['#b9b8b3',.8,0,'beton'], bpod:['#7e7d7a',.42,0,'beton'], megafon:['#dadbd8',.42,0], megcrv:['#c8261b',.45,0],
  bijelo:['#f7f7f5',.95,0], bijelipod:['#dcdcd8',.28,0,'teraco'], traka:['#e0261b',.7,0], 
  tama:['#4a3450',.95,0,'zbuka'], tamapod:['#3a3038',.25,0,'teraco'], zlato:['#d6a649',.28,.45], zastor:['#571a2e',.95,0],
  siva:['#d6d4cf',.95,0,'zbuka'], sivapod:['#a9a7a1',.5,0,'beton'], vapnenac:['#d9cfba',.85,0,'kamen'], pijesak:['#e3c792',.95,0,'asfalt'], 
  lik:['#35353c',.5,0], konop:['#a3121c',.85,0], papir:['#fbfaf5',.9,0], kuverta:['#2f6fb8',.8,0], kuverta2:['#5b93cf',.8,0], oznaka:['#ffffff',.8,0], postolje:['#f2f2ef',.8,0], karton:['#e9e6df',.7,0], cvijet:['#c9352b',.9,0],
  r1:['#1f7fc4',.95,0],r2:['#e9503a',.95,0],r3:['#f6c445',.95,0],r4:['#3aa17e',.95,0],r5:['#f3efe6',.95,0],r6:['#e88fb0',.95,0],
};
export const WORLD={panels:[],statics:[],lights:[],probes:[],colliders:[],anchors:{},doors:[]};
const W=WORLD;
const panel=(room,o,u,v,mat,opt={})=>{W.panels.push({room,o,u,v,mat,res:opt.res||.1,...opt});};
const add=(room,mat,g,opt={})=>{W.statics.push({room,mat,g,...opt});};
const block=(x0,z0,x1,z1,o={})=>W.colliders.push({r:[Math.min(x0,x1),Math.min(z0,z1),Math.max(x0,x1),Math.max(z0,z1)],...o});
const disc=(x,z,r,o={})=>W.colliders.push({c:[x,z,r],...o});

/* ---------- vrata ---------- */
// [os, položaj, od, do, visina, soba prije, soba poslije]
const DOORS=[
  ['z',13,1.1,2.8,2.7,'U','P'],['x',8,2.1,3.9,2.55,'U','T'],['x',20,2.4,4.2,2.8,'T','K'],['z',7,27.3,29.1,2.8,'K','S'],
  ['z',12,21,23,2.8,'S','V'],['x',20,16.2,18,2.7,'W','V'],['x',14,13.9,15.5,2.6,'O','W'],['x',7,17.7,19.3,2.5,'P','O'],
  ['x',8,8.9,11.1,3,'U','H'],['x',20,8.2,10,2.9,'H','S']];
W.doors=DOORS;
const SHELL={P:['zbuka','teraco','strop'],U:['noc','asfalt','nocstrop'],T:['crno','tpod','crno'],K:['bordo','hrast','bstrop'],S:['zelena','parket','zstrop'],
  V:['beton','bpod','beton'],W:['bijelo','bijelipod','bijelo'],O:['tama','tamapod','crno'],H:['siva','sivapod','siva']};
const PAINT={P:{N:'logo',W:'svi'},V:{N:'oni:s',S:'oni:j'},K:{},H:{N:'sezona'},U:{F:'ulica'}};
for(const [k,s] of Object.entries(SOBE)){
  const [x0,z0,x1,z1]=s.r,h=s.h,[mw,mf,mc]=SHELL[k],a=x0+T,b=x1-T,c=z0+T,d=z1-T,pw=PAINT[k]||{};
  panel(k,[a,0,d],[b-a,0,0],[0,0,-(d-c)],mf,{res:.08,paint:pw.F,floor:1});
  panel(k,[a,h,c],[b-a,0,0],[0,0,d-c],mc,{res:.22});
  const side={N:{o:[a,0,c],u:[1,0,0],L:b-a},S:{o:[b,0,d],u:[-1,0,0],L:b-a},W:{o:[a,0,d],u:[0,0,-1],L:d-c},E:{o:[b,0,c],u:[0,0,1],L:d-c}};
  for(const [n,w] of Object.entries(side)){
    const mat=k==='U'&&n==='W'?'oker':mw;
    const ops=DOORS.filter(q=>(q[0]==='z'&&((n==='N'&&q[1]===z0)||(n==='S'&&q[1]===z1))||q[0]==='x'&&((n==='W'&&q[1]===x0)||(n==='E'&&q[1]===x1)))&&(q[5]===k||q[6]===k))
      .map(q=>{let s0=n==='N'?q[2]-a:n==='S'?b-q[3]:n==='W'?d-q[3]:q[2]-c;return [s0,s0+q[3]-q[2],q[4]];}).sort((p,q)=>p[0]-q[0]);
    const P=(s0,t0,s1,t1)=>{if(s1-s0<.01||t1-t0<.01)return;panel(k,[w.o[0]+w.u[0]*s0,t0,w.o[2]+w.u[2]*s0],[w.u[0]*(s1-s0),0,w.u[2]*(s1-s0)],[0,t1-t0,0],mat,{paint:pw[n],wall:[s0,t0,s1,t1,w.L,h]});};
    let s=0;for(const [p,q,hh] of ops){P(s,0,p,h);P(p,hh,q,h);s=q;}P(s,0,w.L,h);
    // sudari
    let e=0;const B=(p,q)=>{const X0=w.o[0]+w.u[0]*p,Z0=w.o[2]+w.u[2]*p,X1=w.o[0]+w.u[0]*q,Z1=w.o[2]+w.u[2]*q;
      const ox=n==='W'?-T*2:n==='E'?T*2:0,oz=n==='N'?-T*2:n==='S'?T*2:0;block(Math.min(X0,X1,X0+ox),Math.min(Z0,Z1,Z0+oz),Math.max(X0,X1,X0+ox),Math.max(Z0,Z1,Z0+oz),{zid:1});};
    for(const [p,q] of ops){B(e,p);e=q;}B(e,w.L);
  }
}
for(const [ax,at,p,q,h,A,B] of DOORS){const m=SHELL[B][0]==='crno'?'crno':SHELL[A][0],k=A,w=q-p;
  if(ax==='z'){panel(k,[p,0,at-T],[w,0,0],[0,0,0],m,{skip:1});
    panel(k,[p,0,at+T],[0,0,-2*T],[0,h,0],m);panel(k,[q,0,at-T],[0,0,2*T],[0,h,0],m);panel(k,[p,h,at-T],[w,0,0],[0,0,2*T],m);panel(k,[p,0,at+T],[w,0,0],[0,0,-2*T],SHELL[k][1]);}
  else{panel(k,[at-T,0,p],[2*T,0,0],[0,h,0],m);panel(k,[at+T,0,q],[-2*T,0,0],[0,h,0],m);panel(k,[at-T,h,p],[2*T,0,0],[0,0,w],m);panel(k,[at-T,0,q],[2*T,0,0],[0,0,-w],SHELL[k][1]);}
}
W.panels=W.panels.filter(p=>!p.skip);

/* ---------- svjetla ---------- */
const spot=(rooms,p,t,ang,e,c='#fff4e4',o={})=>W.lights.push({k:'spot',rooms,p,t,ang,e,c,pen:.35,r:.05,...o});
const rect=(rooms,c,u,v,e,col='#ffffff',o={})=>W.lights.push({k:'rect',rooms,c,u,v,e,col,...o});
const ball=(rooms,p,r,e,c,o={})=>W.lights.push({k:'ball',rooms,p,r,e,c,...o});
// vidljivo svjetleće tijelo
const glow=(room,name,g,c,i,opt={})=>add(room,'em:'+name,g,{em:[c,i],...opt});
const fix=(room,x,y,z,tx,ty,tz)=>{ // reflektor
  const d=new THREE.Vector3(tx-x,ty-y,tz-z).normalize(),q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,-1,0),d),e=new THREE.Euler().setFromQuaternion(q);
  add(room,'zeljezo',cyl(.045,.045,.2,[x-d.x*.06,y-d.y*.06,z-d.z*.06],[e.x,e.y,e.z],10,1));add(room,'zeljezo',cyl(.008,.008,.3,[x,y+.2,z],[0,0,0],6,1));
  glow(room,'rf',cyl(.036,.036,.004,[x+d.x*.045,y+d.y*.045,z+d.z*.045],[e.x,e.y,e.z],10,1),'#fff2dc',5,{noshadow:1});};
const S=(room,p,t,ang,e,c,o={})=>{spot((o.rooms||room),p,t,ang,e,c,o);if(!o.nofix)fix(room,...p,...t);};

// legenda na zidu ili stalku: mali panel
const label=(id,room,x,y,z,ry,o={})=>{const w=o.w||.34,h=o.h||.24,c=Math.cos(ry),s=Math.sin(ry);
  const ux=c*w,uz=-s*w;panel(room,[x-ux/2,y-h/2,z-uz/2],[ux,0,uz],[0,h,0],'oznaka',{res:.06,paint:'legenda:'+id,season:o.season});W.anchors[id]=[x,y,z];};
const stand=(id,room,x,z,ry,o={})=>{const s=Math.sin(ry),c=Math.cos(ry),se={season:o.season};add(room,'zeljezo',cyl(.012,.012,.98,[x,.49,z],[0,0,0],8),se);add(room,'zeljezo',cyl(.13,.13,.012,[x,.006,z],[0,0,0],20,1),se);
  const w=.34,h=.24,t=.5;const u=[c*w,0,-s*w],v=[-s*h*Math.cos(t+.35),h*Math.sin(t+.35),-c*h*Math.cos(t+.35)];
  panel(room,[x-u[0]/2+s*.07,.97,z-u[2]/2+c*.07],u,v,'oznaka',{res:.06,paint:'legenda:'+id,season:o.season});disc(x,z,.12,{season:o.season});W.anchors[id]=[x,1.08,z];};

/* ================= PREDVORJE ================= */
{const R='P';
  for(const x of[1.9,5.1])rect('P',[x,4.47,16.5],[.16,0,0],[0,0,2.6],6.0,'#fff8ee'),glow(R,'pt',box(.32,.01,5.2,[x,4.475,16.5],[0,0,0],1),'#fff8ee',1.5,{noshadow:1});
  S(R,[3.2,4.2,16.9],[.1,2.35,16.9],.62,1.1,'#fff2de',{rooms:'P'});S(R,[5.1,4.2,15.6],[5,2.6,13.1],.7,1.0,'#fff2de');
  S(R,[4.6,4.2,15.3],[6.9,1.65,15.3],.3,1.6,'#ffe6bd');
  // stupići i konopi
  const post=(x,z)=>{add(R,'mesing',lathe([[0,0],[.15,0],[.15,.012],[.13,.03],[.03,.045],[.022,.06],[.022,.9],[.035,.91],[.035,.95],[.02,.965],[.032,.99],[.03,1.015],[0,1.03]],18,{p:[x,0,z]}));disc(x,z,.12);};
  const Lz=[14.1,15.25,16.4,17.55];for(const z of Lz){post(1.15,z);post(2.75,z);}
  for(const x of[1.15,2.75])for(let i=0;i<3;i++){const a=Lz[i],b=Lz[i+1],p=[];for(let j=0;j<=10;j++){const t=j/10;p.push([x,.9-.26*4*t*(1-t),a+(b-a)*t]);}add(R,'konop',tube(p,.02,22,8));block(x-.04,a,x+.04,b);}
  // pultić na vratima
  add(R,'orah',box(.5,1.06,.42,[3.7,.53,13.5],[0,0,0]));add(R,'mesing',box(.54,.03,.46,[3.7,1.075,13.5],[0,0,0]));block(3.43,13.1,3.97,13.73);
  // prazan okvir
  const pr=[[0,0],[.015,.02],[.03,.018],[.055,.05],[.085,.056],[.11,.03],[.13,0]];
  add(R,'zlato',frame(.62,.86,pr,{p:[6.87,1.65,15.3],r:[0,-PI/2,0]}));panel(R,[6.875,1.22,14.99],[0,0,.62],[0,.86,0],'karton',{res:.06,paint:'rjesenje'});
  label('rjesenje',R,6.87,1.3,16.05,-PI/2);label('svi',R,.13,1.3,13.55,PI/2);stand('red',R,3.35,17.7,0);
  // ulazna vrata
  add(R,'staklotamno',box(1.7,2.5,.04,[5.7,1.25,19.86]));for(const x of[4.85,5.7,6.55])add(R,'zeljezo',box(.05,2.55,.07,[x,1.27,19.84]));add(R,'zeljezo',box(1.75,.06,.07,[5.7,2.53,19.84]));
  W.probes.push({id:'P',p:[2,1.1,15.5]});
}
/* ================= ULICA ================= */
{const R='U';
  // pročelje na zapadnom zidu
  const X=.12;
  add(R,'vapno',box(.16,.34,12.7,[X+.06,3.62,6.5]));add(R,'vapno',box(.26,.1,12.7,[X+.1,3.83,6.5]));add(R,'vapno',box(.1,.55,12.7,[X+.03,.27,6.5]));
  add(R,'vapno',box(.3,.16,12.7,[X+.12,5.2,6.5]));for(let z=.6;z<12.6;z+=.42)add(R,'vapno',box(.14,.12,.14,[X+.1,5.05,z]));
  const win=(z,y,w,h,ped)=>{add(R,'staklotamno',box(.03,h,w,[X+.012,y,z]));for(const s of[-1,1])add(R,'vapno',box(.1,h+.16,.13,[X+.05,y,z+s*(w/2+.06)]));add(R,'vapno',box(.12,.14,w+.34,[X+.06,y+h/2+.07,z]));
    add(R,'vapno',box(.2,.08,w+.42,[X+.09,y-h/2-.04,z]));add(R,'vapno',box(.05,h,.06,[X+.04,y,z]));add(R,'vapno',box(.05,.05,w,[X+.04,y+h*.18,z]));
    if(ped){add(R,'vapno',box(.16,.08,w+.5,[X+.1,y+h/2+.3,z]));}};
  for(const z of[2.9,9.2,11.6])win(z,1.75,.95,1.5);for(const z of[1.6,3.6,8.6,10.8])win(z,4.45,.9,.95);
  // ulaz u zgradu
  add(R,'orah',box(.06,2.5,1.25,[X+.03,1.25,6.1]));for(const s of[-1,1]){add(R,'vapno',box(.16,2.7,.22,[X+.08,1.35,6.1+s*.76]));for(const y of[.55,1.45])add(R,'orah',box(.05,.6,.42,[X+.07,y,6.1+s*.3]));}add(R,'vapno',box(.22,.22,1.95,[X+.11,2.72,6.1]));
  // balkon
  add(R,'vapno',box(.95,.14,2.5,[X+.47,3.94,6.1]));for(const z of[5.2,7])add(R,'vapno',box(.5,.3,.16,[X+.25,3.72,z]));add(R,'staklotamno',box(.03,1.15,.95,[X+.012,4.6,6.1]));for(const s of[-1,1])add(R,'vapno',box(.09,1.2,.1,[X+.05,4.6,6.1+s*.53]));
  for(let z=4.9;z<=7.31;z+=.12)add(R,'zeljezo',cyl(.009,.009,.82,[X+.9,4.42,z],[0,0,0],6,2));for(const y of[4.05,4.84])add(R,'zeljezo',box(.03,.03,2.46,[X+.9,y,6.1]));
  for(const z of[4.88,7.32]){add(R,'zeljezo',box(.9,.03,.03,[X+.46,4.84,z]));for(let x=.1;x<.9;x+=.12)add(R,'zeljezo',cyl(.009,.009,.82,[X+x,4.42,z],[0,0,0],6,2));}
  for(const z of[5.15,5.55,6.75,7.1]){add(R,'sjedalo',cyl(.08,.11,.16,[X+.78,4.1,z],[0,0,0],10,1));for(let i=0;i<5;i++)add(R,'cvijet',sphere(.05,[X+.78+.06*Math.cos(i*1.3),4.24+.02*(i%3),z+.07*Math.sin(i*1.3)],8,6));}
  // ljudi na balkonu: jedna osoba koja doziva
  add(R,'lik',xf(figure('mobitel',.034),{p:[X+.5,4.01,6.1],r:[0,PI/2+.3,0],s:.72}));
  // automobil
  add(R,'mramor',xf(car(.03),{p:[2.95,0,9.75],r:[0,.16,0]}),{cap:1});W.anchors.auto3=[2.95,.16,9.75];
  for(let i=0;i<6;i++)disc(1.35+i*.64,9.75+.25-(i*.1),.88);
  stand('auto',R,5.9,10.55,.35);S(R,[5.6,5,12.5],[5.9,1,10.55],.14,1.2,'#fff');
  // svjetiljka
  const lx=6.9,lz=7.6;add(R,'zeljezo',lathe([[0,0],[.16,0],[.16,.08],[.1,.16],[.09,.5],[.055,.62],[.045,1.2],[.04,3.0],[.06,3.05],[.03,3.12],[0,3.14]],14,{p:[lx,0,lz]}));disc(lx,lz,.18);
  add(R,'zeljezo',lathe([[0,.62],[.05,.56],[.05,.5],[.24,.38],[.25,.35],[.0,.36]],6,{p:[lx,3.0,lz]}));glow(R,'lamp',lathe([[0,.06],[.1,.06],[.2,.34],[0,.34]],6,{p:[lx,3.0,lz]}),'#ffb35a',5,{noshadow:1});
  for(let i=0;i<6;i++){const a=i*PI/3;add(R,'zeljezo',cyl(.008,.008,.33,[lx+Math.cos(a)*.155,3.2,lz+Math.sin(a)*.155],[Math.sin(a)*.3,0,-Math.cos(a)*.3],5,1),{noshadow:1});}
  ball('UHTP',[lx,3.22,lz],.16,15,'#ffc27a');rect('U',[4.4,5.3,6.5],[2.6,0,0],[0,0,5.6],.34,'#7f9bff',{n:10});
  S(R,[4.6,5.0,12.2],[2.9,.9,9.8],.46,1.35,'#eef3ff');S(R,[3.6,5.1,3.9],[5.2,0,4.3],.44,2.0,'#fff0d8');S(R,[3.4,4.9,2.8],[1.2,.6,1.1],.3,2.6,'#fff0d6');S(R,[4.8,5.1,6.1],[.2,4.1,6.1],.46,1.3,'#ffe0b4');
  // Bez vlasnika
  const dr=dropping();const at=[[5.6,6.3],[4.9,5.5],[6.1,4.9],[5.3,4.1],[6.3,3.6],[7.2,4.5]];
  at.forEach(([x,z],i)=>{add(R,'bronca',xf(dr,{p:[x,.001,z],r:[0,i*1.3,0],s:1+.18*((i*7)%3)}));});
  W.anchors.drek=[4.35,0,4.75];
  // stupić s vrećicama
  add(R,'zeljezo',cyl(.02,.02,1.15,[7.45,.575,5.6],[0,0,0],10));add(R,'zelena',box(.16,.3,.24,[7.43,1.2,5.6]));add(R,'papir',box(.01,.09,.09,[7.345,1.1,5.6],[0,0,.1],1));disc(7.45,5.6,.15);
  stand('bez-vlasnika',R,7.35,6.45,-1.0);
  // Glas
  add(R,'orah',cyl(.19,.19,.035,[1.15,.42,1.15],[0,0,0],20,1));for(let i=0;i<3;i++){const a=i*2.094;add(R,'orah',cyl(.014,.012,.43,[1.15+Math.cos(a)*.14,.2,1.15+Math.sin(a)*.14],[Math.sin(a)*.12,0,-Math.cos(a)*.12],6));}disc(1.15,1.15,.24);
  add(R,'papir',lathe([[0,0],[.034,0],[.044,.1],[.041,.1],[.031,.006],[0,.006]],16,{p:[1.45,0,1.5]}));
  const horn=lathe([[.02,0],[.035,.06],[.05,.16],[.1,.28],[.2,.37],[.21,.37],[.11,.27],[.06,.15],[.045,.02],[.02,0]],24);
  add(R,'zeljezo',xf(horn,{p:[1.05,2.25,1.05],r:[PI/2-.1,0,0],s:1.15}).applyMatrix4(new THREE.Matrix4().makeTranslation(-1.05,0,-1.05)).applyMatrix4(new THREE.Matrix4().makeRotationY(PI/4)).applyMatrix4(new THREE.Matrix4().makeTranslation(1.05,0,1.05)));
  add(R,'zeljezo',cyl(.01,.01,3.1,[1.05,3.8,1.05],[0,0,0],6));
  label('glas',R,2.55,1.45,.13,0);label('dozivanje',R,.235,1.5,7.75,PI/2);
  W.probes.push({id:'U',p:[4.4,.1,4.75]});
}
/* ================= LINIJA 0 ================= */
{const R='T',x0=8.75,x1=19.25,z0=1.92,z1=4.08,L=x1-x0,cx=(x0+x1)/2,n=8,pw=L/n;
  add(R,'guma',box(L,.03,z1-z0,[cx,.015,3],[0,0,0],.3),{});
  for(const [z,s] of[[z0,-1],[z1,1]]){
    add(R,'tramplavo',box(L,.86,.05,[cx,.46,z+s*.02]));add(R,'tramkrem',box(L,.86,.02,[cx,.46,z-s*.018]));add(R,'tramkrem',box(L,.1,.09,[cx,.93,z]));
    add(R,'tramkrem',box(L,.46,.08,[cx,2.3,z]));add(R,'tramplavo',box(L,.05,.1,[cx,2.1,z]));
    for(let i=0;i<=n;i++)add(R,'tramkrem',box(.09,1.15,.08,[x0+i*pw,1.5,z]));
    for(let i=0;i<n;i++)add(R,'alu',box(pw-.09,.03,.05,[x0+(i+.5)*pw,1.72,z]));
  }
  // zaobljeni krov
  const a=[];for(let i=0;i<=12;i++){const t=i/12,y=2.5+.2*Math.sin(t*PI);a.push([z0-.05+(z1-z0+.1)*t,y]);}
  {const g=new THREE.PlaneGeometry(L,1,60,12),p=g.attributes.position;for(let i=0;i<p.count;i++){const q=Math.round((p.getY(i)+.5)*12);p.setXYZ(i,cx+p.getX(i),a[q][1],a[q][0]);}g.computeVertexNormals();
    const g2=g.clone();g2.index.array.reverse();g2.computeVertexNormals();const q=g2.attributes.position;for(let i=0;i<q.count;i++)q.setY(i,q.getY(i)+.05);
    const up=g.attributes.normal.getY(400)>0;add(R,'tramkrem',up?g2.translate(0,-.05,0):g);add(R,'tramplavo',up?g.translate(0,.05,0):g2);}
  for(const z of[2.5,3.5]){glow(R,'tr',box(L-.5,.02,.09,[cx,2.575,z],[0,0,0],1),'#eaf3ff',2.1,{noshadow:1});rect('TUK',[cx,2.56,z],[(L-.5)/2,0,0],[0,0,.05],19,'#eef4ff',{n:24});}
  // rukohvati i šipke
  for(const z of[2.62,3.38]){add(R,'zuto',cyl(.016,.016,L-.4,[cx,2.14,z],[0,0,PI/2],10,40));for(let i=0;i<9;i++){const x=x0+.9+i*1.1;add(R,'guma',box(.03,.16,.01,[x,2.06,z],[0,0,0],1));add(R,'zuto',xf(new THREE.TorusGeometry(.055,.009,8,16),{p:[x,1.94,z]}));}}
  const poles=[[10.2,2.5],[10.2,3.5],[12.9,2.5],[15.15,3.5],[17.8,2.5],[17.8,3.5]];for(const [x,z] of poles){add(R,'zuto',cyl(.017,.017,2.55,[x,1.3,z],[0,0,0],10));disc(x,z,.03);}
  // sjedala uzduž
  let _s;function sdfSeat(){return _s=_s||sdfMesh((x,y,z)=>{let d=rbox(x,y,z,[0,.45,.02],[.215,.03,.2],.03);d=smin(d,rbox(x,y+.0,z+.06*(y-.45),[0,.7,-.18],[.205,.25,.025],.025),.07);d=smax(d,-rbox(x,y,z,[0,.52,.05],[.15,.04,.13],.04),.03);d=smin(d,rbox(x,y,z,[0,.2,-.08],[.025,.24,.03],.01),.01);return d;},[-.26,-.02,-.26],[.26,1.0,.27],.034);}
  const top=[9.35,10.85,11.5,13.6,14.25,15.9,16.55,18.5],bot=[9.35,11.3,11.95,13.4,15.75,16.9,18.45];
  for(const x of top)add(R,'sjedalo',xf(sdfSeat(),{p:[x,0,2.24]}));for(const x of bot)add(R,'sjedalo',xf(sdfSeat(),{p:[x,0,3.76],r:[0,PI,0]}));
  block(x0,1.84,x1,2.5,{});block(x0,3.5,15.35,4.16);block(16.15,3.5,x1,4.16);block(15.35,3.62,16.15,4.16);
  const fs=figure('sjedi'),fm=figure('mobitel-sjedi'),fg=figure('gospoda');
  add(R,'lik',xf(fs,{p:[10.85,0,2.22],s:1}));add(R,'lik',xf(fm,{p:[13.6,0,2.22]}));add(R,'lik',xf(fs,{p:[16.55,0,2.22],s:.97}));add(R,'lik',xf(fs,{p:[11.3,0,3.78],r:[0,PI,0],s:1.02}));add(R,'lik',xf(fs,{p:[18.45,0,3.78],r:[0,PI,0]}));
  add(R,'lik',xf(fg,{p:[16.35,0,3.28],r:[0,-PI/2-.5,0],s:.93}));disc(16.35,3.3,.22);W.anchors.gospoda=[16.35,1.2,3.28];
  add(R,'orah',tube([[16.02,.0,3.02],[16.05,.5,3.04],[16.07,.8,3.05],[16.1,.86,3.06],[16.16,.86,3.08]],.012,16,8));
  // torbe zauzimaju sjedala
  const bag=(x,z,m,w,h,d,r=0)=>{add(R,m,sdfMesh((a,b,c)=>{let q=rbox(a,b,c,[0,h/2,0],[w/2,h/2,d/2],.05);return q;},[-w/2-.05,-.03,-d/2-.05],[w/2+.05,h+.05,d/2+.05],.042).applyMatrix4(new THREE.Matrix4().makeRotationY(r).setPosition(x,.47,z)));
    add(R,m,xf(new THREE.TorusGeometry(.09,.011,8,16,PI),{p:[x,.46+h,z],r:[0,r,0]}));};
  bag(11.5,2.26,'zelena',.4,.3,.26,.1);bag(14.25,2.26,'r6',.34,.38,.22);bag(15.9,2.26,'orah',.42,.28,.24,-.1);bag(18.5,2.26,'r1',.38,.34,.24);bag(9.35,2.26,'guma',.34,.42,.24,.1);bag(11.95,3.74,'r3',.36,.36,.22);bag(13.4,3.74,'bordo',.44,.3,.26);bag(16.9,3.74,'r5',.36,.3,.2);bag(9.35,3.74,'r4',.36,.32,.24);
  W.anchors.sjedalo=[15.75,.5,3.76];
  panel(R,[15.97,1.56,4.032],[-.44,0,0],[0,.2,0],'oznaka',{res:.06,paint:'rezervirano'});
  // tračnice
  for(const z of[2.3,3.7])add(R,'alu',box(11.7,.015,.06,[14,.007,z],[0,0,0],.3),{noshadow:1});
  // okvir zaslona iznad ulaza i iznad izlaza (sam tekst crta stranica)
  add(R,'guma',box(.06,.3,1.9,[x1-.35,2.36,3]));W.anchors.led=[x1-.385,2.36,3];
  rect('T',[14,3.6,.7],[5,0,0],[0,0,.3],.5,'#8fb0ff');rect('T',[14,3.6,5.3],[5,0,0],[0,0,.3],.5,'#8fb0ff');
  for(const x of[10.4,14,17.6])for(const [z,t] of[[.35,1.9],[5.65,4.1]])S(R,[x,3.5,z],[x,.7,t],.72,1.3,'#dfe8ff',{nofix:1});
  label('linija',R,8.13,1.45,1.5,PI/2);label('mjesto',R,15.1,1.56,4.032,PI,{w:.3,h:.2});
  S(R,[9.3,3.4,1.0],[8.15,1.4,1.45],.22,1.5,'#eaf2ff');
  W.probes.push({id:'T',p:[14,1.3,3]});
}
/* ================= KONCERTNA DVORANA ================= */
{const R='K',cx=24.9;
  add(R,'orah',box(7.6,.3,2.3,[cx,.15,1.28]));block(21.1,.1,28.7,2.5);
  // kućište orgulja
  add(R,'orah',box(5.6,1.15,.75,[cx,.875,.62]));add(R,'orah',box(5.9,.1,.9,[cx,1.48,.62]));for(let i=0;i<7;i++)add(R,'hrast',box(.62,.75,.03,[cx-2.34+i*.78,.88,1.005]));
  for(const s of[-1,1]){add(R,'orah',box(.28,3.5,.6,[cx+s*2.95,2.9,.5]));add(R,'mesing',sphere(.13,[cx+s*2.95,4.78,.5],16,12));add(R,'orah',box(.4,.1,.72,[cx+s*2.95,4.66,.5]));}
  // svirale su zasebne (titraju), ali bacaju sjenu
  W.pipes=[];const N=17;for(let i=0;i<N;i++){const q=Math.abs(i-8),h=q===0?0:3.0-q*.17+(q%2?-.25:0)+(q>5?(q-5)*.28:0),r=.135-.006*q;if(q===0)continue;const x=cx+(i-8)*.325;W.pipes.push([x,1.53,.55+(q%2)*.16,h,r]);
    add(R,'mesing',cyl(r,r,h,[x,1.53+h/2+.2,.55+(q%2)*.16],[0,0,0],16),{proxy:1});}
  W.horn=[cx,1.55,.95];add(R,'mesing',cyl(.3,.3,.5,[cx,2.6,1.0],[PI/2,0,0],16),{proxy:1});
  // stolci
  const ch=sdfMesh((x,y,z)=>{let d=rbox(x,y,z,[0,.46,0],[.215,.035,.21],.03);d=Math.min(d,Math.max(rbox(x,y,z-.1*(y-.46),[0,.74,-.2],[.2,.15,.022],.02),0-.0));for(const a of[-1,1])for(const b of[-1,1])d=Math.min(d,rbox(x-a*.015*(.45-y),y,z,[a*.185,.22,b*.175],[.017,.24,.017],.012));d=Math.min(d,Math.max(Math.abs(Math.abs(x)-.18)-.014,Math.abs(z+.185-.1*(y-.46))-.014,Math.abs(y-.6)-.16));return d;},[-.25,-.02,-.28],[.25,.95,.25],.033);
  W.anchors.stolci=[];for(const z of[3.9,4.75,5.6])for(let i=0;i<7;i++){const x=22.95+i*.65;if(i===3)continue;add(R,i%2?'barsun':'barsun',xf(ch,{p:[x,0,z],r:[0,PI,0]}));}
  for(const z of[3.9,4.75,5.6]){block(22.65,z-.26,24.5,z+.26);block(25.3,z-.26,27.15,z+.26);}
  // zastori
  add(R,'barsun',xf(curtain(2.9,5.2),{p:[20.32,.02,5.55],r:[0,PI/2,0]}));add(R,'barsun',xf(curtain(2.0,5.2),{p:[20.32,.02,1.25],r:[0,PI/2,0]}));add(R,'barsun',xf(curtain(6.6,5.2),{p:[29.68,.02,3.5],r:[0,-PI/2,0]}));
  add(R,'barsun',xf(curtain(1.15,5.2),{p:[20.75,.02,.3]}));add(R,'barsun',xf(curtain(1.15,5.2),{p:[29.1,.02,.3]}));
  add(R,'mesing',cyl(.02,.02,6.7,[29.62,5.28,3.5],[PI/2,0,0],8,30));
  S(R,[cx-2.2,5.3,4.6],[cx-.7,2.6,.6],.5,3.6,'#ffe2b6');S(R,[cx+2.2,5.3,4.6],[cx+.7,2.6,.6],.5,3.6,'#ffe2b6');S(R,[cx,5.3,3.6],[cx,1.3,.9],.62,2.2,'#ffd9a6');
  rect('K',[25,5.55,4.8],[2.6,0,0],[0,0,.7],3.0,'#ffc79a');
  for(const z of[1.5,4.4])S(R,[27.6,5.2,z],[29.7,1.8,z],.6,1.5,'#ffc39a',{nofix:1});S(R,[22.4,5.2,5.4],[20.3,2,5.6],.6,1.3,'#ffc39a',{nofix:1});
  panel(R,[22.1,1.0,6.875],[-.9,0,0],[0,1.27,0],'papir',{res:.07,paint:'plakat'});S(R,[21.7,4.9,4.9],[21.65,1.6,6.9],.24,1.3,'#ffe7c6');
  label('folija',R,22.45,1.45,6.872,PI);
  W.probes.push({id:'K',p:[cx,2.6,1.2]});
}
/* ================= BLAGOVAONICA ================= */
{const R='S',cx=25.4,cz=9.55,L=5.6,D=1.15;
  add(R,'platno',box(L,.04,D,[cx,.76,cz],[0,0,0],.07));
  // obješeno platno
  {const per=[];const n=220,hx=L/2,hz=D/2,tot=2*(L+D);for(let i=0;i<=n;i++){let s=i/n*tot,x,z,nx,nz;if(s<L){x=-hx+s;z=hz;nx=0;nz=1;}else if(s<L+D){x=hx;z=hz-(s-L);nx=1;nz=0;}else if(s<2*L+D){x=hx-(s-L-D);z=-hz;nx=0;nz=-1;}else{x=-hx;z=-hz+(s-2*L-D);nx=-1;nz=0;}per.push([x,z,nx,nz,s]);}
    const g=new THREE.PlaneGeometry(1,1,n,7),p=g.attributes.position;for(let j=0;j<=7;j++)for(let i=0;i<=n;i++){const q=per[i],t=j/7,w=.05*t*(1+.6*Math.sin(q[4]*9)+.5*Math.sin(q[4]*23+1));p.setXYZ(j*(n+1)+i,cx+q[0]+q[2]*w,.78-.5*t-.03*t*Math.sin(q[4]*4),cz+q[1]+q[3]*w);}
    g.computeVertexNormals();add(R,'platno',g);}
  for(const s of[-1,1])add(R,'orah',box(.12,.3,.7,[cx+s*2.2,.15,cz]));
  block(cx-L/2-.05,cz-D/2-.05,cx+L/2+.05,cz+D/2+.05);
  const plate=lathe([[0,.004],[.075,.004],[.085,.012],[.13,.022],[.132,.026],[.085,.017],[.07,.01],[0,.01]],32),glass=lathe([[0,0],[.034,0],[.034,.004],[.005,.01],[.005,.09],[.03,.12],[.038,.16],[.032,.21],[.03,.21],[.035,.16],[.027,.123],[0,.1]],18);
  const nap=sdfMesh((x,y,z)=>{const r=Math.sqrt(x*x+z*z),a=Math.atan2(z,x);return Math.max(r-(.012+.055*(y/.13)+.012*Math.sin(a*6)*(y/.13)),y-.13,-y)*.7;},[-.09,-.01,-.09],[.09,.14,.09],.009);
  GESTE.forEach((g,i)=>{const x=cx-L/2+.46+i*.672;
    for(const s of[-1,1]){const z=cz+s*.37;add(R,'porculan',xf(plate,{p:[x,.782,z]}));
      add(R,'srebro',box(.014,.004,.19,[x-s*.17,.784,z]));add(R,'srebro',box(.018,.004,.2,[x+s*.17,.784,z]));
      if((i+(s>0))%2)add(R,'ubrus',xf(nap,{p:[x,.795,z]}));}
    add(R,'porculan',xf(glass,{p:[x+.2,.782,cz-.13]}));add(R,'porculan',xf(glass,{p:[x-.2,.782,cz+.13]}));
    // kartica: šator s dva lica
    const w=.3,h=.2;panel(R,[x+w/2,.785,cz-.075],[-w,0,0],[0,h*.95,.07],'papir',{res:.06,paint:'kartica:'+i+':0'});panel(R,[x-w/2,.785,cz+.075],[w,0,0],[0,h*.95,-.07],'papir',{res:.06,paint:'kartica:'+i+':1'});});
  for(let i=0;i<4;i++){const x=cx-2.1+i*1.4;add(R,'mesing',lathe([[.02,.2],[.03,.19],[.05,.17],[.2,0],[.205,0],[.06,.175],[.02,.2]],28,{p:[x,1.92,cz]}));add(R,'zeljezo',cyl(.005,.005,1.4,[x,2.8,cz],[0,0,0],5,1));glow(R,'vis',sphere(.045,[x,1.97,cz],12,8),'#ffdca8',7,{noshadow:1});
    spot('S',[x,1.99,cz],[x,.8,cz],1.1,1.0,'#ffdfb2',{pen:.6,r:.04});}
  rect('S',[cx,3.46,cz],[3.6,0,0],[0,0,.9],1.25,'#ffe6c6');
  S(R,[22,3.2,9.6],[22.0,1.5,7.1],.35,1.0,'#ffe2b8');for(const [x,z,a,b] of[[23,10.6,23,11.9],[26,10.6,26,11.9],[28.6,10.6,28.6,11.9],[28.4,9.5,29.9,9.5],[26.2,8.5,26.2,7.1]])S(R,[x,3.3,z],[a,1.5,b],.62,1.0,'#ffe9cc');label('vecera',R,24.2,1.45,7.13,0);S(R,[24.6,3.2,8.9],[24.2,1.45,7.1],.25,1.3,'#ffe2b8');
  // uokvirene ubruse
  for(const [x,c] of[[21.6,0],[22.6,1]]){add(R,'zlato',frame(.5,.66,[[0,0],[.015,.02],[.03,.018],[.05,.035],[.07,0]],{p:[x,1.75,7.14]}));panel(R,[x-.25,1.42,7.145],[.5,0,0],[0,.66,0],'papir',{res:.07,paint:'ubrus:'+c});}
  W.probes.push({id:'S',p:[cx,1.3,8.3]});
}
/* ================= DVORANA MOĆI ================= */
{const R='V',px=25.4,pz=16;
  for(let i=0;i<3;i++)add(R,'beton',box(2.5-i*.34,.16,2.5-i*.34,[px,.08+i*.16,pz],[0,0,0],.12));
  add(R,'beton',box(1.24,1.75,1.24,[px,1.35,pz],[0,0,0],.1));add(R,'beton',box(1.46,.14,1.46,[px,2.29,pz],[0,0,0],.1));add(R,'beton',box(1.36,.1,1.36,[px,.53,pz],[0,0,0],.1));block(px-1.25,pz-1.25,px+1.25,pz+1.25);
  panel(R,[px-.626,.95,pz-.55],[0,0,1.1],[0,.95,0],'beton',{res:.07,paint:'postament',noshadow:1});
  // šalter: istočni zid
  const ex=29.88;add(R,'orah',box(.55,2.3,5.4,[ex-.28,1.15,16]));add(R,'hrast',box(.75,.09,5.6,[ex-.36,2.34,16]));
  for(let i=0;i<6;i++)add(R,'hrast',box(.03,1.8,.68,[ex-.57,1.12,13.75+i*.9]));
  for(const z of[13.45,15.1,16.9,18.55])add(R,'orah',box(.2,1.35,.16,[ex-.28,3.05,z]));add(R,'orah',box(.5,.35,5.5,[ex-.26,3.88,16]));
  add(R,'staklotamno',box(.03,1.3,1.5,[ex-.28,3.05,14.27]));add(R,'staklotamno',box(.03,1.3,1.5,[ex-.28,3.05,17.72]));
  glow(R,'salt',box(.02,1.28,1.64,[ex-.1,3.05,16],[0,0,0],1),'#ffd48a',1.0);rect('V',[ex-.2,3.05,16],[0,.6,0],[0,0,.8],2.2,'#ffcf86',{dir:[-1,0,0]});
  add(R,'lik',xf(figure('prekrizene',.032),{p:[ex-.3,1.72,16.1],r:[0,-PI/2,0]}));
  for(let i=0;i<9;i++)add(R,'mesing',cyl(.009,.009,1.3,[ex-.42,3.05,15.25+i*.185],[0,0,0],6,4));
  panel(R,[ex-.52,3.74,15.1],[0,0,1.8],[0,.28,0],'orah',{res:.07,paint:'salter'});block(ex-.8,13.1,30,18.9);
  // megafoni
  const meg=lathe([[0,0],[.05,0],[.055,.02],[.05,.1],[.06,.13],[.1,.24],[.17,.34],[.18,.345],[.175,.33],[.1,.22],[.055,.12],[0,.11]],20),rim=lathe([[.165,.335],[.18,.335],[.185,.35],[.165,.35]],20);
  for(const [z,ry] of[[12.13,0],[19.87,PI]])for(let r=0;r<4;r++)for(let c=0;c<5;c++){const x=25.1+c*.98+(r%2?.3:-.1),y=1.25+r*.68;const o={p:[x,y,z],r:[PI/2+((r*5+c*3)%5-2)*.05,0,0]};
    const turn=new THREE.Matrix4().makeTranslation(x,0,z).multiply(new THREE.Matrix4().makeRotationY(ry+((r*3+c*7)%5-2)*.07)).multiply(new THREE.Matrix4().makeTranslation(-x,0,-z));
    add(R,'megafon',xf(meg,o).applyMatrix4(turn));add(R,'megcrv',xf(rim,o).applyMatrix4(turn));}
  // kuverta
  add(R,'postolje',box(.5,.98,.5,[22.3,.49,18.95]));{const k=(g,m,o)=>add(R,m,xf(g,{p:[22.3,.985,18.95],r:[0,.3,0]}));k(box(.3,.014,.19,[0,.007,0],[0,0,0],.05),'kuverta');const t=new THREE.Shape();t.moveTo(-.15,-.095);t.lineTo(.15,-.095);t.lineTo(0,.03);const e=new THREE.ExtrudeGeometry(t,{depth:.003,bevelEnabled:false});e.rotateX(PI/2);e.translate(0,.019,0);e.setIndex([...Array(e.attributes.position.count).keys()]);k(e,'kuverta2');}W.anchors.staklo1=[22.3,.98,18.95,.46,.34];block(22.0,18.65,22.6,19.25);
  S(R,[22.3,4.6,17.1],[22.3,1,18.95],.16,2.4,'#ffffff');
  rect('V',[px,5.55,pz],[.75,0,0],[0,0,.75],24,'#f3f6ff');glow(R,'vs',box(1.5,.01,1.5,[px,5.57,pz],[0,0,0],2),'#eef3ff',2.2,{noshadow:1});
  S(R,[27,5.2,15],[27,2.2,12.1],.66,1.35,'#ffffff');S(R,[27,5.2,17],[27,2.2,19.9],.66,1.35,'#ffffff');
  label('postament',R,23.3,1.45,12.13,0);label('oni',R,24.4,1.45,12.13,0);label('kuverta',R,21.55,1.35,19.87,PI);label('salter',R,29.3,1.45,19.87,PI);S(R,[29.1,5,18.4],[29.3,1.45,19.9],.18,1.0,'#fff');S(R,[23.6,5,14],[23.8,1.45,12.1],.24,1.0,'#fff');
  W.probes.push({id:'V',p:[23,1.2,16]});
}
/* ================= VERNISAŽ ================= */
{const R='W',cx=17,cz=16.5;
  for(const x of[15.4,18.6])glow(R,'wl',box(.2,.01,6,[x,3.985,16.5],[0,0,0],2),'#ffffff',2.3,{noshadow:1}),rect('WOV',[x,3.97,16.5],[.1,0,0],[0,0,3],15,'#ffffff');
  S(R,[cx+.9,3.7,cz+.9],[cx,1.1,cz],.16,2.2,'#ffffff');
  add(R,'postolje',box(.44,1.05,.44,[cx,.525,cz],[0,0,0],.1));add(R,'bronca',xf(dropping(),{p:[cx,1.052,cz],s:1.25}));W.anchors.staklo2=[cx,1.05,cz,.4,.36];block(cx-.24,cz-.24,cx+.24,cz+.24);
  const q=.95;for(const s of[-1,1]){add(R,'traka',box(2*q+.05,.003,.05,[cx,.0018,cz+s*q],[0,0,0],.1),{noshadow:1});add(R,'traka',box(.05,.003,2*q,[cx+s*q,.0018,cz],[0,0,0],.1),{noshadow:1});}
  panel(R,[cx+.222,.86,cz+.03],[0,0,-.06],[0,.04,0],'oznaka',{res:.03,paint:'sitno'});
  W.figs=[[15.25,15.4,'vino'],[15.35,17.5,'stoji'],[16.2,18.55,'vino'],[17.9,18.6,'prekrizene'],[18.9,18.9,'vino'],[16.4,14.25,'vino'],[18.6,14.3,'stoji']];
  const V2={vino:figure('vino'),stoji:figure('stoji'),prekrizene:figure('prekrizene')};W.figGeo=V2;
  for(const [x,z,p] of W.figs){add(R,'lik',xf(V2[p],{p:[x,0,z],r:[0,Math.atan2(x-19,z-17),0]}),{proxy:1});disc(x,z,.3);}
  label('vernisaz',R,19.87,1.45,15.5,-PI/2);label('bez-naziva',R,19.87,1.45,14.6,-PI/2);
  W.probes.push({id:'W',p:[16.4,1.2,18]});
}
/* ================= GALERIJA DRUGIH ================= */
{const R='O',pr=[[0,0],[.02,.03],[.04,.026],[.075,.07],[.11,.078],[.145,.045],[.17,.04],[.19,0]];
  const P=[['vozac',8.35],['vlasnik',9.85],['susjed',11.35],['sluzbenik',12.85]];
  for(const [n,x] of P){add(R,'zlato',frame(.78,1.12,pr.map(a=>[a[0]*.7,a[1]*.8]),{p:[x,1.75,13.13]}));panel(R,[x-.39,1.19,13.14],[.78,0,0],[0,1.12,0],'orah',{res:.07,paint:'portret:'+n});S(R,[x,3.3,14.6],[x,1.7,13.1],.36,2.0,'#ffe6be');}
  rect('O',[10.5,3.55,16.5],[2.6,0,0],[0,0,2.2],1.0,'#ffd9c0',{n:10});
  // ogledalo na zapadnom zidu
  add(R,'zlato',frame(1.5,2.15,pr,{p:[7.13,1.4,15.35],r:[0,PI/2,0]}));W.anchors.ogledalo=[7.15,1.4,15.35,1.5,2.15];add(R,'crno',box(.01,2.15,1.5,[7.128,1.4,15.35]));
  panel(R,[7.125,.95,17.25],[0,0,-.78],[0,1.15,0],'oznaka',{res:.07,paint:'dosje'});W.anchors.dosje=[7.13,1.5,16.86];
  S(R,[8.9,3.3,15.35],[8.1,0,15.35],.44,2.0,'#fff0d8');S(R,[8.6,3.3,13.9],[7.3,2.0,14.6],.5,1.4,'#ffe9c8');S(R,[9.0,3.3,16.9],[7.15,1.5,16.9],.26,1.5,'#fff6ea');
  // kabina
  const bx=12.1,bz=19.0;for(const s of[-1,1])add(R,'orah',box(.06,2.3,1.5,[bx+s*.72,1.15,bz+.1]));add(R,'orah',box(1.6,.1,1.6,[bx,2.34,bz+.1]));add(R,'orah',box(1.7,.16,.1,[bx,2.24,18.34]));add(R,'mesing',sphere(.06,[bx,2.45,18.4]));
  add(R,'zastor',xf(curtain(1.36,2.05,{amp:.045,waves:7.5}),{p:[bx,.1,18.42],r:[0,PI,0]}));block(bx-.78,18.25,bx+.78,20);
  for(const s of[-.14,.14]){add(R,'guma',sdfMesh((x,y,z)=>smin(rbox(x,y,z,[0,.035,0],[.045,.032,.13],.03),rbox(x,y,z,[0,.06,-.06],[.04,.055,.06],.03),.03),[-.07,-.01,-.16],[.07,.14,.16],.016).applyMatrix4(new THREE.Matrix4().makeTranslation(bx+s,0,18.5)));}
  ball('O',[bx,1.9,19.2],.08,1.6,'#ff9a5a');panel(R,[bx+.36,2.42,18.33],[-.72,0,0],[0,.17,0],'oznaka',{res:.05,paint:'utijeku'});
  S(R,[bx,3.3,16.6],[bx,1.2,18.4],.46,1.8,'#ffdcb4');
  label('ispovijed',R,13.4,1.45,19.87,PI);label('drugi',R,13.55,1.1,13.13,0,{w:.3,h:.22});S(R,[13.3,3.3,18.2],[13.4,1.4,19.9],.2,1.0,'#ffe6c4');
  W.probes.push({id:'O',p:[8.3,1.1,15.35]});
}
/* ================= PROMJENJIVI POSTAV ================= */
{const R='H';
  for(const x of[10.6,14,17.4])rect('HUS',[x,4.97,9.5],[.14,0,0],[0,0,2.9],6.2,'#fffaf0'),glow(R,'hl',box(.28,.01,5.8,[x,4.975,9.5],[0,0,0],2),'#fffaf0',1.5,{noshadow:1});
  // stupić za promjenu sezone
  add(R,'postolje',box(.34,1.0,.34,[9.0,.5,7.9],[0,0,0],.1));block(8.8,7.7,9.2,8.1);W.anchors.sezona=[9.0,1.0,7.9];
  // 1: lapidarij
  const pos=[[11.1,8.2,.35,1.0,1.7],[12.7,10.9,2.7,.95,1.55],[13.6,7.7,.1,.8,2.05],[15.1,10.4,3.5,1.05,1.35],[16.1,8.0,-.3,.95,1.8],[17.9,10.6,3.0,.9,1.95],[18.2,7.6,-.5,.95,1.5]];
  W.stele=pos;pos.forEach(([x,z,r,w,h],i)=>{const g=sdfMesh((a,b,c)=>{const n=.012*Math.sin(a*9+i)*Math.sin(b*7+i*2)+.006*Math.sin(a*31+b*23+i);let d=rbox(a,b,c,[0,h/2,0],[w/2,h/2,.11],.02);d=smax(d,(b-h*(.93+.1*Math.sin(a*5+i*1.7)+.03*Math.sin(a*17+i))),.03);return d+(Math.abs(c)>.09&&Math.abs(a)<w/2-.06&&b<h-.25?0:n);},[-w/2-.05,-.03,-.16],[w/2+.05,h+.05,.16],.045);
    add(R,'vapnenac',xf(g,{p:[x,0,z],r:[0,r,0]}),{season:1});const c=Math.cos(r),s=Math.sin(r),W2=w*.84,H2=h*.66;
    for(const f of[1,-1])panel(R,[x-c*W2/2*f+s*.126*f,h*.14,z+s*W2/2*f+c*.126*f],[c*W2*f,0,-s*W2*f],[0,H2,0],'vapnenac',{res:.07,paint:'komentar:'+i,season:1,noshadow:1});
    disc(x-c*.28,z+s*.28,.24,{season:1});disc(x+c*.28,z-s*.28,.24,{season:1});disc(x,z,.22,{season:1});});
  for(const [x,z] of[[12,9.4],[15,9.2],[17.4,9.3]])spot('H',[x,4.8,z+1.6],[x,1,z-1.2],.5,.9,'#fff0d4',{season:1});
  stand('lapidarij',R,10.0,11.7,-.6,{season:1});
  // 2: ručnici
  {const g=new THREE.PlaneGeometry(9.2,5.6,92,56);g.rotateX(-PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),e=Math.min(1,(4.6-Math.abs(x))/.4,(2.8-Math.abs(z))/.4);p.setY(i,e*(.05+.012*Math.sin(x*3.1+z*2)+.008*Math.sin(x*9-z*7)));}g.computeVertexNormals();g.translate(14.9,.002,9.5);add(R,'pijesak',g,{season:2});}
  const cols=['r1','r2','r3','r4','r5','r6'];let k=0;for(let r=0;r<3;r++)for(let c=0;c<8;c++){if(r===1&&c===4)continue;const x=11.25+c*1.04,z=7.65+r*1.86,ry=((k*37)%7-3)*.035;
    const g=new THREE.PlaneGeometry(.82,1.62,12,22);g.rotateX(-PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,.085+.008*Math.sin(p.getX(i)*11+k)+.008*Math.sin(p.getZ(i)*7+k*2));g.computeVertexNormals();
    const a=cols[(k*5+r)%6],b=cols[(k*5+r+3)%6],idx=[...g.index.array],A=[],B=[];for(let i=0;i<idx.length;i+=6){const row=Math.floor(i/6/12);((k%3===0?Math.floor(row/3)%2:k%3===1?(row<4||row>17?1:0):(Math.floor((i/6%12)/2)%2))?B:A).push(...idx.slice(i,i+6));}
    for(const [m,ix] of[[a,A],[b,B]]){if(!ix.length)continue;const q=g.clone();q.setIndex(ix);add(R,m,xf(q,{p:[x,0,z],r:[0,ry,0]}),{season:2});}
    if(k%2===0)add(R,'vapnenac',xf(sphere(.09,[0,0,0],14,10),{p:[x-.28,.13,z-.6],s:[1,.62,.8],r:[0,k,0]}),{season:2});else{add(R,'guma',xf(box(.1,.02,.26,[0,0,0],[0,0,0],.05),{p:[x+.2,.11,z+.62],r:[0,.3,0]}),{season:2});add(R,'guma',xf(box(.1,.02,.26,[0,0,0],[0,0,0],.05),{p:[x+.33,.11,z+.6],r:[0,-.1,0]}),{season:2});}k++;}
  {const x=15.4,z=9.5;add(R,'papir',cyl(.022,.022,2.2,[x+.1,1.1,z],[0,0,-.06],10),{season:2});const g=new THREE.ConeGeometry(1.15,.42,16,6,true);for(const [m,o] of[['r2',0],['r5',1]]){const ix=[];const I=g.index.array;const Q=g.attributes.position;for(let i=0;i<I.length;i+=3){let a=0,b=0;for(let j=0;j<3;j++){a+=Q.getX(I[i+j]);b+=Q.getZ(I[i+j]);}const f=Math.floor((Math.atan2(b,a)/(2*PI)+1)*16);if(f%2===o)ix.push(I[i],I[i+1],I[i+2]);}const q=g.clone();q.setIndex(ix);add(R,m,xf(q,{p:[x+.18,2.2,z],r:[0,0,-.06]}),{season:2,dbl:1});}}
  block(10.6,6.8,19.5,8.5,{season:2,soft:1});
  stand('rucnik',R,10.0,11.3,-.6,{season:2});spot('H',[9,4.6,12],[14.5,0,9],.95,.95,'#ffbf85',{season:2,pen:.7,r:.12});
  // 3: obavijesti
  W.notes=[];let m=0;for(let i=0;i<34;i++){const a=i*2.399,rr=.55+Math.sqrt(i)*.62,x=14.3+Math.cos(a)*rr*1.25,z=9.5+Math.sin(a)*rr*.72;if(x<10.3||x>19.3||z<6.8||z>12.2)continue;const y=1.15+((i*13)%10)*.13,ry=a*1.7,w=.42,h=.58,c=Math.cos(ry),s=Math.sin(ry);
    for(const f of[1,-1])panel(R,[x-c*w/2*f+s*.003*f,y,z+s*w/2*f+c*.003*f],[c*w*f,0,-s*w*f],[0,h,0],'papir',{res:.09,paint:'obavijest:'+(m%OBAVIJESTI.length),season:3});
    add(R,'zeljezo',cyl(.0025,.0025,5-y-h,[x,(5+y+h)/2,z],[0,0,0],4,2),{season:3,noshadow:1});m++;}
  for(const x of[12.4,16])spot('H',[x,4.8,11.6],[x+.6,1.4,9],.6,.9,'#fff6e2',{season:3});
  stand('susjedi',R,10.0,11.3,-.6,{season:3});
  W.probes.push({id:'H',p:[9.4,1.0,8.4]});
}
