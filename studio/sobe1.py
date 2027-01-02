# Predvorje, Ulica, Tramvaj
from alat import *
M['zlatosjaj']=dict(b='#e0a93f',h=.14,m=1);M['filtar']=dict(b='#cf8638',h=.85);M['filtar2']=dict(b='#ecc07a',h=.85);M['ugljen']=dict(b='#141211',h=1);M['nagorjelo']=dict(b='#6b4424',h=1);M['pepeo2']=dict(b='#8d8983',h=1);M['vlakno']=dict(b='#efe2c4',h=1);M['vlakno2']=dict(b='#d3a862',h=1);M['vlakno3']=dict(b='#8a5a26',h=1);M['duhan']=dict(b='#6b3f1a',h=.95)
def mobitel(K,ruka='hand_r',gleda=None,cvor=None,sv=True,jak=2.2,papir=False,s=1,lez=False):
    """Mobitel u ruci; gleda = točka prema kojoj je okrenut zaslon"""
    c=(K[ruka]+K[ruka+'_vrh'])/2+(K[ruka+'_vrh']-K[ruka])*.35;g=Vector(gleda) if gleda is not None else K['head_vrh']*.5+K['head']*.5;n=(g-c).normalized();u=Vector((0,0,1)).cross(n).normalized();v=n.cross(u);c=c+n*.02
    T=Matrix((u,v,n)).transposed().to_4x4();T.translation=c;me=bpy.data.meshes.new('mob');bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=((.155*s,.075*s,.009) if lez else (.075*s,.155*s,.009)),verts=bm.verts);bm.to_mesh(me);bm.free();me.update();boxuv(me,1);dodaj(me,materijal('plasticna'),'vx','mob',T=T)
    if papir:me.transform(Matrix.Diagonal((2.8,1.92,.3,1)));me.materials.clear();me.materials.append(materijal('papir'));return c
    a,b=(.144,.068) if lez else (.068,.144)
    if sv:svijetli('#cfe3ff',jak,c+n*.0052-u*a/2*s-v*b/2*s,u*a*s,v*b*s,cvor=cvor,pivot=c)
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
    kutija('bijelo',x+st*.045,y,z,.04,.05,h)  # dvokrilno, bez vodoravne prečke
def drek(x,y,z=0,s=1,rz=0,mat='bronca',cvor=None,N=150,st=12):
    bm=bmesh.new();T=[]
    for i in range(N+1):
        t=i/N;a=t*2*PI*2.7;r=.062*(1-t)**.72;T.append(Vector((r*math.cos(a),r*math.sin(a),.02+.088*t**1.05)))
    o=cijev(mat,T,lambda t:max(.003,.0235*(1-t**3.2)**.5*(1+.07*math.sin(t*70))*(1-max(0,1-t/.034)**2)**.5),st,cvor=cvor,pivot=(x,y,z));o.matrix_world=TR(x,y,z,rz,0,0,s);return o
def zlatnidrek(x,y,z,s,rz=0):
    """Veliki: četiri kata koji se sužavaju i zavijen šiljak na vrhu"""
    K=[(0,.050,.026,.012),(.05,.060,.027,.027),(.34,.053,.028,.028),(.46,.042,.053,.025),(.66,.032,.064,.0225),(.76,.021,.087,.0185),(.89,.012,.101,.0135),(.95,.007,.117,.0095),(1,.010,.133,.002)]
    def u(t,j):
        for a,b in zip(K,K[1:]):
            if t<=b[0]:q=(t-a[0])/(b[0]-a[0]);q=q*q*(3-2*q);return a[j]+(b[j]-a[j])*q
        return K[-1][j]
    N=200;T=[Vector((u(i/N,1)*math.cos(2*PI*3.25*i/N),u(i/N,1)*math.sin(2*PI*3.25*i/N),u(i/N,2))) for i in range(N+1)]
    o=cijev('zlatosjaj',T,lambda t:u(t,3)*(1+.035*math.sin(t*61)),18);o.matrix_world=TR(x,y,z,rz,0,0,s);return o
def pas(x,y,z,rz,s,vlasnik=None):
    """Pas u čučnju (pas.py); uzica ide od ogrlice do ruke vlasnika"""
    q=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pas.npz'));T=TR(x,y,z,rz,0,0,s);mreza('gips',q['v'].tolist(),q['f'].tolist(),True,T=T)
    def kugla(c,r,mat):
        vs=[];fs=[];n,m=14,9
        for i in range(m+1):
            for j in range(n):a=PI*i/m;b=2*PI*j/n;vs.append((c[0]+r*math.sin(a)*math.cos(b),c[1]+r*math.sin(a)*math.sin(b),c[2]+r*math.cos(a)))
        for i in range(m):
            for j in range(n):fs.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
        mreza(mat,vs,fs,True,T=T)
    kugla(q['nos'],.0165,'plasticna');[kugla(c,.0095,'plasticna') for c in q['oci']]
    c=Vector(q['vrat']);n=Vector(q['vratn']).normalized();a=Vector((0,1,0));b=n.cross(a);R=.0625;o=cijev('crveno',[c+a*R*math.cos(2*PI*i/32)+b*R*1.02*math.sin(2*PI*i/32) for i in range(33)],.0085,8);o.matrix_world=T
    if vlasnik is not None:
        p=T@(c+b*(-R if b.x>0 else R));L=[p+(vlasnik-p)*t+Vector((0,0,-.34*4*t*(1-t)*(1-.25*t))) for t in(0,.12,.28,.45,.62,.8,.92,1)];cijev('crveno',L,.0075,8,glat=5);cijev('crveno',[vlasnik+Vector((.045*math.cos(2*PI*i/16)*.6,.03*math.cos(2*PI*i/16),-.02+.06*math.sin(2*PI*i/16))) for i in range(17)],.007,7)
