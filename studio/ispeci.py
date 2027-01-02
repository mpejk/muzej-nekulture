# Peče svjetlo i izvozi prostoriju: ispeci.py P [kvaliteta 0..2] [samo=slika]
import sys,os,time,gzip,struct,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from alat import *
from oidn import ocisti
import sobe1
try:import sobe2
except ImportError:sobe2=None
import sobe3,sobe4
IME={'P':'predvorje','U':'ulica','T':'tramvaj','K':'koncert','Z':'zgrada','B':'blagovaonica','S':'ured','R1':'lapidarij','R2':'rucnik','R3':'susjedi','H':'povijest','V':'otvorenje','G':'galerija','O':'ogledalo','L':'sutra','C':'kafic','W':'zahod','X':'vani'}
def sagradi(k):
    ociti();f=next(getattr(m,IME[k]) for m in(sobe1,sobe2,sobe3,sobe4) if m and hasattr(m,IME[k]))
    if k[0]!='R':f()
    else: # promjenjivi postav pisan je za y 0..7, a stoji četiri metra južnije
        s0,v0=SOBE['R']['r'],[list(v) for v in VRATA];SOBE['R']['r']=[s0[0],s0[1]+4,s0[2],s0[3]+4]
        for v in VRATA:
            if v[0]=='y':v[1]+=4
            else:v[2]+=4;v[3]+=4
        f();SOBE['R']['r']=s0;VRATA[:]=v0
        bpy.context.view_layer.update() # bez ovoga su matrice svjetala još jedinične, pa bi sva otišla u ishodište
        for o in bpy.data.objects:
            o.matrix_world=Matrix.Translation((0,-4,0))@o.matrix_world
            if o.get('pivot'):p=list(o['pivot']);p[1]-=4;o['pivot']=p
            if o.get('blic'):b=list(o['blic']);b[1]-=4;b[4]-=4;o['blic']=b
        for q in SUD:
            if 'r' in q:q['r'][1]-=4;q['r'][3]-=4
            else:q['c'][1]-=4
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('m:staklo') and not o.data.materials[0].name.startswith('m:staklorub'):o.visible_shadow=o.visible_diffuse=o.visible_glossy=False;o['staklo']=1
def postavke(s,d=4,den=False):
    S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=s;S.cycles.use_adaptive_sampling=False;S.cycles.max_bounces=d;S.cycles.diffuse_bounces=d;S.cycles.glossy_bounces=2;S.cycles.caustics_reflective=False;S.cycles.caustics_refractive=False;S.cycles.sample_clamp_indirect=6;S.cycles.use_denoising=den
    if not S.world:S.world=bpy.data.worlds.new('w')
    S.world.use_nodes=True;b_=S.world.node_tree.nodes['Background'];b_.inputs[0].default_value=(*NEBO[0],1) if NEBO else (0,0,0,1);b_.inputs[1].default_value=NEBO[1] if NEBO else 1;return S
def spoji(L):
    """Spaja objekte u jedan; zadržava slojeve"""
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0]
    if len(L)>1:bpy.ops.object.join()
    return bpy.context.view_layer.objects.active
