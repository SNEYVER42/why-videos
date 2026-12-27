# Açık lisanslı modelleri indirir, sahnelerin kullanacağı sade biçime çevirir → varlik/   (kaynaklar: KAYNAKLAR.md)
import bpy,bmesh,json,os,sys,gzip,math,numpy as np,urllib.request as U
from concurrent.futures import ThreadPoolExecutor as TP
from mathutils import Vector
from mathutils.kdtree import KDTree
OBJ='https://huggingface.co/datasets/allenai/objaverse/resolve/main/';PH='https://api.polyhaven.com/files/'
ID={'kayman':'KAY','kaplumbaga':'KAP','fil':'FIL','kabuk':'7687e23fc367473f8680dc4029545cb3'}
os.makedirs('varlik/ph',exist_ok=True);V=lambda a:'varlik/'+a
def al(u,f=None):
    for i in range(5):
        try:
            b=U.urlopen(U.Request(u,headers={'User-Agent':'why-videos'}),timeout=240).read()
            if f:os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'wb').write(b)
            return b
        except Exception as e:h=e
    raise RuntimeError(f'{u}: {h}')
MODEL='fern_02 pachira_aquatica_01 calathea_orbifolia_01 anthurium_botany_01 root_cluster_01 root_cluster_02 dead_tree_trunk dead_tree_trunk_02 grass_medium_01 grass_medium_02 island_tree_01 island_tree_02 jacaranda_tree tree_small_02 moss_01 tree_stump_01 namaqualand_boulder_02 namaqualand_boulder_05 dry_branches_medium_01 rock_moss_set_01 nettle_plant weed_plant_02 shrub_02 shrub_04 sand_rocks_small_01 stone_01'.split()
GOK=[('lakeside_sunrise','4k'),('river_walk_1','4k'),('mossy_forest','4k'),('minedump_flats','4k'),('qwantani_dusk_2','4k'),('lauter_waterfall','4k')]
DOKU='brown_mud_leaves_01 brown_mud_02 brown_mud_dry dry_ground_01 aerial_beach_01 forest_ground_04 cracked_red_ground'.split()
def ph():
    def m(k):
        try:
            j=json.loads(al(PH+k));g=j['gltf']['1k']['gltf'];d=V('ph/')+k+'/';al(g['url'],d+k+'.gltf')
            for p,x in g['include'].items():al(x['url'],d+p)
        except Exception as e:print('PH YOK',k,e)
    def h(x):
        try:al(json.loads(al(PH+x[0]))['hdri'][x[1]]['hdr']['url'],V('ph/')+x[0]+'.hdr')
        except Exception as e:print('PH YOK',x,e)
    def t(k):
        try:
            j=json.loads(al(PH+k))
            for a in('Diffuse','Rough','nor_gl'):al(j[a]['2k']['jpg']['url'],V('ph/')+f'{k}_{a}.jpg')
        except Exception as e:print('PH YOK',k,e)
    with TP(6) as p:list(p.map(m,MODEL));list(p.map(h,GOK));list(p.map(t,DOKU))
def yukle(ad):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=V(ad+'.glb'))
    for o in list(bpy.data.objects):
        if o.name.startswith('Icosphere'):bpy.data.objects.remove(o)
def dizi(ob,dg): # değerlendirilmiş ağ → dünya koordinatı, yüzler, uv, malzeme
    e=ob.evaluated_get(dg);m=e.to_mesh();n=len(m.vertices);v=np.empty(n*3,np.float32);m.vertices.foreach_get('co',v);v=v.reshape(-1,3);M=np.array(e.matrix_world);v=v@M[:3,:3].T+M[:3,3]
    m.calc_loop_triangles();t=np.empty(len(m.loop_triangles)*3,np.int32);m.loop_triangles.foreach_get('vertices',t);l=np.empty(len(t),np.int32);m.loop_triangles.foreach_get('loops',l);uv=np.zeros(len(m.loops)*2,np.float32)
    if m.uv_layers:m.uv_layers[0].data.foreach_get('uv',uv)
    e.to_mesh_clear();return v,t.reshape(-1,3),uv.reshape(-1,2)[l].reshape(-1,3,2)