def cik(x,y,z):
    """Ugašen čik: dno zgnječeno u harmoniku i nagorjelo, filtar gore, nagnut"""
    from mathutils import noise
    n=112;r0=.3;L=Vector((-.8,.5,0)).normalized();B=[(0,0,0),(.07,.17,.03),(-.075,.34,.05),(.07,.51,.07),(.0,.68,.12)]  # pomak lijevo-desno, visina, nagib
    bok=Vector((L.y,-L.x,0));P=[];V=[]
    for i in range(46):
        t=i/45*4;k=min(3,int(t));f=t-k;a,b=B[k],B[k+1];P.append(L*(a[0]+(b[0]-a[0])*f+a[2]+(b[2]-a[2])*f)+Vector((0,0,a[1]+(b[1]-a[1])*f)));V.append(1-max(0,(t-2.9)/1.1)**2)
    nag=D(25);os_=L*math.sin(nag)+Vector((0,0,1))*math.cos(nag);p0=P[-1]
    for i in range(1,48):P.append(p0+os_*(1.02*i/47));V.append(max(0,.16*(1-i/9)))
    vs=[];I1,I2=13,15
    def os(h):  # os zgnječenog dijela na visini h
        k=max(0,min(3,next((q-1 for q in range(1,5) if h<=B[q][1]),3)));a,b=B[k],B[k+1];f=(h-a[1])/(b[1]-a[1]);f2=f*f*(3-2*f);return L*(a[0]+(b[0]-a[0])*f2+a[2]+(b[2]-a[2])*f)+Vector((0,0,h))
    def rub_(a):
        ca,sa=math.cos(a),math.sin(a);zz=noise.noise(Vector((ca*2.4,sa*2.4,3)));q=noise.noise(Vector((ca*8,sa*8,1)));o=noise.noise(Vector((ca*24,sa*24,6)));g=.25+.13*zz+.03*q;c=g+.03*q+.022*o;return c,c+.022+.02*abs(noise.noise(Vector((ca*12,sa*12,9)))),g
    for i,(c0,v) in enumerate(zip(P,V)):
        q=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();w=min(1,max(0,(i-34)/12));d=(Vector((0,0,1))*(1-w)+os_*w).normalized();e=(L-d*L.dot(d)).normalized();g=d.cross(e)
        for j in range(n):
            a=2*PI*j/n;c=c0;h=c.z
            if i<46:
                c1,c2,gl=rub_(a);t1=i/I1;t2=(i-I2)/(45-I2);h=gl*t1+(c1-gl)*t1**6 if i<=I1 else c1+(c2-c1)*(i-I1)/(I2-I1) if i<=I2 else gl+.03+(.65-gl)*t2+(c2-gl-.03)*(1-t2)**9;hn=gl*t1 if i<=I1 else gl+.03*(i-I1)/(I2-I1) if i<=I2 else gl+.03+(.65-gl)*t2;c=os(h);v=1-max(0,(h-.5)/.18)**2
            hn=hn if i<46 else h;tr=abs(((hn*7.2+.2*math.sin(a+.6)+.13*math.sin(2*a+1.9)+.05*math.sin(5*a))%1)-.5)*2;siri=1+.32*max(0,1-h/.3)**1.5
            r=r0*(1+v*(siri-1)+v*(-.2+.42*tr**1.4)+v*.05*noise.noise(Vector((math.cos(a)*2.6,math.sin(a)*2.6,hn*9)))*2+.004*noise.noise(Vector((math.cos(a)*9,math.sin(a)*9,h*14))))
            p=c+(e*math.cos(a)*(1-.1*v)+g*math.sin(a))*r;p.z=max(.006,p.z);vs.append(p)
    F={};nf=len(P)-1;gr=62
    for i in range(nf):
        for j in range(n):
            a=2*PI*(j+.5)/n;h=vs[i*n+j].z
            m='filtar' if i>=gr+2 else 'zlato' if i>=gr else 'papir' if i>=I2 else 'nagorjelo' if i>=I1 else 'ugljen' if noise.noise(Vector((a*3,h*26,8)))<.3 else 'pepeo'
            F.setdefault(m,[]).append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    for m,fs in F.items():
        u=sorted({k for f in fs for k in f});id={k:a for a,k in enumerate(u)};me=mreza(m,[vs[k] for k in u],[tuple(id[k] for k in f) for f in fs],True,T=TR(x,y,z))
    # svijetle pjege na filtru, kao pluto
    g_=random.Random(5);e=(L-os_*L.dot(os_)).normalized();g=os_.cross(e);s0=1.02*(gr+3-45)/47;vv=[];ff=[]
    for _ in range(150):
        a0=g_.random()*2*PI;t0=s0+.02+g_.random()*(1.02-s0-.045);l=.008+.021*g_.random()**1.6;w=l*(.35+.35*g_.random());k=g_.random()*PI;o=len(vv)
        for m in range(9):
            b=2*PI*m/9;u_=l*math.cos(b)*(.8+.4*g_.random());y_=w*math.sin(b)*(.8+.4*g_.random());x_,y_=u_*math.cos(k)-y_*math.sin(k),u_*math.sin(k)+y_*math.cos(k);a=a0+x_/r0;vv.append(p0+os_*min(1.015,t0+y_)+(e*math.cos(a)+g*math.sin(a))*(r0*1.0045))
        ff.append(tuple(range(o,o+9)))
    mreza('filtar2',vv,ff,True,T=TR(x,y,z))
    # kraj filtra: vlakna i mrlja od dima
    c=P[-1];e=(L-os_*L.dot(os_)).normalized();g=os_.cross(e);R=[1.0,.97,.72,.46,.2,0];W=[vs[nf*n+j] for j in range(n)]
    for a,b,m in((0,1,'filtar'),(1,2,'vlakno'),(2,3,'vlakno2'),(3,5,'vlakno3')):
        vv=[];ff=[];S_=R[a:b+1]
        for k in S_:
            for j in range(n):
                q=c+(W[j]-c)*k*(1+(0 if k>.96 or k==0 else .05*math.sin(j*.9)+.04*math.sin(j*.35)));vv.append(q-os_*(0 if k>.96 else .006)+os_*.006*noise.noise(Vector((q.x*30,q.y*30,2)))*(k<.96))
        for k in range(len(S_)-1):
            for j in range(n):ff.append((k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j))
        mreza(m,vv,ff,True,T=TR(x,y,z))
    # žar u naborima, pepeo i mrvice duhana
    svjetlotijelo('#ff4a12',9,[(.3,0),(.312,.05),(.3,.1)],x,y,z+.035,40,cvor='zar');svjetlotijelo('#ff6a1a',7,[(.262,0),(.27,.035),(.262,.07)],x,y,z+.2,40,cvor='zar')
    vv=[(0,0,.05)];ff=[];K=16
    for k in range(1,K+1):
        for j in range(72):a=2*PI*j/72;o=.62*(1+.22*noise.noise(Vector((math.cos(a)*1.5,math.sin(a)*1.5,7))));q=k/K;vv.append((o*q*math.cos(a),o*q*math.sin(a),max(.001,.05*(1-q**3)+.016*noise.noise(Vector((o*q*math.cos(a)*13,o*q*math.sin(a)*13,1)))*(1-q**4))))
    ff=[(0,1+j,1+(j+1)%72) for j in range(72)]+[(1+k*72+j,1+(k+1)*72+j,1+(k+1)*72+(j+1)%72,1+k*72+(j+1)%72) for k in range(K-1) for j in range(72)];mreza('pepeo2',vv,ff,True,T=TR(x,y,z))
    g=random.Random(9)
    for i in range(46):
        a=g.random()*2*PI;q=.36+g.random()*.36;c=Vector((x+q*math.cos(a),y+q*math.sin(a),z+.035+.02*g.random()));b=g.random()*6.28;l=.05+.08*g.random();d=Vector((math.cos(b),math.sin(b),.1*g.random()));cijev('duhan',[c-d*l/2,c+Vector((0,0,.02*g.random()))+Vector((-d.y,d.x,0))*.015,c+d*l/2],.0065,5)
