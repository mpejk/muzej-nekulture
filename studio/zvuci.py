# Slaže sve zvukove muzeja u stranica/z. Pokretanje: zvuci.py e|a|k|g|spoji
from zalat import *
import re,subprocess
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
def nokat_():
    """Grickalica za nokte: opruga pa oštar škljoc, a nokat odleti"""
    o=np.zeros(int(.42*SR));dod(o,.0,klik(1500,.05,.5));dod(o,.11,klik(3900,.03,1.5));dod(o,.112,zvono_(2850,.16,((1,1,1),(1.73,.5,.6),(2.9,.3,.4)),.03),.34);dod(o,.33,klik(5200,.012,.35));return rub(o,.001,.02)
def cvil():
    """Gumena igračka: pisak na stisak pa kraći kad se vraća"""
    o=np.zeros(int(.62*SR))
    for k,d,F,g in((.0,.25,[760,1500,1380,1120],1.),(.31,.17,[1020,1290,1180,860],.38)):
        t=T(d);f=np.interp(t/d,[0,.3,.7,1],F)*(1+.018*np.sin(2*np.pi*38*t));p=2*np.pi*np.cumsum(f)/SR;e=np.minimum(1,t/.012)*np.minimum(1,(d-t)/.05);dod(o,k,(np.sin(p)+.5*np.sin(2*p)+.3*np.sin(3*p)+.14*np.sin(5*p))*e+filt(sum_(d),1800,6500)*e*.22,.3*g)
    return rub(o,.002,.03)
def korak(i):
    d=.16;t=T(d);p=filt(sum_(d),60,260)*np.exp(-t*42)*1.3+filt(sum_(d),900+i*120,3200)*np.exp(-t*95)*.35;q=np.zeros(int(.24*SR));dod(q,0,p);dod(q,.055+.006*(i%3),filt(sum_(.09),300,2600)*np.exp(-T(.09)*60),.3);return rub(q,.001,.05)*.55
