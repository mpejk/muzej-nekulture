"""Cajke s mobitela u tramvaju: kratki refreni (ElevenLabs Music), izvorni tekstovi, svaki u drugom raspoloženju.
python cajke.py [redni brojevi]: snima u $RAD/cajke/<n>-<zrno>.mp3; zvuci.py e ih reže, provlači kroz mali zvučnik i sprema kao short0..7"""
import json,os,sys,time,urllib.request,urllib.error
D=os.environ.get('RAD','/tmp/claude-0/s/507041727450/scratchpad/v2')+'/cajke';API='https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128'
Z='Balkan turbo-folk, kafana party hit, loud wailing accordion riffs, cheap synth strings, pumping electronic drum beat, emotional ornamented melismatic vocals, sung in Croatian, over the top, catchy chorus'
PJESME=[
 ('male singer, dramatic, 105 bpm, minor key',['Tko ti sad ajvar otvara,','kad mene nema kraj tebe?','Tegla je tvrda, noć je duga,','a ja otvaram drugoj!']),
 ('female singer, clear diction, dance beat, 112 bpm',['Uzmi mi kuću, uzmi mi auto,','al vrati mi punjač!','Baterija prazna, srce na nuli,','vrati mi, vrati mi punjač!']),
 ('male singer, bragging, clear diction, oriental synth riff, 104 bpm',['Bijesan auto na leasing,','srce na rate!','Trideset godina plaćam,','mala, samo za te!']),
 ('deep male singer, crying ballad turning into party, 96 bpm',['Deset u lepinji, a ja sam sam,','luka mi dajte da zaplačem!','Deset u lepinji, još jednu pivu,','nek cijela birtija plače!']),
 ('female singer, angry but clear diction, turbo folk, 112 bpm',['Parkirao si srce u zoni jedan,','a mene u zoni dva!','Nisi platio, nisi platio,','sad te diže pauk!']),
 ('male singer with crowd shouting along, trumpets, 128 bpm',['Konobaru, toči, ona plaća sve!','Ostavila karticu, ostavila me!','Konobaru, toči, nek se prolije,','njezin pin znam napamet!']),
 ('female singer, heartbroken, autotune, 110 bpm',['Vidio si poruku u dva i pet,','dvije plave kvačice, srušio se svijet!','Online si, online si,','a meni ne pišeš!']),
 ('male singer, clear diction, accordion polka, 116 bpm',['Skini tenisice, oprala sam pod!','Skini tenisice, pa onda u kolo!','U čarapama plešem,','u čarapama ljubim!']),
]
def snimi(i,zrno,s=15):
    st,R=PJESME[i];p=f'{D}/{i}-{zrno}.mp3'
    if os.path.exists(p):return p
    a,b=s*1000//5,s*1000-s*1000//5
    t={'model_id':'music_v1','composition_plan':{'positive_global_styles':[*Z.split(', '),*st.split(', ')],'negative_global_styles':['english lyrics','spoken word','rock guitar','lo-fi','calm'],'sections':[{'section_name':'Riff','positive_local_styles':['short accordion riff, full beat'],'negative_local_styles':['vocals'],'duration_ms':max(3000,a),'lines':[]},{'section_name':'Chorus','positive_local_styles':['powerful chorus vocals immediately'],'negative_local_styles':['instrumental'],'duration_ms':b,'lines':R}]}}
    for k in range(5):
        try:
            x=urllib.request.urlopen(urllib.request.Request(API,json.dumps(t).encode(),{'Content-Type':'application/json'}),timeout=240).read();os.makedirs(D,exist_ok=True);open(p,'wb').write(x);return p
        except urllib.error.HTTPError as e:
            o=e.read().decode(errors='replace')[:600]
            if e.code in(409,429,500,502,503) and k<4:time.sleep(4*1.8**k);continue
            raise SystemExit(f'ElevenLabs {e.code}: {o}')
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor as E
    L=[tuple(map(int,(a+':1').split(':')[:2])) for a in sys.argv[1:]] or [(i,1) for i in range(len(PJESME))]
    with E(3) as e:[print(q,os.path.getsize(q)) for q in e.map(lambda a:snimi(*a),L)]
