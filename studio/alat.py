# Gradnja prostorija u Blenderu: oblici, materijali, modeli, figure, svjetla. Jedinice su metri, z je gore.
import bpy,bmesh,json,math,os,sys,random,hashlib,numpy as np
from mathutils import Vector,Matrix,Euler
V=os.environ.get('RAD','/tmp/claude-0/s/507041727450/scratchpad/v2');P=json.load(open(V+'/postav.json'));IZ={e['id']:e for e in P['IZLOSCI']};SOBE={**P['SOBE'],**P.get('VANI',{})};VRATA=P['VRATA']
PI=math.pi;D=math.radians;rnd=random.Random(7)
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)
# ime: boja, hrapavost, metal, tekstura (Poly Haven), veličina pločice u metrima
M={
 'zid':dict(b='#e9e6df',h=.92,t='plaster_grey_04',s=2.4,tint=1),'zidtopli':dict(b='#e2d8c6',h=.92,t='plaster_grey_04',s=2.4,tint=1),'bijelo':dict(b='#f1f0ec',h=.9),'strop':dict(b='#e4e2dc',h=.95),'crno':dict(b='#141416',h=.9),
 'teraco':dict(b='#cfcac0',h=.28,t='terrazzo_tiles',s=2.0),'kocka':dict(b='#6b6560',h=.8,t='cobblestone_floor_08',s=2.2),'plocnik':dict(b='#8d8b87',h=.85,t='concrete_floor_02',s=2.5),'asfalt':dict(b='#4b4b4d',h=.9,t='asphalt_02',s=2.2),
 'fasada':dict(b='#c9a15c',h=.95,t='painted_plaster_wall',s=3.0,tint=1),'fasada2':dict(b='#a8b4a6',h=.95,t='painted_plaster_wall',s=3.0,tint=1),'vapno':dict(b='#d9d1bf',h=.9,t='plaster_grey_04',s=1.6,tint=1),
 'parket':dict(b='#8a5f3c',h=.35,t='herringbone_parquet',s=2.0),'parket2':dict(b='#a07a52',h=.4,t='diagonal_parquet',s=2.0),'orah':dict(b='#5a3d29',h=.42,t='black_walnut_veneer_01',s=1.4),'hrast':dict(b='#b08d62',h=.5,t='oak_veneer_01',s=1.4),
 'bars':dict(b='#5c1420',h=.95,t='velour_velvet',s=.8,tint=1),'bars2':dict(b='#1f3a34',h=.95,t='velour_velvet',s=.8,tint=1),'linoleum':dict(b='#7d8a72',h=.5,t='old_linoleum_flooring_01',s=2.0),'mramor':dict(b='#e6e3dc',h=.22,t='marble_01',s=1.8),
 'plocice':dict(b='#cfd3cf',h=.3,t='dirty_tiles',s=1.6),'sah':dict(b='#8f8c86',h=.35,t='checkered_pavement_tiles',s=2.0),'beton':dict(b='#9c9a95',h=.75,t='concrete_wall_008',s=3.0),'tamnibeton':dict(b='#2b2d38',h=.8,t='concrete_wall_008',s=3.0,tint=1),'pijesak':dict(b='#cdb590',h=.95,t='coast_sand_01',s=2.0),
 'platno':dict(b='#d9d2c4',h=.95,t='rough_linen',s=.7,tint=1),'platnoplavo':dict(b='#31517c',h=.95,t='rough_linen',s=.7,tint=1),'platnocrveno':dict(b='#a5352b',h=.95,t='rough_linen',s=.7,tint=1),'platnozuto':dict(b='#d9a441',h=.95,t='rough_linen',s=.7,tint=1),'platnozeleno':dict(b='#4d7a5b',h=.95,t='rough_linen',s=.7,tint=1),'platnoroza':dict(b='#cf7f8c',h=.95,t='rough_linen',s=.7,tint=1),
 'cigla':dict(b='#a33a22',h=.9,t='plaster_grey_04',s=2.4,tint=1),'zeleno':dict(b='#3fae5a',h=.4),
 'guma':dict(b='#26262a',h=.8,t='anti_slip_concrete',s=1.0,tint=1),'tram':dict(b='#1f5fa8',h=.35),'trambijelo':dict(b='#dcdcd6',h=.45),'tramsivo':dict(b='#8b9097',h=.5),'zuto':dict(b='#e8b81e',h=.4),
 'celik':dict(b='#b9bbbd',h=.28,m=1),'tamnicelik':dict(b='#3a3b3e',h=.45,m=1),'mesing':dict(b='#c89b4a',h=.25,m=1),'bronca':dict(b='#7a5230',h=.34,m=1),'zlato':dict(b='#c9963c',h=.35,m=1),'zeljezo':dict(b='#1d1e20',h=.55,m=.6),
 'gips':dict(b='#e3dfd6',h=.88),'tamnozeleno':dict(b='#20362f',h=.9,t='plaster_grey_04',s=2.4,tint=1),'modro':dict(b='#25344d',h=.9,t='plaster_grey_04',s=2.4,tint=1),'bordo':dict(b='#4a1a20',h=.9,t='plaster_grey_04',s=2.4,tint=1),'uredzeleno':dict(b='#a9b59c',h=.85,t='plaster_grey_04',s=2.4,tint=1),'okeruljeno':dict(b='#c6a877',h=.6,t='plaster_grey_04',s=2.4,tint=1),
 'narancasto':dict(b='#ff3d14',h=.55),'crveno':dict(b='#b3201a',h=.35),'plasticna':dict(b='#1b1c1f',h=.4),'sivaplastika':dict(b='#a3a6a8',h=.5),'papir':dict(b='#f0ece2',h=.95),'porculan':dict(b='#f2f1ee',h=.12),'cips':dict(b='#e8a92a',h=.7),'kikiriki':dict(b='#c98d4a',h=.75),'sok':dict(b='#4a2208',h=.08),'filtar':dict(b='#c98a4b',h=.9),'pepeo':dict(b='#56534f',h=1),'karton':dict(b='#a98459',h=.95),'plavo':dict(b='#2c5ea8',h=.6),'zguzva':dict(b='#cfc9be',h=.9),
 'tamnostaklo':dict(b='#0c1016',h=.08),'zvaka1':dict(b='#f6f1e6',h=.7),'zvaka2':dict(b='#f5a9bb',h=.7),'zvaka3':dict(b='#a9dfc2',h=.7),'zvaka4':dict(b='#e6dfd0',h=.8),'juha':dict(b='#c98a2c',h=.12),'vino':dict(b='#5a0f1c',h=.1),'voda':dict(b='#b9b28c',h=.04),
}
SVE=[];_mat={}
def materijal(ime):
    if ime in _mat:return _mat[ime]
    d=M[ime];m=bpy.data.materials.new('m:'+ime);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*lin(d['b']),1);b.inputs['Roughness'].default_value=d['h'];b.inputs['Metallic'].default_value=d.get('m',0);_mat[ime]=m;return m
