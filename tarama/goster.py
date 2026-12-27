# her adayı aynı ışıkta iki açıdan çizer
import bpy,json,math,sys,os
from mathutils import Vector
L=json.load(open('liste.json'));par,top=map(int,sys.argv[1].split('/'));os.makedirs('kare',exist_ok=True)
for i,x in list(enumerate(L))[par::top]:
    try:
        bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;R=sc.render;R.engine='CYCLES';sc.cycles.samples=24;sc.cycles.use_denoising=True;R.resolution_x,R.resolution_y=560,400;sc.view_settings.view_transform='AgX'
        bpy.ops.import_scene.gltf(filepath=f"glb/{x['uid']}.glb")
        x['eylem']=[(a.name[:30],round((a.frame_range[1]-a.frame_range[0])/24,1)) for a in bpy.data.actions][:12];x['kemik']=sum(len(o.data.bones) for o in bpy.data.objects if o.type=='ARMATURE')
        sc.frame_set(8);dg=bpy.context.evaluated_depsgraph_get();P=[]
        for o in bpy.data.objects:
            if o.type=='MESH':
                e=o.evaluated_get(dg);P+=[e.matrix_world@Vector(c) for c in e.bound_box]
        lo=Vector([min(p[k] for p in P) for k in range(3)]);hi=Vector([max(p[k] for p in P) for k in range(3)]);m=(lo+hi)/2;r=(hi-lo).length/2;x['boyut']=[round(v,2) for v in hi-lo]
        W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.6,.68,.78,1);W.node_tree.nodes['Background'].inputs[1].default_value=.8
        s=bpy.data.lights.new('s','SUN');s.energy=3.5;s.angle=.03;so=bpy.data.objects.new('s',s);sc.collection.objects.link(so);so.rotation_euler=(.7,.3,.6)
        c=bpy.data.cameras.new('c');c.angle=math.radians(30);c.clip_end=r*50;c.clip_start=r*.01;co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
        for j,(az,el) in enumerate(((-50,18),(40,12))):
            a,e=math.radians(az),math.radians(el);d=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)));co.location=m+d*r*3.4;co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();R.filepath=os.path.abspath(f'kare/{i:02d}_{j}.png');bpy.ops.render.render(write_still=True)
    except Exception as h:x['hata']=str(h)[:200]
    json.dump(x,open(f'kare/{i:02d}.json','w'),ensure_ascii=False);print('TAMAM',i,x['ad'],flush=True)
