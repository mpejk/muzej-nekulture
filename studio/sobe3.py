# Promjenjivi postav (tri postava), Otvorenje, Galerija, Ogledalo. Povijest, Kafić, Zahod i Ulica ispred su u sobe4.py
from sobe2 import *
from plaza import plaza
def _r(pod,zid,**k):
    ljuska('R',pod,zid,**k);znak('H',24.0,6.9,2.62,0);kutija('crno',27.5,3.3,.5,.5,.5,1.0,rub=.01);kutija('zuto',27.5,3.3,1.02,.4,.4,.05,rub=.012);sudar(27.2,3.0,27.8,3.6);zidna('postav',27.9,3.3,1.75,.9,.5,270,deb=.02,nu=3,nv=2)
    for i in range(3):okretno(('narancasto','bijelo','zeleno')[i],[(0,0),(.05,0),(.045,.025),(0,.03)],27.5,3.17+i*.13,1.045,18)
def lapidarij():
    _r('beton','bordo',zidovi={'N':'crno'},letvica='crno');traka([(28,5.7),(26.7,5.35),(26.2,4.3),(25.1,3.85),(24.05,4.5),(23.7,5.8),(24,7)])
    g=random.Random(11);S_=[(25.0,4.9,-35,1.0,1.75,0),(22.4,5.9,-12,1.05,1.5,1),(20.3,5.4,35,1.0,1.9,2),(21.3,3.6,20,.95,1.45,3),(19.9,2.9,70,1.05,1.8,4),(20.9,1.2,125,1.0,1.4,5),(23.2,1.0,172,1.1,1.85,6),(24.0,3.3,8,.9,1.3,7)]
    for x,y,rz,w,h,i in S_:
        bm=bmesh.new();nx,nz=14,18;d=.24;F=[];lom=[g.uniform(-.09,.06) for _ in range(nx+1)]
        def P3(a,b,f):
            X=(a/nx-.5)*w;Z=b/nz*(h+(lom[a] if b==nz else 0)*(1));r=.006*math.sin(a*2.3+b*1.7+i)+.005*math.sin(a*5.1-b*3.1);ed=.03 if a in(0,nx) else 0
            return Vector((X,f*(d/2-ed*.5)+ (0 if f<0 else r*3),Z))
        me=None;vs=[];fs=[]
        for f in(-1,1):
            k=len(vs);vs+=[P3(a,b,f) for b in range(nz+1) for a in range(nx+1)];q=lambda a,b:k+b*(nx+1)+a
            for b in range(nz):
                for a in range(nx):F_=(q(a,b),q(a+1,b),q(a+1,b+1),q(a,b+1));fs.append(F_ if f<0 else F_[::-1])
        N=(nx+1)*(nz+1);B=[(a,0) for a in range(nx)]+[(nx,b) for b in range(nz)]+[(a,nz) for a in range(nx,0,-1)]+[(0,b) for b in range(nz,0,-1)]
        for j in range(len(B)):
            (a,b),(c,e)=B[j],B[(j+1)%len(B)];p,q_=b*(nx+1)+a,e*(nx+1)+c;fs.append((p,p+N,q_+N,q_)) 
        T=TR(x,y,.13,rz);mreza('kamen',vs,fs,False,T=T);kutija('zeljezo',*(T@Vector((0,0,-.065))),w+.1,d+.14,.13,rz,rub=.006);n=Vector((math.sin(D(rz)),-math.cos(D(rz)),0))
        c=Vector((x,y,.13+h*.54))+n*(d/2+.006);zidna(f'kom/{i}',c.x,c.y,c.z,w*.88,h*.74,rz,deb=.0,nu=4,nv=5);sudar(x,y,.5 if i!=7 else .45)
        snop((x+n.x*1.9+.3*n.y,y+n.y*1.9-.3*n.x,4.0),(x,y,1.0),210,34,'t')
    natpis('lapidarij',26.75,3.75,rz=160,stalak=True);sudar(26.75,3.75,.13);povrsina((23.5,3.5,4.1),(23.5,3.5,0),60,6,4,'h')
