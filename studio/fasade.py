# Ista ulica dvaput, za prozore tramvaja: lijevo kako jest (grad.webp), desno kako je nacrtana u projektu (gradcist.webp).
# RAD=... python fasade.py <mapa s teksturama Poly Haven> <mapa s fontovima>; slova i grafite crta fasade.mjs
import sys,os,json,subprocess,math;import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as G
TX,FON=sys.argv[1:3];OV=os.path.dirname(os.path.abspath(__file__));IZ=OV+'/../stranica/s';W,H,M=4096,725,97.;r=np.random.default_rng(12)
# kuće: širina, boja u projektu, prozorskih osi, prizemlje [vrsta, od, širina, naziv]
KUCE=[(7.2,(214,178,120),3,[('ducan',.55,3.6,'KNJIŽARA'),('veza',4.75,1.7,'')]),(6.4,(176,193,178),2,[('prozor',.7,1.25,''),('ducan',2.6,3.3,'POSTOLAR')]),
 (7.6,(206,160,142),3,[('ducan',.5,2.9,'PEKARNICA'),('veza',3.95,1.6,''),('prozor',6.05,1.1,'')]),(6.8,(222,206,170),3,[('veza',.5,1.7,''),('ducan',2.7,3.6,'CVJEĆARNICA')]),
 (7.4,(170,184,200),3,[('prozor',.55,1.2,''),('ducan',2.25,3.0,'URAR'),('prozor',5.7,1.2,'')]),(W/M-35.4,(208,186,150),2,[('ducan',.5,3.7,'MJEŠOVITA ROBA'),('veza',4.75,1.6,'')])]
def sum_(b=2.,ax=1.,ay=1.):
    """Periodičan razlomljeni šum, vrijednosti jednoliko 0..1"""
    fy=np.fft.fftfreq(H)[:,None]*H*ay;fx=np.fft.rfftfreq(W)[None]*W*ax*H/W;f=np.sqrt(fx**2+fy**2)+.7;S=np.fft.rfft2(r.standard_normal((H,W)))/f**(b/2+.5);a=np.fft.irfft2(S,(H,W));o=np.argsort(np.argsort(a[::3,::3].ravel()));s=np.sort(a[::3,::3].ravel());return np.interp(a,s,np.linspace(0,1,len(s))).astype(np.float32)
_t={}
def tex(n,m=2.6,zas=1.,dob=1.,pom=None):
    """Fotografska tekstura popločena preko cijele slike; m = metara po pločici, zas = zasićenost"""
    k=(n,m)
    if k not in _t:s=max(8,round(W/round(W/(m*M))));_t[k]=np.asarray(Image.open(f'{TX}/{n}.jpg').convert('RGB').resize((s,s),Image.LANCZOS),np.float32)/255
    a=_t[k];s=a.shape[0];o=pom or (r.integers(0,s),r.integers(0,s));y=(np.arange(H)+o[0])%s;x=(np.arange(W)+o[1])%s;b=a[y][:,x];l=b.mean(-1,keepdims=True);return (l+(b-l)*zas)*dob
def maska(*P):
    """Mnogokuti u metrima (x, visina od pločnika)"""
    i=Image.new('L',(W*2,H*2));d=ImageDraw.Draw(i)
    for p in P:d.polygon([(x*M*2,(H-16-z*M)*2) for x,z in p],fill=255)
    return np.asarray(i.resize((W,H),Image.BOX),np.float32)/255
R=lambda x,z,w,h:[(x,z),(x+w,z),(x+w,z+h),(x,z+h)]
def kosi(x,z,w,h,k):c,s=math.cos(k),math.sin(k);return [(x+a*c-b*s,z+a*s+b*c) for a,b in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))]
class Slika:
    def __init__(s):s.a=np.zeros((H,W,3),np.float32)
    def na(s,m,c,al=1.):c=np.asarray(c,np.float32);c=c/255 if c.ndim==1 else c;m=(m*al)[...,None];s.a=s.a*(1-m)+c*m
    def tama(s,m,k):s.a*=(1-np.clip(m,0,1)*k)[...,None]
    def sjena(s,m,dx=.05,dz=.08,mek=5,k=.5):q=np.roll(G(m,mek),(int(dz*M),int(dx*M)),(0,1));s.tama(q*(1-m),k)
    def reljef(s,m,k=.5,d=2):e=np.roll(m,(d,d),(0,1));s.tama(np.clip(e-m,0,1),k);s.a+=(np.clip(np.roll(m,(-d,-d),(0,1))-m,0,1)*.12)[...,None]
