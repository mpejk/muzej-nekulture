# Iz ispečenih soba skuplja popis materijala, sprema teksture kao webp i mat.json; kopira sobe i mape svjetla
import sys,os,json,gzip,struct,glob,shutil,re;import numpy as np;from PIL import Image
V=os.environ.get('RAD','/tmp/claude-0/s/507041727450/scratchpad/v2');ST=os.path.dirname(os.path.abspath(__file__))+'/../stranica'
src=open(os.path.dirname(os.path.abspath(__file__))+'/alat.py').read();M=eval('{'+re.search(r'^M=\{(.*?)^\}',src,re.S|re.M)[1]+'}')
for f in('sobe1','sobe2','sobe3','sobe4'):
    for k,v in re.findall(r"M\['([^']+)'\]=(dict\([^\n;]*?\))(?=;|\n|$)",open(os.path.dirname(os.path.abspath(__file__))+f'/{f}.py').read()):M[k]=eval(v)
for f in glob.glob(os.path.dirname(os.path.abspath(__file__))+'/*.py'):
    for v in re.findall(r'^M\.update\((\{.*\})\)$',open(f).read(),re.M):M.update(eval(v))
os.makedirs(ST+'/t',exist_ok=True);os.makedirs(ST+'/d',exist_ok=True);N=set()
for f in sorted(glob.glob(V+'/izv/*.bin.gz')):
    b=gzip.open(f).read();n=struct.unpack('<I',b[:4])[0];N|={d['m'] for d in json.loads(b[4:4+n])['dijelovi']};k=os.path.basename(f)[:-7];o=ST+f'/d/{k}.bin.gz'
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f):shutil.copyfile(f,o);Image.open(f'{V}/izv/{k}_lm.png').convert('RGB').save(f'{ST}/d/{k}_lm.webp',quality=92,method=5)
def spremi(im,o,vel,q):
    p=f'{ST}/t/{o}.webp'
    if os.path.exists(p):return
    im=im.convert('RGBA' if im.mode=='RGBA' and im.getextrema()[3][0]<250 else 'RGB');im.resize((vel,vel),Image.LANCZOS).save(p,quality=q,method=5)
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);MJ={'m':{},'p':{}}
def nadji(d,*k):
    for f in sorted(glob.glob(d+'/**/*.jpg',recursive=True)+glob.glob(d+'/**/*.png',recursive=True)):
        if any(x in os.path.basename(f) for x in k):return f
JAKO={'parket':.5,'parket2':.5,'teraco':.35,'kocka':1.3,'fasada':.9,'plocnik':.7,'mramor':.3,'pijesak':1.1,'platno':.8,'bars':.8,'linoleum':.4,'sah':.5,'kamen':1.4}
for nm in sorted(N):
    if nm[:2]=='m:':
        k=nm[2:];d=M.get(k)
        if not d:print('nema materijala',k);continue
        r={q:d[q] for q in('b','h','m') if q in d};t=d.get('t')
        if t:
            b=Image.open(nadji(f'{V}/ph/t/{t}','Diffuse','diff')).convert('RGB');a=lin(np.asarray(b.resize((128,128),Image.BOX),np.float32)/255).reshape(-1,3).mean(0);r.update(t=t,sr=[round(float(x),4) for x in a],n=JAKO.get(k,.6));spremi(b,t+'_b',1024,80);spremi(Image.open(nadji(f'{V}/ph/t/{t}','nor_gl')),t+'_n',1024 if t in('cobblestone_floor_08','herringbone_parquet','coast_sand_01') else 512,82)
        MJ['m'][k]=r
    elif nm[:2]=='p:':
        _,mo,ma=nm.split(':');D=f'{V}/ph/m/{mo}';g=json.load(open(glob.glob(D+'/*.gltf')[0]));m=next((x for x in g['materials'] if x['name'].split('.0')[0]==ma),g['materials'][0]);r={};P=m.get('pbrMetallicRoughness',{})
        def sl(t):return Image.open(D+'/'+g['images'][g['textures'][t['index']]['source']]['uri'])
        o=re.sub(r'\W','_',ma if ma.startswith(mo) else mo+'_'+ma);vel=1024 if mo in('covered_car','sofa_03','strawberry_chocolate_cake') else 512
        if 'baseColorTexture' in P:im=sl(P['baseColorTexture']);spremi(im,o+'_b',vel,80);r['tb']=o+'_b'
        elif 'baseColorFactor' in P:r['b']='#%02x%02x%02x'%tuple(int(255*(x**(1/2.2))) for x in P['baseColorFactor'][:3])
        if 'normalTexture' in m:spremi(sl(m['normalTexture']),o+'_n',512,82);r['tn']=o+'_n'
        if 'metallicRoughnessTexture' in P:im=sl(P['metallicRoughnessTexture']);spremi(im,o+'_r',256,80);r['tr']=o+'_r';r['met']=int(np.asarray(im.convert('RGB').resize((32,32)))[...,2].max()>60)
        if m.get('alphaMode') in('MASK','BLEND') and 'glass' not in ma:r['list']=1
        MJ['p'][f'{mo}:{ma}']=r
json.dump(MJ,open(ST+'/d/mat.json','w'),separators=(',',':'),ensure_ascii=False)
u=lambda p:round(sum(os.path.getsize(f) for f in glob.glob(ST+p))/1e6,2);print(len(MJ['m']),'materijala,',len(MJ['p']),'modela; sobe',u('/d/*'),'MB, teksture',u('/t/*'),'MB, natpisi',u('/s/**/*.webp') or u('/s/*')+u('/s/*/*'),'MB')
