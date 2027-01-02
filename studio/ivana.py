# Deranje s balkona: svaki je redak izgovoren, pa otegnut, podignut, ohrapavljen i pušten niz ulicu.
# ivana.py            napravi sve retke scene u RAD/zv/der_*.wav i ispiše što prepoznavanje govora čuje
import sys,types,re
pr=types.ModuleType('pkg_resources');pr.get_distribution=lambda n:types.SimpleNamespace(version='0');sys.modules.setdefault('pkg_resources',pr)
from zalat import *;sys.path.insert(0,V2+'/alati');import pyworld as pw
from glas import hr
K=.005
def jezgre(x,f,razmak=16):
    """Samoglasnici: lokalni vrhovi glasnoće u zvučnim dijelovima"""
    n=len(f);e=np.array([np.sqrt(np.mean(x[max(0,int(i*K*SR)-350):int(i*K*SR)+350]**2)+1e-12) for i in range(n)]);e=np.convolve(e,np.hanning(9)/4,'same');c=[]
    for i in range(3,n-3):
        if f[i]>0 and e[i]==e[max(0,i-10):i+11].max() and e[i]>.2*e.max():
            if c and i-c[-1]<razmak:c[-1]=i if e[i]>e[c[-1]] else c[-1]
            else:c.append(i)
    return c,e
def sum_spor(N,f,r):
    """Spori nemir između -1 i 1, otprilike f promjena u sekundi"""
    m=max(4,int(N*K*f)+3);return np.interp(np.linspace(0,m-1,N),np.arange(m),r.uniform(-1,1,m))
def pojas(sp,a,b):fr=np.linspace(0,SR/2,sp.shape[1]);k=(fr>a)&(fr<b);return 10*np.log10(sp[:,k].mean(1)+1e-14)
def glasovi_ivana(x,f,sp):
    """Granice I|v|a|n|a: „a” ima snagu oko 1 kHz, „v” i „n” je nemaju, a „I” je svijetao gore"""
    q=np.convolve(pojas(sp,750,1500),np.hanning(7)/3,'same');q[f<=0]=-140;pr=np.percentile(q[f>0],97)-13;L=[];i=0
    while i<len(q):
        if q[i]>pr:
            k=i
            while k<len(q) and q[k]>pr:k+=1
            if k-i>9:L.append([i,k])
            i=k
        i+=1
    L=[(a,b) for a,b in zip(L[:-1],L[1:]) if 5<b[0]-a[1]<34 and (f[a[1]:b[0]]>0).mean()>.6]
    if not L:return None
    L=max(L,key=lambda u:u[0][1]-u[0][0]+u[1][1]-u[1][0]);en=10*np.log10(sp.sum(1)+1e-14);pr=np.median(en[L[0][0]:L[0][1]])-24;i0=L[0][0]-9
    while i0>1 and en[i0-1]>pr and f[i0-1]>0 and L[0][0]-i0<45:i0-=1
    v=max(i0+6,L[0][0]-9);return [i0,v,L[0][0],L[0][1],L[1][0],L[1][1]]
