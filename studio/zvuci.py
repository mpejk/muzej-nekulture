# Slaže sve zvukove muzeja u stranica/z. Pokretanje: zvuci.py e|a|k|g|spoji
from zalat import *
import re
def truba(d,f=(415,523),g=.8):
    t=T(d);o=sum(np.tanh(2.2*np.sin(2*np.pi*q*t+.5*np.sin(2*np.pi*q*2*t))) for q in f);return rub(filt(o,250,5200),.012,.07)*g*.4
def klik(f=2600,d=.03,g=.5):return rub((filt(sum_(d),f*.6,f*1.8)*np.exp(-T(d)*260)+.5*np.sin(2*np.pi*f*.24*T(d))*np.exp(-T(d)*190)),.0005,.004)*g
def papir(d=.35):
    e=np.zeros(int(d*SR))
    for _ in range(int(38*d/.35)):i=rng.integers(0,len(e)-900);e[i:i+900]+=np.exp(-np.arange(900)/rng.uniform(60,260))*rng.uniform(.2,1)
    return rub(filt(sum_(d),2200,9500)*e*(1-T(d)/d)**.4,.01,.05)*.25
def skolsko(d=3.4):
    t=T(d);o=np.zeros(len(t));u=zvono_(1180,.5,((1,1,1),(1.47,.5,.8),(2.09,.6,.7),(2.56,.4,.5),(3.9,.3,.3)),.16)
    for i in range(int((d-.5)*21)):dod(o,i/21,u*(.9+.1*(-1)**i))
    return rub(o,.002,.2)*.18
def lom():
    o=np.zeros(int(1.3*SR));dod(o,0,filt(sum_(.25),90,1400)*np.exp(-T(.25)*18),.9)
    for i,(f,g) in enumerate([(640,.5),(1130,.4),(1870,.35),(2740,.3)]):dod(o,.02+.13*i*(i>1),zvono_(f,.7,tau=.14),g)
    dod(o,.34,filt(sum_(.2),150,2400)*np.exp(-T(.2)*24),.5);return rub(o)*.5
def busilica(d=1.5):
    t=T(d);r=np.minimum(1,t/.18)*np.minimum(1,(d-t)/.22);ph=2*np.pi*np.cumsum(60+150*r+6*np.sin(2*np.pi*7*t))/SR;o=sum(np.sin(ph*h)/h**.6 for h in(1,2,3,5,8,13))+.6*np.sin(ph*9.3)+filt(sum_(d),500,5200)*.7*r;return rub(filt(np.tanh(o*.7),120,6500)*r,.01,.05)*.32
def uzdah(d=.95,g=.3):
    t=T(d);e=np.sin(np.pi*np.minimum(1,t/d)**.55)**2;o=sum(filt(sum_(d),f*.86,f*1.16)*a for f,a in((620,1),(1080,.7),(2450,.35)));return o*e*g
def gnjec():
    o=np.zeros(int(.5*SR))
    for i in range(16):d=rng.uniform(.02,.06);t=T(d);f=rng.uniform(160,420);dod(o,rng.uniform(0,.3),np.sin(2*np.pi*(f*t+f*9*t*t))*np.sin(np.pi*t/d),rng.uniform(.2,.6))
    return rub(o+filt(sum_(.5),200,1500)*.22*np.exp(-T(.5)*11),.003,.1)*.6
def korak(i):
    d=.16;t=T(d);p=filt(sum_(d),60,260)*np.exp(-t*42)*1.3+filt(sum_(d),900+i*120,3200)*np.exp(-t*95)*.35;q=np.zeros(int(.24*SR));dod(q,0,p);dod(q,.055+.006*(i%3),filt(sum_(.09),300,2600)*np.exp(-T(.09)*60),.3);return rub(q,.001,.05)*.55
