# Pas u čučnju: zaobljeni stošci stopljeni u jednu plohu -> studio/pas.npz (treba scikit-image). x naprijed, y lijevo, z gore, u metrima
import sys,os,numpy as np
from skimage import measure
O=os.path.dirname(os.path.abspath(__file__));H=.0055
X,Y,Z=np.meshgrid(np.arange(-.52,.62,H),np.arange(-.26,.3,H),np.arange(-.02,.78,H),indexing='ij');P=np.stack([X,Y,Z],-1).astype(np.float32);v=lambda *a:np.array(a,np.float32)
def stozac(a,b,r,q):
    a,b=v(*a),v(*b);d=b-a;t=np.clip(((P-a)@d)/(d@d+1e-9),0,1);return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(r+(q-r)*t)
def elip(c,r,R=np.eye(3)):
    q=(P-v(*c))@np.array(R,np.float32)/v(*r);n=np.linalg.norm(q,axis=-1);return (n-1)*min(r)*np.clip(n,.6,1.6)**0
def spoj(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def lanac(T,k):
    d=None
    for (a,r),(b,q) in zip(T,T[1:]):c=stozac(a,b,r,q);d=c if d is None else spoj(d,c,k)
    return d
# trup: pogrbljena leđa, spušten stražnji kraj
D=lanac([((.2,0,.415),.088),((.1,0,.415),.108),((-.02,0,.43),.094),((-.13,0,.395),.083),((-.215,0,.315),.08)],.05)
D=spoj(D,lanac([((.19,0,.40),.085),((.235,0,.5),.06),((.275,0,.575),.054)],.03),.045)
for s in(-1,1):
    D=spoj(D,lanac([((.165,s*.06,.37),.058),((.135,s*.082,.255),.036),((.165,s*.08,.13),.0235),((.18,s*.078,.045),.022)],.012),.03)   # prednje
    D=spoj(D,stozac((.185,s*.078,.024),(.222,s*.08,.021),.025,.02),.014)
    D=spoj(D,lanac([((-.2,s*.055,.30),.073),((-.075,s*.125,.235),.05),((-.215,s*.125,.115),.0255),((-.15,s*.12,.035),.021)],.014),.032)   # stražnje, koljeno naprijed
    D=spoj(D,stozac((-.145,s*.12,.024),(-.1,s*.122,.021),.025,.02),.012)
D=spoj(D,lanac([((-.265,0,.35),.03),((-.33,0,.415),.024),((-.375,0,.50),.02),((-.375,0,.585),.015),((-.345,0,.64),.008)],.012),.03)   # rep u zraku
# glava se okrenula prema posjetitelju
a=np.radians(46);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);c=v(.285,0,.6);g=lambda x,y,z:tuple(c+R@v(x,y,z))
G=elip(g(.012,0,.018),(.078,.062,.06),R);G=spoj(G,stozac(g(.05,0,-.002),g(.142,0,-.018),.043,.027),.022);G=spoj(G,stozac(g(.05,0,-.035),g(.125,0,-.044),.026,.016),.012)
for s in(-1,1):
    G=spoj(G,elip(g(.05,s*.027,.038),(.022,.018,.014),R),.012)
    t=np.radians(14*s);Q=R@np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]]);G=spoj(G,elip(g(-.012,s*.073,-.012),(.034,.0135,.068),Q),.009)
    G=np.maximum(G,-(np.linalg.norm(P-v(*g(.077,s*.0305,.03)),axis=-1)-.0105))
D=spoj(D,G,.03);D=np.maximum(D,-(Z-.002))
vs,fs,_,_=measure.marching_cubes(D,0,spacing=(H,)*3);vs+=v(-.52,-.26,-.02);nos=g(.166,0,-.008);oci=[g(.074,s*.0305,.03) for s in(-1,1)]
np.savez_compressed(O+'/pas.npz',v=vs.astype(np.float32),f=fs.astype(np.int32),nos=nos,oci=oci,vrat=(.243,0,.515),vratn=(.04,0,.075),kut=np.degrees(a));print(len(vs),len(fs))
# zaglađivanje i prorjeđivanje za muzej
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True);q=dict(np.load(O+'/pas.npz'));me=bpy.data.meshes.new('p');me.from_pydata(q['v'].tolist(),[],q['f'].tolist());me.update();o=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(o)
m=o.modifiers.new('s','SMOOTH');m.iterations=4;m=o.modifiers.new('d','DECIMATE');m.ratio=.14;e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();e.calc_loop_triangles()
q['v']=np.array([w.co[:] for w in e.vertices],np.float32);q['f']=np.array([t.vertices[:] for t in e.loop_triangles],np.int32);np.savez_compressed(O+'/pas.npz',**q);print(len(q['v']),len(q['f']))