def ispeci(k,q=1):
    t0=time.time();S=postavke([16,40,96][q],[3,5,6][q]);lm=[o for o in SVE if o['vrsta']=='lm'];vx=[o for o in SVE if o['vrsta']=='vx' and not o.get('foto')];slike=[o for o in SVE if o.get('foto')];R=[512,1536,2048][q]
    for o in lm:o.data.uv_layers.new(name='lm')
    for o in lm:o.data.uv_layers.active=o.data.uv_layers['lm']
    L=spoji(lm);L.data.uv_layers.active=L.data.uv_layers['lm'];bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=D(60),margin_method='FRACTION',island_margin=2.2/R,area_weight=0,correct_aspect=False,scale_to_bounds=False);bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(margin_method='FRACTION',margin=2.0/R,rotate=True,shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT')
    im=bpy.data.images.new('lm',R,R,float_buffer=True,alpha=False);im.colorspace_settings.name='Non-Color'
    for m in L.data.materials:
        n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
    b=S.render.bake;b.use_pass_direct=True;b.use_pass_indirect=True;b.use_pass_color=False;b.margin=6;b.margin_type='EXTEND';b.target='IMAGE_TEXTURES';b.use_clear=True
    bpy.ops.object.select_all(action='DESELECT');L.select_set(True);bpy.context.view_layer.objects.active=L;bpy.ops.object.bake(type='DIFFUSE');t1=time.time()
    A=np.empty(R*R*4,np.float32);im.pixels.foreach_get(A);A=A.reshape(R,R,4)[...,:3].copy()
    for m in L.data.materials:m.node_tree.nodes.remove(m.node_tree.nodes.active)
    # vrhovi
    b.target='VERTEX_COLORS';S.cycles.samples=[32,128,300][q];bpy.ops.object.select_all(action='DESELECT')
    for o in vx:
        a=o.data.color_attributes.new('svj','FLOAT_COLOR','POINT');o.data.color_attributes.active_color=a;o.select_set(True)
    bpy.context.view_layer.objects.active=vx[0];bpy.ops.object.bake(type='DIFFUSE')
    # posjetitelji sa slika stoje na istom mjestu, pa se svaki osvijetli sam
    for o in slike:
        a=o.data.color_attributes.new('svj','FLOAT_COLOR','POINT');o.data.color_attributes.active_color=a;bpy.ops.object.select_all(action='DESELECT');o.hide_render=False;o.select_set(True);bl=upali_blic(o);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='DIFFUSE');o.hide_render=True;bl and bpy.data.objects.remove(bl,do_unlink=True)
    vx=vx+slike;t2=time.time()
    # panorama za odsjaje
    S.cycles.samples=[16,64,128][q];S.cycles.use_denoising=True;c=bpy.data.cameras.new('c');c.type='PANO';c.panorama_type='EQUIRECTANGULAR' if hasattr(c,'panorama_type') else None;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;x0,y0,x1,y1=SOBE[k[0]]['r'];co.location=PROBA.get(k,((x0+x1)/2,(y0+y1)/2,1.55));co.rotation_euler=(PI/2,0,0)
    S.render.resolution_x=256;S.render.resolution_y=128;S.render.image_settings.file_format='OPEN_EXR';S.render.filepath=f'{V}/izv/{k}_env.exr';os.makedirs(V+'/izv',exist_ok=True);bpy.ops.render.render(write_still=True);e=bpy.data.images.load(S.render.filepath);E=np.empty(256*128*4,np.float32);e.pixels.foreach_get(E);E=E.reshape(128,256,4)[...,:3]
    print(f'{k}: lm {t1-t0:.0f} s, vrhovi {t2-t1:.0f} s, panorama {time.time()-t2:.0f} s');izvezi(k,L,vx,[o for o in SVE if o['vrsta']=='em'] if False else EM(),A,E,tuple(co.location));bpy.data.objects.remove(co,do_unlink=True)
PROBA={'X':(11,-9,2.2),'C':(11.2,1.2,1.55),'H':(23.2,7.6,1.55)}
def EM():return [o for o in bpy.data.objects if o.get('vrsta')=='em']
def zagladi(me,c,n=2):
    e=np.array([x.vertices[:] for x in me.edges]);d=np.bincount(e.ravel(),minlength=len(c)).astype(np.float32)[:,None]
    for _ in range(n):
        s=np.zeros_like(c);np.add.at(s,e[:,0],c[e[:,1]]);np.add.at(s,e[:,1],c[e[:,0]]);c=np.where(d>0,c*.5+.5*s/np.maximum(d,1),c)
    return c
def bilat(A,R):
    """Čišćenje šuma u mapi svjetla: bilateralno u logaritamskom prostoru"""
    from scipy.ndimage import gaussian_filter as g
    l=np.log(A+1e-3);m=(A.sum(-1)>1e-6).astype(np.float32);G=l.mean(-1);out=np.zeros_like(l);w=np.zeros(l.shape[:2],np.float32);g0=g(G*m,1.2)/np.maximum(g(m,1.2),1e-3)
    for dy in range(-4,5):
        for dx in range(-4,5):
            d=dx*dx+dy*dy
            if d>17:continue
            s=np.roll(l,(dy,dx),(0,1));k=np.exp(-d/9)*np.exp(-((np.roll(g0,(dy,dx),(0,1))-g0)/.16)**2)*np.roll(m,(dy,dx),(0,1));out+=s*k[...,None];w+=k
    return np.where(m[...,None]>0,np.maximum(0,np.exp(out/np.maximum(w,1e-6)[...,None])-1e-3),A)
