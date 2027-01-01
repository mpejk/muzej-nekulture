# Kontaktna ploča sličica modela s Poly Havena: palac.py izlaz.jpg ime ime ...
import sys,io,urllib.request,concurrent.futures as cf
from PIL import Image,ImageDraw
V='/tmp/claude-0/s/507041727450/scratchpad/v2'
def g(n):
    u=f'https://cdn.polyhaven.com/asset_img/thumbs/{n}.png?width=240&height=240'
    try:return n,Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'muzej-build'}),timeout=20).read())).convert('RGBA')
    except Exception as e:return n,None
N=sys.argv[2:];C=9;R=-(-len(N)//C);o=Image.new('RGB',(C*180,R*200),(225,225,225));d=ImageDraw.Draw(o)
with cf.ThreadPoolExecutor(6) as ex:
    for i,(n,im) in enumerate(ex.map(g,N)):
        x,y=i%C*180,i//C*200
        if im:im.thumbnail((176,176));o.paste(im,(x+2,y+2),im)
        d.text((x+4,y+184),n[:28],fill=(0,0,0))
o.save(sys.argv[1],quality=85)