yy=((H-16-np.arange(H))/M)[:,None].astype(np.float32);xx=(np.arange(W)/M)[None].astype(np.float32)
def ulica(lose):
    global r
    r=np.random.default_rng(12);S=Slika();x0=0.;znak=[];curi=np.zeros((H,W),np.float32);n1,n2,n3=sum_(2.1),sum_(1.7),sum_(2.6);fin=sum_(.9)
    if lose:T_=[tex('worn_plaster_wall',3.1,.5),tex('rough_plaster_brick_04',2.8,.5),tex('worn_mossy_plasterwall',3.,.6),tex('rough_plaster_broken',2.9,.25),tex('damaged_plaster',3.1,.5)];cig=[tex('broken_brick_wall',2.2,.42,.72),tex('wall_bricks_plaster',2.4,.45,.8),tex('red_brick_plaster_patch_02',2.5,.42,.7)]
    zb=tex('plastered_wall_02',2.7,.2,1.28)
    def curenje(x,z,w,g,L=1.1):
        nonlocal curi
        c=r.random(W);c=np.convolve(c,np.ones(5)/5,'same')**3*2.6;d=np.clip(z-yy,0,None);curi+=np.where((xx>x)&(xx<x+w)&(yy<z),c[None]*np.exp(-d/(L*(.4+r.random(W)[None])))*g,0)
    def okno(x,z,w,h,st):
        okv=maska(R(x-.13,z-.1,w+.26,h+.24));pr=maska(R(x,z,w,h));kr=(255,250,238)
        if lose:okv=okv*(n2>.2);S.na(okv,T_[1]*.95);S.reljef(okv,.45)
        else:S.na(okv,zb*1.02);S.sjena(okv,.04,.06,3,.35)
        S.na(pr,(20,23,26) if lose else (70,92,108))
        if not lose:
            S.na(pr*np.clip((yy-z)/h,0,1),(176,204,220),.75);S.na(maska([(x,z+h*.25),(x+w,z+h*.8),(x+w,z+h),(x+w*.5,z+h),(x,z+h*.5)]),(235,243,246),.22);[S.na(maska([(x+(w if e else 0),z+h),(x+(w-.34 if e else .34),z+h),(x+(w-.1 if e else .1),z)]+[(x+(w if e else 0),z)]),(247,243,232),.8) for e in(0,1)]
            ok=[R(x,z,.06,h),R(x+w-.06,z,.06,h),R(x+w/2-.04,z,.08,h),R(x,z,w,.07),R(x,z+h-.06,w,.06)];S.na(maska(*ok),kr);S.sjena(maska(R(x-.1,z+h,w+.2,.12)),0,.08,4,.5);da=maska(R(x-.18,z-.16,w+.36,.1));S.na(da,zb*1.08);S.sjena(da,.02,.09,3,.45);return
        pras=np.clip(n3*1.1+(yy-z)/h*-.4,0,1);S.na(pr*pras,(98,98,92),.55)
        ok=maska(R(x,z,.07,h),R(x+w-.07,z,.07,h),R(x+w/2-.04,z,.09,h),R(x,z,w,.07));cv=tex('wood_peeling_paint_weathered',1.2,.15,1.35)
        if st=='razbijen':
            for e in range(2):
                cx,cz=x+w*(.27+.48*e),z+h*(.45+.2*r.random());n=9;A=np.sort(r.random(n)*6.283);pu=[];[pu.extend([(cx+math.cos(a)*w*.26*(.5+.5*r.random()),cz+math.sin(a)*h*.36*(.55+.45*r.random())),(cx+math.cos(a+.3)*w*.09,cz+math.sin(a+.3)*h*.12)]) for a in A];g=maska(pu);S.na(g*pr,(7,8,9));S.reljef(g*pr,.1,1);S.a+=(np.clip(np.roll(g,(-2,1),(0,1))-g,0,1)*pr*.28)[...,None]
            S.na(ok,cv)
        elif st=='daske':
            S.na(ok,cv);D_=tex('weathered_planks',1.1,.3,1.15)
            for k in range(4):b=maska(kosi(x+w/2,z+h*(.15+.235*k),w+.24,.24+.05*r.random(),(r.random()-.5)*.13));S.sjena(b,.02,.05,2,.6);S.na(b,np.transpose(D_[:, :H],(1,0,2))[:H,:][:,np.arange(W)%H] if False else D_*(.8+.5*r.random()))
        elif st=='roleta':S.na(ok,cv);g=h*(.35+.5*r.random());k_=(r.random()-.5)*.16;b=maska([(x,z+h),(x+w,z+h),(x+w,z+h-g+k_),(x,z+h-g-k_)]);S.na(b,tex('painted_metal_shutter',1.05,.1,.95));S.reljef(b,.5)
        elif st=='karton':S.na(ok,cv);b=maska(R(x+w*.54,z+.07,w*.4,h*.9));S.na(b,(112,98,78));S.tama(b*(n2>.6),.35);S.na(maska(R(x+w*.54,z+h*.48,w*.4,.06)),(150,146,136),.7)
        elif st=='zazidan':S.na(pr,tex('dirty_concrete',1.5,.3,.95));[S.tama(maska(R(x,z+.24*k,w,.018)),.5) for k in range(1,int(h/.24)+1)];[S.tama(maska(R(x+(.48*q+(.24 if k%2 else 0))%w,z+.24*k,.018,.24))*pr,.45) for k in range(int(h/.24)+1) for q in range(4)];S.tama(np.clip(G(pr,8)*(1-pr),0,1),.1)
        else:S.na(ok,cv)
        S.tama(np.clip((z+h-yy)/.28,0,1)<1.*(pr>.5) if False else pr*np.clip(1-(z+h-yy)/.3,0,1),.6);da=maska(R(x-.18,z-.16,w+.36,.1))*(n1>.16);S.na(da,T_[1]);S.sjena(da,.02,.09,3,.6);curenje(x-.15,z-.16,w+.3,.9,1.3)
    for i,(w,f,ns,pz) in enumerate(KUCE):
        K=((xx>=x0)&(xx<x0+w)).astype(np.float32)*np.ones((H,1),np.float32);b=np.array(f,np.float32)/255
        if lose:
            siv=b.mean()*.55+b*.45;z_=T_[i%5]*.62+T_[(i+2)%5]*.38;z_=z_/z_.mean()*.47;S.na(K,z_*siv/siv.mean());vl=K*np.clip((1.15+.9*n3-yy)/.9,0,1);S.na(vl,tex('worn_mossy_plasterwall',2.4,.55,.42),.72)
        else:S.na(K,zb*b/.96);so=K*(yy<.62);S.na(so,tex('plastered_wall_04',2.,.1,1.15));S.reljef(so,.35)
        if lose: # žbuka otpada: pri tlu, uz rubove, ispod vijenaca i oko prozora
            te=n1*.72+n2*.28;rub=np.minimum(xx-x0,x0+w-xx);t=.665-.3*np.exp(-yy/.75)-.15*np.exp(-rub/.45)-.13*np.exp(-np.abs(yy-3.45)/.28)-.12*np.exp(-np.abs(yy-7.2)/.35)+(.05 if i%2 else -.03);op=np.clip((te-t)*60,0,1)*K;gr=np.clip((te-t+.04)*40,0,1)*K;S.na(gr,tex('rough_plasterbrick_05',2.,.25,.95));S.reljef(gr,.55,3);S.na(op,cig[i%3]);S.reljef(op,.7,3);S.tama(np.clip(G(1-op,7)*op,0,1),.5)
            for _ in range(5): # pukotine
                X=x0+w*r.random();Z=2.6+r.random()*4.4;P=[(X,Z)]
                for _ in range(16):X+=r.normal(0,.085);Z-=.05+r.random()*.16;P.append((X,Z))
                q=maska([(a,c) for a,c in P]+[(a+.016,c) for a,c in P[::-1]])*K;S.tama(q,.75);S.a+=(np.roll(q,(1,2),(0,1))*.06)[...,None]
        vj=maska(R(x0,3.38,w,.16),R(x0,7.16,w,.3));vj=vj*((n2>.3)|(yy>3.5)) if lose else vj;S.na(vj,(T_[1]*.9 if lose else zb*1.05));S.sjena(vj,.03,.14,4,.55);S.reljef(vj,.3)
        if lose:curenje(x0,3.38,w,.8,1.3);curenje(x0,7.16,w,.8,1.6)
        ST=['razbijen','daske','roleta','prljav','karton','zazidan'];a=w/ns
        for q in range(ns):okno(x0+a*(q+.5)-.55,4.35,1.1,2.05,ST[(i*2+q*(3 if i%2 else 1)+(i==3))%6])
        for v,o,sw,ime in pz:
            X=x0+o;g=maska(R(X,0 if v!='prozor' else 1.05,sw,2.85 if v!='prozor' else 1.75))
            if v=='prozor':
                okno(X,1.05,sw,1.75,['daske','razbijen','zazidan','daske','razbijen'][i%5])
                if lose:[(S.na(maska(R(X+sw*(k+.5)/7-.012,1.0,.028,1.85)),(52,46,42))) for k in range(7)]
            elif v=='veza':
                S.na(maska(R(X-.14,0,sw+.28,3.02)),T_[1]*.85 if lose else zb*1.04);S.na(g,(12,12,13))
                for e in(0,1):
                    vr=maska(R(X+sw/2*e+.02,0,sw/2-.03,2.85) if not(lose and e and i%2==0) else [(X+sw*.52,.0),(X+sw*.9,-.04),(X+sw*.97,2.7),(X+sw*.55,2.78)]);S.na(vr,tex('weathered_planks',1.3,.25,.95) if lose else np.array((44,84,68))/255*(.9+.2*fin[...,None]));S.reljef(vr,.5)
                    for zz,hh in((.25,.8),(1.25,1.35)):p_=maska(R(X+sw/2*e+.12,zz,sw/2-.25,hh));S.tama(p_,.22);S.reljef(p_,.45)
                if not lose:S.na(maska(R(X+sw/2-.14,1.1,.04,.3),R(X+sw/2+.1,1.1,.04,.3)),(206,172,92));S.na(maska(R(X+.1,2.62,sw-.2,.18)),(150,178,186))
                S.tama(g*np.clip(1-(2.85-yy)/.35,0,1),.6)
            else:
                izl=maska(R(X+.1,.5,sw-.2,1.92));okv=maska(R(X-.06,0,sw+.12,3.0));tab=maska(R(X,2.5,sw,.45))
                if lose:
                    S.na(okv,tex('wood_peeling_paint_weathered',1.5,.12,.62));S.na(izl,(13,14,16));S.na(izl*np.clip(n3*1.3-.25,0,1),(92,92,88),.6);vs=i%3
                    if vs==0:rl=maska([(X+.1,2.42),(X+sw-.1,2.42),(X+sw-.1,.06),(X+sw*.72,.06),(X+sw*.66,.34),(X+.1,.2)]);S.na(rl,tex('rusted_shutter',1.3,.28,1.25));S.reljef(rl,.6)
                    elif vs==1:
                        cx,cz=X+sw*.42,1.45;A=np.sort(r.random(15)*6.283);pu=[];[pu.extend([(cx+math.cos(q)*sw*.34*(.5+.5*r.random()),cz+math.sin(q)*.85*(.5+.5*r.random())),(cx+math.cos(q+.2)*sw*.13,cz+math.sin(q+.2)*.35)]) for q in A];k_=maska(pu)*izl;S.na(k_,(5,5,6));S.a+=(np.clip(np.roll(k_,(-2,1),(0,1))-k_,0,1)*.32)[...,None]
                        for q in A[::2]:S.na(maska([(cx,cz),(cx+math.cos(q)*sw*.5,cz+math.sin(q)*1.1),(cx+math.cos(q+.012)*sw*.5,cz+math.sin(q+.012)*1.1)])*izl,(176,182,184),.5)
                        pl=maska(R(X+sw*.72,.5,sw*.24,1.9));S.na(pl,tex('plywood',1.6,.35,.8));S.reljef(pl,.5)
                    else:
                        pl=[R(X+.1+k*(sw-.2)/3,.45,(sw-.2)/3-.02,1.98+.05*(k%2)) for k in range(3)];q=maska(*pl);S.na(q,tex('plywood',1.7,.3,.72));S.reljef(q,.55);S.tama(q*(n1>.55),.3)
                    S.na(tab*(n2>.12),(74,70,66));S.reljef(tab,.5);S.tama(izl*np.clip(1-(2.42-yy)/.4,0,1),.55);curenje(X,2.5,sw,.9,.9)
                else:
                    S.na(okv,np.array((58,48,40))/255*(.9+.2*fin[...,None]));S.sjena(okv,.03,.03,3,.3);S.na(izl,(62,58,50));gr=izl*np.clip(1-np.abs(yy-1.5)/1.2,0,1);S.na(gr,(246,212,150),.8)
                    for k in range(3): # police s robom
                        zz=.62+.6*k;S.na(maska(R(X+.16,zz,sw-.32,.035)),(120,88,58))
                        for j in range(int((sw-.5)/.24)):hh=.14+.24*r.random();c_=[(188,92,60),(226,200,150),(96,126,116),(234,232,222),(150,110,76)][r.integers(0,5)];S.na(maska(R(X+.24+j*.24,zz+.035,.16,hh)),c_,.92)
                    S.na(maska([(X+.1,1.1),(X+sw*.45,2.42),(X+sw*.62,2.42),(X+.1,.72)])*izl,(255,255,255),.14);S.na(maska(R(X+sw*.5-.03,.5,.06,1.92)),(58,48,40));S.na(tab,[(38,66,58),(120,46,38),(54,62,84)][i%3]);S.reljef(tab,.4)
                    te_=maska([(X-.05,2.5),(X+sw+.05,2.5),(X+sw+.12,2.02),(X-.12,2.02)]);pr_=((xx-X)/.3).astype(int)%2;S.na(te_,np.where(pr_[...,None],np.array((244,240,230))/255,np.array([(62,104,88),(176,78,60),(84,98,128)][i%3])/255)*np.ones((H,1,1)),1.);S.sjena(te_,0,.22,6,.5)
                znak.append([X+sw/2,2.725,sw,ime])
        # oluk
        ol=maska(R(x0+w-.16,0 if not lose else (1.5 if i%2 else .1),.11,7.4));S.sjena(ol,.06,.02,3,.5);S.na(ol,tex('rusty_corrugated_iron',1.,.2,.75) if lose else (150,142,130));S.reljef(ol,.5)
        if lose and i%2:q=maska(kosi(x0+w-.02,.95,.11,1.3,.35));S.sjena(q,.06,.05,3,.5);S.na(q,tex('rusty_corrugated_iron',1.,.2,.6));curenje(x0+w-.5,1.6,.7,1.3,1.2)
        if lose and i%2==0:
            kx=x0+a*1.0;kl=maska(R(kx-.42,3.78,.84,.5));S.sjena(kl,.05,.1,4,.6);S.na(kl,(146,144,136));S.tama(kl*n2,.5);yr=np.hypot(xx-kx+.14,(yy-4.03));S.na(((yr<.19)&(yr>.03)).astype(np.float32),(58,58,56));curenje(kx-.3,3.78,.6,1.2,1.4)
        x0+=w
    if lose:
        for z0,pr,f0 in((3.95,.35,0),(6.9,.22,2),(3.62,.16,4)): # žice
            zc=z0-pr*np.abs(np.sin(xx*math.pi/(W/M)*3+f0));S.na((np.abs(yy-zc)<.012).astype(np.float32),(14,14,15),.9)
        S.a*=np.clip(1-curi*.62,.22,1)[...,None]
    return S,znak,(n1,n2,n3,fin)
