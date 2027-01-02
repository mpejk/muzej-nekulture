# Gipsane figure: lik + poza (smjerovi kostiju) -> jedan zaglađen odljev. Lice gleda prema -Y.
import sys;sys.path.insert(0,'/tmp/claude-0/s/507041727450/scratchpad/v2/alati')
from lik import *
import bmesh,numpy as np
RED=['pelvis','spine_01','spine_02','spine_03','neck_01','head','clavicle_l','upperarm_l','lowerarm_l','hand_l','clavicle_r','upperarm_r','lowerarm_r','hand_r','thigh_l','calf_l','foot_l','thigh_r','calf_r','foot_r']
def usmjeri(rig,smj,uvij={}):
    """smj: kost -> (x,y,z) smjer; lijeva strana lika je +X; uvij: kost -> zakret oko vlastite osi u stupnjevima"""
    bpy.context.view_layer.update()
    for k in RED:
        if k not in smj and k not in uvij:continue
        p=rig.pose.bones[k];M=p.matrix.copy();d=(p.tail-p.head).normalized()
        R=Quaternion()
        if k in smj:R=d.rotation_difference(Vector(smj[k]).normalized())
        if k in uvij:R=Quaternion(Vector(smj.get(k,d)).normalized(),math.radians(uvij[k]))@R
        N=R.to_matrix().to_4x4()@M.to_3x3().to_4x4();N.translation=p.head;p.matrix=N;bpy.context.view_layer.update()
def prsti(rig,kolko=35,strane='lr'):
    for s in strane:
        for f in('index','middle','ring','pinky'):
            for i in('01','02','03'):
                p=rig.pose.bones.get(f'{f}_{i}_{s}')
                if p:p.rotation_mode='XYZ';p.rotation_euler=(math.radians(kolko),0,0) if False else (0,0,0);OS=PRSTOS;e=[0,0,0];e[OS[0]]=math.radians(kolko*OS[1]*(1 if s=='l' else OS[2]));p.rotation_euler=e
PRSTOS=(0,1,1)
DOLJE=(0,0,-1)
def zrcali(d):
    r={}
    for k,v in d.items():
        n=k[:-1]+('r' if k[-1]=='l' else 'l') if k[-2:] in('_l','_r') else k;r[n]=(-v[0],*v[1:])
    return r
