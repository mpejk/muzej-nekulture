# „Ivana!“ s balkona: izgovoreno, zatim otegnuto i podignuto kao dozivanje. I smijeh društva.
import re
from zalat import *;sys.path.insert(0,V2+'/alati');import pyworld as pw
from glas import hr
def zovi(izl,kraj,visina_=1.,dulje=1.,sj=0,gl='F5',otez=(2.2,2.8)):
    np.random.seed(sj);x=hr('Ivana!',gl,.85,16).astype(np.float64);a=np.abs(x);k=np.where(a>.02*a.max())[0];x=x[max(0,k[0]-500):k[-1]+1500];f,t=pw.harvest(x,SR,f0_floor=90,f0_ceil=500);sp=pw.cheaptrick(x,f,t,SR);ap=pw.d4c(x,f,t,SR)
    n=len(f);e=np.array([np.sqrt(np.mean(x[max(0,int(i*.005*SR)-300):int(i*.005*SR)+300]**2)+1e-12) for i in range(n)]);w=f>0;vr=[i for i in range(2,n-2) if e[i]==e[max(0,i-9):i+10].max() and e[i]>.35*e.max() and w[i]];print('jezgre',vr,'od',n)
    # samoglasnici I-A-A: najjača tri vrha; drugi i treći se otežu
    c=[vr[0]] if vr else [n//5]
    for i in vr[1:]:
        if i-c[-1]>18:c.append(i)
    c=(c+[n//2,int(n*.8)])[:3] if len(c)<3 else [c[0],c[len(c)//2],c[-1]];v=np.ones(n)
    for j,(q,m) in enumerate(zip(c,(1.15,otez[0]*dulje,otez[1]*dulje))):v+=(m-1)*np.exp(-((np.arange(n)-q)/5.5)**2)*1.5
    pos=np.cumsum(v);N=int(pos[-1]);P=np.interp(np.arange(N),pos,np.arange(n));i0=np.clip(P.astype(int),0,n-2);u=(P-i0)[:,None];S=np.exp((1-u)*np.log(sp[i0]+1e-16)+u*np.log(sp[i0+1]+1e-16));A=(1-u)*ap[i0]+u*ap[i0+1]
    g=np.where(f[np.clip(np.round(P).astype(int),0,n-1)]>0,1,0);a1,a2=np.interp(c[1],np.arange(n),pos),np.interp(c[2],np.arange(n),pos);q=np.arange(N);H=390*visina_
    F=np.interp(q,[0,a1*.45,a1,a1+(a2-a1)*.62,a2,N],[H*.72,H*.8,H*1.0,H*1.0,H*.80*kraj,H*.76*kraj])*(1+.012*np.sin(2*np.pi*5.6*q*.005)*(q>a1))*g;fr=np.linspace(0,SR/2,S.shape[1]);S=S*(1+1.5*np.exp(-((fr-2900)/900)**2)*np.ones(1)+.5*np.exp(-((fr-1300)/500)**2))
    y=pw.synthesize(F.astype(np.float64),S.astype(np.float64),np.clip(A,0,1).astype(np.float64),SR);y=np.tanh(rms(y,.24)*1.6)/1.6;y=filt(y,160,9000);o=np.zeros(int(len(y)+.55*SR));dod(o,0,y);dod(o,.21,filt(y,300,2600),.11);dod(o,.37,filt(y,350,1900),.05);o=rub(o,.004,.25);sf.write(f'{V2}/zv/{izl}.wav',(rms(o,.15)).astype(np.float32),SR);print(izl,round(len(o)/SR,2),'s')
if __name__=='__main__':
    import librosa,shutil
    from faster_whisper import WhisperModel
    m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3);ok=[]
    for i,(gl,oz,vi) in enumerate([('F5',(1.7,2.0),1.0),('F4',(1.9,2.3),1.0),('F5',(2.1,2.6),1.06),('F2',(1.9,2.3),1.0),('F1',(1.8,2.2),1.),('F3',(1.9,2.3),1.)]):
        zovi(f'_iv{i}',1.0 if i%2 else 1.1,vi,1.,i,gl,oz);a_,_=librosa.load(f'{V2}/zv/_iv{i}.wav',sr=16000);q,_=m.transcribe(np.concatenate([np.zeros(8000),a_,np.zeros(8000)]).astype(np.float32),language='hr',beam_size=5);q=[(z.text.strip(),round(z.avg_logprob,2)) for z in q];print(i,gl,q);ok+=[(z[1],i) for z in q if re.sub(r'\W','',z[0]).lower()=='ivana']
    print('prepoznato',ok)
def smijeh():
    o=np.zeros(int(3.1*SR));r=np.random.default_rng(3)
    for g,tx,t0,gl,fv in(('F2','Ha, ha, ha, ha!',.05,.8,1.04),('M5','Ha, ha, ha!',.22,.8,1.),('F1','Ha ha ha ha ha!',.4,.7,1.05),('M3','He, he, he!',.1,.55,1.),('F3','Ha, ha, ha!',.75,.6,1.1),('M4','Ho, ho, ho!',.55,.55,1.)):
        w=hr(tx,g,1.35,10);w=np.interp(np.arange(int(len(w)/fv))*fv,np.arange(len(w)),w);dod(o,t0,rms(w,.1),gl)
    sf.write(f'{V2}/zv/smijeh.wav',rms(rub(o,.02,.5),.12).astype(np.float32),SR)
