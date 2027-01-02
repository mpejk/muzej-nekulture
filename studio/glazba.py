"""Glazba zadnje sobe „Bit će bolje“ (ElevenLabs Music): klavir i gudači, dvije i pol minute, bez pjevanja.
Prvih 10,5 s je tiho jer se u njih ubrajaju i žarulje kad se povuče lančić; zatim glazba procvjeta.
python glazba.py <zrno> …: snima u $RAD/glazba/<zrno>.mp3; odabrana inačica ide u zvuci.py l"""
import json,os,sys,time,urllib.request,urllib.error
D=os.environ.get('RAD','/tmp/claude-0/s/507041727450/scratchpad/v2')+'/glazba';API='https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192'
DA=['instrumental','warm hopeful film score','real acoustic recording','intimate felt piano','lush live string orchestra','D major','80 bpm','beautiful memorable melody','uplifting','wide stereo','high fidelity']
NE=['vocals','choir','church organ','church bells','gospel','hymn','synthesizer','electronic','drum kit','dark','sad','tense','lo-fi','corporate ukulele','epic trailer drums']
DIO=[('Intro',10500,['solo felt piano, a few soft single notes, slowly rising, gentle anticipation'],['strings at full volume']),
 ('Theme',38000,['the strings bloom warmly on the first beat, piano plays the main melody, pizzicato cello, tender and bright'],['sparse']),
 ('Growth',40000,['violins take over the melody, flute and clarinet answer, gently moving piano arpeggios, growing joy'],['slow down']),
 ('Peak',36000,['full orchestra with soaring violins and French horn, generous, joyful, heart-warming climax'],['aggressive']),
 ('Outro',25000,['the strings thin out, solo felt piano repeats the melody softly, final warm chord rings out and fades to silence'],['abrupt ending'])]
def snimi(z):
    p=f'{D}/{z}.mp3'
    if os.path.exists(p):return p
    t={'model_id':'music_v1','composition_plan':{'positive_global_styles':DA,'negative_global_styles':NE,'sections':[{'section_name':n,'positive_local_styles':a,'negative_local_styles':[*b,'vocals'],'duration_ms':d,'lines':[]} for n,d,a,b in DIO]}}
    for k in range(5):
        try:
            x=urllib.request.urlopen(urllib.request.Request(API,json.dumps(t).encode(),{'Content-Type':'application/json'}),timeout=420).read();os.makedirs(D,exist_ok=True);open(p,'wb').write(x);return p
        except urllib.error.HTTPError as e:
            o=e.read().decode(errors='replace')[:600]
            if e.code in(409,429,500,502,503) and k<4:time.sleep(4*1.8**k);continue
            raise SystemExit(f'ElevenLabs {e.code}: {o}')
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor as E
    with E(3) as e:[print(q,os.path.getsize(q)) for q in e.map(snimi,sys.argv[1:] or ['1'])]
