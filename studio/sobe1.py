# Predvorje, Ulica, Tramvaj
from alat import *
M['zlatosjaj']=dict(b='#e0a93f',h=.14,m=1)
def mobitel(K,ruka='hand_r',gleda=None,cvor=None,sv=True,jak=2.2,papir=False,s=1):
    """Mobitel u ruci; gleda = točka prema kojoj je okrenut zaslon"""
    c=(K[ruka]+K[ruka+'_vrh'])/2+(K[ruka+'_vrh']-K[ruka])*.35;g=Vector(gleda) if gleda is not None else K['head_vrh']*.5+K['head']*.5;n=(g-c).normalized();u=Vector((0,0,1)).cross(n).normalized();v=n.cross(u);c=c+n*.02
    T=Matrix((u,v,n)).transposed().to_4x4();T.translation=c;me=bpy.data.meshes.new('mob');bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(.075*s,.155*s,.009),verts=bm.verts);bm.to_mesh(me);bm.free();me.update();boxuv(me,1);dodaj(me,materijal('plasticna'),'vx','mob',T=T)
    if papir:me.transform(Matrix.Diagonal((2.8,1.92,.3,1)));me.materials.clear();me.materials.append(materijal('papir'));return c
    if sv:svijetli('#cfe3ff',jak,c+n*.0052-u*.034*s-v*.072*s,u*.068*s,v*.144*s,cvor=cvor,pivot=c)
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
    zidna('svi',.1,3.6,2.45,5.0,1.67,90,deb=0,nu=16,nv=6);natpis('svi',.1,1.35,1.42,90);zidna('snimase',.1,.62,1.5,.46,.6,90,deb=.012,nu=2,nv=3)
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
def bok_tramvaja(y0=17.5,y1=21.88,v0=19.7,v1=21.2):
    """Bok tramvaja uz istočni zid Ulice; dvoja klizna vrata s tipkalom (čvorovi vrj, vrs, tipkalo)"""
    for a,b in((y0,v0-.04),(v1+.04,y1)):
        kutija0('plasticna',8.84,a,0,8.9,b,.14,rub=.004);kutija0('tram',8.82,a,.14,8.9,b,1.0,rub=.006);kutija0('trambijelo',8.815,a,1.0,8.9,b,1.12,rub=.004);kutija0('tram',8.82,a,1.12,8.9,b,2.36,rub=.006)
    kutija0('tram',8.82,y0,2.36,8.9,y1,3.02,rub=.006);kutija0('tramsivo',8.78,y0,3.02,8.9,y1,3.14,rub=.02)
    kutija0('plasticna',8.806,y0+.22,1.2,8.83,v0-.66,2.24,rub=.02);svijetli('#2b3b52',.5,(8.803,v0-.7,1.25),(0,-(v0-.7-y0-.27),0),(0,0,.94))
    for y in(v0-.025,v1+.025):kutija('plasticna',8.85,y,1.18,.1,.05,2.36,rub=.008)
    kutija0('plasticna',8.8,v0-.05,2.3,8.9,v1+.05,2.36,rub=.008);kutija0('zuto',8.66,v0,.0,8.9,v1,.012,rub=.002)
    for cv,a,b,s in(('vrj',v0+.005,(v0+v1)/2-.004,1),('vrs',(v0+v1)/2+.004,v1-.005,-1)):
        pv=(8.77,(a+b)/2,0);k=dict(vrsta='vx',cvor=cv,pivot=pv)
        kutija0('tram',8.75,a,.04,8.79,b,.5,rub=.008,**k);kutija0('tram',8.75,a,2.12,8.79,b,2.3,rub=.008,**k)
        kutija0('tram',8.75,a,.5,8.79,a+.07,2.12,rub=.006,**k);kutija0('tram',8.75,b-.07,.5,8.79,b,2.12,rub=.006,**k)
        kutija0('staklo',8.767,a+.07,.5,8.773,b-.07,2.12,rub=0,**k)
        ru=b if s>0 else a;kutija0('guma',8.745,ru-.014,.04,8.795,ru+.014,2.3,rub=.004,**k)
        y=b-.13 if s>0 else a+.13;cijev('zuto',[(8.79,y,.72),(8.825,y,.78),(8.825,y,1.62),(8.79,y,1.68)],.014,10,cvor=cv,pivot=pv)
    # tipkalo na južnom krilu, tik uz stakleni rub
    y,z=v0+.2,1.16;pv=(8.77,(v0+(v0+v1)/2)/2,0);k=dict(cvor='vrj',pivot=(8.77,(v0+.005+(v0+v1)/2-.004)/2,0))
    kutija('zuto',8.742,y,z,.03,.15,.25,rub=.02,vrsta='vx',**k);okretno('plasticna',[(0,0),(.056,0),(.056,.012),(.046,.02),(0,.02)],8.728,y,z+.035,28,ry=-90,**k)
    svjetlotijelo('#36e07c',4,[(.034,.0205),(.045,.0205),(.045,.022),(.034,.022)],8.728,y,z+.035,28,ry=-90,cvor='tipkalo',pivot=k['pivot']);okretno('celik',[(0,.02),(.032,.02),(.03,.028),(0,.03)],8.728,y,z+.035,28,ry=-90,**k)
    ploha(None,(8.7262,y+.062,z-.108),(0,-.124,0),(0,0,.07),'vx',2,2,slika='tipka',cvor='vrj',pivot=k['pivot'])