telefon=lambda:rub(rez(uc('zvo3'),.35,2.1),.01,.1)
def prdez():return rub(rez(uc('prd4'),.1,2.5),.01,.25)
def efekti():
    import zlib
    E={};[E.__setitem__(f'korak#{i}',korak(i)) for i in range(6)];[E.__setitem__(f'papir#{i}',papir(.28+.07*i)) for i in range(3)]
    sta=T(.5);E['klik']=klik();E['prekidac']=np.concatenate([klik(1900,.04),np.zeros(900),klik(1300,.04,.4)]);E['truba#0']=truba(.42);E['truba#1']=np.concatenate([truba(.18),np.zeros(3800),truba(.62)]);E['truba#2']=truba(.8,(370,466))
    t=T(.75);E['interfon']=rub(filt(np.sign(np.sin(2*np.pi*98*t))+.5*np.sign(np.sin(2*np.pi*196.5*t)),180,2600),.01,.05)*.16;E['zmigavac']=np.concatenate([klik(1500,.03,.34),np.zeros(int(.3*SR)),klik(1150,.03,.28)])
    E['gnjec']=gnjec();E['cvil']=cvil();E['vrecica#0']=rms(rub(rez(uc('vre3'),.1,1.5)),.1);E['vrecica#1']=rms(rub(rez(uc('vre2'),.1,1.5)),.1);E['srk#0']=rms(rub(rez(uc('srk1'),.1,1.05)),.12);E['srk#1']=rms(rub(rez(uc('srk3'),2.3,4.3)),.12);E['podrig#0']=rms(tiho_rez(uc('pod1')),.14);E['podrig#1']=rms(tiho_rez(uc('pod2')),.14);E['zvac']=rms(rub(rez(uc('zva2'),.3,2.4)),.1);E['busilica']=busilica()
    E['ding']=zvono_(1318,1.1,tau=.35)*.3;o=np.zeros(int(1.25*SR));tt=T(1.1);dod(o,0,filt(sum_(1.1),90,900)*np.sin(np.pi*tt/1.1)**.6,.2);dod(o,1.04,filt(sum_(.16),60,500)*np.exp(-T(.16)*30),.8);E['liftvrata']=rub(o)
    o=np.zeros(int(1.3*SR));dod(o,0,klik(1700,.05,.7));dod(o,.09,klik(2300,.04,.6));dod(o,.17,zvono_(2110,1.,tau=.3),.3);dod(o,.2,zvono_(2640,1.,tau=.28),.25);dod(o,.35,filt(sum_(.3),200,2400)*np.exp(-T(.3)*9),.25);E['kasa']=rub(o);E['zvonce']=zvono_(2350,1.3,tau=.4)*.34
    o=np.zeros(int(1.*SR))
    for i in range(5):
        d=rng.uniform(.09,.17);tt=T(d);dod(o,.02+i*.19,(filt(sum_(d),2200,6500)*.5+.18*np.sin(2*np.pi*(1900+300*i%700)*tt+5*np.sin(2*np.pi*31*tt)))*np.sin(np.pi*tt/d)**.5,.3)
    E['flomaster']=rub(o);E['okidac']=np.concatenate([klik(3100,.05,.7),np.zeros(2300),klik(2200,.05,.5)]);o=np.zeros(int(.45*SR));dod(o,0,filt(sum_(.12),60,420)*np.exp(-T(.12)*40),2.2);dod(o,.16,papir(.22),1);E['zig']=rub(o)
    cin=lambda f,g:zvono_(f,.5,((1,1,1),(1.58,.6,.7),(2.41,.45,.5),(3.3,.2,.3)),.07)*g;o=np.zeros(int(.8*SR));dod(o,0,cin(2240,.34));dod(o,.03,filt(sum_(.1),100,700)*np.exp(-T(.1)*50),.8);dod(o,.24,cin(3050,.2));dod(o,.31,cin(2990,.13));E['salica']=rub(o);E['stop']=np.concatenate([zvono_(1480,.3,tau=.2)*.34,zvono_(1480,.9,tau=.3)*.34]);E['uzdah#0']=uzdah();E['uzdah#1']=uzdah(1.2,.26);E['prdez']=rms(prdez(),.12)
    o=np.zeros(int(.8*SR));[dod(o,q,zvono_(f,.3,tau=.06),.25) for q,f in((.0,2700),(.09,3100),(.16,2450))];dod(o,.3,klik(1500,.06,.9));dod(o,.42,filt(sum_(.25),300,1800)*np.exp(-T(.25)*16),.35);E['kljuc']=rub(o)
    tt=T(.75);o=filt(sum_(.75),1300,8200)*(.55+.45*np.sign(np.sin(2*np.pi*(70+120*tt)*tt)))*np.minimum(1,tt/.03);o=np.concatenate([rub(o,.01,.01),klik(3000,.05,1.2),np.zeros(3000),filt(sum_(.2),200,1400)*np.exp(-T(.2)*22)]);E['selotejp']=rms(o,.09)
    # slušalica: vilica se digne i linija zazuji; kod spuštanja plastika padne na vilicu i zvono tiho zazvecka
    o=np.zeros(int(1.0*SR));dod(o,.0,klik(1500,.07,1.1));dod(o,.06,klik(2300,.04,.8));tt=T(.7);dod(o,.22,(np.sin(2*np.pi*425*tt)+.3*np.sin(2*np.pi*850*tt))*np.minimum(1,tt/.03)*np.minimum(1,(.7-tt)/.05),.16);E['podigni']=rub(o)
    o=np.zeros(int(.9*SR));dod(o,0,filt(sum_(.16),180,1500)*np.exp(-T(.16)*34),1.1);dod(o,.05,klik(1300,.08,1.2));dod(o,.06,zvono_(1900,.7,tau=.22),.12);dod(o,.065,zvono_(2390,.7,tau=.2),.09);E['spusti']=rub(o)
    E['tipka']=np.concatenate([klik(2100,.05,.8),np.zeros(1800),zvono_(1760,.22,((1,1,1),(2,.2,.5)),.1)*.25])
    def vrata_(otv):
        o=np.zeros(int(2.1*SR));tt=T(.55)
        if otv:[dod(o,.02+.17*i,rub(np.sign(np.sin(2*np.pi*1950*T(.09)))*.12+np.sin(2*np.pi*1950*T(.09))*.2,.004,.02),.5) for i in range(3)]
        q=.5 if otv else .1;dod(o,q,filt(sum_(.55),1400,7800)*np.exp(-tt*7)*np.minimum(1,tt/.015),.42);tt=T(.95);dod(o,q+.16,filt(sum_(.95),70,520)*np.sin(np.pi*tt/.95)**.5+.25*np.sin(2*np.pi*(88+34*tt)*tt)*np.sin(np.pi*tt/.95),.42);[dod(o,q+.25+i*.085,klik(900+rng.integers(0,500),.03,.3),.25) for i in range(8)]
        dod(o,q+1.06,filt(sum_(.2),55,620)*np.exp(-T(.2)*26),1.1);dod(o,q+1.1,filt(sum_(.3),2200,8000)*np.exp(-T(.3)*16),.2);return rub(o)
    
    def kanta_(otv):
        o=np.zeros(int(.95*SR));tt=T(.34)
        if otv:dod(o,.0,filt(sum_(.34),500,2600)*np.sin(np.pi*tt/.34)**2*(.55+.45*np.sign(np.sin(2*np.pi*31*tt))),.3)
        q=.4 if otv else .22;dod(o,q,filt(sum_(.42),60,420)*np.exp(-T(.42)*13),1.0 if otv else 1.7);dod(o,q,filt(sum_(.2),700,3600)*np.exp(-T(.2)*34),.45 if otv else .7);dod(o,q,np.sin(2*np.pi*118*T(.3))*np.exp(-T(.3)*17),.16 if otv else .3);dod(o,q+.11,filt(sum_(.16),300,2200)*np.exp(-T(.16)*36),.25);return rub(o)
    o=np.zeros(int(.3*SR));dod(o,0,filt(sum_(.14),140,1100)*np.exp(-T(.14)*48),1.);dod(o,.045,filt(sum_(.1),220,1700)*np.exp(-T(.1)*60),.45);E['klapna']=rub(o,.001,.04)*.8
    E['nokat']=nokat_();o=np.zeros(int(.7*SR));dod(o,0,filt(sum_(.3),60,520)*np.exp(-T(.3)*16),.9);t=T(.34);dod(o,.16,np.sin(2*np.pi*np.cumsum(300+240*np.sin(np.pi*t/.34))/SR)*np.sin(np.pi*t/.34)**2*(.5+.5*np.sign(np.sin(2*np.pi*46*t))),.14);E['sjedalo']=rub(o)
    E['kantagore']=kanta_(1);E['kantadolje']=kanta_(0)
    E['vratatram']=vrata_(1);E['vratazatvori']=vrata_(0)
    o=np.zeros(int(1.5*SR))
    for i in range(4):d=rng.uniform(.25,.5);tt=T(d);f=rng.uniform(190,420);dod(o,.05+i*.16,np.tanh(2.5*np.sin(2*np.pi*(f*tt+f*.5*tt*tt)+2.4*np.sin(2*np.pi*f*.47*tt)))*np.sin(np.pi*tt/d)**2,.13)
    dod(o,.02,filt(sum_(.4),60,380)*np.exp(-T(.4)*12),.9);dod(o,.2,gnjec(),.5);dod(o,.55,zvono_(311,.9,((1,1,1),(1.52,.7,.8),(2.6,.5,.6),(4.1,.3,.5)),.28),.14);E['kauc']=rub(o)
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
    neon=.010*np.sign(np.sin(2*np.pi*100*tt))+.004*np.sin(2*np.pi*400*tt);sp('S',zid(np.stack([neon,neon]),1800)+soba(.012)+np.stack([tik*.6,tik]));sp('H',soba(.02,260));sp('L',soba(.010,210));sp('G',soba(.016,240)+np.stack([tik*.5,tik*.3]));sp('O',soba(.014,200)+.004*np.sin(2*np.pi*58.3*tt)*(1+.5*np.sin(2*np.pi*tt/N)))
    v=np.zeros(n)
    for f,g in((110,.5),(165.2,.3),(220.7,.22),(277.9,.12)):v+=g*np.sin(2*np.pi*f*tt+np.sin(2*np.pi*tt/N*2+f))*(1+.5*np.sin(2*np.pi*tt/N*(1+int(f)%3)+f))
    sp('V',np.stack([v,np.roll(v,900)])*.022+soba(.010,300));vj=np.stack([filt(sum_(D),60,500)*(1+.7*np.sin(2*np.pi*tt/N*(2+c)+c)) for c in(0,1)]);sp('R1',vj*.03)
    val=np.stack([filt(sum_(D),150,2600)*(.12+np.maximum(0,np.sin(2*np.pi*tt/N*2+c*.5))**2.4) for c in(0,1)])*.05;gal=np.zeros(n)
    for q,f in((2.2,1500),(2.65,1420),(3.05,1350),(8.4,1560),(8.8,1440)):d=.3;t=T(d);dod(gal,q,np.sin(2*np.pi*np.cumsum(f*(1+.28*np.sin(np.pi*t/d)))/SR)*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*38*t)),.03)
    sp('R2',val+np.stack([gal,gal*.5]));vio=np.zeros(n);q=.3
    for i,s in enumerate(['G3','A3','H3','C4','D4','E4','F4','G4','F4','E4','F#4','D4','C4','H3','A#3','G3']):d=rng.uniform(.5,.72);dod(vio,q,gudalo(nota(s)*2**(rng.normal(0,.35)/12),d+.08,.011,.05,.06,5.),.6);q+=d+(.35 if i in(7,10) else 0)
    sp('R3',np.stack([filt(vio,200,1300)*.35,filt(vio,200,900)*.2])+soba(.010));sp('C',zid(s2(zam),3200)*.55+X*.5,1.);sp('gosti',s2(rms(filt(uc('zam1')[int(30*SR):][:int(20*SR)],150,8000),.1))*.9)
    # zahod: kaplja, ventilator i vodokotlić koji se nikad ne umiri
    vent=filt(sum_(D),90,420)*.035+.008*np.sin(2*np.pi*49.9*tt)+.005*np.sin(2*np.pi*124.*tt);kap=np.zeros(n)
    for q in(.9,3.1,5.2,7.6,9.5,11.9,14.1,16.3):
        if q<D-.5:d=.09;t=T(d);dod(kap,q,np.sin(2*np.pi*np.cumsum(620+2600*t/d)/SR)*np.exp(-t*46),.16);dod(kap,q+.07,np.sin(2*np.pi*np.cumsum(900+1900*t/d)/SR)*np.exp(-t*60),.05)
    voda=filt(sum_(D),900,5200)*.006;sp('W',zid(np.stack([vent+voda+kap,vent+voda*.8+np.roll(kap,160)*.8]),5200))
    # glazba u liftu
    bp=.5;M=np.zeros(n+SR);N2=24*bp;ak=[('F3','A3','C4','E4'),('D3','F3','A3','C4'),('G3','A#3','D4','F4'),('C3','E3','G3','A#3')]
    ep=lambda f,d:sum(a*np.sin(2*np.pi*f*h*T(d))*np.exp(-T(d)*(2.2+h*1.4)) for h,a in((1,1),(2,.35),(3,.12),(7,.04)))
    for b in range(7):
        c=ak[b%4] if b<6 else ak[0];[dod(M,b*2+o*bp,rub(ep(nota(s),.9),.004,.1),.075) for o in(0,1.5,3) for s in c];dod(M,b*2,ep(nota(c[0])/2,1.2),.16);dod(M,b*2+1,ep(nota(c[2])/2,1.),.12);[dod(M,b*2+o*bp,filt(sum_(.05),5000)*np.exp(-T(.05)*90),.035) for o in(0,.5,1,1.5,2,2.5,3,3.5)]
    for i,(q,s,d) in enumerate([(0,'C5',1),(1.,'A4',.5),(1.5,'E5',1.5),(4,'D5',1),(5,'C5',.5),(5.5,'A4',1.5),(8,'A#4',1),(9,'D5',.5),(9.5,'F5',1.5),(12,'E5',1),(13,'D5',.5),(13.5,'A#4',1.5),(16,'C5',1),(17,'A4',.5),(17.5,'E5',1.5),(20,'D5',1),(21,'F5',.5),(21.5,'E5',2)]):dod(M,q*bp,rub(np.sin(2*np.pi*nota(s)*T(d*bp+.15)+.3*np.sin(2*np.pi*5*T(d*bp+.15)))*np.exp(-T(d*bp+.15)*1.6),.02,.1),.11)
    y=filt(M[:n],200,3600);P['a/lift']={'d':petlja_mp3('a/lift',np.stack([y,np.roll(y,300)])*.55,N2,pret=.02,stereo=True),'r':[]};zapis('a',P);print('ambijent',len(P))

