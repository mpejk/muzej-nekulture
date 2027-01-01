# Plaža u 6:12: pijesak s iskopanom rupom, ručnici bačeni jedan preko drugoga, luftići, gumenjaci i smeće. Sunce tek izlazi
from alat import *
RX,RY,RR=22.95,2.7,.62;KX0,KY0,KX1,KY1=19.1,.12,26.45,4.95;KO=.025
M.update({'nebo':dict(b='#8288ad',h=.95),'vinilplav':dict(b='#2f78b8',h=.24),'vinilzut':dict(b='#f0bf3a',h=.24),'vinilroza':dict(b='#ee7fa0',h=.24),'vinilbijel':dict(b='#eef0ee',h=.24),'vinilnar':dict(b='#ef6a2b',h=.28),'vinilsiv':dict(b='#737a80',h=.35),'vinilzelen':dict(b='#3f9c6a',h=.24),'stiropor':dict(b='#f2f3f1',h=.6)})
gl=lambda t:(lambda u:u*u*(3-2*u))(max(0.,min(1.,t)))
def tlo(x,y):
    """Visina pijeska: prema posjetitelju pada na pod, u sredini je rupa, a iskopani pijesak nabacan je pokraj"""
    b=(.135+.018*math.sin(x*2.1+y*1.3)+.014*math.sin(x*4.7-y*3.1)+.007*math.sin(x*11+y*9))*gl((26.4-x)/.75)*gl((4.9-y)/.75);d=math.hypot(x-RX,(y-RY)*1.1)*(1+.07*math.sin(5*math.atan2(y-RY,x-RX)))
    h=b*gl((d-.42)/.4)+.012*(1-gl((d-.42)/.4));h+=.085*math.exp(-((d-.96)/.17)**2);h+=.25*math.exp(-((x-24.05)**2+(y-2.2)**2*1.5)/.1)+.12*math.exp(-((x-23.75)**2+(y-3.05)**2)/.07);return h
class Hrpa:
    """Pamti visinu svega što je već bačeno, da sljedeće padne preko toga"""
    def __init__(s):
        s.nx=int((KX1-KX0)/KO)+1;s.ny=int((KY1-KY0)/KO)+1;s.h=np.array([[tlo(KX0+i*KO,KY0+j*KO) for i in range(s.nx)] for j in range(s.ny)],np.float32)
    def z(s,x,y,r=2):
        i,j=int((x-KX0)/KO),int((y-KY0)/KO);a=s.h[max(0,j-r):max(0,j+r+1),max(0,i-r):max(0,i+r+1)];return float(a.max()) if a.size else 0.
    def digni(s,P,Z):
        for (x,y),z in zip(P,Z):
            i,j=int((x-KX0)/KO),int((y-KY0)/KO)
            if 0<=i<s.nx and 0<=j<s.ny:s.h[j,i]=max(s.h[j,i],z)