def sloj(f):a=np.asarray(Image.open(f).convert('RGBA').resize((W,H),Image.LANCZOS),np.float32)/255;return a[...,:3],a[...,3]
def spremi(a,ime,kv):
    pl=yy[:,0]<0;i=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8));i.save(f'{IZ}/{ime}.webp',quality=kv,method=6);print(ime,i.size,os.path.getsize(f'{IZ}/{ime}.webp')//1024,'KB')
if __name__=='__main__':
    L,znak,(n1,n2,n3,fin)=ulica(True);D_,_,_=ulica(False);json.dump({'W':W,'H':H,'M':M,'znak':znak,'kuce':[k[0] for k in KUCE]},open(TX+'/spec.json','w'));subprocess.run(['node',OV+'/fasade.mjs',FON,TX],check=True)
    c,m=sloj(TX+'/znakL.png');L.na(m*np.clip(.35+n2,0,1),c,.8);c,m=sloj(TX+'/graf.png');lu=L.a.mean(-1,keepdims=True);m=m*np.clip(.72+fin*.5,0,1);L.a=L.a*(1-m[...,None]*.93)+c*(.55+1.0*lu)*m[...,None]*.93
    a=L.a;a*=(.72+.5*n3)[...,None];a*=(1-.45*np.exp(-np.clip(yy,0,None)/.5))[...,None];l=a@np.array([.3,.59,.11],np.float32);a=l[...,None]+(a-l[...,None])*.5;a*=np.array([.97,1.,1.03],np.float32);pl=(yy<0)[...,None];a=np.where(pl,tex('dirty_concrete',2.,.2,.42),a);spremi(a*1.06,'grad',80)
    c,m=sloj(TX+'/znakR.png');D_.na(m,c);a=D_.a*(.97+.06*n3)[...,None];a=np.where(pl,tex('dirty_concrete',2.,.2,1.05),a);spremi(a,'gradcist',82)