TITL=[('Mulen ruž','Moulin Rouge'),('Miksimus in lekto. Fateor, pekavimus, hospes. Si dices kvare? Nula matela fuit.','Miximus in lecto. Fateor, peccavimus, hospes. Si dices: quare? Nulla matella fuit.'),('pet a','5a'),('Pet a','5a'),('pet be','5b'),('Četiristo sedamnaest','417'),('četiristo sedamnaest','417'),('Dvije tisuće devetnaeste','2019.'),('He, mo, ro, idi','He-mo-ro-idi')]
def t_(s):
    for a,b in TITL:s=s.replace(a+'.',b+('' if b[-1]=='.' else '.')).replace(a,b)
    return s
def marseljeza():
    o=np.zeros(int(15.5*SR));b=.56;q=.05;izv=rez(uc('prd1'),3.9,6.9);L=[('D3',.25),('D3',.5),('D3',.25),('G3',1),('G3',1),('A3',1),('A3',1),('D4',1.5),('H3',.5),('G3',.75),('G3',.25),('H3',.75),('G3',.25),('E3',1),('C4',2),('A3',.75),('F#3',.25),('G3',2.4)]
    for s,d in L:dod(o,q,rms(ugodi(izv,nota(s),max(.11,d*b*.93),klizi=2.2 if d>2 else 0),.13));q+=d*b
    return rub(o[:int((q+.3)*SR)])
