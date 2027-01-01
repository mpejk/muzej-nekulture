// Pomoćne funkcije za geometriju: kutije, rotacijska tijela, cijevi i mreže iz SDF-a.
import * as THREE from 'three';
export { THREE };
const V=(x,y,z)=>new THREE.Vector3(x,y,z);

export function xf(g,{p=[0,0,0],r=[0,0,0],s=1}={}){
  const m=new THREE.Matrix4().compose(V(...p),new THREE.Quaternion().setFromEuler(new THREE.Euler(...r)),Array.isArray(s)?V(...s):V(s,s,s));
  const c=g.clone();c.applyMatrix4(m);return c;
}
export function box(w,h,d,p=[0,0,0],r=[0,0,0],step=.16){
  const n=a=>Math.max(1,Math.min(60,Math.round(a/step)));
  return xf(new THREE.BoxGeometry(w,h,d,n(w),n(h),n(d)),{p,r});
}
export function cyl(r0,r1,h,p=[0,0,0],r=[0,0,0],seg=16,hs){
  return xf(new THREE.CylinderGeometry(r1,r0,h,seg,hs||Math.max(1,Math.round(h/.16))),{p,r});
}
export function lathe(pts,seg=20,o={}){return xf(new THREE.LatheGeometry(pts.map(a=>new THREE.Vector2(...a)),seg),o);}
export function tube(pts,rad,seg=24,rs=8){
  return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(a=>V(...a))),seg,rad,rs,false);
}
export function sphere(r,p=[0,0,0],w=16,h=12){return xf(new THREE.SphereGeometry(r,w,h),{p});}
// Zastor: valovita ploha duž u, visina h
export function curtain(len,h,{amp=.07,waves=5.5,nx,ny=14}={}){
  nx=nx||Math.round(len/.035);
  const g=new THREE.PlaneGeometry(len,h,nx,ny),a=g.attributes.position;
  for(let i=0;i<a.count;i++){const x=a.getX(i),y=a.getY(i),k=.75+.25*(.5-y/h);
    a.setZ(i,(Math.sin(x*waves*2*Math.PI/1)*.7+Math.sin(x*waves*3.1+1.3)*.3)*amp*k);}
  g.translate(0,h/2,0);g.computeVertexNormals();return g;
}
// Ukrasni okvir: profil povučen oko pravokutnika
export function frame(w,h,prof,o={}){
  // prof: [udaljenost prema van, visina prema promatraču]
  const c=[[-1,-1],[1,-1],[1,1],[-1,1]],pos=[],nor=[],idx=[];
  for(let e=0;e<4;e++){
    const a=c[e],b=c[(e+1)%4],L=(e%2?h:w),n=Math.max(2,Math.round(L/.08));
    const out=e===0?[0,-1]:e===1?[1,0]:e===2?[0,1]:[-1,0];
    const base=pos.length/3;
    for(let i=0;i<=n;i++)for(let j=0;j<prof.length;j++){
      const [d,z]=prof[j],t=i/n;
      const ax=a[0]*(w/2+d),ay=a[1]*(h/2+d),bx=b[0]*(w/2+d),by=b[1]*(h/2+d);
      const orn=(j>0&&j<prof.length-1)?.006*Math.sin((i/n)*L*46):0;
      pos.push(ax+(bx-ax)*t,ay+(by-ay)*t,z+orn);
      const p0=prof[Math.max(0,j-1)],p1=prof[Math.min(prof.length-1,j+1)];
      let nd=-(p1[1]-p0[1]),nz=(p1[0]-p0[0]);const l=Math.hypot(nd,nz)||1;nd/=l;nz/=l;
      nor.push(out[0]*nd,out[1]*nd,nz);
    }
    const m=prof.length;
    for(let i=0;i<n;i++)for(let j=0;j<m-1;j++){const q=base+i*m+j;idx.push(q,q+1,q+m,q+1,q+m+1,q+m);}
  }
  const g=new THREE.BufferGeometry();
  g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));g.setIndex(idx);
  // orijentacija: normala prema +z
  const A=V(),B=V(),C=V(),N=V(),P=g.attributes.position;
  for(let i=0;i<idx.length;i+=3){A.fromBufferAttribute(P,idx[i]);B.fromBufferAttribute(P,idx[i+1]);C.fromBufferAttribute(P,idx[i+2]);
    N.copy(B).sub(A).cross(C.clone().sub(A));const k=idx[i];if(N.x*nor[k*3]+N.y*nor[k*3+1]+N.z*nor[k*3+2]<0){const t=idx[i+1];idx[i+1]=idx[i+2];idx[i+2]=t;}}
  g.setIndex(idx);return xf(g,o);
}