M['postzelena']=dict(b='#0a7a35',h=.42);M['posttamna']=dict(b='#06501f',h=.5);M['vrecanar']=dict(b='#ff7a1c',h=.34);M['vrecanar2']=dict(b='#ff9440',h=.34)
def postaja(x,y,rz):
    """Velika postaja s vrećicama za pse: ploča iznad glave, ispod nje kutija iz koje visi cijela traka netaknutih vrećica"""
    from mathutils import noise
    a=D(rz);n=Vector((math.sin(a),-math.cos(a),0));u=Vector((math.cos(a),math.sin(a),0));P=Vector((x,y,0));R=lambda p,q,z:tuple(P+n*p+u*q+Vector((0,0,z)))
    valjak('zeljezo',x,y,0,.13,.016,24);cijev('postzelena',[R(0,0,0),R(0,0,1.66)],.026,14);zidna('vrecicepse',*R(.027,0,1.34),.44,.64,rz,deb=.02,okvir='posttamna')
    kutija('postzelena',*R(.1,0,.86),.3,.16,.24,rz,rub=.018,vrsta='vx');kutija('posttamna',*R(.1,0,.99),.32,.18,.022,rz,rub=.007,vrsta='vx');kutija('plasticna',*R(.175,0,.785),.22,.02,.035,rz,rub=.006,vrsta='vx')
    # traka: svaka vrećica je zaseban, malo naboran list; zadnja je odmotana i široka
    for q,(z0,z1,w0,w1,m) in enumerate(((.79,.66,.18,.18,'vrecanar'),(.656,.526,.18,.18,'vrecanar2'),(.522,.392,.18,.18,'vrecanar'),(.388,.24,.18,.2,'vrecanar2'))):
        N,K=14,8;vs=[];fs=[]
        for j in range(K+1):
            t=j/K;z=z0+(z1-z0)*t;w=w0+(w1-w0)*min(1,t*2.2)
            for i in range(N+1):
                k=i/N-.5;e=noise.noise(Vector((k*5+q*7,z*5,2)))*.008+math.sin(k*9+q)*.003*(1+t)+.005*math.sin(z*17);vs.append(R(.192+e+.02*t*(q==3),k*w+.006*math.sin(z*23+q),z))
        for j in range(K):
            for i in range(N):b=j*(N+1)+i;fs+=[(b,b+1,b+N+2,b+N+1),(b+N+1,b+N+2,b+1,b)]
        mreza(m,[tuple(v) for v in vs],[f for f in fs[1::2]],True);mreza(m,[tuple(Vector(v)-n*.004) for v in vs],[f for f in fs[::2]],True)
def drekmali(x,y,cvor):
    """Mali, u prirodnoj veličini: tri nepravilna komada, zašiljena i ispucana"""
    from mathutils import noise
    vs=[];fs=[]
    for k,(ax,ay,az,du,ku,kr,R) in enumerate([(-.015,-.03,0,.17,12,.35,.0225),(.02,.028,0,.145,-22,-.5,.021),(.005,.0,.031,.12,68,.6,.0185)]):
        n=56;m=18;b0=len(vs)
        for i in range(n+1):
            t=i/n;u=t-.5;a=D(ku)+kr*u*1.6;c=Vector((ax+math.cos(a)*u*du,ay+math.sin(a)*u*du,0));d=Vector((math.cos(a+kr*u*1.6),math.sin(a+kr*u*1.6),0));e=Vector((-d.y,d.x,0))
            r=R*max(.02,(1-abs(2*u)**(3.2 if u<0 else 1.7)))**.5*(1+.11*math.sin(t*23+k*2)+.05*math.sin(t*51+k))
            for j in range(m):
                f=2*PI*j/m;q=Vector((math.cos(f),math.sin(f)));p=c+e*q.x*r*1.08+Vector((0,0,az+R*.86+q.y*r*.9+az*.25*math.sin(t*3)));g=noise.noise(p*95+Vector((k*9,0,0)))*.0028+noise.noise(p*260)*.0011-max(0,noise.noise(Vector((t*19,f*.6,k*7)))-.18)*.008
                p+=(e*q.x+Vector((0,0,q.y)))*g;p.z=max(.002,p.z);vs.append(p*1.35)
        for i in range(n):
            for j in range(m):fs.append((b0+i*m+j,b0+i*m+(j+1)%m,b0+(i+1)*m+(j+1)%m,b0+(i+1)*m+j))
        fs.append(tuple(b0+j for j in range(m))[::-1]);fs.append(tuple(b0+n*m+j for j in range(m)))
    o=mreza('drekmali',vs,fs,True,cvor=cvor,pivot=(x,y,0),T=TR(x,y,.004,25));return o
def mekan(T,dim,sj,r=.05,cel=.03,puh=.02,ulegni=None,rupe=(),mat='tkanina',mrlja='tkaninamrlja',prag=.34):
    """Tapecirani komad: zaobljen, izgužvan, umrljan; kroz rupe se vidi spužva. rupe: [(točka, polumjer)] u mjerama komada"""
    from mathutils import noise
    off=Vector((sj*3.1,sj*1.7,sj*.9))
    def ljuska_(h,hrapavo,kome):
        V_={};P_=[];NN=[];F_=[]
        def tk(p,a,sg):
            k=tuple(round(c,5) for c in p)
            if k in V_:return V_[k]
            q=Vector([max(-(h[i]-r),min(h[i]-r,p[i])) for i in range(3)]);d=Vector(p)-q;ax=Vector((0,0,0));ax[a]=sg;n=d.normalized() if d.length>1e-6 else ax;w=q+n*r if d.length>1e-6 else Vector(p)
            b=puh*math.prod(1-(p[i]/h[i])**2 for i in range(3) if i!=a) if min(abs(p[i])/h[i] for i in range(3) if i!=a)<1 else 0
            w=w+n*(b+noise.noise(w*4.5+off)*.016+noise.noise(w*13+off)*.006+hrapavo*noise.noise(w*42+off)*.009)
            if ulegni:w.z+=ulegni(w)
            V_[k]=len(P_);P_.append(w);NN.append(n);return V_[k]
        for a in range(3):
            b,c=[i for i in range(3) if i!=a];nb,nc=[max(2,round(2*h[i]/cel)) for i in(b,c)]
            for sg in(-1,1):
                def pt(i,j):
                    p=[0,0,0];p[a]=sg*h[a];p[b]=-h[b]+2*h[b]*i/nb;p[c]=-h[c]+2*h[c]*j/nc;return tk(p,a,sg)
                for i in range(nb):
                    for j in range(nc):
                        f=(pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1));F_.append(f if (sg>0)==(a!=1) else f[::-1])
        return P_,NN,F_
    def rezi(P_,NN,F_,polje):
        """Zadrži dio plohe gdje je polje > 0; rub ide točno po nultoj crti"""
        v=[polje(p) for p in P_];nova={};P2=list(P_);N2=list(NN);rub=set();van=[]
        def sjec(i,j):
            k=(min(i,j),max(i,j))
            if k not in nova:
                t=v[k[0]]/(v[k[0]]-v[k[1]]);nova[k]=len(P2);P2.append(P_[k[0]].lerp(P_[k[1]],t));N2.append(NN[k[0]].lerp(NN[k[1]],t).normalized());rub.add(nova[k])
            return nova[k]
        for f in F_:
            g=[]
            for i,j in zip(f,f[1:]+f[:1]):
                if v[i]>0:g.append(i)
                if (v[i]>0)!=(v[j]>0):g.append(sjec(i,j))
            if len(g)>2:van.append(tuple(g))
        return P2,N2,van,rub
    h=[d/2 for d in dim];P_,NN,F_=ljuska_(h,0,0)
    ud=lambda c:min([(c-Vector(q)).length*(1+.5*noise.noise(c*13+off)+.22*noise.noise(c*37+off))/R for q,R in rupe] or [9])
    if rupe:
        P_,NN,F_,rub=rezi(P_,NN,F_,lambda c:ud(c)-1)
        for i in rub:q=P_[i];P_[i]=q+NN[i]*(.004+.02*abs(noise.noise(q*48+off)))+Vector((0,0,-.01*abs(noise.noise(q*27))))
    for m,zn in((mat,-1),(mrlja,1)):
        P2,_,fs,_=rezi(P_,NN,F_,lambda c:zn*(noise.noise(c*3.2+off*2)+.3*noise.noise(c*11+off)-prag)+1e-7)
        if fs:mreza(m,P2,fs,True,T=T)
    if rupe:
        P2,N2,F2=ljuska_([x-.022 for x in h],1.2,1);P2,_,fs,_=rezi(P2,N2,F2,lambda c:1.5-ud(c))
        if fs:mreza('spuzva',P2,fs,True,T=T)