def lift_prdez():
    x=rez(uc('prd6'),6.15,8.9);return rms(rub(x,.05,.3),.085)
def tihomir():
    t=T(2.1);e=np.minimum(1,t/.35)*np.minimum(1,(2.1-t)/.7);o=filt(sum_(2.1),900,4200)*e*(.8+.2*np.sin(2*np.pi*9*t))*.5+filt(sum_(2.1),180,420)*e*.35;f=np.interp(t,[0,1.5,1.75,2.1],[300,300,520,760]);return rms(rub(o+.1*np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*np.clip((t-1.45)/.1,0,1)*np.clip((2.0-t)/.2,0,1),.05,.1),.055)
def pretovar():
    o=np.zeros(int(2.3*SR))
    for i in range(6):tt=T(.2);dod(o,.05+i*.36,rub(np.sign(np.sin(2*np.pi*880*tt))*.4+np.sin(2*np.pi*1760*tt)*.3,.004,.02))
    return rms(filt(o,500,4200),.09)
def izdah():
    o=np.zeros(int(1.5*SR));[dod(o,q,uzdah(d_,g_)) for q,d_,g_ in((0,1.1,.3),(.12,.9,.24),(.2,1.2,.3),(.33,.8,.2),(.1,1.,.26))];return rms(o,.09)
def trzaj_():
    o=np.zeros(int(1.9*SR));dod(o,0,lom(),.9);dod(o,.02,filt(sum_(.5),40,260)*np.exp(-T(.5)*9),1.6);tt=T(1.1);dod(o,.35,np.sin(2*np.pi*np.cumsum(190+70*np.sin(2*np.pi*1.7*tt)+22*np.sign(np.sin(2*np.pi*13*tt)))/SR)*np.sin(np.pi*tt/1.1)**2,.12);return rms(rub(o),.13)
