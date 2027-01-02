# Tramvaj, Koncertna dvorana, Zgrada, Blagovaonica, Ured
from sobe1 import *
RUK=(17.55,20.0)  # stup oko kojeg se vrti putnik s ruksakom
MZ=dict(spol=1,dob=.55,kosa='short01',odj=['male_casualsuit04','shoes02']);ZN=dict(spol=0,dob=.5,kosa='long01',odj=['female_casualsuit01','shoes01'])
def osoba(i,**k):
    """Raznoliki likovi po broju"""
    m=i%2;d=dict(spol=m,dob=[.45,.62,.78,.5,.7,.55][i%6],tez=[.5,.68,.58,.8,.46][i%5],vis=[.5,.6,.42,.55][i%4],
      kosa=(['short01','short02','short04',None,'short03'] if m else ['long01','bob01','ponytail01','bob02','braid01'])[i%5],odj=[(['male_casualsuit04','male_elegantsuit01','male_casualsuit02','male_casualsuit06','male_casualsuit03'] if m else ['female_casualsuit01','female_elegantsuit01','female_casualsuit02','female_sportsuit01'])[i%(5 if m else 4)],['shoes02','shoes04','shoes01','shoes03'][(i*3)%4]]);d.update(k);return d
def podebljaj(o,k=.08):
    """Zaobli lik: trbuh, bokovi, bedra i ramena dobiju najviše, glava, šake i stopala gotovo ništa"""
    me=o.data;K=o['kosti'];P=lambda n:Vector(K[n]);z0=P('pelvis');gl=P('head');N=[v.normal.copy() for v in me.vertices]
    seg=[(P('pelvis'),P('spine_03'),1.25,.30),(P('thigh_l'),P('calf_l'),.75,.2),(P('thigh_r'),P('calf_r'),.75,.2),(P('upperarm_l'),P('lowerarm_l'),.5,.14),(P('upperarm_r'),P('lowerarm_r'),.5,.14),(P('calf_l'),P('foot_l'),.35,.12),(P('calf_r'),P('foot_r'),.35,.12),(P('neck_01'),P('head'),.3,.12)]
    for v,n in zip(me.vertices,N):
        w=0
        for a,b,j,r in seg:
            d=b-a;t=max(0,min(1,(v.co-a).dot(d)/d.length_squared));q=(v.co-(a+d*t)).length;w=max(w,j*math.exp(-(q/r)**4))
        e=n.copy();e.z*=.5;v.co+=e*k*w
        if v.co.z>z0.z and n.y<0 and v.co.z<P('spine_03').z:v.co.y-=.06*math.sin(PI*min(1,max(0,(v.co.z-z0.z)/(P('spine_03').z-z0.z))))*max(0,-n.y)
    me.update()
def nokti_(x=15.7,y=19.52):
    """Putnik u tramvaju reže nokte na nogama: bos, gležanj na koljenu; cipele i čarape uz sjedalo, odrezani nokti po podu"""
    o=osoba(1,dob=.5,tez=.66,odj=['male_casualsuit03']);K=figura(x,y,180,0,'s_nokti',prst=42,**o)
    if not K:return
    c=(K['hand_r_vrh']+K['hand_r'])/2;n=(K['foot_r_vrh']-K['foot_r']).normalized() if 'foot_r_vrh' in K else Vector((-.5,.5,.6)).normalized();c=c*.35+(K['hand_r_vrh'])*.65
    d=Vector((-.75,.35,.35)).normalized();u=Vector((0,0,1))
    for s in(-1,1):cijev('celik',[c-d*.03,c+u*.007*s,c+d*.035+u*.006*s,c+d*.045],.0042,8,glat=3)
    # cipele: odrezane s istog takvog lika
    n0=len(SVE);P=figura(0,0,0,0,'stoji',**osoba(0,odj=['female_elegantsuit01','shoes04']))
    if P:
        o=SVE.pop();me=o.data;bm=bmesh.new();bm.from_mesh(me);g=bm.verts[:]+bm.edges[:]+bm.faces[:];r=bmesh.ops.bisect_plane(bm,geom=g,plane_co=(0,0,.085),plane_no=(0,0,1),clear_outer=True);bm.to_mesh(me);bm.free();me.update()
        m2=me.copy();kos=[]
        for strana,dx,dy,rz in((-1,-.34,.30,196),(1,-.17,.42,150)):
            bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.x*strana<0],context='VERTS');sx=sum(v.co.x for v in bm.verts)/len(bm.verts);sy=sum(v.co.y for v in bm.verts)/len(bm.verts);z0=min(v.co.z for v in bm.verts)
            for v in bm.verts:v.co.x-=sx;v.co.y-=sy;v.co.z-=z0
            q=bpy.data.meshes.new('cipela');bm.to_mesh(q);bm.free();q.materials.clear();q.materials.append(materijal('bronca' if False else 'orah'))
            for f in q.polygons:f.use_smooth=True
            dodaj(q,materijal('orah'),'vx','cipela',T=TR(x+dx,y+dy,0,rz));tkz=TR(x+dx,y+dy,0,rz)
            cijev('trambijelo',[tkz@Vector(p) for p in((0,.05,.07),(.01,.03,.105),(.045,-.02,.1),(.06,-.05,.06),(.065,-.06,.015))],lambda t:.026-.008*t,8,glat=4)
    R=random.Random(7)
    for i in range(11):
        a,b=(x+R.uniform(-.3,.42),y+R.uniform(.45,1.05));w=R.uniform(0,6.28);r=.0085 if i else .013
        cijev('porculan',[(a+math.cos(w+t)*r,b+math.sin(w+t)*r*.8,.006) for t in(-1.1,-.55,0,.55,1.1)],lambda t,r=r:.0008+r*.28*math.sin(math.pi*min(1,max(0,t))),5)