def opruga(T,r=.035,vis=.2,zav=6):
    N=zav*12;cijev('hrdja',[T@Vector(((r*(1-.25*math.sin(PI*i/N)))*math.cos(i*PI/6),(r*(1-.25*math.sin(PI*i/N)))*math.sin(i*PI/6),vis*i/N)) for i in range(N+1)],.0032,6)
def olupina(x,y):
    """Kauč za glomazni otpad: bez noge, ulegnut, razderan, s oprugama; lijevo mjesto još je slobodno"""
    G=Matrix.Translation((x,y,0))@Euler((D(5.5),D(2.5),D(2)),'XYZ').to_matrix().to_4x4();t=lambda a,b,c,rx=0,ry=0,rz=0:G@TR(a,b,c,rz,rx,ry)
    mekan(t(0,0,.24),(.86,1.98,.2),1,.03,.035,.0,lambda w:-.07*math.exp(-((w.x-.05)**2+(w.y+.55)**2)/.05) if w.z>0 else 0,[((.1,.05,.1),.27),((.43,.62,-.02),.1)])
    # sjedala: lijevo ulegnuto i slobodno, srednjeg nema, desno skliznulo na pod
    mekan(t(.06,-.62,.375,-4,3,2),(.74,.6,.15),2,.055,.028,.02,lambda w:-.085*math.exp(-((w.x-.03)**2+w.y**2)/.035) if w.z>-.03 else -.03*math.exp(-(w.x**2+w.y**2)/.05),[((.34,.2,.02),.085)])
    mekan(Matrix.Translation((x+.66,y+.5,.3))@Euler((D(8),D(52),D(-14)),'XYZ').to_matrix().to_4x4(),(.72,.6,.15),3,.055,.03,.03,lambda w:.05*w.x*w.x,[((-.1,.08,.09),.17),((.3,-.2,.07),.09)])
    # naslon i rukohvati
    mekan(t(-.37,0,.58,0,-9),(.2,1.94,.62),4,.06,.036,.02,lambda w:-.05*math.cos(w.y*2.2) if w.z>.2 else 0,[((.1,.42,.05),.19),((.1,-.68,.2),.07),((0,.85,.3),.12)])
    mekan(t(.0,-1.02,.42,3),(.84,.17,.46),5,.06,.034,.01,None,[((.3,.02,.22),.13)])
    mekan(t(.1,1.13,.36,-24,0,5),(.82,.17,.46),6,.06,.034,.01,None,[((-.1,-.07,.16),.16),((.4,0,0),.1)])
    for a in(-.25,.05,.33):kutija('hrast',*(t(a,.93,.33)@Vector((0,0,0))),.05,.24,.022,rx=-10+a*30,vrsta='vx',rub=.002)
    # opruge iz sredine
    for a,b,h_,rx,ry in((-.06,-.06,.27,14,-8),(.1,.1,.34,-22,10),(.2,-.1,.2,8,26),(-.1,.2,.19,-10,-20),(.24,.17,.24,-34,30),(.05,.0,.16,4,2)):opruga(t(a,b,.25,rx,ry),.036,h_)
    # tri noge i četvrta kraj kauča
    for a,b in((-.36,-.88),(.36,-.88),(-.36,.88)):q=t(a,b,.1)@Vector((0,0,0));okretno('orah',[(0,0),(.022,0),(.034,max(.05,q.z+.02)),(0,max(.05,q.z+.02))],q.x,q.y,0,12)
    okretno('orah',[(0,0),(.022,0),(.034,.11),(0,.11)],x+.72,y-.12,.032,12,rx=90,rz=40)
def krila(x,v0,v1,j,s_,r=1):
    """Dva klizna krila u ravnini x; r=1: rukohvat na istočnoj strani, r=-1: na zapadnoj"""
    for cv,a,b,s in((j,v0+.005,(v0+v1)/2-.004,1),(s_,(v0+v1)/2+.004,v1-.005,-1)):
        pv=(x,(a+b)/2,0);k=dict(vrsta='vx',cvor=cv,pivot=pv)
        kutija0('tram',x-.02,a,.04,x+.02,b,.5,rub=.008,**k);kutija0('tram',x-.02,a,2.12,x+.02,b,2.3,rub=.008,**k)
        kutija0('tram',x-.02,a,.5,x+.02,a+.07,2.12,rub=.006,**k);kutija0('tram',x-.02,b-.07,.5,x+.02,b,2.12,rub=.006,**k)
        kutija0('staklo',x-.003,a+.07,.5,x+.003,b-.07,2.12,rub=0,**k)
        ru=b if s>0 else a;kutija0('guma',x-.025,ru-.014,.04,x+.025,ru+.014,2.3,rub=.004,**k)
        y=b-.13 if s>0 else a+.13;cijev('zuto',[(x+r*.02,y,.72),(x+r*.055,y,.78),(x+r*.055,y,1.62),(x+r*.02,y,1.68)],.014,10,cvor=cv,pivot=pv)
def bok_tramvaja(y0=17.5,y1=21.88,v0=19.7,v1=21.2):
    """Bok tramvaja uz istočni zid Ulice; dvoja klizna vrata s tipkalom (čvorovi vrj, vrs, tipkalo)"""
    for a,b in((y0,v0-.04),(v1+.04,y1)):
        kutija0('plasticna',8.84,a,0,8.9,b,.14,rub=.004);kutija0('tram',8.82,a,.14,8.9,b,1.0,rub=.006);kutija0('trambijelo',8.815,a,1.0,8.9,b,1.12,rub=.004);kutija0('tram',8.82,a,1.12,8.9,b,2.36,rub=.006)
    kutija0('tram',8.82,y0,2.36,8.9,y1,3.02,rub=.006);kutija0('tramsivo',8.78,y0,3.02,8.9,y1,3.14,rub=.02)
    for y in(v0-.025,v1+.025):kutija('plasticna',8.85,y,1.18,.1,.05,2.36,rub=.008)
    kutija0('plasticna',8.8,v0-.05,2.3,8.9,v1+.05,2.36,rub=.008);kutija0('zuto',8.66,v0,.0,8.9,v1,.012,rub=.002)
    krila(8.77,v0,v1,'vrj','vrs')
    # tipkalo na južnom krilu, tik uz stakleni rub
    y,z=v0+.2,1.16;pv=(8.77,(v0+(v0+v1)/2)/2,0);k=dict(cvor='vrj',pivot=(8.77,(v0+.005+(v0+v1)/2-.004)/2,0))
    kutija('zuto',8.742,y,z,.03,.15,.25,rub=.02,vrsta='vx',**k);okretno('plasticna',[(0,0),(.056,0),(.056,.012),(.046,.02),(0,.02)],8.728,y,z+.035,28,ry=-90,**k)
    svjetlotijelo('#36e07c',4,[(.034,.0205),(.045,.0205),(.045,.022),(.034,.022)],8.728,y,z+.035,28,ry=-90,cvor='tipkalo',pivot=k['pivot']);okretno('celik',[(0,.02),(.032,.02),(.03,.028),(0,.03)],8.728,y,z+.035,28,ry=-90,**k)
    ploha(None,(8.7262,y+.062,z-.108),(0,-.124,0),(0,0,.07),'vx',2,2,slika='tipka',cvor='vrj',pivot=k['pivot'])
