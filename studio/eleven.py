# Svi glasovi: ElevenLabs, model v3, hrvatski glasovi iz njihove zbirke. Ključ dodaje mrežni posrednik okruženja, u kodu ga nema.
# Jedan razgovor snima se u jednom komadu, pa likovi odgovaraju jedan drugome. Snimljeno se pamti i ne naplaćuje ponovno.
# eleven.py P U            snimi sve što se čuje u tim sobama (bez popisa: cijeli muzej)
import os,re,sys,json,base64,hashlib,subprocess,time,urllib.request,urllib.error;from concurrent.futures import ThreadPoolExecutor;import numpy as np
OVDJE=os.path.dirname(os.path.abspath(__file__));D=os.environ.get('RAD','/tmp/claude-0/s/507041727450/scratchpad/v2')+'/eleven';os.makedirs(D,exist_ok=True);SR=44100;API='https://api.elevenlabs.io/v1/'
GLASOVI={'N':'FXlzTee7Zx2caYKIAwBF',  # vodič: Nina
 'Z1':'eqAqnItEUARzEkoDCTJ1','Z2':'iahPPG34ls0Mm3W0DBhh','Z3':'jEKeTj7nqDtk1QSNwXkO','I':'0jvpZ98RZwx5FBOSZAc3','D':'0jvpZ98RZwx5FBOSZAc3','V':'V5O4WAcdw7w3Ccfvma8Z','B':'V5O4WAcdw7w3Ccfvma8Z','A':'4vkn1E85GfXGoH86xgU7',
 'M1':'kpx2bGcCm6NK1UJ5jxMH','M2':'pTD8166KADi6ZFJ5FEXi','M3':'peXmQaCErbfrWCM5FqjH','M4':'TRnNlYQWHAJwo9K75wNE','K':'FEuh1dGiuX8Don6bZygL','S':'WxQSzlR1UORgKEiMk1n4','V2':'ocaele7kOTNS1wQzhbSM'}
# kako se nešto kaže: [oznaka] ide samo glumcu, na zaslonu ostaje izvorni tekst
GLUMA={'Ivana!':'[shouting from a balcony] Ivana!','Ivaaana!':'[shouting louder] Ivaaaanaaa!','Iiiivaaaanaaaa!':'[screaming angrily at the top of her lungs] IVAAAAANAAAAA!!!','Štaaaa jeeee?!':'[shouting back, annoyed] ŠTAAAA JEEEE?!','Ručaaaak!':'[shouting] RUČAAAAK!','Kaj imaaaa?!':'[shouting] KAJ IMAAAA?!',
 'Au!':'[hurt] Au!','Ajme, vidi ovo! Umirem!':'[laughing] Ajme, vidi ovo! Umirem!','Nije. Moj je isto crn.':'[indifferent] Nije. Moj je isto crn.','Ja samo nešto pitam.':'[innocently] Ja samo nešto pitam.','Kojeg?':'[annoyed] Kojeg?','Koji pas?':'[innocently] Koji pas?','Vidjet će nas.':'[whispering] Vidjet će nas.','Ostavi ga tu.':'[whispering] Ostavi ga tu.','Onda mahni.':'[dryly] Onda mahni.','Samo dvije minute.':'[casually] Samo dvije minute.'}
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
    ul=[{'text':GLUMA.get(t,t),'voice_id':GLASOVI[g]} for g,t in R];k=hashlib.md5(json.dumps([ul,zrno,stab]).encode()).hexdigest()[:16];p=f'{D}/{k}.npz'
    if not os.path.exists(p):
        o=zovi('text-to-dialogue/with-timestamps?output_format=mp3_44100_128',{'inputs':ul,'model_id':'eleven_v3','language_code':'hr','settings':{'stability':stab},'seed':zrno});x=zvuk_(o['audio_base64']);L=[None]*len(R)
        for q in o['voice_segments']:
            i=q['dialogue_input_index'];a,b=q['start_time_seconds'],q['end_time_seconds'];L[i]=[min(a,L[i][0]),max(b,L[i][1])] if L[i] else [a,b]
        np.savez_compressed(p,x=(x*32767).astype(np.int16),seg=np.array(L,float))
    d=np.load(p);return d['x'].astype(np.float32)/32767,d['seg'].copy()
# uzvici koji se snimaju zasebno, s odabranom izvedbom: [uputa glumcu, zrno]
VIK={'Ivaaana!':('[shouting very loudly, calling from a balcony] Ivaaaaaanaaaaaa!!!',4),'Iiiivaaaanaaaa!':('[screaming at the top of her lungs, furious, drawn out] IIIIVAAAAAAAAAANAAAAAAAAAAAAA!!!!',2),'Štaaaa jeeee?!':('[yelling back from far away, annoyed, drawn out] ŠTAAAAAAA JEEEEEEE?!',1),'Ručaaaak!':('[shouting, drawn out] RUUUČAAAAAAAK!!!',3),'Kaj imaaaa?!':('[yelling, drawn out] KAJ IMAAAAAAA?!',2),'Ima graaaaha!':('[shouting very loudly, drawn out] IMA GRAAAAAAAHA!!!',4)}
def razgovor(R,**k):
    if len(R)==1 and R[0][1] in VIK:
        u,z=VIK[R[0][1]];k={'zrno':z,'stab':0.};R=[(R[0][0],u)]
    return _razgovor(R,**k)