def bjeg():
    o=np.zeros(int(2.6*SR))
    for i in range(34):dod(o,.05+rng.uniform(0,1.9)**1.05,korak(i%6),rng.uniform(.5,1.2))
    for q in(.2,.55,.9):dod(o,q,uzdah(.6,.3),1.)
    return rms(rub(o,.01,.3),.12)
def zvizduk():
    """Zvižduk na prste: naglo gore, zadrži, pa spusti; uz šum zraka"""
    d=.95;t=T(d);u=t/d;f=np.interp(u,[0,.12,.3,.62,1],[1750,2950,3050,2900,1900])+18*np.sin(2*np.pi*7.5*t);a=np.interp(u,[0,.05,.28,.34,.42,.9,1],[0,1,.9,.15,1,.85,0]);p=2*np.pi*np.cumsum(f)/SR;s=np.sin(p)+.09*np.sin(2*p)+.16*filt(sum_(d),2200,4200);return rms(rub(s*a,.004,.03),.10)
def oznaka(z):
    return {'[tihomir]':tihomir,'[pretovar]':pretovar,'[izdah]':izdah,'[trzaj]':trzaj_,'[bjeg]':bjeg,'[lupa]':lambda:rms(lom(),.12),'[hrkanje]':lambda:rms(rub(rez(uc('hrk1'),.1,1.5) if rng.random()<.5 else rez(uc('hrk1'),8.4,9.9),.05,.2),.12),'[busilica]':busilica,'[lift-prdez]':lift_prdez,'[nokat]':lambda:np.concatenate([nokat_(),np.zeros(int(.22*SR)),nokat_()])*.8,'[srk]':lambda:rms(rub(rez(uc('srk1'),.1,1.05)),.12),'[zvono-tel]':lambda:rms(telefon(),.09),'[pljesak]':lambda:rms(rub(rez(uc('plj2'),.2,5.6),.2,1.6),.11),'[smijeh]':lambda:sf.read(f'{V2}/zv/smijeh.wav')[0],'[prdez-kasalj]':lambda:(lambda a,b:(lambda o:(dod(o,0,a),dod(o,.62,b),o)[-1])(np.zeros(int(2.3*SR))))(rms(rez(uc('kas4'),.25,1.5),.12),rms(rub(rez(uc('prd4'),.1,1.2),.01,.2),.10)),'[marseljeza]':marseljeza,'[zvizduk]':zvizduk,'[lavez]':lambda:rms(rub(rez(uc('pas1'),2.3,3.9),.01,.2),.12),'[voda]':lambda:rms(rub(rez(uc('vod2'),4.7,8.6),.03,1.),.10)}[z]()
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
# prizori koji pripadaju sobi, a nemaju vlastiti izložak (ostali su u sobi istoimenog izloška)
def soba_prizora(P,id):
    q={q['id']:q['s'] for q in P['IZLOSCI']};return q.get(id) or ('C' if id[:2]=='c_' else 'Z' if id[:4]=='lift' or id[:3]=='zid' else 'S' if id[:4]=='veza' else '')
