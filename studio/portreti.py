# Osam portreta „ulje na platnu“: lik (MakeHuman) + kostim i rekvizit -> Cycles -> slikarski filtar. portreti.py <ime> [uzoraka]
import sys,os;V2=os.environ.get('RAD','/tmp/claude-0/s/507041727450/scratchpad/v2');sys.path.insert(0,V2+'/alati')
from figure import *
import time,random
IZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stranica/s/port/');os.makedirs(IZ,exist_ok=True);os.makedirs(V2+'/port',exist_ok=True)
lin=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5))
def mat(b,h=.6,m=0.,e=0,pro=0,sub=0,sum_=0):
    M=bpy.data.materials.new('x');M.use_nodes=True;p=M.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*lin(b),1);p.inputs['Roughness'].default_value=h;p.inputs['Metallic'].default_value=m
    if e:p.inputs['Emission Color'].default_value=(*lin(b),1);p.inputs['Emission Strength'].default_value=e
    if pro:p.inputs['Transmission Weight'].default_value=pro
    if sub:p.inputs['Sheen Weight'].default_value=sub;p.inputs['Sheen Tint'].default_value=(*[min(1,c*3+.1) for c in lin(b)],1)
    if sum_:n=M.node_tree.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sum_;bu=M.node_tree.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.5;bu.inputs['Distance'].default_value=.01;M.node_tree.links.new(n.outputs[0],bu.inputs['Height']);M.node_tree.links.new(bu.outputs[0],p.inputs['Normal'])
    return M
def ob(vs,fs,m,gl=True,ime='o'):
    me=bpy.data.meshes.new(ime);me.from_pydata([tuple(v) for v in vs],[],fs);me.update();o=bpy.data.objects.new(ime,me);bpy.context.scene.collection.objects.link(o);me.materials.append(m)
    if gl:[setattr(p,'use_smooth',True) for p in me.polygons]
    return o
def cijev(T,r,m,n=10,zatv=False,glat=0):
    T=[Vector(t) for t in T]
    if glat:
        Q=[];N=len(T)
        for i in range(N if zatv else N-1):
            a,b,c,d=(T[(i+k)%N] if zatv else T[min(N-1,max(0,i+k))] for k in(-1,0,1,2))
            for j in range(glat):t=j/glat;Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
        T=Q+([] if zatv else [T[-1]])
    N=len(T);vs=[];fs=[];u=None
    for i,p in enumerate(T):
        d=((T[(i+1)%N]-T[i-1]) if zatv else (T[min(N-1,i+1)]-T[max(0,i-1)])).normalized()
        if u is None:u=d.orthogonal().normalized()
        u=(u-d*u.dot(d)).normalized();w=d.cross(u);q=r(i/max(1,N-1)) if callable(r) else r;vs+=[p+(u*math.cos(2*math.pi*k/n)+w*math.sin(2*math.pi*k/n))*q for k in range(n)]
    for i in range(N if zatv else N-1):
        for k in range(n):a,b=i*n+k,i*n+(k+1)%n;j=(i+1)%N;fs.append((a,b,j*n+(k+1)%n,j*n+k))
    if not zatv:fs+=[tuple(range(n))[::-1],tuple(range((N-1)*n,N*n))]
    return ob(vs,fs,m)
def kugla(p,r,m,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=r,location=p);o=bpy.context.object;o.scale=s;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def kutija(p,d,m,rot=(0,0,0),rub=.004):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p,rotation=[math.radians(a) for a in rot]);o=bpy.context.object;o.scale=d;o.data.materials.append(m);b=o.modifiers.new('b','BEVEL');b.width=rub;b.segments=3;return o
def prsten(c,R,r,m,ex=Vector((1,0,0)),ey=Vector((0,0,1)),n=72,nr=14):return cijev([c+ex*R*math.cos(2*math.pi*i/n)+ey*R*math.sin(2*math.pi*i/n) for i in range(n)],r,m,nr,True)
def ovratnik(c,r0=.062,r1=.155,val=26,h=.035,nag=-.02,m=None):
    """nabrani bijeli ovratnik"""
    vs=[];fs=[];n=val*12
    for k,(r,a) in enumerate([(r0,.35),(r0+(r1-r0)*.35,.7),(r0+(r1-r0)*.7,.95),(r1,1.)]):
        for i in range(n):t=2*math.pi*i/n;vs.append(c+Vector((r*math.cos(t),r*math.sin(t)*.92-.006*k,h*.5*a*math.sin(val*t)+nag*(r-r0)/(r1-r0)*(1 if math.sin(t)>0 else 1.9))))
    for k in range(3):
        for i in range(n):fs.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    o=ob(vs,fs,m or mat('#e9e2d2',.85,sub=.3));s=o.modifiers.new('s','SOLIDIFY');s.thickness=.0035;return o
def oboji_kosu(o,b,jak=1.):
    for s in o.material_slots:
        nt=s.material.node_tree
        for p in [n for n in nt.nodes if n.type=='BSDF_PRINCIPLED']:
            i=p.inputs['Base Color'];L=i.links[0] if i.links else None;mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1
            if L:
                hs=nt.nodes.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=0;hs.inputs['Value'].default_value=2.4*jak;nt.links.new(L.from_socket,hs.inputs['Color']);nt.links.new(hs.outputs[0],mx.inputs[6])
            else:mx.inputs[6].default_value=(1,1,1,1)
            mx.inputs[7].default_value=(*lin(b),1);nt.links.new(mx.outputs[2],i);p.inputs['Roughness'].default_value=.5
def presvuci(o,m):
    for s in o.material_slots:s.material=m