def tramvaj():
    ljuska('T','guma','trambijelo','trambijelo',letvica='tramsivo');znak('K',19.9,20.45,2.5,270)
    traka([(9,20.45),(20,20.45)]);x0,x1=9.1,19.9
    for y,st in((21.9,-1),(19.1,1)):
        rz=0 if st<0 else 180
        kutija0('tram',x0,min(y,y+st*.05),.1,x1,max(y,y+st*.05),.82,rub=.004);kutija0('tramsivo',x0,min(y,y+st*.07),.82,x1,max(y,y+st*.07),.86,rub=.008)
        for i in range(6):
            a=x0+.25+i*1.78;cijevx=svijetli('#33445c',.55,*(((a,y+st*.012,1.0),(1.5,0,0),(0,0,1.05)) if st<0 else ((a+1.5,y+st*.012,1.0),(-1.5,0,0),(0,0,1.05))),cvor='prozor')
            for q in(a-.03,a+1.53):kutija('plasticna',q,y+st*.02,1.52,.06,.04,1.16,rub=.01)
            for z in(.97,2.08):kutija('plasticna',a+.75,y+st*.02,z,1.6,.04,.06,rub=.01)
    for y in(21.15,19.85):
        cijev('zuto',[(x0+.1,y,2.27),(x1-.1,y,2.27)],.017,10)
        for x in((10.0,12.2,14.4,17.36,19.1) if y>20 else (10.0,12.2,14.4,RUK[0])):cijev('zuto',[(x,y if x!=RUK[0] else RUK[1],0),(x,y if x!=RUK[0] else RUK[1],2.88)],.017,10);x==RUK[0] or sudar(x,y,.05)
        for i in range(14):x=x0+.6+i*.75;cijev('plasticna',[(x,y,2.25),(x,y,2.1),(x+.05,y,2.01),(x,y,1.95),(x-.05,y,2.01),(x,y,2.1)],.008,6)
    # svjetla, zasloni
    for i in range(5):svijetli('#eef3ff',2.6,(x0+.5+i*2.1,20.58,2.885),(0,-.26,0) if False else (1.5,0,0),(0,-.26,0));povrsina((x0+1.25+i*2.1,20.45,2.84),(x0+1.25+i*2.1,20.45,0),42,1.5,.24,'h')
    zidna('tram',19.86,20.45,2.72,1.9,.26,270,deb=.05,nu=6,nv=1)
    def sjedalo(x,y,rz):
        T=TR(x,y,0,rz);n0=len(SVE);kutija('tram',0,0,.46,.44,.44,.07,rub=.025);kutija('tram',0,.21,.78,.44,.06,.62,rub=.025,rx=-8);kutija('tramsivo',0,.05,.22,.1,.3,.42,rub=.01);cijev('zuto',[(-.18,.25,1.02),(-.18,.27,1.14),(.18,.27,1.14),(.18,.25,1.02)],.014,8)
        for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
    for x in(16.4,16.9):sjedalo(x,21.55,0)
    # široko sjedalo: između gospođe i balavca ostaje dvadesetak centimetara
    kutija('tram',13.3,21.55,.46,1.62,.46,.07,rub=.025);kutija('tram',13.3,21.76,.78,1.62,.06,.62,rub=.025,rx=-8);[kutija('tramsivo',a,21.6,.22,.1,.3,.42,rub=.01) for a in(12.75,13.85)];cijev('zuto',[(12.55,21.8,1.02),(12.55,21.82,1.14),(14.05,21.82,1.14),(14.05,21.8,1.02)],.014,8)
    sudar(12.46,21.1,14.14,21.9);sudar(16.16,21.2,17.14,21.9)
    for x in(11.0,15.7,16.66,18.44):sjedalo(x,19.45,180)
    sudar(10.76,19.1,11.24,19.72);sudar(15.46,19.1,16.9,19.72);sudar(18.2,19.1,18.68,19.72)
    # čuvari vrata: poprečna šipka od stupa do stupa, a na njoj tri čovjeka napola vise, licem prema ulici
    XB,ZB=10.0,2.02;cijev('zuto',[(XB,19.85,ZB),(XB,21.15,ZB)],.017,10)
    def visi(j,y,r,p,ruka,**o):
        K=figura(0,0,r,0,p,**o)
        if not K:return
        SVE.pop();g=(K[ruka]+K[ruka+'_vrh'])/2;s=ZB/g.z;print('visi',j,'šaka',round(g.z,2),'mjera',round(s,3));K=figura(XB-g.x*s+.012,y-g.y*s,r,0,p,cvor=f't{j}',s=s,**o);q=K['pelvis'];sudar(round(q.x,2),round(q.y,2),.2,cvor=f't{j}');return K
    visi(0,20.93,-86,'visi','hand_r',**osoba(5,prst=[22,82],odj=['male_casualsuit02','shoes01']));K=visi(1,20.1,-98,'visi_mob','hand_l',**osoba(0,prst=[82,25],odj=['female_elegantsuit01','shoes02']));K and mobitel(K,cvor='t1s',s=1.35)
    visi(2,20.52,-84,'visi','hand_l',zrc=True,**osoba(3,prst=[82,22],odj=['male_casualsuit03','shoes04']))
    # izlazna klizna vrata prema dvorani
    import sobe1 as _s1;_s1.krila(19.83,19.7,21.2,'izj','izs',-1)
    for a in(2.3,-.004):kutija0('tramsivo' if a>0 else 'zeljezo',19.79,19.1,a,19.9,21.9,a+(.07 if a>0 else .012),rub=.004)
    # gospođa na dva mjesta i balavac koji se raskrečio
    K=figura(12.92,21.46,0,0,'s_siroko',spol=0,dob=.7,tez=1.0,vis=.45,kosa='bob02',odj=['female_casualsuit02','shoes04']);K and podebljaj(SVE[-1],.1);figura(13.74,21.5,0,0,'s_raskrec',spol=1,dob=.34,tez=.42,vis=.5,kosa='short03',odj=['male_casualsuit03','shoes01'])
    o=kutija('bordo',12.92,21.0,.76,.3,.15,.19,rub=.045,vrsta='vx');cijev('bordo',[(12.83,21.0,.85),(12.84,20.99,.94),(13.0,20.99,.94),(13.01,21.0,.85)],.009,8,glat=4)
    # dvije balavice s mobitelom, gospođa sa štapom stoji tik do njih
    K=figura(16.4,21.5,0,0,'s_kaze_l',spol=0,dob=.34,tez=.45,vis=.48,kosa='long01',odj=['female_casualsuit01','shoes01']);K2=figura(16.9,21.5,0,0,'s_kaze_d',spol=0,dob=.33,tez=.42,vis=.42,kosa='ponytail01',odj=['female_sportsuit01','shoes01']);K and mobitel(K,ruka='hand_l',gleda=(K['head']+(K2 or K)['head'])/2+Vector((0,0,.08)),cvor='shorts3',s=1.35)
    K=figura(15.78,21.12,98,0,'stap',spol=0,dob=.98,tez=.52,vis=.28,kosa='bob02',odj=['female_elegantsuit01','shoes03']);sudar(15.78,21.12,.22)
    if K:
        h=(K['hand_r']+K['hand_r_vrh'])/2;q=Vector((h.x+.05,h.y-.02,0));cijev('orah',[q,h+Vector((.01,0,.02))],.011,10);cijev('orah',[h+Vector((.01,0,.02)),h+Vector((.02,0,.06)),h+Vector((-.03,0,.075)),h+Vector((-.085,0,.06))],.012,10,glat=4);okretno('guma',[(0,0),(.017,0),(.014,.035),(0,.035)],q.x,q.y,0,12)
    nokti_();figura(16.66,19.52,180,0,'s_prekrizi',cvor='ruk0',**osoba(8,dob=.55));figura(18.44,19.52,180,0,'sjedi',cvor='ruk1',**osoba(9,dob=.75,tez=.75));K=figura(11.0,19.52,180,0,'s_mobitel',**osoba(2,dob=.45));K and mobitel(K,cvor='shorts2',s=1.35)
    K=figura(18.05,21.45,-20,0,'telefonira',spol=0,dob=.66,tez=.8,kosa='bob01',odj=['female_casualsuit02','shoes04'],cvor='halo');sudar(18.05,21.45,.22);K and mobitel(K,gleda=K['head']+Vector((0,0,.1)),sv=False)
    n0=len(SVE);o=osoba(3,dob=.42,tez=.5,odj=['male_casualsuit03','shoes04']);K=figura(0,0,0,.03,'stup',cvor='ruksak',**o)
    if K:
        h=(K['hand_r']+K['hand_r_vrh'])/2;P=Vector((RUK[0]-h.x,RUK[1]-h.y+.02,0));mobitel(K,ruka='hand_l',s=1.15)
        b=(K['spine_03']+K['spine_02'])/2;kutija('platnocrveno',b.x,b.y+.24,b.z+.01,.34,.22,.48,rub=.06,vrsta='vx');kutija('platnocrveno',b.x,b.y+.37,b.z-.08,.26,.08,.23,rub=.03,vrsta='vx')
        for s_ in(-1,1):cijev('platnocrveno',[(b.x+s_*.1,b.y+.15,b.z+.21),(b.x+s_*.115,b.y+.03,b.z+.265),(b.x+s_*.13,b.y-.085,b.z+.17),(b.x+s_*.15,b.y-.06,b.z-.02),(b.x+s_*.14,b.y+.14,b.z-.14)],.017,8,glat=4)
        for q in SVE[n0:]:q.matrix_world=Matrix.Translation(P)@q.matrix_world;q['cvor']='ruksak';q['pivot']=[RUK[0],RUK[1],0]
        print('ruksak: od stupa do ruba',round(b.y+P.y+.41-RUK[1],2),'visina',round(b.z,2),'ruka',round(h.z,2))
    okretno('zeljezo',[(0,.026),(.6,.026),(.63,0)],RUK[0],RUK[1],0,48,cvor='ruksak',pivot=(RUK[0],RUK[1],0));sudar(RUK[0],RUK[1],.42)
    figura(14.9,20.05,150,0,'rukohvat',cvor='t5',**osoba(5));sudar(14.9,20.05,.2,cvor='t5')
    for a in((11.3,21.9,0,'ulaz'),(14.5,21.9,0,'torba'),(15.25,21.9,0,'stap'),(14.6,19.1,180,'nokti'),(19.0,21.9,0,'halo'),(18.1,19.1,180,'ruksak')):natpis(a[3],a[0],a[1]-(.03 if a[2]==0 else -.03),1.5,a[2],.4)
def stolica(x,y,rz,boja='bars'):
    T=TR(x,y,0,rz);n0=len(SVE);kutija(boja,0,0,.43,.48,.46,.12,rub=.035);kutija(boja,0,.25,.78,.5,.09,.66,rub=.04,rx=-10)
    for s in(-.27,.27):kutija('orah',s,.02,.63,.055,.44,.045,rub=.015);kutija('zeljezo',s,.06,.3,.04,.3,.6,rub=.008)
    for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
