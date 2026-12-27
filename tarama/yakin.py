# seçilen temiz kaynaklı modeller: eksenli yan/üst/ön/çapraz görünüş (iskelet kurmak için ölçü ızgarası)
import bpy,json,math,os,gzip,urllib.request as U,sys
from mathutils import Vector
from PIL import Image,ImageDraw
K='https://huggingface.co/datasets/allenai/objaverse/resolve/main/'
L1=json.load(open('sonuc1.json'));Y=json.loads(gzip.decompress(U.urlopen(K+'object-paths.json.gz').read()));os.makedirs('hk',exist_ok=True);os.makedirs('sonuc',exist_ok=True)
S={'kayman':L1[3]['uid'],'boyali':L1[16]['uid'],'snap':L1[26]['uid'],'filmuze':L1[36]['uid'],'fil39':L1[39]['uid'],'kabuk7':'7687e23fc367473f8680dc4029545cb3','kabuk0':'0cc1e7ffd4c449fcb3f2a978f6f65327'}
out={};SAT=[];w,h=620,400
for ad,uid in S.items():
    f=f'hk/{ad}.glb';open(f,'wb').write(U.urlopen(K+Y[uid]).read());bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;R=sc.render;R.engine='CYCLES';sc.cycles.samples=16;sc.cycles.use_denoising=True;R.resolution_x,R.resolution_y=w,h
    bpy.ops.import_scene.gltf(filepath=f)
    for o in list(bpy.data.objects):
        if o.name.startswith('Icosphere'):bpy.data.objects.remove(o)
    dg=bpy.context.evaluated_depsgraph_get();P=[];M=[]
    for o in bpy.data.objects:
        if o.type=='MESH':
            e=o.evaluated_get(dg);m=e.to_mesh();P+=[e.matrix_world@v.co for v in m.vertices];M.append((o.name,len(m.vertices),len(m.polygons),[x.name for x in o.data.materials]));e.to_mesh_clear()
    lo=Vector([min(p[k] for p in P) for k in range(3)]);hi=Vector([max(p[k] for p in P) for k in range(3)]);m=(lo+hi)/2;d=hi-lo;out[ad]=dict(lo=list(lo),hi=list(hi),mesh=M,img=[(i.name,list(i.size)) for i in bpy.data.images])
    W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.7,.75,.8,1);s=bpy.data.lights.new('s','SUN');s.energy=2.5;so=bpy.data.objects.new('s',s);sc.collection.objects.link(so);so.rotation_euler=(.6,.3,.6)
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;r=d.length;c.clip_end=r*10;c.clip_start=r*.001;sat=[]
    for j,(v,yuk,ax) in enumerate((((0,-1,0),(0,0,1),(0,2)),((0,0,1),(0,1,0),(0,1)),((1,0,0),(0,0,1),(1,2)))):
        c.type='ORTHO';sc_=max(d[ax[0]],d[ax[1]]*w/h)*1.05;c.ortho_scale=sc_;v=Vector(v);co.location=m+v*r*2;co.rotation_euler={0:(math.pi/2,0,0),1:(0,0,0),2:(math.pi/2,0,math.pi/2)}[j];R.filepath=os.path.abspath(f'hk/y{j}.png');bpy.ops.render.render(write_still=True);im=Image.open(R.filepath).convert('RGB');dr=ImageDraw.Draw(im)
        for t in range(1,10): # onda birlik ızgara: 0=en küçük, 1=en büyük
            X=w/2+(lo[ax[0]]+d[ax[0]]*t/10-m[ax[0]])/sc_*w;Z=h/2-(lo[ax[1]]+d[ax[1]]*t/10-m[ax[1]])/sc_*w;dr.line((X,0,X,h),fill=(200,60,60) if t==5 else (150,150,150));dr.line((0,Z,w,Z),fill=(200,60,60) if t==5 else (150,150,150));dr.text((X+1,h-12),f'.{t}',fill=(0,0,0));dr.text((1,Z),f'.{t}',fill=(0,0,0))
        dr.text((5,3),f'{ad} {"XYZ"[ax[0]]}{"XYZ"[ax[1]]}',fill=(180,0,0),font_size=18);sat.append(im)
    SAT.append(sat);print('TAMAM',ad,flush=True)
for n,(a,b) in enumerate(((0,2),(2,7))):
    A=SAT[a:b];I=Image.new('RGB',(w*3,h*len(A)))
    for y,s in enumerate(A):
        for x,i in enumerate(s):I.paste(i,(x*w,y*h))
    I.save(f'sonuc/yakin{n}.jpg',quality=85)
json.dump(out,open('sonuc/yakin.json','w'))
