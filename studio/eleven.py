# Svi glasovi: ElevenLabs, model v3, hrvatski glasovi iz njihove zbirke. Ključ dodaje mrežni posrednik okruženja, u kodu ga nema.
# Jedan razgovor snima se u jednom komadu, pa likovi odgovaraju jedan drugome. Snimljeno se pamti i ne naplaćuje ponovno.
# eleven.py P U            snimi sve što se čuje u tim sobama (bez popisa: cijeli muzej)
import os,re,sys,json,base64,hashlib,subprocess,time,urllib.request,urllib.error;from concurrent.futures import ThreadPoolExecutor;import numpy as np
OVDJE=os.path.dirname(os.path.abspath(__file__));D=os.environ.get('RAD','/tmp/claude-0/s/507041727450/scratchpad/v2')+'/eleven';os.makedirs(D,exist_ok=True);SR=44100;API='https://api.elevenlabs.io/v1/'
from naglasak import jezgre,rijeci
OCJENJIVAC=os.environ.get('OCJENJIVAC','/tmp/claude-0/s/507041727450/scratchpad/ov/ven/bin/python');STAB=.5;BRZINA=6.
GLASOVI={'N':'olecVpv03asgm9w2Vs6l',  # vodič: Luka, muški glas
 'Z1':'L1kQ6rz0P1bI4L5Av3Ow','Z2':'4vkn1E85GfXGoH86xgU7','Z3':'NfdaqpoTPn7nF7WBBRTv','I':'0jvpZ98RZwx5FBOSZAc3','D':'0jvpZ98RZwx5FBOSZAc3','V':'V5O4WAcdw7w3Ccfvma8Z','B':'V5O4WAcdw7w3Ccfvma8Z','A':'JDYfAX20MbYfJGIjPTZz',
 'M1':'kpx2bGcCm6NK1UJ5jxMH','M2':'pTD8166KADi6ZFJ5FEXi','M3':'peXmQaCErbfrWCM5FqjH','M4':'TRnNlYQWHAJwo9K75wNE','K':'FEuh1dGiuX8Don6bZygL','S':'WxQSzlR1UORgKEiMk1n4','V2':'ocaele7kOTNS1wQzhbSM'}
# kako se nešto kaže: [oznaka] ide samo glumcu, na zaslonu ostaje izvorni tekst
# Engleske oznake izvedbe udvostručuju krive hrvatske naglaske (izmjereno 9 % prema 5 %), pa ih rabe samo šapat i smijeh.
GLUMA={'Ajme, vidi ovo! Umirem!':'[laughing] Ajme, vidi ovo! Umirem!','Konobar!':'[shouting] KONOBAR!','Ej! Konobaaar! Ima li koga?!':'[shouting] Ej! KONOBAAAR! Ima li koga?!'}
# Riječi koje model bez znaka naglaska izgovara krivo (izmjereno: „dijete” kao „dete”, „gumb” nesigurno)
IZGOVOR={'dijete':'dijéte','gumb':'gùmb'}
def glumi(t):return GLUMA.get(t) or re.sub(r'\b(dijete|gumb)(?=(?:|i|a|u|ima|e)\b)',lambda m:(lambda q:q[0].upper()+q[1:] if m[0][0].isupper() else q)(IZGOVOR[m[0].lower()]),t,flags=re.I)
def zovi(put,tijelo,pokusaj=0):
    r=urllib.request.Request(API+put,json.dumps(tijelo).encode(),{'Content-Type':'application/json'})
    try:return json.load(urllib.request.urlopen(r,timeout=180))
    except urllib.error.HTTPError as e:
        t=e.read().decode(errors='replace')[:500]
        if e.code in(409,429,500,502,503) and pokusaj<6:time.sleep(2*1.7**pokusaj);return zovi(put,tijelo,pokusaj+1)
        raise SystemExit(f'ElevenLabs {e.code}: {t}')
def zvuk_(b64):
    p=subprocess.run(['ffmpeg','-v','error','-i','-','-f','f32le','-ac','1','-ar',str(SR),'-'],input=base64.b64decode(b64),capture_output=True,check=True);return np.frombuffer(p.stdout,np.float32).copy()