M['kartontamni']=dict(b='#9c7148',h=.9);M['kartonsvj']=dict(b='#c79c68',h=.9)
def karton(mat,cx,cy,z0,sx,sy,sz,rz,otvorena=False):
    """Kartonska kutija koju nitko nije rasklopio; otvorena: prazna, s raširenim klapnama"""
    c,q=math.cos(D(rz)),math.sin(D(rz));R=lambda a,b:(cx+a*c-b*q,cy+a*q+b*c)
    if not otvorena:
        kutija(mat,cx,cy,z0+sz/2,sx,sy,sz,rz,rub=.004,vrsta='vx');kutija('ljepljiva',cx,cy,z0+sz+.0012,sx+.002,.048,.002,rz,rub=0,vrsta='vx')
        for k in(-1,1):kutija('ljepljiva',*R(k*(sx/2+.001),0),z0+sz-.035,.002,.048,.07,rz,rub=0,vrsta='vx')
        return
    kutija(mat,cx,cy,z0+.004,sx,sy,.008,rz,rub=0,vrsta='vx')
    for k in(-1,1):
        kutija(mat,*R(k*sx/2,0),z0+sz/2,.006,sy,sz,rz,rub=0,vrsta='vx');kutija(mat,*R(0,k*sy/2),z0+sz/2,sx,.006,sz,rz,rub=0,vrsta='vx')
        kutija(mat,*R(k*(sx/2+.034),0),z0+sz-.006,.07,sy-.01,.005,rz,ry=k*10,rub=0,vrsta='vx');kutija(mat,*R(0,k*(sy/2+.024)),z0+sz-.004,sx-.01,.05,.005,rz,rx=-k*10,rub=0,vrsta='vx')
def kanta(x,y):
    """Zelena kanta na kotačima, otključana; poklopac se otvara (čvor 'kantapok'), a unutra su nerasklopljene kutije. Gleda na zapad"""
    def sanduk(mat,z0,z1,a0,b0,a1,b1,rub=.03,vrh=True,unutra=False,**k):
        bm=bmesh.new();v=[bm.verts.new((sx*a,sy*b,z)) for z,a,b in((z0,a0/2,b0/2),(z1,a1/2,b1/2)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
        for q in((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):
            if vrh or q!=(4,5,6,7):bm.faces.new([v[i] for i in(q[::-1] if unutra else q)])
        if rub:bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2],offset=rub,segments=3,affect='EDGES')
        bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>.3],cuts=4,use_grid_fill=True)
        for f in bm.faces:f.smooth=False
        me=bpy.data.meshes.new('kanta');bm.to_mesh(me);bm.free();boxuv(me,1);return dodaj(me,materijal(mat),'vx','kanta',T=Matrix.Translation((x,y,0)),**k)
    sanduk('kantazelena',.07,.93,.44,.62,.56,.74,vrh=False);sanduk('kantazelena',.4,.952,.455,.635,.53,.71,rub=0,vrh=False,unutra=True)
    for k in(-1,1):kutija('kantazelena',x+k*.285,y,.927,.04,.79,.056,rub=.01,vrsta='vx');kutija('kantazelena',x,y+k*.375,.927,.6,.04,.056,rub=.01,vrsta='vx')
    cijev('kantazelena',[(x+.3,y-.3,.9),(x+.355,y-.3,.915),(x+.355,y+.3,.915),(x+.3,y+.3,.9)],.016,10)
    for k in(-1,1):okretno('guma',[(0,-.025),(.1,-.025),(.1,.025),(0,.025)],x+.2,y+k*.33,.1,24,rx=90);kutija('kantazelena',x-.285,y+k*.24,.62,.018,.03,.5,vrsta='vx')
    # kutije: nitko ih nije rasklopio, samo su složene jedna na drugu
    karton('kartontamni',x-.03,y-.17,.41,.41,.31,.24,3);karton('kartonsvj',x+.01,y-.18,.65,.34,.28,.16,-8);karton('karton',x-.02,y-.185,.81,.27,.21,.115,6,True)
    karton('kartonsvj',x+.0,y+.185,.41,.42,.3,.2,-3);karton('karton',x-.03,y+.18,.61,.33,.28,.3,7);karton('kartontamni',x+.2,y+.01,.5,.07,.2,.36,0)
    n0=len(SVE);pv=(x+.3,y,.955);sanduk('kantapoklopac',.96,1.03,.62,.82,.5,.7,.02,cvor='kantapok',pivot=pv);kutija('kantapoklopac',x-.322,y,.972,.04,.34,.02,rub=.006,vrsta='vx',cvor='kantapok',pivot=pv)
    for o in SVE[n0:]:o.visible_shadow=o.visible_diffuse=False # da se unutrašnjost ispeče osvijetljena
    a=Vector((-.06,0,.43)).normalized();o=Vector((x-.262,y+.16,.33));ploha(None,o,(0,-.32,0),Vector((-.022,0,.22)),'vx',2,2,slika='kanta')
def romobil(x,y,rz,pad=0):
    T=TR(x,y,0,rz,pad,0);n0=len(SVE)
    for px in(-.44,.44):
        o=okretno('guma',[(.07,-.022),(.1,-.022),(.108,-.012),(.108,.012),(.1,.022),(.07,.022)],px,0,.108,28,rx=90);okretno('celik',[(0,-.018),(.07,-.018),(.07,.018),(0,.018)],px,0,.108,20,rx=90)
    kutija('zeljezo',0,0,.13,.62,.15,.035,rub=.012,vrsta='vx');kutija('guma',0,0,.151,.5,.13,.006,rub=.002,vrsta='vx');cijev('zeljezo',[(-.3,0,.13),(-.4,0,.2),(-.5,0,.235),(-.56,0,.2)],.018,8,glat=4)
    cijev('zeleno' if 'zeleno' in M else 'zuto',[(.44,0,.14),(.40,0,.45),(.32,0,1.1)],.022,10);cijev('guma',[(.32,-.24,1.1),(.32,.24,1.1)],.016,10);kutija('plasticna',.33,0,1.12,.05,.09,.045,vrsta='vx');cijev('zeljezo',[(.32,0,.2),(.27,0,.15)],.03,8)
    for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
