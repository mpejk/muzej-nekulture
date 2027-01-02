# Povijest, Kafić sa suvenirnicom, Zahod i Ulica ispred kafića
from sobe3 import *
from plaza import suncobran
M.update({'kozastara':dict(b='#6b4327',h=.72),'bakar':dict(b='#b4703f',h=.38,m=1),'bakarlos':dict(b='#5f6b52',h=.85),'koza':dict(b='#7a4a2a',h=.7),'crvenaplastika':dict(b='#b8241c',h=.3),'kavacrna':dict(b='#2a150b',h=.12),'sukno':dict(b='#4b4a4c',h=.95),'zutatraka':dict(b='#f0c419',h=.6),'kamenstela':dict(b='#a89c86',h=.92,t='plaster_grey_04',s=1.1,tint=1)})
M.update({'lisce':dict(b='#6f8f3e',h=.85),'lisce2':dict(b='#8aa648',h=.85),'kora':dict(b='#5d4b3c',h=.95),'crijep':dict(b='#a8563a',h=.9),'fasada3':dict(b='#dcb99c',h=.95,t='painted_plaster_wall',s=3.0,tint=1),'fasada4':dict(b='#d8cfb8',h=.95,t='painted_plaster_wall',s=3.0,tint=1),'fasada5':dict(b='#b7705a',h=.95,t='painted_plaster_wall',s=3.0,tint=1),'tenda':dict(b='#d9461f',h=.9),'plavakuverta':dict(b='#6f9fd0',h=.8),'plocicabijela':dict(b='#e9ebe6',h=.16,t='dirty_tiles',s=1.2)})

# ---------------------------------------------------------------- POVIJEST
def klinopis(x,y,z,w,h,rz,rx,seed,mat='glina',kor=.017,red=.028,deb=.06):
    """Glinena pločica s otisnutim klinovima"""
    g=random.Random(seed);bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=9,use_grid_fill=True)
    for v in bm.verts:q=v.co;k=(abs(2*q.x)**4+abs(2*q.y)**4)**.25;v.co=Vector((q.x*w*(1-.06*k),q.y*h*(1-.05*k),q.z*deb*(1-.35*k)+.001*g.random()))
    me=bpy.data.meshes.new('pl');bm.to_mesh(me);bm.free();[setattr(p,'use_smooth',True) for p in me.polygons];boxuv(me,1);T=TR(x,y,z,rz,rx);dodaj(me,materijal(mat),'vx','pl',T=T);vs,fs=[],[]
    for r_ in range(int((h-.07)/red)+1):
        for c_ in range(int((w-.05)/kor)+1):
            if g.random()<.13:continue
            px=-w/2+.025+c_*kor+g.uniform(-.002,.002);py=h/2-.035-r_*red;l=g.uniform(.009,.014)*kor/.017;a=g.choice((0,0,1.57,.6));dx,dy=math.cos(a)*l/2,math.sin(a)*l/2;nx,ny=-math.sin(a)*.0036,math.cos(a)*.0036;k=len(vs);zz=deb/2+.0015;vs+=[(px-dx+nx,py-dy+ny,zz),(px-dx-nx,py-dy-ny,zz),(px+dx,py+dy,zz)];fs.append((k,k+1,k+2))
    mreza('pepeo',vs,fs,T=T)
def krugslika(ime,c,u,v,r,n=40,cvor=None):
    """Okrugla slika: sredina c, osi u i v"""
    c,u,v=Vector(c),Vector(u),Vector(v);vs=[c]+[c+(u*math.cos(2*PI*i/n)+v*math.sin(2*PI*i/n))*r for i in range(n)];me=bpy.data.meshes.new('kr');me.from_pydata(vs,[],[(0,i+1,(i+1)%n+1) for i in range(n)]);me.update();L=me.uv_layers.new(name='uv')
    for p in me.polygons:
        for l in p.loop_indices:q=vs[me.loops[l].vertex_index]-c;L.data[l].uv=(.5+q.dot(u)/r/2,.5+q.dot(v)/r/2)
    return dodaj(me,slikamat(ime),'vx','kr',cvor)
def stalno(id,x,y,rz):natpis(id,x,y,rz=rz,stalak=True);sudar(x,y,.13)
def postolje(x,y,w,d,h,mat='crno'):kutija(mat,x,y,h/2,w,d,h,rub=.006);sudar(x-w/2,y-d/2,x+w/2,y+d/2)
def skejt(T):
    """Daska s donje strane; duž x, površina prema +z"""
    vs=[];fs=[];N,Mm=26,6
    for s_ in(1,-1):
        for i in range(N+1):
            u=(i/N-.5)*.8;k=max(0,abs(u)-.27);zz=-k*.42;e=max(0,abs(u)-.3)/.1;w=.1*math.sqrt(max(0,1-e*e)) if e<1 else .002
            for j in range(Mm+1):t=j/Mm*2-1;vs.append((u,t*w,zz+s_*.006-.01*t*t*(1 if s_>0 else 1)))
    q=lambda s_,i,j:s_*(N+1)*(Mm+1)+i*(Mm+1)+j
    for i in range(N):
        for j in range(Mm):fs+=[(q(0,i,j),q(0,i+1,j),q(0,i+1,j+1),q(0,i,j+1)),(q(1,i,j),q(1,i,j+1),q(1,i+1,j+1),q(1,i+1,j))]
        for j in(0,Mm):fs.append((q(0,i,j),q(1,i,j),q(1,i+1,j),q(0,i+1,j)) if j==0 else (q(0,i,j),q(0,i+1,j),q(1,i+1,j),q(1,i,j)))
    mreza('crvenaplastika',vs,fs,True,T=T)
    for u in(-.21,.21):
        kutijaT('celik',T,(u,0,.02),(.05,.08,.03));cijevT('celik',T,[(u,-.1,.045),(u,.1,.045)],.008)
        for s_ in(-1,1):cijevT('zutatraka',T,[(u,s_*.085,.045),(u,s_*.118,.045)],.027,16)
def kutijaT(mat,T,c,d,rub=.004):
    o=kutija(mat,0,0,0,*d,rub=rub,vrsta='vx');o.matrix_world=T@TR(*c);return o
def cijevT(mat,T,L,r,n=10,**k):return cijev(mat,[tuple(T@Vector(p)) for p in L],r,n,**k)
def fliper(x,y):
    """Razbijen fliper: igra se s južne strane"""
    T=TR(x,y,.86,0,5.5);kutijaT('crvenaplastika',T,(0,0,-.13),(.6,1.3,.3),.012);kutijaT('zutatraka',T,(0,0,-.2),(.606,1.306,.035),.002);kutijaT('celik',T,(0,-.655,.0),(.62,.03,.07));[kutijaT('celik',T,(s*.305,0,.03),(.018,1.3,.03)) for s in(-1,1)]
    for a in(-.26,.26):
        for b in(-.58,.58):cijev('celik',[(x+a,y+b,0),(x+a*1.0,y+b,.62)],.02,8);okretno('guma',[(0,0),(.035,0),(.03,.02),(0,.02)],x+a,y+b,0,12)
    o=T@Vector((-.28,-.63,.022));ploha(None,o,T.to_3x3()@Vector((.56,0,0)),T.to_3x3()@Vector((0,1.2,0)),'vx',5,10,slika='h/igralo')
    o=T@Vector((-.29,-.63,.05));g_=ploha('staklo',o,T.to_3x3()@Vector((.58,0,0)),T.to_3x3()@Vector((0,1.22,0)),'vx',2,2);ploha(None,T@Vector((-.28,-.3,.0525)),T.to_3x3()@Vector((.56,0,0)),T.to_3x3()@Vector((0,.56,0)),'vx',3,3,slika='pukotine')
    for s in(-1,1):okretno('bijelo',[(0,0),(.016,0),(.014,.014),(0,.016)],*(T@Vector((s*.3,-.5,-.06))),12,ry=90*s);kutijaT('zutatraka',T@TR(s*.075,-.43,.034,s*-28),(0,0,0),(.11,.022,.018))
    for a,b in((0,.12),(-.12,.28),(.12,.28)):okretno('crvenaplastika',[(0,0),(.036,0),(.036,.012),(.028,.02),(0,.02)],*(T@Vector((a,b,.022))),18,rx=5.5);okretno('celik',[(.036,.006),(.042,.008),(.036,.011)],*(T@Vector((a,b,.022))),18,rx=5.5)
    okretno('celik',[(0,-.013),(.009,-.009),(.013,0),(.009,.009),(0,.013)],*(T@Vector((.05,-.5,.036))),14);cijevT('celik',T,[(.27,-.65,-.06),(.27,-.72,-.06)],.01);okretno('crno',[(0,0),(.018,0),(.018,.02),(0,.022)],*(T@Vector((.27,-.72,-.06))),12,rx=90)
    kutija('crvenaplastika',x,y+.56,1.37,.64,.22,.72,rub=.02);zidna('h/fliper',x,y+.45,1.39,.58,.62,0,deb=.006,nu=4,nv=4);svjetlo_=tocka((x,y+.2,1.5),7,.1,'t')
    g=random.Random(4);vs,fs=[],[]
    for i in range(34):
        a=g.uniform(0,2*PI);r=.05+.24*g.random();c=T@Vector((.02+r*math.cos(a)*.8,-.02+r*math.sin(a),.027+.01*g.random()));k=len(vs);s_=g.uniform(.008,.026);vs+=[tuple(c+Vector((s_*math.cos(a+q*2.1+g.random()*.6),s_*math.sin(a+q*2.1),.004*g.random()))) for q in range(3)];fs.append((k,k+1,k+2))
    mreza('staklorub',vs,fs);sudar(x-.34,y-.72,x+.34,y+.7)
def hlace(x,y,rz=0):
    """Hlače na štenderu"""
    T=TR(x,y,0,rz);okretno('zeljezo',[(0,0),(.17,0),(.17,.015),(.014,.03),(.014,1.16),(0,1.16)],x,y,0,20);P=lambda a,b,c:tuple(T@Vector((a,b,c)))
    for s in(-1,1):cijev('sukno',[P(s*.085,0,.86),P(s*.1,-.01,.7),P(s*.11,-.015,.46),P(s*.118,0,.28),P(s*.122,.005,.1)],lambda t:.098-.022*t+.004*math.sin(t*19),18,glat=5)
    o=okretno('sukno',[(.05,0),(.17,.02),(.186,.1),(.178,.2),(.166,.3),(.16,.3),(.165,.2)],0,0,0,26);o.data.transform(Matrix.Diagonal((1.05,.66,1,1)));o.matrix_world=T@TR(0,0,.82);o=okretno('koza',[(.168,0),(.172,.0),(.172,.035),(.168,.035)],0,0,0,26);o.data.transform(Matrix.Diagonal((1.05,.67,1,1)));o.matrix_world=T@TR(0,0,1.075);kutijaT('mesing',T,(0,-.118,1.092),(.045,.012,.036))
    sudar(x,y,.24)