def emisija(ime,boja,jak):
    k=f'e:{boja}:{jak}'
    if k in _mat:return _mat[k]
    m=bpy.data.materials.new(k);m.use_nodes=True;n=m.node_tree;n.nodes.clear();e=n.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*lin(boja),1);e.inputs[1].default_value=jak;o=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(e.outputs[0],o.inputs[0]);_mat[k]=m;return m
def slikamat(ime,boja='#d8d4ca'):
    k='s:'+ime
    if k in _mat:return _mat[k]
    m=bpy.data.materials.new(k);m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*lin(boja),1);m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.9;_mat[k]=m
    if ime.startswith('kom/') or ime in('svi','foto','saht','otisak','magla','papiril','papirid','papirip','zv0','zv1','zv2','trubaznak','pukotine','mrlje','minut','minutsjaj','bolje','izlozak1','h/naslov'): # prozirna naljepnica: peče se, ali ne baca sjenu
        t=m.node_tree;x=t.nodes.new('ShaderNodeMixShader');c=t.nodes.new('ShaderNodeLightPath');q=t.nodes.new('ShaderNodeBsdfTransparent');t.links.new(c.outputs['Is Camera Ray'],x.inputs[0]);t.links.new(q.outputs[0],x.inputs[1]);t.links.new(t.nodes['Principled BSDF'].outputs[0],x.inputs[2]);t.links.new(x.outputs[0],t.nodes['Material Output'].inputs[0])
    return m