def govor():
    """Sav govor. SOBE=PU: snimke samo za te sobe, ostale dobivaju titlove bez zvuka (dok se glasovi ne odobre)"""
    import eleven as G;from govor import glas_izgovora;P=G.podaci();O={};SO=os.environ.get('SOBE','');ima=lambda s:not SO or s in SO
    def tiho(k,Q):
        R=[];t=.2
        for g,tx,st in Q:
            d=0 if g[0]=='[' else max(1.3,len(tx)/15+.5)
            if d:R.append([round(t,2),round(t+d-.1,2),g,t_(tx)])
            else:R.append([round(t,2),round(t+.3,2),g,''])
            t+=d+max(.1,st)
        O[k]={'d':round(t+.2,2),'r':R,'n':1}
    def rec(k,g,t,s):
        if not ima(s):return tiho(k,[(g,t,.2)])
        y=G.reci(g,t);x=np.concatenate([np.zeros(1500),y,np.zeros(5000)]);O[k]={'d':mp3(k,x,64,44100),'r':[[round(a+.03,2),round(b+.03,2),g,t_(q)] for a,b,q in recenice(t,y)]}
    for s,t in P['VODIC'].items():rec('v/'+s,'N',t,s)
    rec('v/kraj','N',P['KRAJ_OBILASKA'],'C')
    for q in P['IZLOSCI']:rec('n/'+q['id'],'N',P['OBJASNJENJA'][q['id']],q['s']);rec('i/'+q['id'],glas_izgovora(q),q['i'],q['s'])
    for id,s in P['SCENE'].items():
        if not ima(soba_prizora(P,id)):tiho('s/'+id,s['r']);continue
        Q=[(g,t) for g,t,_ in s['r'] if g[0]!='['];L=[np.zeros(2000)];R=[];t=2000/SR;n=0;kr=None
        if id=='ivana':Y=G.deri(Q)
        elif Q:Y,I=G.razgovor(Q)
        for g,tx,st in s['r']:
            if g[0]=='[':x=oznaka(g);raz=.15 if R else 0;tx='';kr=None
            else:
                if id=='ivana':x=Y[n];raz=s['r'][n-1][2] if n else 0
                else:
                    a,b=I[n];raz=.2 if not R else .18 if kr is None else float(np.clip(a-kr,.12,.6));kr=b;x=Y[max(0,int((a-.03)*SR)):int((b+.09)*SR)].copy();m=min(300,len(x));x[:m]*=np.linspace(0,1,m);m=min(2500,len(x));x[-m:]*=np.linspace(1,0,m)
                n+=1
            L+=[np.zeros(int(raz*SR)),x];t+=int(raz*SR)/SR;R.append([round(t,2),round(t+len(x)/SR,2),g,t_(tx)]);t+=len(x)/SR
        y=np.concatenate(L+[np.zeros(6000)])
        if id.startswith('veza'):y=filt(y,330,3300);y=np.tanh(y*3.2)/2.1;y=y+filt(sum_((len(y)+9)/SR)[:len(y)],500,2800)*.0035
        O['s/'+id]={'d':mp3('s/'+id,y,64,44100),'r':R}
    def niz(k,Q,s):
        if not ima(s):return tiho(k,[(g,t,.25) for g,t in Q])
        L=[];R=[];t=0.
        for g,tx in Q:x=G.reci(g,tx);R.append([round(t,2),round(t+len(x)/SR,2),g,t_(tx)]);L+=[x,np.zeros(int(.25*SR))];t+=len(x)/SR+.25
        O[k]={'d':mp3(k,np.concatenate(L),64,44100),'r':R}
    niz('g',P['GURANJE'],'P');niz('st',[('B',q[3]) for q in P['GESTE']],'B');niz('t',[(g,t) for g,t,_ in P['TRAM']],'T');O['gu']={'n':1,'r':[[i*4.,i*4.+max(2.2,len(t)/14.5+.8),'X',t] for i,t in enumerate(P['GUMB'])],'d':12.}
    zapis('g',O);print('govor',len(O),round(sum(o['d'] for o in O.values() if 'n' not in o)),'s snimljeno')

def cajke():
    """Osam refrena s mobitela u tramvaju (vidi cajke.py): izrez od prvog stiha, mali zvučnik koji pomalo krči"""
    N=7.5;IZ_=[('0-1',4.5),('1-2',3.65),('2-2',3.95),('3-1',4.3),('4-3',4.15),('5-1',6.85),('6-1',3.95),('7-3',3.75)];L=[];R=[]
    for i,(f,a) in enumerate(IZ_):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{V2}/cajke/{f}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).astype(float)
        x=rez(x,a,a+N);x=filt(x,330,7200);x=x/np.sqrt((x**2).mean());x=rms(rub(np.tanh(x*1.5),.015,.06),.2);L+=[x,np.zeros(int(.1*SR))];R.append([round(i*(N+.1),2),round(i*(N+.1)+N,2),'X',''])
    zapis('c',{'caj':{'d':mp3('caj',np.concatenate(L),80,44100),'r':R}});print('cajke',len(R))
