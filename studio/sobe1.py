# Predvorje, Ulica, Tramvaj
from alat import *
M['zlatosjaj']=dict(b='#e0a93f',h=.14,m=1)
def mobitel(K,ruka='hand_r',gleda=None,cvor=None,sv=True,jak=2.2,papir=False):
    """Mobitel u ruci; gleda = točka prema kojoj je okrenut zaslon"""
    c=(K[ruka]+K[ruka+'_vrh'])/2+(K[ruka+'_vrh']-K[ruka])*.35;g=Vector(gleda) if gleda is not None else K['head_vrh']*.5+K['head']*.5;n=(g-c).normalized();u=Vector((0,0,1)).cross(n).normalized();v=n.cross(u);c=c+n*.02
    T=Matrix((u,v,n)).transposed().to_4x4();T.translation=c;me=bpy.data.meshes.new('mob');bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(.075,.155,.009),verts=bm.verts);bm.to_mesh(me);bm.free();me.update();boxuv(me,1);dodaj(me,materijal('plasticna'),'vx','mob',T=T)
    if papir:me.transform(Matrix.Diagonal((2.8,1.92,.3,1)));me.materials.clear();me.materials.append(materijal('papir'));return c
    if sv:svijetli('#cfe3ff',jak,c+n*.0052-u*.034-v*.072,u*.068,v*.144,cvor=cvor,pivot=c)
    return c
def traka(T,sir=.055):
    """Narančasta crta puta po podu"""
    vs=[];fs=[];T=[Vector((*t,0)) for t in T]
    for i,p in enumerate(T):
        a=(p-T[i-1]).normalized() if i else (T[1]-p).normalized();b=(T[i+1]-p).normalized() if i<len(T)-1 else a;n=Vector((-(a+b).y,(a+b).x,0)).normalized();k=1/max(.5,n.dot(Vector((-a.y,a.x,0))));vs+=[p+n*sir/2*k+Vector((0,0,.004)),p-n*sir/2*k+Vector((0,0,.004))]
    q=[];f=[]
    for i in range(len(T)-1):
        A,B,C,E=vs[2*i],vs[2*i+1],vs[2*i+3],vs[2*i+2];n=max(1,int((T[i+1]-T[i]).length/.35))
        for j in range(n):
            s,t=j/n,(j+1)/n;k=len(q);q+=[B.lerp(C,s),B.lerp(C,t),A.lerp(E,t),A.lerp(E,s)];f.append((k,k+1,k+2,k+3))
    mreza('narancasto',q,f)