M['zagrebasfalt']=dict(b='#5b5b5e',h=.9,t='asphalt_02',s=2.2,tint=1);M['plocnikasfalt']=dict(b='#7b7a7c',h=.9,t='asphalt_02',s=1.7,tint=1);M['zakrpa']=dict(b='#3a3a3d',h=.88,t='asphalt_02',s=1.3,tint=1);M['zebra']=dict(b='#d9d6cc',h=.85,t='asphalt_02',s=2.2,tint=1);M['drekmali']=dict(b='#5d3a1d',h=.38)
M['kantazelena']=dict(b='#1f5a34',h=.5);M['kantapoklopac']=dict(b='#1a4c2c',h=.45)
M['kreda']=dict(b='#e9e6dc',h=.95)
M['tkanina']=dict(b='#8b7a4e',h=.97,t='rough_linen',s=.45,tint=1);M['tkaninamrlja']=dict(b='#4c3c24',h=.8,t='rough_linen',s=.45,tint=1);M['spuzva']=dict(b='#dcb24e',h=.98);M['hrdja']=dict(b='#7d5236',h=.6,m=1)
M['autolak']=dict(b='#b0141c',h=.16);M['lakplavi']=dict(b='#1d3a5f',h=.18);M['tamnozeljezo']=dict(b='#22302a',h=.5)
M['ljepljiva']=dict(b='#dccf9a',h=.35)
def bez_brisaca(L,x,y,s):
    """Iz modela auta vadi spuštene brisače: svi mali komadi u pojasu tik ispod vjetrobrana"""
    import bmesh
    bpy.context.view_layer.update();n=0
    for o in L:
        bm=bmesh.new();bm.from_mesh(o.data);vid=set();van=[]
        for v0 in bm.verts:
            if v0 in vid:continue
            K=[v0];vid.add(v0)
            for v in K:
                for e in v.link_edges:
                    w=e.other_vert(v)
                    if w not in vid:vid.add(w);K.append(w)
            P=[((o.matrix_world@v.co)-Vector((x,y,0)))*(.95/s) for v in K]
            if all(1.27<p.x<1.45 and abs(p.y)<.68 and .79<p.z<.9 for p in P):van+=K
        n+=len(van);bmesh.ops.delete(bm,geom=van,context='VERTS');bm.to_mesh(o.data);bm.free();o.data.update()
    assert n>300,('brisači nisu nađeni',n)
M['zmigplast']=dict(b='#d2691a',h=.22)
def auto(x,y,s=.95):
    """Otkriveni sportski auto, nosom prema istoku; žmigavci trepere, tablica je izmišljena"""
    tijelo=[]
    for dio,mat,tri in(('lak','autolak',18000),('crno','plasticna',9000),('staklo','tamnostaklo',5000),('zrcalo','celik',None),('far','porculan',None),('stop','crveno',None),('guma','guma',None),('disk','zeljezo',900),('naplatak','celik',6500)):
        O=model('auto',x,y,0,90,s,samo=[dio],mat=mat,tri=tri);dio in('lak','crno','zrcalo') and tijelo.extend(O)
        if dio=='staklo':stakla=O
        if dio=='crno':bez_brisaca(O,x,y,s)
    L=model('auto',x,y,0,90,s,samo=['zmig'],mat='papir')
    # žmigavci: narančasta stakla na uglovima, blatobranima i retrovizorima, priljubljena uz karoseriju; upaljeni sloj je čvor 'zmigavac'
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update();B=[BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]) for o in tijelo]
    def staklo(c,d,u,w,h):
        c,d,u=Vector((x,y,0))+Vector(c)*s/.95,Vector(d),Vector(u);N,K=12,6
        for lit,deb in((0,.012),(1,.024)):
            vs=[];ok=True
            for j in range(K+1):
                for i in range(N+1):
                    a,b=2*i/N-1,2*j/K-1;q=(1-abs(a)**6)*(1-abs(b)**4);o=c+u*(a*w/2*(1-.12*abs(b)**4))+Vector((0,0,b*h/2))-d*4;H=[g for m in((0,0),(.003,.002),(-.003,.004)) for t in B for g in[t.ray_cast(o+u*m[0]+Vector((0,0,m[1])),d,6.)] if g[0]]
                    if not H:ok=False;break
                    vs.append(tuple(min(H,key=lambda g:g[3])[0]-d*(deb*q+(.002 if lit else -.004))))
                if not ok:break
            assert ok,('žmigavac ne leži na karoseriji',c)
            f=[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(K) for i in range(N)];n=u.cross(Vector((0,0,1)));f=f if n.dot(d)<0 else [q[::-1] for q in f];o=mreza('zmigplast',vs,f,True)
            if lit:L.append(o)
    for b in(-1,1):
        staklo((0,b*.76,.66),(1,0,0),(0,1,0),.36,.1);staklo((0,b*.77,.5),(-1,0,0),(0,1,0),.34,.1);staklo((.86,0,.68),(0,-b,0),(1,0,0),.22,.075);staklo((0,b*1.0,.912),(-1,0,0),(0,1,0),.15,.04)
    for o in L:o.data.materials.clear();o.data.materials.append(emisija('','#ff7a10',4));o['vrsta']='em';o.visible_shadow=False;o['cvor']='zmigavac';o['pivot']=[x,y,.7]
    zidna('tablica',x+2.37*s,y,.33,.44,.095,90,deb=.012,nu=2,nv=1,okvir='plasticna');zidna('tablica',x-1.9*s,y,.34,.44,.095,270,deb=.012,nu=2,nv=1,okvir='plasticna')
    # poruka leži cijela na vjetrobranu, zalijepljena trakom; oba brisača su dignuta
    bpy.context.view_layer.update();Q=Matrix.Translation((x,y,0))@Matrix.Scale(s/.95,4);SB=B+[BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]) for o in stakla]
    def vis(px,py):return max(h[0].z for t in SB for h in[t.ray_cast(Vector((px,py,3)),Vector((0,0,-1)),5)] if h[0])
    def list_(mat,c,w,h,kut,iznad,**k):
        """List papira prilegnut na staklo; kut je zakret u stupnjevima"""
        a=D(kut);u=Vector((-math.sin(a),math.cos(a),0))*w;v=Vector((-math.cos(a),-math.sin(a),0))*h*.975;c=Q@Vector(c);o=ploha(mat,c-u/2-v/2,u,v,'vx',12,8,**k)
        for t in o.data.vertices:t.co.z=vis(t.co.x,t.co.y)+iznad
        o.data.update();return o
    list_(None,(1.16,.02,0),.46,.27,2.5,.006,slika='poruka')
    for b in(-1,1):list_('ljepljiva',(1.035+b*.01,.02+b*.2,0),.1,.03,2.5-b*38,.0085)
    for b in(-.47,.47):
        p=Q@Vector((1.43,b,0));p.z=vis(p.x,p.y)-.01;d=Vector((.02,-.17,1)).normalized();e=p+d*.4;valjak('plasticna',p.x,p.y,p.z-.01,.022,.045,14)
        cijev('celik',[p,p+d*.14,e],.0085,10);cijev('celik',[e,e+Vector((-.035,0,.012))],.006,8);f=Vector((.0,-.13,1)).normalized();m=e+Vector((-.035,0,.012))
        cijev('plasticna',[m-f*.27,m-f*.1,m+f*.1,m+f*.27],.0105,8);cijev('plasticna',[m-f*.265+Vector((-.016,0,0)),m+f*.265+Vector((-.016,0,0))],.005,6)
def lanac(x,y,z,ry,rx,d):
    """Jedna ovalna karika"""
    R=[(math.cos(t)*d*.62,math.sin(t)*.017) for t in(2*PI*i/8 for i in range(9))];T=Matrix.Translation((x,y,z))@Euler((0,-D(ry),0)).to_matrix().to_4x4()@Euler((D(rx),0,0)).to_matrix().to_4x4();cijev('zeljezo',[T@Vector((a,0,b)) for a,b in R],.0048,5,zatvori=False)