/* ---------- SDF ---------- */
export const len=(x,y,z=0)=>Math.sqrt(x*x+y*y+z*z), clamp=(v,a,b)=>v<a?a:v>b?b:v, mix=(a,b,t)=>a+(b-a)*t;
export const smin=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25;};
export const smax=(a,b,k)=>-smin(-a,-b,k);
export const caps=(x,y,z,a,b,r0,r1=r0)=>{const px=x-a[0],py=y-a[1],pz=z-a[2],bx=b[0]-a[0],by=b[1]-a[1],bz=b[2]-a[2];
  const h=clamp((px*bx+py*by+pz*bz)/(bx*bx+by*by+bz*bz),0,1);return len(px-bx*h,py-by*h,pz-bz*h)-mix(r0,r1,h);};
export const elli=(x,y,z,c,r)=>{const a=(x-c[0])/r[0],b=(y-c[1])/r[1],d=(z-c[2])/r[2],k=len(a,b,d);return (k-1)*Math.min(r[0],r[1],r[2])*(k<.01?1:1);};
export const rbox=(x,y,z,c,h,r)=>{const a=Math.abs(x-c[0])-h[0]+r,b=Math.abs(y-c[1])-h[1]+r,d=Math.abs(z-c[2])-h[2]+r;
  return len(Math.max(a,0),Math.max(b,0),Math.max(d,0))+Math.min(Math.max(a,b,d),0)-r;};
export function poly2(px,py,v){let d=1e9,s=1;for(let i=0,j=v.length-1;i<v.length;j=i++){
  const ex=v[j][0]-v[i][0],ey=v[j][1]-v[i][1],wx=px-v[i][0],wy=py-v[i][1],t=clamp((wx*ex+wy*ey)/(ex*ex+ey*ey),0,1);
  d=Math.min(d,(wx-ex*t)**2+(wy-ey*t)**2);const a=py>=v[i][1],b=py<v[j][1],c=ex*wy>ey*wx;if((a&&b&&c)||(!a&&!b&&!c))s=-s;}return s*Math.sqrt(d);}

export function sdfMesh(f,[x0,y0,z0],[x1,y1,z1],h){
  x0-=1.6*h;y0-=1.6*h;z0-=1.6*h;x1+=1.6*h;y1+=1.6*h;z1+=1.6*h;
  const nx=Math.ceil((x1-x0)/h)+1,ny=Math.ceil((y1-y0)/h)+1,nz=Math.ceil((z1-z0)/h)+1,D=new Float32Array(nx*ny*nz);
  const I=(i,j,k)=>i+nx*(j+ny*k);
  for(let k=0;k<nz;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)D[I(i,j,k)]=f(x0+i*h,y0+j*h,z0+k*h);
  const vid=new Int32Array(nx*ny*nz).fill(-1),pos=[],nor=[],idx=[],e=h*.5;
  for(let k=0;k<nz-1;k++)for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){
    let n=0,sx=0,sy=0,sz=0,mask=0;const c=[];
    for(let q=0;q<8;q++){const d=D[I(i+(q&1),j+(q>>1&1),k+(q>>2&1))];c.push(d);if(d<0)mask|=1<<q;}
    if(mask===0||mask===255)continue;
    for(let a=0;a<8;a++)for(let b=0;b<3;b++){const o=a|(1<<b);if(o===a)continue;if((c[a]<0)===(c[o]<0))continue;
      const t=c[a]/(c[a]-c[o]);n++;sx+=(a&1)+(b===0?t:0);sy+=(a>>1&1)+(b===1?t:0);sz+=(a>>2&1)+(b===2?t:0);}
    const X=x0+(i+sx/n)*h,Y=y0+(j+sy/n)*h,Z=z0+(k+sz/n)*h;
    vid[I(i,j,k)]=pos.length/3;pos.push(X,Y,Z);
    let gx=f(X+e,Y,Z)-f(X-e,Y,Z),gy=f(X,Y+e,Z)-f(X,Y-e,Z),gz=f(X,Y,Z+e)-f(X,Y,Z-e);const l=len(gx,gy,gz)||1;nor.push(gx/l,gy/l,gz/l);
  }
  const quad=(a,b,c,d,fl)=>{if(a<0||b<0||c<0||d<0)return;fl?idx.push(a,b,c,a,c,d):idx.push(a,c,b,a,d,c);};
  for(let k=1;k<nz-1;k++)for(let j=1;j<ny-1;j++)for(let i=1;i<nx-1;i++){const d0=D[I(i,j,k)]<0;
    if(d0!==(D[I(i+1,j,k)]<0))quad(vid[I(i,j-1,k-1)],vid[I(i,j,k-1)],vid[I(i,j,k)],vid[I(i,j-1,k)],d0);
    if(d0!==(D[I(i,j+1,k)]<0))quad(vid[I(i-1,j,k-1)],vid[I(i-1,j,k)],vid[I(i,j,k)],vid[I(i,j,k-1)],d0);
    if(d0!==(D[I(i,j,k+1)]<0))quad(vid[I(i-1,j-1,k)],vid[I(i,j-1,k)],vid[I(i,j,k)],vid[I(i-1,j,k)],d0);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));g.setIndex(idx);return g;
}