def pomak(x0,y0,x1,y1,rz,f):
    """Ono što f složi oko (x0,y0) premjesti oko (x1,y1) i zakrene za rz; s njim idu i prepreke"""
    a,b=len(SVE),len(SUD);f();T=TR(x1,y1,0,rz)@Matrix.Translation((-x0,-y0,0))
    for o in SVE[a:]:o.matrix_world=T@o.matrix_world
    for q in SUD[b:]:
        if 'c' in q:x,y,r=q['c'];v=T@Vector((x,y,0));q['c']=[v.x,v.y,r]
        else:x,y,u,w=q['r'];p=[T@Vector((i,j,0)) for i in(x,u) for j in(y,w)];q['r']=[min(v.x for v in p),min(v.y for v in p),max(v.x for v in p),max(v.y for v in p)]
def pregrada(x,y0,y1,h=2.8,d=.16):
    """Samostojeći zid do iznad glave; svjetlo i zrak prolaze iznad njega"""
    n=max(1,round((y1-y0)/1.2));kutija('modro',x,(y0+y1)/2,h/2,d,y1-y0,h,rub=0);kutija('orah',x,(y0+y1)/2,h+.02,d+.03,y1-y0+.03,.04,rub=.006)
    for s in(-1,1):kutija('orah',x+s*(d/2+.007),(y0+y1)/2,.06,.014,y1-y0,.12,rub=.003)
    sudar(x-d/2,y0,x+d/2,y1)
def povijest():
    """Jedan put po godinama: desna strana (stari vijek), sjeverni zid, srednji hodnik, južni kut i zapadni hodnik prema izlazu. Dvije pregrade drže red, pa se od ulaza ne vidi izlaz"""
    H_=SOBE['H'];ljuska('H','parket2','modro',letvica='orah');ljuska('H','parket2','modro',letvica='orah',r=[*H_['dod'][:3],H_['dod'][3]+.2],zidovi={'N':None});znak('V',19.0,12.9,2.62,0);g=random.Random(5)
    traka([(24,3),(24.15,4.1),(25.3,4.95),(26.0,5.5),(26.05,7.4),(26.0,10.4),(25.2,11.25),(23.6,11.7),(22.2,11.65),(21.6,10.9),(21.5,8.0),(21.2,6.2),(20.65,5.9),(20.1,6.5),(19.5,7.6),(19.15,8.8),(19.15,11.9),(19.0,13)])
    P1,P2=22.95,20.55;pregrada(P1,3.1,10.7);pregrada(P2,7.35,12.9);E1,W1,E2,W2=P1+.08,P1-.08,P2+.08,P2-.08
    zidna('h/naslov',E1,6.2,1.75,3.4,1.5,90,deb=0,nu=6,nv=3);snop((25.0,6.2,3.35),(E1,6.2,1.75),80,56,'t')
    # desno: glina, vapnenac, stela
    vitrina(25.7,3.75);klinopis(25.7,3.73,1.145,.3,.38,180,56,8,kor=.02,red=.033);nosac(25.7,3.73,.38);natpis('vic',25.7,3.1,1.75,180,.46)
    def reklamacija():
        vitrina(22.0,3.75);klinopis(21.9,3.73,1.145,.23,.38,180,56,21,kor=.0145,red=.02,deb=.05);nosac(21.9,3.73,.38)
        for i in range(5):a=(i-2)*.05;o=okretno('bakarlos' if i%2 else 'bakar',[(0,0),(.034,.002),(.038,.014),(.028,.026),(0,.028)],22.2+.03*math.sin(i*2),3.72+a*1.1,.955+(.026 if i in(1,3) else 0),12,rz=i*30);o.data.transform(Matrix.Diagonal((1,1.35,1,1)));[setattr(v,'co',v.co*(1+.12*g.uniform(-1,1))) for v in o.data.vertices]
    pomak(22.0,3.75,27.1,3.75,0,reklamacija);natpis('eanasir',27.1,3.1,1.75,180,.46)
    pomak(25.5,3.75,27.25,5.6,90,lambda:(vitrina(25.5,3.75),ostrakon(25.5,3.73,1.115),nosac(25.5,3.73,.3)));natpis('izgovori',27.9,5.6,1.75,270,.46);zidna('h/izostanci',27.9,6.85,1.72,1.0,1.36,270,deb=.03,okvir='hrast',nu=4,nv=5);snop((26.2,6.7,3.35),(27.9,6.8,1.75),66,38,'t')
    def stela():
        kutija('beton',19.36,5.3,.09,.5,1.0,.18,rub=.01);r_=.4;izvuci('kamenstela',[(-r_,0),(r_,0),(r_,1.28)]+[(r_*math.cos(a),1.28+.34*math.sin(a)) for a in(PI*i/16 for i in range(1,16))]+[(-r_,1.28)],.2,TR(19.36,5.3,.18,90),rub=.014);zidna('h/klin',19.462,5.3,.98,.66,1.16,90,deb=.0,nu=5,nv=7);sudar(19.1,4.78,19.62,5.82)
    pomak(19.36,5.3,24.6,6.4,-90,stela);stalno('parking',25.5,6.1,20);snop((24.3,4.2,3.35),(24.6,6.3,1.1),90,36,'t')
    # istočni zid: Pompeji
    zidna('h/zidgraf',27.9,8.7,1.72,1.7,1.35,270,deb=.07,okvir='vapno',nu=6,nv=5);natpis('zidgraf',27.9,9.83,1.42,270,.42);snop((26.0,8.8,3.35),(27.9,8.7,1.75),90,40,'t')
    zidna('pompeji',27.9,11.15,1.75,1.7,1.25,270,deb=.07,okvir='vapno',nu=6,nv=5);kutija('crno',27.55,10.72,.4,.5,.5,.8,rub=.006);sudar(27.3,10.47,27.9,10.97);okretno('glina',[(0,0),(.1,0),(.15,.06),(.165,.13),(.15,.2),(.155,.215),(.17,.22),(.165,.228),(.145,.212),(.14,.19),(.155,.13),(.14,.07),(0,.02)],27.55,10.72,.8,30);natpis('pompeji',27.9,12.28,1.42,270,.42);snop((26.0,11.2,3.4),(27.9,11.15,1.75),90,40,'t')
    # sjeverni zid: srednji vijek
    for id,x,l in(('dubrovnik',26.6,25.86),('erazmo',23.7,24.42)):zidna('h/'+id,x,12.9,1.85,.95,1.2,0,deb=.04,okvir='zlato',nu=4,nv=5);natpis(id,l,12.9,1.42,0,.4);snop((x,11.1,3.4),(x,12.9,1.8),62,36,'t')
    vitrina(25.0,12.35);lopta(25.0,12.35,1.085,.13);natpis('nogomet',25.0,12.9,1.75,0,.42);snop((25.0,10.9,3.4),(25.0,12.35,1.1),60,30,'t')
    # srednji hodnik: kava pod ključem, brada, Franklin, Mozart
    def kava():
        postolje(21.9,8.5,.5,.5,.95);dzezva(21.84,8.48,.95);okretno('porculan',[(0,0),(.022,0),(.04,.055),(.037,.055),(.02,.006),(0,.006)],22.02,8.58,.965,18);okretno('porculan',[(0,0),(.05,0),(.072,.012),(.068,.014),(0,.007)],22.02,8.58,.952,22);okretno('kavacrna',[(0,.048),(.0345,.048)],22.02,8.58,.965,16)
        for i in range(8):
            t=-.21+i*.06
            for a,b in((t,-.21),(t,.21),(-.21,t),(.21,t)):cijev('zeljezo',[(21.9+a,8.5+b,.95),(21.9+a,8.5+b,1.36)],.0055,6)
        for z in(.965,1.16,1.36):
            for s in(-1,1):kutija('zeljezo',21.9,8.5+s*.21,z,.44,.014,.014,rub=0,vrsta='vx');kutija('zeljezo',21.9+s*.21,8.5,z,.014,.44,.014,rub=0,vrsta='vx')
        for i in range(8):cijev('zeljezo',[(21.69+i*.06,8.29,1.36),(21.69+i*.06,8.71,1.36)],.0045,6)
        kutija('mesing',21.9,8.732,1.13,.07,.028,.06,rub=.008,vrsta='vx');cijev('celik',[(21.878,8.73,1.155),(21.878,8.73,1.2),(21.9,8.73,1.215),(21.922,8.73,1.2),(21.922,8.73,1.155)],.006,8,glat=4)
    pomak(21.9,8.5,21.0,11.9,90,kava);natpis('kava',E2,11.9,1.72,90,.42);snop((22.3,11.9,3.35),(21.0,11.9,1.1),80,26,'t')
    def zeton():
        okretno('crno',[(0,0),(.2,0),(.2,.02),(.03,.035),(.022,.08),(.022,1.06),(0,1.06)],26.2,10.95,0,24);okretno('bronca',[(0,-.02),(.245,-.02),(.255,-.012),(.255,.012),(.245,.02),(0,.02)],26.2,10.95,1.3,48,ry=90);kutija('crno',26.2,10.95,1.06,.06,.16,.05,rub=.006);krugslika('h/zeton',(26.177,10.95,1.3),(0,-1,0),(0,0,1),.238);krugslika('h/zeton2',(26.223,10.95,1.3),(0,1,0),(0,0,1),.238);sudar(26.2,10.95,.2)
    pomak(26.2,10.95,22.35,9.7,0,zeton);natpis('brada',W1,9.05,1.42,270,.4);snop((21.0,9.6,3.35),(22.35,9.7,1.3),70,26,'t')
    zidna('h/franklin',E2,10.35,1.85,.95,1.2,90,deb=.04,okvir='zlato',nu=4,nv=5);natpis('franklin',E2,9.62,1.42,90,.36);snop((22.1,10.4,3.4),(E2,10.35,1.8),62,36,'t')
    zidna('h/mozart',E2,8.55,1.8,1.2,1.0,90,deb=.04,okvir='zlato',nu=4,nv=5);natpis('mozart',E2,7.66,1.42,90,.4);snop((22.1,8.5,3.4),(E2,8.5,1.75),76,40,'t')
    # južni kut: Pariz, Tokio, Zagreb, Washington
    hlace(22.42,6.6,-90);zidna('h/dozvola',W1,5.95,1.66,.5,.68,270,deb=.03,okvir='hrast',nu=3,nv=4);natpis('hlace',W1,5.42,1.42,270,.36);snop((21.0,6.4,3.35),(22.5,6.4,1.1),70,32,'t')
    zidna('h/tokio',W1,4.35,1.78,.98,1.3,270,deb=.04,okvir='hrast',nu=4,nv=5);natpis('tokio',W1,3.5,1.42,270,.4);snop((21.1,4.4,3.35),(W1,4.35,1.8),70,36,'n')
    def auto():
        vitrina(23.5,11.05,0,1.15,.62);T=TR(23.5,11.05,.955,0,0,0,.235);n0=len(SVE)
        for x,y in((-.95,.62),(-.95,-.62),(.95,.62),(.95,-.62)):
            okretno('guma',[(.33,-.035),(.38,-.03),(.38,.03),(.33,.035),(.33,-.035)],x,y,.38,26,rx=90);okretno('mesing',[(0,-.07),(.06,-.07),(.06,.07),(0,.07)],x,y,.38,12,rx=90);[cijev('orah',[(x,y,.38),(x+.33*math.cos(a),y,.38+.33*math.sin(a))],.014,5) for a in(q*PI/5 for q in range(10))]
        kutija('crvenot',0,0,.62,2.3,.85,.16,rub=.03,vrsta='vx');kutija('crvenot',.85,0,.9,.75,.8,.42,rub=.05,vrsta='vx');kutija('mesing',1.24,0,.88,.05,.66,.4,rub=.02,vrsta='vx');kutija('bars2',-.45,0,.88,.5,.9,.16,rub=.06,vrsta='vx');kutija('bars2',-.72,0,1.2,.14,.9,.6,rub=.06,vrsta='vx',ry=-10);cijev('orah',[(.5,.2,.8),(.1,.2,1.25)],.018,8);okretno('orah',[(.15,-.012),(.17,0),(.15,.012),(.14,0),(.15,-.012)],.08,.2,1.27,20,ry=-45);[okretno('mesing',[(0,0),(.05,0),(.09,.1),(.095,.13),(0,.12)],1.26,s,1.05,16,ry=90) for s in(-.42,.42)];[kutija('crvenot',q,s,.84,.75,.2,.025,rub=.01,vrsta='vx') for q in(-.95,.95) for s in(-.62,.62)]
        for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
    pomak(23.5,11.05,20.9,3.62,0,auto);natpis('budicki',20.9,3.1,1.72,180,.46);snop((20.9,5.2,3.35),(20.9,3.6,1.1),70,30,'t')
    def metar():
        okretno('bijelo',[(0,0),(.36,0),(.36,.1),(.35,.11),(0,.11)],24.1,8.4,0,40,vrsta='lm');figura(24.1,8.4,180,.11,'bokovi',spol=0,dob=.42,tez=.45,vis=.55,kosa='bob01',odj=['female_elegantsuit01','shoes03']);sudar(24.1,8.4,.37);K=figura(24.95,8.5,-82,0,'mobitel',spol=1,dob=.6,tez=.66,vis=.55,kosa='short02',odj=['male_elegantsuit01','shoes02']);K and mobitel(K,papir=True);sudar(24.95,8.5,.24)
        kutija('crno',23.52,8.4,.02,.42,.34,.04,rub=.005);zidna('h/metar',23.52,8.4,1.06,.26,2.04,180,deb=.025,okvir='zutatraka',nu=2,nv=12);zidna('h/metar',23.52,8.4,1.06,.26,2.04,0,deb=.025,okvir='zutatraka',nu=2,nv=12);sudar(23.52,8.4,.2)
    pomak(24.1,8.4,19.62,5.55,-90,metar);natpis('centimetar',19.1,4.15,1.42,90,.42);snop((21.2,5.5,3.35),(19.7,5.4,1.1),110,40,'t')
    # zapadni hodnik: Reykjavík, New York, Norveška
    def pas():
        cijev('celik',[(18.1,7.72,1.62),(18.17,7.72,1.6),(18.185,7.72,1.65)],.009,8,glat=4);cijev('crvenot',[(18.17,7.7,1.615),(18.15,7.64,1.4),(18.14,7.6,1.05),(18.15,7.64,.78),(18.16,7.72,.72),(18.15,7.8,.8),(18.14,7.83,1.1),(18.15,7.78,1.42),(18.17,7.735,1.615)],.0085,8,glat=8,zatvori=False);cijev('koza',[(18.16+.03*math.sin(q*PI/10)*0,7.72+.085*math.cos(q*PI/10),.63+.085*math.sin(q*PI/10)) for q in range(21)],.011,8,zatvori=False);kutija('mesing',18.165,7.72,.54,.012,.028,.034,rub=.003,vrsta='vx')
        okretno('celik',[(0,0),(.1,0),(.125,.012),(.1,.06),(.092,.06),(.085,.02),(0,.016)],18.42,7.72,0,28);sudar(18.42,7.72,.13)
    pomak(18.1,7.72,18.1,8.6,0,pas);natpis('psi',18.1,8.18,1.42,90,.36);snop((19.8,8.8,3.35),(18.15,8.6,1.1),50,28,'t')
    fliper(20.05,10.6);model('sledgehammer_01',20.03,10.4,1.12,24,tri=2600,rx=156,ry=14);natpis('fliper',W2,9.45,1.42,270,.4);snop((19.3,8.9,3.35),(20.05,10.6,1.1),100,36,'t')
    def daska():skejt(Matrix.Translation((26.95,12.8,1.62))@TR(0,0,0,0,90,0)@TR(0,0,0,76));zidna('h/carina',26.95,12.742,1.6,.72,.085,0,deb=.0,nu=3,nv=1);kutija('crno',26.95,12.86,1.62,.05,.09,.34)
    pomak(26.95,12.9,18.1,11.0,90,daska);natpis('skejt',18.1,10.45,1.42,90,.4);model('cardboard_box_01',18.42,11.72,0,12,1,tri=900);sudar(18.14,11.45,18.7,12.0);snop((19.7,11.4,3.4),(18.1,11.0,1.6),60,32,'n')
    povrsina((25.5,8,3.5),(25.5,8,0),105,3.6,8,'t');povrsina((21.6,7.6,3.5),(21.6,7.6,0),62,1.8,8,'t');povrsina((19.3,9.4,3.5),(19.3,9.4,0),40,1.6,6,'t')
