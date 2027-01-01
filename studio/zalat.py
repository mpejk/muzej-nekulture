# Alati za zvuk: sinteza, ugađanje uzoraka na ton, zapis u mp3
import os,sys,types,json,subprocess,hashlib;import numpy as np,soundfile as sf
if 'pkg_resources' not in sys.modules:m=types.ModuleType('pkg_resources');m.get_distribution=lambda n:types.SimpleNamespace(version='0');sys.modules['pkg_resources']=m
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
V2=os.environ.get('RAD','/tmp/claude-0/s/507041727450/scratchpad/v2');FS=V2+'/fs/';IZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../stranica/z/');SR=44100;rng=np.random.default_rng(7)
def uc(f):
    a,s=sf.read(FS+f+'.mp3',always_2d=True);a=a.mean(1)
    if s!=SR:from math import gcd;g=gcd(SR,s);a=resample_poly(a,SR//g,s//g)
    return a.astype(np.float64)
T=lambda d:np.arange(int(d*SR))/SR
sum_=lambda d:rng.standard_normal(int(d*SR))
def filt(x,lo=None,hi=None,r=2):
    if lo:x=sosfilt(butter(r,lo,'high',fs=SR,output='sos'),x)
    if hi:x=sosfilt(butter(r,min(hi,SR/2.1),'low',fs=SR,output='sos'),x)
    return x
def rub(x,a=.004,b=.02):
    x=x.copy();n,m=min(len(x)//2,int(a*SR)),min(len(x)//2,int(b*SR));x[:n]*=np.linspace(0,1,n);x[len(x)-m:]*=np.linspace(1,0,m);return x
norm=lambda x,v=.7:x*(v/max(1e-9,np.abs(x).max()))
def rms(x,v=.1):
    a=np.abs(x);k=x[a>.05*a.max()];return x*(v/max(1e-9,np.sqrt(np.mean(k**2))))
def dod(L,t,x,g=1.):
    i=int(t*SR);n=min(len(x),len(L)-i)
    if n>0 and i>=0:L[i:i+n]+=x[:n]*g
def zvono_(f,d,part=((1,1,1),(2.76,.5,.6),(5.4,.28,.35),(8.93,.14,.2)),tau=.5):t=T(d);return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t/(tau*q)) for k,a,q in part)
def rez(x,a,b):return x[int(a*SR):int(b*SR)].copy()
def tiho_rez(x,prag=.04,prije=.01,iza=.08):
    e=np.convolve(np.abs(x),np.ones(400)/400,'same');k=np.where(e>prag*e.max())[0];return x[max(0,k[0]-int(prije*SR)):k[-1]+int(iza*SR)]
def visina(x,lo=45,hi=420):
    import pyworld as pw;f,t=pw.harvest(x.astype(np.float64),SR,f0_floor=lo,f0_ceil=hi,frame_period=5);return f
def ugodi(x,cilj,d=None,lo=45,hi=420,klizi=0.):
    """x (uzorak s visinom) presvira se tako da mu osnovni ton u svakom trenutku bude cilj (Hz); klizi = pad u polutonovima na kraju"""
    f=visina(x,lo,hi);z=f>0
    if z.sum()<5:med=120.;f=np.full_like(f,med)
    else:f=np.interp(np.arange(len(f)),np.where(z)[0],f[z]);f=np.convolve(np.pad(f,3,'edge'),np.ones(7)/7,'valid')
    n=int((d or len(x)/SR)*SR);o=np.zeros(n);p=0.;B=256;i=0;idx=np.arange(len(x));smjer=1
    while i<n:
        k=min(B,n-i);ft=f[min(len(f)-1,int(p/SR/.005))];c=cilj*2**(-klizi*max(0,(i/n-.55)/.45)/12);r=c/ft;q=p+np.arange(k)*r;o[i:i+k]=np.interp(q,idx,x,right=0);p+=k*r;i+=k
        if p>len(x)*.93 and i<n*.97:p=len(x)*.25
    return rub(o,.004,.05)
nota=lambda s:440*2**((({'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'H':11}[s[0]]+s.count('#')-s.count('b'))+12*(int(s[-1])+1)-69)/12)
def trzaj(f,d=1.2,sj=.5):
    n=int(SR/f);b=rng.uniform(-1,1,n);b=np.convolve(b,np.ones(5)/5,'same')*sj+b*(1-sj);N=int(d*SR);o=np.zeros(N);o[:n]=b
    from scipy.signal import lfilter
    a=np.zeros(n+2);a[0]=1;a[n]=-.4985;a[n+1]=-.4985;y=lfilter([1.],a,np.concatenate([b,np.zeros(N-n)]));return rub(y,.001,.1)*.5
def gudalo(f,d,vib=.006,na=.09,ot=.16,sj=7.):
    t=T(d);o=np.zeros(len(t))
    for dt in(-.0013,0,.0017):
        ph=2*np.pi*np.cumsum(f*(1+dt)*(1+vib*np.sin(2*np.pi*(5.3+dt*300)*t+dt*999)*np.minimum(1,t/.35)))/SR;h=1
        while f*h<9000 and h<30:o+=np.sin(ph*h+dt*77*h)/h**1.05*np.exp(-h/sj)*(1+.9*np.exp(-((f*h-480)/190)**2)+.8*np.exp(-((f*h-2700)/700)**2));h+=1
    e=np.minimum(1,t/na)*np.minimum(1,(d-t)/ot);return o*np.clip(e,0,1)*.16+filt(sum_(d),1800,6000)[:len(t)]*.0025*e
def jeka(x,rt=1.8,mok=.2,hi=5200):
    n=int(rt*SR);ir=rng.standard_normal((2,n))*np.exp(-6.9*np.arange(n)/n);ir=np.stack([filt(q,180,hi) for q in ir]);ir/=np.sqrt((ir**2).sum(1,keepdims=True));x2=x if x.ndim==2 else np.stack([x,x]);return np.stack([np.concatenate([x2[c],np.zeros(n)])+mok*fftconvolve(np.concatenate([x2[c],np.zeros(1)]),ir[c]) for c in(0,1)])
def mp3(ime,x,br=56,sr=32000,stereo=False):
    p=IZ+ime+'.mp3';os.makedirs(os.path.dirname(p),exist_ok=True);x=np.asarray(x);w=f'{V2}/zv/_{os.getpid()}.wav';sf.write(w,(x.T if x.ndim==2 else x).astype(np.float32),SR,subtype='FLOAT');subprocess.run(['ffmpeg','-v','error','-y','-i',w,'-ac','2' if stereo else '1','-ar',str(sr),'-b:a',f'{br}k',p],check=True);os.remove(w);return round((x.shape[-1])/SR,3)
def petlja_mp3(ime,x,d,pret=1.2,**k):
    """Petlja duljine d: kraj se pretapa u početak; na kraj se doda još .3 s početka (preglednik vrti od .1 do .1+d)"""
    n,m=int(d*SR),int(pret*SR);X=x if x.ndim==2 else x[None];o=X[:,:n].copy();r=np.sqrt(np.linspace(0,1,m));o[:,:m]=o[:,:m]*r+X[:,n:n+m]*r[::-1];o=np.concatenate([o,o[:,:int(.3*SR)]],1);mp3(ime,o if x.ndim==2 else o[0],**k);return d
def zapis(dio,P):json.dump(P,open(f'{V2}/zv/popis_{dio}.json','w'),ensure_ascii=False)