M['branasiva']=dict(b='#c9ccce',h=.35,m=.6);M['branaguma']=dict(b='#1d1d1f',h=.8)
def brana(x,y,d=.9):
    """Crveno-bijela ulična brana preko prolaza; x je mjesto, y sredina"""
    for q in(-1,1):
        v=y+q*(d/2-.1);cijev('branasiva',[(x,v,.03),(x,v,1.02)],.021,12);kutija('branaguma',x,v,.035,.56,.13,.07,rub=.02,vrsta='vx')
    for h in(.87,.47):kutija('branasiva',x,y,h,.05,d+.012,.212,rub=.004,vrsta='vx');zidna('brana',x+.0255,y,h,d,.2,90,deb=0,nu=4,nv=1);zidna('brana',x-.0255,y,h,d,.2,270,deb=0,nu=4,nv=1)
M['zakrpa2']=dict(b='#434347',h=.9,t='asphalt_02',s=1.5,tint=1);M['bitumen']=dict(b='#17171a',h=.86)
def strafta(A,B,w,zrno):
    """Prekopan asfalt: kopalo se za vodovod, pa zakrpalo u komadima; rubovi su zaliveni bitumenom"""
    from mathutils import noise
    A,B=Vector((*A,0)),Vector((*B,0));L=(B-A).length;d=(B-A)/L;n=Vector((-d.y,d.x,0));N=round(L/.14)
    rub=lambda i,k:A+d*(L*i/N)+n*k*(w/2+.022*noise.noise(Vector((i*.45,k*3.1,zrno*7.7)))+.012*noise.noise(Vector((i*1.9,k*5.3,zrno*2.1))))
    spoj=[0,round(N*.37),round(N*.71),N]
    for q,(a,b) in enumerate(zip(spoj,spoj[1:])):
        vs=[];m=4
        for i in range(a,b+1):l,r=rub(i,-1),rub(i,1);vs+=[tuple(l.lerp(r,j/m)+Vector((0,0,.0027+.0004*zrno))) for j in range(m+1)]
        mreza(('zakrpa','zakrpa2')[q%2],vs,[((i*(m+1))+j,(i*(m+1))+j+1,(i+1)*(m+1)+j+1,(i+1)*(m+1)+j)[::-1] for i in range(b-a) for j in range(m)])
    def sav(T,s):
        vs=[];
        for i,p in enumerate(T):
            t=(T[min(i+1,len(T)-1)]-T[max(i-1,0)]).normalized();u=Vector((-t.y,t.x,0));h=s*(1+.5*noise.noise(Vector((p.x*6,p.y*6,zrno))))/2;vs+=[tuple(p-u*h+Vector((0,0,.003+.0004*zrno))),tuple(p+u*h+Vector((0,0,.003+.0004*zrno)))]
        mreza('bitumen',vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(T)-1)])
    for k in(-1,1):sav([rub(i,k) for i in range(N+1)],.034)
    for i in spoj[1:-1]:l,r=rub(i,-1),rub(i,1);sav([l.lerp(r,j/5) for j in range(6)],.03)
