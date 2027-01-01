import sys,os,json;R=sys.argv[1:];sys.argv=['ispeci.py'];sys.path.insert(0,'/home/user/muzej-nekulture/studio')
src=open('/home/user/muzej-nekulture/studio/ispeci.py').read();i=src.find("if __name__");exec(src[:i])
import alat
for k in R:
    alat.TRAZENE.clear();sagradi(k);F=[d for h,d in alat.TRAZENE if not os.path.exists(f'{alat.FIG}/{h}.npz')]
    print('SOBA',k,'figura',len(alat.TRAZENE),'fali',len(F),json.dumps(F,default=str)[:1500])
    if F and os.environ.get('POPIS'):json.dump([(h,d) for h,d in alat.TRAZENE if not os.path.exists(f'{alat.FIG}/{h}.npz')],open(alat.os.path.dirname(alat.FIG)+'/figpopis.json','w'),default=str)