def resim(mt,ad): # malzemenin renk resmini kaydeder
    for n in mt.node_tree.nodes:
        if n.type=='BSDF_PRINCIPLED':
            k=n.inputs['Base Color'].links
            while k and k[0].from_node.type!='TEX_IMAGE':
                g=[i for i in k[0].from_node.inputs if i.links];k=g[0].links if g else None
            if k:im=k[0].from_node.image;im.filepath_raw=os.path.abspath(V(ad));im.file_format='PNG';im.save();return ad
    return None
def birles(ayni=1e-5):
    dg=bpy.context.evaluated_depsgraph_get();vs,fs,us,ms,ad=[],[],[],[],[];n=0
    for o in bpy.data.objects:
        if o.type!='MESH':continue
        v,f,u=dizi(o,dg);k=o.data.materials[0].name if o.data.materials else '-'
        if k not in ad:ad.append(k)
        vs.append(v);fs.append(f+n);us.append(u);ms.append(np.full(len(f),ad.index(k),np.int32));n+=len(v)
    v,f,u,m=map(np.concatenate,(vs,fs,us,ms));r=np.ptp(v,0).max()*ayni;_,i,j=np.unique(np.round(v/r).astype(np.int64),axis=0,return_index=True,return_inverse=True);f=j.reshape(-1)[f];ok=(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])
    return v[i],f[ok],u[ok],m[ok],ad
def kayman():
    yukle('kayman');v,f,u,m,ad=birles();R=[resim(bpy.data.materials[a],f'kayman{i}.png') for i,a in enumerate(ad)];lo=v.min(0);d=np.ptp(v,0);c=(v-lo)/d;print('kayman',v.shape,f.shape,R,flush=True)
    # omurga orta çizgisi (0–1 ölçülerinde, taramanın üstten ve yandan görünüşünden)
    K=np.array([(-.03,.33,.5),(.1,.33,.52),(.2,.33,.52),(.3,.35,.51),(.4,.385,.52),(.5,.4,.51),(.6,.42,.48),(.7,.42,.40),(.8,.39,.32),(.9,.355,.27),(.95,.375,.24),(.98,.45,.22),(.992,.56,.21),(.985,.70,.2),(.972,.85,.19),(.955,1.02,.18)])*d
    t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))];T=np.linspace(0,t[-1],2400);P=np.c_[[np.interp(T,t,K[:,k]) for k in range(3)]].T
    g=np.exp(-(np.arange(-60,61)/24.)**2/2);g/=g.sum();P=np.c_[[np.convolve(np.r_[2*P[0,k]-P[60:0:-1,k],P[:,k],2*P[-1,k]-P[-2:-62:-1,k]],g,'valid') for k in range(3)]].T
    # ağız: üst çene ve alt çene menteşede döner; ağırlıklar yumuşak
    x,z=c[:,0],c[:,2];ss=lambda a,b,q:np.clip((q-a)/(b-a),0,1)**2*(3-2*np.clip((q-a)/(b-a),0,1));cz=.6+np.clip((.155-x)/.155,0,1)*.13
    ust=np.where(x<.155,ss(-.012,.012,z-cz),ss(-.1,.12,z-.6))*ss(.225,.15,x);alt=np.where(x<.155,ss(.012,-.012,z-cz),ss(.1,-.12,z-.6))*ss(.2,.14,x)
    q=v-lo;kd=KDTree(len(P));[kd.insert(p,i) for i,p in enumerate(P)];kd.balance()
    np.savez_compressed(V('kayman.npz'),v=q.astype(np.float32),f=f,u=u.astype(np.float32),m=m,P=P.astype(np.float32),d=d,ust=ust.astype(np.float32),alt=alt.astype(np.float32),men=np.array([.165,.33,.585])*d)
def kaplumbaga(): # yüzme döngüsü 65 kare pişirilir: iskelet gerekmez, hareket kesintisiz
    yukle('kaplumbaga');A=[o for o in bpy.data.objects if o.type=='ARMATURE'][0];a=bpy.data.actions['Swim Cycle'];A.animation_data_create();A.animation_data.action=a;A.animation_data.action_slot=a.slots[0];K=[]
    M={}
    for i in range(66):
        bpy.context.scene.frame_set(1+i);dg=bpy.context.evaluated_depsgraph_get();vs=[];fs=[];us=[];ms=[];n=0
        for o in sorted((o for o in bpy.data.objects if o.type=='MESH'),key=lambda o:o.name):
            v,f,u=dizi(o,dg);k=o.data.materials[0].name;M.setdefault(k,len(M));vs.append(v);fs.append(f+n);us.append(u);ms.append(np.full(len(f),M[k]));n+=len(v)
        K.append(np.concatenate(vs))
        if i==0:F,UV,MM=map(np.concatenate,(fs,us,ms))
    K=np.array(K,np.float32);fark=[float(np.abs(K[i]-K[0]).max()) for i in range(40,66)];son=40+int(np.argmin(fark));print('kaplumbaga',K.shape,'dongu',son,min(fark),list(M),[resim(bpy.data.materials[k],f'kap{i}.png') for k,i in M.items()],flush=True)
    np.savez_compressed(V('kaplumbaga.npz'),K=K[:son],f=F,u=UV,m=MM)
