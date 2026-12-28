# ek modeller: yer tembeli iskeleti (vücut ölçüsü ve kazı sahnesi), timsah kafatası (şüpheliler) → varlik2/
import bpy,json,gzip,os,sys,numpy as np,urllib.request as U
K='https://huggingface.co/datasets/allenai/objaverse/resolve/main/';os.makedirs('varlik2',exist_ok=True)
def al(u):
    for i in range(5):
        try:return U.urlopen(U.Request(u,headers={'User-Agent':'why-videos'}),timeout=300).read()
        except Exception as e:h=e
    raise h
yol=json.loads(gzip.decompress(al(K+'object-paths.json.gz')))
for ad,uid in json.load(open('kimlik2.json')).items():
    open('/tmp/a.glb','wb').write(al(K+yol[uid]));bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath='/tmp/a.glb');V_,F_,U_,M_=[],[],[],[];n=0;mk={}
    for o in [o for o in bpy.data.objects if o.type=='MESH']:
        o.data.calc_loop_triangles();me=o.data;v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);W=np.array(o.matrix_world);v=v.reshape(-1,3)@W[:3,:3].T+W[:3,3];f=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',f);l=np.empty(len(f),np.int32);me.loop_triangles.foreach_get('loops',l);mi=np.empty(len(me.loop_triangles),np.int32);me.loop_triangles.foreach_get('material_index',mi)
        uv=np.zeros((len(me.loops),2),np.float32)
        if me.uv_layers:b=np.empty(len(me.loops)*2,np.float32);me.uv_layers.active.data.foreach_get('uv',b);uv=b.reshape(-1,2)
        g=np.array([mk.setdefault(m.name if m else '-',len(mk)) for m in(me.materials or [None])]);V_.append(v);F_.append(f.reshape(-1,3)+n);U_.append(uv[l].reshape(-1,3,2));M_.append(g[mi]);n+=len(v)
    np.savez_compressed(f'varlik2/{ad}.npz',v=np.concatenate(V_).astype(np.float32),f=np.concatenate(F_),u=np.concatenate(U_).astype(np.float32),m=np.concatenate(M_))
    for m,j in mk.items():
        t=next((x for x in bpy.data.materials[m].node_tree.nodes if x.type=='TEX_IMAGE' and any(l.to_socket.name=='Base Color' for l in x.outputs[0].links)),None) if m!='-' else None
        if t:im=t.image;s=min(1,4096/max(im.size));im.scale(int(im.size[0]*s),int(im.size[1]*s));im.filepath_raw=os.path.abspath(f'varlik2/{ad}{j}.png');im.file_format='PNG';im.save()
    print(ad,n,np.concatenate(V_).min(0),np.concatenate(V_).max(0),mk,flush=True)