def dodaj(me,mat,vrsta,ime='o',cvor=None,T=None,pivot=None,sj=True):
    o=bpy.data.objects.new(ime,me);bpy.context.scene.collection.objects.link(o)
    if T is not None:o.matrix_world=T
    me.materials.clear();me.materials.append(mat) if mat else None
    o['vrsta']=vrsta
    if cvor:o['cvor']=cvor;o['pivot']=list(pivot or (0,0,0))
    if not sj:o.visible_shadow=False
    SVE.append(o);return o
def TR(x=0,y=0,z=0,rz=0,rx=0,ry=0,s=1):
    S=Matrix.Diagonal((*(s if hasattr(s,'__len__') else (s,s,s)),1));return Matrix.Translation((x,y,z))@Euler((D(rx),D(ry),D(rz)),'XYZ').to_matrix().to_4x4()@S
def boxuv(me,s,okreni=False):
    uv=me.uv_layers.get('uv') or me.uv_layers.new(name='uv');o=(hash(len(me.vertices))%7)*.13
    for p in me.polygons:
        n=p.normal;a=max(range(3),key=lambda i:abs(n[i]))
        for l in p.loop_indices:
            c=me.vertices[me.loops[l].vertex_index].co;u,v=((c.y,c.z),(c.x,c.z),(c.x,c.y))[a]
            if okreni:u,v=v,u
            uv.data[l].uv=(u/s+o,v/s+o)
def kutija(mat,cx,cy,cz,sx,sy,sz,rz=0,rub=.006,okreni=None,rx=0,ry=0,vrsta='lm',cvor=None,pivot=None):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts)
    rub=min(rub,min(sx,sy,sz)*.3)
    if rub>.0015:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=rub,segments=1,affect='EDGES')
    me=bpy.data.meshes.new('k');bm.to_mesh(me);bm.free();me.update();d=M.get(mat,{});boxuv(me,d.get('s',1),(sx>sz*1.2 and sx>=sy or sy>sz*1.2) if okreni is None else okreni)
    return dodaj(me,materijal(mat),vrsta,'kut',cvor,TR(cx,cy,cz,rz,rx,ry),pivot)