def osoba(poza={},odjeca='#1d1a18',kosa_b=None,**k):
    b,rig,dod=lik(**k);P={**STOJI,**poza};usmjeri(rig,{q:v for q,v in P.items() if not q.startswith('uv_')});prsti(rig,poza.get('uv_p',28));bpy.context.view_layer.update();J={p.name:rig.matrix_world@p.head for p in rig.pose.bones};J.update({p.name+'_vrh':rig.matrix_world@p.tail for p in rig.pose.bones});K=mat(odjeca,.72,sub=.6,sum_=60)
    for o in dod:
        if not o:continue
        if 'suit' in o.name:presvuci(o,K)
        if kosa_b and any(h in o.name for h in('short','bob','long','pony','braid','afro','eyebrow')):oboji_kosu(o,kosa_b)
    return b,rig,dod,J
def svjetla(c,gl=82,to=(1,.86,.68)):
    def L(p,e,s,col,q=c):l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=s;l.color=col;o=bpy.data.objects.new('l',l);bpy.context.scene.collection.objects.link(o);o.location=p;o.rotation_euler=(q-o.location).to_track_quat('-Z','Y').to_euler()
    L((c.x-1.25,c.y-1.0,c.z+1.0),gl,.55,to);L((c.x+1.7,c.y-.9,c.z+.0),gl*.13,1.6,(.62,.74,1));L((c.x+1.0,c.y+.9,c.z+.8),gl*.4,.5,(1,.8,.6))
def pozadina(c,a,b):
    M=mat(a,1);nt=M.node_tree;p=nt.nodes['Principled BSDF'];n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.7;n.inputs['Detail'].default_value=5;r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.34;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=(*[1.7*q for q in lin(a)],1);r.color_ramp.elements[1].color=(*[1.5*q for q in lin(b)],1);nt.links.new(n.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],p.inputs['Base Color']);q=bpy.data.objects;ob([(c.x-3,c.y+.75,c.z-3),(c.x+3,c.y+.75,c.z-3),(c.x+3,c.y+.75,c.z+3),(c.x-3,c.y+.75,c.z+3)],[(0,1,2,3)],M,False)
ZL=lambda:mat('#c9962e',.28,1);KOSA=lambda o:None
def slikaj(ime,c,ud=1.95,dx=.3,visi=.02,gleda=(0,0,-.1),uz=96):
    S=bpy.context.scene;cam=bpy.data.cameras.new('c');cam.lens=68;co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;g=c+Vector(gleda);co.location=(c.x+dx,c.y-ud,c.z+visi);co.rotation_euler=(g-co.location).to_track_quat('-Z','Y').to_euler()
    S.render.engine='CYCLES';S.cycles.samples=uz;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=5;S.render.threads_mode='FIXED';S.render.threads=int(os.environ.get('NITI','2'));S.render.resolution_x=768 if ime=='mrtva' else 752;S.render.resolution_y=1024 if ime=='mrtva' else 944;S.render.filepath=f'{V2}/port/{ime}.png';S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.03,.024,.018,1);bpy.ops.render.render(write_still=True)
E='expression_';X=lambda **k:{a.replace('_','-') if 0 else a:v for a,v in k.items()}
B2=lambda a,v:{f'caucasian/{a.replace("*",s)}':v for s in(('left','right') if '*' in a else ('',))}
def iz(**k):
    r={}
    for a,v in k.items():
        a=a.replace('_','-');sv=a.startswith(('eye','nose'));pre='eyebrows-' if a.startswith('eyebrows') else 'eye-' if a.startswith('eye') else 'nose-' if a.startswith('nose') else ''
        if pre and a not in('nose-compression','nose-depression'):
            for s in('left','right'):r[f'caucasian/{pre}{s}-{a[len(pre):]}']=v
        else:r['caucasian/'+a]=v
    return r
def vozac(u):
    b,r,d,J=osoba({'upperarm_r':(-.34,-.62,-.9),'lowerarm_r':(.18,-.95,.42),'hand_r':(.3,-.6,.6),'upperarm_l':(.34,-.62,-.9),'lowerarm_l':(-.18,-.95,.42),'hand_l':(-.3,-.6,.6),'uv_p':60,'head':(.06,-.1,1)},'#23130f','#2a211c',spol=1,dob=.7,tez=.8,mis=.55,koza='middleage_caucasian_male',kosa='short04',obrve='eyebrow008',odj=['male_elegantsuit01'],crte={'nose/nose-volume-incr':.8,'nose/nose-hump-incr':.5},izraz=iz(eyebrows_down=1,mouth_compression=.8,nose_elevation=.5,eye_slit=.3))
    c=J['head']+Vector((0,-.05,.1));ovratnik(J['neck_01']+Vector((0,-.025,.035)));S_=[sum((J[f'{q}_0{k}_{r_}'] for q in('index','middle','ring') for k in(1,2,3)),Vector())/9 for r_ in 'lr'];S_=[q+Vector((0,.012,0)) for q in S_];w=(S_[0]+S_[1])/2;R=(S_[0]-S_[1]).length/2;ex=(S_[0]-S_[1]).normalized();ey=Vector((0,.42,.9)).normalized();kz=mat('#17110d',.35);prsten(w,R,.0135,kz,ex,ey);n=ex.cross(ey);kugla(w+n*.01,.05,kz,(1,.45,1));[cijev([w,w+(ex*math.cos(a)+ey*math.sin(a))*R],.0095,ZL()) for a in(-math.pi/2,-.62,math.pi+.62)]
    pozadina(c,'#120c08','#3b2414');svjetla(c);slikaj('vozac',c,1.6,.3,.1,(0,0,-.17),u)