def znak(k,x,y,z,rz):zidna('z/'+k,x,y,z,1.5,.3,rz,deb=.02,nu=4,nv=1)
def predvorje():
    ljuska('P','teraco','zidtopli',zidovi={'N':'tamnozeleno','W':'cigla'});znak('U',6.6,6.9,2.86,0)
    traka([(2.1,.15),(2.1,2.1),(3.3,2.9),(4.0,3.7),(4.55,4.4),(5.4,4.6),(6.3,5.0),(6.6,5.8),(6.6,7)])
    zidna('svi',.1,3.6,2.45,5.0,1.67,90,deb=0,nu=16,nv=6);natpis('svi',.1,1.35,1.42,90)
    # ulazna vrata
    for x in(1.25,2.1,2.95):kutija('zeljezo',x,.13,1.3,.06,.08,2.6)
    kutija('zeljezo',2.1,.13,2.6,1.76,.08,.07);svijetli('#9fb4cf',.5,(1.28,.115,.05),(1.64,0,0),(0,0,2.5));natpisx=zidna('ulazvr',2.1,.1,2.95,1.6,.34,180,deb=.02,nu=4,nv=1)
    # blagajna
    kutija('orah',4.6,5.75,.52,2.5,.62,1.04,rub=.01);kutija('mramor',4.6,5.72,1.065,2.62,.76,.05,rub=.008);sudar(3.3,5.35,5.95,6.9)
    for x in(3.42,5.78):kutija('mesing',x,5.5,1.5,.03,.03,.84)
    kutija('mesing',4.6,5.5,1.93,2.4,.03,.03)
    model('CashRegister_01',5.25,5.78,1.09,0,.8,tri=3500);kutija('crveno',3.85,5.6,1.2,.2,.18,.24,rub=.02);kutija('papir',3.85,5.49,1.16,.07,.05,.002,rub=0)
    K=figura(4.55,6.35,0,0,'mobitel',spol=0,dob=.62,tez=.62,kosa='bob02',odj=['female_elegantsuit01','shoes03']);K and mobitel(K)
    zidna('cijene',4.6,6.9,2.55,2.3,1.15,0,nu=8,nv=4);kutija('plasticna',3.0,6.86,2.5,.86,.1,.5);svijetli('#ffffff',1,(2.6,6.805,2.28),(.8,0,0),(0,0,.44),cvor='zaslon12')
    natpis('blagajna',3.42,5.32,.78,0,.4)
    zidna('kucni',1.5,6.9,1.75,1.05,1.5,0,nu=4,nv=6);natpis('kucni-red',2.42,6.9,1.42,0,.42)
    # garderoba
    kutija('orah',7.86,4.3,1.75,.05,1.7,.16);sudar(7.5,3.5,7.95,5.05)
    for i,y in enumerate((3.65,4.1,4.55,4.95)):cijev('mesing',[(7.84,y,1.75),(7.74,y,1.73),(7.72,y,1.8)],.012,8)
    o=okretno('platnoplavo',[(.02,1.72),(.09,1.69),(.2,1.55),(.235,1.3),(.215,1.1),(.25,.8),(.29,.5),(.285,.49),(.0,.5)],7.72,4.1,0,28);o.data.transform(Matrix.Diagonal((.52,1,1,1)))
    for s in(-1,1):cijev('platnoplavo',[(7.72,4.1+s*.17,1.55),(7.7,4.1+s*.27,1.3),(7.71,4.1+s*.29,1.0),(7.71,4.1+s*.28,.88)],lambda t:.072-.012*t,12,glat=4)
    okretno('crveno',[(0,.06),(.008,.1),(.02,.2),(.05,.55),(.035,.8),(.012,.9),(.01,1.0),(0,1.0)],7.74,4.95,.72,12);cijev('orah',[(7.74,4.95,1.7),(7.74,4.95,1.8),(7.74,4.9,1.85),(7.74,4.85,1.8)],.013,8,glat=3)
    natpis('garderoba',7.9,3.19,1.42,270,.42)
    model('wall_clock',7.88,1.7,2.72,270,1.5,tri=3000);okretno('crveno',[(0,0),(.11,0),(.105,.03),(.06,.06),(0,.065)],7.88,1.7,3.14,24,ry=-90);okretno('mesing',[(0,0),(.02,0),(.02,.03),(0,.03)],7.81,1.7,3.14,12,ry=-90);natpis('zvono',7.9,2.72,1.42,270,.36)
    # na kraju: netko pridržava vrata (vidi se tek kad se izađe iz kafića)
    n0=len(SVE);K=figura(6.55,2.86,0,0,'vrata',cvor='vratar',spol=1,dob=.55,tez=.55,vis=.5,kosa='short02',odj=['male_casualsuit04','shoes02'])
    kutija('orah',7.53,2.57,1.19,.76,.045,2.36,rz=-5,rub=.006,vrsta='vx',cvor='vratarkrilo',pivot=(7.9,2.54,0));cijev('mesing',[(7.24,2.53,1.05),(7.24,2.47,1.05),(7.34,2.47,1.05)],.011,8,cvor='vratarkrilo',pivot=(7.9,2.54,0))
    for o in SVE[n0:]:[setattr(o,a,False) for a in('visible_shadow','visible_diffuse','visible_glossy')]
    # ljudi
    L=[(3.15,4.35,20,'prekrizene',dict(spol=1,dob=.6,tez=.7,kosa='short02',odj=['male_casualsuit04','shoes02'])),(3.75,3.45,-15,'mobitel',dict(spol=0,dob=.45,kosa='long01',odj=['female_casualsuit01','shoes01'])),
       (5.15,3.75,10,'stoji',dict(spol=1,dob=.8,tez=.62,kosa='short04',odj=['male_elegantsuit01','shoes02'])),(5.55,4.75,40,'bokovi',dict(spol=0,dob=.6,tez=.72,kosa='bob01',odj=['female_casualsuit02','shoes04'])),
       (4.45,2.85,-35,'telefonira',dict(spol=1,dob=.5,kosa='short01',odj=['male_casualsuit03','shoes04'])),(6.0,4.0,-20,'stoji',dict(spol=0,dob=.7,tez=.6,vis=.35,kosa='short03',odj=['female_elegantsuit01','shoes03'])),
       (6.85,4.55,25,'pokazuje',dict(spol=1,dob=.65,tez=.8,kosa=None,odj=['male_casualsuit02','shoes02'])),(6.0,5.65,-70,'mobitel',dict(spol=1,dob=.42,kosa='afro01',rasa=(0,.3,.7),odj=['male_casualsuit05','shoes04'])),
       (7.15,5.75,60,'prekrizene',dict(spol=0,dob=.55,kosa='ponytail01',odj=['female_sportsuit01','shoes01']))]
    for i,(x,y,r,p,k) in enumerate(L):
        K=figura(x,y,r+180,0,p,cvor=f'l{i}',**k);sudar(x,y,.21,cvor=f'l{i}')
    natpis('red',2.55,2.55,rz=0,stalak=True);sudar(2.55,2.55,.13)
    model('potted_plant_02',.55,6.3,0,40,1.5,tri=9000,bez=['dirt']);sudar(.55,6.3,.35);model('potted_plant_02',7.4,.5,0,10,1.3,tri=7000,bez=['dirt']);sudar(7.4,.5,.3)
    for x in(2.2,5.6):svijetli('#fff4e6',3.2,(x-.06,1.2,4.37),(0,4.6,0),(.12,0,0));povrsina((x,3.5,4.33),(x,3.5,0),95,.2,4.6,'n')
    for y in(2.3,4.9):snop((2.3,y,4.15),(.1,y-.1*(3.6-y),2.45),150,62,'t')
    snop((4.6,3.4,4.2),(4.6,6.4,1.6),170,46,'t');snop((2.2,4.6,4.2),(1.5,6.9,1.6),90,34,'n');snop((6.2,2.8,4.2),(7.7,4.3,1.3),90,36,'t');snop((3.0,1.6,4.2),(4.6,3.9,.9),120,44,'n');snop((7.3,2.3,4.2),(6.1,4.6,1),110,40,'n')
