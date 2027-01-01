# Hrvatski govor: Supertonic 3 (OpenRAIL). hr(tekst, glas, brzina) -> 44,1 kHz mono
import numpy as np,soundfile as sf
from supertonic import TTS
V='/tmp/claude-0/s/507041727450/scratchpad/v2';SR=44100;_t=None
def hr(tekst,glas='F1',brzina=1.,koraka=12):
    global _t
    if _t is None:_t=TTS(auto_download=True)
    w,_=_t.synthesize(tekst,voice_style=_t.get_voice_style(voice_name=glas),total_steps=koraka,speed=brzina,lang='hr');return np.asarray(w).reshape(-1)
