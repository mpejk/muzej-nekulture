import bpy,sys,os,json
V='/tmp/claude-0/s/507041727450/scratchpad/v2';R={}
for n in sorted(os.listdir(V+'/ph/m')):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try:bpy.ops.import_scene.gltf(filepath=f'{V}/ph/m/{n}/{n}.gltf')
    except Exception as e:print(n,'GREŠKA',str(e)[:80]);continue
    bpy.context.view_layer.update();L=[]
    for o in bpy.context.scene.objects:
        if o.type!='MESH':continue
        P=[o.matrix_world@v.co for v in o.data.vertices];a=[min(p[i] for p in P) for i in range(3)];b=[max(p[i] for p in P) for i in range(3)]
        L.append([o.name,[round(x,2) for x in a],[round(x,2) for x in b],sum(len(p.vertices)-2 for p in o.data.polygons)])
    R[n]=L;print(n,'|'.join(f"{q[0].replace(n,'~')}:{q[1]}..{q[2]}:{q[3]}" for q in L[:7]).replace(' ',''),f'(+{len(L)-7})' if len(L)>7 else '')
json.dump(R,open(V+'/popis.json','w'))