def violoncelo(T):
    h=lambda z:(.16+.02*math.cos(z*9))*(1-.32*math.exp(-((z-.36)/.09)**2)) if .02<z<.72 else 0
    n=36;pr=[]
    for i in range(n+1):
        z=.74*i/n;w=.2*math.sqrt(max(0,1-((z-.18)/.19)**2)) if z<.3 else (.155*math.sqrt(max(0,1-((z-.58)/.16)**2)) if z>.46 else .115);pr.append((max(w,.02),z))
    pts=[(w,z) for w,z in pr]+[(-w,z) for w,z in pr[::-1]];izvuci('orahsjaj',pts,.11,T,rub=.012);n0=len(SVE)
    kutija('zeljezo',0,-.075,.72,.032,.02,.62,rub=.005,vrsta='vx');cijev('orah',[(0,-.02,.72),(0,-.03,1.12),(0,.0,1.2)],.016,8);cijev('mesing',[(0,0,0),(0,0,-.28)],.005,6);kutija('hrast',0,-.085,.3,.08,.01,.08,rub=.003,vrsta='vx')
    for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
M['orahsjaj']=dict(b='#7a3517',h=.18)
SJEDALA=[]
def grickalice_(x,y):
    """Ispod i oko slobodnog sjedala u zadnjem redu: zgužvana vrećica, čips, štapići, kikiriki i prolivena čaša"""
    R=random.Random(23);P=lambda a,b:(x+R.gauss(0,a),y+.12+R.gauss(0,b))
    def cips_(a,b,z=.004,s=1):
        n=10;w=R.uniform(0,6.28);r=R.uniform(.019,.03)*s;v=[(a,b,z+.004)];k=R.uniform(.5,.9);naz=R.random()<.45;q_=R.uniform(0,6.28)
        for i in range(n):
            t=w+2*math.pi*i/n;rr=r*(1+R.uniform(-.1,.1))*(.45 if naz and math.cos(t-q_)>.35 else 1);c,d=math.cos(t)*rr,math.sin(t)*rr*.8;v.append((a+c,b+d,z+.002+k*abs(c*math.cos(w)+d*math.sin(w))**2/r*.55))
        f=[(0,1+i,1+(i+1)%n) for i in range(n)];me=bpy.data.meshes.new('cips');me.from_pydata(v,[],f+[t[::-1] for t in f]);me.update();boxuv(me,1);dodaj(me,materijal('cips'),'vx','cips')
    for i in range(46):cips_(*P(.27,.3),s=R.choice((.45,.7,1,1.1)))
    for i in range(7):cips_(x+R.uniform(-.16,.16),y+R.uniform(-.16,.1),.452)
    for i in range(16):
        a,b=P(.3,.33);w=R.uniform(0,6.28);l=R.uniform(.02,.055);cijev('orah',[(a,b,.005),(a+math.cos(w)*l,b+math.sin(w)*l,.005)],.0036,6)
    for i in range(20):a,b=P(.24,.3);kutija('kikiriki',a,b,.006,.013,.009,.011,R.uniform(0,180),rub=.004,vrsta='vx')
    # otvorena vrećica leži na boku, čips iz nje curi
    n0=len(SVE);o=kutija('crveno',0,0,.035,.19,.27,.07,rub=.03,vrsta='vx');bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=3,use_grid_fill=True)
    for v in bm.verts:
        u=abs(v.co.y)/.135;v.co.z*=1-.72*u**3;v.co+=Vector((R.gauss(0,.005),R.gauss(0,.005),R.gauss(0,.006)*(1-u*.5)))
    bm.to_mesh(o.data);bm.free();kutija('zuto',0,-.01,.072,.13,.1,.004,rub=.001,vrsta='vx')
    for o in SVE[n0:]:o.matrix_world=TR(x-.2,y+.42,0,38)@o.matrix_world
    # papirnata čaša na boku i lokva
    n0=len(SVE);okretno('papir',[(.026,0),(.036,.1),(.0375,.1),(.0275,-.001),(0,-.001)],0,0,0,24,vrsta='vx')
    for o in SVE[n0:]:o.matrix_world=Matrix.Translation((x+.3,y+.5,.036))@Matrix.Rotation(math.radians(64),4,'Z')@Matrix.Rotation(math.radians(84),4,'X')@o.matrix_world
    v=[(x+.34,y+.36,.0016)]+[(x+.34+math.cos(t*.3927)*(.1+.035*math.sin(t*2.3+1)),y+.36+math.sin(t*.3927)*(.075+.025*math.cos(t*1.7)),.0014) for t in range(16)];me=bpy.data.meshes.new('lokva');me.from_pydata(v,[],[(0,1+i,1+(i+1)%16) for i in range(16)]);me.update();boxuv(me,1)
    for f in me.polygons:f.use_smooth=True
    dodaj(me,materijal('sok'),'vx','lokva')
def koncert():
    ljuska('K','parket','bordo','crno',zidovi={'S':'tamnozeleno'},letvica='orah');znak('Z',30.9,20.6,2.62,270)
    traka([(20,20.45),(21.4,20.45),(21.7,19.9),(21.7,18.4),(21.7,20.3),(25.5,20.75),(29.9,20.7),(31,20.6)])
    # pozornica
    kutija('hrast',25.5,14.35,.2,7.6,2.5,.4,rub=.015);sudar(21.7,13.1,29.3,15.6);ploha('parket2',(21.75,13.12,.403),(7.5,0,0),(0,2.45,0))
    for i in range(46):x=21.5+i*.178;cijev('bars',[(x,13.28+.06*math.sin(i*1.9),.4),(x,13.3+.06*math.sin(i*1.9+.4),5.3)],.1,10)
    kutija('bars',25.5,13.32,5.15,8.3,.14,.75,rub=.03);
    for i in range(18):kutija('zlato',21.6+i*.459,13.24+.16,4.78,.3,.02,.05,rub=.01,vrsta='vx')
    for s in(20.12,30.88):
        for y in(14.6,16.4,18.2):kutija('orah',s,y,2.1,.05,1.5,3.2,rub=.02)
    # dirigent gleda publiku
    kutija('crno',25.5,14.95,.5,.9,.8,.2,rub=.01);K=figura(25.5,14.9,180,.6,'dirigent',spol=1,dob=.72,tez=.52,vis=.6,kosa='short04',odj=['male_elegantsuit01','shoes02'],cvor='dirigent')
    if K:c=K['hand_r_vrh'];d=(K['hand_r_vrh']-K['hand_r']).normalized();cijev('bijelo',[c-d*.08,c+d*.3+Vector((0,0,.06))],lambda t:.006-.004*t,6,cvor='dirigent',pivot=(25.5,14.9,.6))
    for i,(x,r) in enumerate([(23.2,150),(27.8,210)]):
        figura(x,14.2,r,.0+.4,'sjedi',**osoba(i*3+1,odj=['male_elegantsuit01' if (i*3+1)%2 else 'female_elegantsuit01','shoes02']));stolica(x,14.2,r,'bars2');[o.__setattr__('matrix_world',Matrix.Translation((0,0,.4))@o.matrix_world) for o in SVE[-6:]]
        a=D(r);f=Vector((math.sin(a),-math.cos(a),0));violoncelo(TR(x+f.x*.5,14.2+f.y*.5,.72,r,-14,0,.98))
    # notni stalci
    for x,y in[(24.4,14.6),(26.6,14.6)]:cijev('zeljezo',[(x,y,.4),(x,y,1.35)],.011,8);kutija('zeljezo',x,y+.02,1.45,.5,.02,.34,0,rub=.004,rx=-18,vrsta='vx')
    # publika: gleda prema jugu
    I=0;P_=[('s_jede',0),('sjedi',1),('s_telefonira',2),('s_spava',3),('s_mobitel',4),('sjedi',5),
        ('s_prica',6),('s_kasalj',7),None,('s_prdi',9),('s_noge',10),('sjedi',12),
        ('sjedi',13),None,('s_prekrizi',17),None,None,('s_mobitel',16)] # u zadnjem redu tri su mjesta slobodna
    for red in range(3):
        y=16.95+red*1.12
        for j in range(6):
            x=22.95+j*.86+(.0 if j<3 else .55)
            stolica(x,y,0);q=P_[I];I+=1
            if q:
                K=figura(x,y-.06,0,.02,q[0],cvor=f'p{red}{j}',**osoba(q[1]));SJEDALA.append((x,y))
                if K and q[0]=='s_mobitel':mobitel(K,cvor=f'mob{red}{j}',jak=2.4)
                if K and q[0]=='s_telefonira':mobitel(K,gleda=K['head']+Vector((0,0,.1)),sv=False)
                if K and q[0]=='s_jede':kutija('crveno',(K['hand_l_vrh'].x+x)/2,K['hand_l_vrh'].y-.02,K['hand_l_vrh'].z+.06,.17,.07,.24,rub=.025,vrsta='vx',rx=10)
        for a,b in((22.65,24.95),(25.8,28.1)):sudar(a,y-.55,b,y+.36)
    grickalice_(26.94,19.19)
    # kasni
    K=figura(24.15,18.62,80,0,'bokovi',**osoba(8,dob=.5,tez=.72),cvor='kasni');figura(28.15,16.95,0,0,'sjedi',**osoba(21)) if False else None
    K=figura(24.9,17.86,0,0,'snima_gore',spol=0,dob=.42,tez=.5,vis=.58,kosa='long01',odj=['female_casualsuit01','shoes02'],cvor='snima');sudar(24.9,17.86,.2)
    if K:
        c=(K['hand_r_vrh']+K['hand_l_vrh']+K['hand_r']+K['hand_l'])/4+Vector((0,-.03,.05));K['m']=K['m_vrh']=c;mobitel(K,ruka='m',gleda=(25.15,19.9,1.55),cvor='mobS',jak=6,s=2.1,lez=True);print('snima: razmak šaka',round((K['hand_r']-K['hand_l']).length,2),'visina',round(c.z,2))
    natpis('kasni',22.25,19.35,rz=40,stalak=True);sudar(22.25,19.35,.13);natpis('snima',26.35,19.85,rz=165,stalak=True);sudar(26.35,19.85,.13);natpis('koncert',24.6,20.35,rz=0,stalak=True) if False else None
    natpis('koncert',20.1,19.36,1.5,90,.46)
    zidna('partitura',20.1,17.1,1.75,1.0,1.35,90,deb=.05,okvir='zlato',nu=4,nv=5);[kutija('zlato',20.14,17.1+s*.56,1.75,.09,.1,1.55,rub=.03) for s in(-1,1)];[kutija('zlato',20.14,17.1,1.75+s*.73,.09,1.2,.1,rub=.03) for s in(-1,1)];natpis('partitura',20.146,16.05,1.42,90,.42)
    # svjetla
    for x in(23.2,25.5,27.8):snop((x+(25.5-x)*.3,17.4,5.3),(x,14.5,1.3),620,32,'t',tijelo=False)
    for x in(22,25.5,29):snop((x,20.6,5.4),(x,17.4,.6),480,66,(1,.8,.62),tijelo=False)
    povrsina((25.5,18.2,5.5),(25.5,18.2,0),260,8,5,(1,.82,.66))
    snop((21.9,17.1,5.3),(20.1,17.1,1.7),130,24,'t',tijelo=False);snop((22.2,20.3,5.3),(20.1,19.1,1.5),60,18,'t',tijelo=False)
    for x in(22.6,28.4):model('Chandelier_01',x,18.4,5.55,0,1.25,tri=9000);tocka((x,18.4,4.75),190,.25,'t');[svjetlotijelo('#ffd9a0',3,[(0,-.05),(.045,0),(0,.05)],x+.36*math.cos(a),18.4+.36*math.sin(a),4.93,8) for a in(0,1.05,2.1,3.14,4.19,5.24)]
    for y in(15.4,19.6):model('industrial_wall_sconce',30.9,y,2.2,270,1.1,tri=3000);tocka((30.6,y,2.45),16,.06,'t')
