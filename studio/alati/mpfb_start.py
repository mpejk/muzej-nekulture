import bpy,sys,os,shutil,addon_utils
V='/tmp/claude-0/s/507041727450/scratchpad/v2'
ext=bpy.utils.user_resource('EXTENSIONS',path='user_default',create=True)
if not os.path.exists(ext+'/mpfb'):shutil.copytree(V+'/mh/src/mpfb2-master/src/mpfb',ext+'/mpfb')
MOD='bl_ext.user_default.mpfb'
if MOD not in bpy.context.preferences.addons:
    try:bpy.ops.preferences.addon_enable(module=MOD)
    except Exception as e:print('enable',e)
import importlib
def svc(n,c):return getattr(importlib.import_module(MOD+'.services.'+n),c)
HumanService=svc('humanservice','HumanService');LocationService=svc('locationservice','LocationService');TargetService=svc('targetservice','TargetService')
ud=LocationService.get_user_data()
if not os.path.exists(ud+'/clothes'):
    os.makedirs(ud,exist_ok=True)
    for d in os.listdir(V+'/mh/a'):
        s=V+'/mh/a/'+d
        if os.path.isdir(s):shutil.copytree(s,ud+'/'+d,dirs_exist_ok=True)