def kutija0(mat,x0,y0,z0,x1,y1,z1,**k):return kutija(mat,(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,abs(x1-x0),abs(y1-y0),abs(z1-z0),**k)
def ploha(mat,o,u,v,vrsta='lm',nu=1,nv=1,uvm=None,cvor=None,pivot=None,ime='p',slika=None,sj=True):
    """Ravna ploha od o po u i v; normala je u×v. slika: ime slike preko cijele plohe"""
    o,u,v=map(Vector,(o,u,v));vs=[o+u*(i/nu)+v*(j/nv) for j in range(nv+1) for i in range(nu+1)];f=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
    me=bpy.data.meshes.new(ime);me.from_pydata(vs,[],f);me.update()
    if slika is not None or uvm=='01':
        L=me.uv_layers.new(name='uv')
        for p in me.polygons:
            for l in p.loop_indices:i=me.loops[l].vertex_index;L.data[l].uv=(i%(nu+1)/nu,i//(nu+1)/nv)
    else:boxuv(me,M[mat].get('s',1))
    return dodaj(me,slikamat(slika) if slika is not None else (mat if not isinstance(mat,str) else materijal(mat)),vrsta,ime,cvor,None,pivot,sj)
def okretno(mat,prof,x=0,y=0,z=0,n=24,rx=0,ry=0,rz=0,cvor=None,pivot=None,glatko=True,vrsta='vx',korak=.18):
    """Tijelo oko osi z iz profila [(r,z)...]; dugi odsječci se dijele radi svjetla"""
    q=[prof[0]]
    for a,b in zip(prof,prof[1:]):
        k=max(1,math.ceil(math.hypot(b[0]-a[0],b[1]-a[1])/korak));q+=[(a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k) for i in range(1,k+1)]
    bm=bmesh.new();R=[]
    for r,h in q:R.append([bm.verts.new((0,0,h))] if r<1e-6 else [bm.verts.new((r*math.cos(2*PI*i/n),r*math.sin(2*PI*i/n),h)) for i in range(n)])
    for a,b in zip(R,R[1:]):
        for i in range(n):
            j=(i+1)%n;f=[a[i%len(a)],a[j%len(a)],b[j%len(b)],b[i%len(b)]];g=[]
            for w in f:
                if w not in g:g.append(w)
            if len(g)>2:bm.faces.new(g)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if glatko:
        for f in bm.faces:f.smooth=True
        for e in bm.edges:
            if len(e.link_faces)==2 and e.calc_face_angle(0)>D(38):e.smooth=False
    me=bpy.data.meshes.new('l');bm.to_mesh(me);bm.free();boxuv(me,M.get(mat,{}).get('s',1));return dodaj(me,materijal(mat),vrsta,'okr',cvor,TR(x,y,z,rz,rx,ry),pivot)
def valjak(mat,x,y,z,r,h,n=20,**k):return okretno(mat,[(0,0),(r,0),(r,h),(0,h)],x,y,z,n,**k)
def cijev(mat,T,r,n=10,zatvori=True,cvor=None,pivot=None,glat=0):
    """Cijev kroz točke; glat = broj podjela po odsječku (Catmull-Rom)"""
    T=[Vector(t) for t in T]
    if glat:
        q=[];L=[T[0]]+T+[T[-1]]
        for i in range(1,len(L)-2):
            a,b,c,d=L[i-1:i+3]
            for k in range(glat):t=k/glat;q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
        T=q+[T[-1]]
    bm=bmesh.new();R=[];g=None
    for i,p in enumerate(T):
        d=(T[min(i+1,len(T)-1)]-T[max(i-1,0)]).normalized()
        g=(Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0))) if g is None else g;e1=(g-d*g.dot(d)).normalized();g=e1;e2=d.cross(e1)
        rr=r(i/(len(T)-1)) if callable(r) else r;R.append([bm.verts.new(p+(e1*math.cos(2*PI*k/n)+e2*math.sin(2*PI*k/n))*rr) for k in range(n)])
    for a,b in zip(R,R[1:]):
        for i in range(n):bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    if zatvori:bm.faces.new(R[0][::-1]);bm.faces.new(R[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    for f in bm.faces:f.smooth=len(f.verts)==4
    me=bpy.data.meshes.new('c');bm.to_mesh(me);bm.free();boxuv(me,M.get(mat,{}).get('s',1));return dodaj(me,materijal(mat),'vx','cij',cvor,None,pivot)
def svijetli(boja,jak,o,u,v,cvor=None,pivot=None,sj=False):
    me=ploha(emisija('',boja,jak),o,u,v,'em',uvm='01',cvor=cvor,pivot=pivot,sj=sj);return me
def svjetlotijelo(boja,jak,prof,x,y,z,n=20,cvor=None,**k):
    o=okretno('papir',prof,x,y,z,n,cvor=cvor,**k);o.data.materials.clear();o.data.materials.append(emisija('',boja,jak));o['vrsta']='em';o.visible_shadow=False;return o
def mreza(mat,vs,fs,glatko=False,uv=None,vrsta='vx',cvor=None,pivot=None,T=None):
    me=bpy.data.meshes.new('m');me.from_pydata(vs,[],fs);me.update()
    for p in me.polygons:p.use_smooth=glatko
    boxuv(me,M.get(mat,{}).get('s',1));return dodaj(me,materijal(mat),vrsta,'m',cvor,T,pivot)
def izvuci(mat,tocke,deb,T,rub=0,**k):
    """Obris u ravnini xz izvučen po y"""
    bm=bmesh.new();a=[bm.verts.new((x,-deb/2,z)) for x,z in tocke];b=[bm.verts.new((x,deb/2,z)) for x,z in tocke];n=len(a);bm.faces.new(a);bm.faces.new(b[::-1])
    for i in range(n):bm.faces.new((a[i],b[i],b[(i+1)%n],a[(i+1)%n]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if rub:bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>.6],offset=rub,segments=2,affect='EDGES')
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]);me=bpy.data.meshes.new('iz');bm.to_mesh(me);bm.free();me.update();boxuv(me,M.get(mat,{}).get('s',1));return dodaj(me,materijal(mat),k.pop('vrsta','vx'),'izv',k.get('cvor'),T,k.get('pivot'))
# ---------- modeli ----------
_mod={}
def _ucitaj(ime):
    if ime in _mod:return _mod[ime]
    prije=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{V}/ph/m/{ime}/{ime}.gltf');novi=[o for o in bpy.data.objects if o not in prije];bpy.context.view_layer.update();R=[]
    for o in novi:
        if o.type=='MESH':
            me=o.data.copy();me.transform(o.matrix_world)
            if ime=='street_lamp_01': # bez poprečne prečke na stupu
                b=bmesh.new();b.from_mesh(me);bmesh.ops.delete(b,geom=[v for v in b.verts if 2.45<v.co.z<2.8 and abs(v.co.x)>.062],context='VERTS');b.to_mesh(me);b.free()
            R.append((o.name,me))
    for o in novi:bpy.data.objects.remove(o,do_unlink=True)
    _mod[ime]=R;return R
