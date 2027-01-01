import bpy,numpy as np,time,os
def ocisti(A):
    """Čisti šum HDR slike (H,W,3): ploha sa slikom kao svjetlom, Cycles 1 uzorak + OIDN"""
    h,w=A.shape[:2];st=bpy.context.window.scene if bpy.context.window else bpy.context.scene;S=bpy.data.scenes.new('oidn');im=bpy.data.images.new('oi',w,h,float_buffer=True,alpha=False);im.colorspace_settings.name='Non-Color'
    P=np.ones((h,w,4),np.float32);P[...,:3]=A;im.pixels.foreach_set(P.ravel());im.update()
    me=bpy.data.meshes.new('oi');me.from_pydata([(0,0,0),(w/h,0,0),(w/h,1,0),(0,1,0)],[],[(0,1,2,3)]);u=me.uv_layers.new(name='u');[setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];m=bpy.data.materials.new('oi');m.use_nodes=True;N=m.node_tree;N.nodes.clear();t=N.nodes.new('ShaderNodeTexImage');t.image=im;t.interpolation='Closest';e=N.nodes.new('ShaderNodeEmission');o=N.nodes.new('ShaderNodeOutputMaterial');N.links.new(t.outputs[0],e.inputs[0]);N.links.new(e.outputs[0],o.inputs[0]);me.materials.append(m);ob=bpy.data.objects.new('oi',me);S.collection.objects.link(ob)
    c=bpy.data.cameras.new('oc');c.type='ORTHO';c.ortho_scale=max(1,w/h);co=bpy.data.objects.new('oc',c);co.location=(w/h/2,.5,1);S.collection.objects.link(co);S.camera=co
    S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=1;S.cycles.use_adaptive_sampling=False;S.cycles.pixel_filter_type='BOX';S.cycles.filter_width=.01;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.denoising_input_passes='RGB';S.cycles.denoising_prefilter='NONE';S.cycles.max_bounces=0;S.cycles.sample_clamp_direct=0
    S.render.resolution_x=w;S.render.resolution_y=h;S.render.resolution_percentage=100;S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='32';f='/tmp/oi_%d.exr'%os.getpid();S.render.filepath=f;bpy.ops.render.render(write_still=True,scene=S.name)
    E=bpy.data.images.load(f);R=np.empty(w*h*4,np.float32);E.pixels.foreach_get(R);bpy.data.scenes.remove(S);os.remove(f);return R.reshape(h,w,4)[...,:3]
if __name__=='__main__':
    g=np.random.default_rng(0);y,x=np.mgrid[0:1536,0:1536]/1536;B=np.stack([x*2,y,0*x+.3],-1);B[400:700,400:900]=.05;A=(B*g.gamma(2,.5,B.shape)).astype(np.float32);t=time.time();R=ocisti(A);print('prije',np.abs(A-B).mean(),'poslije',np.abs(R-B).mean(),time.time()-t,R[500,600],R[100,1400],B[100,1400])
    print('rub',R[550,396:404,0],B[550,396:404,0])