def snimi(R,zrno=7,stab=.5):
    """R: [(glas, tekst)] -> cijela snimka i [početak, kraj] svake replike u sekundama"""
    ul=[{'text':glumi(t),'voice_id':GLASOVI[g]} for g,t in R];k=hashlib.md5(json.dumps([ul,zrno,stab]).encode()).hexdigest()[:16];p=f'{D}/{k}.npz'
    if not os.path.exists(p):
        o=zovi('text-to-dialogue/with-timestamps?output_format=mp3_44100_128',{'inputs':ul,'model_id':'eleven_v3','language_code':'hr','settings':{'stability':stab},'seed':zrno});x=zvuk_(o['audio_base64']);L=[None]*len(R)
        for q in o['voice_segments']:
            i=q['dialogue_input_index'];a,b=q['start_time_seconds'],q['end_time_seconds'];L[i]=[min(a,L[i][0]),max(b,L[i][1])] if L[i] else [a,b]
        np.savez_compressed(p,x=(x*32767).astype(np.int16),seg=np.array(L,float))
    d=np.load(p);return d['x'].astype(np.float32)/32767,d['seg'].copy()
NAG=json.load(open(OVDJE+'/naglasci.json'));OCJ=D+'/ocjene.json';IZB=D+'/izbor.json';cit=lambda p:json.load(open(p)) if os.path.exists(p) else {}
VODI='[casual, chatting quickly with a friend] '
cist=lambda t:re.sub(r'\[.*?\]\s*','',t)
slogova=lambda t:sum(len(jezgre(w)) for w in rijeci(t))
ZNAK={'a':'á','e':'é','i':'í','o':'ó','u':'ú','r':'ŕ'};ZNAK2={'a':'à','e':'è','i':'ì','o':'ò','u':'ù','r':'ŕ'}
def oznaci(t,krive,Z):
    """Riječima koje servis krivo naglašava upiše znak na pravi slog: kaput -> kàput"""
    def f(m):
        w=m[0];v=w.lower()
        if v not in krive:return w
        p,q=jezgre(v)[NAG.get(v,[1])[0]-1];return w[:q]+(Z[w[q]] if w[q] in Z else Z[w[q].lower()].upper())+w[q+1:]
    return re.sub('[A-Za-zČĆĐŠŽčćđšž]+',f,t)
def zrno_(R,z,krive=()):
    """Jedna snimka razgovora; vraća ključ. Od druge snimke nadalje krive riječi dobivaju znak naglaska"""
    U=[(g,(VODI if g=='N' else '')+oznaci(glumi(t),krive,ZNAK2 if z%2 else ZNAK)) for g,t in R];st=0. if R[0][0]=='N' else STAB;snimi(U,zrno=z,stab=st);ul=[{'text':t,'voice_id':GLASOVI[g]} for g,t in U];k=hashlib.md5(json.dumps([ul,z,st]).encode()).hexdigest()[:16];return k
def ocijeni(L):
    """L: [(ključ, [tekst replike])] -> ocjene naglasaka, u tri usporedna procesa; ocijenjeno se pamti"""
    O=cit(OCJ);N=[{'id':k,'npz':f'{D}/{k}.npz','r':r} for k,r in L if k not in O]
    if N:
        json.dump(N,open(D+'/poslovi.json','w'),ensure_ascii=False);n=min(3,len(N));J=[subprocess.Popen([OCJENJIVAC,OVDJE+'/naglasak.py',D+'/poslovi.json',f'{D}/r{i}.json',str(i),str(n)]) for i in range(n)]
        for i,q in enumerate(J):assert q.wait()==0;O.update(json.load(open(f'{D}/r{i}.json')))
        json.dump(O,open(OCJ,'w'),ensure_ascii=False)
    return O