def zgrada():
    ljuska('Z','sah','okeruljeno',letvica='orah',zidovi={'N':'uredzeleno'});znak('B',32.3,13.1,2.62,180)
    traka([(31,20.6),(32.9,20.4),(33.1,18.4),(32.9,16.6),(32.6,14.6),(32.3,13)])
    kutija0('uredzeleno',31.1,13.1,.0,31.112,19.75,1.25) if False else None
    # stan iza zida: vrata, čaša
    def vrata(x,y,rz,br):
        T=TR(x,y,0,rz);n0=len(SVE);kutija('orah',0,-.02,1.05,.92,.05,2.1,rub=.01)
        for a,b in((.52,.9),(1.5,.95)):kutija('orah',0,-.05,a+.0,.64,.03,b*.72,rub=.02)
        for s in(-.52,.52):kutija('vapno',s,-.03,1.08,.12,.09,2.18,rub=.01)
        kutija('vapno',0,-.03,2.2,1.16,.09,.12,rub=.01);cijev('mesing',[(.36,-.05,1.02),(.36,-.1,1.02),(.24,-.11,1.02)],.011,8);okretno('mesing',[(0,0),(.018,0),(.012,.01),(0,.01)],0,-.07,1.5,12,rx=90)
        for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
        zidna('vrata'+br,*(T@Vector((0,-.055,1.68))),.2,.12,rz,deb=.006,nu=2,nv=1)
    vrata(31.1,15.6,90,'5');vrata(36-.1,20.2,270,'7');vrata(34.6,21.9,0,'8') if False else None
    # čaša: otvor na zidu, uho na dnu; debelo staklo s rebrima, a oko nje godine na žbuci
    zidna('otisak',31.1,17.6,1.5,.78,.62,90,deb=0,nu=10,nv=8)
    n0=len(SVE);okretno('casastaklo',[(.057,0),(.052,.05),(.0455,.15),(.0455,.163),(0,.163)],31.106,17.6,1.5,40,ry=90)
    okretno('casarub',[(.0525,0),(.0585,0),(.0595,.004),(.0585,.009),(.0525,.009)],31.106,17.6,1.5,40,ry=90)
    okretno('casarub',[(0,.136),(.030,.137),(.0425,.143),(.0462,.150),(.0464,.160),(.043,.165),(.036,.1655),(.033,.162),(0,.161)],31.106,17.6,1.5,40,ry=90)
    for i in range(12):
        u=2*math.pi*i/12;cu,su=math.cos(u),math.sin(u);cijev('casarub',[(31.112+d_,17.6+(.0575-.0105*d_/.145)*cu,1.5+(.0575-.0105*d_/.145)*su) for d_ in(.006,.05,.1,.143)],.0019,5)
    for o in SVE[n0:]:[setattr(o,a_,False) for a_ in('visible_shadow','visible_diffuse','visible_glossy')]
    natpis('zid',31.1,18.19,1.42,90,.4);zidna('strelica',31.1,17.6,1.99,.34,.24,90,deb=.004,nu=2,nv=2);zidna('prisluskivanje',31.1,19.12,1.62,1.08,1.473,90,deb=.022,nu=12,nv=16,okvir='orah')
    # lift
    X0,X1,Y0,Y1=34.15,35.9,16.5,18.3
    for a in[(X0,Y0-.1,X1,Y0),(X0,Y1,X1,Y1+.1)]:kutija0('okeruljeno',a[0],a[1],0,a[2],a[3],3.6,rub=0)
    kutija0('okeruljeno',X0,Y0,2.25,X0+.1,Y1,3.6,rub=0);kutija0('okeruljeno',X0,Y0,0,X0+.1,Y0+.42,2.25,rub=0);kutija0('okeruljeno',X0,Y1-.42,0,X0+.1,Y1,2.25,rub=0);kutija0('celik',X0-.01,Y0+.36,0,X0+.11,Y0+.42,2.3,rub=.004);kutija0('celik',X0-.01,Y1-.42,0,X0+.11,Y1-.36,2.3,rub=.004);kutija0('celik',X0-.01,Y0+.36,2.25,X0+.11,Y1-.36,2.32,rub=.004)
    ploha('linoleum',(X0,Y0,.012),(X1-X0,0,0),(0,Y1-Y0,0));kutija0('celik',X1-.03,Y0,0,X1,Y1,2.3,rub=0);kutija0('hrast',X0+.1,Y0,0,X1,Y0+.02,2.3,rub=0);kutija0('hrast',X0+.1,Y1-.02,0,X1,Y1,2.3,rub=0);kutija0('bijelo',X0+.1,Y0,2.3,X1,Y1,2.34,rub=0)
    cijev('celik',[(X1-.07,Y0+.2,.95),(X1-.07,Y1-.2,.95)],.015,8);svijetli('#fff3dc',3.5,(34.6,17.65,2.295),(.8,0,0),(0,-.5,0));povrsina((35.0,17.4,2.27),(35.0,17.4,0),46,.8,.5,'t')
    for s,n in((-1,'vl'),(1,'vd')):kutija('celik',X0+.05,17.4+s*.72,1.12,.03,.48,2.22,rub=.004,cvor=n,pivot=(X0+.05,17.4+s*.72,0),vrsta='vx')
    # šestero u kabini za četvero. Kopije u drugoj pozi (li0b...) peku se u istoj takvoj kabini deset metara iznad; muzej ih spusti i zamijeni kad netko pusti tihomira
    for a in[(X0,Y0-.1,X1,Y0),(X0,Y1,X1,Y1+.1),(X0-.05,Y0,X0,Y1),(X1,Y0,X1+.05,Y1)]:kutija0('okeruljeno',a[0],a[1],10,a[2],a[3],12.34,rub=0)
    kutija0('linoleum',X0,Y0,9.95,X1,Y1,10.012,rub=0);kutija0('bijelo',X0,Y0,12.3,X1,Y1,12.34,rub=0);povrsina((35.0,17.4,12.27),(35.0,17.4,10),46,.8,.5,'t')
    L_=dict(spol=1,dob=.19,tez=.55,vis=.5,kosa='short03',odj=['male_casualsuit06','shoes02'])
    for i,(x,y,r,p,p2,o) in enumerate([(35.58,16.84,-70,'stoji','nos',osoba(4)),(35.62,17.43,-92,'prekrizene','strop',osoba(3)),(35.55,18.0,-112,'mobitel','obje',osoba(9)),(34.98,18.04,-150,'bokovi','maha',osoba(6,dob=.8)),(35.02,16.76,-40,'gleda_dolje',None,osoba(7)),(35.2,17.52,-88,'stoji','pokazuje',L_)]):
        figura(x,y,r,.01,p,cvor=f'li{i}',**o);sudar(x,y,.16,cvor=f'li{i}');p2 and figura(x,y,r,10.01,p2,cvor=f'li{i}b',**o)
    figura(33.42,16.75,62,0,'stoji',cvor='ceka',**osoba(10))
    # ogledalo koje se zamagli: netko je prije vas prstom pisao po njemu
    kutija0('zrcalolift',X1-.045,16.72,1.18,X1-.03,18.08,2.2,rub=.002);ploha(None,(X1-.048,18.08,1.18),(0,-1.36,0),(0,0,1.02),'vx',4,3,slika='magla',cvor='magla',pivot=(X1-.048,17.4,1.69));zidna('nosivost',34.9,16.52,1.72,.26,.17,180,deb=.006,nu=2,nv=1);zidna('liftploca',34.262,16.69,1.25,.2,.46,90,deb=.012,nu=2,nv=3)
    for a in[(X0,Y0-.1,X1,Y0+.02),(X0,Y1-.02,X1,Y1+.1),(X0,Y0,X0+.1,Y0+.42),(X0,Y1-.42,X0+.1,Y1)]:sudar(*a)
    zidna('kat',34.14,17.4,2.55,.5,.24,270,deb=.03,nu=2,nv=1,cvor='kat');natpis('lift',34.15,16.15+.0,1.42,270,.3) if False else natpis('lift',34.05,16.0,rz=270,stalak=True);sudar(34.05,16.0,.13);okretno('celik',[(0,0),(.03,0),(.025,.015),(0,.016)],34.14,16.72,1.1,16,ry=-90)
    # hodnik
    for x,y,r in((35.5,21.5,0),(35.1,21.55,12),(34.75,21.5,-8)):model('cardboard_box_01',x,y,0,r,1.15,tri=2500)
    model('cardboard_box_01',35.3,21.5,.4,30,1,tri=2500);model('vintage_suitcase',34.9,20.95,0,-80,1,samo=['_01_'],tri=3000,sredi=True);model('rubber_boots',35.25,20.95,0,200,1,samo=['_dirty_l','_dirt_r'],tri=3000,sredi=True);model('rubber_boots',34.35,21.5,0,170,1,samo=['~_l','boots_l','boots_r'],bez=['dirt'],tri=3000,sredi=True);model('potted_plant_02',33.7,21.5,0,70,1.15,tri=6000,bez=['dirt']);sudar(33.4,21.2,36,22);sudar(34.5,20.7,36,21.3);model('plastic_monobloc_chair_01',35.45,19.0,0,-70,1,tri=3000);sudar(35.45,19.0,.3)
    natpis('hodnik',33.9,21.9,1.5,0,.4)
    # sandučići, bušilica
    # kaslići: pet ih se otvara, u svakom je već pročitano pismo
    KX,KG,KV=35.9,.335,.36;kutija0('tamnicelik',KX-.012,14.86,.93,KX,16.24,2.05,rub=0)
    for i in range(5):kutija0('tamnicelik',KX-.17,14.86+i*.345-.006 if i<4 else 16.234,.93,KX,14.86+i*.345+.006 if i<4 else 16.246,2.05,rub=.002)
    for j in range(4):kutija0('tamnicelik',KX-.17,14.86,.93+j*.3733-.006,KX,16.24,.93+j*.3733+.006,rub=.002)
    for i in range(4):
        for j in range(3):
            n_=i+(2-j)*4;y,z=14.86+.345*(i+.5),.93+.3733*(j+.5);ot={1:'0',3:'1',4:'2',6:'3',9:'4'}.get(n_);cv=f'kas{ot}' if ot else None;pv=(KX-.172,y+.158,z) if ot else None;a={'cvor':cv,'pivot':pv} if ot else {}
            kutija('zelenilim',KX-.172,y,z,.012,.322,.35,rub=.004,vrsta='vx',**a);kutija('crno',KX-.179,y,z+.1,.003,.2,.026,rub=0,vrsta='vx',**a);okretno('mesing',[(0,0),(.011,0),(.011,.004),(.004,.006),(0,.006)],KX-.179,y-.125,z-.02,12,ry=-90,**a)
            o_=ploha(None,(KX-.1805,y+.105,z-.085),(0,-.21,0),(0,0,.0735),'vx',2,1,slika=f'kas/{n_}',**({'cvor':cv,'pivot':pv} if ot else {}))
            if ot:kutija('papir',KX-.08,y+.02,z-.09,.13,.2,.006,8,rub=0,ry=-9);kutija('papir',KX-.07,y-.03,z-.06,.012,.21,.13,0,rub=0,ry=14)
    natpis('kaslici',35.18,16.4,1.45,0,.42)
    for i,(y,z) in enumerate(((14.0,1.6),(14.25,1.72),(14.1,1.38),(14.45,1.52),(13.85,1.45),(14.35,1.85),(13.75,1.75),(14.5,1.3))):okretno('crno',[(0,0),(.011,0),(0,.002)],35.895,y,z,10,ry=-90);okretno('beton',[(.011,0),(.02+.006*(i%3),.001),(.017,.003)],35.895,y,z,9,ry=-90)
    model('Drill_01',35.62,14.15,1.47,180,1.3,cvor='busilica',pivot=(35.62,14.15,1.55));natpis('nedjelja',35.9,13.45,1.35,270,.4)
    for i in range(3):kutija('mramor',32.0+i*.0,21.7-.14*0,.08+i*.16,1.5,.5-.0,.16,rub=.01) if False else None
    for y in(14.6,19.6):svijetli('#ffedd0',3,(33.2,y-.3,3.585),(.3,0,0),(0,-.0,0)) if False else svjetlotijelo('#ffedd0',3.2,[(0,-.1),(.13,-.08),(.17,0),(0,0)],33.0,y,3.58,20);tocka((33.0,y,3.35),105,.15,'t')
    tocka((32.6,17.3,3.3),70,.15,'t');snop((32.9,17.6,3.4),(31.1,17.6,1.55),95,30,'t',tijelo=False);snop((33.0,19.1,3.4),(31.1,19.1,1.55),70,40,'t',tijelo=False);snop((34.0,14.8,3.4),(35.8,14.3,1.5),55,40,'t',tijelo=False)
    model('wall_clock',31.11,14.3,2.1,90,1.1,tri=2000) if False else None