def hodnik():
    """Zgrada, tramvaj, predvorje i kafić: dulje petlje, da se ista rečenica iz pozadine ne vraća svakih dvanaest sekundi"""
    import json as j_;P=j_.load(open(f'{V2}/zv/popis_a.json'));g=np.random.default_rng(31);soba=lambda D,q,hi:np.stack([filt(sum_(D),40,hi)*q for _ in(0,1)])
    N=72.;D=N+1.5;n=int(D*SR);tt=T(D)[:n];X=soba(D,.014,350)[:,:n]+.012*np.sin(2*np.pi*50*tt)+.006*np.sin(2*np.pi*150*tt);pub=rms(uc('pub1'),.1)
    # televizor iza vrata: tri kratka, različita komada, među njima tišina
    for q,a,d,hi,p in((6.,2.,7.,460,.4),(33.,40.,8.,520,.6),(57.,22.,6.,420,.3)):x=rub(filt(rez(pub,a,a+d),130,hi),1.4,1.8)*.5;dod(X[0],q,x,p);dod(X[1],q,x,1-p)
    for q in(18.,18.55,19.1,19.7,20.2,20.9):x=filt(sum_(.16),45,150)*np.exp(-T(.16)*26);dod(X[0],q,x,.3);dod(X[1],q+.004,x,.22)
    x=filt(sum_(.5),50,320)*np.exp(-T(.5)*11);dod(X[0],26.5,x,.34);dod(X[1],26.51,x,.5);x=filt(rez(uc('vod2'),4.7,8.6),200,1100);x=rms(rub(x,.4,1.4),.03);dod(X[0],46.,x,.9);dod(X[1],46.,x,.5)
    P['a/Z']={'d':petlja_mp3('a/Z',X,N,br=48,stereo=True,sr=32000),'r':[]}
    N=36.;D=N+1.5;n=int(D*SR);tr=rms(uc('tra1')[int(20*SR):][:n+SR],.09);zam=filt(uc('zam1'),90,7000);zam=np.concatenate([rms(zam,.1)]*2);s2=lambda a,b:np.stack([zam[int(a*SR):int(a*SR)+n],zam[int(b*SR):int(b*SR)+n]]);zid=lambda x,hi:np.stack([filt(q,None,hi) for q in x])
    P['a/T']={'d':petlja_mp3('a/T',np.stack([tr[:n],tr[SR//3:SR//3+n]])+zid(s2(0,30),900)*.22,N,br=56,stereo=True,sr=32000),'r':[]}
    P['a/P']={'d':petlja_mp3('a/P',zid(s2(4,40),2600)*.5+np.stack([filt(sum_(D+.1),40,420)[:n]*.02 for _ in(0,1)]),N,br=56,stereo=True,sr=32000),'r':[]}
    zapis('a',P);print('dulje petlje: Z 72 s, T i P 36 s')
def koncert():
    U=[zlib_ for zlib_ in()];O=np.zeros((2,int(142*SR)));E=[];bio=set();NAZ={'p11':'Red 2, sjedalo 2: kašalj','p00':'Red 1, sjedalo 1: vrećica čipsa','p03':'Red 1, sjedalo 4: hrkanje','p04':'Red 1, sjedalo 5: mobitel','p14':'Red 2, sjedalo 5: podrig','p13':'Red 2, sjedalo 4: prdež'};PAN={'p11':-.55,'p00':-.8,'p03':.2,'p04':.55,'p14':.5,'p13':.15,'p02':-.25,'s':-.1,'b':.35,'v':-.4}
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
    ug=rms(rez(uc('uga1'),8.,14.2),.07);st('s',2.3,rub(ug,1.,1.2));st('p11',4.3,kas[0]);st('p11',4.75,kas[1]);st('p00',6.2,rub(rez(vr,.3,1.7)),2.1);st('p04',7.4,ring(nota('A5'),.25),1.6);st('p04',7.62,ring(nota('D6'),.5),1.6);[st('s',9.4+q,klik(2400,.04,.8)) for q in(0,.35)]
    def gud(t,i,b,g,kr=False,mel=True,piz=False):
        H,M=takt(i);c=H[i%8][1]
        if piz:[st('b',t+q*b,trzaj(nota(c[0]) if q==0 else nota(c[1+q]),1.1,.6),g*(1.1 if q==0 else .6)) for q in(0,1,2)]
        else:[st('b' if j<2 else 'v',t,gudalo(nota(s),3*b*(.5 if kr else .99),na=.05 if kr else .14),g*.5) for j,s in enumerate(c)]
        if mel:[st('v',t+a*b,gudalo(nota(s)*2,d*b*.97,na=.05),g*.75) for s,a,d in M[i%8]]
    t=10.6;b=.75
    for i in range(16):
        gud(t,i,b,.62,mel=i<8,piz=False);H,M=takt(i)
        if i%2==1:st('p11',t+2*b,kas[(i//2)%4],.8)
        if i>=2:[st('p00',t+(q+.5)*b,cips[(i+q)%6],1.55) for q in((0,1,2) if i>=5 else (1,2))]
        if i>=5 and i%2==1:st('p03',t,HR[(i//2)%2],.85)
        if i>=8:[st('p04',t+a*b,ring(nota(s)*2,min(.5,d*b)),.95) for s,a,d in M[i%8]]
        t+=3*b
    # stanka: orkestar stane, a netko polako otvara vrećicu
    st('v',t,gudalo(nota('A4'),1.1,na=.05,ot=.6),.3);t+=1.5;st('p00',t,rub(rez(vr,.3,2.6),.02,.2),2.5);t+=2.75;st('p00',t,cips[1],2.3);st('p00',t+.42,cips[3],2.4);st('p00',t+.8,cips[4],2.6);t+=1.7
    # vrećica i mobitel vode, ostali prate
    for i in range(16):
        H,M=takt(i);gud(t,i,b,.55,mel=True,piz=True);i>=4 and [st('p13',t+a*b,rms(ugodi(sol,nota(s)/2,d*b*.94,klizi=1.5 if d>1.6 else 0),.15),.42) for s,a,d in M[i%8]];[st('p00',t+a*b,cips[(i+q)%6],1.75) for q,(s,a,d) in enumerate(M[i%8])]
        if i>=4:st('p14',t,rms(ugodi(pod[i%2],nota(H[i%8][1][0])*(1 if H[i%8][1][0]!='F2' else 1),.34),.13),.8)
        [st('p00',t+(q+.5)*b,cips[(i+q+2)%6],1.35) for q in((0,1,2) if i>=8 else (1,))];(i>=8 and i%2 and st('p11',t+2*b,kas[(i//2)%4],.75))
        if i%4==3:st('p03',t+b,HR[i//4%2],.7)
        t+=3*b
    # svi zajedno
    b=.53
    for i in range(16):
        H,M=takt(i);c=H[i%8][1];gud(t,i,b,.6,kr=True,mel=True);ar=[c[1],c[2],c[3],c[2],c[1],c[2]];[st('p04',t+q*.5*b,ring(nota(s)*2*(2 if i>7 else 1),.24),.62) for q,s in enumerate(ar)];[st('p13',t+a*b,rms(ugodi(sol,nota(s)/2,d*b*.9),.15),.36) for s,a,d in M[i%8]];st('p14',t,rms(ugodi(pod[i%2],nota(c[0]),.3),.13),.8);st('p11',t+2*b,kas[i%4],.7);i%2 and st('p11',t+2.5*b,kas[(i+1)%4],.55);[st('p00',t+(q*.5+.25)*b,cips[(i+q)%6],1.3) for q in range(0,6)];i%2==0 and st('p03',t,HR[i//2%2],.75);t+=3*b*(1 if i<14 else 1.12 if i==14 else 1.3)
    for s in('D2','D3','A3','D4','F#4','A4','D5'):st('v' if nota(s)>200 else 'b',t,gudalo(nota(s),3.4,na=.05,ot=.5),.5)
    st('p13',t,rms(ugodi(sol,nota('D3'),3.3,klizi=7),.16),.45);st('p14',t,rms(ugodi(pod[1],nota('D2')*1.,.8),.13),1);st('p11',t,kas[1]);st('p03',t,HR[0],.9);st('p00',t,rub(rez(vr,.9,2.3)),2.);[st('p04',t+q*.13,ring(nota(s),.6),.8) for q,s in enumerate(('D5','F#5','A5','D6'))];t+=3.5;print('kraj skladbe',round(t,1))
    t+=2.6;m=rms(rub(ugodi(bas,nota('D3'),.55,klizi=4),.01,.15),.07);st('p13',t,m,.55,j=2);t+=1.9;st('p11',t,kas[3],.4);t+=1.;pl=rms(uc('plj1')[int(1*SR):int(20*SR)],.13);pl=rub(pl,.5,3.5);dod(O[0],t,pl,.9);dod(O[1],t+.013,pl,.9);tp=t;t+=6.6;st('p02',t,rms(telefon(),.12),1.);t+=2.1
    import eleven as G;h=G.reci('Z3','Halo? Ne mogu sad, na koncertu sam!');st('p02',t,h,1.1);E[-1][3]='Halo? Ne mogu sad, na koncertu sam!';t+=len(h)/SR+3.2
    X=jeka(O[:,:int(t*SR)],1.9,.16);X=X[:,:int((t+.4)*SR)];X=np.tanh(X*1.5)/1.5;X[:,-int(1.5*SR):]*=np.linspace(1,0,int(1.5*SR));v=np.abs(X).max();X*=.92/v;E.sort(key=lambda r:r[0]);zapis('k',{'koncert':{'d':mp3('koncert',X,112,44100,True),'r':E}});print('koncert',round(X.shape[1]/SR,1),'s,',len(E),'događaja')
def sutra():
    """Glazba zadnje sobe: klavir i gudači (glazba.py, inačica 2). Prvih 11 s je tiho, dok se pale žarulje. Tihi se dijelovi malo podignu da se čuju i na mobitelu"""
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{V2}/glazba/2.mp3','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).T.astype(float)
    h=SR//10;k=x.shape[1]//h;e=np.sqrt((x[:,:k*h]**2).mean(0).reshape(k,h).mean(1))+1e-5;e=np.convolve(np.pad(e,20,mode='edge'),np.hanning(41)/np.hanning(41).sum(),'valid');g=np.clip((e/.11)**-.42,.8,2.6)
    X=x*np.interp(np.arange(x.shape[1]),np.arange(len(g))*h,g);tiho=np.nonzero(np.abs(x).max(0)>.004)[0];X=X[:,:min(x.shape[1],tiho[-1]+SR//2)];X=np.tanh(X*1.15)/1.15;X[:,-3*SR:]*=np.cos(np.linspace(0,np.pi/2,3*SR))**2;X[:,:400]*=np.linspace(0,1,400);X*=.8/np.abs(X).max()
    zapis('l',{'sutra':{'d':mp3('sutra',X,112,44100,True),'r':[]}});print('sutra',round(X.shape[1]/SR,1),'s')
def spoji():
    P={}
    for q in'eakglc':
        f=f'{V2}/zv/popis_{q}.json'
        if os.path.exists(f):P.update(json.load(open(f)))
    json.dump(P,open(IZ+'zvuk.json','w'),ensure_ascii=False,separators=(',',':'));v=sum(os.path.getsize(os.path.join(a,f)) for a,_,F in os.walk(IZ) for f in F);print(len(P),'snimaka',round(v/1e6,2),'MB')
if __name__=='__main__':{'e':efekti,'a':ambijent,'k':koncert,'g':govor,'l':sutra,'c':cajke,'h':hodnik,'spoji':spoji}[sys.argv[1]]()
