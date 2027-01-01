# Izgovara sve retke iz scene.js i postav.js (izgovori); predmemorija po retku. govor.py dio ukupno
import sys,os,json,hashlib,subprocess;import numpy as np,soundfile as sf
S=os.environ.get('RAD','/tmp/claude-0/s/507041727450/scratchpad/v2');sys.path.insert(0,S+'/alati');D=S+'/govor';os.makedirs(D,exist_ok=True);SR=44100
# glas -> (uzorak, visina, brzina)
GL={'N':('F5',.95,1.04),'Z1':('F1',1.0,1.08),'Z2':('F2',1.0,1.04),'Z3':('F3',1.0,1.08),'I':('F4',1.07,1.1),'B':('F5',.9,.98),'V':('F5',1.02,1.1),'A':('F1',1.03,1.0),'K':('M1',.97,1.0),'S':('M5',.9,.9),'M1':('M2',1.0,1.08),'M2':('M3',1.0,1.1),'M3':('M4',1.03,1.08),'M4':('M5',1.0,1.04),'V2':('M2',.93,1.02)}
def kljuc(g,t):return hashlib.md5(json.dumps([g,GL[g],t]).encode()).hexdigest()[:14]
def reci(g,t):
    p=f'{D}/{kljuc(g,t)}.wav'
    if not os.path.exists(p):
        from glas import hr
        v,f,b=GL[g];w=hr(t,v,b/f,14)
        if f!=1:n=int(len(w)/f);w=np.interp(np.arange(n)*f,np.arange(len(w)),w)
        a=np.abs(w);k=np.where(a>.012*a.max())[0];w=w[max(0,k[0]-900):k[-1]+2600];r=np.sqrt(np.mean(w[np.abs(w)>.03*np.abs(w).max()]**2));w=w*.11/max(r,1e-4);w=np.tanh(w*1.15)/1.15;w[:200]*=np.linspace(0,1,200);w[-1200:]*=np.linspace(1,0,1200);sf.write(p,w.astype(np.float32),SR,subtype='FLOAT')
    return p
def podaci():
    r=subprocess.run(['node','--input-type=module','-e',"const S=await import('/home/user/muzej-nekulture/stranica/js/scene.js'),P=await import('/home/user/muzej-nekulture/stranica/js/postav.js');console.log(JSON.stringify({...S,IZLOSCI:P.IZLOSCI,GESTE:P.GESTE}))"],capture_output=True,text=True);return json.loads(r.stdout)
MZ={'m':['M1','M2','M3','M4'],'z':['Z1','Z2','Z3']}
def glas_izgovora(q):
    t=q['i'];z=q['id'] in('pljesak','kanape','seljacina','pas','sluzbenica','pusacica','majka','susjedi','ivana','rucak','halo','okvir','mrtva','svedski') ;L=MZ['z' if z else 'm'];return {'ivana':'V','rucak':'B','konobar':'K','rezervirano':'K','cjenik':'K','popis':'Z2','salter':'Z2','pas':'Z3','sluzbenica':'Z2','pusacica':'Z1','majka':'Z2','vozac':'M1','susjed':'M4','strucnjak':'M2','gost':'M3'}.get(q['id']) or L[sum(map(ord,q['id']))%len(L)]
def svi():
    P=podaci();L=[('N',t) for t in [*P['VODIC'].values(),P['KRAJ_SATA'],P['VRATAR'],*P['GUMB'],*P['NADA'].values()]]
    for s in P['SCENE'].values():L+=[(g,t) for g,t,_ in s['r'] if g[0]!='[']
    L+=[(g,t) for g,t,_ in P['TRAM']]+[(glas_izgovora(q),q['i']) for q in P['IZLOSCI']]+[(g,t) for g,t in P['GURANJE']]+[('B',q[3]) for q in P['GESTE']];return P,L
if __name__=='__main__':
    import time;t0=time.time();P,L=svi();i,n=int(sys.argv[1]),int(sys.argv[2]);s=0
    for g,t in L[i::n]:w=reci(g,t);s+=sf.info(w).duration
    print(len(L[i::n]),'redaka',round(s),'s govora za',round(time.time()-t0),'s')