def model(ime,x,y,z=0,rz=0,s=1,samo=None,bez=None,tri=None,rx=0,ry=0,cvor=None,pivot=None,sredi=False,mat=None):
    out=[];L=[(n,m) for n,m in _ucitaj(ime) if (samo is None or any(q in n for q in samo)) and (bez is None or not any(q in n for q in bez))];assert L,(ime,samo)
    uk=sum(sum(len(p.vertices)-2 for p in m.polygons) for _,m in L);off=Vector((0,0,0))
    if sredi:
        C=[v.co for _,m in L for v in m.vertices];off=Vector((-(min(c.x for c in C)+max(c.x for c in C))/2,-(min(c.y for c in C)+max(c.y for c in C))/2,-min(c.z for c in C)))
    for n,m in L:
        me=m.copy();me.transform(Matrix.Translation(off));o=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(o);o['vrsta']='vx';o['model']=ime
        if tri and uk>tri:
            d=o.modifiers.new('d','DECIMATE');d.ratio=max(.02,tri/uk);bpy.context.view_layer.update();g=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=g
        if mat:o.data.materials.clear();o.data.materials.append(materijal(mat));boxuv(o.data,M[mat].get('s',1));[o.data.uv_layers.remove(u) for u in list(o.data.uv_layers) if u.name!='uv']
        o.matrix_world=TR(x,y,z,rz,rx,ry,s)
        if cvor:o['cvor']=cvor;o['pivot']=list(pivot or (x,y,z))
        SVE.append(o);out.append(o)
    return out
# ---------- figure ----------
FIG=V+'/fig';TRAZENE=[]
def fkljuc(d):return hashlib.md5(json.dumps(d,sort_keys=True).encode()).hexdigest()[:12]
def figura(x,y,rz=0,z=0,poza='stoji',cvor=None,mat='gips',s=1,rx=0,ry=0,**k):
    """rz=0: lice gleda prema jugu (-y)"""
    d=dict(poza=poza,**k);h=fkljuc(d);p=f'{FIG}/{h}.npz';TRAZENE.append((h,d))
    if not os.path.exists(p):print('FALI LIK',k.get('odj'),poza,file=sys.stderr);return None
    q=np.load(p,allow_pickle=True);me=bpy.data.meshes.new('fig');me.from_pydata(q['v'].tolist(),[],q['f'].tolist());me.update()
    for f in me.polygons:f.use_smooth=True
    me.normals_split_custom_set_from_vertices(q['n'].tolist());K=json.loads(str(q['k']));z+=(.585-K['pelvis'][2]) if poza=='sjedi' or poza.startswith('s_') else -float(q['v'][:,2].min());T=TR(x,y,z,rz,rx,ry,s);o=dodaj(me,materijal(mat),'vx','figura',cvor,T,(x,y,z));o['kosti']=K
    return {k:T@Vector(v) for k,v in K.items()}