def dzezva(x,y,z):
    okretno('bakar',[(0,0),(.052,0),(.058,.012),(.05,.05),(.036,.075),(.042,.095),(.039,.095),(.033,.075),(.046,.05),(.05,.014),(0,.008)],x,y,z,26);cijev('orah',[(x-.036,y,z+.082),(x-.1,y,z+.115),(x-.17,y,z+.15)],lambda t:.006+.004*t,8)
def nosac(x,y,h):
    """Mjedeni nosač za ploču nagnutu prema posjetitelju (sjever)"""
    a=h/2*math.cos(D(56));b=h/2*math.sin(D(56))
    for s in(-.07,.07):cijev('mesing',[(x+s,y+a+.045,.985),(x+s,y+a+.045,.958),(x+s,y-a-.03,.958),(x+s,y-a-.035,1.0+b)],.0045,6,glat=3)
def lopta(x,y,z,r):
    """Srednjovjekovna lopta: osam kožnih kriški, debeli šavovi i dva kruga na polovima, malo spljoštena"""
    rx=Matrix.Rotation(.75,4,'X')@Matrix.Rotation(.35,4,'Y');c0=Vector((x,y,z));f=lambda a,t,q=r:c0+rx@Vector((math.cos(a)*math.sin(t)*q,math.sin(a)*math.sin(t)*q,math.cos(t)*q*.92))
    vs,fs=[],[];nu_,nv_=64,24
    for j in range(nv_+1):
        for i in range(nu_):a=2*PI*i/nu_;t=.0001+PI*.9999*j/nv_;vs.append(tuple(f(a,t,r*(.965+.035*abs(math.sin(4*a))**.5))))
    for j in range(nv_):
        for i in range(nu_):k=(i+1)%nu_;fs.append((j*nu_+i,(j+1)*nu_+i,(j+1)*nu_+k,j*nu_+k))
    mreza('kozastara',vs,fs,glatko=True)
    for k in range(8):
        a=PI*k/4;cijev('crno',[tuple(f(a,t,r*.972)) for t in(.28+(PI-.56)*i/20 for i in range(21))],.0022,5)
        for i in range(15):t=.36+(PI-.72)*i/14;cijev('vapno',[tuple(f(a-.012/max(.2,math.sin(t)),t,r*.985)),tuple(f(a,t,r*.99)),tuple(f(a+.012/max(.2,math.sin(t)),t,r*.985))],.0014,4)
    for e in(0,PI):mreza('koza',[tuple(f(2*PI*i/20,abs(e-.3),r*1.006)) for i in range(20)]+[tuple(f(0,abs(e-.001),r*1.01))],[((i,(i+1)%20,20) if e==0 else ((i+1)%20,i,20)) for i in range(20)],glatko=True)
def ostrakon(x,y,z):
    """Krhotina vapnenca ispisana tintom"""
    g=random.Random(9);n=26;R_=[(.17+.012*math.sin(3*a+1)+.02*math.sin(5*a)+g.uniform(-.006,.006)) for a in(2*PI*i/n for i in range(n))];T=TR(x,y,z,180,56,0,1.1);P_=[(R_[i]*math.cos(2*PI*i/n)*1.15,R_[i]*math.sin(2*PI*i/n)*.92) for i in range(n)]
    vs=[(a,b,.022) for a,b in P_]+[(a*1.03,b*1.03,-.02) for a,b in P_];mreza('vapno',vs,[tuple(range(n-1,-1,-1))[::-1],tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],T=T)
    me=bpy.data.meshes.new('ost');vv=[T@Vector((0,0,.0235))]+[T@Vector((a*.985,b*.985,.0235)) for a,b in P_];me.from_pydata(vv,[],[(0,i+1,(i+1)%n+1) for i in range(n)]);me.update();L=me.uv_layers.new(name='uv');U=[(0,0)]+P_
    for p in me.polygons:
        for l in p.loop_indices:a,b=U[me.loops[l].vertex_index];L.data[l].uv=(.5+a/.42,.5+b/.36)
    dodaj(me,slikamat('h/ostrakon'),'vx','ost')

# ---------------------------------------------------------------- KAFIĆ I SUVENIRNICA
SUNCE=Vector((-.62*math.cos(D(40)),-.78*math.cos(D(40)),math.sin(D(40))))  # prema suncu: jugozapad, 40° nad obzorom
def sunce(W,kut=.9):
    l=bpy.data.lights.new('sunce','SUN');l.energy=W;l.angle=D(kut);l.color=(1,.9,.74);meta(l,SUNCE*20,(0,0,0))
