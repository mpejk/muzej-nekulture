# Tramvaj, Koncertna dvorana, Zgrada, Blagovaonica, Ured
from sobe1 import *
MZ=dict(spol=1,dob=.55,kosa='short01',odj=['male_casualsuit04','shoes02']);ZN=dict(spol=0,dob=.5,kosa='long01',odj=['female_casualsuit01','shoes01'])
def osoba(i,**k):
    """Raznoliki likovi po broju"""
    m=i%2;d=dict(spol=m,dob=[.45,.62,.78,.5,.7,.55][i%6],tez=[.5,.68,.58,.8,.46][i%5],vis=[.5,.6,.42,.55][i%4],
      kosa=(['short01','short02','short04',None,'short03'] if m else ['long01','bob01','ponytail01','bob02','braid01'])[i%5],odj=[(['male_casualsuit04','male_elegantsuit01','male_casualsuit02','male_casualsuit06','male_casualsuit03'] if m else ['female_casualsuit01','female_elegantsuit01','female_casualsuit02','female_sportsuit01'])[i%(5 if m else 4)],['shoes02','shoes04','shoes01','shoes03'][(i*3)%4]]);d.update(k);return d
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
        for i in range(5):x=x0+.9+i*2.2;cijev('zuto',[(x,y,0),(x,y,2.88)],.017,10);sudar(x,y,.05)
        for i in range(14):x=x0+.6+i*.75;cijev('plasticna',[(x,y,2.25),(x,y,2.1),(x+.05,y,2.01),(x,y,1.95),(x-.05,y,2.01),(x,y,2.1)],.008,6)
    # svjetla, zasloni
    for i in range(5):svijetli('#eef3ff',2.6,(x0+.5+i*2.1,20.58,2.885),(0,-.26,0) if False else (1.5,0,0),(0,-.26,0));povrsina((x0+1.25+i*2.1,20.45,2.84),(x0+1.25+i*2.1,20.45,0),42,1.5,.24,'h')
    zidna('tram',19.86,20.45,2.72,1.9,.26,270,deb=.05,nu=6,nv=1)
    def sjedalo(x,y,rz):
        T=TR(x,y,0,rz);n0=len(SVE);kutija('tram',0,0,.46,.44,.44,.07,rub=.025);kutija('tram',0,.21,.78,.44,.06,.62,rub=.025,rx=-8);kutija('tramsivo',0,.05,.22,.1,.3,.42,rub=.01);cijev('zuto',[(-.18,.25,1.02),(-.18,.27,1.14),(.18,.27,1.14),(.18,.25,1.02)],.014,8)
        for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
    for x in(12.9,13.4,16.4,16.9):sjedalo(x,21.55,0)
    sudar(12.6,21.25,17.2,21.9) if False else (sudar(12.66,21.28,13.62,21.9),sudar(16.16,21.28,17.14,21.9))
    for x in(11.0,15.7,16.2,18.9):sjedalo(x,19.45,180)
    sudar(10.76,19.1,11.24,19.72);sudar(15.46,19.1,16.44,19.72);sudar(18.66,19.1,19.14,19.72)
    # čuvari vrata
    L=[(11.35,20.95,80,'rukohvat',1),(11.95,20.25,110,'mobitel',0),(12.35,20.75,60,'rukohvat',3)]
    for j,(x,y,r,p,i) in enumerate(L):K=figura(x,y,r+180 if False else 270-r+90-90,0,p,cvor=f't{j}',**osoba(i));sudar(x,y,.2,cvor=f't{j}');(K and p=='mobitel' and mobitel(K,cvor=f't{j}s'))
    # torba + gospođa
    o=kutija('bordo',12.9,21.48,.66,.34,.2,.3,rub=.05,vrsta='vx');cijev('bordo',[(12.8,21.48,.8),(12.8,21.47,.97),(13.0,21.47,.97),(13.0,21.48,.8)],.011,8,glat=4)
    figura(14.15,21.2,20,0,'rukohvat',spol=0,dob=.97,tez=.58,vis=.3,kosa='bob02',odj=['female_elegantsuit01','shoes03'],zrc=True);sudar(14.15,21.2,.2)
    figura(16.4,21.5,0,.0,'sjedi',**osoba(4,dob=.6));K=figura(15.7,19.52,180,.0,'s_spava',**osoba(1,dob=.5,tez=.62));figura(11.0,19.52,180,0,'s_mobitel',**osoba(2,dob=.45))
    K=figura(18.05,21.25,-20,0,'telefonira',spol=0,dob=.66,tez=.8,kosa='bob01',odj=['female_casualsuit02','shoes04'],cvor='halo');sudar(18.05,21.25,.22);K and mobitel(K,gleda=K['head']+Vector((0,0,.1)),sv=False)
    K=figura(17.45,20.0,195,0,'stoji',**osoba(3,dob=.42,tez=.5,odj=['male_casualsuit03','shoes04']),cvor='ruksak');sudar(17.45,20.0,.22,cvor='ruksak')
    if K:
        b=(K['spine_03']+K['spine_02'])/2;d=Vector((math.sin(D(195)),-math.cos(D(195)),0));p=b-d*.23;kutija('platnocrveno',p.x,p.y,p.z+.02,.32,.2,.46,195,rub=.06,vrsta='vx',cvor='ruksak',pivot=(17.45,20.0,0));q=b-d*.35;kutija('platnocrveno',q.x,q.y,q.z-.07,.24,.08,.22,195,rub=.03,vrsta='vx',cvor='ruksak',pivot=(17.45,20.0,0))
    figura(14.9,20.05,150,0,'rukohvat',cvor='t5',**osoba(5));sudar(14.9,20.05,.2,cvor='t5')
    for a in((10.6,21.9,0,'ulaz'),(14.9,21.9,0,'torba'),(14.6,19.1,180,'spava'),(19.0,21.9,0,'halo'),(18.1,19.1,180,'ruksak')):natpis(a[3],a[0],a[1]-(.03 if a[2]==0 else -.03),1.5,a[2],.4)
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
        ('s_prica',6),('s_kasalj',7),None,('s_prdi',9),('s_noge',10),('s_snima',12),
        ('sjedi',13),('s_prekrizi',14),None,('s_mobitel',16),None,('sjedi',18)]
    for red in range(3):
        y=16.95+red*1.12
        for j in range(6):
            x=22.95+j*.86+(.0 if j<3 else .55)
            stolica(x,y,0);q=P_[I];I+=1
            if q:
                K=figura(x,y-.06,0,.02,q[0],cvor=f'p{red}{j}',**osoba(q[1]));SJEDALA.append((x,y))
                if K and q[0] in('s_mobitel','s_snima'):mobitel(K,cvor=f'mob{red}{j}',jak=3.2 if q[0]=='s_snima' else 2.4)
                if K and q[0]=='s_telefonira':mobitel(K,gleda=K['head']+Vector((0,0,.1)),sv=False)
                if K and q[0]=='s_jede':kutija('crveno',(K['hand_l_vrh'].x+x)/2,K['hand_l_vrh'].y-.02,K['hand_l_vrh'].z+.06,.17,.07,.24,rub=.025,vrsta='vx',rx=10)
        for a,b in((22.65,24.95),(25.8,28.1)):sudar(a,y-.55,b,y+.36)
    # kasni
    K=figura(24.15,18.62,80,0,'bokovi',**osoba(8,dob=.5,tez=.72),cvor='kasni');figura(28.15,16.95,0,0,'sjedi',**osoba(21)) if False else None
    natpis('kasni',22.25,19.35,rz=40,stalak=True);sudar(22.25,19.35,.13);natpis('snima',28.75,18.6,rz=110,stalak=True);sudar(28.75,18.6,.13);natpis('pljesak',28.75,16.7,rz=110,stalak=True);sudar(28.75,16.7,.13);natpis('koncert',24.6,20.35,rz=0,stalak=True) if False else None
    natpis('koncert',20.1,19.1,1.5,90,.5)
    zidna('partitura',20.1,17.1,1.75,1.0,1.35,90,deb=.05,okvir='zlato',nu=4,nv=5);[kutija('zlato',20.14,17.1+s*.56,1.75,.09,.1,1.55,rub=.03) for s in(-1,1)];[kutija('zlato',20.14,17.1,1.75+s*.73,.09,1.2,.1,rub=.03) for s in(-1,1)];natpis('partitura',20.1,16.05,1.42,90,.42)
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
    o=okretno('caša',[(0,0),(.028,0),(.036,.11),(.033,.11),(.025,.008),(0,.008)],31.1,17.6,1.5,20,ry=90);natpis('zid',31.1,18.35,1.42,90,.42);zidna('strelica',31.1,17.6,1.9,.34,.24,90,deb=.004,nu=2,nv=2)
    # lift
    X0,X1,Y0,Y1=34.15,35.9,16.5,18.3
    for a in[(X0,Y0-.1,X1,Y0),(X0,Y1,X1,Y1+.1)]:kutija0('okeruljeno',a[0],a[1],0,a[2],a[3],3.6,rub=0)
    kutija0('okeruljeno',X0,Y0,2.25,X0+.1,Y1,3.6,rub=0);kutija0('okeruljeno',X0,Y0,0,X0+.1,Y0+.42,2.25,rub=0);kutija0('okeruljeno',X0,Y1-.42,0,X0+.1,Y1,2.25,rub=0);kutija0('celik',X0-.01,Y0+.36,0,X0+.11,Y0+.42,2.3,rub=.004);kutija0('celik',X0-.01,Y1-.42,0,X0+.11,Y1-.36,2.3,rub=.004);kutija0('celik',X0-.01,Y0+.36,2.25,X0+.11,Y1-.36,2.32,rub=.004)
    ploha('linoleum',(X0,Y0,.012),(X1-X0,0,0),(0,Y1-Y0,0));kutija0('celik',X1-.03,Y0,0,X1,Y1,2.3,rub=0);kutija0('hrast',X0+.1,Y0,0,X1,Y0+.02,2.3,rub=0);kutija0('hrast',X0+.1,Y1-.02,0,X1,Y1,2.3,rub=0);kutija0('bijelo',X0+.1,Y0,2.3,X1,Y1,2.34,rub=0)
    cijev('celik',[(X1-.07,Y0+.2,.95),(X1-.07,Y1-.2,.95)],.015,8);svijetli('#fff3dc',3.5,(34.6,17.65,2.295),(.8,0,0),(0,-.5,0));povrsina((35.0,17.4,2.27),(35.0,17.4,0),46,.8,.5,'t')
    for s,n in((-1,'vl'),(1,'vd')):kutija('celik',X0+.05,17.4+s*.72,1.12,.03,.48,2.22,rub=.004,cvor=n,pivot=(X0+.05,17.4+s*.72,0),vrsta='vx')
    for i,(x,y,r,p,o) in enumerate([(35.55,16.85,-70,'stoji',4),(35.6,17.45,-90,'prekrizene',3),(35.5,17.98,-110,'mobitel',9)]):K=figura(x,y,r,0.01,p,cvor=f'li{i}',**osoba(o));sudar(x,y,.19,cvor=f'li{i}')
    for a in[(X0,Y0-.1,X1,Y0+.02),(X0,Y1-.02,X1,Y1+.1),(X0,Y0,X0+.1,Y0+.42),(X0,Y1-.42,X0+.1,Y1)]:sudar(*a)
    zidna('kat',34.14,17.4,2.55,.5,.24,270,deb=.03,nu=2,nv=1,cvor='kat');natpis('lift',34.15,16.15+.0,1.42,270,.3) if False else natpis('lift',34.05,16.0,rz=270,stalak=True);sudar(34.05,16.0,.13);okretno('celik',[(0,0),(.03,0),(.025,.015),(0,.016)],34.14,16.72,1.1,16,ry=-90)
    # hodnik
    for x,y,r in((35.5,21.5,0),(35.1,21.55,12),(34.75,21.5,-8)):model('cardboard_box_01',x,y,0,r,1.15,tri=2500)
    model('cardboard_box_01',35.3,21.5,.4,30,1,tri=2500);model('vintage_suitcase',34.9,20.95,0,-80,1,samo=['_01_'],tri=3000,sredi=True);model('rubber_boots',35.25,20.95,0,200,1,samo=['_dirty_l','_dirt_r'],tri=3000,sredi=True);model('rubber_boots',34.35,21.5,0,170,1,samo=['~_l','boots_l','boots_r'],bez=['dirt'],tri=3000,sredi=True);model('potted_plant_02',33.7,21.5,0,70,1.15,tri=6000,bez=['dirt']);sudar(33.4,21.2,36,22);sudar(34.5,20.7,36,21.3);model('plastic_monobloc_chair_01',35.45,19.0,0,-70,1,tri=3000);sudar(35.45,19.0,.3)
    natpis('hodnik',33.9,21.9,1.5,0,.4)
    natpis('sanducic',34.75,15.2,rz=-60,stalak=True);sudar(34.75,15.2,.13)
    # sandučići, bušilica
    for i in range(4):
        for j in range(3):kutija('tamnicelik',35.84,14.9+.0+i*.3+.35,1.1+j*.33,.1,.28,.31,rub=.01);kutija('plasticna',35.785,15.25+i*.3,1.19+j*.33,.006,.18,.02,rub=0)
    for i,(y,z) in enumerate(((14.0,1.6),(14.25,1.72),(14.1,1.38),(14.45,1.52),(13.85,1.45),(14.35,1.85),(13.75,1.75),(14.5,1.3))):okretno('crno',[(0,0),(.011,0),(0,.002)],35.895,y,z,10,ry=-90);okretno('beton',[(.011,0),(.02+.006*(i%3),.001),(.017,.003)],35.895,y,z,9,ry=-90)
    model('Drill_01',35.62,14.15,1.47,180,1.3,cvor='busilica',pivot=(35.62,14.15,1.55));natpis('nedjelja',35.9,13.45,1.35,270,.4)
    for i in range(3):kutija('mramor',32.0+i*.0,21.7-.14*0,.08+i*.16,1.5,.5-.0,.16,rub=.01) if False else None
    for y in(14.6,19.6):svijetli('#ffedd0',3,(33.2,y-.3,3.585),(.3,0,0),(0,-.0,0)) if False else svjetlotijelo('#ffedd0',3.2,[(0,-.1),(.13,-.08),(.17,0),(0,0)],33.0,y,3.58,20);tocka((33.0,y,3.35),105,.15,'t')
    tocka((32.6,17.3,3.3),70,.15,'t');snop((32.9,17.6,3.4),(31.1,17.6,1.6),60,34,'t',tijelo=False);snop((34.0,14.8,3.4),(35.8,14.3,1.5),55,40,'t',tijelo=False)
    model('wall_clock',31.11,14.3,2.1,90,1.1,tri=2000) if False else None