def pas(u):
    b,r,d,J=osoba({'upperarm_r':(-.25,-.35,-1),'lowerarm_r':(.55,-.9,.05),'hand_r':(.7,-.6,-.1),'upperarm_l':(.2,-.3,-1),'lowerarm_l':(-.55,-.9,-.1),'hand_l':(-.6,-.6,-.25),'head':(-.12,-.05,1)},'#4a1318','#c9a25a',spol=0,dob=.6,tez=.62,koza='middleage_caucasian_female',kosa='ponytail01',obrve='eyebrow010',odj=['female_elegantsuit01'],izraz=iz(mouth_corner_puller=1,eyebrows_up=.7,mouth_parling=.5,eye_slit=.3))
    c=J['head']+Vector((0,-.05,.08));bis=mat('#efe6d4',.25);N=J['neck_01'];[kugla(N+Vector((.068*math.cos(a),.058*math.sin(a)-.022,-.012-.022*(-math.sin(a)+1)/2)),.0095,bis) for a in(2*math.pi*i/26 for i in range(26))]
    # pas: krzno iz niti
    p=Vector((c.x+.13,c.y-.2,c.z-.36));kr=mat('#8a5a30',.9);bj=mat('#e6dccb',.9);cr=mat('#0c0a09',.18);D=[kugla(p,.1,kr,(1,.95,.95)),kugla(p+Vector((0,-.085,-.03)),.055,bj,(1,1.15,.85)),kugla(p+Vector((0,.05,-.2)),.15,kr,(.95,.9,1.25)),kugla(p+Vector((0,-.06,-.19)),.08,bj,(.9,.7,1.3))];uh=[kugla(p+Vector((s*.095,.0,.02)),.055,kr,(.42,.8,1.25)) for s in(-1,1)]
    kugla(p+Vector((0,-.152,-.012)),.018,cr,(1.25,.8,.85));[kugla(p+Vector((s*.042,-.098,.042)),.0165,cr) for s in(-1,1)];kugla(p+Vector((.004,-.128,-.078)),.022,mat('#c8555a',.3),(.8,.5,1.5))
    for i,(o,n,l) in enumerate([(D[0],5200,.016),(D[1],2600,.007),(D[2],6500,.022),(D[3],2600,.02),(uh[0],1700,.022),(uh[1],1700,.022)]):
        o.modifiers.new('h','PARTICLE_SYSTEM');s=o.particle_systems[0].settings;s.type='HAIR';s.count=n;s.hair_length=l;s.hair_step=4;s.child_type='INTERPOLATED';s.rendered_child_count=9;s.root_radius=.9;s.radius_scale=.0035;s.clump_factor=.4;s.roughness_2=.02;s.effector_weights.gravity=0;s.brownian_factor=.01
    cijev([J['hand_r_vrh'],J['hand_r_vrh']+Vector((.06,-.06,-.1)),p+Vector((-.06,-.03,-.085))],.006,mat('#b01d18',.5),8,False,6);prsten(p+Vector((0,.0,-.095)),.088,.008,mat('#b01d18',.5),ey=Vector((0,.95,.3)))
    pozadina(c,'#141410','#3a3a24');svjetla(c);slikaj('pas',c,1.6,.22,.05,(.035,0,-.165),u)
def susjed(u):
    """Viri kroz procijep između dviju navučenih zavjesa; prstima drži rub"""
    b,r,d,J=osoba({'upperarm_l':(.18,-.42,-1),'lowerarm_l':(-.12,-.42,1),'hand_l':(-.25,-.55,.9),'uv_l':38,'head':(-.1,-.1,1)},'#3a3428','#b9b2a6',spol=1,dob=.97,tez=.42,koza='old_caucasian_male',kosa='short04',obrve='eyebrow006',odj=['male_casualsuit04'],crte={'nose/nose-scale-vert-incr':.7,'nose/nose-point-down':.6},izraz=iz(eye_slit=.15,eyebrows_up=.6,mouth_pursing=.7))
    c=J['head']+Vector((0,-.05,.08));H=(J['index_02_l']+J['ring_02_l'])/2;print('šaka',tuple(round(q,3) for q in H-c));z=mat('#1d4031',.8,sub=.8);n,m=90,40;Y=c.y-.215
    for s_ in(-1,1):
        vs=[]
        for j in range(m+1):
            for i in range(n+1):
                x=i/n;h=j/m;v=-.85+h*1.6;otv=.006+.036*math.exp(-((v-.01)/.15)**2)+.05*max(0,v-.3);e=(1-x)**3;vs.append((c.x+.016+s_*(otv+x*.72),Y-.022*e+.026*math.sin(x*58+s_+.6*math.sin(h*5))*(1-.75*e)+.006*math.sin(h*17+s_)*e,c.z+v))
        ob(vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)],z)
    ko=mat('#b98363',.55,sub=.2)
    for i,(dz,l_) in enumerate(((-.108,.038),(-.1265,.043),(-.145,.041),(-.162,.033))):
        x0=c.x+.016+.006+.036*math.exp(-((dz-.01)/.15)**2);q=[(x0-.012,Y+.03,c.z+dz),(x0-.014,Y-.022,c.z+dz+.002),(x0+.012,Y-.041,c.z+dz+.001),(x0+l_,Y-.036,c.z+dz-.006)];cijev(q,lambda t:.0088-.0018*t+.0007*math.exp(-((t-.62)/.07)**2),ko,14,False,8);kugla(q[-1],.007,ko);kugla((x0+l_-.003,Y-.0418,c.z+dz-.005),.0042,mat('#d9b39a',.3),(1.15,.4,.9))
    pozadina(c,'#1a140d','#4a3822');svjetla(c,60);l=bpy.data.lights.new('f','AREA');l.energy=26;l.size=.2;l.color=(1,.88,.7);o=bpy.data.objects.new('f',l);bpy.context.scene.collection.objects.link(o);o.location=(c.x+.06,c.y-1.7,c.z+.25);o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler();slikaj('susjed',c,1.15,.03,.02,(.0,0,-.07),u)