telefon=lambda:rub(rez(uc('zvo3'),.35,2.1),.01,.1)
def prdez():return rub(rez(uc('prd4'),.1,2.5),.01,.25)
def efekti():
    import zlib
    E={};[E.__setitem__(f'korak#{i}',korak(i)) for i in range(6)];[E.__setitem__(f'papir#{i}',papir(.28+.07*i)) for i in range(3)]
    sta=T(.5);E['klik']=klik();E['prekidac']=np.concatenate([klik(1900,.04),np.zeros(900),klik(1300,.04,.4)]);E['zvono']=skolsko();E['truba#0']=truba(.42);E['truba#1']=np.concatenate([truba(.18),np.zeros(3800),truba(.62)]);E['truba#2']=truba(.8,(370,466))
    t=T(.75);E['interfon']=rub(filt(np.sign(np.sin(2*np.pi*98*t))+.5*np.sign(np.sin(2*np.pi*196.5*t)),180,2600),.01,.05)*.16;E['zmigavac']=np.concatenate([klik(1500,.03,.34),np.zeros(int(.3*SR)),klik(1150,.03,.28)])
    E['gnjec']=gnjec();E['vrecica#0']=rms(rub(rez(uc('vre3'),.1,1.5)),.1);E['vrecica#1']=rms(rub(rez(uc('vre2'),.1,1.5)),.1);E['srk#0']=rms(rub(rez(uc('srk1'),.1,1.05)),.12);E['srk#1']=rms(rub(rez(uc('srk3'),2.3,4.3)),.12);E['podrig#0']=rms(tiho_rez(uc('pod1')),.14);E['podrig#1']=rms(tiho_rez(uc('pod2')),.14);E['zvac']=rms(rub(rez(uc('zva2'),.3,2.4)),.1);E['busilica']=busilica()
    E['ding']=zvono_(1318,1.1,tau=.35)*.3;o=np.zeros(int(1.25*SR));tt=T(1.1);dod(o,0,filt(sum_(1.1),90,900)*np.sin(np.pi*tt/1.1)**.6,.2);dod(o,1.04,filt(sum_(.16),60,500)*np.exp(-T(.16)*30),.8);E['liftvrata']=rub(o)
    o=np.zeros(int(1.3*SR));dod(o,0,klik(1700,.05,.7));dod(o,.09,klik(2300,.04,.6));dod(o,.17,zvono_(2110,1.,tau=.3),.3);dod(o,.2,zvono_(2640,1.,tau=.28),.25);dod(o,.35,filt(sum_(.3),200,2400)*np.exp(-T(.3)*9),.25);E['kasa']=rub(o);E['zvonce']=zvono_(2350,1.3,tau=.4)*.34
    o=np.zeros(int(1.*SR))
    for i in range(5):
        d=rng.uniform(.09,.17);tt=T(d);dod(o,.02+i*.19,(filt(sum_(d),2200,6500)*.5+.18*np.sin(2*np.pi*(1900+300*i%700)*tt+5*np.sin(2*np.pi*31*tt)))*np.sin(np.pi*tt/d)**.5,.3)
    E['flomaster']=rub(o);E['okidac']=np.concatenate([klik(3100,.05,.7),np.zeros(2300),klik(2200,.05,.5)]);o=np.zeros(int(.45*SR));dod(o,0,filt(sum_(.12),60,420)*np.exp(-T(.12)*40),2.2);dod(o,.16,papir(.22),1);E['zig']=rub(o)
    cin=lambda f,g:zvono_(f,.5,((1,1,1),(1.58,.6,.7),(2.41,.45,.5),(3.3,.2,.3)),.07)*g;o=np.zeros(int(.8*SR));dod(o,0,cin(2240,.34));dod(o,.03,filt(sum_(.1),100,700)*np.exp(-T(.1)*50),.8);dod(o,.24,cin(3050,.2));dod(o,.31,cin(2990,.13));E['salica']=rub(o);E['stop']=np.concatenate([zvono_(1480,.3,tau=.2)*.34,zvono_(1480,.9,tau=.3)*.34]);E['uzdah#0']=uzdah();E['uzdah#1']=uzdah(1.2,.26);E['prdez']=rms(prdez(),.12)
    L=[];R=[];t=0.
    for k,x in E.items():L+=[x,np.zeros(int(.12*SR))];R.append([round(t,3),round(t+len(x)/SR,3),k]);t+=len(x)/SR+.12
    zapis('e',{'e':{'d':mp3('e',np.concatenate(L),64),'r':R}});print('efekti',round(t,1),'s')

