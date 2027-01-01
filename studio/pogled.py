# Brzi pogled: pogled.py SOBA izlaz.png x,y,z,tx,ty,tz ... (bez natpisa)
import sys;from ispeci import *
k,out=sys.argv[1:3];sagradi(k);[setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('staklo')];[setattr(o,'hide_render',not str(o.get('cvor')).endswith(os.environ.get('FOTO','-'))) for o in bpy.data.objects if o.get('foto')];[upali_blic(o) for o in list(bpy.data.objects) if o.get('foto') and not o.hide_render];S=postavke(20,3,True);c=bpy.data.cameras.new('c');c.angle=D(74);o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;S.render.resolution_x=760;S.render.resolution_y=430;S.view_settings.view_transform='AgX';S.view_settings.exposure=float(os.environ.get('EKS','0'));S.render.image_settings.file_format='PNG'
for i,a in enumerate(sys.argv[3:]):
    a=list(map(float,a.split(',')));o.location=a[:3];o.rotation_euler=(Vector(a[3:])-Vector(a[:3])).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'{out}_{i}.png';bpy.ops.render.render(write_still=True)