def sluzbenica(u):
    b,r,d,J=osoba({'upperarm_r':(-.3,-.55,-.8),'lowerarm_r':(.25,-.75,.85),'hand_r':(.1,-.5,.9),'upperarm_l':(.2,-.3,-1),'lowerarm_l':(-.6,-.9,.1),'hand_l':(-.6,-.5,.0),'uv_p':55,'head':(.08,.06,1)},'#20303c','#6b2a1c',spol=0,dob=.78,tez=.68,koza='middleage_caucasian_female',kosa='ponytail01',obrve='eyebrow003',odj=['female_elegantsuit01'],crte={'nose/nose-hump-incr':.5},izraz=iz(eye_slit=.9,eyebrows_up=.9,mouth_corner_puller=0,mouth_depression=.8,mouth_compression=.5))
    c=J['head']+Vector((0,-.05,.08));ovratnik(J['neck_01']+Vector((0,-.02,.02)),.06,.125,20,.022);o=J['head']+Vector((0,-.1,.05));[prsten(o+Vector((s*.034,-.012,0)),.026,.0024,ZL(),ey=Vector((0,-.12,.82)),nr=8) for s in(-1,1)];cijev([o+Vector((-.009,-.014,.004)),o+Vector((0,-.018,.009)),o+Vector((.009,-.014,.004))],.002,ZL(),8,False,5);[cijev([o+Vector((s*.06,-.012,.003)),o+Vector((s*.076,.03,.008)),o+Vector((s*.08,.09,.0))],.002,ZL(),8,False,5) for s in(-1,1)]
    H=J['hand_r']*.4+J['hand_r_vrh']*.6+Vector((0,-.035,0));cijev([H+Vector((0,0,-.1)),H+Vector((0,0,-.06)),H+Vector((0,0,.0)),H+Vector((0,0,.045)),H+Vector((0,0,.075))],lambda t:.030 if t<.16 else .012 if t<.6 else .021,mat('#5a2c14',.3),24);kutija(H+Vector((0,0,-.11)),(.075,.05,.03),mat('#2a1810',.4));kutija(H+Vector((0,0,-.129)),(.07,.045,.008),mat('#9c1512',.5))
    G=J['hand_l_vrh']+Vector((0,-.045,.0));cijev([G+Vector((0,0,-.045)),G+Vector((0,0,-.044)),G+Vector((0,0,.045))],.038,mat('#d6cdb8',.25),32);prsten(G+Vector((.045,0,0)),.024,.006,mat('#d6cdb8',.25));cijev([G+Vector((0,0,.0451)),G+Vector((0,0,.0455))],.034,mat('#1c0e07',.15),32)
    pozadina(c,'#0e1213','#2c3a36');svjetla(c);slikaj('sluzbenica',c,1.6,.28,.03,(.0,0,-.155),u)
def strucnjak(u):
    b,r,d,J=osoba({'upperarm_r':(-.3,-.42,-1),'lowerarm_r':(.55,-.72,.78),'hand_r':(.9,-.35,.4),'upperarm_l':(.34,-.42,-1),'lowerarm_l':(-.3,-.8,.62),'hand_l':(-.15,-.35,.95),'uv_p':68,'head':(-.1,.06,1)},'#3b2c16','#3a2a1c',spol=1,dob=.55,tez=.6,mis=.4,koza='young_caucasian_male',kosa='short02',obrve='eyebrow002',odj=['male_elegantsuit01'],crte={'nose/nose-point-up':.5},izraz=iz(eyebrows_down=1,eye_slit=.35,mouth_open=.85,mouth_elevation=.5,nose_compression=.6))
    p=r.pose.bones
    for i in('01','02','03'):q=p[f'index_{i}_r'];q.rotation_euler=(0,0,0)
    bpy.context.view_layer.update();c=J['head']+Vector((0,-.05,.08));ovratnik(J['neck_01']+Vector((0,-.025,.03)),.064,.15,30,.03)
    H=J['hand_l_vrh']+Vector((.0,-.028,.072));kutija(H,(.074,.009,.15),mat('#101012',.2),(-8,0,-10));kutija(H+Vector((0,-.0062,.0)),(.066,.003,.136),mat('#8fa6b8',.3,0,.9),(-8,0,-10),.001);R=Euler((math.radians(-8),0,math.radians(-10))).to_matrix();ob([H+R@Vector(q) for q in((-.017,-.0085,.022),(-.017,-.0085,-.022),(.022,-.0085,0))],[(0,1,2)],mat('#ff2a1a',.5,0,2.2),False)
    for k in range(18):a=math.pi+.55+k/17*(math.pi-1.1);o=J['neck_01']+Vector((.15*math.cos(a),-.06+.11*math.sin(a),-.045+.11*math.sin(a)));prsten(o,.0125,.0032,ZL(),Vector((1,0,0)) if k%2 else Vector((0,.7,.7)),Vector((0,.5,.86)),24,8)
    pozadina(c,'#14100a','#4a3517');svjetla(c);slikaj('strucnjak',c,1.62,.26,.0,(-.02,0,-.12),u)
def pusacica(u):
    b,r,d,J=osoba({'upperarm_r':(-.3,-.55,-.85),'lowerarm_r':(.02,-.35,1),'hand_r':(-.25,-.1,1),'upperarm_l':(.2,-.35,-1),'lowerarm_l':(-.95,-.5,.15),'hand_l':(-1,-.2,.1),'uv_p':18,'head':(.16,.08,1),'neck_01':(.05,-.1,1)},'#101014','#7c2e16',spol=0,dob=.85,tez=.3,koza='old_caucasian_female',kosa='long01',obrve='eyebrow011',odj=['female_elegantsuit01'],crte={'nose/nose-scale-vert-incr':.4},izraz=iz(mouth_pursing=.8,eye_slit=.8,eyebrows_extern_up=.9))
    c=J['head']+Vector((0,-.05,.08));bis=mat('#efe6d4',.25);N=J['neck_01']
    for q in range(3):[kugla(N+Vector(((.07+.012*q)*math.cos(a),(.06+.008*q)*math.sin(a)-.022,-.005-.02*q-.03*(1-math.sin(a))/2)),.0078,bis) for a in(2*math.pi*i/34 for i in range(34))]
    H=(J['index_03_r']+J['middle_03_r'])/2;D=Vector((.55,-.55,.35)).normalized();cijev([H-D*.02,H+D*.028],.0046,mat('#c98a3c',.7),14);cijev([H+D*.028,H+D*.078],.0046,mat('#f0ece2',.8),14);cijev([H+D*.078,H+D*.0845],.0045,mat('#ff5a18',.9,0,5),14);global VRH;VRH=H+D*.086
    pozadina(c,'#100d10','#33232a');svjetla(c);slikaj('pusacica',c,1.55,.27,.03,(-.04,0,-.115),u)
    from bpy_extras.object_utils import world_to_camera_view as w2c;q=w2c(bpy.context.scene,bpy.context.scene.camera,VRH);open(f'{V2}/port/pusacica.txt','w').write(f'{q.x} {1-q.y}')