M['kamen']=dict(b='#c9bda4',h=.9,t='plaster_grey_04',s=1.2,tint=1)
def rucnik():
    slikan('slR',24.95,5.05,0,26.95,6.6,['bokovi','pobjeda','slijeze'],1)
    _r('pijesak','nebo',letvica='pijesak');traka([(28,5.7),(26.8,5.7),(25.6,5.45),(24.4,6.1),(24,7)])
    plaza();model('plastic_monobloc_chair_01',20.6,6.0,0,160,1,tri=3000);sudar(20.6,6.0,.35);natpis('rucnik',26.7,4.45,rz=170,stalak=True);sudar(26.7,4.45,.13)
    zidna('more',23.5,.1,2.15,8.7,4.0,180,deb=0,nu=24,nv=12);zidna('sat612',19.1,3.5,2.6,1.9,.9,90,deb=.04,nu=4,nv=3)
    # sunce je tek na obzoru: niska, topla svjetlost s mora i dugačke sjene, a odozgo samo plavičasto nebo
    l=bpy.data.lights.new('sunce','SPOT');l.energy=1;l.spot_size=D(168);l.spot_blend=.3;l.shadow_soft_size=.035;l.color=(1,.5,.27);l.use_nodes=True;t_=l.node_tree;f_=t_.nodes.new('ShaderNodeLightFalloff');f_.inputs['Strength'].default_value=95;t_.links.new(f_.outputs['Constant'],next(n for n in t_.nodes if n.type=='EMISSION').inputs['Strength']);meta(l,(21.6,.2,.74),(23.3,5,.35))
    povrsina((23.5,3.5,4.1),(23.5,3.5,0),120,8,6,(.4,.47,.95));povrsina((22.2,.2,1.9),(23,3,1.0),46,6,.9,(1,.52,.45));snop((26.2,5.4,4.0),(27.8,4.2,1.5),46,36,'t')