/* ---------- Likovi: svi "drugi" isti su tip, mijenja se samo poza ---------- */
export function figure(pose='stoji',h=.034){
  const sit=pose==='sjedi'||pose==='mobitel-sjedi',dy=sit?-.44:0,old=pose==='gospoda';
  const arms={
    stoji:[[-.25,1.08,-.01],[-.24,.83,.05],[.25,1.08,-.01],[.24,.83,.05]],
    vino:[[-.25,1.08,-.02],[-.22,.84,.04],[.26,1.10,.02],[.17,1.16,.25]],
    prekrizene:[[-.25,1.09,.04],[.08,1.10,.17],[.25,1.09,.04],[-.08,1.16,.18]],
    mobitel:[[-.25,1.08,0],[-.1,1.02,.2],[.27,1.16,.08],[.11,1.52,.06]],
    'mobitel-sjedi':[[-.25,1.08,.04],[-.1,.95,.28],[.27,1.16,.08],[.11,1.52,.06]],
    sjedi:[[-.25,1.08,.04],[-.1,.93,.3],[.25,1.08,.04],[.1,.93,.3]],
    gospoda:[[-.23,1.06,.06],[-.2,.9,.24],[.24,1.06,.08],[.22,.9,.3]],
    vodic:[[-.25,1.1,-.06],[-.06,.98,-.16],[.25,1.1,-.06],[.06,.98,-.17]],
  }[pose];
  const k=.045,lean=old?.1:0;
  const f=(x,Y,z0)=>{
    let y=Y-dy, z=z0; if(old&&y>.95)z-=lean*(y-.95)*(y-.95)*3;
    let d=elli(x,y,z,[0,1.615,.025],[.08,.112,.098]);
    d=smin(d,caps(x,y,z,[0,1.40,-.005],[0,1.53,.012],.05),.05);
    if(old){d=smin(d,elli(x,y,z,[0,1.66,-.045],[.095,.1,.1]),.03);}
    let b=caps(x,y,z,[-.14,1.345,0],[.14,1.345,0],.078);
    b=smin(b,rbox(x,y,z,[0,1.13,0],[.175,.27,.105],.09),.07);
    d=smin(d,b,.05);
    if(!sit){ // kaput
      const t=clamp((1.02-y)/.5,0,1),w=mix(.175,old?.25:.215,t),dp=mix(.105,old?.19:.15,t);
      const fold=.008*Math.sin(Math.atan2(z,x)*9)*t;
      const q=rbox(x/w,0,z/dp,[0,0,0],[1,1,1],.85)*Math.min(w,dp)+fold;
      const lo=old?.34:.5; d=smin(d,smax(q,Math.max(y-1.06,lo-y),.05),.05);
      d=smin(d,caps(Math.abs(x),y,z,[.085,.8,0],[.09,.09,-.005],.062,.046),.03);
      d=smin(d,elli(Math.abs(x),y,z,[.09,.045,.05],[.052,.05,.135]),.025);
    }else{
      d=smin(d,caps(Math.abs(x),y,z,[.09,.93,.02],[.105,.93,.44],.088,.068),.06);
      d=smin(d,caps(Math.abs(x),y,z,[.105,.93,.44],[.105,.53,.46],.062,.046),.03);
      d=smin(d,elli(Math.abs(x),y,z,[.105,.485,.51],[.052,.05,.135]),.025);
    }
    const A=arms;
    d=smin(d,caps(x,y,z,[-.2,1.34,0],A[0],.055,.045),k);d=smin(d,caps(x,y,z,A[0],A[1],.045,.035),.025);d=smin(d,elli(x,y,z,A[1],[.042,.045,.045]),.03);
    d=smin(d,caps(x,y,z,[.2,1.34,0],A[2],.055,.045),k);d=smin(d,caps(x,y,z,A[2],A[3],.045,.035),.025);d=smin(d,elli(x,y,z,A[3],[.042,.045,.045]),.03);
    if(pose.startsWith('mobitel'))d=Math.min(d,rbox(x,y,z,[.115,1.56,.05],[.014,.075,.036],.008));
    return Math.max(d,-(Y-.002));
  };
  return sdfMesh(f,[-.42,-.03,-.34],[.42,sit?1.36:1.8,.66],h);
}