def _razgovor(R,**k):
    """Cijeli razgovor i granice replika pomaknute u stvarnu tišinu između njih; rubovi bez praznine, glasnoća ujednačena po replici"""
    x,S=snimi(R,**k);n=int(.01*SR);e=np.sqrt(np.add.reduceat(x**2,np.arange(0,len(x),n))/n);e=np.convolve(e,np.ones(3)/3,'same');ti=e<.035*np.percentile(e,97);N=len(S);T=len(e)
    # kandidati za granicu: sve tišine; izbor: trajanje replike u skladu s duljinom teksta, dulja tišina bolja, blizu vremenu servisa
    K=[];i=0
    while i<T:
        if ti[i]:
            j=i
            while j<T and ti[j]:j+=1
            if j-i>=6 and i>5 and j<T-5:K.append((i,j))
            i=j
        else:i+=1
    if N>1 and len(K)>=N-1:
        zn=np.array([len(re.sub(r'\[.*?\]','',t))*.062+.3 for _,t in R]);B=[(0,0,0)]+[(a,b,b-a) for a,b in K]+[(T,T,0)];M=len(B);C=np.full((N+1,M),1e9);O=np.zeros((N+1,M),int);C[0,0]=0
        for r in range(1,N+1):
            for m in range(r,M):
                if (r==N)!=(m==M-1):continue
                for p in range(r-1,m):
                    if C[r-1,p]>=1e9:continue
                    d=(B[m][0]-B[p][1])/100;c=C[r-1,p]+2.2*abs(np.log(max(d,.05)/zn[r-1]))+(0 if r==N else -1.1*min(B[m][2]/100,.9)+.5*abs((B[m][0]+B[m][1])/200-S[r-1][1]))
                    if c<C[r,m]:C[r,m]=c;O[r,m]=p
        m=M-1;G=[]
        for r in range(N,0,-1):
            m=O[r,m]
            if r>1:G.append((B[m][0]+B[m][1])/200)
        G=[0.]+G[::-1]
    else:G=[0.]+[float(q[0]) for q in S[1:]]
    G.append(len(x)/SR);y=x.copy();I=[]
    for i in range(len(S)):
        a,b=int(G[i]*SR),int(G[i+1]*SR);q=x[a:b];m=np.abs(q)>.02*max(np.abs(q).max(),.02);j=np.where(m)[0];r=np.sqrt(np.mean(q[m]**2)) if m.any() else .1;f=np.clip(.14/max(r,1e-3),.5,2.6);y[a:b]=q*f;I.append([float(a+(j[0] if len(j) else 0))/SR,float(a+(j[-1] if len(j) else 0))/SR])
    y=np.tanh(y*1.1)/1.1;o=max(0,I[0][0]-.05);z=min(len(y)/SR,I[-1][1]+.12);y=y[int(o*SR):int(z*SR)];y[:300]*=np.linspace(0,1,300);y[-2500:]*=np.linspace(1,0,2500);return y,[[a-o,b-o] for a,b in I]
def reci(g,t,**k):return razgovor([(g,t)],**k)[0]
def podaci():
    r=subprocess.run(['node','--input-type=module','-e',"const S=await import(process.argv[1]+'/scene.js'),P=await import(process.argv[1]+'/postav.js');console.log(JSON.stringify({...S,IZLOSCI:P.IZLOSCI,GESTE:P.GESTE}))",OVDJE+'/../stranica/js'],capture_output=True,text=True,check=True);return json.loads(r.stdout)
def prizor(P,id):return [(g,t) for g,t,_ in P['SCENE'][id]['r'] if g[0]!='[']
if __name__=='__main__':
    from govor import glas_izgovora
    P=podaci();so=sys.argv[1:];U=[q for q in P['IZLOSCI'] if not so or q['s'] in so];PO=[]
    for q in U:
        if q['id'] in P['SCENE']:R=prizor(P,q['id']);PO+=[[r] for r in R] if q['id']=='ivana' else [R]
        PO+=[[('N',P['OBJASNJENJA'][q['id']])],[(glas_izgovora(q),q['i'])]]
    PO+=[[('N',t)] for s,t in P['VODIC'].items() if not so or s in so];z=sum(len(GLUMA.get(t,t)) for R in PO for _,t in R);print(len(PO),'snimaka,',z,'znakova',flush=True)
    with ThreadPoolExecutor(4) as E:L=list(E.map(razgovor,PO))
    print('gotovo,',round(sum(len(y) for y,_ in L)/SR),'s govora')
