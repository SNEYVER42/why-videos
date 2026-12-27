# seçilen hayvanların hareketini kare kare döker + kemik adları ve kare başına en alçak nokta
import bpy,json,math,os,sys
from mathutils import Vector
from PIL import Image,ImageDraw
import urllib.request as U,gzip
K='https://huggingface.co/datasets/allenai/objaverse/resolve/main/'
L=json.load(open('sonuc1.json'));Y=json.loads(gzip.decompress(U.urlopen(K+'object-paths.json.gz').read()));os.makedirs('hk',exist_ok=True)
SEC={'timsah':(4,20),'boyali':(16,12),'fil':(33,6),'filyuru':(43,8),'fil35':(35,6)}
ad=sys.argv[1];i,n=SEC[ad];uid=L[i]['uid'];f=f'hk/{ad}.glb';open(f,'wb').write(U.urlopen(K+Y[uid]).read())
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;R=sc.render;R.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=True;R.resolution_x,R.resolution_y=420,260;sc.render.fps=24
bpy.ops.import_scene.gltf(filepath=f);A=[o for o in bpy.data.objects if o.type=='ARMATURE'];out={'eylem':[(a.name,list(a.frame_range)) for a in bpy.data.actions],'kemik':[(b.name,b.parent.name if b.parent else None,[round(c,3) for c in b.head_local]) for o in A for b in o.data.bones],'nesne':[(o.name,o.type,len(o.data.vertices) if o.type=='MESH' else 0,[m.name for m in o.data.materials] if o.type=='MESH' else [],[round(v,3) for v in o.scale]) for o in bpy.data.objects],'kare':[]}
W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.6,.68,.78,1);s=bpy.data.lights.new('s','SUN');s.energy=3;so=bpy.data.objects.new('s',s);sc.collection.objects.link(so);so.rotation_euler=(.7,.3,.6)
c=bpy.data.cameras.new('c');c.angle=math.radians(30);co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
def nok():
    dg=bpy.context.evaluated_depsgraph_get();P=[]
    for o in bpy.data.objects:
        if o.type=='MESH' and not o.hide_render:
            e=o.evaluated_get(dg);m=e.to_mesh();P+=[e.matrix_world@m.vertices[k].co for k in range(0,len(m.vertices),max(1,len(m.vertices)//1500))];e.to_mesh_clear()
    return P
KR=[]
for a in bpy.data.actions:
    if ad!='timsah' and a.name=='TPOSE':continue
    for o in A:
        o.animation_data_create();o.animation_data.action=a
        try:o.animation_data.action_slot=a.slots[0]
        except Exception:pass
    q=n if len(bpy.data.actions)==1 else max(4,n//2)
    for k in range(q):
        t=a.frame_range[0]+(a.frame_range[1]-a.frame_range[0])*k/q;sc.frame_set(round(t));P=nok();lo=Vector([min(p[j] for p in P) for j in range(3)]);hi=Vector([max(p[j] for p in P) for j in range(3)]);out['kare'].append((a.name[:12],round(t),[round(v,2) for v in lo],[round(v,2) for v in hi]))
        m=(lo+hi)/2;r=(hi-lo).length/2;an=math.radians(-35);d=Vector((math.cos(an)*.95,math.sin(an)*.95,.3));co.location=m+d*r*4;c.clip_end=r*40;c.clip_start=r*.01;co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();R.filepath=os.path.abspath(f'hk/{ad}_{len(KR):03d}.png');bpy.ops.render.render(write_still=True);KR.append((R.filepath,f'{a.name[:12]} {round(t)}'))
S=Image.new('RGB',(420*5,260*-(-len(KR)//5)));dr=ImageDraw.Draw(S)
for i,(f,y) in enumerate(KR):S.paste(Image.open(f).convert('RGB'),(i%5*420,i//5*260));dr.text((i%5*420+5,i//5*260+4),y,fill=(180,0,0),font_size=18)
os.makedirs('sonuc',exist_ok=True);S.save(f'sonuc/h_{ad}.jpg',quality=82);json.dump(out,open(f'sonuc/h_{ad}.json','w'));print('TAMAM',ad)