def skriveno(f,*a,**k):
    """Predmet koji samo baca sjenu i odbija svjetlo u pečenju, a ne izvozi se"""
    n=len(SVE);s_=len(SUD);f(*a,**k);del SVE[n:];del SUD[s_:]
def okno(os,at,p,q,z0,z1,n,sm,prag=2.38,klupica=True):
    """Čelični prozor: okvir, prečke i staklo. sm: +1 ako je soba na većoj strani"""
    K=(lambda a,b,c,d,mat='zeljezo',t=.07,**k:kutija(mat,(a+b)/2,at+sm*.05,(c+d)/2,b-a,t,d-c,rub=.004,**k)) if os=='y' else (lambda a,b,c,d,mat='zeljezo',t=.07,**k:kutija(mat,at+sm*.05,(a+b)/2,(c+d)/2,t,b-a,d-c,rub=.004,**k))
    r=.05;K(p,q,z0,z0+r);K(p,q,z1-r,z1);K(p,p+r,z0,z1);K(q-r,q,z0,z1)
    if n==1:K(p,q,prag-.02,prag+.02)  # vodoravna prečka samo iznad staklenih vrata
    for i in range(1,n):x=p+(q-p)*i/n;K(x-.02,x+.02,z0,z1)
    if klupica and z0>.1:(kutija('hrast',(p+q)/2,at+sm*.2,z0-.01,q-p,.28,.045,rub=.008) if os=='y' else kutija('hrast',at+sm*.2,(p+q)/2,z0-.01,.28,q-p,.045,rub=.008))
    # krajevi zida do vanjskog lica
    for a,b,c,d in((p-.001,p,z0,z1),(q,q+.001,z0,z1)):
        x=a if a<p else q
        if os=='y':ploha('vapno',(x,at+(sm*.1 if x<=p else 0),c),(0,-sm*.1 if x<=p else sm*.1,0),(0,0,d-c))
        else:ploha('vapno',(at+(0 if x<=p else sm*.1),x,c),(sm*.1 if x<=p else -sm*.1,0,0),(0,0,d-c))
    o,u=((p,at+sm*.03,z0),(q-p,0,0)) if os=='y' else ((at+sm*.03,p,z0),(0,q-p,0));ploha('staklo',o,u,(0,0,z1-z0),'vx',2,2)
def stol(x,y):model('round_wooden_table_01',x,y,0,x*40,.74,tri=3000);sudar(x,y,.45)
def stolac(x,y,rz,s=1,sud=True):model('dining_chair_02',x,y,0,rz,.95,tri=2600);sud and sudar(x,y,.21)
def salica(x,y,z,kava=True):
    okretno('porculan',[(0,0),(.05,0),(.072,.012),(.068,.014),(0,.007)],x,y,z,20);okretno('porculan',[(0,0),(.022,0),(.04,.055),(.037,.055),(.02,.006),(0,.006)],x,y,z+.012,16);cijev('porculan',[(x+.036,y,z+.055),(x+.058,y,z+.05),(x+.056,y,z+.032),(x+.03,y,z+.027)],.004,6,glat=3);kava and okretno('kavacrna',[(0,.046),(.034,.046)],x,y,z+.012,14)
def aparat(x,y,z):
    """Aparat za kavu s dvije grupe; konobar mu je na istoku"""
    kutija('celik',x,y,z+.25,.42,.78,.34,rub=.03,vrsta='vx');kutija('crvenaplastika',x-.215,y,z+.27,.012,.66,.2,rub=.02,vrsta='vx');kutija('tamnozeljezo',x+.04,y,z+.05,.5,.74,.07,rub=.012,vrsta='vx');kutija('celik',x,y,z+.435,.38,.74,.025,rub=.006,vrsta='vx')
    for s in(-.2,.2):okretno('celik',[(0,0),(.035,0),(.035,.05),(0,.05)],x+.24,y+s,z+.13,16);cijev('crno',[(x+.25,y+s,z+.14),(x+.4,y+s,z+.13)],.013,8)
    for s in(-.36,.36):cijev('celik',[(x+.2,y+s,z+.3),(x+.27,y+s,z+.3),(x+.28,y+s*1.02,z+.12)],.006,8,glat=4)
    for i in range(5):
        for j in range(3):okretno('porculan',[(0,0),(.022,0),(.036,.05),(.033,.05),(.02,.006),(0,.006)],x-.12+j*.11,y-.28+i*.14,z+.448,10)