export function dropping(h=.006){ // pseći odljev, 1:1
  const pts=[];for(let i=0;i<=110;i++){const t=i/110,a=t*Math.PI*5.4,R=.052*(1-t)**.8+.002;pts.push([Math.cos(a)*R,.018+t*.072,Math.sin(a)*R,.0215*(1-t*.62)]);}
  const f=(x,y,z)=>{let d=1;for(const p of pts){const q=len(x-p[0],y-p[1],z-p[2])-p[3];if(q<d+.012)d=smin(d,q,.006);}
    d=smin(d,caps(x,y,z,[.002,.09,0],[.012,.112,.004],.007,.0015),.006);return Math.max(d+.0012*Math.sin(x*310)*Math.sin(z*270+y*200),-(y-.001));};
  return sdfMesh(f,[-.085,-.006,-.085],[.085,.125,.085],h);
}

export function car(h=.026){
  const side=[[-1.9,.3],[-1.95,.78],[-1.86,.98],[-1.62,1.31],[-1.15,1.37],[-.1,1.37],[.28,1.29],[.98,.96],[1.72,.85],[1.94,.68],[1.96,.3]];
  const winR=[[-1.34,1.0],[-1.28,1.2],[-.58,1.235],[-.58,1.0]],winF=[[-.44,1.0],[-.44,1.235],[-.12,1.235],[.14,1.18],[.5,1.0]];
  const f=(x,y,z)=>{
    const a=Math.abs(z),w=.76-(y>.92?(y-.92)*.42:0)-(y<.45?(.45-y)*.12:0)-Math.max(0,Math.abs(x)-1.5)**2*.32;
    const d2=poly2(x,y,side),dz=a-w;let d=Math.min(Math.max(d2,dz),0)+len(Math.max(d2,0),Math.max(dz,0))-.065;
    // blatobrani
    for(const c of[-1.22,1.24]){const r=len(x-c,y-.315);d=smin(d,Math.max(Math.abs(r-.4)-.035,Math.abs(a-.735)-.05,.34-y),.05);d=smax(d,-Math.max(r-.365,.46-a),.03);}
    // prozori, ulegnuti
    const s=Math.max(Math.min(poly2(x,y,winR),poly2(x,y,winF)),.3-a);d=smax(d,-Math.max(s,-(d+.03)),.022);
    const fr=Math.max(a-.53,Math.max(1.0-y,y-1.25),.25-x);d=smax(d,-Math.max(fr,-(d+.026)),.022);
    const bk=Math.max(a-.5,Math.max(1.04-y,y-1.25),x+1.4);d=smax(d,-Math.max(bk,-(d+.026)),.022);
    for(const c of[-.5,.56])if(y<.96&&y>.42&&a>.5)d=smax(d,-Math.max(Math.abs(x-c)-.006,-(d+.02)),.022);
    // odbojnici, svjetla, retrovizori, kvake
    d=smin(d,rbox(x,y,z,[1.93,.5,0],[.1,.1,.7],.07),.03);d=smin(d,rbox(x,y,z,[-1.93,.52,0],[.1,.11,.7],.07),.03);
    d=smin(d,elli(x,y,a,[1.84,.73,.55],[.12,.075,.15]),.015);d=smin(d,elli(x,y,a,[-1.93,.8,.6],[.06,.1,.1]),.015);
    d=smin(d,elli(x,y,a,[.55,1.03,.88],[.06,.07,.1]),.03);
    for(const c of[-.34,.34])d=smin(d,rbox(x,y,a,[c-.9*0-.55*(c>0)+.0,.93,.8],[.085,.014,.02],.012),.012);
    // kotači
    for(const c of[-1.22,1.24]){const r=len(x-c,y-.315);let q=smax(r-.315,Math.abs(a-.66)-.095,.03);q=smax(q,-Math.max(r-.21,.71-a),.02);
      q=Math.min(q,Math.max(r-.215,Math.abs(a-.67)-.05+.025*Math.cos(Math.atan2(y-.315,x-c)*5)));q=smin(q,elli(x-c,y-.315,a,[0,0,.725],[.05,.05,.03]),.02);d=Math.min(d,q);}
    return d;
  };
  return sdfMesh(f,[-2.14,-.03,-1.04],[2.16,1.5,1.04],h);
}
