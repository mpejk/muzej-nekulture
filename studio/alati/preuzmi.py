# Poly Haven: modeli (gltf 1k) i teksture. preuzmi.py modeli|teksture razl ime...
import sys,json,os,urllib.request,concurrent.futures as cf
V='/tmp/claude-0/s/507041727450/scratchpad/v2/ph';H={'User-Agent':'muzej-build'}
def get(u):return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60).read()
def dl(u,p):
    if os.path.exists(p):return
    os.makedirs(os.path.dirname(p),exist_ok=True);b=get(u);open(p,'wb').write(b)
vrsta,r,*N=sys.argv[1:]
def g(n):
    try:
        f=json.loads(get(f'https://api.polyhaven.com/files/{n}'));t=0
        if vrsta=='modeli':
            e=f['gltf'].get(r) or f['gltf']['1k'];e=e['gltf'];dl(e['url'],f'{V}/m/{n}/{n}.gltf')
            for k,i in e['include'].items():dl(i['url'],f'{V}/m/{n}/{k}');t+=i['size']
        else:
            for k in ('Diffuse','nor_gl','arm','Rough','AO'):
                if k in f and not(k in('Rough','AO') and 'arm' in f):e=f[k][r]['jpg'];dl(e['url'],f'{V}/t/{n}/{k}.jpg');t+=e['size']
        return n,round(t/1e6,1)
    except Exception as e:return n,'GREŠKA '+repr(e)[:80]
with cf.ThreadPoolExecutor(5) as ex:print(list(ex.map(g,N)))