M['caša']=dict(b='#dfe9ec',h=.05);M['casastaklo']=dict(b='#d4e4e2',h=.05);M['zelenilim']=dict(b='#5d6f63',h=.42,m=1);M['zrcalolift']=dict(b='#e6ecec',h=.03,m=1);M['casarub']=dict(b='#f2faf8',h=.06)
JELA=[]
M['korica']=dict(b='#c07c34',h=.55);M['kobasica']=dict(b='#a3452b',h=.3)
def pecivo(x,y,z,rz=0):
    okretno('korica',[(0,0),(.034,.002),(.046,.014),(.044,.03),(.03,.043),(.012,.048),(0,.048)],x,y,z,18);a=D(rz)
    for q in(0,PI/2):c_,s_=math.cos(a+q),math.sin(a+q);cijev('filtar',[(x-c_*.027,y-s_*.027,z+.0425),(x,y,z+.0475),(x+c_*.027,y+s_*.027,z+.0425)],.0028,5,glat=4)
def kobasica(x,y,z,rz):
    a=D(rz);c_,s_=math.cos(a),math.sin(a);cijev('kobasica',[(x-c_*.065,y-s_*.065,z+.006),(x,y,z),(x+c_*.065,y+s_*.065,z+.006)],.0115,8,glat=4)