LJUDI=[dict(spol=0,dob=.42,tez=.5,vis=.5,kosa='ponytail01',odj=['female_casualsuit01','shoes02']),dict(spol=1,dob=.45,tez=.55,vis=.55,kosa='short02',odj=['male_casualsuit04','shoes01']),dict(spol=0,dob=.72,tez=.72,vis=.46,kosa='bob01',odj=['female_casualsuit02','shoes04'])]
def slikan(ime,x,y,z,kx,ky,poze,od=0,jak=70):
    """Posjetitelj na mjestu za slikanje: tri osobe u tri poze, okrenute prema objektivu. Svaka dobiva svoje svjetlo zasebno (vidi ispeci), a u muzeju se pokaže tek na slici"""
    u=Vector((kx-x,ky-y,0)).normalized();b_=Vector((x,y,z))+u*1.9+Vector((-u.y,u.x,0))*1.35;blic=[b_.x,b_.y,z+2.35,x,y,z+1.35,jak]
    for i,p in enumerate(poze):
        d=dict(LJUDI[(i+od)%3],tri=15000);p in('na_sebe','biceps') and d.update(prst=78)
        if figura(x,y,math.degrees(math.atan2(kx-x,-(ky-y))),z,p,cvor=f'{ime}{i}',**d):samo_slika(SVE[-1]);SVE[-1]['blic']=blic
def upali_blic(o):
    """Meko svjetlo sprijeda i sa strane, samo za onoga tko se slika"""
    if not o.get('blic'):return None
    b=list(o['blic']);l=bpy.data.lights.new('blic','AREA');l.size=.7;l.energy=b[6];l.color=(1,.93,.84);return meta(l,b[:3],b[3:6])