def ambijent():
    P={};N=12.;J=lambda d:np.stack([sum_(d),sum_(d)]);D=N+1.5;tt=T(D)
    def zid(x,hi):return np.stack([filt(q,None,hi) for q in (x if x.ndim==2 else [x,x])])
    def s2(x,razmak=3.1):n=int(D*SR);r=int(razmak*SR);return np.stack([np.resize(x,n+r)[:n],np.resize(x,n+r)[r:r+n]])
    zam=filt(uc('zam1'),90,7000);pub=uc('pub1');zam=rms(zam,.1);pub=rms(pub,.1);soba=lambda g,hi=420:np.stack([filt(sum_(D),40,hi)*g for _ in(0,1)])
    def sp(k,x,g=1.,**o):P['a/'+k]={'d':petlja_mp3('a/'+k,np.asarray(x)*g,N,br=o.pop('br',56),stereo=True,sr=32000),'r':[]}
    sp('P',zid(s2(zam),2600)*.5+soba(.02));u=soba(.05,500)+zid(J(D),900)*.012*(1+.8*np.sin(2*np.pi*tt/N*2+1));pas=filt(uc('pas1'),200,1800);X=np.zeros((2,int(D*SR)));dod(X[0],3.,pas,.10);dod(X[1],3.05,pas,.05);auto=filt(sum_(4.),80,900)*np.sin(np.pi*T(4.)/4)**3;dod(X[1],6.5,auto,.10);dod(X[0],6.9,auto,.06);sp('U',u+X)
    tr=uc('tra1');a=int(20*SR);n=int(D*SR);tr=rms(tr[a:a+n+SR],.09);sp('T',np.stack([tr[:n],tr[SR//3:SR//3+n]])+zid(s2(zam),900)*.25,1.,br=64)
    sp('K',soba(.016,300)+zid(s2(zam),700)*.10)
    brum=.012*np.sin(2*np.pi*50*tt)+.006*np.sin(2*np.pi*150*tt);tv=filt(uc('pub1')[int(14*SR):][:n],120,520)*.5;sp('Z',soba(.014,350)+brum+np.stack([tv*.5,tv]))
    X=np.zeros((2,n))
    for i in range(26):
        f=rng.uniform(2600,5200);c=rng.integers(0,2);z=zvono_(f,.3,((1,1,1),(1.62,.6,.7),(2.7,.3,.4)),.05);q=rng.uniform(.1,N);dod(X[c],q,z,rng.uniform(.015,.06));dod(X[1-c],q+.004,z,.014)
    sp('B',X+zid(s2(zam),1700)*.30);tik=np.zeros(n)
    for i in range(int(D)):dod(tik,i+.2,klik(1900 if i%2 else 2300,.03,.11))
    neon=.010*np.sign(np.sin(2*np.pi*100*tt))+.004*np.sin(2*np.pi*400*tt);sp('S',zid(np.stack([neon,neon]),1800)+soba(.012)+np.stack([tik*.6,tik]));sp('H',soba(.02,260));sp('G',soba(.016,240)+np.stack([tik*.5,tik*.3]));sp('O',soba(.014,200)+.004*np.sin(2*np.pi*58.3*tt)*(1+.5*np.sin(2*np.pi*tt/N)))
    v=np.zeros(n)
    for f,g in((110,.5),(165.2,.3),(220.7,.22),(277.9,.12)):v+=g*np.sin(2*np.pi*f*tt+np.sin(2*np.pi*tt/N*2+f))*(1+.5*np.sin(2*np.pi*tt/N*(1+int(f)%3)+f))
    sp('V',np.stack([v,np.roll(v,900)])*.022+soba(.010,300));vj=np.stack([filt(sum_(D),60,500)*(1+.7*np.sin(2*np.pi*tt/N*(2+c)+c)) for c in(0,1)]);sp('R1',vj*.03)
    val=np.stack([filt(sum_(D),150,2600)*(.12+np.maximum(0,np.sin(2*np.pi*tt/N*2+c*.5))**2.4) for c in(0,1)])*.05;gal=np.zeros(n)
    for q,f in((2.2,1500),(2.65,1420),(3.05,1350),(8.4,1560),(8.8,1440)):d=.3;t=T(d);dod(gal,q,np.sin(2*np.pi*np.cumsum(f*(1+.28*np.sin(np.pi*t/d)))/SR)*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*38*t)),.03)
    sp('R2',val+np.stack([gal,gal*.5]));vio=np.zeros(n);q=.3
    for i,s in enumerate(['G3','A3','H3','C4','D4','E4','F4','G4','F4','E4','F#4','D4','C4','H3','A#3','G3']):d=rng.uniform(.5,.72);dod(vio,q,gudalo(nota(s)*2**(rng.normal(0,.35)/12),d+.08,.011,.05,.06,5.),.6);q+=d+(.35 if i in(7,10) else 0)
    sp('R3',np.stack([filt(vio,200,1300)*.35,filt(vio,200,900)*.2])+soba(.010));sp('C',zid(s2(zam),3200)*.55+X*.5,1.);sp('gosti',s2(rms(filt(uc('zam1')[int(30*SR):][:int(20*SR)],150,8000),.1))*.9)
    # glazba u liftu
    bp=.5;M=np.zeros(n+SR);N2=24*bp;ak=[('F3','A3','C4','E4'),('D3','F3','A3','C4'),('G3','A#3','D4','F4'),('C3','E3','G3','A#3')]
    ep=lambda f,d:sum(a*np.sin(2*np.pi*f*h*T(d))*np.exp(-T(d)*(2.2+h*1.4)) for h,a in((1,1),(2,.35),(3,.12),(7,.04)))
    for b in range(7):
        c=ak[b%4] if b<6 else ak[0];[dod(M,b*2+o*bp,rub(ep(nota(s),.9),.004,.1),.075) for o in(0,1.5,3) for s in c];dod(M,b*2,ep(nota(c[0])/2,1.2),.16);dod(M,b*2+1,ep(nota(c[2])/2,1.),.12);[dod(M,b*2+o*bp,filt(sum_(.05),5000)*np.exp(-T(.05)*90),.035) for o in(0,.5,1,1.5,2,2.5,3,3.5)]
    for i,(q,s,d) in enumerate([(0,'C5',1),(1.,'A4',.5),(1.5,'E5',1.5),(4,'D5',1),(5,'C5',.5),(5.5,'A4',1.5),(8,'A#4',1),(9,'D5',.5),(9.5,'F5',1.5),(12,'E5',1),(13,'D5',.5),(13.5,'A#4',1.5),(16,'C5',1),(17,'A4',.5),(17.5,'E5',1.5),(20,'D5',1),(21,'F5',.5),(21.5,'E5',2)]):dod(M,q*bp,rub(np.sin(2*np.pi*nota(s)*T(d*bp+.15)+.3*np.sin(2*np.pi*5*T(d*bp+.15)))*np.exp(-T(d*bp+.15)*1.6),.02,.1),.11)
    y=filt(M[:n],200,3600);P['a/lift']={'d':petlja_mp3('a/lift',np.stack([y,np.roll(y,300)])*.55,N2,pret=.02,stereo=True),'r':[]};zapis('a',P);print('ambijent',len(P))

TITL=[('Mulen ruž','Moulin Rouge'),('Le petoman','Le Pétomane'),('Miksimus in lekto. Fateor, pekavimus, hospes. Si dices kvare? Nula matela fuit.','Miximus in lecto. Fateor, peccavimus, hospes. Si dices: quare? Nulla matella fuit.'),('pet a','5a'),('Pet a','5a'),('pet be','5b'),('Četiristo sedamnaest','417'),('četiristo sedamnaest','417'),('Dvije tisuće devetnaeste','2019.'),('He, mo, ro, idi','He-mo-ro-idi')]
def t_(s):
    for a,b in TITL:s=s.replace(a+'.',b+('' if b[-1]=='.' else '.')).replace(a,b)
    return s
def marseljeza():
    o=np.zeros(int(15.5*SR));b=.56;q=.05;izv=rez(uc('prd1'),3.9,6.9);L=[('D3',.25),('D3',.5),('D3',.25),('G3',1),('G3',1),('A3',1),('A3',1),('D4',1.5),('H3',.5),('G3',.75),('G3',.25),('H3',.75),('G3',.25),('E3',1),('C4',2),('A3',.75),('F#3',.25),('G3',2.4)]
    for s,d in L:dod(o,q,rms(ugodi(izv,nota(s),max(.11,d*b*.93),klizi=2.2 if d>2 else 0),.13));q+=d*b
    return rub(o[:int((q+.3)*SR)])
def lift_prdez():
    x=rez(uc('prd6'),6.15,8.9);return rms(rub(x,.05,.3),.085)
def oznaka(z):
    global _IV
    if z in('[ivana1]','[ivana2]'):return sf.read(f'{V2}/zv/{z[1:-1]}.wav')[0]
    return {'[lupa]':lambda:rms(lom(),.12),'[hrkanje]':lambda:rms(rub(rez(uc('hrk1'),.1,1.5) if rng.random()<.5 else rez(uc('hrk1'),8.4,9.9),.05,.2),.12),'[busilica]':busilica,'[lift-prdez]':lift_prdez,'[srk]':lambda:rms(rub(rez(uc('srk1'),.1,1.05)),.12),'[zvono-tel]':lambda:rms(telefon(),.09),'[pljesak]':lambda:rms(rub(rez(uc('plj2'),.2,5.6),.2,1.6),.11),'[smijeh]':lambda:sf.read(f'{V2}/zv/smijeh.wav')[0],'[prdez-kasalj]':lambda:(lambda a,b:(lambda o:(dod(o,0,a),dod(o,.62,b),o)[-1])(np.zeros(int(2.3*SR))))(rms(rez(uc('kas4'),.25,1.5),.12),rms(rub(rez(uc('prd4'),.1,1.2),.01,.2),.10)),'[marseljeza]':marseljeza,'[voda]':lambda:rms(rub(rez(uc('vod2'),4.7,8.6),.03,1.),.10)}[z]()
def recenice(t,x):
    """Vrijeme svake rečenice: razmjerno duljini, pomaknuto na najbližu tišinu"""
    R=[r for r in re.findall(r'[^.!?]+[.!?]+["”]?\s*',t) if r.strip()];J=[]
    for r in R:
        if J and len(J[-1])<22:J[-1]+=r
        else:J.append(r)
    d=len(x)/SR;n=sum(map(len,J));e=np.convolve(np.abs(x),np.ones(2200)/2200,'same');e/=np.percentile(e,90);B=[0.];k=0
    for r in J[:-1]:
        k+=len(r);c=k/n*d;a,b=int(max(B[-1]+.5,c-1.3)*SR),int(min(d-.2,c+1.3)*SR);q=np.arange(a,b,300);v=e[q]+.05*np.abs(q/SR-c);B.append(float(q[np.argmin(v)]/SR))
    B.append(d);return[[round(B[i],2),round(B[i+1]-(.05 if i<len(J)-1 else 0),2),J[i].strip()] for i in range(len(J))]
def govor():
    import govor as G;P,_=G.svi();O={};cit=lambda g,t:sf.read(G.reci(g,t))[0]
    def rec(k,t,g='N'):x=np.concatenate([np.zeros(2200),cit(g,t),np.zeros(6000)]);O[k]={'d':mp3(k,x,48),'r':[[a+.05,b+.05,g,t_(s)] for a,b,s in recenice(t,x[2200:-6000])]}
    for s,t in P['VODIC'].items():rec('v/'+s,t)
    rec('v/kraj',P['KRAJ_SATA']);rec('v/vratar',P['VRATAR'])
    for k,t in P['NADA'].items():rec('n/'+k,t)
    for id,s in P['SCENE'].items():
        L=[];R=[];t=.1;L.append(np.zeros(int(.1*SR)))
        for g,tx,st in s['r']:
            x=oznaka(g) if g[0]=='[' else cit(g,tx)
            if g[0]!='[' and len(x)>9*SR:
                R+=[[round(t+a,2),round(t+b,2),g,t_(q)] for a,b,q in recenice(tx,x)]
            else:R.append([round(t,2),round(t+len(x)/SR,2),g,t_(tx)])
            L+=[x,np.zeros(int(max(.05,st)*SR))];t+=len(x)/SR+max(.05,st)
        O['s/'+id]={'d':mp3('s/'+id,np.concatenate(L),56),'r':R}
    for q in P['IZLOSCI']:
        g=G.glas_izgovora(q);x=np.concatenate([np.zeros(1500),cit(g,q['i']),np.zeros(5000)]);O['i/'+q['id']]={'d':mp3('i/'+q['id'],x,48),'r':[[0,round(len(x)/SR,2),g,t_(q['i'])]]}
    def niz(k,Q):
        L=[];R=[];t=0.
        for g,tx in Q:x=cit(g,tx);R.append([round(t,2),round(t+len(x)/SR,2),g,t_(tx)]);L+=[x,np.zeros(int(.25*SR))];t+=len(x)/SR+.25
        O[k]={'d':mp3(k,np.concatenate(L),48),'r':R}
    niz('g',P['GURANJE']);niz('st',[('B',q[3]) for q in P['GESTE']]);niz('t',[(g,t) for g,t,_ in P['TRAM']]);niz('gu',[('N',t) for t in P['GUMB']]);zapis('g',O);print('govor',len(O),round(sum(o['d'] for o in O.values())),'s')

def koncert():
    U=[zlib_ for zlib_ in()];O=np.zeros((2,int(142*SR)));E=[];bio=set();NAZ={'p11':'Red 2, sjedalo 2: kašalj','p00':'Red 1, sjedalo 1: vrećica čipsa','p03':'Red 1, sjedalo 4: hrkanje','p04':'Red 1, sjedalo 5: mobitel','p14':'Red 2, sjedalo 5: podrig','p13':'Red 2, sjedalo 4: solist'};PAN={'p11':-.55,'p00':-.8,'p03':.2,'p04':.55,'p14':.5,'p13':.15,'p02':-.25,'s':-.1,'b':.35,'v':-.4}
    def st(ko,t,x,g=1.,d=None,j=1):
        p=PAN.get(ko,0);a=(p+1)*np.pi/4;dod(O[0],t,x,g*np.cos(a)*1.3);dod(O[1],t,x,g*np.sin(a)*1.3)
        if ko[0]=='p':
            r=[round(t,2),round(t+(d or len(x)/SR),2),ko,'' if ko in bio or ko not in NAZ else NAZ[ko]]+([j] if j!=1 else []);bio.add(ko);E.append(r)
    kas=[rms(x,.16) for x in(rub(rez(uc('kas4'),.28,.72)),rub(rez(uc('kas4'),.72,1.3)),rub(rez(uc('kas2'),1.95,2.6)),rub(rez(uc('kas1'),.5,1.0)))];vr=rms(uc('vre2'),.1);cips=[rub(rez(vr,a,a+.26),.003,.1) for a in(.3,.9,1.4,1.9,2.4,2.9)];hrk=uc('hrk1');HR=[rms(rub(rez(hrk,.05,1.45),.06,.3),.12),rms(rub(rez(hrk,8.35,9.8),.06,.3),.12)];sol=rez(uc('prd1'),3.9,6.9);bas=uc('prd7');pod=[rez(uc('pod2'),.1,.55),rez(uc('pod1'),.25,.8)]
    ring=lambda f,d:rub((np.sin(2*np.pi*f*T(d))+.35*np.sin(2*np.pi*2*f*T(d))+.2*np.sign(np.sin(2*np.pi*f*T(d))))*np.exp(-T(d)*3.2),.003,.03)*.13
    HA=[('D',('D3','A3','D4','F4')),('A',('A2','A3','C#4','E4')),('D',('D3','A3','D4','F4')),('C',('C3','G3','C4','E4')),('F',('F2','A3','C4','F4')),('C',('C3','G3','C4','E4')),('D',('D3','A3','D4','F4')),('A',('A2','A3','C#4','E4'))];HB=HA[:6]+[('DA',('D3','A3','D4','F4')),('D',('D3','A3','D4','F4'))]
    ME=[[('D4',0,1),('D4',1,1.5),('E4',2.5,.5)],[('C#4',0,1),('C#4',1,1.9)],[('D4',0,1),('D4',1,1.5),('E4',2.5,.5)],[('E4',0,1),('E4',1,1.9)],[('F4',0,1),('F4',1,1.5),('G4',2.5,.5)],[('E4',0,1),('E4',1,1.9)],[('D4',0,1),('D4',1,1.5),('E4',2.5,.5)],[('C#4',0,1),('C#4',1,1.9)]];MB=ME[:6]+[[('D4',0,1),('E4',1,1),('C#4',2,1)],[('D4',0,2.8)]]
    takt=lambda i:((HA,ME) if i<8 else (HB,MB))
    # uvod
    for q in(.8,1.15,1.5):st('s',q,klik(2400,.04,.8))
    ug=rms(rez(uc('uga1'),8.,14.2),.07);st('s',2.3,rub(ug,1.,1.2));st('p11',4.3,kas[0]);st('p11',4.75,kas[1]);st('p00',6.2,rub(rez(vr,.3,1.7)),1.1);st('p04',7.4,ring(nota('A5'),.25),1.6);st('p04',7.62,ring(nota('D6'),.5),1.6);[st('s',9.4+q,klik(2400,.04,.8)) for q in(0,.35)]
    def gud(t,i,b,g,kr=False,mel=True,piz=False):
        H,M=takt(i);c=H[i%8][1]
        if piz:[st('b',t+q*b,trzaj(nota(c[0]) if q==0 else nota(c[1+q]),1.1,.6),g*(1.1 if q==0 else .6)) for q in(0,1,2)]
        else:[st('b' if j<2 else 'v',t,gudalo(nota(s),3*b*(.5 if kr else .99),na=.05 if kr else .14),g*.5) for j,s in enumerate(c)]
        if mel:[st('v',t+a*b,gudalo(nota(s)*2,d*b*.97,na=.05),g*.75) for s,a,d in M[i%8]]
    t=10.6;b=.75
    for i in range(16):
        gud(t,i,b,.62,mel=i<8,piz=False);H,M=takt(i)
        if i%2==1:st('p11',t+2*b,kas[(i//2)%4],.8)
        if i>=3:[st('p00',t+(q+.5)*b,cips[(i+q)%6],.75) for q in((0,1,2) if i>=6 else (1,))]
        if i>=5 and i%2==1:st('p03',t,HR[(i//2)%2],.85)
        if i>=8:[st('p04',t+a*b,ring(nota(s)*2,min(.5,d*b)),.95) for s,a,d in M[i%8]]
        t+=3*b
    # solist
    for i in range(16):
        H,M=takt(i);gud(t,i,b,.55,mel=False,piz=True);[st('p13',t+a*b,rms(ugodi(sol,nota(s)/2,d*b*.94,klizi=1.5 if d>1.6 else 0),.15),1.15) for s,a,d in M[i%8]]
        if i>=4:st('p14',t,rms(ugodi(pod[i%2],nota(H[i%8][1][0])*(1 if H[i%8][1][0]!='F2' else 1),.34),.13),.8)
        if i>=8:[st('p00',t+(q+.5)*b,cips[(i+q)%6],.6) for q in(0,1,2)];(i%2 and st('p11',t+2*b,kas[(i//2)%4],.75))
        if i%4==3:st('p03',t+b,HR[i//4%2],.7)
        t+=3*b
    # svi zajedno
    b=.53
    for i in range(16):
        H,M=takt(i);c=H[i%8][1];gud(t,i,b,.6,kr=True,mel=True);ar=[c[1],c[2],c[3],c[2],c[1],c[2]];[st('p04',t+q*.5*b,ring(nota(s)*2*(2 if i>7 else 1),.24),.62) for q,s in enumerate(ar)];[st('p13',t+a*b,rms(ugodi(sol,nota(s)/2,d*b*.9),.15),1.) for s,a,d in M[i%8]];st('p14',t,rms(ugodi(pod[i%2],nota(c[0]),.3),.13),.8);st('p11',t+2*b,kas[i%4],.7);i%2 and st('p11',t+2.5*b,kas[(i+1)%4],.55);[st('p00',t+(q*.5+.25)*b,cips[(i+q)%6],.5) for q in range(1,6,2)];i%2==0 and st('p03',t,HR[i//2%2],.75);t+=3*b*(1 if i<14 else 1.12 if i==14 else 1.3)
    for s in('D2','D3','A3','D4','F#4','A4','D5'):st('v' if nota(s)>200 else 'b',t,gudalo(nota(s),3.4,na=.05,ot=.5),.5)
    st('p13',t,rms(ugodi(sol,nota('D3'),3.3,klizi=7),.16),1.25);st('p14',t,rms(ugodi(pod[1],nota('D2')*1.,.8),.13),1);st('p11',t,kas[1]);st('p03',t,HR[0],.9);st('p00',t,rub(rez(vr,.9,2.3)),.9);[st('p04',t+q*.13,ring(nota(s),.6),.8) for q,s in enumerate(('D5','F#5','A5','D6'))];t+=3.5;print('kraj skladbe',round(t,1))
    t+=2.6;m=rms(rub(ugodi(bas,nota('D3'),.55,klizi=4),.01,.15),.07);st('p13',t,m,1.,j=2);t+=1.9;st('p11',t,kas[3],.4);t+=1.;pl=rms(uc('plj1')[int(1*SR):int(20*SR)],.13);pl=rub(pl,.5,3.5);dod(O[0],t,pl,.9);dod(O[1],t+.013,pl,.9);tp=t;t+=6.6;st('p02',t,rms(telefon(),.12),1.);t+=2.1
    import govor as G;h=sf.read(G.reci('Z3','Halo? Ne mogu sad, na koncertu sam!'))[0];st('p02',t,h,1.1);E[-1][3]='Halo? Ne mogu sad, na koncertu sam!';t+=len(h)/SR+3.2
    X=jeka(O[:,:int(t*SR)],1.9,.16);X=X[:,:int((t+.4)*SR)];X=np.tanh(X*1.5)/1.5;X[:,-int(1.5*SR):]*=np.linspace(1,0,int(1.5*SR));v=np.abs(X).max();X*=.92/v;E.sort(key=lambda r:r[0]);zapis('k',{'koncert':{'d':mp3('koncert',X,112,44100,True),'r':E}});print('koncert',round(X.shape[1]/SR,1),'s,',len(E),'događaja')
def zbor():
    """Svi izgovori iz muzeja: najprije jedan po jedan, zatim gomila, pa rez i tišina"""
    import govor as G;P,_=G.svi();r=np.random.default_rng(4);Q=[q for q in P['IZLOSCI'] if q['id']!='ogledalo'];r.shuffle(Q);K=[(q['i'],rub(sf.read(G.reci(G.glas_izgovora(q),q['i']))[0])) for q in Q];O=np.zeros((2,int(74*SR)));R=[];t=1.2;i=0;KR=58.
    while t<KR:
        tx,x=K[i%len(K)];u=t/KR;p=(.75*(-1)**i*(.5+.5*r.random()) if i<12 else 2*r.random()-1);a=(p+1)*np.pi/4;g=(.85 if i<12 else .5+.35*u)*(1 if i<12 else .7+.5*r.random());dod(O[0],t,x,g*np.cos(a)*1.3);dod(O[1],t,x,g*np.sin(a)*1.3)
        if i<12:R.append([round(t,2),round(t+len(x)/SR,2),'x',t_(tx)])
        elif i==12:R.append([round(t,2),KR,'x',''])
        t+=max(len(x)/SR+.35-.05*i,.9) if i<12 else max(.14,.85*(1-u)**1.15);i+=1
    X=jeka(O,1.5,.2);X[:,int(KR*SR):]=0;X[:,int((KR-.02)*SR):int(KR*SR)]*=np.linspace(1,0,int(KR*SR)-int((KR-.02)*SR));X=np.tanh(X*1.4)/1.4;X*=.88/np.abs(X).max();y=sf.read(G.reci('N','A koji je vaš?'))[0];t=KR+3.2;[dod(X[c],t,y,1.1) for c in(0,1)];R.append([t,round(t+len(y)/SR,2),'N','A koji je vaš?']);n=int((t+len(y)/SR+.8)*SR);print('zbor',i,'glasova',round(n/SR,1),'s');zapis('z',{'zbor':{'d':mp3('zbor',X[:,:n],96,44100,True),'r':R}})
def spoji():
    P={}
    for q in'eakgz':
        f=f'{V2}/zv/popis_{q}.json'
        if os.path.exists(f):P.update(json.load(open(f)))
    json.dump(P,open(IZ+'zvuk.json','w'),ensure_ascii=False,separators=(',',':'));v=sum(os.path.getsize(os.path.join(a,f)) for a,_,F in os.walk(IZ) for f in F);print(len(P),'snimaka',round(v/1e6,2),'MB')
if __name__=='__main__':{'e':efekti,'a':ambijent,'k':koncert,'g':govor,'z':zbor,'spoji':spoji}[sys.argv[1]]()