def kuverta_(x,y,z,w=.36,h=.245):
    """Plava kuverta stoji na mjedenom stalku, preklopom prema posjetitelju (istok), malo nagnuta unatrag i trbušasta: nešto je unutra"""
    pv=(x,y,z);M_=Matrix.Translation((x+.02,y,z+.022))@Matrix.Rotation(D(90),4,'Z')@Matrix.Rotation(D(-13),4,'X');n0=len(SVE);N=10
    for strana in(1,-1):
        ploha(None,(-.5*w,0,0),(w,0,0),(0,0,h),'vx',N,N,slika='plavakuverta',cvor='kuverta',pivot=pv) if strana>0 else ploha('plavaku',(.5*w,.0015,0),(-w,0,0),(0,0,h),'vx',N,N,cvor='kuverta',pivot=pv)
        o=SVE[-1]
        for q in o.data.vertices:u=q.co.x/w+.5;t=q.co.z/h;q.co.y=-strana*(.0015+.0125*max(0,math.sin(PI*min(1,max(0,u)))*math.sin(PI*min(1,max(0,t))))**.6)
        o.data.update()
        for q in o.data.polygons:q.use_smooth=True
    for o in SVE[n0:]:o.matrix_world=M_@o.matrix_world
    # stalak: greda s utorom i dva naslona
    kutija('mesing',x+.005,y,z+.008,.1,.3,.016,rub=.003,vrsta='vx');kutija('mesing',x+.052,y,z+.022,.008,.3,.02,rub=.002,vrsta='vx')
    for s in(-.09,.09):cijev('mesing',[(x-.03,y+s,z+.012),(x-.035,y+s,z+.1),(x-.045,y+s,z+.19)],.0045,8)
def poklopac_(i,x,y,s,w=.3,h=.2,nag=22):
    """Nagnuta drvena pločica s poklopcem na šarkama; (x,y) je sredina gornjeg, daljeg ruba. Na poklopcu je običaj, ispod njega odgovor"""
    n=f'k{i}';zh=.779+h*math.sin(D(nag));P=Vector((x,y,zh));M_=Matrix.Translation(P)@Matrix.Rotation(0 if s>0 else PI,4,'Z')@Matrix.Rotation(D(nag),4,'X');n0=len(SVE);k=dict(vrsta='vx')
    kutija('orah',0,-h/2,-.006,w+.024,h+.024,.012,rub=.003,**k);ploha(None,(-w/2,-h,.0008),(w,0,0),(0,h,0),'vx',3,3,slika=f'g/{i}b')
    c=dict(cvor=n,pivot=tuple(P));kutija('orah',0,-h/2,.0065,w,h,.007,rub=.002,**k,**c);ploha(None,(-w/2+.004,-h+.004,.0106),(w-.008,0,0),(0,h-.008,0),'vx',3,3,slika=f'g/{i}a',cvor=n,pivot=tuple(P))
    kutija('mesing',0,-h-.006,.0065,.06,.022,.004,rub=.0015,**k,**c)
    for a in(-.1,.1):cijev('mesing',[(a-.022,.003,.006),(a+.022,.003,.006)],.0045,8)
    for o in SVE[n0:]:o.matrix_world=M_@o.matrix_world
    # klin ispod pločice
    c_,s_=math.cos(D(nag)),math.sin(D(nag));A=[(.01*c_,zh-.011+.01*s_),(-h*c_,zh-.011-h*s_)];v=[]
    for dx in(-w/2,w/2):
        for(b,z_) in((A[0][0],.766),(A[0][0],A[0][1]),(A[1][0],max(.767,A[1][1])),(A[1][0],.766)):v.append((x+dx*s,y+b*s,z_))
    me=bpy.data.meshes.new('klin');me.from_pydata(v,[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)]);me.update();bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();boxuv(me,1);dodaj(me,materijal('orah'),'vx','klin')