def samo_slika(o):o['foto']=1;o.hide_render=True
# ---------- svjetla ----------
def boja(k):return {'t':(1,.84,.66),'n':(1,.94,.86),'h':(.82,.9,1),'b':(1,1,1)}.get(k,k)
def meta(l,p,c):
    o=bpy.data.objects.new('svj',l);bpy.context.scene.collection.objects.link(o);o.location=p
    if c is not None:o.rotation_euler=(Vector(c)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    return o
def snop(p,c,W,kut=40,b='n',mek=.55,r=.03,tijelo=True):
    l=bpy.data.lights.new('s','SPOT');l.energy=W;l.spot_size=D(kut);l.spot_blend=mek;l.shadow_soft_size=r;l.color=boja(b);meta(l,p,c)
    if tijelo:
        d=(Vector(c)-Vector(p)).normalized();q=d.to_track_quat('Z','Y').to_euler();rr=[math.degrees(a) for a in q];b0=Vector(p)-d*.17
        okretno('zeljezo',[(0,0),(.045,0),(.05,.02),(.05,.15),(.043,.155),(.04,.12),(0,.12)],*b0,14,*rr);cijev('zeljezo',[b0+d*.06,(b0.x,b0.y,b0.z+.16)],.008,6)
        svjetlotijelo('#fff0d8',9,[(0,0),(.038,0)],*(b0+d*.13),12,rx=rr[0],ry=rr[1],rz=rr[2])
def povrsina(p,c,W,sx,sy,b='n',vidi=None):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=W;l.color=boja(b);o=meta(l,p,c);return o
def tocka(p,W,r=.08,b='t'):l=bpy.data.lights.new('t','POINT');l.energy=W;l.shadow_soft_size=r;l.color=boja(b);meta(l,p,None)
# ---------- ljuska sobe ----------
DZ=.1
def ljuska(k,pod,zid,strop=None,zidovi={},letvica='bijelo',sokl=True,bezstropa=False,r=None,okna=()):
    """r: samo dio sobe (soba u obliku slova L gradi se iz dva dijela); okna: prozori [os, na, od, do, z0, z1]"""
    x0,y0,x1,y1=r or SOBE[k]['r'];h=SOBE[k]['h'];a,b,c,d=x0+DZ,y0+DZ,x1-DZ,y1-DZ
    if pod:ploha(pod,(a,b,0),(c-a,0,0),(0,d-b,0),ime='pod')
    if not bezstropa:ploha(strop or 'strop',(a,d,h),(c-a,0,0),(0,-(d-b),0),ime='strop')
    S={'S':((a,b),(1,0),c-a,'y',y0),'N':((c,d),(-1,0),c-a,'y',y1),'E':((c,b),(0,1),d-b,'x',x1),'W':((a,d),(0,-1),d-b,'x',x0)}
    for n,(o,u,L,os,at) in S.items():
        m=zidovi.get(n,zid)
        if m is None:continue
        p0,p1=(x0,x1) if os=='y' else (y0,y1);V_=[v for v in VRATA if v[0]==os and v[1]==at and k in(v[5],v[6]) and v[3]>p0 and v[2]<p1];R=[]
        for v in V_:
            s=[(q-(o[0] if os=='y' else o[1]))*(u[0] if os=='y' else u[1]) for q in(v[2],v[3])];R.append((min(s),max(s),v[4],0))
        for w in okna:
            if w[0]==os and w[1]==at:s=[(q-(o[0] if os=='y' else o[1]))*(u[0] if os=='y' else u[1]) for q in(w[2],w[3])];R.append((min(s),max(s),w[5],w[4]))
        R.sort();Z=lambda s0,z0,s1,z1:ploha(m,(o[0]-u[0]*0+u[0]*s0,o[1]+u[1]*s0,z0),(-0+u[0]*(s1-s0),u[1]*(s1-s0),0),(0,0,z1-z0),ime='zid') if s1-s0>.01 and z1-z0>.01 else None
        # normala u×v mora gledati u sobu: u=(1,0), v=z -> (0,-1); zato okreći smjer
        def Z(s0,z0,s1,z1):
            if s1-s0<.01 or z1-z0<.01:return
            A=(o[0]+u[0]*s1,o[1]+u[1]*s1,z0);ploha(m,A,(-u[0]*(s1-s0),-u[1]*(s1-s0),0),(0,0,z1-z0),ime='zid')
        s=0
        for p,q,H,H0 in R:Z(s,0,p,h);Z(p,H,q,h);Z(p,0,q,H0);s=q
        Z(s,0,L,h)
        if sokl:
            s=0;un=(-u[1],u[0])
            for p,q in [(r_[0],r_[1]) for r_ in R if not r_[3]]+[(L,L)]:
                if p-s>.05:mx=o[0]+u[0]*(s+p)/2+un[0]*.008;my=o[1]+u[1]*(s+p)/2+un[1]*.008;kutija(letvica,mx,my,.05,abs(u[0])*(p-s)+abs(un[0])*.016,abs(u[1])*(p-s)+abs(un[1])*.016,.1,rub=.003)
                s=q
    for v in VRATA:
        if k not in(v[5],v[6]):continue
        os,at,p,q,H=v[:5]
        if v[5]==v[6] or at not in((y0,y1) if os=='y' else (x0,x1)) or q<(x0 if os=='y' else y0) or p>(x1 if os=='y' else y1):continue
        m=zidovi.get({'y':{y0:'S',y1:'N'},'x':{x0:'W',x1:'E'}}[os].get(at),zid) or zid;sg=1 if at in(x0,y0) and at==({'y':y0,'x':x0}[os]) else -1
        # dovratnik i prag do sredine zida
        if os=='y':
            Y0,Y1=(at,at+DZ) if sg>0 else (at-DZ,at)
            ploha('crno',(p,Y1,0),(0,-DZ,0),(0,0,H),ime='dov');ploha('crno',(q,Y0,0),(0,DZ,0),(0,0,H),ime='dov');ploha('crno',(p,Y1,H),(q-p,0,0),(0,-DZ,0),ime='dov');ploha('crno',(p,Y0,.001),(q-p,0,0),(0,DZ,0),ime='prag')
        else:
            X0,X1=(at,at+DZ) if sg>0 else (at-DZ,at)
            ploha('crno',(X0,p,0),(DZ,0,0),(0,0,H),ime='dov');ploha('crno',(X1,q,0),(-DZ,0,0),(0,0,H),ime='dov');ploha('crno',(X0,q,H),(DZ,0,0),(0,-(q-p),0),ime='dov');ploha('crno',(X0,p,.001),(DZ,0,0),(0,q-p,0),ime='prag')
        # slabo svjetlo kroz vrata, samo za proračun
        l=bpy.data.lights.new('v','AREA');l.shape='RECTANGLE';l.size=(q-p)*.9;l.size_y=H*.9;l.energy=7;l.color=(1,.93,.84);c=((p+q)/2,at+sg*.12,H/2) if os=='y' else (at+sg*.12,(p+q)/2,H/2);o_=meta(l,c,(c[0]+(0 if os=='y' else sg),c[1]+(sg if os=='y' else 0),c[2]-.2))
def zidna(ime,x,y,z,w,h,rz,deb=.03,okvir='crno',nu=6,nv=4,cvor=None):
    """Slika ili natpis na zidu. rz: smjer u koji gleda (0 = jug, 90 = istok, 180 = sjever, 270 = zapad)"""
    a=D(rz);n=Vector((math.sin(a),-math.cos(a),0));u=Vector((math.cos(a),math.sin(a),0));c=Vector((x,y,z))+n*(deb+.002)
    if deb>.004:kutija(okvir,*(Vector((x,y,z))+n*deb/2),w+.012,deb,h+.012,rz,rub=.003)
    return ploha(None,c-u*w/2-Vector((0,0,h/2)),u*w,(0,0,h),'vx',nu,nv,slika=ime,cvor=cvor,pivot=(x,y,z))
_pisma={}
def slova(t,x,y,z,vel,rz=0,deb=.018,mat='mesing'):
    """Mjedena slova na zidu, svako na dva klina; (x, y) je sredina na zidu, rz kao kod zidna"""
    if not _pisma:
        for k in('latin','latin-ext'):_pisma[k]=f"{os.environ.get('FON',V+'/fon')}/node_modules/@fontsource/marcellus/files/marcellus-{k}-400-normal.woff2"
    F={k:bpy.data.fonts.load(p,check_existing=True) for k,p in _pisma.items()};Z=[];s=0.
    for c in t:
        if c==' ':s+=.34;continue
        q=bpy.data.curves.new('t','FONT');q.font=F['latin' if ord(c)<256 else 'latin-ext'];q.body=c;q.extrude=deb/2/vel;q.bevel_depth=.006;q.bevel_resolution=1;q.resolution_u=5;o=bpy.data.objects.new('t',q);bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.update()
        me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o,do_unlink=True);X=[v.co.x for v in me.vertices];Z.append((me,s-min(X)));s+=max(X)-min(X)+.085
    L=(s-.085)*vel;T0=TR(x,y,z,rz)
    for me,a in Z:
        me.transform(Matrix.Translation((a*vel-L/2,-.02-deb/2,0))@Euler((D(90),0,0)).to_matrix().to_4x4()@Matrix.Scale(vel,4));boxuv(me,1);dodaj(me,materijal(mat),'vx','slovo',T=T0)