def gost(u):
    b,r,d,J=osoba({'upperarm_r':(-.5,-.45,-.6),'lowerarm_r':(-.05,-.3,1),'hand_r':(.05,-.2,1),'upperarm_l':(.35,-.5,-.9),'lowerarm_l':(-.45,-.9,.3),'hand_l':(-.4,-.6,.5),'uv_p':66,'head':(-.1,.05,1)},'#2b2218','#5b4636',spol=1,dob=.72,tez=1.,mis=.35,koza='middleage_caucasian_male',kosa='short01',obrve='eyebrow005',odj=['male_elegantsuit01'],crte={'nose/nose-volume-incr':1,'nose/nose-width2-incr':.6},izraz=iz(mouth_open=.55,eyebrows_up=.5,eyebrows_inner_up=.4,nose_elevation=.5,mouth_eversion=.4))
    c=J['head']+Vector((0,-.05,.08));N=J['neck_01'];sv=mat('#f0eadc',.9,sub=.3);vs=[];n=26;m=22
    for j in range(m+1):
        for i in range(n+1):x=i/n*2-1;h=j/m;w=.05+.135*h**.7;vs.append((N.x+x*w,N.y-.085-.13*min(1,h*1.5)+.07*abs(x)**2*(.6+h)+.008*math.sin(x*9+h*3)*h,N.z+.012-.30*h+.02*abs(x)*h))
    o=ob(vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)],sv);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.004;[kugla((N.x+x,N.y-.215,N.z-z),.012*q,mat('#8c2312',.5),(1,.2,1.3)) for x,z,q in((.03,.13,1),(-.04,.17,.8),(.055,.2,.6))]
    def pribor(H,vil,nag):
        M=mat('#d9d6cf',.18,1);T=lambda x,z:H+Vector((x+nag*z,-.035,z));cijev([T(0,-.09),T(0,0),T(0,.055)],lambda t:.0075-.004*t,M,12)
        if vil:cijev([T(0,.055),T(0,.075)],.012,M,12);[cijev([T(x*.5,.07),T(x,.09),T(x,.14)],.0026,M,8) for x in(-.0135,-.0045,.0045,.0135)]
        else:kutija(T(0,.105),(.022,.003,.11),M,(0,math.degrees(math.atan(nag)),0),.002)
    pribor(J['hand_r']*.35+J['hand_r_vrh']*.65,True,-.1);pribor(J['hand_l']*.35+J['hand_l_vrh']*.65,False,.12);pozadina(c,'#150d0a','#472014');svjetla(c);slikaj('gost',c,1.75,.22,.03,(-.02,0,-.15),u)
def majka(u):
    """Gleda u mobitel i smješka se; djeteta nema na slici, ali je po slici crtalo (sarano)"""
    b,r,d,J=osoba({'upperarm_r':(-.42,-.5,-.8),'lowerarm_r':(-.1,-.75,.85),'hand_r':(.05,-.35,.95),'uv_p':66,'upperarm_l':(.3,-.2,-1),'lowerarm_l':(-.5,-.9,-.35),'hand_l':(-.6,-.6,-.3),'head':(-.16,-.1,1),'neck_01':(-.04,-.14,1)},'#2f4a3a','#c08a3c',spol=0,dob=.58,tez=.6,koza='middleage_caucasian_female',kosa='ponytail01',obrve='eyebrow010',odj=['female_elegantsuit01'],izraz=iz(mouth_corner_puller=.9,eyebrows_up=.6,eye_slit=.5))
    c=J['head']+Vector((0,-.05,.08));ovratnik(J['neck_01']+Vector((0,-.025,.03)),.06,.125,26,.026);zl=ZL();[prsten(J['head']+Vector((s_*.074,-.035,-.03)),.024,.0026,zl,ey=Vector((0,.3,.95)),nr=8) for s_ in(-1,1)]
    H=J['hand_r_vrh']+Vector((.004,-.022,.055));R=(-4,0,24);M3=Euler([math.radians(a) for a in R]).to_matrix();kutija(H,(.074,.009,.152),mat('#d9a5a0',.25,.2),R);[cijev([H+M3@Vector((-.021+.0,-.0045,.055-i*.026)),H+M3@Vector((-.021,-.0075,.055-i*.026))],.0095,mat('#0c0c0e',.1),20) for i in(0,1)]
    l=bpy.data.lights.new('e','AREA');l.energy=1.6;l.size=.12;l.color=(.7,.85,1);o=bpy.data.objects.new('e',l);bpy.context.scene.collection.objects.link(o);o.location=H+Vector((.03,.03,.02));o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler()
    pozadina(c,'#0e1316','#2c3c44');svjetla(c,88);slikaj('majka',c,1.62,.08,.03,(-.03,0,-.135),u)