def krivo(u):return [[w,s] for w,s,p,n in u['w'] if s not in NAG.get(w,[1])]
def izaberi(PO,najvise=6):
    """Svaku repliku snima dok naglasci nisu točni (najviše toliko puta) i pamti najbolju izvedbu"""
    I=cit(IZB);kl=lambda R,i:hashlib.md5(json.dumps([R,i],ensure_ascii=False).encode()).hexdigest()[:16]
    for z in range(1,najvise+1):
        T=[R for R in PO if any(I.get(kl(R,i),{'c':1})['c']>(0 if z<4 else .6) and I.get(kl(R,i),{'z':0})['z']<z for i in range(len(R)))]
        if not T:continue
        with ThreadPoolExecutor(4) as E:K=list(E.map(lambda R:zrno_(R,z,{w for i in range(len(R)) for w,_ in I.get(kl(R,i),{'e':[]})['e']}),T))
        O=ocijeni([(k,[t for _,t in R]) for k,R in zip(K,T)]);n=0
        for k,R in zip(K,T):
            U=O[k]
            if not U:continue
            for i,u in enumerate(U):
                if not u:continue
                e=krivo(u);c=len(e)+(0 if u['p']>.8 else (.8-u['p'])*6);q=kl(R,i);st=I.get(q)
                if st is None or c<st['c']-1e-6:I[q]={'k':k,'a':u['a'],'b':u['b'],'od':U[i-1]['b'] if i and U[i-1] else 0,'do':U[i+1]['a'] if i+1<len(U) and U[i+1] else 1e9,'e':e,'c':round(c,3),'p':u['p'],'z':z,'t':R[i][1],'g':R[i][0]}
                else:st['z']=z
                n+=bool(I[q]['e'])
        json.dump(I,open(IZB,'w'),ensure_ascii=False);print(f'krug {z}: snimljeno {len(T)}, replika s krivim naglaskom još {n}',flush=True)
    return I