def susjedi():
    _r('sah','uredzeleno',letvica='orah',zidovi={'W':'okeruljeno'});traka([(28,5.7),(26.7,5.35),(26.2,4.3),(25.2,3.5),(24.4,4.3),(23.8,5.6),(24,7)])
    # oglasna ploča na slobodnim zidovima i dva paravana
    def par(x,y,rz,w=2.5):
        T=TR(x,y,0,rz);kutija('uredzeleno',x,y,1.2,w,.1,2.1,rz,rub=.006)
        for s in(-1,1):c=T@Vector((s*(w/2-.1),0,0));kutija('zeljezo',c.x,c.y,.08,.06,.6,.05,rz);kutija('zeljezo',c.x,c.y,.6,.05,.05,1.2,rz)
        for s in(-.8,0,.8):c=T@Vector((s*w/2.2,0,0));sudar(c.x,c.y,.34)
        return T
    A=par(23.2,2.2,28);B_=par(21.6,4.9,-22);P_=[(0,A,-.72,1.55),(1,A,.05,1.62),(2,A,.8,1.5),(3,B_,-.75,1.55),(4,B_,.02,1.5),(5,B_,.78,1.6)];g=random.Random(3)
    for i,T,a,z in P_:
        rz=28 if T is A else -22;c=T@Vector((a,-.05,z));o=zidna(f'ob/{i}',c.x,c.y,c.z,.62,.84,rz,deb=.003,okvir='papir',nu=3,nv=4);o.data.transform(Matrix.Translation(c)@Matrix.Rotation(D(g.uniform(-4,4)),4,Vector((math.sin(D(rz)),-math.cos(D(rz)),0)))@Matrix.Translation(-c))
    def papir_(i,x,y,z,rz,k):
        c=Vector((x,y,z));o=zidna(f'ob/{i}',x,y,z,.62,.84,rz,deb=.003,okvir='papir',nu=3,nv=4);R_=Matrix.Translation(c)@Matrix.Rotation(D(k),4,Vector((math.sin(D(rz)),-math.cos(D(rz)),0)))@Matrix.Translation(-c)
        for q in SVE[-2:]:q.data.transform(q.matrix_world.inverted()@R_@q.matrix_world);q.visible_shadow=q.visible_diffuse=False
    # poleđina paravana
    for n_,(T,rz,a,z) in enumerate(((A,28,-.74,1.52),(A,28,.02,1.6),(A,28,.8,1.55),(B_,-22,-.76,1.6),(B_,-22,.0,1.52),(B_,-22,.78,1.58))):c=T@Vector((a,.05,z));papir_(8+n_,c.x,c.y,c.z,rz+180,g.uniform(-4,4))
    # zidovi: jedan preko drugoga, koliko stane
    Z_=[(14,1.25,1.98),(15,1.98,1.86),(16,2.7,2.02),(6,3.42,1.9),(17,4.14,2.0),(7,4.88,1.88),(18,5.6,1.98),(19,1.55,1.12),(20,2.38,1.05),(21,3.2,1.08),(22,4.5,1.1),(23,5.3,1.07)]
    for k_,(i,y,z) in enumerate(Z_):papir_(i,19.1+.008*(k_%3),y,z,90,g.uniform(-5,5))
    for k_,(i,x,z) in enumerate(((24,20.05,1.95),(25,20.82,1.84),(26,21.6,1.97),(27,20.4,1.06),(28,21.3,1.0),(29,22.4,1.9))):papir_(i,x,.1+.008*(k_%3),z,180,g.uniform(-5,5))
    figura(25.3,5.2,-60,0,'prekrizene',cvor='r0',**osoba(7,dob=.82));sudar(25.3,5.2,.2,cvor='r0');figura(20.3,2.6,200,0,'uho',cvor='r1',**osoba(2,dob=.8,tez=.7,kosa='bob02'));sudar(20.3,2.6,.2,cvor='r1')
    natpis('susjedi',26.75,3.75,rz=160,stalak=True);sudar(26.75,3.75,.13)
    for x,y in((21.2,2.6),(24.6,3.6)):svjetlotijelo('#ffedd0',3.2,[(0,-.1),(.13,-.08),(.17,0),(0,0)],x,y,4.18,20);tocka((x,y,3.95),170,.15,'t')
    snop((24.3,.5,4),(23.2,2.2,1.6),110,50,'n');snop((20.9,2.6,4),(21.6,4.9,1.6),110,50,'n');snop((21.3,4.2,4),(19.2,4.2,1.6),60,50,'n')
def vitrina(x,y,rz=0,w=.7,d=.5):
    kutija('crno',x,y,.47,w,d,.94,rz,rub=.006);kutija('bars',x,y,.948,w-.04,d-.04,.012,rz,rub=0)
    T=TR(x,y,0,rz)
    for a in(-1,1):
        for b in(-1,1):c=T@Vector((a*(w/2-.006),b*(d/2-.006),1.2));kutija('staklorub',c.x,c.y,1.2,.009,.009,.5,rz,rub=0,vrsta='vx')
    kutija('staklo',x,y,1.2,w,d,.5,rz,rub=0,vrsta='vx');r=max(w,d)/2+.06
    c,s=abs(math.cos(D(rz))),abs(math.sin(D(rz)));sudar(x-(w*c+d*s)/2,y-(w*s+d*c)/2,x+(w*c+d*s)/2,y+(w*s+d*c)/2);snop((x+.35,y+(.9 if y<10 else -.9),3.35),(x,y,1.05),42,26,'t',tijelo=True)
M['crvenitepih']=dict(b='#8e1a14',h=.96);M['ogledalo']=dict(b='#e8ecec',h=.03,m=1);M['glina']=dict(b='#a8764f',h=.9);M['crvenot']=dict(b='#7c1a17',h=.25)
def casa(K,cvor=None,piv=None,mat='vino'):
    c=(K['hand_r']+K['hand_r_vrh'])/2+Vector((0,0,.02));okretno('caša',[(0,-.1),(.032,-.1),(.032,-.096),(.004,-.088),(.004,-.01),(.033,.03),(.038,.075),(.033,.12),(.031,.12),(.035,.075),(.03,.034),(0,.006)],c.x,c.y,c.z,18,cvor=cvor,pivot=piv);okretno(mat,[(0,.012),(.029,.036),(.0335,.062),(0,.063)],c.x,c.y,c.z,16,cvor=cvor,pivot=piv)