def omot(ime,x,y,z,r,h,a0,a1,n=8):
    """Naljepnica oko valjka"""
    vs=[(x+r*math.cos(D(a0+(a1-a0)*i/n)),y+r*math.sin(D(a0+(a1-a0)*i/n)),z+h*j) for j in(0,1) for i in range(n+1)];me=bpy.data.meshes.new('om');me.from_pydata(vs,[],[(i,i+1,n+2+i,n+1+i) for i in range(n)]);me.update();L=me.uv_layers.new(name='uv')
    for p in me.polygons:
        for l in p.loop_indices:k=me.loops[l].vertex_index;L.data[l].uv=(k%(n+1)/n,k//(n+1))
    dodaj(me,slikamat(ime),'vx','om')
def truba_(x,y,z,rz=0,s=1):
    """Gumena truba za bicikl; visi na kuki"""
    T=TR(x,y,z,rz,0,0,s);n0=len(SVE);okretno('crno',[(0,-.05),(.026,-.045),(.036,-.02),(.034,.005),(.014,.03),(.01,.04),(0,.04)],0,0,0,16);okretno('mesing',[(0,.04),(.008,.04),(.01,.1),(.018,.14),(.042,.18),(.046,.182),(.04,.178),(.012,.13),(0,.12)],0,0,0,18)
    for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
def kafic():
    slikan('slC',11.8,.1,0,10.55,1.85,['pobjeda','na_sebe','slijeze'])
    NEBO[:]=[(.42,.62,1.0),1.5];sunce(7);OK=[('y',-4,8.4,13.1,.45,3.1),('y',-4,13.5,14.5,0,3.1),('x',8,-3.7,-.3,.45,3.1)]
    ljuska('C','teraco','zidtopli',letvica='orah',zidovi={'N':'bijelo','E':'tamnozeleno'},okna=OK);okno('y',-4,8.4,13.1,.45,3.1,4,1);okno('y',-4,13.5,14.5,0,3.1,1,1);okno('x',8,-3.7,-.3,.45,3.1,3,1);kutija('mesing',13.62,-3.86,1.1,.03,.05,.5,rub=.01);zidna('sv/ulica',14.0,-3.9,2.74,.84,.22,180,deb=.012,nu=2,nv=1);znak('P',8.1,1.7,2.62,90)
    # vani, samo za svjetlo
    skriveno(ploha,'plocnikasfalt',(-40,-18,-.03),(100,0,0),(0,14,0));skriveno(ploha,'plocnikasfalt',(-40,-4,-.03),(48,0,0),(0,4,0));skriveno(ploha,'fasada4',(60,-17.6,0),(-100,0,0),(0,0,10));skriveno(ploha,'fasada4',(7.9,0,0),(-48,0,0),(0,0,9));skriveno(drvo,8.3,-7.2,5.4,3,1500)
    traka([(15,1.5),(13.0,1.4),(11.85,.5),(11.75,-.3),(11.75,-1.95),(12.45,-2.75),(13.4,-3.25),(15,-3.25)]);traka([(13.0,1.4),(13.2,2.4),(13.2,4.5),(9.9,4.5),(9.3,2.8),(8.9,1.8),(8,1.7)])
    # šank
    BY0,BY1=-2.15,.35;yc=(BY0+BY1)/2;L_=BY1-BY0;kutija('orah',13.02,yc,.53,.5,L_-.04,1.06,rub=.012);kutija('mramor',13.0,yc,1.085,.74,L_+.08,.05,rub=.01);n=34
    for i in range(n):kutija('hrast',12.755,BY0+.04+(L_-.08)*(i+.5)/n,.56,.03,.046,.98,rub=0,vrsta='vx')
    kutija('mesing',12.68,yc,.2,.03,L_,.03,rub=.006);sudar(12.66,BY0-.03,14.9,BY1+.03)
    kutija('orah',14.7,yc,.47,.4,L_,.94,rub=.008);kutija('mramor',14.68,yc,.96,.44,L_,.04,rub=.006);kutija('orah',14.87,-1.45,1.9,.06,1.4,1.3,rub=.01);[kutija('hrast',14.74,-1.45,z,.24,1.4,.035,rub=.005) for z in(1.38,1.82,2.26)];g=random.Random(6)
    for z in(1.4,1.84):
        for i in range(8):
            if g.random()<.9:model('wine_bottles_01',14.74,-2.06+i*.175,z,g.uniform(0,360),.95,samo=[g.choice(['bordeaux','alsace','burgundy','champagne'])],tri=650,sredi=True)
    for i in range(13):okretno('caša',[(0,0),(.03,0),(.036,.11),(.033,.11),(.027,.006),(0,.006)],14.74,-2.08+i*.106,2.28,12)
    n0=len(SVE);K=figura(13.95,-1.0,270+20,0,'mobitel',spol=1,dob=.55,tez=.6,kosa='short04',odj=['male_elegantsuit01','shoes02'],cvor='konobar');K and mobitel(K)
    for o in SVE[n0:]:o['cvor']='konobar';o['pivot']=[13.95,-1.0,0]
    aparat(13.05,-1.72,1.11);kutija('staklo',13.0,-.02,1.28,.44,.6,.32,rub=0,vrsta='vx');kutija('mramor',13.0,-.02,1.125,.4,.56,.02,rub=.004,vrsta='vx');[model('croissant',12.9+.17*(i%2),-.2+.15*(i//2),1.135,70+i*25,.95,tri=700) for i in range(4)];model('strawberry_chocolate_cake',13.0,.17,1.14,0,1,tri=4000);salica(12.86,-.62,1.11)
    zidna('cjenik',14.9,-.2,1.95,1.06,1.44,270,deb=.05,okvir='hrast',nu=4,nv=6);stalno('cjenik',12.35,.62,265);natpis('konobar',12.82,-1.12,rz=270,stalak=1.215,w=.36);zidna('neon',14.84,-.95,3.3,2.5,.5,270,deb=0,nu=2,nv=1,cvor='neon')
    for y in(-1.72,-.38):model('bar_chair_round_01',12.38,y,0,0,1,tri=3500);sudar(12.38,y,.2)
    # u kutu uz prozor dvoje pričaju; do njih je slobodan stol s kojeg se sve čuje, a razgovor je otisnut i na papirnatom podlošku
    stol(9.05,-3.15);stolac(8.44,-3.15,90);stolac(9.7,-3.13,270);figura(8.46,-3.15,90,.0,'s_mobitel',**osoba(20,dob=.5));figura(9.68,-3.13,270,.0,'s_prekrizi',**osoba(5,dob=.55));salica(8.86,-3.1,.745);salica(9.24,-3.2,.745);model('cigarette_pack',9.05,-2.93,.745,20,1,tri=900);stalno('stolovi',10.02,-3.6,172)
    def rez(x,y,r):kutija('mesing',x,y,.79,.2,.05,.1,r,rub=.005);n=Vector((math.sin(D(r)),-math.cos(D(r)),0))*.0275;zidna('rez',x+n.x,y+n.y,.79,.17,.07,r,deb=.003,nu=2,nv=1);zidna('rez',x-n.x,y-n.y,.79,.17,.07,r+180,deb=.003,nu=2,nv=1)
    stol(9.05,-1.55);stolac(8.44,-1.55,90);stolac(9.72,-1.55,270,sud=False);rez(9.02,-1.3,60)
    for x,u in((9.27,1),(8.84,-1)):ploha(None,(x+.14*u,-1.59-.2*u,.7465),(0,.4*u,0),(-.28*u,0,0),'vx',3,2,slika='razgovor')
    stol(11.0,-3.1);stolac(10.38,-3.1,90);stolac(11.62,-3.1,270);rez(11.0,-3.1,160)
    stol(10.65,-.95);stolac(10.65,-.33,0);stolac(10.65,-1.57,180);rez(10.65,-.95,110);stalno('rezervirano',9.75,-.3,150)
    natpis('vani',8.1,.28,1.42,90,.42)
    # donja strana stola
    okretno('hrast',[(0,-.03),(.6,-.03),(.62,-.02),(.62,.0),(.6,.01),(0,.01)],14.62,3.25,.72,40,ry=-90,vrsta='lm');okretno('tamnozeljezo',[(0,.01),(.12,.01),(.12,.022),(.045,.026),(.045,.05),(0,.05)],14.62,3.25,.72,24,ry=-90);[kutija('zeljezo',14.66,3.25+s*.3,.05,.34,.06,.1) for s in(-1,1)];sudar(14.28,2.62,14.9,3.88)
    for i in range(46):a=g.uniform(0,2*PI);r=.15+.42*math.sqrt(g.random());m='zvaka%d'%(1+i%4);okretno(m,[(0,.014),(.014,.012),(.02+.006*g.random(),0)],14.609,3.25+r*math.cos(a),.72+r*math.sin(a),8,ry=-90)
    stalno('zvake',13.95,4.0,318)
    # klupa i zelenilo uz izlaz
    model('painted_wooden_bench',8.42,3.3,0,90,1,tri=630);sudar(8.12,2.72,8.7,3.88);model('potted_plant_01',8.5,2.9+1.45,0,0,1.15,tri=9000,bez=['pebbles']);sudar(8.5,4.35,.3);model('potted_plant_02',14.62,4.55,0,30,1.1,tri=6000,bez=['dirt']);sudar(14.62,4.55,.22)
    for x in(8.75,12.75):model('potted_plant_04',x,-3.78,.47,x*40,1.4,samo=['plant'],tri=2200)
    # svjetiljke
    for x,y,z in((13.0,-1.75,3.5),(13.0,-.9,3.5),(13.0,-.05,3.5),(11.0,-3.1,3.3),(10.65,-.95,3.3),(9.05,-3.1,3.3),(9.05,-1.55,3.3)):model('hanging_industrial_lamp',x,y,z,0,.62,tri=2200);cijev('zeljezo',[(x,y,z),(x,y,4)],.006,6);svjetlotijelo('#ffd59a',5,[(0,-.04),(.05,0),(0,.05)],x,y,z-.78,12);tocka((x,y,z-.88),34,.07,'t')
    snop((12.6,.6,3.8),(14.85,-.2,1.9),70,36,'n');snop((13.0,4.6,3.8),(14.6,3.25,.8),70,34,'n');snop((11.9,1.6,3.8),(13.95,-1.0,1.5),60,24,'t')
    suvenirnica(g)
M['nocplavo']=dict(b='#141d42',h=.95)
def sutra():
    """Zadnja soba: zora na zidovima, 417 žaruljica (crta ih preglednik, ovdje su samo grla i svjetlo), kartice i dva sjedala iz tramvaja"""
    Q=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zarulje.json')));h=3.6;ljuska('L','hrast',None,'nocplavo',sokl=False)
    def zid(a,b,z0,z1,ua,ub):
        me=bpy.data.meshes.new('zid');me.from_pydata([(*a,z0),(*b,z0),(*b,z1),(*a,z1)],[],[(0,1,2,3)]);me.update();L=me.uv_layers.new(name='uv')
        for i,q in enumerate([(ua,z0/h),(ub,z0/h),(ub,z1/h),(ua,z1/h)]):L.data[i].uv=q
        dodaj(me,slikamat('zora'),'lm','zid')
    # nebo teče oko sobe bez šava: na istoku i zapadu nastavlja se zrcalno
    uw=lambda y:.025+(y-.1)/4;ue=lambda y:.975-(y-.1)/4;us=lambda x:(x-15)/4;un=lambda x:.275+(18.9-x)*.45/3.8
    S_=lambda x0,x1,z0,z1:zid((x1,.1),(x0,.1),z0,z1,us(x1),us(x0));N_=lambda x0,x1,z0,z1:zid((x0,2.9),(x1,2.9),z0,z1,un(x0),un(x1));E_=lambda y0,y1,z0,z1:zid((18.9,y1),(18.9,y0),z0,z1,ue(y1),ue(y0));W_=lambda y0,y1,z0,z1:zid((15.1,y0),(15.1,y1),z0,z1,uw(y0),uw(y1))
    S_(15.1,18.9,0,h);E_(.1,2.9,0,h);N_(15.1,17.75,0,h);N_(17.75,18.85,2.4,h);N_(18.85,18.9,0,h);W_(.1,.7,0,h);W_(.7,2.3,2.4,h);W_(2.3,2.9,0,h)
    for a,b in(((15.1,.108),(18.9,.108)),((18.892,.1),(18.892,2.9)),((15.108,.1),(15.108,.7))):kutija('hrast',(a[0]+b[0])/2,(a[1]+b[1])/2,.05,max(.016,abs(a[0]-b[0])),max(.016,abs(a[1]-b[1])),.1,rub=.003)
    traka([(18.3,3),(18.2,2.5),(17.5,1.9),(16.4,1.55),(15,1.5)])
    # grla i žice
    for x,y,z,v in Q['z']:
        if v>=2:okretno('mesing',[(0,.03),(.017,.03),(.017,.07),(.006,.082),(0,.082)],x,y,z,8);cijev('crno',[(x,y,z+.08),(x,y,h)],.0032,4,zatvori=False)
        else:n=Vector(((0,1,0),(-1,0,0),(1,0,0),(0,-1,0))[0 if y<.2 else 1 if x>18.8 else 2 if x<15.2 else 3]);p=Vector((x,y,z))-n*.03;e=n.to_track_quat('Z','Y').to_euler();okretno('mesing',[(0,0),(.02,0),(.017,.02),(0,.02)],*p,8,*[math.degrees(a) for a in e])
    # lančić posjetiteljeve žaruljice visi kroz grlo do ispod stakla
    x,y,z,_=Q['z'][-1];cijev('mesing',[(x+.03,y,z+.06),(x+.045,y,z+.05),(x+.045,y,z-.2)],.0022,5,cvor='lancic',pivot=(x,y,z));okretno('crveno',[(0,-.028),(.01,-.024),(.014,-.008),(.008,.012),(0,.016)],x+.045,y,z-.215,14,cvor='lancic',pivot=(x,y,z));sudar(x,y,.1)
    for i,(w,a,z_,nag) in enumerate(Q['k']):
        T=(TR(a,.112,z_,180,0,0) if w=='S' else TR(18.888,a,z_,270,0,0))@Euler((0,D(nag),0)).to_matrix().to_4x4();me=bpy.data.meshes.new('ka');b,c=.11,.075;me.from_pydata([(-b,0,-c),(b,0,-c),(b,0,c),(-b,0,c)],[],[(0,1,2,3)]);me.update();L=me.uv_layers.new(name='uv')
        for j,q in enumerate([(0,0),(1,0),(1,1),(0,1)]):L.data[j].uv=q
        dodaj(me,slikamat('l/%d'%i),'vx','ka',T=T);g=T@Vector((0,-.001,.069));G=min((Vector(q[:3]) for q in Q['z'] if q[3]<2 and q[2]>g.z+.02 and (q[1]<.2 if w=='S' else q[0]>18.8)),key=lambda q:(q-g).length);cijev('bijelo',[g,G],.0016,4,zatvori=False)
    zidna('bolje',17,.1,1.47,2.7,.34,180,deb=0,nu=8,nv=1);natpis('sutra',15.1,.4,1.42,90,.44);natpis('sjela',18.62,.1,1.42,180,.4)
    # dva sjedala iz tramvaja: gospođa sa štapom napokon sjedi, mjesto do nje je slobodno
    for y in(.8,1.34):
        T=TR(18.55,y,0,270);n0=len(SVE);kutija('tram',0,0,.46,.46,.44,.07,rub=.025);kutija('tram',0,.21,.78,.46,.06,.62,rub=.025,rx=-8);kutija('tramsivo',0,.05,.22,.1,.3,.42,rub=.01);cijev('zuto',[(-.18,.25,1.02),(-.18,.27,1.14),(.18,.27,1.14),(.18,.25,1.02)],.014,8)
        for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
    figura(18.5,.8,270,0,'sjedi',spol=0,dob=.98,tez=.52,vis=.28,kosa='bob02',odj=['female_casualsuit02','shoes03']);cijev('orah',[(18.02,.52,0),(18.2,.5,.8)],.011,10);cijev('orah',[(18.2,.5,.8),(18.205,.5,.835),(18.17,.5,.855),(18.12,.5,.84)],.012,10,glat=4);okretno('guma',[(0,0),(.017,0),(.014,.035),(0,.035)],18.02,.52,0,12)
    sudar(18.0,.45,18.95,1.62);sudar(15.1,2.1,15.6,2.95)
    for i,(x,y,z,v) in enumerate(Q['z']):
        if v==1 and i%7==0:tocka((x,.34,z),7,.05,'t')
        elif v!=1 and i%11==0:tocka((min(18.66,max(15.34,x)),min(2.66,max(.34,y)),z-.05),6,.05,'t')
CIJENE_Z=(.62,1.1)
OBRIS=[(.1,.358),(.1,.345),(.205,.318),(.248,.285),(.308,.118),(.212,.078),(.207,.02),(.204,-.15),(.208,-.35),(.1,-.358)]
def majica_(k,i,x,y,z,rz,cj=True):
    """Majica na drvenoj vješalici, na kuki na zidu; ispod nje cijena"""
    T=TR(x,y,z,rz);P_=[(a,b) for a,b in OBRIS]+[(0,-.36)]+[(-a,b) for a,b in OBRIS[::-1]];n=len(P_);h=.05;bm=bmesh.new();f=[bm.verts.new((a,-h,b)) for a,b in P_];r=[bm.verts.new((a*.985,-.012,b)) for a,b in P_];bm.faces.new(f[::-1]);[bm.faces.new((f[q],f[(q+1)%n],r[(q+1)%n],r[q])) for q in range(n)]
    bmesh.ops.triangulate(bm,faces=[q for q in bm.faces if len(q.verts)>4]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=bpy.data.meshes.new('maj');bm.to_mesh(me);bm.free()
    if sum(p.area*p.normal.y for p in me.polygons)>0:me.flip_normals()
    me.update();L=me.uv_layers.new(name='uv')
    for p in me.polygons:
        for l in p.loop_indices:v=me.vertices[me.loops[l].vertex_index].co;L.data[l].uv=(.5+v.x/.64,.5+v.z/.74)
    dodaj(me,slikamat(f'sv/{k}{i}'),'lm','maj',T=T);W=lambda a,b,c:T@Vector((a,b,c))
    cijev('hrast',[W(-.2,-.03,.318),W(-.1,-.03,.357),W(0,-.03,.37),W(.1,-.03,.357),W(.2,-.03,.318)],.0085,8,glat=3);cijev('celik',[W(0,-.03,.372),W(0,-.03,.395),W(.018,-.03,.412),W(.012,-.03,.432),W(-.008,-.03,.43)],.0026,6,glat=4);cijev('celik',[W(0,0,.425),W(0,-.045,.425),W(0,-.05,.44)],.004,6)
    if cj:p=W(0,0,-.435);zidna(f'sv/{k}c{i}',p.x,p.y,p.z,.5,.085,rz,deb=.006,okvir='bijelo' if k=='sm' else 'crno',nu=2,nv=1)
def suvenirnica(g):
    """Lijevo mirna bijela strana „Za sebe”, desno narančasta „Za druge”; između njih zid. Na obje strane najprije majice, ispod njih dvije police"""
    for x,m in((11.475,'bijelo'),(11.525,'narancasto')):kutija(m,x,6.1,1.25,.05,1.6,2.5,rub=.004)
    sudar(11.4,5.28,11.6,6.95);kutija('narancasto',13.2,6.885,1.25,3.3,.02,2.5,rub=0);kutija('narancasto',14.885,5.7,1.25,.02,2.4,2.5,rub=0);zidna('sv/sebe',9.8,6.88,2.86,2.6,.5,0,deb=.02,okvir='bijelo',nu=4,nv=1);zidna('sv/druge',13.2,6.88,2.86,2.6,.5,0,deb=.02,okvir='narancasto',nu=4,nv=1)
    for x0,x1,m,nm in((8.2,11.4,'hrast','s'),(11.6,14.8,'crno','d')):
        for i,z in enumerate(CIJENE_Z):kutija(m,(x0+x1)/2,6.72,z,x1-x0,.32,.035,rub=.005);zidna(f'sv/{nm}{i}',(x0+x1)/2,6.558,z,x1-x0-.02,.085,0,deb=.0,nu=6,nv=1)
        for x in(x0+.02,x1-.02):kutija(m,x,6.74,.64,.03,.3,1.28,rub=.004)
        sudar(x0,6.5,x1,6.95)
    for i in range(4):majica_('sm',i,8.66+.765*i,6.9,2.08,0);majica_('dm',i,12.06+.765*i,6.87,2.08,0)
    for i,y in enumerate((6.2,5.6)):majica_('sm',4+i,11.45,y,1.72,270);majica_('dm',4+i,14.875,y-.1,1.72,270)
    Z=[z+.018 for z in CIJENE_Z];P=lambda x0,k:[x0+.1+1.05*k+q for q in(.12,.27,.42,.57,.72,.87)]
    def salice(ime,x0,k,bo):
        for i,x in enumerate(P(x0,k)):y=6.66+(.06*(i%2) if x0>11 else .03);okretno(bo[i%3],[(0,0),(.04,0),(.042,.006),(.042,.1),(.038,.1),(.038,.008),(0,.008)],x,y,Z[1],22);cijev(bo[i%3],[(x+.04,y,Z[1]+.082),(x+.07,y,Z[1]+.074),(x+.07,y,Z[1]+.034),(x+.04,y,Z[1]+.026)],.006,8,glat=4);omot(ime,x,y,Z[1]+.018,.0428,.066,-165,-15)
    # --- za sebe: malo, uredno, s razmakom
    salice('sv/salicak',8.2,0,('bijelo',)*3)
    for s in(-1,1):x=8.2+.1+1.05+.495+s*.22;zidna('sv/torba',x,6.74,Z[1]+.195,.34,.38,0,deb=.03,okvir='platno',nu=3,nv=3);cijev('platno',[(x-.085,6.72,Z[1]+.375),(x-.08,6.7,Z[1]+.47),(x,6.69,Z[1]+.5),(x+.08,6.7,Z[1]+.47),(x+.085,6.72,Z[1]+.375)],.011,6,glat=4)
    for x in P(8.2,2)[::2]:kutija('hrast',x,6.72,Z[1]+.012,.17,.07,.024,rub=.003,vrsta='vx');zidna('sv/oprostite',x,6.72,Z[1]+.085,.15,.105,0,deb=.004,okvir='papir',nu=2,nv=2)
    for x in P(8.2,0)[::2]:
        cijev('tamnozeljezo',[(x-.075,6.7,Z[0]+.05),(x-.07,6.7,Z[0]+.14),(x,6.7,Z[0]+.185),(x+.07,6.7,Z[0]+.14),(x+.075,6.7,Z[0]+.05)],.008,8,glat=5);[okretno('crno',[(0,-.018),(.036,-.018),(.04,0),(.036,.018),(0,.018)],x+s*.072,6.7,Z[0]+.045,18,ry=90) for s in(-1,1)]
    for x in P(8.2,1)[::2]:[kutija('platno' if (j+int(x*7))%2 else 'bijelo',x,6.7,Z[0]+.012+j*.024,.15,.15,.022,rub=.006,vrsta='vx') for j in range(5)]
    for x in P(8.2,2)[::2]:okretno('celik',[(0,0),(.048,0),(.05,.006),(.05,.026),(.046,.032),(0,.034)],x,6.7,Z[0],24)
    # --- za druge: sve, puno, naguravno
    for i,x in enumerate(P(11.6,0)):drek(x,6.66+.07*(i%2),Z[1],.95,i*70,'zlatosjaj',N=46,st=8)
    salice('sv/salica',11.6,1,('narancasto','bijelo','bijelo'))
    for i,x in enumerate(P(11.6,2)):okretno('crveno',[(0,.03),(.046,.03),(.044,.05),(.03,.062),(0,.066)],x,6.66+.05*(i%2),Z[1],22);okretno('zutatraka',[(0,0),(.056,0),(.056,.03),(0,.03)],x,6.66+.05*(i%2),Z[1],22)
    for i,x in enumerate(P(11.6,0)[::2]):zidna('sv/blok',x+.04,6.68,Z[0]+.09,.24,.18,g.uniform(-9,9),deb=.03,okvir='papir',nu=2,nv=2)
    for i in range(7):x=P(11.6,1)[0]+.02+i*.125;[okretno(('platnocrveno','bijelo','platnozuto')[q%3],[(0,-.03),(.05,-.03),(.05,.03),(0,.03)],x,6.6+.06*q+.03,Z[0]+.05,16,rx=90) for q in range(4)]
    for i,x in enumerate(P(11.6,2)):truba_(x,6.66+.05*(i%2),Z[0]+.05,i*40,1.0)
    # stol sa složenim majicama i košare s rasprodajom
    kutija('hrast',10.15,5.72,.36,1.15,.5,.72,rub=.01);sudar(9.55,5.45,10.75,5.99)
    for i,(x,bo) in enumerate(((9.79,('bijelo','platno','bijelo')),(10.15,('platnoplavo','platnoplavo','bijelo')),(10.51,('tamnozeleno','platno','tamnozeleno')))):
        for j in range(6):kutija(bo[j%3],x+.004*math.sin(j*3+i),5.72+.004*math.cos(j*2),.737+j*.031,.27,.33,.028,g.uniform(-1.5,1.5),rub=.012,vrsta='vx')
    kutija('hrast',12.3,5.72,.36,.95,.5,.72,rub=.01);sudar(11.8,5.45,12.8,5.99)
    for s,mm in((-.23,'zlatosjaj'),(.23,None)):
        model('wicker_basket_01',12.3+s,5.72,.72,90,1.1,tri=2600)
        for i in range(9):
            a=i*2.4;r=.035*math.sqrt(i);X,Y_=12.3+s+r*math.cos(a),5.72+r*1.5*math.sin(a);drek(X,Y_,.75+.016*(i%3),.5,i*50,'zlatosjaj',N=28,st=6) if mm else okretno('crveno',[(0,0),(.028,.0),(.027,.018),(0,.03)],X,Y_,.76+.016*(i%3),12,rx=g.uniform(-30,30),ry=g.uniform(-30,30))
    # jedna blagajna za obje strane
    kutija('hrast',11.5,4.85,.5,1.0,.46,1.0,rub=.01);kutija('mramor',11.5,4.85,1.015,1.06,.52,.03,rub=.006);sudar(10.98,4.6,12.02,5.1);model('CashRegister_01',11.44,4.95,1.03,0,.62,tri=2600);okretno('porculan',[(0,0),(.05,0),(.075,.012),(.07,.012),(0,.006)],11.85,4.78,1.03,20)
    stalno('zasebe',8.78,5.85,28);stalno('zadruge',14.2,5.75,-35)
    for x in(9.0,10.6):snop((x,4.9,3.8),(x,6.8,1.75),95,50,'n')
    for x in(12.5,13.9):snop((x,4.9,3.8),(x,6.8,1.75),105,50,'n')
    snop((13.2,5.2,3.8),(14.85,5.8,1.7),60,42,'n');snop((9.8,5.2,3.8),(11.45,5.9,1.7),55,42,'n');povrsina((11.5,4.5,3.9),(11.5,4.5,0),70,5,1.6,'t')

# ---------------------------------------------------------------- ZAHOD
def zahod():
    ljuska('W','sah','bijelo','bijelo',letvica='plocicabijela',sokl=False)
    for a,b,w,rz in((17,-3.9,3.8,180),(18.9,-2,3.8,270),(17,-.1,3.8,0)):zidna(f'wc{(180,270,0).index(rz)}',a,b,2.0,w,1.56,rz,deb=0,nu=10,nv=5)
    zidna('wc3',15.1,-1.45,2.0,2.7,1.56,90,deb=0,nu=8,nv=5)
    for o,u in(((18.9,-3.895,0),(-3.8,0,0)),((18.895,-.1,0),(0,-3.8,0)),((15.1,-.105,0),(3.8,0,0)),((15.105,-2.8,0),(0,2.7,0))):ploha('plocicabijela',o,u,(0,0,1.2));v_=Vector(u).normalized();m=Vector(o)+Vector(u)/2;kutija('crno',m.x,m.y,1.205,abs(u[0]) or .02,abs(u[1]) or .02,.025,rub=0)
    # kabina
    for x in(17.3,):kutija('uredzeleno',x,-.85,1.08,.03,1.5,1.9,rub=.004)
    kutija('uredzeleno',18.78,-1.6,1.08,.24,.03,1.9,rub=.004);[cijev('celik',[(x,-1.6,0),(x,-1.6,2.1)],.016,8) for x in(17.3,18.66)];cijev('celik',[(17.3,-1.6,2.1),(18.9,-1.6,2.1)],.014,8);sudar(17.24,-1.62,17.36,-.1)
    T=TR(18.66,-1.6,0,-62);c=T@Vector((-.44,-.0,1.06));kutija('uredzeleno',c.x,c.y,1.06,.86,.03,1.78,-62,rub=.004);n_=Vector((math.sin(D(-62)),-math.cos(D(-62)),0));zidna('zahod',c.x+n_.x*.017,c.y+n_.y*.017,1.06,.84,1.72,-62,deb=0,nu=4,nv=6);zidna('zahod',c.x-n_.x*.017,c.y-n_.y*.017,1.06,.84,1.72,118,deb=0,nu=4,nv=6);sudar(c.x,c.y,.14);sudar(c.x-n_.y*.3,c.y+n_.x*.3,.12);sudar(c.x+n_.y*.3,c.y-n_.x*.3,.12)
    o=okretno('porculan',[(0,0),(.12,0),(.11,.1),(.13,.22),(.19,.34),(.2,.4),(.165,.405),(.15,.36),(.08,.24),(0,.22)],18.1,-.52,0,30);o.data.transform(Matrix.Diagonal((.92,1.25,1,1)));o=okretno('bijelo',[(.1,0),(.2,0),(.205,.012),(.2,.022),(.1,.022),(.095,.012),(.1,0)],18.1,-.52,.405,30);o.data.transform(Matrix.Diagonal((.92,1.25,1,1)));kutija('porculan',18.1,-.2,.62,.38,.17,.36,rub=.03,vrsta='vx');okretno('celik',[(0,0),(.022,0),(.02,.014),(0,.016)],18.1,-.2,.8,14);sudar(17.85,-.85,18.35,-.1)
    o=okretno('bijelo',[(0,0),(.2,0),(.205,.012),(.2,.022),(0,.022)],18.1,-.27,.63,30,rx=-98);o.data.transform(Matrix.Diagonal((.92,1.2,1,1)))
    cijev('celik',[(18.86,-.62,.78),(18.8,-.62,.78),(18.8,-.5,.78)],.008,8);okretno('karton',[(.018,-.05),(.021,-.05),(.021,.05),(.018,.05),(.018,-.05)],18.8,-.54,.765,14,rx=90)
    okretno('bijelo',[(0,0),(.05,0),(.045,.13),(.04,.13),(.04,.02),(0,.02)],17.5,-.3,0,18);cijev('bijelo',[(17.5,-.3,.05),(17.5,-.28,.38)],.008,8)
    # umivaonik
    o=okretno('porculan',[(0,0),(.1,.0),(.19,.07),(.225,.15),(.21,.155),(.17,.08),(.09,.03),(0,.025)],15.36,-1.45,.72,32);okretno('porculan',[(0,0),(.1,0),(.07,.1),(.065,.72),(0,.72)],15.28,-1.45,0,20);cijev('celik',[(15.18,-1.45,.86),(15.18,-1.45,1.02),(15.26,-1.45,1.06),(15.33,-1.45,1.0)],.011,8,glat=4);[okretno('celik',[(0,0),(.022,0),(.02,.03),(0,.034)],15.18,-1.45+s,.87,12) for s in(-.09,.09)];sudar(15.1,-1.75,15.66,-1.15)
    kutija('ogledalo',15.108,-1.45,1.62,.012,.56,.72,rub=.002,vrsta='vx');kutija('celik',15.14,-.78,1.38,.1,.28,.36,rub=.02,vrsta='vx');zidna('wcpapir',15.192,-.78,1.4,.2,.14,90,deb=.002,okvir='papir',nu=1,nv=1)
    # flomaster na lancu
    kutija('celik',16.0,-3.88,1.34,.06,.03,.06,rub=.006);[lanac(16.0+.012*i+.14*math.sin(i*PI/26),-3.87,1.33-.24*math.sin(i*PI/22),0,90*(i%2),.022) for i in range(20)];cijev('crno',[(16.32,-3.86,1.27),(16.33,-3.85,1.15)],.0085,10);cijev('crveno',[(16.33,-3.85,1.15),(16.332,-3.849,1.112)],.009,10)
    stalno('zahod',18.05,-3.3,165);traka([(15,-3.25),(16.9,-3.0)])
    model('metal_trash_can',15.45,-.45,0,0,.62,samo=['metal_trash_can'],bez=['lid','rust','handle'],tri=1500,sredi=True);sudar(15.45,-.45,.24);[mreza('zguzva',*gruda(15.45+.09*math.cos(i*2.3),-.45+.09*math.sin(i*2.3),.52+.03*(i%3),.06,i)) for i in range(7)];[mreza('zguzva',*gruda(x,y,.03,.035,i+20)) for i,(x,y) in enumerate(((15.85,-.7),(16.0,-.35),(15.7,-.95)))]
    for x in(16.1,17.9):kutija('bijelo',x,-2,2.86,1.24,.16,.06,rub=.01,vrsta='vx');svijetli('#f2f7ff',5,(x-.58,-1.94,2.826),(1.16,0,0),(0,-.12,0));povrsina((x,-2,2.8),(x,-2,0),42,1.15,.12,'n')
def gruda(x,y,z,r,seed):
    g=random.Random(seed);bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r)
    for v in bm.verts:v.co*=g.uniform(.72,1.15)
    vs=[(v.co.x+x,v.co.y+y,v.co.z+z) for v in bm.verts];bm.verts.index_update();fs=[[v.index for v in f.verts] for f in bm.faces];bm.free();return vs,fs

# ---------------------------------------------------------------- ULICA ISPRED KAFIĆA
def drvo(x,y,h,seed,n=3600,r0=.11):
    g=random.Random(seed);V3=Vector;vr=V3((x+.1,y,h*.5));cijev('kora',[(x,y,0),(x+.03,y,h*.25),tuple(vr)],lambda t:r0*(1-.45*t),9);G=[]
    for i in range(7):
        a=i*2.4+g.random();k=V3((x+.1+math.cos(a)*h*.2*g.uniform(.6,1.1),y+math.sin(a)*h*.2*g.uniform(.6,1.1),h*g.uniform(.66,.95)));m_=(vr+k)/2+V3((0,0,.12));cijev('kora',[tuple(vr),tuple(m_),tuple(k)],lambda t:r0*.5*(1-.75*t),6);G.append((k,h*g.uniform(.13,.19)))
    for m in('lisce','lisce2'):
        vs,fs=[],[]
        for i in range(n//2):
            k,r=G[g.randrange(len(G))];d=V3((g.gauss(0,1),g.gauss(0,1),g.gauss(0,.8))).normalized()*r*(.45+.6*g.random());c=k+d;u=V3((g.gauss(0,1),g.gauss(0,1),g.gauss(0,1))).normalized();w=u.cross(V3((g.gauss(0,1),g.gauss(0,1),g.gauss(0,1)))).normalized();s=g.uniform(.042,.074);j=len(vs);vs+=[tuple(c-u*s),tuple(c+w*s*.55),tuple(c+u*s),tuple(c-w*s*.55)];fs.append((j,j+1,j+2,j+3))
        mreza(m,vs,fs)
def oknov(x,y,z,w,h,n,sv=False,mat='vapno'):
    """Prozor na pročelju uz os x; n=+1 gleda prema sjeveru"""
    K=lambda m,a,d,c,sx,sy,sz:kutija(m,a,y+n*d,c,sx,sy,sz,rub=0,vrsta='vx');K('tamnostaklo',x,.012,z,w,.02,h)
    for s in(-1,1):K(mat,x+s*(w/2+.07),.04,z,.14,.08,h+.14);K('bijelo',x+s*(w/2-.02),.03,z,.04,.03,h);K('bijelo',x,.03,z+s*(h/2-.02),w,.03,.04);sv and K('hrast',x+s*w*.33,.035,z,w*.33,.03,h)
    K(mat,x,.07,z+h/2+.12,w+.4,.14,.16);K(mat,x,.08,z-h/2-.07,w+.44,.16,.09);K('bijelo',x,.035,z,.07,.03,h)  # dvokrilno, bez vodoravne prečke
def procelje(x0,x1,y,H,mat,n,g,lokal=None,kat=3,balkon=False):
    """Zagrebačka kuća: prizemlje s lokalima, katovi s prozorima, vijenac i krov"""
    w=x1-x0;o,u=((x1,y,0),(-w,0,0)) if n>0 else ((x0,y,0),(w,0,0));ploha(mat,o,u,(0,0,H),'lm',ime='proc');kutija('beton',(x0+x1)/2,y+n*.05,.3,w,.1,.6,rub=.01);kutija('vapno',(x0+x1)/2,y+n*.08,3.75,w,.16,.2,rub=.02);kutija('vapno',(x0+x1)/2,y+n*.18,H-.15,w,.36,.3,rub=.04);kutija('vapno',(x0+x1)/2,y+n*.08,H-.55,w,.16,.12,rub=.02)
    N=max(2,round(w/2.3));kh=(H-4.1)/kat
    for i in range(N):
        x=x0+w*(i+.5)/N
        for k in range(kat):oknov(x,y,3.9+kh*(k+.5)+.05,1.0,min(1.75,kh*.62),n,g.random()<.14)
        if i==N//2 and not lokal:kutija('orah',x,y+n*.05,1.35,1.5,.1,2.7,rub=.01,vrsta='vx');[kutija('vapno',x+s*.9,y+n*.08,1.45,.26,.16,2.9,rub=.01,vrsta='vx') for s in(-1,1)]
        elif lokal:kutija('tamnostaklo',x,y+n*.03,1.55,w/N-.5,.04,2.3,rub=0,vrsta='vx');[kutija('orah',x+s*(w/N-.5)/2,y+n*.05,1.55,.08,.1,2.4,rub=0,vrsta='vx') for s in(-1,1)]
        else:oknov(x,y,1.95,1.05,1.7,n)
    if balkon:
        x=(x0+x1)/2;kutija('vapno',x,y+n*.5,3.98,2.6,1.0,.14,rub=.02)
        for i in range(21):cijev('zeljezo',[(x-1.25+i*.125,y+n*.95,4.05),(x-1.25+i*.125,y+n*.95,4.95)],.012,4)
        kutija('zeljezo',x,y+n*.95,4.97,2.6,.05,.05,rub=0,vrsta='vx');[model('potted_plant_04',x-.8+q*.8,y+n*.8,4.05,q*70,2.4,samo=['plant'],tri=900) for q in range(3)]
    a=(x1+.15,y+n*.36,H),(x0-.15,y+n*.36,H);(ploha('crijep',(a[0]),(-(w+.3),0,0),(0,-n*5,3.1),'lm') if n>0 else ploha('crijep',(a[1]),(w+.3,0,0),(0,-n*5,3.1),'lm'));[kutija('fasada5',x0+w*q,y-n*2.4,H+1.9,.7,.5,1.6,rub=.01,vrsta='vx') for q in(.25,.8)]
    for o_ in SVE[-3:]:pass
def tramvaj_(y):
    """Plavi tramvaj, 18 m, tri članka; vozi se duž x"""
    k=dict(cvor='tramvan',pivot=(0,y,0));
    for i,(a,b) in enumerate(((-9,-3.2),(-2.9,2.9),(3.2,9))):
        x=(a+b)/2;L=b-a;kutija('tram',x,y,.95,L,2.3,1.1,rub=.05,vrsta='vx',**k);kutija('tamnostaklo',x,y,1.98,L-.12,2.27,1.0,rub=.03,vrsta='vx',**k);kutija('tram',x,y,2.72,L,2.3,.5,rub=.09,vrsta='vx',**k);kutija('trambijelo',x,y,2.5,L+.004,2.31,.05,rub=0,vrsta='vx',**k);kutija('tamnicelik',x,y,.33,L-.5,2.05,.24,rub=.02,vrsta='vx',**k);kutija('tramsivo',x,y,3.05,L*.62,1.5,.22,rub=.05,vrsta='vx',**k)
        for q in range(4):kutija('tram',a+L*(q+.5)/4+L/8*(1 if q<3 else 0)*1,y,1.98,.09,2.305,1.02,rub=0,vrsta='vx',**k) if q<3 else None
        for s in(-1,1):kutija('tamnostaklo',x,y+s*1.13,1.45,1.25,.06,1.95,rub=.01,vrsta='vx',**k);kutija('zuto',x,y+s*1.145,1.45,.04,.05,1.95,rub=0,vrsta='vx',**k)
    for x in(-3.05,3.05):kutija('guma',x,y,1.6,.34,2.1,2.3,rub=.02,vrsta='vx',**k)
    for s in(-1,1):kutija('tamnostaklo',s*8.99,y,1.95,.06,1.9,1.15,rub=.02,vrsta='vx',**k);kutija('tamnostaklo',s*9.0,y,2.75,.03,1.1,.26,rub=0,vrsta='vx',**k);[okretno('papir',[(0,0),(.1,0)],s*9.012,y+q*.8,.95,14,ry=90*s,**k) for q in(-1,1)]
    cijev('zeljezo',[(.0,y,3.1),(.7,y,3.9),(.1,y,4.75)],.03,6,**k);kutija('zeljezo',.1,y,4.77,.06,1.3,.05,rub=0,vrsta='vx',**k)
def vani():
    NEBO[:]=[(.46,.64,1.0),1.15];sunce(5.5);g=random.Random(12);X0,X1=-46,58
    l=bpy.data.lights.new('odbljesak','SUN');l.energy=1.1;l.angle=D(60);l.color=(1,.93,.82);meta(l,(3,12,9),(0,0,0))  # svjetlo odbijeno s osunčane strane ulice
    ploha('plocnikasfalt',(X0,-7,0),(X1-X0,0,0),(0,3,0),'lm');ploha('plocnikasfalt',(X0,-4,0),(8-X0,0,0),(0,4,0),'lm');ploha('zagrebasfalt',(X0,-14.5,-.12),(X1-X0,0,0),(0,7.4,0),'lm');ploha('plocnikasfalt',(X0,-17.5,0),(X1-X0,0,0),(0,3.1,0),'lm')
    for y in(-7.05,-14.45):kutija('mramor',(X0+X1)/2,y,-.055,X1-X0,.14,.14,rub=.01)
    for yt in(-9.1,-12.3):
        for s in(-.5,.5):ploha('celik',(X0,yt+s-.035,-.112),(X1-X0,0,0),(0,.07,0),'vx',60,1);ploha('guma',(X0,yt+s+.04,-.114),(X1-X0,0,0),(0,.05,0),'vx',60,1)
        cijev('zeljezo',[(X0,yt,4.8),(X1,yt,4.8)],.013,4)
    for i in range(6):ploha('zebra',(16.6,-7.5-i*1.15,-.115),(3.2,0,0),(0,-.55,0) if False else (0,.55,0),'lm')
    for x in(-34,-16,2,24,44):
        for y,s in((-6.7,1),(-14.8,-1)):cijev('tamnozeljezo',[(x,y,0),(x,y,6.3)],lambda t:.07-.025*t,8)
        cijev('zeljezo',[(x,-6.7,5.9),(x,-10.7,5.25),(x,-14.8,5.9)],.009,4)
    for x in(-9.5,7.1,21):model('street_lamp_01',x,-4.55 if x>8 else -6.2,0,0,1.05,tri=2600)
    # južna strana ulice
    F=[(-46,-34,11,'fasada4',0,0),(-34,-22,12.3,'fasada3',1,0),(-22,-11.5,10.6,'fasada',0,1),(-11.5,-1,12.4,'fasada2',1,0),(-1,8.5,10.9,'fasada4',0,1),(8.5,18.5,12.2,'fasada',1,0),(18.5,28,10.4,'fasada3',0,1),(28,39,12.4,'fasada5',1,0),(39,49,11.2,'fasada2',0,0),(49,58,12,'fasada4',1,0)]
    for a,b,H,m,l,bk in F:procelje(a,b,-17.5,H,m,1,g,l,3,bk)
    # sjeverna strana: muzej i kuće do njega
    procelje(-10.5,-.05,0,11.4,'fasada3',-1,g,0,3,1);procelje(-22,-10.5,0,12.2,'fasada4',-1,g,1);procelje(-34,-22,0,10.8,'fasada2',-1,g,0);procelje(-46,-34,0,12,'fasada',-1,g,1)
    ploha('tamnozeleno',(0,-.02,0),(8,0,0),(0,0,9.2),'lm');kutija('vapno',4,-.14,9.05,8,.3,.3,rub=.04);kutija('beton',4,-.06,.3,8,.1,.6,rub=.01);[oknov(x,-.02,6.6,1.15,2.1,-1) for x in(1.2,3.1,5.0,6.9)];kutija('orah',2.1,-.06,1.3,1.9,.1,2.6,rub=.01,vrsta='vx');[kutija('tamnostaklo',2.1+s*.46,-.1,1.4,.78,.05,2.2,rub=0,vrsta='vx') for s in(-1,1)];zidna('sv/muzej',4.1,-.02,4.35,6.6,.95,0,deb=.03,okvir='crno',nu=8,nv=2);kutija('tamnostaklo',5.7,-.05,1.6,2.6,.05,1.9,rub=0,vrsta='vx');[kutija('vapno',5.7+s*1.38,-.07,1.6,.14,.1,2.1,rub=0,vrsta='vx') for s in(-1,1)]
    for x0,m in((X0,1),(X1,-1)):ploha('fasada4',(x0,-18 if m>0 else 0,0),(0,18*m,0),(0,0,11),'lm') if m<0 else ploha('fasada3',(x0,0,0),(0,-18,0),(0,0,11),'lm')
    # terasa
    for i,(x,y,r) in enumerate(((1.6,-3.0,20),(4.9,-3.4,-15),(3.2,-5.2,80),(10.1,-5.5,95),(12.6,-5.35,80))):model('outdoor_table_chair_set_01',x,y,0,r,1,tri=3600)
    suncobran(1.6,-3.0,0,0,0,'tenda','bijelo',2.35,True);suncobran(4.9,-3.4,0,0,20,'tenda','bijelo',2.35,True);suncobran(10.1,-5.5,0,0,10,'tenda','bijelo',2.35,True)
    for x,y,r,p_,i in((1.45,-3.62,164,'s_mobitel',8),(4.72,-2.78,-15,'s_prica',11)):figura(x,y,r,0,p_,**osoba(i))
    for x in(-3.6,-1.2,6.6):model('planter_box_01',x,-6.35,0,0,1.15,tri=1500);[model('potted_plant_04',x-.3+.3*q,-6.35,.42,q*80,2.2,samo=['plant'],tri=900) for q in range(3)]
    for x,y,h,s in((-6,-5.9,5.6,1),(8.3,-6.35,5.4,3),(16.2,-6.1,5.8,4),(-14,-5.9,6,5),(27,-5.9,5.6,6),(-3,-15.6,5.4,7),(12.2,-15.7,5.6,8),(24,-15.6,5.2,9)):drvo(x,y,h,s,1900);kutija('zeljezo',x,y,.0,1.1,1.1,.03,rub=0,vrsta='vx')
    # živi postav: auto na pločniku, vreća pokraj kante, romobil preko staze
    [model('auto',5.6,-13.9,-.07,48,.95,samo=[d],mat=m,tri=t) for d,m,t in(('lak','lakplavi',5000),('crno','plasticna',2200),('staklo','tamnostaklo',1400),('zrcalo','celik',None),('far','porculan',None),('stop','crveno',None),('guma','guma',None),('disk','zeljezo',600),('naplatak','celik',1800))];model('metal_trash_can',15.0,-5.0,0,20,.85,samo=['metal_trash_can'],bez=['lid','rust','handle'],tri=1400,sredi=True);[model('trashbag',14.45-.3*q,-5.05+.25*q,0,q*70,.9,tri=900) for q in range(2)];romobil(7.0,-4.7,70,1);drekmali_(6.05,-4.55)
    K=figura(6.4,-15.9,-60,0,'telefonira',**osoba(9));tramvaj_(-9.1)
def drekmali_(x,y):drek(x,y,0,.62,30,'kora')