def prozor(x,y,z,w,h,st,sv=None,gl='W'):
    """Prozor na zidu x; st=+1 gleda prema +x"""
    G=x+st*.03;(svijetli('#ffca7d',sv,(G,y-st*w/2,z-h/2),(0,st*w,0),(0,0,h)) if sv else kutija('tamnostaklo',x+st*.015,y,z,.03,w,h,rub=0))
    for s in(-1,1):kutija('vapno',x+st*.05,y+s*(w/2+.06),z,.1,.13,h+.14)
    kutija('vapno',x+st*.06,y,z+h/2+.09,.14,w+.36,.16,rub=.015);kutija('vapno',x+st*.09,y,z-h/2-.06,.2,w+.42,.09,rub=.012)
    kutija('bijelo',x+st*.045,y,z,.04,.05,h);kutija('bijelo',x+st*.045,y,z+h*.18,.04,w,.05)
def drek(x,y,z=0,s=1,rz=0,mat='bronca',cvor=None):
    bm=bmesh.new();N=150;T=[]
    for i in range(N+1):
        t=i/N;a=t*2*PI*2.7;r=.062*(1-t)**.72;T.append(Vector((r*math.cos(a),r*math.sin(a),.02+.088*t**1.05)))
    o=cijev(mat,T,lambda t:max(.003,.0235*(1-t**3.2)**.5*(1+.07*math.sin(t*70))*(1-max(0,1-t/.034)**2)**.5),12,cvor=cvor,pivot=(x,y,z));o.matrix_world=TR(x,y,z,rz,0,0,s);return o
def foto(x,y):
    """Oznaka na podu: odavde se slika"""
    ploha(None,(x-.3,y-.3,.007),(.6,0,0),(0,.6,0),'vx',1,1,slika='foto')
def romobil(x,y,rz,pad=0):
    T=TR(x,y,0,rz,pad,0);n0=len(SVE)
    for px in(-.44,.44):
        o=okretno('guma',[(.07,-.022),(.1,-.022),(.108,-.012),(.108,.012),(.1,.022),(.07,.022)],px,0,.108,28,rx=90);okretno('celik',[(0,-.018),(.07,-.018),(.07,.018),(0,.018)],px,0,.108,20,rx=90)
    kutija('zeljezo',0,0,.13,.62,.15,.035,rub=.012,vrsta='vx');kutija('guma',0,0,.151,.5,.13,.006,rub=.002,vrsta='vx');cijev('zeljezo',[(-.3,0,.13),(-.4,0,.2),(-.5,0,.235),(-.56,0,.2)],.018,8,glat=4)
    cijev('zeleno' if 'zeleno' in M else 'zuto',[(.44,0,.14),(.40,0,.45),(.32,0,1.1)],.022,10);cijev('guma',[(.32,-.24,1.1),(.32,.24,1.1)],.016,10);kutija('plasticna',.33,0,1.12,.05,.09,.045,vrsta='vx');cijev('zeljezo',[(.32,0,.2),(.27,0,.15)],.03,8)
    for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