def izvezi(k,L,vx,em,A,E,proba):
    from PIL import Image
    R=A.shape[0];A=np.where(A.sum(-1,keepdims=True)>1e-6,np.maximum(0,ocisti(A)),A);pr=A[A.sum(-1)>1e-5];ras=float(np.percentile(pr.max(-1),99.7));q=np.clip(A/ras,0,1)**(1/2.2)*255+np.random.default_rng(1).random(A.shape)*.9-.45
    os.makedirs(V+'/izv',exist_ok=True);Image.fromarray(np.clip(q+.5,0,255).astype(np.uint8)[::-1]).save(f'{V}/izv/{k}_lm.png')
    bufs=[];pos=[0];H={'soba':k,'raspon':ras,'proba':proba,'dijelovi':[],'sudari':SUD,'natpisi':NAT}
    def sp(a):
        a=np.ascontiguousarray(a);p=pos[0];bufs.append(a.tobytes());n=a.nbytes;z=-n%4;bufs.append(b'\0'*z);pos[0]+=n+z;return p
    # raspon svjetla za vrhove
    vr=[]
    for o in vx:
        c=np.empty(len(o.data.vertices)*4,np.float32);o.data.color_attributes['svj'].data.foreach_get('color',c);c=c.reshape(-1,4)[:,:3];c=zagladi(o.data,c,3 if o.name.startswith('figura') else 1) if len(o.data.edges) else c;vr.append(c)
    rv=float(np.percentile(np.concatenate([c.max(-1) for c in vr]),99.5));H['rasponV']=rv;G={}
    def obradi(o,c,lm):
        me=o.data;me.calc_loop_triangles();T=me.loop_triangles
        if not len(T):return
        li=np.empty(len(T)*3,np.int32);T.foreach_get('loops',li);mi=np.empty(len(T),np.int32);T.foreach_get('material_index',mi);vi=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',vi)
        co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);M4=np.array(o.matrix_world);W=co.reshape(-1,3)@M4[:3,:3].T+M4[:3,3];cn=np.empty(len(me.loops)*3,np.float32);me.corner_normals.foreach_get('vector',cn);N3=np.linalg.inv(M4[:3,:3]).T;N=cn.reshape(-1,3)@N3.T;N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
        uvl=me.uv_layers.get('uv') or next((u for u in me.uv_layers if u.name!='lm'),None);u=np.zeros(len(me.loops)*2,np.float32);uvl and uvl.data.foreach_get('uv',u);u=u.reshape(-1,2);l2=None
        if lm:l2=np.empty(len(me.loops)*2,np.float32);me.uv_layers['lm'].data.foreach_get('uv',l2);l2=l2.reshape(-1,2)
        cv=o.get('cvor');pv=np.array(o.get('pivot',(0,0,0)),np.float32) if cv else None
        flip=np.linalg.det(M4[:3,:3])<0
        for j in np.unique(mi):
            m=me.materials[j];nm=m.name.split('.0')[0] if m.name[:2] in('m:','e:','s:') else m.name
            if o.get('model') and m.name[:2] not in('m:','e:','s:'):nm=f"p:{o['model']}:{m.name.split('.0')[0]}"
            tl=li.reshape(-1,3)[mi==j]
            if flip:tl=tl[:,::-1]
            tl=tl.ravel();G.setdefault((nm,cv or '',lm),[]).append((W[vi[tl]]-(pv if cv else 0),N[tl],u[tl],(l2[tl] if lm else (c[vi[tl]] if c is not None else None)),None if pv is None else pv.tolist()))
    obradi(L,None,True)
    for o,c in zip(vx,vr):obradi(o,c,False)
    for o in em:obradi(o,None,False)
    nt=0
    for (nm,cv,lm),X in G.items():
        p=np.concatenate([x[0] for x in X]);n=np.concatenate([x[1] for x in X]);u=np.concatenate([x[2] for x in X]);z=None if X[0][3] is None else np.concatenate([x[3] for x in X])
        p3=np.stack([p[:,0],p[:,2],-p[:,1]],1).astype(np.float32);n3=np.stack([n[:,0],n[:,2],-n[:,1]],1);n8=np.clip(np.round(n3*127),-127,127).astype(np.int8);a,b=p3.min(0),p3.max(0);d=np.maximum(b-a,1e-4);p16=np.round((p3-a)/d*65535).astype(np.uint16)
        ua,ub=u.min(0),u.max(0);ud=np.maximum(ub-ua,1e-5);u16=np.round((u-ua)/ud*65535).astype(np.uint16);key=[p16,np.zeros((len(p16),1),np.uint16)]
        if z is None:z8=np.zeros((len(p),4),np.uint8)
        elif lm:z8=np.round(np.clip(z,0,1)*65535).astype(np.uint16)
        else:z8=np.concatenate([np.round(np.clip(z/rv,0,1)**(1/2.2)*255).astype(np.uint8),np.zeros((len(p),1),np.uint8)],1)
        rec=np.concatenate([p16.view(np.uint8).reshape(len(p),-1),n8.view(np.uint8).reshape(len(p),-1),u16.view(np.uint8).reshape(len(p),-1),z8.view(np.uint8).reshape(len(p),-1)],1);rr=np.ascontiguousarray(rec).view([('',np.uint8)]*rec.shape[1]).ravel();_,ix,inv=np.unique(rr,return_index=True,return_inverse=True)
        # redoslijed po prvom pojavljivanju radi boljeg sažimanja
        o_=np.argsort(ix);rk=np.empty_like(o_);rk[o_]=np.arange(len(o_));ix=ix[o_];idx=rk[inv.ravel()];tri=idx.reshape(-1,3);tri=tri[(tri[:,0]!=tri[:,1])&(tri[:,1]!=tri[:,2])&(tri[:,0]!=tri[:,2])];nv=len(ix);I=tri.astype(np.uint16 if nv<65536 else np.uint32).ravel();nt+=len(tri)
        q4=np.zeros((nv,4),np.int8);q4[:,:3]=n8[ix];D_={'m':nm,'n':nv,'i':[sp(I),len(I),16 if nv<65536 else 32],'p':[sp(np.concatenate([p16[ix],np.zeros((nv,1),np.uint16)],1)),a.tolist(),d.tolist()],'no':sp(q4),'u':[sp(u16[ix]),ua.tolist(),ud.tolist()]}
        if nm[:2]!='e:':D_['l' if lm else 'c']=sp(z8[ix])
        if cv:D_['cvor']=cv;pz=X[0][4];D_['piv']=[pz[0],pz[2],-pz[1]]
        H['dijelovi'].append(D_)
    # panorama -> ravna mapa za three (u = atan2(z,x), v = asin(y)), RGBE
    h,w=128,256;v,u=np.mgrid[0:h,0:w];la=((v+.5)/h-.5)*PI;lo=((u+.5)/w-.5)*2*PI;X=np.cos(la)*np.cos(lo);Y=np.sin(la);Z=np.cos(la)*np.sin(lo);bx,by,bz=X,-Z,Y;uu=(np.arctan2(bx,by)/(2*PI)+.5)*w-.5;vv=(np.arcsin(np.clip(bz,-1,1))/PI+.5)*h-.5
    Q=E[np.clip(np.round(vv).astype(int),0,h-1),np.round(uu).astype(int)%w];mx=np.maximum(Q.max(-1),1e-9);ex=np.ceil(np.log2(mx));rgbe=np.concatenate([np.clip(Q/2.0**ex[...,None]*255,0,255),np.clip(ex+128,0,255)[...,None]],-1).astype(np.uint8);H['env']=[sp(rgbe),w,h]
    j=json.dumps(H,separators=(',',':')).encode();j+=b' '*(-len(j)%4);raw=struct.pack('<I',len(j))+j+b''.join(bufs);g=gzip.compress(raw,9);open(f'{V}/izv/{k}.bin.gz','wb').write(g);print(f'{k}: {nt} trokuta, {len(H["dijelovi"])} dijelova, {len(g)/1e6:.2f} MB, raspon {ras:.2f}/{rv:.2f}')
if __name__=='__main__':
    K=sys.argv[1]
    if K=='popis':
        os.makedirs(FIG,exist_ok=True);F={}
        for k in(sys.argv[2].split(',') if len(sys.argv)>2 else IME):
            try:sagradi(k);F.update({h:d for h,d in TRAZENE});print(k,len(SVE),'dijelova',len(TRAZENE),'figura',sum(len(o.data.polygons) for o in SVE))
            except StopIteration:print(k,'još nema')
        json.dump(list(F.items()),open(V+'/figpopis.json','w'));print('figura ukupno',len(F),'nedostaje',sum(not os.path.exists(f'{FIG}/{h}.npz') for h in F))
    else:
        sagradi(K)
        if 'slika' in sys.argv:
            a=sys.argv[3:];
        else:ispeci(K,int(sys.argv[2]) if len(sys.argv)>2 else 1)
