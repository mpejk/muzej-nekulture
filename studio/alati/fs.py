# Freesound: pretraga samo CC0 zvukova; ispis id, trajanje, ocjena, naslov
import re,sys,urllib.request,urllib.parse,html,concurrent.futures as cf
def q(t):
    u='https://freesound.org/search/?'+urllib.parse.urlencode({'q':t,'f':'license:"Creative Commons 0"'})
    try:s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 muzej-build'}),timeout=25).read().decode()
    except Exception as e:return t,[('ERR',str(e))]
    out=[]
    for b in s.split('class="bw-player"')[1:]:
        g=lambda k:(re.search(k+r'="([^"]*)"',b) or [0,''])[1]
        out.append((g('data-sound-id'),g('data-duration')[:5],html.unescape(g('data-title'))[:44],g('data-mp3').split('/previews/')[-1].split('-')[0]))
    return t,out[:int(N)]
N=sys.argv[1]
with cf.ThreadPoolExecutor(4) as ex:
    for t,o in ex.map(q,sys.argv[2:]):print('##',t);print('  '+' | '.join(' '.join(x) for x in o))
