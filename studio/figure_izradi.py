# Izrađuje tražene figure: figure_izradi.py dio ukupno < popis.json  -> fig/<ključ>.npz
import sys,json,os
S=os.environ.get('RAD','/tmp/claude-0/s/507041727450/scratchpad/v2');sys.path.insert(0,S+'/alati')
L=json.load(open(S+'/figpopis.json'))[int(sys.argv[1])::int(sys.argv[2])]
L=[q for q in L if not os.path.exists(f'{S}/fig/{q[0]}.npz')]
if L:
    from figure import *
    os.makedirs(S+'/fig',exist_ok=True)
    for h,d in L:
        d=dict(d);d.setdefault('tri',7500)
        if 'rasa' in d:d['rasa']=tuple(d['rasa'])
        o=figura(h,**d);me=o.data;me.calc_loop_triangles();n=np.zeros((len(me.vertices),3));cn=np.array([c.vector for c in me.corner_normals]);lv=np.array([l.vertex_index for l in me.loops]);np.add.at(n,lv,cn);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
        np.savez_compressed(f'{S}/fig/{h}.npz',v=np.array([v.co for v in me.vertices],np.float32),f=np.array([t.vertices[:] for t in me.loop_triangles],np.int32),n=n.astype(np.float32),k=json.dumps(o['kosti'].to_dict() if hasattr(o['kosti'],'to_dict') else dict(o['kosti'])))
        bpy.data.objects.remove(o,do_unlink=True)