def kanta(x,y):
    """Zelena gradska kanta na kotačima, zaključana lancem i lokotom; gleda na zapad"""
    def sanduk(mat,z0,z1,a0,b0,a1,b1,rub=.03,zakreni=0):
        bm=bmesh.new();v=[bm.verts.new((sx*(a if sx else 0)/1,sy*b,z)) for z,a,b in((z0,a0/2,b0/2),(z1,a1/2,b1/2)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
        for q in((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):bm.faces.new([v[i] for i in q])
        bmesh.ops.bevel(bm,geom=bm.edges[:],offset=rub,segments=3,affect='EDGES');bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>.3],cuts=4,use_grid_fill=True)
        for f in bm.faces:f.smooth=False
        me=bpy.data.meshes.new('kanta');bm.to_mesh(me);bm.free();boxuv(me,1);dodaj(me,materijal(mat),'vx','kanta',T=Matrix.Translation((x,y,0)))
    sanduk('kantazelena',.07,.93,.44,.42,.56,.5);sanduk('kantazelena',.9,.955,.61,.55,.61,.55,.018);sanduk('kantapoklopac',.958,1.03,.62,.57,.5,.48,.02)
    cijev('kantapoklopac',[(x+.3,y-.2,.97),(x+.36,y-.2,.985),(x+.36,y+.2,.985),(x+.3,y+.2,.97)],.016,10)
    for s in(-1,1):okretno('guma',[(0,-.025),(.1,-.025),(.1,.025),(0,.025)],x+.2,y+s*.235,.1,24,rx=90);kutija('kantazelena',x-.285,y+s*.14,.62,.018,.03,.5,vrsta='vx')
    # lanac preko poklopca i lokot sprijeda
    T=[(x-.3,y,.74),(x-.325,y,.86),(x-.325,y,.965),(x-.27,y,1.045),(x-.1,y,1.05),(x+.1,y,1.05),(x+.27,y,1.045),(x+.33,y,.96),(x+.3,y,.8)];L=[]
    for a,b in zip(T,T[1:]):
        a,b=Vector(a),Vector(b);n=max(1,round((b-a).length/.036));L+=[a.lerp(b,i/n) for i in range(n)]
    for i,(a,b) in enumerate(zip(L,L[1:])):
        d=b-a;m=(a+b)/2;lanac(m.x,m.y,m.z,math.degrees(math.atan2(d.z,d.x)),90*(i%2),d.length*.95)
    cijev('celik',[(x-.335,y-.028,.7),(x-.335,y-.028,.76),(x-.335,y-.014,.782),(x-.335,y+.014,.782),(x-.335,y+.028,.76),(x-.335,y+.028,.7)],.0065,10,glat=3);kutija('mesing',x-.337,y,.665,.034,.088,.078,rub=.01,vrsta='vx');okretno('tamnozeljezo',[(0,0),(.009,0),(.009,.002),(0,.002)],x-.3545,y,.662,12,ry=-90)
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
M['autolak']=dict(b='#b0141c',h=.16);M['tamnozeljezo']=dict(b='#22302a',h=.5)
def auto(x,y,s=.95):
    """Otkriveni sportski auto, nosom prema istoku; žmigavci trepere, tablica je izmišljena"""
    for dio,mat,tri in(('lak','autolak',18000),('crno','plasticna',9000),('staklo','tamnostaklo',5000),('zrcalo','celik',None),('far','porculan',None),('stop','crveno',None),('guma','guma',None),('disk','zeljezo',900),('naplatak','celik',6500)):model('auto',x,y,0,90,s,samo=[dio],mat=mat,tri=tri)
    for o in model('auto',x,y,0,90,s,samo=['zmig'],mat='papir'):o.data.materials.clear();o.data.materials.append(emisija('','#ff8a1e',7));o['vrsta']='em';o.visible_shadow=False;o['cvor']='zmigavac';o['pivot']=[x,y,.7]
    zidna('tablica',x+2.37*s,y,.33,.44,.095,90,deb=.012,nu=2,nv=1,okvir='plasticna');zidna('tablica',x-1.9*s,y,.34,.44,.095,270,deb=.012,nu=2,nv=1,okvir='plasticna')
    # poruka zataknuta za brisač
    a=D(22);ploha(None,(x+1.27*s,y+.1,.845),(0,.3,0),(-.21*math.cos(a),0,.21*math.sin(a)),'vx',2,2,slika='poruka')
def lanac(x,y,z,ry,rx,d):
    """Jedna ovalna karika"""
    R=[(math.cos(t)*d*.62,math.sin(t)*.017) for t in(2*PI*i/8 for i in range(9))];T=Matrix.Translation((x,y,z))@Euler((0,-D(ry),0)).to_matrix().to_4x4()@Euler((D(rx),0,0)).to_matrix().to_4x4();cijev('zeljezo',[T@Vector((a,0,b)) for a,b in R],.0048,5,zatvori=False)
def ulica():
    ljuska('U','zagrebasfalt','modro','modro',zidovi={'W':'fasada','N':'fasada2','S':'tamnibeton','E':'modro'},letvica='beton');znak('T',8.79,20.45,2.72,270)
    x0,y0,x1,y1=.1,7.1,8.9,21.9
    ploha('plocnikasfalt',(x0,y0,.004),(2.1,0,0),(0,y1-y0,0),ime='plocnik')
    for i in range(7):ploha('zebra',(5.05,7.32+i*.98,.0025),(3.1,0,0),(0,.5,0),nu=6,ime='zebra')
    for x,y,w,h in((3.0,10.6,1.15,.8),(5.0,14.35,1.6,.95)):ploha('zakrpa',(x,y,.0022),(w,0,0),(0,h,0),ime='zakrpa')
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
    # hidrant i stupići s lancem: iza auta se ne može proći
    model('fire_hydrant',3.84,9.15,.022,90,1.15,samo=['fire_hydrant'],bez=['aged'],tri=16000,sredi=True);kutija('beton',3.84,9.15,.012,.5,.5,.024,rub=.006)
    B=[.34,1.0,1.66,2.32,2.98]
    for x in B:okretno('tamnozeljezo',[(0,0),(.075,0),(.075,.05),(.045,.07),(.042,.82),(.055,.84),(.055,.88),(.03,.93),(0,.945)],x,9.15,.004,14)
    for x0_,x1_ in zip(B,B[1:]+[3.68]):
        z1=.86 if x1_<3.6 else .62;n=13
        for i in range(n):
            t=(i+.5)/n;h=.86+(z1-.86)*t-.2*4*t*(1-t);L=(x1_-x0_)/n;dz=(z1-.86)/n-.2*4*(1-2*t)/n
            lanac(x0_+(x1_-x0_)*t,9.15,h,math.degrees(math.atan2(dz,L)),90*(i%2),math.hypot(L,dz)*.78)
    sudar(.1,9.05,4.1,9.25)
    natpis('poruka',7.55,10.72,rz=180,stalak=True);sudar(7.55,10.72,.13)
    romobil(6.75,12.45,35);sudar(6.75,12.45,.4);natpis('romobil',7.3,13.2,rz=-5,stalak=True);sudar(7.3,13.2,.13)
    # bez vlasnika
    kutija('mramor',1.72,13.35,.1,2.5,2.0,.2,rub=.012);kutija('mramor',1.72,13.35,.3,2.1,1.7,.2,rub=.012);sudar(.45,12.35,2.98,14.35);drek(1.72,13.35,.34,9.6,20,'zlatosjaj');snop((4.6,11.6,5.9),(1.7,13.3,1.1),420,24,'t');tocka((3.1,12.2,.7),30,.08,'t');slikan('slU',3.78,12.72,0,5.35,10.2,['nos','slijeze','bokovi'])
    drekmali(4.75,13.9,'drek');natpis('drek',3.35,13.9,rz=70,stalak=True);sudar(3.35,13.9,.13)
    cijev('zeljezo',[(.75,12.12,0),(.75,12.12,1.3)],.02,8);kutija('platnozeleno',.75,12.12,1.25,.2,.16,.34,vrsta='vx');kutija('papir',.75,12.02,1.1,.1,.05,.06,vrsta='vx')
    # glomazni
    olupina(.72,19.45);sudar(.1,18.3,1.3,20.75);model('television_02',1.62,20.72,.0,35,1.35,rx=-9);sudar(1.62,20.72,.33)
    for x,y,z,r,s in[(.5,20.15,.47,40,1.0),(1.95,18.0,0,20,1.25),(.65,17.75,0,100,1.1),(1.25,17.55,0,200,.95),(1.0,21.35,0,50,1.3),(.45,21.15,0,300,1.1),(.55,21.35,.42,10,.8)]:model('trashbag',x,y,z,r,s);(z==0 and x>1) and sudar(x,y,.3)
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
    op('filtar',0,.72,.36,.36,10,.006);op('papir',.72,1.46,.363,.34,22,.028);op('pepeo',1.46,1.66,.335,.24,8,.06);svjetlotijelo('#ff4a12',5,[(.338,0),(.346,.018),(.33,.036)],7.985,15.875,1.69,40,cvor='zar');svjetlotijelo('#ff5a1a',3.5,[(0,.012),(.1,.01),(.17,0)],8.01,15.87,1.9,24,cvor='zar');natpis('opusak',7.2,14.85,rz=10,stalak=True);sudar(7.2,14.85,.13)
    bok_tramvaja()
    model('street_lamp_01',3.2,16.95,0,20,1,tri=7000);sudar(3.2,16.95,.2);tocka((3.2,16.95,3.45),260,.12,'t');model('street_lamp_01',8.5,14.62,0,60,1,tri=7000);sudar(8.5,14.62,.2);tocka((8.5,14.62,3.45),230,.12,'t')
    svjetlotijelo('#ffc98a',7,[(0,3.28),(.06,3.34),(.07,3.5),(0,3.6)],3.2,16.95,0,10);svjetlotijelo('#ffc98a',7,[(0,3.28),(.06,3.34),(.07,3.5),(0,3.6)],8.5,14.62,0,10)
    kanta(8.42,13.15);sudar(8.3,13.1,.72)
    for x,y,z,r,q in((7.92,12.72,0,20,1.05),(7.86,13.3,0,140,1.2),(8.5,12.55,0,75,1.1),(8.35,13.78,0,250,1.15),(8.55,13.72,.3,15,.75)):model('trashbag',x,y,z,r,q)
    K=figura(6.95,16.35,-60,0,'mobitel',spol=1,dob=.55,tez=.6,kosa='short01',odj=['male_casualsuit06','shoes02'],cvor=None);sudar(6.95,16.35,.2);K and mobitel(K)
    povrsina((4.5,14.5,6.1),(4.5,14.5,0),620,8,13,(.5,.62,1.0))
    snop((6.6,11.4,6.0),(5.9,9.0,.8),260,44,'h');snop((3.9,12.2,5.9),(2.0,13.4,.2),300,28,'t');snop((5.6,14.6,6.0),(7.9,15.9,1),260,26,'n');snop((3.6,15.3,2.4),(.8,15.4,4.2),80,44,'t');snop((3.8,20.6,5.9),(1.2,19.5,.5),240,32,'t');snop((5.2,16.4,6.0),(5.7,18.4,0),260,30,'n');snop((6.4,10.7,6),(6.75,12.45,.4),150,24,'n');snop((6.6,20.6,5.8),(8.5,18.2,2),120,26,'n')
