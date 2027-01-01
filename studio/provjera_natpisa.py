# Vidi li se svaki natpis cijel: zrake od mjesta gledanja do 5x5 točaka na pločici
import sys,json;from ispeci import *
mt=lambda o:o.data.materials[0].name if o.type=='MESH' and o.data.materials else ''
P={i['id']:i for i in json.load(open(os.environ['RAD']+'/postav.json'))['IZLOSCI']}
for k in sys.argv[1:]:
    sagradi(k);bpy.context.view_layer.update()
    # staklo i nevidljivi pomoćni predmeti ne smetaju
    for o in bpy.data.objects:
        if o.get('staklo') or o.get('foto'):o.hide_viewport=True
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();sc=bpy.context.scene
    for o in [o for o in bpy.data.objects if mt(o).split(':',1)[-1].startswith('n/')]:
        v=[o.matrix_world@x.co for x in o.data.vertices];id=mt(o).split('/')[-1]
        c=sum(v,Vector())/len(v);n=(o.matrix_world.to_3x3()@o.data.polygons[0].normal).normalized()
        a=v[0];u=max(((x-a) for x in v if abs((x-a).z)<1e-3),key=lambda d:d.length);w=max((x for x in((y-a)-u*((y-a).dot(u)/u.length_squared) for y in v)),key=lambda d:d.length)
        uz=[('sprijeda',Vector((c.x+n.x*.9,c.y+n.y*.9,1.6)))]
        for ime,oko in uz:
            lose=[];tko={}
            for i in range(5):
                for j in range(5):
                    t=a+u*(.02+.24*i)+w*(.02+.24*j)+n*.004;d=t-oko;h,loc,_,_,ob,_=sc.ray_cast(dg,oko,d.normalized(),distance=d.length-.006)
                    if h and ob!=o:lose.append((i,j));tko[mt(ob)]=tko.get(mt(ob),0)+1
            if lose:print('LOSE',k,id,ime,len(lose),'/25',tko,[round(q,2) for q in c])
    print('ok',k,len([o for o in bpy.data.objects if mt(o).split(':',1)[-1].startswith('n/')]),flush=True)