def karta(gr,d):
    """Vremenska karta: suglasnici prirodno, samoglasnik se u sredini čita naprijed-natrag pa ne zvuči zaleđeno"""
    P=[]
    for (a,b),t in zip(zip(gr[:-1],gr[1:]),d):
        n=max(4,int(t/K))
        if n<=(b-a)*1.25:P+=list(np.linspace(a,b,n,endpoint=False));continue
        r=min(7,(b-a)//4);u=max(1,b-a-2*r);m=n-2*r;q=np.arange(m)*.42;w=(q%(2*u));w=np.where(w>u,2*u-w,w);P+=list(a+np.arange(r))+list(a+r+w);e=P[-1];P+=list(np.linspace(e,b,r,endpoint=False))
    return np.array(P,float)
def deri(tekst,izl,gl='F5',ton=470,otez={-1:5.},sila=1.,sj=0,brz=.95,pad=.72,jeka=1.,dalje=0.,ime=None,mel=None):
    r=np.random.default_rng(sj);np.random.seed(sj);x=hr(tekst,gl,brz,18).astype(np.float64);a=np.abs(x);k=np.where(a>.02*a.max())[0];x=np.concatenate([np.zeros(400),x[max(0,k[0]-500):k[-1]+1200]])
    f,t=pw.harvest(x,SR,f0_floor=70,f0_ceil=520);sp=pw.cheaptrick(x,f,t,SR);ap=pw.d4c(x,f,t,SR);n=len(f);gr=None
    if ime:
        gr=glasovi_ivana(x,f,sp);assert gr,'glasovi nisu nađeni: '+izl;P=np.clip(karta(gr,ime),0,n-1.001);N=len(P);G=np.concatenate([[0],np.cumsum([max(4,int(q/K)) for q in ime])]).astype(int);cp=[G[2],G[4]];c=[gr[2],gr[4]]
    else:
        c,e=jezgre(x,f);v=np.ones(n);m0=len(c)
        for j,m in otez.items():
            if -m0<=j<m0:v+=(m-1)*np.exp(-((np.arange(n)-c[j])/5.)**2)*1.9
        pos=np.cumsum(v);N=int(pos[-1]);P=np.interp(np.arange(N),pos,np.arange(n));P=np.clip(P+.35*sum_spor(N,9,r),0,n-1.001);cp=[np.interp(i,np.arange(n),pos) for i in c]
    i0=P.astype(int);u=(P-i0)[:,None];S=np.exp((1-u)*np.log(sp[i0]+1e-16)+u*np.log(sp[i0+1]+1e-16));A=(1-u)*ap[i0]+u*ap[i0+1];zv=f[np.clip(np.round(P).astype(int),0,n-1)]>0;q=np.arange(N)
    if ime:
        zv[:]=True;gl_=10*np.log10(S.sum(1)+1e-16);va=np.median(gl_[G[2]:G[3]]) # „v” i „n” se kod deranja čuju: podigni ih na 9 dB ispod samoglasnika
        for g_,cilj in((0,-5),(1,-10),(3,-8)):
            a_,b_=G[g_],G[g_+1];d_=np.clip(va+cilj-np.median(gl_[a_:b_]),0,26);wd=np.interp(q,[a_-3,a_+2,b_-2,b_+3],[0,d_,d_,0]);S*=10**(wd/10)[:,None]
    # napon glasa: usta šire otvorena (prvi formant gore), manje pada prema visokima, pjevački pojas 2,5-4 kHz
    fr=np.linspace(0,SR/2,S.shape[1]);wr=np.where(fr<1400,fr/(1+.13*sila*(1-fr/1400)),fr);S=np.array([np.interp(wr,fr,s) for s in S]);db=np.interp(fr,[0,250,700,1500,3000,4300,7000,SR/2],[-8,-6,0,4.,9,6,0,-8])*sila
    nem=np.array([sum_spor(N,4.5,r) for _ in range(5)]);fc=np.array([500,950,1700,2900,4300]);S=S*10**(db/10);S=S*np.exp(sum(.35*nem[i][:,None]*np.exp(-((fr-fc[i])/(.28*fc[i]))**2) for i in range(5)))
    if ime: # dozivanje: zadana melodija po glasovima, u polutonovima
        kt=[];kv=[]
        for g,(m0_,m1_) in enumerate(mel):a_,b_=G[g],G[g+1];h=min(.07/K,(b_-a_)*.3);kt+=[a_+h,b_-h*.3];kv+=[m0_,m1_]
        st=np.interp(q,kt,kv)+np.where(q>N-.16/K,-5.5*((q-N+.16/K)/(.16/K))**1.6,0);z0=G[4];st-=2.2*np.exp(-np.maximum(0,q)*K/.05)
    else:
        lf=np.log2(np.where(f>0,f,np.nan));med=np.nanmedian(lf);ix=np.where(f>0)[0];lf=np.interp(np.arange(n),ix,lf[ix]);st=12*.45*(np.interp(P,np.arange(n),lf)-med)
        for j,z in enumerate(cp):d=(q-z)*K;st+=-3.2*np.exp(-((d+.11)/.05)**2)
        z0=cp[-1];kr=max(1,N-z0);w=np.clip((q-z0)/kr,-1,1);st+=np.where(w>0,np.interp(w,[0,.15,pad,1],[0,1.4,.9,-6.5]),0)
    st+=.22*sum_spor(N,3,r)+.16*sum_spor(N,14,r);dug=np.clip((q-z0)*K/.5,0,1);st+=.34*dug*np.sin(2*np.pi*5.4*q*K+sum_spor(N,2,r)*2)
    F=ton*2**(st/12)*(1+.008*r.standard_normal(N))*zv;A=np.clip(A*.8+np.interp(fr,[0,1500,4000,9000],[0,.015,.08,.2])*sila,0,1)
    y=pw.synthesize(F.astype(np.float64),np.ascontiguousarray(S),np.ascontiguousarray(A),SR,K*1000);L=len(y);tt=np.arange(L)/SR;Fi=np.interp(tt/K,np.arange(N),np.where(F>0,F,ton));fa=2*np.pi*np.cumsum(Fi)/SR
    # hrapavost: glasnice preskaču svaki drugi i treći titraj, u naletima, najviše potkraj dugog sloga
    h=np.clip(.26+.34*sum_spor(N,5,r)+.3*dug*np.clip((q/N-.55)*2,0,1),.03,.8);h=np.interp(tt/K,np.arange(N),h)*sila;y=y*(1+h*.55*np.sin(fa/2+.7)+h*.3*np.sin(fa/3));y=y/np.sqrt(np.mean(y**2)+1e-12)*.2
    en=np.sqrt(np.convolve(y**2,np.ones(1400)/1400,'same')+1e-5);y=y*(.2/en)**.22;y=np.tanh(y*(2.0*sila))/1.7+.07*np.tanh(filt(y,1800,7000)*6);y=filt(y,230,8800)
    if dalje:y=filt(y,260,8800-5200*dalje)
    # ulica: odjek od pročelja preko puta i razmazani rep
    o=np.zeros(L+int(1.5*SR));dod(o,0,y)
    for d,g,hi in((.087,.1,4600),(.171,.11,3600),(.318,.09,2700),(.49,.05,2000)):dod(o,d,filt(y,260,hi),g*jeka)
    R=r.standard_normal(int(1.2*SR))*np.exp(-np.arange(int(1.2*SR))/SR/.3);M=len(y)+len(R);rep=np.fft.irfft(np.fft.rfft(filt(y,300,3200),M)*np.fft.rfft(R,M),M);dod(o,.05,rep/np.sqrt(np.mean(rep**2)+1e-12)*.016*jeka)
    o=rub(o[:L+int(1.1*SR)],.004,.6);sf.write(f'{V2}/zv/{izl}.wav',(rms(o,.17)).clip(-.99,.99).astype(np.float32),SR);return (gr or len(c)),len(o)/SR,float(np.median(F[F>0])),float(F.max())
IV='Iváána! Ivaaanaaa!'
# (ime, tekst, glas, ton, otezanja, sila, sjeme, trajanja I-v-a-n-a u sekundama, melodija svakog glasa u polutonovima)
REDCI=[('der_iv1',IV,'F5',415,{},.9,1,(.2,.07,.42,.11,.75),((-2,-1),(-1,0),(2,2.5),(1,0),(0,-1))),('der_iv2',IV,'F5',450,{},1.,2,(.26,.07,.62,.12,1.1),((-3,-1),(-1,1),(3,3.4),(2,1),(.2,-.4))),
 ('der_iv3',IV,'F5',480,{},1.1,3,(.5,.08,.95,.13,1.25),((-5,0),(0,1),(3,3.6),(2,1),(.4,.1))),('der_iv4',IV,'F5',505,{},1.25,4,(.75,.09,1.15,.14,2.2),((-6,1),(1,2),(3.4,4),(3,3),(4.4,3.6))),
 ('der_sta','Šta je?!','F4',545,{0:4.5,-1:6.},1.,3),('der_rucak','Ručak!','F5',470,{0:1.6,-1:4.5},1.,2),('der_kaj','Kaj ima?!','F4',520,{0:1.6,-1:5.},1.,0),('der_grah','Ima graha!','F5',480,{-1:5.},1.,0),
 ('der_dijeta','Ne mogu, na dijeti sam!','F4',490,{-1:4.5},1.,3),('der_grah2','Pa grah je dijeta!','F5',480,{1:1.8,-1:4.5},1.,0),('der_susjed','Gospođo, ja bih graha!','M2',270,{-1:4.},1.,3)]
if __name__=='__main__':
    for iz,tx,gl,ton,o,si,sj,*u in REDCI:q=deri(tx,iz,gl,ton,o,si,sj,dalje=.25 if gl!='F5' else 0,**(dict(ime=u[0],mel=u[1]) if u else {}));print(iz,tx,q[0],*(round(w,2) for w in q[1:]),flush=True)
    if 'bez' not in sys.argv:
        import librosa;from faster_whisper import WhisperModel;m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3)
        for iz,tx,*_ in REDCI:a_,_=librosa.load(f'{V2}/zv/{iz}.wav',sr=16000);q,_=m.transcribe(np.concatenate([np.zeros(8000),a_,np.zeros(8000)]).astype(np.float32),language='hr',beam_size=5);print(iz,tx,'→',[(z.text.strip(),round(z.avg_logprob,2)) for z in q],flush=True)
def smijeh():
    o=np.zeros(int(3.1*SR))
    for g,tx,t0,gl,fv in(('F2','Ha, ha, ha, ha!',.05,.8,1.04),('M5','Ha, ha, ha!',.22,.8,1.),('F1','Ha ha ha ha ha!',.4,.7,1.05),('M3','He, he, he!',.1,.55,1.),('F3','Ha, ha, ha!',.75,.6,1.1),('M4','Ho, ho, ho!',.55,.55,1.)):
        w=hr(tx,g,1.35,10);w=np.interp(np.arange(int(len(w)/fv))*fv,np.arange(len(w)),w);dod(o,t0,rms(w,.1),gl)
    sf.write(f'{V2}/zv/smijeh.wav',rms(rub(o,.02,.5),.12).astype(np.float32),SR)