M['caša']=dict(b='#dfe9ec',h=.05)
JELA=[]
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
        okretno('caša',[(0,0),(.03,0),(.03,.004),(.004,.01),(.004,.07),(.03,.1),(.034,.15),(.031,.19),(.029,.19),(.032,.15),(.028,.103),(0,.085)],x+.16*s,y+.16*s,.767,18)
        # jelo
        if i==0:okretno('porculan',[(0,0),(.04,0),(.085,.055),(.08,.055),(.0,.03)],x,y,z,24);okretno('juha',[(0,.046),(.073,.047)],x,y,z,20);[cijev('papir',[(x-.05+.02*q,y-.03+.01*q,z+.05),(x-.02+.012*q,y+.02*math.sin(q),z+.06),(x+.03,y+.03-.014*q,z+.05)],.0035,5,glat=5) for q in range(6)]
        elif i==1:model('tea_set_01',x,y,z,20,1,samo=['cup_small_01'],tri=1500,sredi=True)
        elif i==2:[okretno('papir',[(0,0),(.05,.004),(.045,.016),(0,.022)],x+a,y+b,z,14) for a,b in((0,0),(.05,.04),(-.05,.03))];okretno('juha',[(0,.03),(.03,.03),(.035,.01)],x-.02,y-.05,z,12)
        elif i==3:okretno('filtar',[(0,.03),(.02,.022),(.028,0)],x+.05,y+.03,z,12)
        elif i==4:model('croissant',x-.14*s,y-.17*s,.768,30,.8,tri=900)
        elif i==5:[okretno('mesing',[(0,0),(.012,0),(.012,.0025),(0,.0025)],x+a,y+b,z+.001*q,14) for q,(a,b) in enumerate(((0,0),(.03,.01),(-.02,.03)))]
        elif i==6:okretno('hrast',[(0,0),(.1,0),(.105,.012),(.095,.014),(0,.01)],x,y,z,26);okretno('crveno',[(0,.0165),(.088,.0155)],x,y,z,22);[okretno('juha',[(0,.022),(.016,.019),(.019,.014)],x+a,y+b,z,9) for a,b in((.04,.02),(-.03,.05),(-.05,-.03),(.02,-.05))];okretno('crveno',[(0,0),(.022,0),(.024,.09),(.008,.12),(.006,.15),(0,.15)],x+.02,y-.18*s*-1+.0,.768,14)
        elif i==7:model('tea_set_01',x,y,z,80,1,samo=['cup_small_02'],tri=1500,sredi=True);okretno('papir',[(0,.066),(.03,.064),(.036,.058)],x,y,z,14)
        elif i==8:model('strawberry_chocolate_cake',x,y,z,0,.62,tri=3500)
        elif i==9:model('carrot_cake' if False else 'food_apple_01',x-.02,y+.02,z,0,.8,tri=900);kutija('plasticna',x-.2*s,y-.02,.773,.075,.155,.008,r+8,rub=.002,vrsta='vx');svijetli('#cfe3ff',1.6,(x-.2*s-.03,y-.09,.7785),(.06,.008,0),(-.0,.13,0))
        # kartica: dvije strane
        c=(x+.0,y-.3*s+.0 if False else y+.27*s*1.0,.0);yy=y-.245*s;n=f'k{i}'
        a=D(r);u=Vector((math.cos(a),math.sin(a),0));nn=Vector((math.sin(a),-math.cos(a),0));ng=Vector((0,0,1))*.94-nn*.34;ng.normalize();p=Vector((x,y+.245*s,.772))+ng*.0;w,h=.3,.2;q=p-u*w/2+nn*.0
        ploha(None,q,u*w,ng*h,'vx',2,2,slika=f'g/{i}a',cvor=n,pivot=(p.x,p.y,p.z+.1));ploha(None,q+u*w-nn*.004,-u*w,ng*h,'vx',2,2,slika=f'g/{i}b',cvor=n,pivot=(p.x,p.y,p.z+.1));JELA.append((x,y,r))
    for x in(32.1,33.5):okretno('caša',[(0,0),(.034,0),(.037,.004),(.041,.15),(.038,.15),(.034,.01),(0,.01)],x,10.2,.767,24);okretno('juha',[(0,.011),(.0335,.011),(.0365,.112),(0,.112)],x,10.2,.767,24);okretno('papir',[(0,.112),(.0368,.112),(.0375,.132),(.02,.139),(0,.14)],x,10.2,.767,24) # pivo
    model('wine_bottles_01',32.8,10.2,.767,0,1,samo=['burgundy'],tri=2000,sredi=True);model('tea_set_01',32.45,10.22,.767,30,1.2,samo=['teapot'],tri=3000,sredi=True)
    # obitelj sjedi na istočnoj strani
    for i,(x,y,r,o,p) in enumerate([(35.05,9.95,270,dict(spol=0,dob=.9,tez=.72,kosa='bob02',odj=['female_casualsuit02','shoes04']),'s_prica'),(35.05,10.65,270,dict(spol=1,dob=.85,tez=.7,kosa=None,odj=['male_casualsuit02','shoes02']),'sjedi'),(33.9,11.5,180+180,dict(spol=0,dob=.62,tez=.68,kosa='bob01',odj=['female_elegantsuit01','shoes03']),'s_prekrizi'),(32.9,11.5,360,dict(spol=0,dob=.38,tez=.45,kosa='ponytail01',odj=['female_casualsuit01','shoes01']),'s_mobitel')]):
        model('dining_chair_02',x,y,0,r,1,tri=3500);K=figura(x+(-.02 if r==270 else 0),y-(.02 if r!=270 else 0),r,.03,p,cvor=f'ob{i}',**o);sudar(x-.28,y-.28,x+.28,y+.28);K and p=='s_mobitel' and mobitel(K)
    natpis('stol',30.6,8.75,rz=-40,stalak=True);sudar(30.6,8.75,.13);natpis('rucak',35.9,9.0,1.42,270,.42)
    # švedski stol
    kutija0('platno',28.15,10.3,.0,29.0,12.3,.9,rub=.012);sudar(28.1,10.25,29.05,12.35);okretno('porculan',[(0,.004),(.08,.004),(.15,.022),(.155,.026),(.145,.02),(.08,.008),(0,.008)],28.55,11.3,.9,30)
    g=random.Random(2);z=.93
    for lay,n in enumerate((5,4,3,2)):
        for i in range(n):a=2*PI*i/n+lay*.6;r=(.085,.065,.045,.03)[lay];model('croissant',28.55+r*math.cos(a),11.3+r*math.sin(a),z,g.uniform(0,360),.95,tri=700,ry=g.uniform(-14,14))
        z+=.05
    for i in range(3):okretno('porculan',[(0,.0),(.12,0),(.16,.02),(.155,.024),(.11,.006),(0,.006)],28.5,10.75,.9+i*.012,26)
    okretno('celik',[(0,0),(.16,0),(.17,.1),(.0,.1)],28.5,11.95,.9,26);okretno('celik',[(.165,.1),(.15,.17),(.08,.22),(0,.235)],28.5,11.95,.9,26);natpis('svedski',28.1,9.62,1.42,90,.38);model('boombox',28.45,9.1,0,0,1) if False else None
    for y,w in((8.3,.9),):zidna('tanjur_plakat',28.1,y,1.7,.9,1.2,90,deb=.03,okvir='zlato',nu=3,nv=4)
    natpis('mrtva',28.1,9.05,1.42,90,.36);zidna('seljacina',28.1,11.3,2.5,3.1,.72,90,deb=0,nu=2,nv=1,cvor='neon2');povrsina((28.22,11.3,2.5),(30.2,11.3,1.6),95,2.9,.5,(1,.16,.06));natpis('seljacina',28.1,12.64,1.42,90,.38);foto(30.6,11.9)
    # svjetla
    for x in(31.9,33.7):model('Chandelier_02',x,10.2,2.45,0,1,tri=7000);tocka((x,10.2,2.35),60,.22,'t');[svjetlotijelo('#ffdca6',3,[(0,-.045),(.035,0),(0,.045)],x+.27*math.cos(a),10.2+.27*math.sin(a),2.86,8) for a in(0,1.05,2.1,3.14,4.19,5.24)]
    snop((29.9,11.3,3.2),(28.5,11.3,.9),70,44,'t');snop((30.0,8.4,3.2),(28.1,8.5,1.6),60,46,'t');snop((34.2,8.6,3.2),(35.9,9.0,1.4),34,30,'t');snop((31.8,8.5,3.2),(32.4,9.8,.8),60,60,'n');snop((32.4,12.4,3.2),(33,11,.8),60,60,'n')