GRUPE=[]
def uokviri(ime,x,y,z,w,h,rz,snaga=130):
    """Slika u debelom zlatnom okviru s reflektorom"""
    a=D(rz);n=Vector((math.sin(a),-math.cos(a),0));u=Vector((math.cos(a),math.sin(a),0));o=Vector((x,y,z));zidna(ime,x,y,z,w,h,rz,deb=.03,okvir='zlato',nu=5,nv=5)
    for q,(b,l) in enumerate(((.07,.07),(.04,.1),(.03,.055))):
        d_=w/2+b/2+[0,.07,.11][q];e_=h/2+b/2+[0,.07,.11][q]
        for s in(-1,1):c=o+u*s*d_+n*l/2;kutija('zlato',c.x,c.y,c.z,b,l,2*e_+b,rz,rub=.012);c=o+Vector((0,0,s*e_))+n*l/2;kutija('zlato',c.x,c.y,c.z,2*d_-b,l,b,rz,rub=.012)
    p=o+n*1.9;snop((p.x,p.y,3.95),(x,y,z-.1),snaga,46,'n')
def otvorenje():
    ljuska('V','beton','bijelo',letvica='bijelo');znak('G',10.4,13.1,2.62,180)
    traka([(19,13),(18.9,14.6),(17.6,15.8),(15.2,15.6),(13.2,15.4),(10.9,15.4),(10.4,14.4),(10.4,13)])
    # popis na podlozi s kvačicom, nagnut prema posjetitelju
    okretno('zeljezo',[(0,0),(.19,0),(.19,.014),(.02,.026),(.02,1.06),(0,1.06)],17.1,13.5,0,22);nl=D(27);u_,n_=Vector((-1,0,0)),Vector((0,1,0));v_=Vector((0,0,1))*math.cos(nl)-n_*math.sin(nl);w_=u_.cross(v_);c_=Vector((17.1,13.63,1.26));T=Matrix((u_,v_,w_)).transposed().to_4x4();T.translation=c_;n0=len(SVE)
    kutija('hrast',0,0,-.009,.68,1.0,.014,rub=.005,vrsta='vx');kutija('celik',0,.455,.008,.24,.055,.022,rub=.006,vrsta='vx');cijev('celik',[(-.1,.48,.02),(-.1,.5,.045),(.1,.5,.045),(.1,.48,.02)],.005,8);kutija('crno',0,-.47,.012,.5,.016,.036,rub=.004,vrsta='vx')
    cijev('plavo',[(.1,-.448,.016),(-.05,-.452,.016)],.0055,8);cijev('celik',[(-.05,-.452,.016),(-.066,-.452,.016)],.0028,6)
    for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
    cijev('bijelo',[tuple(T@Vector(p)) for p in((.1,-.448,.016),(.22,-.5,.03),(.33,-.3,.03),(.335,.1,.01),(.3,.46,.006))],.0022,5,glat=6)
    ploha(None,c_-u_*.31-v_*.462+w_*.0015,u_*.62,v_*.9,'vx',4,5,slika='popis');sudar(16.8,13.3,17.4,13.85);natpis('popis',17.88,13.5,rz=180,stalak=True);sudar(17.88,13.5,.13);figura(16.3,13.55,150,0,'prekrizene',spol=0,dob=.45,tez=.42,vis=.65,kosa='bob02',odj=['female_elegantsuit01','shoes03']);sudar(16.3,13.55,.2)
    # zatvoreni krugovi: središta u kutovima, figure gledaju u sredinu
    for g_,(cx,cy,n,r0,rr) in enumerate([(12.55,16.6,4,20,.52),(14.05,18.05,4,75,.52)]):
        for j in range(n):
            a=2*PI*j/n+D(r0);x,y=cx+rr*math.cos(a),cy+rr*math.sin(a);rz=math.degrees(math.atan2(cx-x,-(cy-y)));i=g_*4+j;nm=f'o{g_}{j}';p=('casa','casa','casa','prekrizene')[j%4];K=figura(x,y,rz,0,p,cvor=nm,**osoba(i*5+2+g_,odj=(['male_elegantsuit01','shoes02'] if (i*5+2+g_)%2 else ['female_elegantsuit01','shoes03'])));sudar(x,y,.24,cvor=nm)
            if K and p=='casa':casa(K,nm,(x,y,0))
            GRUPE.append((nm,cx,cy))
    # crveni tepih pred zidom sponzora
    zidna('presica',10.7,18.9,1.36,3.0,2.25,0,deb=.05,okvir='bijelo',nu=10,nv=8);kutija('crvenitepih',10.7,17.8,.007,1.7,2.1,.014,rub=.004)
    for x in(9.72,11.68):
        for y in(16.95,17.85,18.7):okretno('mesing',[(0,0),(.15,0),(.15,.012),(.06,.03),(.022,.045),(.022,.9),(.034,.915),(.034,.95),(.02,.965),(.036,.99),(.03,1.02),(0,1.035)],x,y,0,20);sudar(x,y,.13)
        for a,b in((16.95,17.85),(17.85,18.7)):cijev('bordo',[(x,a+(b-a)*t,.93-.24*(1-(2*t-1)**2)) for t in(0,.12,.28,.5,.72,.88,1)],.019,10,glat=3);sudar(x-.05,a,x+.05,b)
    snop((10.1,15.6,3.8),(10.7,18.6,1.3),150,46,'n');snop((11.5,15.6,3.8),(10.7,18.3,1.2),110,46,'n')
    uokviri('kr/4',16.6,18.9,2.3,1.7,1.1,0)
    # fontana
    kutija('bijelo',13.2,13.5,.42,.75,.7,.84,rub=.008);sudar(12.8,13.1,13.6,13.9);vs=[]
    o=okretno('porculan',[(0,0),(.1,.0),(.17,.03),(.215,.1),(.235,.2),(.23,.28),(.2,.34),(.185,.345),(.195,.28),(.2,.2),(.18,.11),(.12,.05),(0,.035)],13.2,13.55,.85,32);o.data.transform(Matrix.Diagonal((1,.82,1,1)));kutija('porculan',13.2,13.33,1.14,.44,.07,.42,rub=.03,vrsta='vx');okretno('celik',[(0,0),(.02,0),(.02,.06),(0,.06)],13.2,13.36,1.35,12);zidna('izlozak',13.2,13.85,.5,.6,.36,180,deb=.012,okvir='crno',nu=3,nv=2)
    vs=[(13.35+(.5+.13*math.sin(3*a)+.07*math.sin(5*a+1))*math.cos(a)*r,14.1+(.3+.08*math.sin(2*a+1))*math.sin(a)*r,.004+.003*(1-r)) for r in(1,.6) for a in(2*PI*i/40 for i in range(40))]+[(13.35,14.1,.008)];fs=[(i,(i+1)%40,40+(i+1)%40,40+i) for i in range(40)]+[(40+i,40+(i+1)%40,80) for i in range(40)];mreza('voda',vs,fs,True);model('WetFloorSign_01',14.25,14.0,0,160,1,tri=300);natpis('fontana',12.35,13.75,rz=190,stalak=True);sudar(12.35,13.75,.13);sudar(14.25,14.0,.16)
    # svečana riječ: govornik, papir, mikrofon
    K=figura(15.3,13.5,180,0,'mobitel',spol=1,dob=.55,tez=.6,kosa='short04',odj=['male_elegantsuit01','shoes02'],cvor='govornik');sudar(15.3,13.5,.24);K and mobitel(K,papir=True)
    okretno('zeljezo',[(0,0),(.15,0),(.15,.014),(.014,.03),(.011,1.42),(0,1.42)],15.3,14.02,0,24);cijev('zeljezo',[(15.3,14.02,1.41),(15.3,13.9,1.5)],.008,8);okretno('plasticna',[(0,-.07),(.016,-.07),(.02,.03),(.027,.05),(.029,.075),(.02,.1),(0,.108)],15.3,13.88,1.51,18,rx=62);sudar(15.3,14.02,.15)
    natpis('rijec',15.98,14.35,rz=170,stalak=True);sudar(15.98,14.35,.13)
    # rečenice kritičara u okvirima. Istočni zid: okvir, a ispod njega ono o čemu se piše
    natpis('tekst',19.9,13.42,1.42,270,.42)
    for i,y in enumerate((14.45,15.9,17.35)):uokviri(f'kr/{i}',19.9,y,1.95,.98,1.2,270)
    for k in range(4):y=14.45+(k-1.5)*.2;okretno('papir',[(0,.004),(.04,.004),(.043,.006),(.043,.011),(0,.012)],19.9,y,1.0,24,ry=-90);okretno('plavo',[(.04,.0),(.0475,.0),(.0485,.012),(.0455,.016),(.042,.013)],19.9,y,1.0,28,ry=-90)
    kutija('bijelo',19.78,15.9,.94,.24,.24,.03,rub=.004);o=okretno('crveno',[(0,0),(.022,.002),(.042,.016),(.05,.038),(.046,.06),(.028,.076),(.012,.074),(0,.07)],19.78,15.9,.955,26)
    for k in range(5):a=2*PI*k/5+.3;cijev('zeleno',[(19.78,15.9,1.03),(19.78+.018*math.cos(a),15.9+.018*math.sin(a),1.034),(19.78+.034*math.cos(a),15.9+.034*math.sin(a),1.024)],.0032,6,glat=3)
    cijev('zeleno',[(19.78,15.9,1.028),(19.783,15.902,1.052)],.0028,6)
    for f_ in(0,2.094,4.189):cijev('platno',[(19.884+.008*math.cos(f_+t*1.9),17.35+.008*math.sin(f_+t*1.9),.91+.0125*t) for t in range(0,15)],.0078,7,glat=3)
    okretno('celik',[(0,0),(.006,0),(.006,.004),(0,.005)],19.873,17.35,1.06,10,ry=-90)
    # sjeverni zid: betonski kolut o kuki, a iznad gostiju dva velika okvira
    uokviri('kr/3',18.9,18.9,1.95,.98,1.2,0);cijev('beton',[(18.9+.235*math.cos(2*PI*k/28),18.81,.72+.235*math.sin(2*PI*k/28)) for k in range(29)],.078,14);cijev('celik',[(18.9,18.9,.895),(18.9,18.79,.89),(18.9,18.77,.915)],.007,8)
    uokviri('kr/5',13.85,18.9,2.35,1.7,1.1,0)
    # južni zid: o publici, visoko iznad nje
    for i,x in((6,12.55),(7,14.8),(8,17.0)):uokviri(f'kr/{i}',x,13.1,2.92,1.7,1.1,180,150)
    uokviri('kr/9',9.1,14.15,1.95,.98,1.2,90)
    figura(18.72,17.72,68,0,'prekrizene',cvor='gl0',**osoba(22,odj=['female_elegantsuit01','shoes03']));sudar(18.72,17.72,.22,cvor='gl0')
    # gumb
    kutija('bijelo',9.22,16.2,.65,.24,.5,1.3,rub=.008);sudar(9.1,15.9,9.4,16.5);okretno('mesing',[(0,0),(.085,0),(.085,.02),(0,.02)],9.34,16.2,1.1,24,ry=90);okretno('crveno',[(0,0),(.06,0),(.055,.035),(.035,.05),(0,.055)],9.36,16.2,1.1,24,ry=90,cvor='gumb',pivot=(9.36,16.2,1.1));zidna('nedirati',9.1,16.2,1.85,.9,.56,90,deb=.02,okvir='crveno',nu=3,nv=2);natpis('gumb',9.1,15.2,1.42,90,.4)
    for x in(11,13.6,16.2,18.6):snop((x,15.4,3.8),(x-.3,17.6,.9),130,52,'n');
    snop((13.4,15.5,3.8),(13.2,13.4,1),70,28,'n');snop((16.7,16.4,3.8),(16.6,18.85,2.1),120,32,'t');snop((11.2,15.8,3.8),(9.2,16.2,1.4),60,34,'n');snop((17.6,15.4,3.8),(17.1,13.5,1.2),60,34,'n')
    for x in(11.5,17):svijetli('#ffffff',2.6,(x-1.4,15.35,3.985),(2.8,0,0),(0,-.16,0));povrsina((x,15.3,3.95),(x,15.3,0),170,2.8,.3,'n')