def ulica():
    ljuska('U','zagrebasfalt','modro','modro',zidovi={'W':'fasada','N':'fasada2','S':'tamnibeton','E':'modro'},letvica='beton');znak('T',8.79,20.45,2.72,270)
    x0,y0,x1,y1=.1,7.1,8.9,21.9
    ploha('plocnikasfalt',(x0,y0,.004),(2.1,0,0),(0,y1-y0,0),ime='plocnik')
    for i in range(7):ploha('zebra',(5.05,7.32+i*.98,.0025),(3.1,0,0),(0,.5,0),nu=6,ime='zebra')
    for x,y,w,h in((3.0,10.6,1.15,.8),(5.0,14.35,1.6,.95)):ploha('zakrpa',(x,y,.0022),(w,0,0),(0,h,0),ime='zakrpa')
    strafta((4.42,7.15),(4.5,15.75),.46,1);strafta((2.34,11.1),(8.88,10.96),.5,2)
    ploha(None,(5.45,15.75,.0045),(.68,0,0),(0,.68,0),'vx',2,2,slika='saht')
    ploha(None,(.2,21.885,.14),(8.55,0,0),(0,0,4.57),'lm',8,4,slika='mural');natpis('mural',4.6,21.3,rz=0,stalak=True);sudar(4.6,21.3,.13)
    for i in range(15):kutija('mramor',2.26,y0+.5+i*.99,.006,.12,.97,.02,rub=.004)
    traka([(6.6,7),(6.6,7.75),(8.55,8.0),(8.55,10.4),(6.9,12),(4.2,13),(4.0,15.6),(3.72,17.3),(3.72,19.7),(4.25,20.32),(8.3,20.4),(9,20.45)])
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
    auto(5.95,9.15);sudar(4.1,8.08,8.25,10.22);natpis('auto',8.9,7.45,1.42,270,.42);zidna('minutsjaj',5.0,7.1,4.1,6.6,4.0,180,deb=0,nu=2,nv=2,cvor='neon3s');zidna('minut',5.0,7.165,4.1,4.8,2.6,180,deb=0,nu=2,nv=2,cvor='neon3')
    cijev('tamnozeljezo',[(3.3,7.115,4.05),(2.62,7.115,4.05),(2.62,7.115,1.2)],.012,8);kutija('tamnozeljezo',2.62,7.15,1.1,.3,.1,.42,rub=.01)
    R_=(1,.1,.42);C_=(.08,.66,1);povrsina((4.9,7.3,4.75),(4.9,9,4.75),520,4.2,.8,R_);povrsina((5.1,7.3,3.7),(5.1,9,3.7),480,4.0,.9,C_);povrsina((5.0,8.5,4.9),(5.0,7.1,4.9),34,4.2,.9,R_);povrsina((5.0,8.5,3.5),(5.0,7.1,3.5),30,3.8,.9,C_)
    # hidrant iza auta; između auta i zida stoji brana, pa se mora oko auta sprijeda
    model('fire_hydrant',3.84,9.15,.022,90,1.15,samo=['fire_hydrant'],bez=['aged'],tri=16000,sredi=True);kutija('beton',3.84,9.15,.012,.5,.5,.024,rub=.006)
    sudar(3.84,9.15,.26);brana(4.5,7.62);sudar(4.38,7.05,4.62,8.15)
    natpis('poruka',8.9,10.1,1.42,270,.42)
    romobil(6.75,12.45,35);sudar(6.75,12.45,.4);natpis('romobil',7.3,13.2,rz=-5,stalak=True);sudar(7.3,13.2,.13)
    # bez vlasnika
    kutija('mramor',1.57,10.97,.1,2.5,3.2,.2,rub=.012);kutija('mramor',1.57,10.97,.3,2.1,2.8,.2,rub=.012);sudar(.3,9.35,2.83,12.59);zlatnidrek(1.53,11.45,.4,9.6,20);snop((4.5,11.2,5.9),(1.55,11.4,1.1),420,24,'t');snop((4.3,9.4,5.6),(1.55,10.0,.8),170,20,'t');tocka((2.95,10.6,.7),30,.08,'t');slikan('slU',3.6,12.1,0,6.2,11.6,['nos','slijeze','bokovi'])
    K=figura(.85,8.72,20,0,'uzica',spol=1,dob=.6,tez=.68,vis=.52,kosa='short02',odj=['male_casualsuit04','shoes01']);sudar(.85,8.72,.22);K and mobitel(K);pas(1.57,10.09,.4,-90,1.22,(K['hand_l']+K['hand_l_vrh'])/2 if K else None)
    drekmali(4.75,13.9,'drek');natpis('drek',3.15,13.15,rz=70,stalak=True);sudar(3.15,13.15,.13)
    postaja(1.8,8.05,118);sudar(1.8,8.05,.18);snop((4.4,9.6,5.4),(1.8,8.05,1.15),130,15,'t')
    # glomazni
    olupina(.72,19.45);sudar(.1,18.3,1.3,20.75);model('television_02',1.62,20.72,.0,35,1.35,rx=-9);sudar(1.62,20.72,.33)
    for x,y,z,r,s in[(.5,20.15,.47,40,1.0),(1.0,21.35,0,50,1.3),(.45,21.15,0,300,1.1),(.55,21.35,.42,10,.8)]:model('trashbag',x,y,z,r,s);(z==0 and x>1) and sudar(x,y,.3)
    sudar(.1,20.7,1.4,21.9);model('cardboard_box_01',.42,18.75,.93,24,.95,tri=3000,rx=8) if False else None;model('cardboard_box_01',1.75,21.45,0,15,1.3,tri=3000);natpis('glomazni',2.55,19.0,rz=90,stalak=True);sudar(2.55,19.0,.13)
    # nebo od žvaka: prave koordinate (rektascenzija, deklinacija) oko Sjevernjače, kako se vide kad se gleda prema sjeveru
    PX,PY_,MJ_=5.6,19.35,.056;zv=lambda ra,de:(PX+(90-de)*MJ_*math.cos(D(-90-(ra-185))),PY_+(90-de)*MJ_*math.sin(D(-90-(ra-185))))
    VM=[zv(*q) for q in((165.93,61.75),(165.46,56.38),(178.46,53.69),(183.86,57.03),(193.51,55.96),(200.98,54.93),(206.89,49.31))]
    MM=[zv(*q) for q in((37.95,89.26),(263.05,86.59),(251.49,82.04),(236.01,77.79),(222.68,74.16),(230.18,71.83),(244.38,75.76))]
    KA=[zv(*q) for q in((2.29,59.15),(10.13,56.54),(14.18,60.72),(21.45,60.24),(28.60,63.67))]
    def kreda(T):
        for (ax,ay),(bx,by) in T:
            l=math.hypot(bx-ax,by-ay);ux,uy=(bx-ax)/l,(by-ay)/l;t=.075
            while t<l-.085:
                e=min(t+.05,l-.075);ploha('kreda',(ax+ux*t+uy*.0045,ay+uy*t-ux*.0045,.0042),(ux*(e-t),uy*(e-t),0),(-uy*.009,ux*.009,0),'vx',ime='kreda');t+=.085
    kreda([(VM[i],VM[i+1]) for i in range(6)]+[(VM[3],VM[0])]+[(MM[i],MM[i+1]) for i in range(6)]+[(MM[6],MM[3])]+[(KA[i],KA[i+1]) for i in range(4)])
    for i,(x,y,w) in enumerate(((4.95,16.86,1.3),(3.98,18.72,.0),(6.1,20.85,1.15))):
        if w:ploha(None,(x,y,.0044),(w,0,0),(0,w*.2,0),'vx',2,1,slika='zv%d'%i)
    ploha(None,(3.9,18.3,.0044),(1.0,0,0),(0,.2,0),'vx',2,1,slika='zv1')
    g=random.Random(4);zvj=[(x,y,.062 if i!=3 else .05,'zvaka1') for i,(x,y) in enumerate(VM)]+[(x,y,(.066,.04,.04,.042,.058,.05,.04)[i],'zvaka3') for i,(x,y) in enumerate(MM)]+[(x,y,.055,'zvaka2') for x,y in KA]
    Z=[];bu={m:([],[]) for m in('zvaka1','zvaka2','zvaka3','zvaka4')}
    while len(Z)<401-len(zvj):
        x,y=5.6+g.gauss(0,1)*1.35,18.9+g.gauss(0,1)*1.15
        if 2.5<x<8.5 and 16.6<y<21.6 and min(math.hypot(x-q[0],y-q[1]) for q in zvj)>.2:Z.append((x,y,g.uniform(.011,.025),'zvaka%d'%(1+g.randrange(4))))
    for x,y,r,mt in zvj+Z:
        vs,fs=bu[mt];n=14;ph=g.random()*6;v2=r>.035;P_=((1,.001),(.94,.35*(.018 if v2 else .009)),(.7,.8*(.018 if v2 else .009)),(.35,(.018 if v2 else .009)));k=len(vs)
        for q,h in P_:vs+=[(x+r*q*(1+.13*math.sin(3*a+ph)+.05*math.sin(7*a+ph*2))*math.cos(a),y+r*q*(1+.13*math.cos(2*a+ph))*math.sin(a),h+.004+(g.uniform(-.0016,.0016) if q<.9 and v2 else 0)) for a in(2*PI*j/n for j in range(n))]
        vs.append((x,y,P_[-1][1]+.0035))
        for z in range(3):fs+=[(k+z*n+j,k+z*n+(j+1)%n,k+(z+1)*n+(j+1)%n,k+(z+1)*n+j) for j in range(n)]
        fs+=[(k+3*n+j,k+3*n+(j+1)%n,k+4*n) for j in range(n)]
    for m,(vs,fs) in bu.items():mreza(m,vs,fs,True)
    natpis('nebo',3.2,17.75,rz=28,stalak=True);sudar(3.2,17.75,.13)
    # opušak
    kutija('mramor',7.95,15.9,.1,1.5,1.5,.2,rub=.01);sudar(7.18,15.13,8.72,16.67);cik(7.95,15.9,.2);natpis('opusak',7.7,14.62,rz=-62,stalak=True);sudar(7.7,14.62,.13);snop((6.0,13.9,5.4),(7.9,15.9,.9),230,24,'t')
    bok_tramvaja()
    snop((3.5,16.2,5.9),(3.3,17.8,0),190,48,'t');model('street_lamp_01',8.5,14.62,0,60,1,tri=7000);sudar(8.5,14.62,.2);tocka((8.5,14.62,3.45),230,.12,'t')
    svjetlotijelo('#ffc98a',7,[(0,3.28),(.06,3.34),(.07,3.5),(0,3.6)],3.2,16.95,0,10);svjetlotijelo('#ffc98a',7,[(0,3.28),(.06,3.34),(.07,3.5),(0,3.6)],8.5,14.62,0,10)
    kanta(8.42,13.15);sudar(8.3,13.1,.72)
    for x,y,z,r,q in((7.92,12.72,0,20,1.05),(7.86,13.3,0,140,1.2),(8.5,12.55,0,75,1.1),(8.35,13.78,0,250,1.15),(8.55,13.72,.3,15,.75)):model('trashbag',x,y,z,r,q)
    povrsina((4.5,14.5,6.1),(4.5,14.5,0),620,8,13,(.5,.62,1.0))
    snop((6.6,11.4,6.0),(5.9,9.0,.8),260,44,'h');snop((3.9,11.0,5.9),(1.85,11.5,.2),300,28,'t');snop((5.6,14.6,6.0),(7.9,15.9,1),260,26,'n');snop((3.6,15.3,2.4),(.8,15.4,4.2),80,44,'t');snop((3.8,20.6,5.9),(1.2,19.5,.5),240,32,'t');snop((5.2,16.4,6.0),(5.7,18.4,0),260,30,'n');snop((6.4,10.7,6),(6.75,12.45,.4),150,24,'n');snop((6.6,20.6,5.8),(8.5,18.2,2),120,26,'n')