def okvir_(x):n=int(.01*SR);e=np.sqrt(np.add.reduceat(x**2,np.arange(0,len(x),n))/n);return e,n
def stisni(x,naj=.2):
    """Skraćuje stanke unutar rečenice"""
    e,n=okvir_(x);t=e<.03*np.percentile(e,97);o=[];i=0;d=int(naj*SR)
    while i<len(e):
        j=i
        while j<len(e) and t[j]==t[i]:j+=1
        a,b=i*n,min(j*n,len(x));o+=[x[a:a+d//2],x[b-d//2:b]] if t[i] and b-a>d else [x[a:b]];i=j
    return np.concatenate(o)
def ubrzaj(x,k):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'rubberband=tempo={k:.3f}:formant=preserved','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).copy()
def replika(R,i,I,brzina=BRZINA):
    """Izreže najbolju izvedbu replike, skrati stanke i dovede brzinu na otprilike šest slogova u sekundi"""
    q=I[hashlib.md5(json.dumps([R,i],ensure_ascii=False).encode()).hexdigest()[:16]];x=np.load(f"{D}/{q['k']}.npz")['x'].astype(np.float32)/32767;e,n=okvir_(x);e=np.convolve(e,np.ones(3)/3,'same');g=.035*np.percentile(e,97);a,b=int(q['a']*100),min(int(q['b']*100),len(e)-1);lo=int(max(q['od']+.06,q['a']-.35)*100) if i else 0;hi=int(min(q['do']-.06,q['b']+.6,len(e)/100)*100)
    while a>lo and (e[a]>g or a>q['a']*100-3):a-=1
    while b<hi-1 and (e[b]>g or b<q['b']*100+4):b+=1
    y=stisni(x[a*n:(b+2)*n]);s=slogova(R[i][1]);v=s/max(len(y)/SR-.1,.1);k=float(np.clip(q.get('brz',brzina)/v,1,1.2)) if s>3 else 1.
    if k>1.03:y=ubrzaj(y,k)
    m=np.abs(y)>.02*max(np.abs(y).max(),.02);r=np.sqrt(np.mean(y[m]**2)) if m.any() else .1;y=np.tanh(y*np.clip(.14/max(r,1e-3),.5,2.6)*1.1)/1.1;h=min(250,len(y)//4);y[:h]*=np.linspace(0,1,h);h=min(2200,len(y)//3);y[-h:]*=np.linspace(1,0,h);return y
def razgovor(R):
    I=izaberi([R]);L=[];J=[];t=0.
    for i in range(len(R)):
        y=replika(R,i,I);J.append([t,t+len(y)/SR]);L+=[y,np.zeros(int(.16*SR))];t+=len(y)/SR+.16
    return np.concatenate(L[:-1]),J
def vika(x):
    """Koliko je glas napet: omjer energije 1-4,5 kHz prema 80-1000 Hz; kod deranja raste"""
    e=np.abs(np.fft.rfft(x))**2;f=np.fft.rfftfreq(len(x),1/SR);return float(e[(f>1000)&(f<4500)].sum()/max(e[(f>80)&(f<1000)].sum(),1e-9))
def deri(R,zrna=(1,*range(11,18)),prag=.93):
    """Deranje preko ulice: cijeli razgovor viče se više puta, pa se za svaku repliku uzme najglasnija izvedba koja je razumljiva i ima točan naglasak.
    Riječi se pišu normalno: razvučeno pisanje („Ivaaana“) servis ne zna izgovoriti."""
    U=[(g,'[shouting] '+t) for g,t in R];ul=[{'text':t,'voice_id':GLASOVI[g]} for g,t in U]
    with ThreadPoolExecutor(4) as E:list(E.map(lambda z:snimi(U,zrno=z,stab=0.),zrna))
    K=[hashlib.md5(json.dumps([ul,z,0.]).encode()).hexdigest()[:16] for z in zrna];O=ocijeni([(k,[t for _,t in R]) for k in K]);I={};L=[]
    for i in range(len(R)):
        N=[]
        for k in K:
            u=O[k] and O[k][i]
            if not u:continue
            x=np.load(f'{D}/{k}.npz')['x'].astype(np.float32)/32767;N.append((u['p']>=prag and not krivo(u),vika(x[int(u['a']*SR):int(u['b']*SR)]) if u['p']>=prag else u['p'],k,u))
        _,v,k,u=max(N,key=lambda q:q[:2]);I[hashlib.md5(json.dumps([R,i],ensure_ascii=False).encode()).hexdigest()[:16]]={'k':k,'a':u['a'],'b':u['b'],'od':O[k][i-1]['b'] if i and O[k][i-1] else 0,'do':O[k][i+1]['a'] if i+1<len(R) and O[k][i+1] else 1e9};L.append((R[i][1],round(v,2),u['p']))
    print('deranje:',*L);return [replika(R,i,I,brzina=0) for i in range(len(R))]
def reci(g,t):return razgovor([(g,t)])[0]
def podaci():
    r=subprocess.run(['node','--input-type=module','-e',"const S=await import(process.argv[1]+'/scene.js'),P=await import(process.argv[1]+'/postav.js');console.log(JSON.stringify({...S,IZLOSCI:P.IZLOSCI,GESTE:P.GESTE}))",OVDJE+'/../stranica/js'],capture_output=True,text=True,check=True);return json.loads(r.stdout)
def prizor(P,id):return [(g,t) for g,t,_ in P['SCENE'][id]['r'] if g[0]!='[']
if __name__=='__main__':
    from govor import glas_izgovora
    P=podaci();so=sys.argv[1:];U=[q for q in P['IZLOSCI'] if not so or q['s'] in so];PO=[]
    for q in U:
        if q['id'] in P['SCENE']:R=prizor(P,q['id']);PO+=[R] if q['id']!='ivana' else []
        PO+=[[('N',P['OBJASNJENJA'][q['id']])],[(glas_izgovora(q),q['i'])]]
    PO+=[[('N',t)] for s,t in P['VODIC'].items() if not so or s in so];ima=lambda k:not so or k in so;PO+=[[(g,t)] for g,t in P['GURANJE'] if ima('P')]+[[('B',q[3])] for q in P['GESTE'] if ima('B')]+[[(g,t)] for g,t,_ in P['TRAM'] if ima('T')]+([[('N',P['KRAJ_OBILASKA'])]] if ima('C') else []);z=sum(len(glumi(t)) for R in PO for _,t in R);print(len(PO),'snimaka,',z,'znakova',flush=True)
    I=izaberi(PO);kr=[(q['g'],q['t'],q['e'],round(q['p'],2)) for R in PO for i in range(len(R)) for q in [I.get(hashlib.md5(json.dumps([R,i],ensure_ascii=False).encode()).hexdigest()[:16])] if q and q['c']>0]
    for q in kr:print('  ostalo:',*q)
    with ThreadPoolExecutor(4) as E:L=list(E.map(razgovor,PO))
    'ivana' in {q['id'] for q in U} and deri(prizor(P,'ivana'));print('gotovo,',round(sum(len(y) for y,_ in L)/SR),'s govora')