def sarano(a):
    """dječje črčkarije flomasterom preko gotove slike: brkovi, naočale, sunce, auto i dijete na krovu"""
    from PIL import Image,ImageDraw,ImageFilter
    K=3;W,H=a.size;q=random.Random(5);o=a.convert('RGB').resize((W*K,H*K),3)
    def crta(T,b,w=7,zatv=False,pr=.9):
        nonlocal o
        T=[Vector((x,y,0)) for x,y in T];T=T+[T[0]] if zatv else T;P=[];N=len(T);f1,f2=q.random()*9,q.random()*9
        for i in range(N-1):
            A,B,C,D=(T[min(N-1,max(0,i+j))] for j in(-1,0,1,2))
            for j in range(24):t=j/24;v=.5*((2*B)+(C-A)*t+(2*A-5*B+4*C-D)*t*t+(3*B-A-3*C+D)*t**3);e=(i+t)*2.2;P.append(((v.x+1.6*math.sin(e*2.1+f1))*K,(v.y+1.6*math.sin(e*1.7+f2))*K))
        P.append((T[-1].x*K,T[-1].y*K));m=Image.new('L',o.size,0);dr=ImageDraw.Draw(m);r=w*K/2;dr.line(P,fill=int(255*pr),width=int(w*K),joint='curve');[dr.ellipse((x-r,y-r,x+r,y+r),fill=int(255*pr)) for x,y in P[::3]];o=Image.composite(Image.new('RGB',o.size,b),o,m.filter(ImageFilter.GaussianBlur(1.2)))
    krug=lambda x,y,r,n=12,z=1.08:[(x+r*math.cos(2*math.pi*i/n*z-1.2)*(1+.06*q.uniform(-1,1)),y+r*math.sin(2*math.pi*i/n*z-1.2)*(1+.06*q.uniform(-1,1))) for i in range(n+1)]
    cr,pl,zu,ze,bi='#16161c','#2f6fe0','#f4c81e','#3fa83c','#f2efe6'
    crta(krug(372,394,31),cr,8);crta(krug(441,384,32),cr,8);crta([(403,390),(410,387)],cr,8);crta([(473,379),(494,368)],cr,8);crta([(341,394),(325,392)],cr,8) # naočale
    crta([(414,456),(397,449),(374,458),(352,452),(342,436),(352,430)],cr,9);crta([(417,456),(436,446),(458,452),(480,441),(487,424),(476,420)],cr,9) # brkovi
    crta(krug(650,92,44),zu,9);[crta([(650+60*math.cos(a),92+60*math.sin(a)),(650+(84+q.uniform(-8,12))*math.cos(a+.06),92+(84+q.uniform(-8,12))*math.sin(a+.06))],zu,9) for a in(.15+i*.63 for i in range(10))]
    crta([(70,262),(64,222),(108,214),(134,172),(222,168),(252,210),(296,220),(298,262),(70,264)],'#e23a2c',9);crta([(122,212),(142,184),(172,182),(174,212),(122,213)],bi,6);crta([(190,212),(188,182),(216,182),(236,210),(190,212)],bi,6);crta(krug(120,266,21),bi,9);crta(krug(246,266,21),bi,9);crta([(262,236),(284,238)],zu,8)
    crta(krug(178,76,15),bi,7);crta([(178,93),(180,136)],bi,7);crta([(179,106),(160,92),(148,70)],bi,7);crta([(179,106),(198,94),(212,74)],bi,7);crta([(180,136),(164,166)],bi,7);crta([(180,136),(198,164)],bi,7);crta([(171,78),(178,84),(186,78)],bi,4) # Leon na krovu
    for T in([(566,842),(568,892),(594,890)],[(632,842),(608,844),(610,892),(636,889)],[(609,866),(628,865)],krug(664,867,21)[:13],[(696,892),(694,844),(722,890),(722,842)]):crta(T,pl,10)
    crta([(96,560),(72,590),(100,604),(66,636),(98,650),(78,676)],ze,8) # i mobitel
    return o.resize((W,H),1)
def karo(a,b):
    m=bpy.data.materials.new('karo');m.use_nodes=True;t=m.node_tree;B=t.nodes['Principled BSDF'];B.inputs['Roughness'].default_value=.9;g=t.nodes.new('ShaderNodeNewGeometry');x=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(g.outputs['Position'],x.inputs[0]);S=[]
    for k in(0,1):
        q=t.nodes.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=9.;t.links.new(x.outputs[k],q.inputs[0]);f=t.nodes.new('ShaderNodeMath');f.operation='FRACT';t.links.new(q.outputs[0],f.inputs[0]);h=t.nodes.new('ShaderNodeMath');h.operation='GREATER_THAN';h.inputs[1].default_value=.5;t.links.new(f.outputs[0],h.inputs[0]);S.append(h)
    z=t.nodes.new('ShaderNodeMath');z.operation='ADD';t.links.new(S[0].outputs[0],z.inputs[0]);t.links.new(S[1].outputs[0],z.inputs[1]);d=t.nodes.new('ShaderNodeMath');d.operation='MULTIPLY';d.inputs[1].default_value=.5;t.links.new(z.outputs[0],d.inputs[0]);r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*lin(b),1);r.color_ramp.elements[1].color=(*lin(a),1);t.links.new(d.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],B.inputs['Base Color']);return m