def blagovaonica():
    ljuska('B','parket','tamnozeleno',letvica='orah',zidovi={'W':'bordo'});znak('S',34.8,7.1,2.62,180)
    traka([(32.3,13),(31.9,12.3),(30.9,11.6),(30.3,9.6),(31.2,8.3),(33.4,8.1),(34.8,7.8),(34.8,7)])
    # stol
    x0,x1,y0,y1=31.0,34.6,9.35,11.05;kutija0('platno',x0,y0,.73,x1,y1,.765,rub=.012);kutija0('platno',x0+.02,y0,.42,x1-.02,y0+.015,.74,rub=0);kutija0('platno',x0+.02,y1-.015,.42,x1-.02,y1,.74,rub=0);kutija0('platno',x0,y0+.02,.42,x0+.015,y1-.02,.74,rub=0);kutija0('platno',x1-.015,y0+.02,.42,x1,y1-.02,.74,rub=0)
    for x in(x0+.2,x1-.2):
        for y in(y0+.2,y1-.2):kutija('orah',x,y,.37,.08,.08,.73)
    sudar(x0-.02,y0-.02,x1+.02,y1+.02)
    P_=[(31.45+i*.67,9.66,0) for i in range(5)]+[(31.45+i*.67,10.74,180) for i in range(5)]
    for i,(x,y,r) in enumerate(P_):
        s=1 if r==0 else -1;okretno('porculan',[(0,.004),(.07,.004),(.115,.018),(.118,.02),(.11,.016),(.07,.005),(0,.005)],x,y,.769,28);z=.775
        for dx,d in((-.155,'n'),(.15,'v'),(.175,'z')):kutija('celik',x+dx*s,y,.772,.014,.17,.004,r,rub=.001,vrsta='vx')
        okretno('caša',[(0,0),(.03,0),(.03,.004),(.004,.01),(.004,.07),(.03,.1),(.034,.15),(.031,.19),(.029,.19),(.032,.15),(.028,.103),(0,.085)],x+.225*s,y+.15*s,.767,18)
        # jelo
        if i==0:okretno('porculan',[(0,0),(.04,0),(.085,.055),(.08,.055),(.0,.03)],x,y,z,24);okretno('juha',[(0,.046),(.073,.047)],x,y,z,20);[cijev('papir',[(x-.05+.02*q,y-.03+.01*q,z+.05),(x-.02+.012*q,y+.02*math.sin(q),z+.06),(x+.03,y+.03-.014*q,z+.05)],.0035,5,glat=5) for q in range(6)]
        elif i==1:model('tea_set_01',x,y,z,20,1,samo=['cup_small_01'],tri=1500,sredi=True)
        elif i==2:[okretno('papir',[(0,0),(.05,.004),(.045,.016),(0,.022)],x+a,y+b,z,14) for a,b in((0,0),(.05,.04),(-.05,.03))];okretno('juha',[(0,.03),(.03,.03),(.035,.01)],x-.02,y-.05,z,12)
        elif i==3:okretno('filtar',[(0,.03),(.02,.022),(.028,0)],x+.05,y+.03,z,12)
        elif i==4:pecivo(x-.14*s,y-.17*s,.768)
        elif i==5:[okretno('mesing',[(0,0),(.012,0),(.012,.0025),(0,.0025)],x+a,y+b,z+.001*q,14) for q,(a,b) in enumerate(((0,0),(.03,.01),(-.02,.03)))]
        elif i==6:okretno('hrast',[(0,0),(.1,0),(.105,.012),(.095,.014),(0,.01)],x,y,z,26);okretno('crveno',[(0,.0165),(.088,.0155)],x,y,z,22);[okretno('juha',[(0,.022),(.016,.019),(.019,.014)],x+a,y+b,z,9) for a,b in((.04,.02),(-.03,.05),(-.05,-.03),(.02,-.05))];okretno('crveno',[(0,0),(.022,0),(.024,.09),(.008,.12),(.006,.15),(0,.15)],x-.225*s,y+.1*s,.768,14)
        elif i==7:model('tea_set_01',x,y,z,80,1,samo=['cup_small_02'],tri=1500,sredi=True);okretno('papir',[(0,.066),(.03,.064),(.036,.058)],x,y,z,14)
        elif i==8:model('strawberry_chocolate_cake',x,y,z,0,.62,tri=3500)
        elif i==9:model('carrot_cake' if False else 'food_apple_01',x-.02,y+.02,z,0,.8,tri=900);kutija('plasticna',x-.2*s,y-.02,.773,.075,.155,.008,r+8,rub=.002,vrsta='vx');svijetli('#cfe3ff',1.6,(x-.2*s-.03,y-.09,.7785),(.06,.008,0),(-.0,.13,0))
        poklopac_(i,x,y+.345*s,s)
        JELA.append((x,y,r))
    for x in(32.1,33.5):okretno('caša',[(0,0),(.034,0),(.037,.004),(.041,.15),(.038,.15),(.034,.01),(0,.01)],x,10.2,.767,24);okretno('juha',[(0,.011),(.0335,.011),(.0365,.112),(0,.112)],x,10.2,.767,24);okretno('papir',[(0,.112),(.0368,.112),(.0375,.132),(.02,.139),(0,.14)],x,10.2,.767,24) # pivo
    model('wine_bottles_01',32.8,10.2,.767,0,1,samo=['burgundy'],tri=2000,sredi=True);model('tea_set_01',32.45,10.22,.767,30,1.2,samo=['teapot'],tri=3000,sredi=True)
    # obitelj sjedi na istočnoj strani
    for i,(x,y,r,o,p) in enumerate([(35.05,9.95,270,dict(spol=0,dob=.9,tez=.72,kosa='bob02',odj=['female_casualsuit02','shoes04']),'s_prica'),(35.05,10.65,270,dict(spol=1,dob=.85,tez=.7,kosa=None,odj=['male_casualsuit02','shoes02']),'sjedi'),(33.9,11.5,180+180,dict(spol=0,dob=.62,tez=.68,kosa='bob01',odj=['female_elegantsuit01','shoes03']),'s_prekrizi'),(32.9,11.5,360,dict(spol=0,dob=.38,tez=.45,kosa='ponytail01',odj=['female_casualsuit01','shoes01']),'s_mobitel')]):
        model('dining_chair_02',x,y,0,r,1,tri=3500);K=figura(x+(-.02 if r==270 else 0),y-(.02 if r!=270 else 0),r,.03,p,cvor=f'ob{i}',**o);sudar(x-.28,y-.28,x+.28,y+.28);K and p=='s_mobitel' and mobitel(K)
    natpis('stol',30.6,8.75,rz=-40,stalak=True);sudar(30.6,8.75,.13);natpis('rucak',35.9,9.0,1.42,270,.42)
    # švedski stol
    kutija0('platno',28.15,10.3,.0,29.0,12.3,.9,rub=.012);sudar(28.1,10.25,29.05,12.35);okretno('porculan',[(0,.004),(.08,.004),(.15,.022),(.155,.026),(.145,.02),(.08,.008),(0,.008)],28.55,11.3,.9,30)
    g=random.Random(2)
    for lay,(n,r_) in enumerate(((7,.095),(5,.06),(2,.028))):
        for i in range(n):a=2*PI*i/n+lay*.6;pecivo(28.55+r_*math.cos(a),11.3+r_*math.sin(a),.915+lay*.042,g.uniform(0,360))
    okretno('porculan',[(0,.004),(.08,.004),(.17,.016),(.175,.02),(.165,.016),(.08,.008),(0,.008)],28.72,11.02,.9,30)
    for i in range(9):kobasica(28.72-.06+.02*(i%5)+.01*(i//5),11.02,.918+.024*(i//5),88+g.uniform(-9,9))
    # gost koji ne pita: džepovi puni, ruka već na idućem pecivu
    K=figura(29.43,10.72,-90,0,'naslon',cvor='dzepar',spol=1,dob=.66,tez=.74,vis=.52,kosa='short01',odj=['male_casualsuit06','shoes04']);sudar(29.43,10.72,.24,cvor='dzepar')
    if K:
        for s_,t_ in((1,'thigh_l'),(-1,'thigh_r')):
            p=K[t_];x,y,z=p.x+.02,p.y+(.078 if p.y>10.72 else -.078),p.z-.03;v=1 if p.y>10.72 else -1
            kutija('gips',x,y,z-.02,.16,.1,.18,0,rub=.04,vrsta='vx');pecivo(x-.035,y+.005*v,z+.055,20);pecivo(x+.045,y,z+.05,70)
            for q in range(4):cijev('kobasica',[(x-.05+.032*q,y+.018*v,z+.03),(x-.056+.036*q,y+(.02+.006*q)*v,z+.1),(x-.07+.046*q,y+(.03+.01*q)*v,z+.15+.012*(q%2))],.0115,8,glat=4)
            okretno('porculan',[(0,0),(.018,.01),(.022,.024),(.017,.042),(.008,.052),(0,.054)],x+.07,y+.012*v,z+.07,14);kutija('papir',x-.075,y+.02*v,z+.075,.05,.004,.1,20,rx=14*v) if False else None
    for i in range(3):okretno('porculan',[(0,.0),(.12,0),(.16,.02),(.155,.024),(.11,.006),(0,.006)],28.5,10.75,.9+i*.012,26)
    okretno('celik',[(0,0),(.16,0),(.17,.1),(.0,.1)],28.5,11.95,.9,26);okretno('celik',[(.165,.1),(.15,.17),(.08,.22),(0,.235)],28.5,11.95,.9,26);natpis('svedski',28.1,9.62,1.42,90,.38);model('boombox',28.45,9.1,0,0,1) if False else None
    for y,w in((8.3,.9),):zidna('tanjur_plakat',28.1,y,1.7,.9,1.2,90,deb=.03,okvir='zlato',nu=3,nv=4)
    natpis('mrtva',28.1,9.05,1.42,90,.36);zidna('seljacina',28.1,11.3,2.5,3.1,.72,90,deb=0,nu=2,nv=1,cvor='neon2');povrsina((28.22,11.3,2.5),(30.2,11.3,1.6),95,2.9,.5,(1,.16,.06));natpis('seljacina',28.1,12.64,1.42,90,.38);slikan('slB',29.78,11.6,0,32.3,11.9,['na_sebe','biceps','slijeze'],1)
    # svjetla
    for x in(31.9,33.7):model('Chandelier_02',x,10.2,2.45,0,1,tri=7000);tocka((x,10.2,2.35),60,.22,'t');[svjetlotijelo('#ffdca6',3,[(0,-.045),(.035,0),(0,.045)],x+.27*math.cos(a),10.2+.27*math.sin(a),2.86,8) for a in(0,1.05,2.1,3.14,4.19,5.24)]
    snop((29.9,11.3,3.2),(28.5,11.3,.9),70,44,'t');snop((30.0,8.4,3.2),(28.1,8.5,1.6),60,46,'t');snop((34.2,8.6,3.2),(35.9,9.0,1.4),34,30,'t');snop((31.8,8.5,3.2),(32.4,9.8,.8),60,60,'n');snop((32.4,12.4,3.2),(33,11,.8),60,60,'n')
def ured():
    ljuska('S','linoleum','uredzeleno',letvica='tamnicelik',zidovi={'E':'okeruljeno'});znak('R',28.1,1.7,2.62,90)
    traka([(34.8,7),(34.5,5.2),(34.3,3.6),(33.6,2.5),(31.8,2.25),(30.6,2.9),(29.9,2.5),(29.0,1.7),(28,1.7)])
    # šalter: staklo, službenica
    y=.95;kutija0('hrast',30.9,.1,0,33.7,1.05,1.0,rub=.01) if False else kutija0('hrast',30.9,.85,0,33.7,1.1,1.05,rub=.01);kutija0('orah',30.8,.75,1.05,33.8,1.2,1.1,rub=.01);sudar(30.7,.1,33.9,1.22)
    for x in(30.9,32.0,32.6,33.7):kutija('tamnicelik',x,.95,1.85,.05,.05,1.5,rub=.005)
    kutija('tamnicelik',32.3,.95,2.6,2.85,.07,.08);kutija0('uredzeleno',30.85,.1,2.64,33.75,1.0,3.4,rub=0);kutija0('uredzeleno',30.8,.1,0,30.9,1.0,3.4,rub=0);kutija0('uredzeleno',33.7,.1,0,33.8,1.0,3.4,rub=0)
    for a,b in((30.92,31.98),(32.62,33.68)):kutija('staklo',(a+b)/2,.95,1.85,b-a,.012,1.45,rub=0,vrsta='vx')
    zidna('salterznak',32.3,1.01,2.95,1.7,.34,180,deb=.03,nu=4,nv=1);zidna('papiril',33.15,.962,1.85,1.06,1.45,180,deb=.002,nu=4,nv=5);zidna('papirid',31.45,.962,1.85,1.06,1.45,180,deb=.002,nu=4,nv=5);zidna('papirip',32.1,1.1,.68,1.0,.28,180,deb=.002,nu=4,nv=2)
    K=figura(32.3,.42,180,.05,'s_prekrizi' if False else 'casa',spol=0,dob=.7,tez=.66,kosa='bob01',odj=['female_elegantsuit01','shoes03'],cvor='sluz');
    if K:c=K['hand_r_vrh'];okretno('crveno',[(0,0),(.035,0),(.038,.09),(.034,.09),(.03,.01),(0,.01)],c.x,c.y+.03,c.z-.03,16,cvor='sluz',pivot=(32.3,.42,.05))
    model('potted_plant_04',33.3,1.0,1.1,0,1.3,tri=2500);kutija('papir',31.3,1.0,1.115,.22,.3,.03,12,vrsta='vx');natpis('salter',34.2,.75+.35,rz=150 if False else 180,stalak=True) if False else natpis('salter',30.62,1.55,rz=205,stalak=True);sudar(30.62,1.55,.13)
    # čekaonica
    # broj visi ravno ispred onih koji čekaju, a oni sjede uza zid i gledaju u njega
    kutija('plasticna',34.85,.125,2.35,.95,.07,.5);svijetli('#ff3a20',1,(35.27,.166,2.14),(-.84,0,0),(0,0,.42),cvor='zaslon417')
    for xx in(31.35,32.05,32.75,33.45):
        T=TR(xx,6.6,0,0);n0=len(SVE);kutija('plavo',0,0,.45,.46,.44,.04,rub=.018);kutija('plavo',0,.22,.75,.46,.04,.4,rub=.018,rx=-9);cijev('celik',[(-.2,-.15,0),(-.2,-.15,.43),(-.2,.2,.43),(-.2,.24,0)],.012,8);cijev('celik',[(.2,-.15,0),(.2,-.15,.43),(.2,.2,.43),(.2,.24,0)],.012,8)
        for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
    sudar(31.05,6.1,33.75,7);figura(32.75,6.62,0,.0,'s_spava',spol=1,dob=.99,tez=.45,vis=.42,kosa='short04',odj=['male_elegantsuit01','shoes02']);figura(31.35,6.62,0,.0,'s_mobitel',**osoba(6));natpis('cekaonica',30.75,6.9,1.42,0,.42);slova('DOĐITE SUTRA',32.5,6.9,2.42,.34,0);slova('COME BACK TOMORROW',32.5,6.9,2.12,.13,0);snop((32.5,4.9,3.2),(32.5,6.9,2.3),70,60,'t')
    # ormar s predmetima koji čekaju duže od svih
    kutija('tamnicelik',30.02,6.72,.68,.5,.46,1.36,rub=.008)
    for q in range(4):kutija('celik',30.02,6.485,.2+q*.33,.46,.012,.3,rub=.004);kutija('crno',30.02,6.474,.26+q*.33,.14,.014,.025,rub=.003)
    g_=random.Random(5);zz=1.36
    for q in range(17):h_=g_.uniform(.016,.05);kutija(('papir','filtar','papir','plavaku')[q%4],30.02+g_.uniform(-.03,.03),6.72+g_.uniform(-.03,.03),zz+h_/2,.3,.22,h_,g_.uniform(-16,16),rub=.002,vrsta='vx');zz+=h_
    sudar(29.75,6.45,30.3,7)
    model('potted_plant_02',35.4,.6,0,30,1.05,tri=7000,bez=['dirt']);sudar(35.4,.6,.32)
    # pult s obrascem, prvo uz ulaz
    kutija('hrast',35.62,4.5,1.0,.5,.95,.04,rub=.006);[kutija('tamnicelik',35.66,4.5+q,.5,.4,.05,1.0,rub=.004) for q in(-.42,.42)];sudar(35.35,4.0,36,5.0)
    ploha(None,(35.42,4.72,1.024),(0,-.24,0),(.33,0,0),'vx',2,2,slika='obrazac');P0=lambda a,b,z:(35.62+b,4.5-a,z)
    cijev('mesing',[P0(.3,.15,1.03),P0(.25,.05,1.03),P0(.33,-.03,1.03),P0(.2,-.07,1.03)],.003,5,glat=5);cijev('plavo',[P0(.2,-.07,1.03),P0(.13,.05,1.035)],.006,8);natpis('obrazac',35.9,4.5,1.52,270,.42)
    # telefon
    kutija('orah',35.86,2.3,1.5,.08,.5,.8,rub=.015);kutija('crveno',35.74,2.3,1.42,.16,.26,.24,rub=.03);okretno('zlato',[(0,0),(.075,0),(.07,.012),(0,.014)],35.66,2.3,1.42,20,ry=-90)
    cijev('crveno',[(35.72,2.16,1.63),(35.7,2.2,1.67),(35.7,2.4,1.67),(35.72,2.44,1.63)],.02,12,cvor='slusalica',pivot=(35.71,2.3,1.65),glat=3);[okretno('crveno',[(0,-.03),(.036,-.03),(.04,0),(.02,.03),(0,.03)],35.72,yy,1.62,16,cvor='slusalica',pivot=(35.71,2.3,1.65)) for yy in(2.16,2.44)];cijev('crveno',[(35.74,2.42,1.32),(35.72,2.5,1.1),(35.72,2.52,.95),(35.73,2.45,1.05),(35.74,2.38,1.3)],.006,6,glat=6)
    natpis('veza',35.9,1.45,1.42,270,.42)
    # kuverta: natpis je na prednjoj strani postamenta, pred onim tko priđe
    kx,ky=28.45,3.4;kutija('crno',kx,ky,.5,.5,.5,1.0,rub=.01);kutija('crno',kx,ky,1.02,.54,.54,.05,rub=.006);sudar(28,3.1,29.02,3.7);kuverta_(kx,ky,1.047)
    for a,b in((-.25,-.25),(.25,-.25),(-.25,.25),(.25,.25)):kutija('staklorub',kx+a,ky+b,1.26,.008,.008,.44,rub=0,vrsta='vx')
    kutija('staklo',kx,ky,1.26,.5,.5,.44,rub=0,vrsta='vx');natpis('kuverta',28.87,ky,rz=90,w=.44,stalak=.9);kutija('crno',28.74,ky,.86,.1,.1,.1,rub=.004)
    # postolje
    # nisko je i ima prave stepenice s rukohvatom, a ploča je nagnuta prema onome tko stoji ispred
    kutija0('mramor',28.2,4.5,0,29.42,5.95,.1,rub=.01);kutija0('mramor',28.24,4.54,.1,29.38,5.91,.64,rub=.008);kutija0('mramor',28.18,4.48,.64,29.44,5.97,.72,rub=.014)
    for q in range(3):kutija0('mramor',29.4,5.08,0,29.4+.3*(3-q),5.9,.18*(q+1),rub=.008);kutija0('tamnicelik',29.4+.3*(3-q)-.055,5.14,.18*(q+1),29.4+.3*(3-q)-.02,5.84,.18*(q+1)+.004,rub=0,vrsta='vx')
    for y_ in(5.03,5.95):
        cijev('mesing',[(30.22,y_,0),(30.22,y_,.98),(30.17,y_,1.03),(29.42,y_,1.55),(29.3,y_,1.6),(28.5,y_,1.6),(28.42,y_,1.55),(28.42,y_,.72)],.021,10,glat=2);cijev('mesing',[(29.3,y_,.72),(29.3,y_,1.6)],.017,10)
        for a,z_ in((30.22,0),(28.42,.72),(29.3,.72)):okretno('mesing',[(0,0),(.05,0),(.05,.008),(.024,.016),(0,.016)],a,y_,z_,16)
    kutija0('mramor',29.44,4.54,0,29.84,5.0,.42,rub=.01);zn=D(40);nn_=Vector((math.sin(zn),0,math.cos(zn)));vv=Vector((-math.cos(zn),0,math.sin(zn)));c_=Vector((29.66,4.77,.62));kutija('mramor',c_.x,c_.y,c_.z-.03,.42,.56,.06,0,rub=.008,ry=40,vrsta='vx');kutija0('mramor',29.46,4.6,.4,29.62,4.94,.66,rub=.006);o_=c_+nn_*.004;uu=Vector((0,.52,0));ploha(None,o_-uu/2-vv*.19,uu,vv*.38,'vx',3,3,slika='ploca')
    sudar(28.1,4.45,30.28,5.99)
    natpis('postolje',28.1,4.12,1.5,90,.42)
    slikan('slS',28.95,5.3,.72,32.1,4.1,['biceps','pobjeda','prekrizene'],2)
    for x,yy in((30.3,3.6),(33.2,3.6),(32.0,5.6),(34.8,5.0)):svijetli('#f4f8ff',2.4,(x-.6,yy+.16,3.385),(1.2,0,0),(0,-.32,0));povrsina((x,yy,3.34),(x,yy,0),52,1.2,.3,'h')
    snop((30.2,3.5,3.2),(28.5,3.4,1.1),60,26,'t');snop((31.0,4.7,3.2),(28.95,5.2,1.3),85,36,'t');snop((34.1,4.5,3.2),(35.65,4.5,1.15),40,30,'t');snop((34.3,2.6,3.2),(35.8,2.3,1.5),40,30,'t');snop((32.3,2.4,3.2),(32.3,.5,1.4),45,40,'t',tijelo=False);tocka((32.3,.5,2.45),14,.1,'n')
M['staklo']=dict(b='#dfeaea',h=.03);M['staklorub']=dict(b='#9fb3b0',h=.2);M['plavaku']=dict(b='#3f78c9',h=.7)