def fil():
    yukle('fil');v,f,u,m,ad=birles();print('fil',v.shape,[(a,resim(bpy.data.materials[a],f'fil{i}.png')) for i,a in enumerate(ad)],flush=True);np.savez_compressed(V('fil.npz'),v=v-np.array([0,0,v[:,2].min()]),f=f,u=u,m=m)
def kabuk(): # gerçek kabuk → su geçirmez ağ → arkadan ısırık kesilir; renk ve kırık bilgisi köşelere yazılır
    yukle('kabuk');v,f,u,m,ad=birles();im=resim(bpy.data.materials[ad[0]],'kabuk.png');I=bpy.data.images.load(os.path.abspath(V(im)));w,h=I.size;px=np.empty(w*h*4,np.float32);I.pixels.foreach_get(px);px=px.reshape(h,w,4)[...,:3]
    r=np.zeros((len(v),3));n=np.zeros(len(v));uv=u.reshape(-1,2)%1;C=px[(uv[:,1]*(h-1)).astype(int),(uv[:,0]*(w-1)).astype(int)];np.add.at(r,f.reshape(-1),C);np.add.at(n,f.reshape(-1),1);r/=np.maximum(n,1)[:,None]
    c=(v.min(0)+v.max(0))/2;s=1.5/np.ptp(v[:,1]);v=(v-c)*s;me=bpy.data.meshes.new('k');me.from_pydata(v.tolist(),[],f.tolist());o=bpy.data.objects.new('k',me);bpy.context.scene.collection.objects.link(o)
    a=o.modifiers.new('r','REMESH');a.mode='VOXEL';a.voxel_size=.0052;bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=6,radius=1);R0=.40;mr=Vector((.30,.70,.02))
    for q in bm.verts:
        p=q.co.normalized();t=math.atan2(p.x,-p.y);q.co=mr+p*(R0*(1+.035*abs(math.sin(t*9))+.02*math.sin(t*23+p.z*7)+.012*math.sin(p.x*31+p.z*27)))
    ke=bpy.data.meshes.new('b');bm.to_mesh(ke);kb=bpy.data.objects.new('b',ke);bpy.context.scene.collection.objects.link(kb);kb.hide_render=True;b=o.modifiers.new('b','BOOLEAN');b.object=kb;b.operation='DIFFERENCE';b.solver='EXACT'
    v2,f2,_=dizi(o,bpy.context.evaluated_depsgraph_get());kd=KDTree(len(v));[kd.insert(p,i) for i,p in enumerate(v)];kd.balance();ix=np.array([kd.find(p)[1] for p in v2]);kk=KDTree(len(ke.vertices));[kk.insert(q.co,i) for i,q in enumerate(ke.vertices)];kk.balance();uz=np.array([kk.find(p)[2] for p in v2])
    print('kabuk',v.shape,v2.shape,'kirik',int((uz<.012).sum()),flush=True);np.savez_compressed(V('kabuk.npz'),v=v2,f=f2,r=r[ix].astype(np.float32),k=np.exp(-(uz/.014)**2).astype(np.float32),mr=np.array(mr),R=R0)
if __name__=='__main__':
    L=json.load(open('kimlik.json'));ID.update(L);Y=json.loads(gzip.decompress(al(OBJ+'object-paths.json.gz')))
    for a,i in ID.items():al(OBJ+Y[i],V(a+'.glb'))
    ph();[g() for g in(kayman,kaplumbaga,fil,kabuk)];[os.remove(V(a+'.glb')) for a in ID];print('HAZIR',sum(os.path.getsize(os.path.join(d,x)) for d,_,F in os.walk('varlik') for x in F)//10**6,'MB')