def mrtva(u):
    import alat as A
    S=bpy.context.scene;c=Vector((0,0,1.05));st=karo('#a3261c','#e9e0cd');tm=mat('#3a1210',.9,sub=.5);n=60;vs=[((i/n-.5)*1.8,(j/n-.5)*1.1,.75+.004*math.sin(i*.7+j*.2)+(-.35*max(0,(.13-j/n))*6 if j/n<.13 else 0)+.004*math.sin(i*1.9)*(j/n<.16)) for j in range(n+1) for i in range(n+1)];ob(vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],st)
    def ok(P,m,x,y,z,k=40):
        vs=[(x+r*math.cos(2*math.pi*i/k),y+r*math.sin(2*math.pi*i/k),z+h) for r,h in P for i in range(k)];ob(vs,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(P)-1) for i in range(k)],m)
    bi=mat('#efe9dc',.18);zl=ZL()
    for x,y in((-.2,-.2),(.2,-.15)):
        ok([(0,.012),(.09,.012),(.1,.016),(.145,.03),(.148,.03),(.1,.004),(.0,.004)],bi,x,y,.755);ok([(.142,.0305),(.1465,.0312)],zl,x,y,.7555);[cijev([(x+s*.175,y-.09,.764),(x+s*.175,y+.07,.764)],.005,mat('#cfcac0',.2,1),8) for s in(-1,1)]
    def mob(x,y,r,b):
        R=Euler((0,0,math.radians(r))).to_matrix();kutija((x,y,.768),(.078,.16,.01),mat('#0c0c0e',.15),(0,0,r));kutija((x,y,.7735),(.071,.15,.0015),mat(b,.2,0,2.2),(0,0,r),.0006);l=bpy.data.lights.new('m','POINT');l.energy=1.3;l.color=lin(b);l.shadow_soft_size=.05;o=bpy.data.objects.new('m',l);S.collection.objects.link(o);o.location=(x,y,.9)
    mob(-.2,-.2,8,'#5f9dff');mob(.2,-.15,-11,'#6fa8ff')
    ko=mat('#8a5a2c',.85);ok([(0,0),(.075,0),(.1,.03),(.115,.065),(.109,.067),(.094,.034),(.07,.008),(0,.008)],ko,0,.14,.755);[prsten(Vector((0,.14,.755+z)),R_,.0055,ko,ey=Vector((0,1,0))) for z,R_ in((.012,.084),(.03,.1),(.048,.109),(.066,.114))]
    kr=mat('#c08a45',.8,sub=.2)
    for x,y,z,g in((-.04,.12,.81,20),(.045,.15,.815,-35),(0,.17,.83,5)):kugla((x,y,z),.045,kr,(1.15,.7,.62))
    ok([(0,0),(.03,0),(.034,.05),(.031,.05),(.028,.006),(0,.006)],mat('#c9d8d4',.05,0,0,1),.2,.16,.755,28);kugla((.2,.16,.79),.007,mat('#ffb24a',.5,0,14),(1,1,1.7));l=bpy.data.lights.new('s','POINT');l.energy=2.2;l.color=(1,.66,.34);l.shadow_soft_size=.03;o=bpy.data.objects.new('s',l);S.collection.objects.link(o);o.location=(.2,.14,.9)
    st_=mat('#e8f0ee',.02,0,0,1);vi=mat('#d9922a',.05,sub=.3)
    for x,y in((-.33,.05),(.36,.08)):ok([(0,0),(.036,0),(.036,.003),(.005,.008),(.0045,.085),(.02,.1),(.038,.135),(.036,.175),(.034,.175),(.036,.135),(.018,.103),(0,.1)],st_,x,y,.755,32);ok([(0,.103),(.0175,.1035),(.0345,.135),(0,.135)],vi,x,y,.755,32)
    pozadina(Vector((0,.35,1)),'#14130d','#3b3f2c');svjetla(Vector((0,0,.9)),8);S.render.resolution_x=768;slikaj('mrtva',Vector((0,0,.95)),1.75,.0,.6,(0,.02,-.05),u)
def apstrakt():
    from PIL import Image;from scipy.ndimage import gaussian_filter as G;r=np.random.default_rng(12);W,H=1216,896;o=np.ones((H,W,3))*np.array([.91,.885,.83]);Y,X=np.mgrid[0:H,0:W].astype(float);o*=(1+.018*np.sin(X*1.6)*np.sin(Y*1.6)+.02*G(r.standard_normal((H,W)),3)*8)[...,None]
    def potez(T,s,b,g=1.):
        T=np.array(T,float);t=np.linspace(0,1,2600);k=len(T);P=np.stack([np.interp(t*(k-1),range(k),T[:,c]) for c in(0,1)],1);P=np.stack([G(P[:,c],90,mode='nearest') for c in(0,1)],1);D=np.gradient(P,axis=0);D/=np.linalg.norm(D,axis=1,keepdims=True)+1e-9;N=np.stack([-D[:,1],D[:,0]],1);m=int(s*2.2);cet=np.clip(1.15-r.random(m)**2.2*1.4*1.0,0,1);br=r.normal(0,.07,m);L=np.zeros((H,W));B=np.zeros((H,W))
        for i in range(m):
            q=(i/(m-1)-.5)*s;su=np.clip(cet[i]*1.5-t**1.7*1.35*g+.25*np.sin(t*40+i),0,1);x=(P[:,0]+N[:,0]*q).astype(int);y=(P[:,1]+N[:,1]*q).astype(int);z=(x>=0)&(x<W)&(y>=0)&(y<H);L[y[z],x[z]]=np.maximum(L[y[z],x[z]],su[z]);B[y[z],x[z]]=br[i]
        L=np.clip(G(L,.8)*1.5,0,1);B=G(B,.9);return L[...,None],np.clip(np.array(b)[None,None]+B[...,None],0,1)
    for a in(([(160,690),(420,250),(720,620),(1060,210)],170,(.90,.21,.06)),([(250,180),(330,560),(300,800)],88,(.08,.075,.07)),([(700,760),(930,700),(1110,770)],60,(.10,.20,.52)),([(820,120),(980,420),(900,640)],34,(.08,.075,.07)),([(90,420),(240,400)],26,(.93,.72,.2))):L,c=potez(*a);o=o*(1-L)+c*L
    for _ in range(46):x,y,q=r.integers(120,1100),r.integers(150,800),r.random()**3*13+2;L=np.clip((q-np.hypot(X-x,(Y-y)*(1+.3*r.random())))/1.5,0,1)[...,None];o=o*(1-L)+np.array([(.90,.21,.06),(.08,.075,.07)][r.integers(0,2)])*L
    re=G(o.mean(-1),.8);o*=1+((np.roll(re,1,0)-np.roll(re,-1,0))*.9)[...,None];Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save(os.path.join(IZ,'..','apstrakt.webp'),quality=84,method=6)
