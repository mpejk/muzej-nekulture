import fs from 'fs';import {createRequire} from 'module';const require=createRequire('/');const {chromium}=require('playwright');
import {figure,dropping,car,frame,THREE} from './lib.mjs';
const P=['stoji','vino','mobitel','mobitel-sjedi','sjedi','gospoda','vodic','prekrizene'];
const items=P.map((p,i)=>({g:figure(p),x:(i-3.5)*1.0,y:0,z:0,s:1,c:'#2a2a2e',r:i%2?.5:-.3}));
items.push({g:car(.03),x:-1.6,y:0,z:3.6,s:1,c:'#e8e6e2',r:-.5},{g:dropping(),x:2.2,y:0,z:3.6,s:9,c:'#6b4423',r:0});
items.push({g:frame(1,1.4,[[0,0],[.02,.03],[.05,.035],[.08,.07],[.13,.05],[.16,0]]),x:4,y:.9,z:2.4,s:1,c:'#b08a3a',r:-.4});
const d=items.map(o=>({...o,p:[...o.g.attributes.position.array],n:[...o.g.attributes.normal.array],i:[...o.g.index.array],g:0}));
fs.writeFileSync('/tmp/pv.json',JSON.stringify(d));
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const pg=await b.newPage({viewport:{width:1400,height:800}});
pg.on('console',m=>console.log(m.text()));pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.route('http://m/**',r=>{const u=new URL(r.request().url()).pathname;if(u==='/')return r.fulfill({contentType:'text/html',body:`<script type=importmap>{"imports":{"three":"/three.module.js"}}</script><body style=margin:0><script type=module>
import * as T from 'three';const d=await(await fetch('/pv.json')).json();const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(1400,800);document.body.append(R.domElement);R.shadowMap.enabled=true;
const S=new T.Scene();S.background=new T.Color('#cfd2d6');S.add(new T.HemisphereLight('#fff','#889',1.1));const L=new T.DirectionalLight('#fff',2.6);L.position.set(5,8,7);L.castShadow=true;L.shadow.mapSize.set(2048,2048);Object.assign(L.shadow.camera,{left:-7,right:7,top:7,bottom:-7});S.add(L);
const F=new T.Mesh(new T.PlaneGeometry(30,30),new T.MeshStandardMaterial({color:'#bbb'}));F.rotation.x=-Math.PI/2;F.receiveShadow=true;S.add(F);
for(const o of d){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(o.p,3));g.setAttribute('normal',new T.Float32BufferAttribute(o.n,3));g.setIndex(o.i);const m=new T.Mesh(g,new T.MeshStandardMaterial({color:o.c,roughness:.55}));m.position.set(o.x,o.y,o.z);m.rotation.y=o.r;m.scale.setScalar(o.s);m.castShadow=m.receiveShadow=true;S.add(m);}
const C=new T.PerspectiveCamera(38,1400/800,.1,50);C.position.set(0,2.4,9.6);C.lookAt(0,.8,1);R.render(S,C);window.ok=1;</script>`});
 if(u==='/pv.json')return r.fulfill({path:'/tmp/pv.json'});return r.fulfill({path:'node_modules/three/build'+u,contentType:'text/javascript'});});
await pg.goto('http://m/');await pg.waitForFunction('window.ok',{timeout:60000});await pg.screenshot({path:'/tmp/pv.png'});await b.close();