STOJI={'upperarm_l':(.16,.05,-1),'lowerarm_l':(.1,-.18,-1),'upperarm_r':(-.16,.05,-1),'lowerarm_r':(-.1,-.18,-1),'hand_l':(.03,-.15,-1),'hand_r':(-.03,-.15,-1),'thigh_l':(.07,-.02,-1),'thigh_r':(-.07,-.02,-1),'calf_l':(.02,.06,-1),'calf_r':(-.02,.06,-1)}
SJEDI={**STOJI,'thigh_l':(.13,-1,-.05),'thigh_r':(-.13,-1,-.05),'calf_l':(.03,-.05,-1),'calf_r':(-.03,-.05,-1),'foot_l':(.1,-1,-.35),'foot_r':(-.1,-1,-.35),'upperarm_l':(.2,-.35,-1),'lowerarm_l':(-.12,-1,-.25),'upperarm_r':(-.2,-.35,-1),'lowerarm_r':(.12,-1,-.25),'hand_l':(-.1,-1,-.2),'hand_r':(.1,-1,-.2)}
POZE={
 'stoji':{},'gleda_dolje':{'head':(0,-.55,.8),'neck_01':(0,-.35,1)},
 'mobitel':{'head':(0,-.5,.85),'neck_01':(0,-.3,1),'upperarm_r':(-.18,-.25,-1),'lowerarm_r':(.35,-1,.45),'hand_r':(.2,-.8,.6)},
 'mobitel2':{'head':(0,-.5,.85),'neck_01':(0,-.3,1),'upperarm_r':(-.15,-.3,-1),'lowerarm_r':(.5,-1,.35),'hand_r':(.3,-.9,.5),'upperarm_l':(.15,-.3,-1),'lowerarm_l':(-.5,-1,.35),'hand_l':(-.3,-.9,.5)},
 'snima':{'head':(0,-.05,1),'upperarm_r':(-.25,-1,.15),'lowerarm_r':(.25,-.75,1),'hand_r':(.1,-.4,1),'upperarm_l':(.25,-1,.15),'lowerarm_l':(-.25,-.75,1),'hand_l':(-.1,-.4,1)},
 'telefonira':{'head':(-.12,-.05,1),'upperarm_r':(-.6,-.35,-.75),'lowerarm_r':(.52,.06,.85),'hand_r':(.45,.12,.9)},
 'prekrizene':{'upperarm_l':(.2,-.3,-1),'lowerarm_l':(-1,-.55,.2),'hand_l':(-1,-.1,.15),'upperarm_r':(-.2,-.3,-1),'lowerarm_r':(1,-.72,.12),'hand_r':(1,-.2,.05)},
 'bokovi':{'upperarm_l':(.8,.25,-.75),'lowerarm_l':(-.72,-.35,-.6),'hand_l':(-.6,-.5,-.3),'upperarm_r':(-.8,.25,-.75),'lowerarm_r':(.72,-.35,-.6),'hand_r':(.6,-.5,-.3)},
 'casa':{'upperarm_r':(-.25,-.25,-1),'lowerarm_r':(.15,-1,.55),'hand_r':(.15,-1,.35),'head':(.1,-.03,1)},
 'pokazuje':{'upperarm_r':(-.3,-1,-.05),'lowerarm_r':(-.1,-1,.05),'hand_r':(0,-1,0),'spine_03':(0,-.12,1)},
 'vrata':{'head':(.08,-.2,1),'neck_01':(.03,-.12,1),'upperarm_l':(1,-.45,-.42),'lowerarm_l':(1,-.4,.12),'hand_l':(.9,-.35,.25),'upperarm_r':(-.16,.1,-1),'lowerarm_r':(-.05,-.12,-1)},
 'vice':{'head':(0,.18,1),'upperarm_l':(.6,-.8,-.3),'lowerarm_l':(-.45,-.35,1),'hand_l':(-.5,-.25,.8),'upperarm_r':(-.6,-.8,-.3),'lowerarm_r':(.45,-.35,1),'hand_r':(.5,-.25,.8)},
 'rukohvat':{'upperarm_r':(-.28,-.12,1),'lowerarm_r':(.1,-.1,1),'hand_r':(.05,-.2,1),'clavicle_r':(-1,0,.35)},
 'dirigent':{'upperarm_r':(-.7,-.75,.12),'lowerarm_r':(-.1,-.75,.9),'hand_r':(.1,-.9,.5),'upperarm_l':(.75,-.7,-.1),'lowerarm_l':(.15,-.8,.8),'hand_l':(.1,-.9,.15),'head':(0,-.08,1)},
 'naslon':{'spine_01':(0,-.25,1),'spine_02':(0,-.4,1),'spine_03':(0,-.5,1),'upperarm_l':(.3,-.7,-.7),'lowerarm_l':(-.35,-1,-.02),'hand_l':(-.3,-1,0),'upperarm_r':(-.3,-.7,-.7),'lowerarm_r':(.35,-1,-.02),'hand_r':(.3,-1,0),'head':(0,-.1,1)},
 'mjeri':{'spine_01':(0,-.35,1),'spine_02':(0,-.6,1),'spine_03':(0,-.8,1),'neck_01':(0,-.9,.6),'head':(0,-.8,.6),'upperarm_r':(-.12,-.7,-.8),'lowerarm_r':(.25,-1,-.5),'hand_r':(.1,-1,-.3),'upperarm_l':(.12,-.5,-.95),'lowerarm_l':(-.15,-.95,-.65),'hand_l':(0,-1,-.4)},
 'naklon':{'spine_01':(0,-.45,1),'spine_02':(0,-.75,1),'spine_03':(0,-.95,1),'neck_01':(0,-.9,.6),'head':(0,-.75,.8),'upperarm_r':(-.15,-.35,-1),'lowerarm_r':(1,-.35,-.1),'hand_r':(1,-.1,0),'upperarm_l':(.7,.5,-.4),'lowerarm_l':(.6,.6,.1),'hand_l':(.6,.5,.3)},
 'uho':{'spine_02':(0,-.18,1),'spine_03':(.1,-.25,1),'head':(-.25,-.2,1),'upperarm_r':(-.3,-.9,-.1),'lowerarm_r':(-.1,-.6,.9),'hand_r':(0,-.4,1)},
 'nos':{'upperarm_r':(-.35,-.62,-.72),'lowerarm_r':(.56,-.06,.84),'hand_r':(.62,.12,.66),'head':(.06,.14,1),'spine_03':(0,.08,1)},
 'obje':{'upperarm_r':(-.32,-.66,-.7),'lowerarm_r':(.6,-.04,.8),'hand_r':(.7,.1,.5),'upperarm_l':(.32,-.66,-.7),'lowerarm_l':(-.6,-.04,.8),'hand_l':(-.7,.1,.5),'head':(0,.06,1)},
 'strop':{'neck_01':(0,.4,1),'head':(0,.62,.85),'upperarm_l':(.1,.1,-1),'upperarm_r':(-.1,.1,-1)},
 'maha':{'upperarm_r':(-.4,-.6,-.7),'lowerarm_r':(.25,-.45,1),'hand_r':(.05,-.5,1),'head':(-.28,.1,1),'neck_01':(-.14,.05,1)},
 'na_sebe':{'upperarm_l':(.66,.12,-.75),'lowerarm_l':(-.66,-.66,.46),'hand_l':(-.95,-.12,.4),'upperarm_r':(-.66,.12,-.75),'lowerarm_r':(.66,-.66,.46),'hand_r':(.95,-.12,.4),'head':(.1,.1,1),'spine_03':(0,.08,1)},
 'biceps':{'upperarm_l':(.97,-.06,.16),'lowerarm_l':(-.3,-.08,1),'hand_l':(-.55,-.05,.85),'upperarm_r':(-.97,-.06,.16),'lowerarm_r':(.3,-.08,1),'hand_r':(.55,-.05,.85),'head':(-.14,.1,1),'spine_03':(0,.1,1)},
 'slijeze':{'clavicle_l':(1,0,.38),'clavicle_r':(-1,0,.38),'upperarm_l':(.42,-.1,-.85),'lowerarm_l':(.86,-.6,.3),'hand_l':(.95,-.55,.1),'upperarm_r':(-.42,-.1,-.85),'lowerarm_r':(-.86,-.6,.3),'hand_r':(-.95,-.55,.1),'head':(.2,.02,1)},
 'pobjeda':{'upperarm_l':(.66,-.05,.72),'lowerarm_l':(.2,-.12,1),'hand_l':(.05,-.1,1),'upperarm_r':(-.66,-.05,.72),'lowerarm_r':(-.2,-.12,1),'hand_r':(-.05,-.1,1),'head':(0,.16,1)},
 'snima_gore':{'head':(0,.1,1),'upperarm_r':(-.3,-.62,.72),'lowerarm_r':(.38,-.34,1),'hand_r':(.12,-.3,1),'upperarm_l':(.3,-.62,.72),'lowerarm_l':(-.38,-.34,1),'hand_l':(-.12,-.3,1)},
 'uzica':{'head':(0,-.6,.8),'neck_01':(0,-.35,1),'upperarm_r':(-.18,-.25,-1),'lowerarm_r':(.35,-1,.45),'hand_r':(.2,-.8,.6),'upperarm_l':(.34,.12,-.95),'lowerarm_l':(.42,-.25,-.85),'hand_l':(.3,-.3,-.9)},
 'stup':{'head':(.12,-.55,.82),'neck_01':(.04,-.35,1),'upperarm_r':(-.22,-.6,-.72),'lowerarm_r':(.42,-.8,.62),'hand_r':(.5,-.75,.4),'upperarm_l':(.2,-.22,-1),'lowerarm_l':(-.1,-1,.4),'hand_l':(-.05,-.85,.55)},
 'sjedi':{},'s_mobitel':{'head':(0,-.5,.85),'neck_01':(0,-.3,1),'upperarm_r':(-.2,-.3,-1),'lowerarm_r':(.35,-1,.3),'hand_r':(.2,-.9,.5)},
 's_spava':{'spine_02':(0,.2,1),'spine_03':(.05,.15,1),'neck_01':(.25,.45,1),'head':(.42,.5,1)},
 's_snima':{'upperarm_r':(-.25,-1,.2),'lowerarm_r':(.2,-.6,1),'hand_r':(.1,-.4,1),'upperarm_l':(.25,-1,.2),'lowerarm_l':(-.2,-.6,1),'hand_l':(-.1,-.4,1)},
 's_telefonira':{'upperarm_r':(-.6,-.35,-.75),'lowerarm_r':(.52,.06,.85),'hand_r':(.45,.12,.9),'head':(-.15,-.1,1)},
 's_jede':{'upperarm_r':(-.35,-.65,-.7),'lowerarm_r':(.58,.0,.8),'hand_r':(.5,.1,.8),'head':(0,-.15,1)},
 's_prdi':{'spine_01':(.12,0,1),'spine_02':(.22,-.02,1),'spine_03':(.25,-.02,1),'neck_01':(-.05,-.1,1),'head':(-.1,0,1),'thigh_r':(-.18,-1,.22)},
 's_noge':{'spine_01':(0,.3,1),'spine_02':(0,.25,1),'thigh_l':(.25,-1,.05),'thigh_r':(-.25,-1,.05),'calf_l':(.15,-.9,-.6),'calf_r':(-.15,-.9,-.6),'foot_l':(.2,-.9,.5),'foot_r':(-.2,-.9,.5)},
 's_kasalj':{'spine_02':(0,-.25,1),'spine_03':(0,-.3,1),'head':(0,-.45,1),'upperarm_r':(-.35,-.65,-.7),'lowerarm_r':(.58,.0,.8),'hand_r':(.6,.1,.7)},
 's_prica':{'spine_03':(.2,0,1),'neck_01':(.3,0,1),'head':(.35,-.05,1)},
 's_raskrec':{'spine_01':(0,.28,1),'spine_02':(0,.24,1),'spine_03':(.04,.1,1),'head':(.1,-.2,1),'thigh_l':(.82,-1,-.02),'thigh_r':(-.82,-1,-.02),'calf_l':(.22,-.12,-1),'calf_r':(-.22,-.12,-1),'foot_l':(.55,-1,-.35),'foot_r':(-.55,-1,-.35),'upperarm_l':(.3,-.3,-1),'lowerarm_l':(-.42,-1,-.35),'hand_l':(-.3,-1,-.5),'upperarm_r':(-.3,-.3,-1),'lowerarm_r':(.42,-1,-.35),'hand_r':(.3,-1,-.5)},
 's_siroko':{'thigh_l':(.34,-1,-.05),'thigh_r':(-.34,-1,-.05),'upperarm_l':(.42,-.3,-1),'lowerarm_l':(-.75,-1,-.12),'hand_l':(-.9,-.7,-.2),'upperarm_r':(-.42,-.3,-1),'lowerarm_r':(.75,-1,-.12),'hand_r':(.9,-.7,-.2),'head':(.16,-.1,1)},
 's_kaze_l':{'spine_02':(.1,-.05,1),'spine_03':(.16,-.1,1),'neck_01':(.2,-.3,1),'head':(.34,-.5,.9),'upperarm_l':(.22,-.4,-1),'lowerarm_l':(.22,-1,.42),'hand_l':(.06,-.8,.6)},
 's_kaze_d':{'spine_02':(-.12,-.05,1),'spine_03':(-.2,-.12,1),'neck_01':(-.22,-.3,1),'head':(-.36,-.5,.9),'upperarm_r':(-.3,-.75,-.7),'lowerarm_r':(-.42,-1,.38),'hand_r':(-.5,-1,.3),'upperarm_l':(.15,-.4,-1),'lowerarm_l':(-.5,-.9,.55),'hand_l':(-.7,-.3,.9)},
 'stap':{'spine_01':(0,-.1,1),'spine_02':(0,-.26,1),'spine_03':(0,-.4,1),'neck_01':(0,-.42,1),'head':(0,-.22,1),'upperarm_r':(-.22,-.3,-1),'lowerarm_r':(-.02,-.8,-.7),'hand_r':(0,-.7,-.7),'upperarm_l':(.16,-.05,-1),'lowerarm_l':(-.25,-.7,-.7),'hand_l':(-.4,-.6,-.5)},
 's_nokti':{'spine_01':(0,-.12,1),'spine_02':(0,-.42,1),'spine_03':(.02,-.62,1),'neck_01':(0,-.85,.75),'head':(0,-.75,.7),'thigh_r':(-.62,-1,.16),'calf_r':(1,-.12,.16),'foot_r':(.62,-.42,.66),'upperarm_l':(.42,-.3,-1),'lowerarm_l':(-.42,-1,-.1),'hand_l':(-.55,-.8,-.25),'upperarm_r':(-.42,-.35,-1),'lowerarm_r':(.8,-.72,-.02),'hand_r':(1,-.5,-.15)},
 'visi':{'spine_01':(-.1,.05,1),'spine_02':(-.17,0,1),'spine_03':(-.2,-.08,1),'neck_01':(-.05,-.25,1),'head':(-.24,-.28,1),'clavicle_r':(-.8,0,.62),'upperarm_r':(-.1,-.3,1),'lowerarm_r':(.1,-.06,1),'hand_r':(.04,-.3,1),'clavicle_l':(1,.05,-.12),'upperarm_l':(.16,-.02,-1),'lowerarm_l':(.05,-.16,-1),'hand_l':(.02,-.12,-1),'thigh_l':(-.13,-.3,-1),'calf_l':(-.17,.32,-1),'thigh_r':(-.3,-.12,-1),'calf_r':(-.2,.2,-1)},
 's_prekrizi':{'thigh_l':(-.12,-1,.16),'calf_l':(-.3,-.55,-1),'foot_l':(-.2,-1,-.4)},
}
POZE['visi_mob']={**zrcali(POZE['visi']),'head':(.05,-.62,.85),'neck_01':(.05,-.4,1),'upperarm_r':(-.18,-.3,-1),'lowerarm_r':(.35,-1,.42),'hand_r':(.2,-.8,.6)}
SJEDECE=lambda n:n=='sjedi' or n.startswith('s_')
def spoji(b,rig,dod,ime,tri=9000,voks=.0065):
    voks=.0042 if tri>12000 else voks
    """Spaja sve u jedan odljev, smanjuje broj trokuta i prenosi glatke normale"""
    for m in list(b.modifiers):
        if m.type=='MASK' and m.name!='Hide helpers':b.modifiers.remove(m)
    for o in dod:
        if o and not any(s in o.name for s in('eyelash','high-poly','eyebrow')):m=o.modifiers.new('deb','SOLIDIFY');m.thickness=.014;m.offset=-.6
    deps=bpy.context.evaluated_depsgraph_get();bm=bmesh.new()
    for o in[b,*dod]:
        if o is None or 'eyelash' in o.name:continue
        e=o.evaluated_get(deps);m=bpy.data.meshes.new_from_object(e,depsgraph=deps);m.transform(o.matrix_world);bm.from_mesh(m);bpy.data.meshes.remove(m)
    me=bpy.data.meshes.new(ime);bm.to_mesh(me);bm.free();ob=bpy.data.objects.new(ime,me);bpy.context.scene.collection.objects.link(ob)
    for o in[*dod,b,rig]:
        if o:bpy.data.objects.remove(o,do_unlink=True)
    def prim(f):
        bpy.context.view_layer.objects.active=ob
        for x in bpy.context.selected_objects:x.select_set(False)
        ob.select_set(True);m=f();bpy.ops.object.modifier_apply(modifier=m.name)
    def rem():m=ob.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=voks;m.use_smooth_shade=True;return m
    prim(rem)
    def sm():m=ob.modifiers.new('s','CORRECTIVE_SMOOTH');m.factor=.5;m.iterations=1 if tri>12000 else 3;m.use_only_smooth=True;return m
    prim(sm)
    # odbaci sitne odvojene dijelove
    bm=bmesh.new();bm.from_mesh(ob.data);vid=set();naj=[]
    for v in bm.verts:
        if v in vid:continue
        st=[v];kom=[];vid.add(v)
        while st:
            a=st.pop();kom.append(a)
            for e in a.link_edges:
                w=e.other_vert(a)
                if w not in vid:vid.add(w);st.append(w)
        naj.append(kom)
    naj.sort(key=len);[bmesh.ops.delete(bm,geom=k,context='VERTS') for k in naj[:-1] if len(k)<2500];bm.to_mesh(ob.data);bm.free()
    gust=ob.data.copy();go=bpy.data.objects.new('gust',gust);bpy.context.scene.collection.objects.link(go)
    def de():m=ob.modifiers.new('d','DECIMATE');m.ratio=min(1,tri/max(1,len(ob.data.polygons)*2));return m
    prim(de)
    for p in ob.data.polygons:p.use_smooth=True
    def dt():m=ob.modifiers.new('n','DATA_TRANSFER');m.object=go;m.use_loop_data=True;m.data_types_loops={'CUSTOM_NORMAL'};m.loop_mapping='POLYINTERP_NEAREST';return m
    prim(dt);bpy.data.objects.remove(go,do_unlink=True);return ob
def figura(ime,poza='stoji',zrc=False,tri=9000,dodatno={},uvij={},prst=25,**k):
    k.setdefault('koza',None);b,rig,d=lik(**k);smj={**(SJEDI if SJEDECE(poza) else STOJI),**POZE[poza]}
    if zrc:smj=zrcali(smj)
    smj.update(dodatno);usmjeri(rig,smj,uvij);[prsti(rig,q,s_) for q,s_ in(zip(prst,'lr') if isinstance(prst,(list,tuple)) else ((prst,'lr'),))];bpy.context.view_layer.update();kosti={n:rig.pose.bones[n].head.copy() for n in RED};kosti.update({n+'_vrh':rig.pose.bones[n].tail.copy() for n in('hand_l','hand_r','head')})
    o=spoji(b,rig,d,ime,tri);o['kosti']={k:list(v) for k,v in kosti.items()};return o