def rucnik_(H,g,x,y,rz,w,l,m1,m2,uz,zguz=1.,pod=None):
    nx,ny=18,38;a=D(rz);ca,sa=math.cos(a),math.sin(a);N=[(g.uniform(0,2*PI),g.uniform(-.55,.55),g.uniform(.02,.055)*zguz,g.uniform(.035,.07)) for _ in range(g.randint(4,7))];k=g.choice((0,1,2,3)) if g.random()<.6 else None;kl=g.uniform(.25,.5);V_=[];G=[]
    for b in range(ny+1):
        for q in range(nx+1):
            u,v=(q/nx-.5)*w,(b/ny-.5)*l;dz=.0;su=sv=0
            for f,c,am,sr in N:
                d=u*math.cos(f)+v*math.sin(f)-c;e=math.exp(-(d/sr)**2);dz+=am*e;p=sr*1.1*math.tanh(d/sr)*(am/.05);su-=p*math.cos(f);sv-=p*math.sin(f)
            prek=0
            if k is not None:
                # jedan kut je prebačen preko ručnika
                s1,s2=(1 if k&1 else -1),(1 if k&2 else -1);d=(s1*u/(w/2)*w/2+s2*v-(l/2+w/2-kl))/1.41421
                if d>0:u-=2*d*s1/1.41421;v-=2*d*s2/1.41421;prek=.022+.02*min(1,d*6)
            u+=su*.55;v+=sv*.55;X,Y=x+u*ca-v*sa,y+u*sa+v*ca;V_.append((X,Y,dz+prek+.006*math.sin(u*31+v*17)+.005*math.sin(v*43)))
    Z=[H.z(min(KX1-.05,max(KX0+.05,X)),min(KY1-.05,max(KY0+.05,Y)),1)+.012+dz for X,Y,dz in V_];Z=np.array(Z).reshape(ny+1,nx+1)
    for _ in range(2):Q=Z.copy();Q[1:-1,1:-1]=.5*Z[1:-1,1:-1]+.125*(Z[:-2,1:-1]+Z[2:,1:-1]+Z[1:-1,:-2]+Z[1:-1,2:]);Z=np.maximum(Q,Z-.01)
    Z=Z.ravel();vs=[(X,Y,float(z)) for (X,Y,_),z in zip(V_,Z)];B={m1:[],m2:[]}
    for b in range(ny):
        for q in range(nx):
            c={0:b%6<2,1:q%6<2,2:b in(2,3,6,7,ny-3,ny-4,ny-7,ny-8),3:(b//5+q//5)%2==0,4:False}[uz];i=b*(nx+1)+q;B[m2 if c else m1].append((i,i+1,i+nx+2,i+nx+1))
    for m,fs in B.items():
        if fs:mreza(m,vs,fs+[f[::-1] for f in fs] if False else fs,True,vrsta='vx')
    P=[];Zp=[]
    for b in range(ny):
        for q in range(nx):
            i=b*(nx+1)+q
            for s in(0,.5):
                for t in(0,.5):P.append((vs[i][0]*(1-s)*(1-t)+vs[i+1][0]*s*(1-t)+vs[i+nx+1][0]*(1-s)*t+vs[i+nx+2][0]*s*t,vs[i][1]*(1-s)*(1-t)+vs[i+1][1]*s*(1-t)+vs[i+nx+1][1]*(1-s)*t+vs[i+nx+2][1]*s*t));Zp.append(vs[i][2])
    H.digni(P,Zp)
def luftic(T,m1,m2,ispuhan=0):
    nx,ny=30,24;w,l=.7,1.85;vs=[];B={m1:[],m2:[]}
    for b in range(ny+1):
        for q in range(nx+1):
            u,v=q/nx,b/ny;r=abs(math.sin(PI*5*u))**.55;k=min(1,min(v,1-v)*9)**.5;z=.05+(.085*(1-ispuhan)+.012)*r*k+(.05*gl((v-.8)/.05)*(1-ispuhan)*k if v>.8 else 0)
            if q in(0,nx) or b in(0,ny):z=.05
            vs.append(((u-.5)*w,(v-.5)*l,z))
    n=len(vs);vs+=[(x,y,.1-z if 0 else .05-(z-.05)*.6) for x,y,z in vs]
    for b in range(ny):
        for q in range(nx):i=b*(nx+1)+q;f=(i,i+1,i+nx+2,i+nx+1);B[m1 if (q//6)%2==0 else m2]+=[f,tuple(a+n for a in f[::-1])]
    for m,fs in B.items():mreza(m,vs,fs,True,T=T)
    return T
def slauf(T,m1,m2,R=.33,r=.095):
    for k in range(8):o=cijev(m1 if k%2 else m2,[(R*math.cos(2*PI*(k+j/4)/8),R*math.sin(2*PI*(k+j/4)/8),r) for j in range(5)],r,12);o.matrix_world=T@o.matrix_world
def gumenjak(T,m,m2):
    n0=len(SVE);cijev(m,[(-.42,-1.02,.17),(-.45,-.5,.17),(-.44,.2,.17),(-.34,.68,.2),(0,1.0,.27),(.34,.68,.2),(.44,.2,.17),(.45,-.5,.17),(.42,-1.02,.17)],lambda t:.165*(1-.45*max(0,abs(t-.5)*2-.93)/.07),16,glat=4)
    cijev(m2,[(-.58,-.9,.2),(-.61,-.4,.2),(-.6,.2,.2),(-.48,.72,.24),(0,1.13,.32),(.48,.72,.24),(.6,.2,.2),(.61,-.4,.2),(.58,-.9,.2)],.016,6,glat=4)
    kutija('vinilsiv',0,-.12,.07,.66,1.6,.03,rub=.01,vrsta='vx');kutija('hrast',0,-.86,.2,.62,.045,.36,rub=.006,vrsta='vx');kutija('hrast',0,-.1,.29,.66,.2,.03,rub=.006,vrsta='vx')
    for s in(-1,1):cijev('hrast',[(s*.2,-.95,.34),(s*.3,.75,.36)],.018,8);kutija('hrast',s*.31,.9,.36,.13,.36,.014,-3*s,rub=.004,vrsta='vx')
    for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
def limenka(x,y,z,rz,m,lezi=True):
    T=TR(x,y,z+(.033 if lezi else 0),rz,90 if lezi else 0)
    for mt,p in((m,[(.031,.008),(.033,.014),(.033,.1),(.029,.111)]),('celik',[(0,.004),(.027,.003),(.031,.008)]),('celik',[(.029,.111),(.026,.113),(.024,.109),(0,.109)])):o=okretno(mt,p,0,0,0,14);o.matrix_world=T
def boca(x,y,z,rz,m='staklorub',cep='vinilplav'):
    T=TR(x,y,z+.034,rz,90)
    for mt,p in((m,[(0,0),(.03,.002),(.034,.012),(.034,.15),(.03,.175),(.014,.215),(.013,.232)]),(cep,[(.015,.228),(.016,.25),(0,.25)]),('papir',[(.0346,.07),(.0346,.125)])):o=okretno(mt,p,0,0,0,14);o.matrix_world=T
def japanke(H,x,y,rz,m,raz=.14,g=None):
    for s in(-1,1):
        a=rz+(g.uniform(-45,45) if g else 0);T=TR(x+s*raz*math.cos(D(rz)),y+s*raz*math.sin(D(rz)),H.z(x+s*raz*math.cos(D(rz)),y+s*raz*math.sin(D(rz)),3)+.014,a);n0=len(SVE);izvuci(m,[(.045*math.cos(t)*(1-.16*math.sin(t)),.128*math.sin(t)) for t in [2*PI*i/18 for i in range(18)]],.02,TR(0,0,0,0,-90));cijev('crno',[(-.04,-.01,.012),(-.03,.04,.045),(0,.075,.02),(.03,.04,.045),(.04,-.01,.012)],.0055,6,glat=3)
        for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
def suncobran(x,y,z,nagib,rz,m1,m2,h=2.2,otvoren=False):
    n0=len(SVE);cijev('bijelo',[(0,0,-.05),(0,0,h)],.019,10)
    if otvoren:
        for q in range(8):
            vs=[(0,0,h+.02)]+[(r*math.cos(2*PI*(q+k/4)/8),r*math.sin(2*PI*(q+k/4)/8),h-.42*r**1.7) for r in(.34,.68,1.02) for k in range(5)];fs=[(0,1+k,2+k) for k in range(4)]+[(1+5*j+k,1+5*(j+1)+k,2+5*(j+1)+k,2+5*j+k) for j in range(2) for k in range(4)];mreza(m1 if q%2 else m2,vs,fs,False);cijev('celik',[(0,0,h-.5),(.55*math.cos(2*PI*q/8),.55*math.sin(2*PI*q/8),h-.18)],.006,5)
    else:
        for q in range(12):
            a0,a1=2*PI*q/12,2*PI*(q+1)/12;vs=[];L_=((.1,1.05),(.088,1.3),(.075,1.45),(.082,1.6),(.05,1.95),(.02,h))
            for r,z_ in L_:
                for k in range(3):a=a0+(a1-a0)*k/2;rr=r*(1.25 if k==1 else .72);vs.append((rr*math.cos(a),rr*math.sin(a),z_))
            mreza(m1 if q%2 else m2,vs,[(3*j+k,3*j+k+1,3*j+k+4,3*j+k+3) for j in range(len(L_)-1) for k in range(2)],True)
        cijev('bijelo',[(.085*math.cos(t),.085*math.sin(t),1.45) for t in [2*PI*i/12 for i in range(13)]],.008,6)
    T=TR(x,y,z,rz,nagib)
    for o in SVE[n0:]:o.matrix_world=T@o.matrix_world
def plaza():
    nx,ny=104,68;vs=[(KX0+(KX1-KX0)*i/nx,KY0+(KY1-KY0)*j/ny) for j in range(ny+1) for i in range(nx+1)];vs=[(x,y,tlo(x,y)+.002) for x,y in vs];mreza('pijesak',vs,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],True,vrsta='lm')
    H=Hrpa();g=random.Random(12);C=['platnocrveno','platnoplavo','platnozuto','platnozeleno','platnoroza','platno']
    L=[(20.05,1.15,64),(21.2,.95,8),(20.3,2.55,112),(21.45,2.15,-24),(20.0,3.75,31),(21.3,3.75,-68),(22.4,4.05,82),(23.5,4.0,17),(22.5,1.0,-51),(24.0,1.05,74),(25.1,1.35,-14),(25.3,2.75,41),(24.75,3.85,-77),(20.9,1.75,-83),(21.0,3.2,3),(24.9,2.1,104),(23.55,.75,-8),(22.0,3.35,48),(25.0,3.3,22),(23.9,4.25,-36),(25.55,2.35,-58),(20.6,3.3,-15),(22.75,4.3,-8),(24.55,2.75,66)]
    for i,(x,y,rz) in enumerate(L):rucnik_(H,g,x,y,rz,g.choice((.72,.8,.88)),g.choice((1.45,1.6,1.75)),C[(i*2+i//3)%6],C[(i*2+i//3+(1 if i%2 else 5))%6],i%5,1.1)
    # luftići: dva su bačena preko ručnika, jedan je naslonjen na zid, a jedan je preko noći ostao bez zraka
    for x,y,rz,rx,ry,m1,m2,isp in((20.35,3.1,-38,4,-5,'vinilplav','vinilbijel',0),(24.75,3.1,58,-3,6,'vinilroza','vinilbijel',0),(21.9,.85,80,2,3,'vinilzut','vinilnar',.9)):z=max(H.z(x+a*math.cos(D(rz))-b*math.sin(D(rz)),y+a*math.sin(D(rz))+b*math.cos(D(rz)),3) for a in(-.3,0,.3) for b in(-.8,-.4,0,.4,.8));luftic(TR(x,y,z-.01+(.02 if not isp else 0),rz,rx,ry),m1,m2,isp);H.digni([(x+a*math.cos(D(rz))-b*math.sin(D(rz)),y+a*math.sin(D(rz))+b*math.cos(D(rz))) for a in np.arange(-.34,.35,.02) for b in np.arange(-.9,.91,.02)],[z+.12]*9999)
    luftic(TR(19.36,2.1,1.03,-90,76,0),'vinilzelen','vinilbijel')
    gumenjak(TR(21.05,1.75,H.z(21.05,1.75,14)-.02,38,3,-4),'vinilnar','vinilbijel');gumenjak(TR(25.35,1.15,H.z(25.35,1.15,10)+.36,-62,184,6,.84),'vinilplav','vinilbijel')
    slauf(TR(24.15,3.85,H.z(24.15,3.85,10)-.01,0,7,-5),'vinilroza','vinilbijel');slauf(TR(25.72,2.05,.2,20,18,8,.9),'crveno','vinilbijel');slauf(TR(21.1,1.55,H.z(21.05,1.75,14)+.3,0,24,12,.8),'vinilzut','vinilzelen',.3,.09)
    suncobran(25.72,2.05,.1,5,40,'platnocrveno','platno');suncobran(19.75,1.75,.1,-9,-20,'platnozuto','platno');suncobran(21.2,4.55,.5,101,68,'platnoplavo','platno',1.75,True)
    # gumenjak je lokotom vezan za suncobran
    for i in range(15):t=i/14;cijev('celik',[(25.52+.19*t+.012*math.cos(a+i%2*PI/2),1.62+.42*t+.018*math.sin(a),.36+.28*math.sin(t*PI/2)-.09*math.sin(PI*t)+.01*math.sin(a+i%2*PI/2)) for a in [2*PI*q/8 for q in range(9)]],.0045,5)
    kutija('mesing',25.7,2.0,.58,.05,.03,.045,20,rub=.006,vrsta='vx');cijev('celik',[(25.685,2.0,.6),(25.685,2.0,.63),(25.7,2.0,.645),(25.715,2.0,.63),(25.715,2.0,.6)],.005,6,glat=3)
    # rupa puna smeća
    R=random.Random(4)
    for i in range(22):a,r=R.uniform(0,2*PI),R.uniform(0,.62)*(1 if i<16 else 1.7);x,y=RX+r*math.cos(a),RY+r*math.sin(a);limenka(x,y,tlo(x,y)+.03*(i%3),R.uniform(0,360),('vinilplav','crveno','vinilzelen','celik')[i%4])
    for i in range(13):a,r=R.uniform(0,2*PI),R.uniform(.05,.6)*(1 if i<10 else 1.7);x,y=RX+r*math.cos(a),RY+r*math.sin(a);boca(x,y,tlo(x,y)+.02+.03*(i%2),R.uniform(0,360),('staklorub','vinilzelen')[i%3==0],('vinilplav','crveno')[i%2])
    for i,(x,y,rz) in enumerate(((22.8,2.95,20),(23.2,2.5,140),(22.62,2.45,250),(23.72,3.3,80),(22.35,3.0,10))):
        T=TR(x,y,tlo(x,y)+.035+.02*(i%2),rz,R.uniform(-30,30))
        for m,r0,r1 in(('platnozeleno',.14,.02),('vinilbijel',.122,.012),('crveno',.11,.01)):o=cijev(m,[(r0*math.cos(PI*q/8),0,r0*math.sin(PI*q/8)-.03) for q in range(9)],r1,7);o.matrix_world=T
    for i,(x,y) in enumerate(((23.05,2.95),(22.7,2.72),(23.3,2.85),(22.25,2.6),(24.3,3.45))):
        vs=[((a/5-.5)*.15,(b/7-.5)*.22,.012+.022*R.random()) for b in range(8) for a in range(6)];mreza(('zlato','vinilnar','vinilplav','celik','crveno')[i],vs,[(b*6+a,b*6+a+1,b*6+a+7,b*6+a+6) for b in range(7) for a in range(5)]+[(b*6+a,b*6+a+6,b*6+a+7,b*6+a+1) for b in range(7) for a in range(5)],False,T=TR(x,y,tlo(x,y)+.05,R.uniform(0,360),R.uniform(-22,22),R.uniform(-22,22)))
    for x,y,rz in((22.9,2.35,50),(23.35,3.15,200),(22.55,2.95,300)):o=okretno('papir',[(0,.002),(.03,0),(.042,.1),(.04,.1),(.029,.004),(0,.004)],0,0,0,16);o.matrix_world=TR(x,y,tlo(x,y)+.045,rz,86)
    model('trashbag',23.3,2.55,tlo(23.3,2.55)-.02,70,.6);kutija('filtar',22.72,2.6,tlo(22.72,2.6)+.07,.33,.33,.035,24,rub=.003,rx=12,vrsta='vx');kutija('filtar',22.6,2.8,tlo(22.6,2.8)+.15,.33,.33,.008,24,rub=0,rx=66,vrsta='vx')
    for i in range(46):a,r=R.uniform(0,2*PI),R.uniform(.3,1.25);x,y=RX+r*math.cos(a),RY+r*math.sin(a)*.9;z=H.z(x,y,0)+.006;b=R.uniform(0,2*PI);cijev('filtar' if i%3 else 'papir',[(x,y,z),(x+.028*math.cos(b),y+.028*math.sin(b),z+.004)],.0042,6)
    # lopatica zabodena u hrpu, kantica prevrnuta
    cijev('crveno',[(24.05,2.2,.34),(24.0,2.14,.72)],.014,8);cijev('crveno',[(23.95,2.16,.72),(24.05,2.12,.72)],.014,8);kutija('crveno',24.06,2.215,.33,.13,.02,.17,10,rub=.006,rx=-8,vrsta='vx');o=okretno('vinilplav',[(0,0),(.08,0),(.108,.19),(.113,.19),(.113,.2),(.1,.2),(.074,.008),(0,.008)],0,0,0,22);o.matrix_world=TR(23.72,1.72,.27,130,82)
    for x,y,rz,m in((22.05,2.35,30,'vinilnar'),(24.45,4.45,-20,'vinilplav'),(20.75,4.2,100,'vinilroza'),(25.85,3.3,60,'vinilzelen'),(23.1,1.35,160,'crno'),(19.9,2.2,10,'vinilzut')):japanke(H,x,y,rz,m,.1,g)
    # ručni frižider, lopta i kamenje na kutovima ručnika
    z=H.z(25.9,4.15,8);kutija('vinilplav',25.8,4.2,z+.15,.46,.3,.3,24,rub=.02,vrsta='vx');kutija('vinilbijel',25.8,4.2,z+.325,.49,.33,.06,24,rub=.02,vrsta='vx');cijev('vinilbijel',[(25.6,4.1,z+.26),(25.62,4.1,z+.42),(25.98,4.28,z+.42),(25.99,4.29,z+.26)],.012,8);limenka(25.75,4.18,z+.355,0,'crveno',False)
    for k in range(6):
        vs=[];fs=[]
        for a in range(5):
            for b in range(9):t,f=(k+a/4)*PI/3,b/8*PI;vs.append((.15*math.sin(f)*math.cos(t),.15*math.sin(f)*math.sin(t),.15*math.cos(f)))
        mreza(('crveno','vinilbijel','vinilplav')[k%3],vs,[(a*9+b,a*9+b+1,(a+1)*9+b+1,(a+1)*9+b) for a in range(4) for b in range(8)],True,T=TR(22.75,3.75,H.z(22.75,3.75,4)+.145,30,35))
    for i,(x,y) in enumerate(((24.2,4.3),(23.1,4.35),(21.9,4.5),(25.5,3.5),(20.5,4.45),(24.6,1.7))):o=okretno('beton',[(0,0),(.05,.004),(.066,.028),(.045,.055),(0,.064)],0,0,0,12);o.matrix_world=TR(x,y,H.z(x,y,2)-.004,i*50,0,0,(1,.72,.9))
    # „Zauzeto”
    for s in(-1,1):cijev('hrast',[(24.0+.1*s,4.62,0),(24.0+.1*s,4.62,.36)],.01,6)
    zidna('zauzeto',24.0,4.62,.47,.44,.28,172,deb=.008,okvir='filtar',nu=3,nv=2);sudar(19.1,.1,26.4,4.72);return H
