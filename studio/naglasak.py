# Mjeri na kojem je slogu naglasak u snimljenom govoru: naglasak.py poslovi.json rezultat.json [dio ukupno]
# poslovi: [{"id","npz","r":[tekst replike...]}]; rezultat: {id:[{"a","b","p","w":[[riječ, slog, pouzdanost, slogova]]}]}
# Oba modela izradila je istraživačka skupina CLASSLA. Točnost naglašenog sloga na hrvatskom: 99,1 % (Ljubešić, Porupski i Rupnik, Interspeech 2025).
import os,sys,re,json,warnings,logging;import numpy as np
os.environ.setdefault('HF_HUB_OFFLINE','1') # modeli se jednom skinu; provjera na mreži zna zapeti
A='classla/wav2vec2-xls-r-parlaspeech-hr';N='classla/Wav2Vec2BertPrimaryStressAudioFrameClassifier';PAD=1
def rijeci(t):return re.findall('[a-zčćđšž]+',re.sub(r'\[.*?\]',' ',t).lower().replace('’',''))
def jezgre(w):
    """Slogovi: [prvo, zadnje slovo jezgre]; „ije“ je jedan slog, r između suglasnika nosi slog"""
    L=[];i=0
    while i<len(w):
        if w[i:i+3]=='ije':L.append([i,i+2]);i+=3;continue
        if w[i] in 'aeiou' or (w[i]=='r' and (i==0 or w[i-1] not in 'aeiou') and i+1<len(w) and w[i+1] not in 'aeiouj'):L.append([i,i])
        i+=1
    return L
if __name__=='__main__':
    import torch,torchaudio.functional as AF;warnings.filterwarnings('ignore');logging.disable(logging.WARNING);torch.set_num_threads(2)
    from transformers import AutoFeatureExtractor,Wav2Vec2BertForAudioFrameClassification,Wav2Vec2ForCTC,Wav2Vec2Processor
    from transformers.utils import logging as tl;tl.disable_progress_bar()
    pr=Wav2Vec2Processor.from_pretrained(A);am=Wav2Vec2ForCTC.from_pretrained(A).eval();fe=AutoFeatureExtractor.from_pretrained(N);nm=Wav2Vec2BertForAudioFrameClassification.from_pretrained(N).eval();VOC=pr.tokenizer.get_vocab()
    i0,n0=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,1);P=json.load(open(sys.argv[1]))[i0::n0];O={};t1=sum
    @torch.no_grad()
    def mjeri(x,R):
        RW=[rijeci(t) for t in R];ids=[];mj=[]
        for r,W in enumerate(RW):
            for i,w in enumerate(W):
                if ids:ids.append(VOC[' ']);mj.append(None)
                for j,c in enumerate(w):
                    if c in VOC:ids.append(VOC[c]);mj.append((r,i,j))
        lp=torch.log_softmax(am(pr(x,sampling_rate=16000,return_tensors='pt').input_values).logits,-1);a,s=AF.forced_align(lp,torch.tensor([ids]),blank=PAD);k=len(x)/16000/lp.shape[1];V={}
        for q,m in zip(AF.merge_tokens(a[0],s[0].exp(),blank=PAD),mj):
            if m:V[m]=(q.start*k,q.end*k,float(q.score))
        U=[];Y=[]
        for r,W in enumerate(RW):
            K=[v for m,v in V.items() if m[0]==r]
            if not K:U.append(None);continue
            L=[]
            for i,w in enumerate(W):
                J=[[z for z in range(p,q+1) if (r,i,z) in V] for p,q in jezgre(w)]
                if len(J)<2 or not all(J):continue
                Q=[V[r,i,z] for z in range(len(w)) if (r,i,z) in V];a=max(0,Q[0][0]-.03);b=min(len(x)/16000,Q[-1][1]+.06);y=x[int(a*16000):int(b*16000)];y=np.pad(y,(0,max(0,2400-len(y))));z=[w,0,0.,len(J)];L.append(z);Y.append((y,a,[np.mean([(V[r,i,z_][0]+V[r,i,z_][1])/2 for z_ in g])+.015 for g in J],z))
            U.append({'a':round(K[0][0],3),'b':round(K[-1][1],3),'p':round(float(np.mean([v[2] for v in K])),3),'w':L})
        Y.sort(key=lambda q:len(q[0]))
        for m in range(0,len(Y),12):
            G=Y[m:m+12];PR=torch.softmax(nm(**fe([q[0] for q in G],sampling_rate=16000,return_tensors='pt',padding=True)).logits,-1)[:,:,1].numpy()
            for (y,a,c,z),p in zip(G,PR):
                p=p[:max(3,int(len(y)/320))];e=np.abs((a+.02*np.arange(len(p))+.01)[:,None]-np.array(c)[None]).argmin(1);S=np.array([p[e==n].sum() for n in range(len(c))]);z[1]=int(S.argmax())+1;z[2]=round(float(S.max()/max(S.sum(),1e-6)),2)
        return U
    for q in P:
        d=np.load(q['npz']);x=d['x'].astype(np.float32)/32767;x=np.interp(np.arange(0,len(x),44100/16000),np.arange(len(x)),np.convolve(x,np.ones(3)/3,'same')).astype(np.float32)
        try:O[q['id']]=mjeri(x,q['r'])
        except Exception as e:O[q['id']]=None;print(q['id'],type(e).__name__,str(e)[:120],file=sys.stderr)
    json.dump(O,open(sys.argv[2],'w'),ensure_ascii=False)
