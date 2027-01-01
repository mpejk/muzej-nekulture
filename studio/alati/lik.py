# Ljudi: gradi lik iz opisa, vraća objekte u Blenderu
import sys;sys.path.insert(0,'/tmp/claude-0/s/507041727450/scratchpad/v2/alati')
from mpfb_start import *
import math,glob,random
from mathutils import Euler,Quaternion,Vector
import logging
T=V+'/mh/src/mpfb2-master/src/mpfb/data/targets'
def A(kat,ime,ext='mhclo'):
    g=sorted(glob.glob(f'{ud}/{kat}/{ime}/*.{ext}'));assert g,(kat,ime,ext);return g[0]
def lik(spol=1,dob=.5,mis=.5,tez=.5,vis=.5,prop=.5,rasa=(0,1,0),koza='middleage_caucasian_male',kosa='short02',obrve='eyebrow001',odj=(),izraz={},crte={},poza={},skin='ENHANCED_SSS',zglob='game_engine',ruke=None,oci=True):
    md=TargetService.get_default_macro_info_dict();md.update(gender=spol,age=dob,muscle=mis,weight=tez,height=vis,proportions=prop)
    md['race']={'asian':rasa[0],'caucasian':rasa[1],'african':rasa[2]}
    b=HumanService.create_human(mask_helpers=True,feet_on_ground=True,scale=.1,macro_detail_dict=md)
    for k,w in {**crte,**izraz}.items():
        g=glob.glob(f'{T}/**/{k}.target*',recursive=True);assert g,k
        TargetService.load_target(b,g[0],weight=w,name=k.replace('/','_'))
    rig=HumanService.add_builtin_rig(b,zglob)
    if koza:HumanService.set_character_skin(A('skins',koza,'mhmat'),b,skin_type=skin)
    dod=[]
    def d(kat,ime,t):dod.append(HumanService.add_mhclo_asset(A(kat,ime),b,asset_type=t,subdiv_levels=0,material_type='MAKESKIN'))
    if oci:d('eyes','high-poly','Eyes')
    if obrve:d('eyebrows',obrve,'Eyebrows')
    if oci:d('eyelashes','eyelashes02','Eyelashes')
    if kosa:d('hair',kosa,'Hair')
    for o in odj:d('clothes',o,'Clothes')
    for k,e in poza.items():
        p=rig.pose.bones[k];p.rotation_mode='XYZ';p.rotation_euler=[math.radians(v) for v in e]
    return b,rig,dod