def galerija():
    ljuska('G','parket','tamnozeleno',letvica='zlato');znak('O',16.4,7.1,2.62,180);natpis('ogledalo',17.58,7.1,1.42,180,.42);snop((17.5,8.7,3.95),(17.58,7.1,1.4),46,26,'t')
    traka([(10.4,13),(10.6,12.35),(11.9,11.6),(15.6,11.6),(16.4,10.9),(16.4,7)]);traka([(16.1,8.55),(10.6,8.55)])
    Q=[('vozac',12.35,12.9,0),('pas',14.35,12.9,0),('susjed',16.35,12.9,0),('sluzbenica',17.9,11.2,270),('gost',17.9,9.0,270),('strucnjak',14.1,7.1,180),('pusacica',12.2,7.1,180),('majka',10.3,7.1,180)]
    for id,x,y,rz in Q:
        a=D(rz);n=Vector((math.sin(a),-math.cos(a),0));u=Vector((math.cos(a),math.sin(a),0));o=Vector((x,y,1.86));w,h=.94,1.18
        zidna('port/'+id,x,y,1.86,w,h,rz,deb=.03,okvir='zlato',nu=4,nv=5)
        for q,(b,l) in enumerate(((.085,.07),(.05,.1),(.035,.055))):
            d_=(w/2+b/2+[0,.085,.135][q]);e_=(h/2+b/2+[0,.085,.135][q])
            for s in(-1,1):c=o+u*s*d_+n*l/2;kutija('zlato',c.x,c.y,c.z,b,l,2*e_+b,rz,rub=.014);c=o+Vector((0,0,s*e_))+n*l/2;kutija('zlato',c.x,c.y,c.z,2*d_-b,l,b,rz,rub=.014)
        for sx in(-1,1):
            for sz in(-1,1):c=o+u*sx*(w/2+.09)+Vector((0,0,sz*(h/2+.09)))+n*.1;okretno('zlato',[(0,0),(.075,.0),(.07,.02),(.045,.03),(.03,.045),(0,.05)],c.x-n.x*.02,c.y-n.y*.02,c.z,14,rx=90,rz=rz)
        natpis(id,*(o+u*.98)[:2],1.3,rz,.4) if id not in('majka','pas') else natpis(id,*(o+u*.98)[:2],1.3,rz,.4);p=o+n*1.75;snop((p.x,p.y,3.95),(x,y,1.8),150,36,'t');cijev('mesing',[o+Vector((0,0,.86))+n*.05,o+Vector((0,0,.98))+n*.22],.008,6)