NAT=[]
def natpis(id,x,y,z=1.42,rz=0,w=.46,stalak=False):
    """Pločica s tekstom uz izložak; stalak: nagnuta na nozi, a ako je broj, nagnuta na toj visini bez noge"""
    h=w*.72;NAT.append(id)
    if not stalak:return zidna('n/'+id,x,y,z,w,h,rz,deb=.014,okvir='crno',nu=2,nv=2)
    a=D(rz);n=Vector((math.sin(a),-math.cos(a),0));u=Vector((math.cos(a),math.sin(a),0));nag=D(32);v=(Vector((0,0,1))*math.cos(nag+.25)-n*math.sin(nag+.25));v.normalize();c=Vector((x,y,1.02 if stalak is True else stalak))
    stalak is True and okretno('zeljezo',[(0,0),(.14,0),(.14,.012),(.016,.02),(.016,.96),(0,.96)],x,y,0,16);T=Matrix((u,v,u.cross(v))).transposed().to_4x4();T.translation=c-u.cross(v)*.012
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(w+.014,h+.014,.014),verts=bm.verts);me=bpy.data.meshes.new('pl');bm.to_mesh(me);bm.free();me.update();boxuv(me,1);dodaj(me,materijal('crno'),'lm','pl',T=T)
    return ploha(None,c-u*w/2-v*h/2,u*w,v*h,'vx',2,2,slika='n/'+id)
SUD=[]  # sudari: pravokutnici [x0,y0,x1,y1] i krugovi [x,y,r]; treći član: ime čvora ako se pomiče
def sudar(*a,**k):SUD.append({'r' if len(a)==4 else 'c':list(a),**k})
NEBO=[]  # boja i jačina neba, samo za sobe koje gledaju van
def ociti():
    NEBO.clear()
    for o in list(bpy.data.objects):bpy.data.objects.remove(o,do_unlink=True)
    SVE.clear();SUD.clear();NAT.clear();_mat.clear();_mod.clear();TRAZENE.clear()