def ulica():
    ljuska('U','kocka','modro','modro',zidovi={'W':'fasada','N':'fasada2','S':'beton','E':'modro'},letvica='beton');znak('T',8.9,20.45,2.56,270)
    x0,y0,x1,y1=.1,7.1,8.9,21.9
    ploha('plocnik',(x0,y0,.004),(2.1,0,0),(0,y1-y0,0),ime='plocnik');
    for i in range(15):kutija('mramor',2.26,y0+.5+i*.99,.006,.12,.97,.02,rub=.004)
    traka([(6.6,7),(6.6,7.75),(8.55,8.0),(8.55,10.4),(6.9,12),(4.2,13),(4.0,15.6),(4.0,17.4),(6.0,18.4),(7.6,19.4),(8.2,20.45),(9,20.45)])
    # pročelja
    kutija0('beton',x0,y0,0,x0+.06,y1,.55,rub=.01);kutija0('vapno',x0,y0,2.95,x0+.1,y1,3.12,rub=.02);kutija0('vapno',x0,y0,5.55,x0+.32,y1,5.7,rub=.03);kutija0('vapno',x0,y0,5.7,x0+.2,y1,6.2)
    for i in range(38):kutija('vapno',x0+.2,y0+.25+i*.39,5.47,.16,.13,.13)
    for y,z,w,h,s in[(8.3,1.75,1.0,1.5,0),(10.3,1.75,1.0,1.5,2.2),(12.3,1.75,1.0,1.5,0),(18.2,1.75,1.0,1.5,1.2),(20.3,1.75,1.0,1.5,0),(8.3,4.3,.95,1.4,2.6),(10.3,4.3,.95,1.4,0),(12.3,4.3,.95,1.4,1.6),(18.2,4.3,.95,1.4,0),(20.3,4.3,.95,1.4,2.4)]:prozor(x0,y,z,w,h,1,s)
    # haustor
    kutija('orah',.16,15.3,1.25,.1,1.5,2.5,rub=.01)
    for s in(-.36,.36):
        for z in(.6,1.55):kutija('orah',.22,15.3+s,z,.05,.5,.75,rub=.02)
    for s in(-1,1):kutija('vapno',.19,15.3+s*.9,1.35,.2,.28,2.7,rub=.02)
    kutija('vapno',.22,15.3,2.72,.26,2.2,.2,rub=.02);kutija('mesing',.27,15.24,1.2,.03,.03,.16);kutija('celik',.2,14.05,1.45,.03,.16,.3)
    # balkon
    kutija0('vapno',x0,13.9,3.12,1.25,16.7,3.27,rub=.02)
    for y in(14.3,16.3):kutija('vapno',.5,y,2.98,.75,.16,.28,rub=.04)
    for i in range(23):cijev('zeljezo',[(1.17,14.0+i*.118,3.27),(1.17,14.0+i*.118,4.2)],.009,6)
    for y in(13.97,16.63):
        for i in range(9):cijev('zeljezo',[(.16+i*.118,y,3.27),(.16+i*.118,y,4.2)],.009,6)
        cijev('zeljezo',[(.1,y,4.21),(1.17,y,4.21)],.016,8)
    cijev('zeljezo',[(1.17,13.97,4.21),(1.17,16.63,4.21)],.02,8);svijetli('#ffd08a',2.0,(.13,14.85,3.3),(0,.95,0),(0,0,2.1))
    for s in(14.78,15.88):kutija('vapno',.17,s,4.4,.14,.13,2.2)
    kutija('vapno',.18,15.33,5.45,.16,1.3,.14);K=figura(.78,15.55,90,3.27,'vice',spol=0,dob=.72,tez=.78,kosa='bob02',odj=['female_casualsuit02','shoes04'])
    for y in(14.35,16.25):kutija('crveno',1.02,y,3.4,.2,.5,.2,vrsta='vx');model('potted_plant_04',1.02,y,3.42,y*40,2.2,samo=['plant'],tri=2500)
    natpis('ivana',2.3,16.6,rz=60,stalak=True);sudar(2.3,16.6,.13)
    # auto
    model('covered_car',6.1,8.95,0,90,1.0,tri=9000);sudar(3.95,8.12,8.28,9.8);natpis('auto',8.9,7.6,1.42,270,.42)
    for i,(x,y) in enumerate([(4.05,8.4),(4.05,9.5),(8.18,8.4),(8.18,9.5)]):svjetlotijelo('#ff8a1e',6,[(0,-.05),(.05,0),(0,.05)],x,y,.68,10,cvor='zmigavac')
    zidna('poruka',5.05,9.33,1.16,.3,.21,180,deb=.002,nu=2,nv=2,okvir='papir')
    natpis('poruka',4.2,10.25,rz=180,stalak=True);sudar(4.2,10.25,.13)
    romobil(5.6,12.35,35);sudar(5.6,12.35,.4);natpis('romobil',6.6,13.0,rz=-10,stalak=True);sudar(6.6,13.0,.13)
    # bez vlasnika
    kutija('mramor',1.72,13.35,.1,2.5,2.0,.2,rub=.012);kutija('mramor',1.72,13.35,.3,2.1,1.7,.2,rub=.012);sudar(.45,12.35,2.98,14.35);drek(1.72,13.35,.34,9.6,20,'zlatosjaj');snop((4.6,11.6,5.9),(1.7,13.3,1.1),420,24,'t');tocka((3.1,12.2,.7),30,.08,'t');foto(4.15,12.0)
    drek(4.75,13.9,0,1.1,30,'orah',cvor='drek');natpis('drek',3.35,13.9,rz=70,stalak=True);sudar(3.35,13.9,.13)
    cijev('zeljezo',[(.75,12.12,0),(.75,12.12,1.3)],.02,8);kutija('platnozeleno',.75,12.12,1.25,.2,.16,.34,vrsta='vx');kutija('papir',.75,12.02,1.1,.1,.05,.06,vrsta='vx')
    # glomazni
    model('sofa_03',1.2,19.5,0,86,1,tri=8000);model('television_02',1.15,20.0,.55,70,1.35);sudar(.1,18.0,1.95,21.0)
    for x,y,r,s in[(2.0,18.1,20,1.25),(.7,17.75,100,1.1),(1.75,21.3,50,1.3)]:model('trashbag',x,y,0,r,s);sudar(x,y,.3)
    model('cardboard_box_01',.6,21.45,0,15,1.3,tri=3000);natpis('glomazni',2.55,19.0,rz=90,stalak=True);sudar(2.55,19.0,.13)
    # nebo od žvaka
    g=random.Random(4);Z=[(4.75,19.35,.055),(5.1,19.0,.05),(5.42,18.85,.05),(5.75,18.62,.052),(5.85,18.15,.055),(6.42,18.05,.055),(6.5,18.6,.06)]
    Z+=[(5.7+(g.gauss(0,1))*.95,18.3+g.gauss(0,1)*.95,g.uniform(.011,.026)) for _ in range(400)];bu={m:([],[]) for m in('zvaka1','zvaka2','zvaka3','zvaka4')}
    for i,(x,y,r) in enumerate(Z):
        if not(2.5<x<8.6 and 16<y<21.5):continue
        vs,fs=bu['zvaka1' if i<7 else 'zvaka%d'%(1+i%4)];k=len(vs);n=9;ph=g.random()*6
        for q,h in((1,.002),(.72,.0075)):vs+=[(x+r*q*(1+.16*math.sin(3*a+ph))*math.cos(a),y+r*q*(1+.16*math.cos(2*a+ph))*math.sin(a),h+.002) for a in(2*PI*j/n for j in range(n))]
        vs.append((x,y,.012));fs+=[(k+j,k+(j+1)%n,k+n+(j+1)%n,k+n+j) for j in range(n)]+[(k+n+j,k+n+(j+1)%n,k+2*n) for j in range(n)]
    for m,(vs,fs) in bu.items():mreza(m,vs,fs,True)
    natpis('nebo',6.9,17.1,rz=-30,stalak=True);sudar(6.9,17.1,.13)
    # opušak
    kutija('mramor',7.95,15.9,.12,1.25,1.25,.24,rub=.01);sudar(7.3,15.25,8.6,16.55)
    def op(mat,z0,z1,r0,r1,nz,am,cv=0):
        bm=bmesh.new();R=[];n=40;q=random.Random(3);ph=[q.random()*6 for _ in range(8)]
        for i in range(nz+1):
            t=i/nz;z=z0+(z1-z0)*t;c=Vector((.16*max(0,(z-.9))**1.6,.05*math.sin(z*2.2),0));ring=[]
            for j in range(n):
                a=2*PI*j/n;r=(r0+(r1-r0)*t)*(1+am*(math.sin(a*3+ph[0]+z*7)+.7*math.sin(a*5+ph[1]-z*11)+.5*math.sin(z*26+ph[2]+a*2)));ring.append(bm.verts.new((7.9+c.x+r*math.cos(a),15.9+c.y+r*math.sin(a),.24+z+(am*.5*math.sin(a*2+1)))))
            R.append(ring)
        for a,b in zip(R,R[1:]):
            for j in range(n):bm.faces.new((a[j],a[(j+1)%n],b[(j+1)%n],b[j]))
        bm.faces.new(R[-1]);bmesh.ops.triangulate(bm,faces=[bm.faces[-1]]) if False else None
        for f in bm.faces:f.smooth=len(f.verts)==4
        me=bpy.data.meshes.new('op');bm.to_mesh(me);bm.free();boxuv(me,1);dodaj(me,materijal(mat),'vx','op')
    op('filtar',0,.72,.36,.36,10,.006);op('papir',.72,1.46,.363,.34,22,.028);op('pepeo',1.46,1.66,.335,.24,8,.06);natpis('opusak',7.2,14.85,rz=10,stalak=True);sudar(7.2,14.85,.13)
    # semafor
    cijev('zeljezo',[(8.6,18.2,0),(8.6,18.2,2.9)],.045,14);kutija('plasticna',8.52,18.2,2.45,.2,.3,.84,rub=.02);sudar(8.6,18.2,.16)
    for i,(c,n) in enumerate((('#ff2a1a','sem_c'),('#ffb000','sem_zu'),('#28e070','sem_z'))):z=2.71-i*.26;cijev('plasticna',[(8.42,18.2,z),(8.3,18.2,z)],.105,16,zatvori=False);svjetlotijelo(c,5,[(0,0),(.088,0)],8.415,18.2,z,18,cvor=n,ry=-90)
    kutija('zuto',8.5,18.2,1.1,.14,.13,.2,rub=.015);okretno('celik',[(0,0),(.03,0),(.03,.012),(0,.014)],8.428,18.2,1.11,16,ry=-90);natpis('zeleno',8.9,17.5,1.42,270,.42)
    model('street_lamp_01',3.2,16.95,0,20,1,tri=7000);sudar(3.2,16.95,.2);tocka((3.2,16.95,3.45),260,.12,'t');model('street_lamp_01',8.45,11.6,0,60,1,tri=7000);sudar(8.45,11.6,.2);tocka((8.45,11.6,3.45),230,.12,'t')
    svjetlotijelo('#ffc98a',7,[(0,3.28),(.06,3.34),(.07,3.5),(0,3.6)],3.2,16.95,0,10);svjetlotijelo('#ffc98a',7,[(0,3.28),(.06,3.34),(.07,3.5),(0,3.6)],8.45,11.6,0,10)
    model('metal_trash_can',8.3,13.2,0,0,1,samo=['~'] if False else None,bez=['_rust','lid'],tri=3000,sredi=True);sudar(8.3,13.2,.33)
    K=figura(6.95,16.35,-60,0,'mobitel',spol=1,dob=.55,tez=.6,kosa='short01',odj=['male_casualsuit06','shoes02'],cvor=None);sudar(6.95,16.35,.2);K and mobitel(K)
    povrsina((4.5,14.5,6.1),(4.5,14.5,0),620,8,13,(.5,.62,1.0))
    snop((6.6,11.4,6.0),(5.9,9.0,.8),260,44,'h');snop((3.9,12.2,5.9),(2.0,13.4,.2),300,28,'t');snop((5.6,14.6,6.0),(7.9,15.9,1),260,26,'n');snop((3.6,15.3,2.4),(.8,15.4,4.2),80,44,'t');snop((3.8,20.6,5.9),(1.2,19.5,.5),240,32,'t');snop((5.2,16.4,6.0),(5.7,18.4,0),260,30,'n');snop((5.4,10.6,6),(5.6,12.4,.4),150,24,'n');snop((6.6,20.6,5.8),(8.5,18.2,2),120,26,'n')