# klupa u sredini, s nje se gledaju slike; okvir visi odmah iza ulaza, pa onaj tko se slika smeta svima
    kutija('bars',13.85,10.1,.3,2.3,.8,.24,rub=.06);[kutija('orah',13.85+a,10.1+b,.1,.07,.07,.2,rub=.006) for a in(-1,1) for b in(-.28,.28)];sudar(12.68,9.68,15.02,10.52)
    okvir_prazan(10.4,10.4);natpis('okvir',11.85,10.75,rz=160,stalak=True);sudar(11.85,10.75,.13);slikan('slG',10.4,9.95,0,10.4,12.75,['prekrizene','slijeze','na_sebe']);snop((10.4,12.5,3.95),(10.4,10.0,1.35),190,32,'t');snop((13.9,11.9,3.95),(13.9,10.1,.4),60,34,'n')
    povrsina((13.5,10,4.1),(13.5,10,0),80,7,4,'t')
def okvir_prazan(x,y):
    w,h,zc=1.75,1.35,1.28
    for q,(b,l) in enumerate(((.11,.1),(.06,.14),(.045,.07))):
        d_=w/2+b/2+[0,.11,.17][q];e_=h/2+b/2+[0,.11,.17][q]
        for s in(-1,1):kutija('zlato',x+s*d_,y,zc,b,l,2*e_+b,rub=.018);kutija('zlato',x,y,zc+s*e_,2*d_-b,l,b,rub=.018)
    for s in(-1,1):cijev('celik',[(x+s*.7,y,zc+h/2+.2),(x+s*.7,y,4.2)],.004,6);sudar(x+s*.98,y,.12);sudar(x-.95,y-.04,x+.95,y+.04)
