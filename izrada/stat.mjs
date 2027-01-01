import {WORLD as W} from './svijet.mjs';
let v=0;const by={};for(const s of W.statics){v+=s.g.attributes.position.count;by[s.room]=(by[s.room]||0)+s.g.attributes.position.count;}
let t=0;for(const p of W.panels){const L=a=>Math.hypot(...a);t+=Math.max(2,Math.ceil(L(p.u)/p.res))*Math.max(2,Math.ceil(L(p.v)/p.res));}
console.log('verts',v,by,'panels',W.panels.length,'texels',t,'lights',W.lights.length,'statics',W.statics.length);
const bad=W.statics.filter(s=>{const a=s.g.attributes.position.array;for(const x of a)if(!isFinite(x))return 1;});console.log('NaN',bad.length,bad.map(b=>b.room+b.mat));