def ulje(ime):
    """Kuwahara po smjeru poteza + reljef boje, lak i platno"""
    from PIL import Image,ImageFilter;from scipy.ndimage import gaussian_filter as G,map_coordinates as MC,uniform_filter as UF;rs=np.random.default_rng(len(ime)*7)
    a=np.asarray(Image.open(f'{V2}/port/{ime}.png').convert('RGB')).astype(np.float32)/255;H0,W0,_=a.shape;PD=40;a=np.pad(a,((PD,PD),(PD,PD),(0,0)),'reflect');H,W,_=a.shape;dim=None
    if os.path.exists(f'{V2}/port/{ime}.txt'):
        x0,y0=map(float,open(f'{V2}/port/{ime}.txt').read().split());x0=(x0*W0+PD)/W;y0=(y0*H0+PD)/H;d=np.zeros((H,W),np.float32)
        for k in range(5):
            for t in np.linspace(0,1,1500):y=y0*H-t*y0*H*.98;x=x0*W+(t**.8)*W*((.012+.07*t)*math.sin(t*9+k*.55)+.05*t*math.sin(t*19+k*1.1)+.03*(k-2)*t+.06*t);i,j=int(y),int(x);d[max(0,i),min(W-1,max(0,j))]+=(1-t)**.8*(.9 if k<3 else .5)
        d=sum(G(d,s)*s*w for s,w in((1.2,.55),(4,.75),(15,1.1)));dim=np.clip(d*.62,0,.42)[...,None]
    def kuw(a,r):
        S=[];n=2*r+1;m=np.stack([UF(a[...,c],r+1) for c in range(3)],-1);v=np.stack([UF(a[...,c]**2,r+1) for c in range(3)],-1)-m**2;v=v.sum(-1);o=r//2+r%2;K=[];U=[]
        for dy in(-o,0,o):
            for dx in(-o,0,o):
                if dx==dy==0:continue
                K.append(np.roll(m,(dy,dx),(0,1)));U.append(np.roll(v,(dy,dx),(0,1)))
        U=np.stack(U);w=1/(1e-5+np.maximum(U,0))**3;w/=w.sum(0);return (np.stack(K)*w[...,None]).sum(0)
    fin=kuw(a,4);gr=kuw(kuw(a,9),7);L=a.mean(-1);gx,gy=G(L,2,(0,1)),G(L,2,(1,0));J11,J22,J12=G(gx*gx,6),G(gy*gy,6),G(gx*gy,6);th=.5*np.arctan2(2*J12,J11-J22)+np.pi/2;jak=np.sqrt((J11-J22)**2+4*J12**2)/(J11+J22+1e-7)
    nx=G(rs.standard_normal((H,W)),40);ny=G(rs.standard_normal((H,W)),40);ug=np.arctan2(ny,nx);th=np.where(jak*(J11+J22)**.25>.06,th,ug*.5+.6);det=np.clip(G(np.abs(a-G(a,(5,5,0))).mean(-1),7)*26,0,1)[...,None];o=gr*(1-det)+fin*det
    Y,X=np.mgrid[0:H,0:W].astype(np.float32);N=rs.standard_normal((H,W)).astype(np.float32);N=G(N,.9)
    def lic(N,l):
        s=np.zeros((H,W),np.float32)
        for z in(-1,1):
            x,y=X.copy(),Y.copy()
            for _ in range(l):t=MC(th,(y,x),order=0,mode='nearest');x+=z*np.cos(t);y+=z*np.sin(t);s+=MC(N,(y,x),order=1,mode='reflect')
        return s/s.std()
    s=lic(N,11);o=np.stack([MC(o[...,c],(Y+1.3*np.sin(th)*s,X+1.3*np.cos(th)*s),order=1,mode='reflect') for c in range(3)],-1);re=G(s,.7);li=(np.roll(re,1,0)-np.roll(re,-1,0))*.5+(np.roll(re,1,1)-np.roll(re,-1,1))*.5;o=o*(1+.035*s[...,None]*(1-.5*det))+.022*li[...,None]*(.35+o.mean(-1,keepdims=True))
    o=o if dim is None else o+(np.array([.80,.80,.84])-o)*dim*(1+.10*s[...,None]);o=np.clip(o,0,1);o=o**1.04*np.array([1.03,.97,.86])+np.array([.016,.010,.004]);pl=(np.sin(X*np.pi/1.9)*np.sin(Y*np.pi/1.9))*.010;o+=pl[...,None]*(.4+o);r=np.hypot((X/W-.5)*1.05,(Y/H-.47));o*=(1-.4*np.clip((r-.38)/.4,0,1)**1.5)[...,None];o=o[PD:-PD,PD:-PD];gotovo=Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8));gotovo=sarano(gotovo) if ime=='majka' else gotovo;gotovo.save(f'{V2}/port/{ime}_u.png');Image.open(f'{V2}/port/{ime}_u.png').save(os.path.join(IZ,'../tanjur_plakat.webp') if ime=='mrtva' else IZ+ime+'.webp',quality=84,method=6)
if __name__=='__main__':
    u=int(sys.argv[2]) if len(sys.argv)>2 else 96
    for ime in sys.argv[1].split(','):
        if ime=='apstrakt':apstrakt();continue
        t=time.time()
        if u:
            for o in list(bpy.data.objects):bpy.data.objects.remove(o)
            globals()[ime](u)
        ulje(ime);print(ime,round(time.time()-t),'s',flush=True)