def ogledalo():
    """Crna soba. Odmah iza ulaza je crni zid do stropa: zaobiđe se s lijeve strane. Tako se u ogledalu iza posjetitelja ne vidi galerija, nego samo mrak.
    Ogledalo visi u istom zlatnom okviru kao portreti u galeriji, a tanka svjetleća traka uz rub osvjetljava samo onoga tko stoji pred njim."""
    ljuska('O','crno','crno','crno',letvica='crno');traka([(16.4,7),(16.4,6.65),(16.8,6.3),(17.9,6.3),(18.3,5.9),(18.3,3)]);traka([(18.3,4.9),(16.4,4.9)])
    kutija0('crno',15,5.75,0,17.5,5.85,3.6);sudar(15,5.75,17.5,5.85)
    X,W,Z0,H=16.4,1.9,.42,2.2;y=3.1;zc=Z0+H/2;kutija('zeljezo',X,y+.006,zc,W+.04,.012,H+.04,rub=.003)
    for q,(b,l) in enumerate(((.11,.1),(.06,.145),(.045,.075))):
        d_=W/2+b/2+[0,.11,.17][q];e_=H/2+b/2+[0,.11,.17][q]
        for s in(-1,1):kutija('zlato',X+s*d_,y+l/2,zc,b,l,2*e_+b,rub=.016);kutija('zlato',X,y+l/2,zc+s*e_,2*d_-b,l,b,rub=.016)
    for sx in(-1,1):
        for sz in(-1,1):okretno('zlato',[(0,0),(.1,.0),(.093,.027),(.06,.04),(.04,.06),(0,.066)],X+sx*(W/2+.12),y+.125,zc+sz*(H/2+.12),18,rx=-90)
    t=.022
    for x0,z0,w,h in((X-W/2,Z0,W,t),(X-W/2,Z0+H-t,W,t),(X-W/2,Z0,t,H),(X+W/2-t,Z0,t,H)):svijetli('#fff1da',11,(x0+w,y+.032,z0),(-w,0,0),(0,0,h))
    zidna('izlozak1',X,y,3.17,2.3,.41,180,deb=0,nu=6,nv=2)
    for c_,p_ in(('vi','stoji'),('vi2','bokovi'),('vi3','sjedi')):
        figura(16.4,4.95,0,0,p_,cvor=c_,**dict(LJUDI[1],tri=12001)) and samo_slika(SVE[-1])
    for s in(-1,1):snop((X+s*1.0,4.75,3.5),(X+s*.75,3.1,1.5),95,62,'t',tijelo=False)
    for s in(-1,1):snop((X+s*.95,3.55,3.45),(X-s*.05,4.95,1.35),95,30,'t',tijelo=False) # samo na onoga tko stoji pred ogledalom
    for s in(-1,1):snop((X+s*.9,5.68,3.4),(X,4.95,1.15),42,30,'t',tijelo=False)
    snop((16.4,4.35,3.5),(16.4,4.95,.9),60,34,'t',tijelo=False)