def ured():
    ljuska('S','linoleum','uredzeleno',letvica='tamnicelik',zidovi={'E':'okeruljeno'});znak('R',28.1,1.7,2.62,90)
    traka([(34.8,7),(34.5,5.4),(33.4,4.4),(33.3,2.8),(31.6,2.3),(30.2,2.2),(29.0,1.7),(28,1.7)])
    # šalter: staklo, službenica
    y=.95;kutija0('hrast',30.9,.1,0,33.7,1.05,1.0,rub=.01) if False else kutija0('hrast',30.9,.85,0,33.7,1.1,1.05,rub=.01);kutija0('orah',30.8,.75,1.05,33.8,1.2,1.1,rub=.01);sudar(30.7,.1,33.9,1.22)
    for x in(30.9,32.0,32.6,33.7):kutija('tamnicelik',x,.95,1.85,.05,.05,1.5,rub=.005)
    kutija('tamnicelik',32.3,.95,2.6,2.85,.07,.08);kutija0('uredzeleno',30.85,.1,2.64,33.75,1.0,3.4,rub=0);kutija0('uredzeleno',30.8,.1,0,30.9,1.0,3.4,rub=0);kutija0('uredzeleno',33.7,.1,0,33.8,1.0,3.4,rub=0)
    for a,b in((30.92,31.98),(32.62,33.68)):kutija('staklo',(a+b)/2,.95,1.85,b-a,.012,1.45,rub=0,vrsta='vx')
    zidna('salterznak',32.3,1.01,2.95,1.7,.34,180,deb=.03,nu=4,nv=1);zidna('pauza',31.45,.97,1.9,.34,.24,180,deb=.004,nu=2,nv=2);zidna('sutra',33.15,.97,1.7,.3,.4,180,deb=.004,nu=2,nv=2)
    K=figura(32.3,.42,180,.05,'s_prekrizi' if False else 'casa',spol=0,dob=.7,tez=.66,kosa='bob01',odj=['female_elegantsuit01','shoes03'],cvor='sluz');
    if K:c=K['hand_r_vrh'];okretno('crveno',[(0,0),(.035,0),(.038,.09),(.034,.09),(.03,.01),(0,.01)],c.x,c.y+.03,c.z-.03,16,cvor='sluz',pivot=(32.3,.42,.05))
    model('potted_plant_04',33.3,1.0,1.1,0,1.3,tri=2500);kutija('papir',31.3,1.0,1.115,.22,.3,.03,12,vrsta='vx');natpis('salter',34.2,.75+.35,rz=150 if False else 180,stalak=True) if False else natpis('salter',30.62,1.55,rz=205,stalak=True);sudar(30.62,1.55,.13)
    # čekaonica
    kutija('plasticna',35.86,4.7,2.2,.08,.95,.5);svijetli('#ff3a20',1,(35.815,5.12,1.99),(0,-.84,0),(0,0,.42),cvor='zaslon417');
    for i,yy in enumerate((6.35,5.65,4.95,4.25)):
        T=TR(35.4,yy,0,-90);n0=len(SVE);kutija('plavo',0,0,.45,.46,.44,.04,rub=.018);kutija('plavo',0,.22,.75,.46,.04,.4,rub=.018,rx=-9);cijev('celik',[(-.2,-.15,0),(-.2,-.15,.43),(-.2,.2,.43),(-.2,.24,0)],.012,8);cijev('celik',[(.2,-.15,0),(.2,-.15,.43),(.2,.2,.43),(.2,.24,0)],.012,8)
        for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
    sudar(35.05,3.9,35.95,6.7);figura(35.42,4.95,270,.0,'s_spava',spol=1,dob=.99,tez=.45,vis=.42,kosa='short04',odj=['male_elegantsuit01','shoes02']);figura(35.42,6.35,270,.0,'s_mobitel',**osoba(6)) ;natpis('cekaonica',35.9,3.45,1.42,270,.42);model('potted_plant_02',31.5,6.5,0,30,1.1,tri=7000,bez=['dirt']);sudar(31.5,6.5,.3);kutija('hrast',32.75,6.45,1.0,.95,.5,.04,rub=.006);[kutija('tamnicelik',32.75+q,6.5,.5,.05,.4,1.0,rub=.004) for q in(-.42,.42)];sudar(32.25,6.2,33.25,6.8);ploha(None,(32.55,6.28,1.024),(.24,0,0),(0,.33,0),'vx',2,2,slika='obrazac');cijev('mesing',[(33.05,6.6,1.03),(33.0,6.5,1.03),(33.08,6.42,1.03),(32.95,6.38,1.03)],.003,5,glat=5);cijev('plavo',[(32.95,6.38,1.03),(32.88,6.5,1.035)],.006,8);natpis('obrazac',32.75,6.9,1.5,0,.42)
    # telefon
    kutija('orah',35.86,2.3,1.5,.08,.5,.8,rub=.015);kutija('crveno',35.74,2.3,1.42,.16,.26,.24,rub=.03);okretno('zlato',[(0,0),(.075,0),(.07,.012),(0,.014)],35.66,2.3,1.42,20,ry=-90)
    cijev('crveno',[(35.72,2.16,1.63),(35.7,2.2,1.67),(35.7,2.4,1.67),(35.72,2.44,1.63)],.02,12,cvor='slusalica',pivot=(35.71,2.3,1.65),glat=3);[okretno('crveno',[(0,-.03),(.036,-.03),(.04,0),(.02,.03),(0,.03)],35.72,yy,1.62,16,cvor='slusalica',pivot=(35.71,2.3,1.65)) for yy in(2.16,2.44)];cijev('crveno',[(35.74,2.42,1.32),(35.72,2.5,1.1),(35.72,2.52,.95),(35.73,2.45,1.05),(35.74,2.38,1.3)],.006,6,glat=6)
    natpis('veza',35.9,1.45,1.42,270,.42)
    # kuverta
    kutija('crno',30.4,6.1,.5,.5,.5,1.0,rub=.01);kutija('crno',30.4,6.1,1.02,.54,.54,.05,rub=.006);sudar(30.1,5.8,30.7,6.9);T=TR(30.4,6.1,1.16,0,-58);me=kutija('plavaku',30.4,6.1,1.14,.24,.13,.014,14,rub=.004,vrsta='vx',rx=24);kutija('mesing',30.4,6.12,1.08,.06,.05,.07,rub=.01)
    for a in((30.15,5.85),(30.65,5.85),(30.15,6.35),(30.65,6.35)):kutija('staklorub',a[0],a[1],1.26,.008,.008,.44,rub=0,vrsta='vx')
    kutija('staklo',30.4,6.1,1.26,.5,.5,.44,rub=0,vrsta='vx');natpis('kuverta',30.95,6.5,rz=-25,stalak=True) if False else natpis('kuverta',29.6,6.9,1.42,0,.42)
    # postolje
    kutija('mramor',28.95,4.2,.12,1.4,1.4,.24,rub=.01);kutija('mramor',28.95,4.2,.3,1.15,1.15,.14,rub=.01);kutija('mramor',28.95,4.2,.78,.85,.85,.85,rub=.01);kutija('mramor',28.95,4.2,1.26,1.0,1.0,.12,rub=.02);sudar(28.25,3.5,29.65,4.9);zidna('ploca',29.375,4.2,.82,.56,.34,90,deb=.01,okvir='mesing',nu=3,nv=2);cijev('mesing',[(29.9,3.2,0),(29.9,3.2,.95)],.02,10);sudar(29.9,3.2,.08) if False else None
    natpis('postolje',28.1,5.6,1.42,90,.42)
    for i in range(3):kutija('crno',29.78,4.2+.0,.06+i*.0,.0001,.0001,.0001) if False else None
    foto(31.1,4.6)
    for x,yy in((30.3,3.6),(33.2,3.6),(32.0,5.6),(34.8,5.0)):svijetli('#f4f8ff',2.4,(x-.6,yy+.16,3.385),(1.2,0,0),(0,-.32,0));povrsina((x,yy,3.34),(x,yy,0),52,1.2,.3,'h')
    snop((30.4,4.4,3.2),(30.4,6.1,1.15),70,26,'t');snop((30.6,3.8,3.2),(28.95,4.2,1.2),80,36,'t');snop((34.3,2.6,3.2),(35.8,2.3,1.5),40,30,'t');snop((32.3,2.4,3.2),(32.3,.5,1.4),45,40,'t',tijelo=False);tocka((32.3,.5,2.45),14,.1,'n')
M['staklo']=dict(b='#dfeaea',h=.03);M['staklorub']=dict(b='#9fb3b0',h=.2);M['plavaku']=dict(b='#3f78c9',h=.7)
