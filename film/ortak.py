# Ortak araçlar: malzeme, sis, su, zemin, bitki, hayvan gövdeleri, kare çizimi. 1 birim = 1 m, 24 kare/sn.
import bpy,math,os,time,glob,numpy as np
from mathutils import Matrix,Vector,Euler
FPS=24;PI=math.pi;V=lambda a:os.path.abspath('varlik/'+a)
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def ss(a,b,t):x=np.clip((np.asarray(t,float)-a)/(b-a),0,1);return x*x*x*(x*(6*x-15)+10)
lerp=lambda a,b,u:np.asarray(a,float)+(np.asarray(b,float)-np.asarray(a,float))*u
def kur(olcek,ornek):
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;R=sc.render;R.engine='CYCLES';R.resolution_x,R.resolution_y=1920,1080;R.resolution_percentage=olcek;R.fps=FPS;R.use_motion_blur=True;R.motion_blur_shutter=.5;R.use_persistent_data=True;R.image_settings.file_format='PNG';R.image_settings.compression=30
    c=sc.cycles;c.device='CPU';c.samples=ornek;c.use_adaptive_sampling=True;c.adaptive_threshold=.035;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6;c.diffuse_bounces=2;c.glossy_bounces=3;c.transmission_bounces=4;c.transparent_max_bounces=12;c.sample_clamp_indirect=5;c.caustics_reflective=c.caustics_refractive=False
    if os.environ.get('KART'): # ekran kartı (Colab): OptiX, olmazsa CUDA
        p=bpy.context.preferences.addons['cycles'].preferences
        for tip in('OPTIX','CUDA'):
            try:p.compute_device_type=tip;p.refresh_devices()
            except Exception as e:print(tip,e);continue
            D=[d for d in p.devices if d.type==tip]
            if D:
                for d in p.devices:d.use=d in D
                c.device='GPU';c.denoising_use_gpu=True;print('KARE kart',tip,[d.name for d in D],flush=True);break
        else:print('KARE kart YOK, işlemciyle çizilecek',flush=True)
    sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';return sc
def hafif(d=1,m=3):c=bpy.context.scene.cycles;c.max_bounces=m;c.diffuse_bounces=d;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=10
class N: # düğüm yazmayı kısaltır
    def __init__(s,ad,mt=None):
        s.m=mt or bpy.data.materials.new(ad)
        if not mt:s.m.use_nodes=True
        s.t=s.m.node_tree;s.b=next((x for x in s.t.nodes if x.type=='BSDF_PRINCIPLED'),None)
    def __call__(s,tip,g={},**o):
        n=s.t.nodes.new('ShaderNode'+tip)
        for k,v in o.items():setattr(n,k,v)
        for k,v in g.items():s.koy(n,k,v)
        return n
    def koy(s,n,k,v):
        if hasattr(v,'is_output'):s.t.links.new(v,n.inputs[k])
        else:n.inputs[k].default_value=(*v,1) if isinstance(v,tuple) and len(v)==3 and len(n.inputs[k].default_value)==4 else v
    def bag(s,**k):
        for a,v in k.items():s.koy(s.b,a.replace('_',' '),v)
        return s.m
    def mt(s,op,a,b=0.,c=False):return s('Math',{0:a,1:b},operation=op,use_clamp=c).outputs[0]
    def obj(s):return s('TexCoord').outputs['Object']
    def dun(s):return s('NewGeometry').outputs['Position']
    def gur(s,o,d=5.,v=None,**k):return s('TexNoise',{'Vector':v if v is not None else s.obj(),'Scale':o,'Detail':d,**k}).outputs[0]
    def mix(s,f,a,b,**k):
        n=s('Mix',data_type='RGBA',**k)
        for i,v in((0,f),(6,a),(7,b)):
            if hasattr(v,'is_output'):s.t.links.new(v,n.inputs[i])
            else:n.inputs[i].default_value=v if i==0 else(*v,1)
        return n.outputs[2]
    def ara(s,f,a,b,c=0.,d=1.):return s('MapRange',{0:f,1:a,2:b,3:c,4:d}).outputs[0]
    def kab(s,h,g,m,**k):return s('Bump',{'Height':h,'Strength':g,'Distance':m,**k}).outputs[0]
    def res(s,p,veri=False,vec=None,**k):
        im=bpy.data.images.load(V(p),check_existing=True)
        if veri:im.colorspace_settings.name='Non-Color'
        n=s('TexImage',image=im,**k)
        if vec is not None:s.koy(n,'Vector',vec)
        return n.outputs[0]
    def oz(s,ad):return s('Attribute',attribute_name=ad)
def duz(ad,renk,rg=.5,**k):n=N(ad);return n.bag(Base_Color=renk,Roughness=rg,**k)
# --- nesne ---
def ag(ad,v,f,mts=(),uv=None,mi=None,yer=None):
    v=np.asarray(v,np.float32);f=np.asarray(f,np.int32);me=bpy.data.meshes.new(ad);n,k=len(f),f.shape[1];me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(n*k);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(0,n*k,k,dtype=np.int32));me.polygons.foreach_set('use_smooth',np.ones(n,bool))
    if uv is not None:me.uv_layers.new(name='UVMap').data.foreach_set('uv',np.asarray(uv,np.float32).ravel())
    if mi is not None:me.polygons.foreach_set('material_index',np.asarray(mi,np.int32))
    for m in mts:me.materials.append(m)
    me.update(calc_edges=True);o=bpy.data.objects.new(ad,me);bpy.context.scene.collection.objects.link(o)
    if yer:o.location=yer
    return o
def oznitelik(o,ad,d,tip='FLOAT'):a=o.data.attributes.new(ad,tip,'POINT');a.data.foreach_set('value' if tip=='FLOAT' else 'vector',np.asarray(d,np.float32).ravel())
DYN,HAR=[],[] # biçim değiştirenler (o, t→köşeler), yer değiştirenler (o, t→matris)
def dyn(o,fn):
    o.shape_key_add(name='a');k=o.shape_key_add(name='b');d=k.driver_add('value').driver;d.type='SCRIPTED';d.expression='0.5';o['_']=0;DYN.append((o,fn,d));return o
def har(o,fn):o.rotation_mode='QUATERNION';HAR.append((o,fn));return o
def yon(p,a=0.,e=0.,r=0.,s=1.):return Matrix.LocRotScale(Vector(p),Euler((r,-e,a),'XYZ'),Vector((s,)*3)) # a: gidiş yönü, e: burun yukarı
def isik(tip,p,h,g,renk=(1,1,1),b=1.,by=None,**k):
    l=bpy.data.lights.new('l',tip);l.energy=g;l.color=renk
    if tip=='AREA':l.shape='RECTANGLE';l.size=b;l.size_y=by or b
    elif tip=='SUN':l.angle=b
    for a,v in k.items():setattr(l,a,v)
    o=bpy.data.objects.new('l',l);bpy.context.scene.collection.objects.link(o);o.matrix_world=Matrix.LocRotScale(Vector(p),(Vector(h)-Vector(p)).to_track_quat('-Z','Y'),None);return o
def gok(ad,don=0.,g=1.,renk=None):
    W=bpy.data.worlds.new('w');bpy.context.scene.world=W;W.use_nodes=True;n=N('',W);bg=W.node_tree.nodes['Background'];n.koy(bg,'Strength',g)
    if ad:
        vec=n('Mapping',{'Vector':n('TexCoord').outputs['Generated'],'Rotation':(0,0,don)}).outputs[0];n.koy(bg,'Color',n('TexEnvironment',{'Vector':vec},image=bpy.data.images.load(V(f'ph/{ad}.hdr'))).outputs[0])
    else:n.koy(bg,'Color',renk)
ACI=[]
def kamera(fn):
    fn=ACI[0] if ACI else fn # ikinci açı: aynı set, başka kamera
    cd=bpy.data.cameras.new('k');c=bpy.data.objects.new('k',cd);bpy.context.scene.collection.objects.link(c);bpy.context.scene.camera=c;cd.dof.use_dof=True;cd.clip_start=.01;cd.clip_end=400;cd.sensor_width=36
    def m(t):p,h=map(Vector,fn(t)[:2]);return Matrix.LocRotScale(p,(h-p).to_track_quat('-Z','Y'),None)
    har(c,m);c['k']=1;KAM.append((cd,fn))
KAM=[]
# --- sis: uzaklıkla rengi ortama karışan ışın; parçacıklı hacimden hızlı ve temiz ---
def sis(yog,koyu,acik,kos=None,parilti=0.,hepsi=True):
    T=[]
    for m in list(bpy.data.materials):
        if not m.use_nodes or m.get('sis'):continue
        out=next((x for x in m.node_tree.nodes if x.type=='OUTPUT_MATERIAL'),None)
        if not out or not out.inputs[0].links:continue
        n=N('',m);yz=out.inputs[0].links[0].from_socket;d=n('CameraData').outputs['View Distance'];ez=n.mt('MULTIPLY',n('SeparateXYZ',{0:n('NewGeometry').outputs['Incoming']}).outputs[2],-1.);renk=n.mix(n.ara(ez,-.35,.75),koyu,acik)
        if parilti: # suyun altına düşen dalgalı ışık
            q=n('VectorMath',{0:n.dun(),1:n('CombineXYZ',{2:0.}).outputs[0]},operation='ADD').outputs[0];kz=n('Value');T.append(kz.outputs[0]);q=n('VectorMath',{0:q,1:n('CombineXYZ',{2:kz.outputs[0]}).outputs[0]},operation='ADD').outputs[0];w=n('TexVoronoi',{'Vector':n('VectorMath',{0:q,1:n('VectorMath',{0:n('TexNoise',{'Vector':q,'Scale':1.3,'Detail':1.}).outputs[1],3:.7},operation='SCALE').outputs[0]},operation='ADD').outputs[0],'Scale':1.5});u=n('SeparateXYZ',{0:n('NewGeometry').outputs['Normal']}).outputs[2];g=n.mt('MULTIPLY',n.mt('POWER',w.outputs[0],3.),n.mt('MAXIMUM',u,0.));yz=n('AddShader',{0:yz,1:n('Emission',{'Color':acik,'Strength':n.mt('MULTIPLY',g,parilti)}).outputs[0]}).outputs[0]
        f=n.mt('MULTIPLY',n.mt('SUBTRACT',1.,n.mt('EXPONENT',n.mt('MULTIPLY',d,-yog))),n('LightPath').outputs['Is Camera Ray']);mx=n('MixShader',{0:f,1:yz,2:n('Emission',{'Color':renk,'Strength':1.}).outputs[0]});n.t.links.new(mx.outputs[0],out.inputs[0]);m['sis']=1
    return T
ZAMAN=[] # (düğüm girişi, hız): zamanla akan gürültüler
# --- zemin, su, bitki ---
_r=np.random.RandomState(4);_K=[(2*PI/L*np.array([math.cos(a),math.sin(a)]),p,L) for L in np.geomspace(.35,14,26) for a,p in[(_r.uniform(0,2*PI),_r.uniform(0,2*PI))]]
def puruz(x,y):return sum(L*.0125*np.sin(k[0]*x+k[1]*y+p) for k,p,L in _K)
KARSI=[1]
def kiyi(x,y):
    y0=y+.35*np.sin(x*.45+1)+.18*np.sin(x*1.3);z=np.where(y0>0,.16*y0,.15*y0-.055*y0*y0);z=np.maximum(z,-3.2);u=ss(-22,-34,y)*KARSI[0];z=z if KARSI[0] else np.where(y<-3,np.minimum(z,-1.2),z);return z*(1-u)+(1.6+.05*(-34-y))*u+puruz(x,y)*np.where(y0>0,1.,.7)
def izgara(X,Y,fz):
    x,y=np.meshgrid(X,Y,indexing='ij');n,m=x.shape;i=np.arange(n*m).reshape(n,m);f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);return np.c_[x.ravel(),y.ravel(),fz(x,y).ravel()],f
sik=lambda c,a,b,n,k=2.4:np.unique(np.r_[c-(c-a)*np.sinh(np.linspace(k,0,n//2))/math.sinh(k),c+(b-c)*np.sinh(np.linspace(0,k,n//2))/math.sinh(k)])
def toprak(fz,X,Y,doku,o=.5,ton=(1,1,1),islak=True,kab=.03,kutu=False): # kutu: dik duvarda doku uzamaz
    v,f=izgara(X,Y,fz);n=N('toprak');q=n('Mapping',{'Vector':n.dun(),'Scale':(o,)*3}).outputs[0];g=n.gur(.7,3,n.dun());B=dict(projection='BOX',projection_blend=.25) if kutu else {};c=n.mix(1.,n.mix(n.ara(g,.35,.65),n.res(f'ph/{doku}_Diffuse.jpg',vec=q,**B),n.res(f'ph/{doku}_Diffuse.jpg',vec=n('Mapping',{'Vector':n.dun(),'Scale':(o*.37,)*3,'Rotation':(0,0,1.1)}).outputs[0],**B)),ton,blend_type='MULTIPLY');r=n.res(f'ph/{doku}_Rough.jpg',True,q,**B)
    if islak:w=n.ara(n.mt('ADD',n('SeparateXYZ',{0:n.dun()}).outputs[2],n.mt('MULTIPLY',g,.12)),.3,.04);c=n.mix(w,c,n.mix(1.,c,(.42,.38,.34),blend_type='MULTIPLY'));r=n.mix(w,r,(.16,.16,.16))
    nm=n('NormalMap',{'Color':n.res(f'ph/{doku}_nor_gl.jpg',True,q),'Strength':1.}).outputs[0] if not kutu else None;n.bag(Base_Color=c,Roughness=r,Specular_IOR_Level=.2,Normal=n.kab(n.gur(9,8,n.dun()),.35,kab,**({'Normal':nm} if nm else {})));return ag('toprak',v,f,[n.m])
def su(X,Y,fn=None,renk=(.05,.034,.014),dal=.018):
    v,f=izgara(X,Y,lambda x,y:0*x);n=N('su');p=n.dun();a=n('TexNoise',{'Vector':p,'Scale':1.1,'Detail':3.,'W':0.},noise_dimensions='4D');b=n('TexNoise',{'Vector':n('Mapping',{'Vector':p,'Scale':(1,2.2,1)}).outputs[0],'Scale':5.,'Detail':3.,'W':0.},noise_dimensions='4D');ZAMAN.extend([(a.inputs['W'],.22),(b.inputs['W'],.5)]);h=n.mt('ADD',a.outputs[0],n.mt('MULTIPLY',b.outputs[0],.16));kp=n.oz('kopuk').outputs['Fac'];kp=n.mt('MULTIPLY',kp,n.ara(n.gur(13,9,p),.44,.66),True)
    n.bag(Base_Color=n.mix(kp,n.mix(n.ara(n.gur(.6,4,p),.3,.7),renk,tuple(c*1.5 for c in renk)),(.62,.58,.5)),Roughness=n.ara(kp,0,1,.035,.6),IOR=1.33,Specular_IOR_Level=.5,Normal=n.kab(h,.55,dal));o=ag('su',v,f,[n.m]);oznitelik(o,'kopuk',np.zeros(len(v)))
    if fn:
        def g(t):
            q=v.copy();h,k=fn(v[:,0],v[:,1],t);q[:,2]=h
            if abs(t-T0[0])<1e-6 or g.i:o.data.attributes['kopuk'].data.foreach_set('value',np.clip(k,0,1).astype(np.float32))
            return q
        g.i=True;dyn(o,g)
    return o
def halka(x,y,t,K): # K: (x,y,an,büyüklük) → yayılan su halkaları
    h=np.zeros_like(x)
    for a,b,t0,A in K:
        u=t-t0
        if u<=0:continue
        r=np.hypot(x-a,y-b);w=.22+.10*u;s=r-.75*u;h+=A*np.exp(-(s/w)**2)*np.cos(s*9)*math.exp(-u*.5)*min(1,u*4)/(1+r*.7)
    return h
_PH={}
def ph(ad):
    if ad in _PH:return _PH[ad]
    p=V(f'ph/{ad}/{ad}.gltf');L=[]
    if os.path.exists(p):
        e=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=p);Y=[o for o in bpy.data.objects if o not in e]
        for o in Y:
            if o.type=='MESH':
                bpy.context.view_layer.update();M=o.matrix_world.copy();M.translation=(0,0,0);o.data.transform(M);z=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',z);z=z.reshape(-1,3);k=z[z[:,2]<z[:,2].min()+.1*np.ptp(z[:,2])].mean(0);o.data.transform(Matrix.Translation((-k[0],-k[1],-z[:,2].min())));L.append(o.data)
        for o in Y:bpy.data.objects.remove(o)
    else:print('MODEL YOK',ad,flush=True)
    _PH[ad]=L;return L
def dik(ad,p,a=0.,s=1.,i=0,eg=(0,0)):
    L=ph(ad)
    if not L:return
    o=bpy.data.objects.new(ad,L[i%len(L)]);bpy.context.scene.collection.objects.link(o);o.location=p;o.rotation_euler=(eg[0],eg[1],a);o.scale=(s,)*3;return o
def sac(ads,n,x,y,fz,s=(.8,1.3),tohum=0,zmin=.04,kac=lambda x,y:False,gom=.03):
    r=np.random.RandomState(tohum);k=0;d=0
    while k<n and d<n*30:
        d+=1;a,b=r.uniform(*x),r.uniform(*y);z=float(fz(np.array(a),np.array(b)))
        if z<zmin or kac(a,b):continue
        dik(ads[r.randint(len(ads))],(a,b,z-gom),r.uniform(0,2*PI),r.uniform(*s),r.randint(9),(r.normal(0,.06),r.normal(0,.06)));k+=1
# --- parçacık: damla, toz, tortu ---
_I=(1+5**.5)/2;_iv=np.array([(-1,_I,0),(1,_I,0),(-1,-_I,0),(1,-_I,0),(0,-1,_I),(0,1,_I),(0,-1,-_I),(0,1,-_I),(_I,0,-1),(_I,0,1),(-_I,0,-1),(-_I,0,1)])/math.hypot(1,_I);_if=np.array([(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)])
def tane(ad,yer,r,mt): # yer(t) → merkezler
    n=len(r);r=np.asarray(r)[:,None,None];f=(_if[None]+np.arange(n)[:,None,None]*12).reshape(-1,3);g=lambda t:(yer(t)[:,None]+_iv[None]*r).reshape(-1,3);return dyn(ag(ad,g(0),f,[mt]),g)
def damla(n,p,yay,hiz,acil,an,sur,tohum=0,r=(.004,.02),g=9.81,taban=-.06): # p'den fışkıran damlalar
    R=np.random.RandomState(tohum);a=R.uniform(0,2*PI,n);e=np.radians(R.uniform(*acil,n));v=R.uniform(.25,1,n)**.8*hiz;t0=an+R.uniform(0,1,n)**1.6*sur;q=np.c_[p[0]+R.normal(0,yay,n),p[1]+R.normal(0,yay,n),np.full(n,taban)];w=np.c_[np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)]*v[:,None]
    def y(t):
        u=np.maximum(t-t0,0)[:,None];c=q+w*u*(1-.12*np.minimum(u,2))+np.array([0,0,-.5*g])*u*u;s=c[:,2]<taban;c[s,2]=taban;return c
    return y,R.uniform(0,1,n)**3*(r[1]-r[0])+r[0]
def damlamt():return duz('damla',(.85,.83,.78),.08,Transmission_Weight=.75,IOR=1.33)
def tortu(n,kutu,mt,tohum=1,r=(.0015,.006),ak=(.05,.02,.015)):
    R=np.random.RandomState(tohum);lo,hi=map(np.array,kutu);c=R.uniform(lo,hi,(n,3));f=R.uniform(0,6.28,(n,3));return tane('tortu',lambda t:c+np.array(ak)*t+.03*np.sin(f+t*.7),R.uniform(*r,n),mt)
# --- dev kayman (Purussaurus): kara kayman taraması omurga boyunca yeniden dizilir ---
def dismt():
    n=N('dis');y=n.oz('boyun').outputs['Fac'];g=n('TexNoise',{'Vector':n('Mapping',{'Vector':n('UVMap').outputs[0],'Scale':(26,1.5,1)}).outputs[0],'Scale':1.,'Detail':5.}).outputs[0]
    c=n.mix(n.ara(y,.10,.62),(.20,.145,.075),(.66,.58,.40));c=n.mix(n.ara(g,.45,.75,0,.5),c,(.27,.17,.08));c=n.mix(n.ara(y,.075,.10),(.16,.145,.085),c);return n.bag(Base_Color=c,Roughness=n.ara(g,.3,.7,.16,.36),Subsurface_Weight=.12,Subsurface_Scale=.01,Coat_Weight=.4,Coat_Roughness=.06,Normal=n.kab(g,.35,.002))
def disler(S,a,b,ust,alt,men,ns=16,nr=14):
    """Çene kenarına oturan iri, konik, geriye kıvrık dişler; tarama uzayında (S,a,b) kurulur, çeneyle birlikte döner."""
    hs,hb=men;r=np.random.RandomState(4);V_=[[] for _ in range(6)];Fs=[];Us=[];k=0;UZ=[.62,.74,.86,1.0,.80,.58,.62,.80,.92,.88,.74,.64,.60,.55,.50,.46,.42]
    for tur,w,u in(('ust',ust,-math.radians(23)*.98),('alt',alt,math.radians(4))): # u: kapalı ağza döndürme
        ca,sa=math.cos(u),math.sin(u);x,y=S-hs,b-hb;X=x*ca+y*sa;Y=-x*sa+y*ca;m=(w>.97)&(x<0);X,Y,A_=X[m],Y[m],a[m];x0=X.min();yon_=-1 if tur=='ust' else 1
        for yan in(-1,1):
            for i,z in enumerate(UZ):
                xs=x0*(1-.045-.79*(i/16)**1.0)+r.normal(0,.6);q=(np.abs(X-xs)<2.6)&(A_*yan>0)
                if q.sum()<8 or i>(12 if tur=='alt' else 13):continue
                e=A_[q]*yan;h=Y[q]*yon_;j=np.argmax(e*.62+h*.78);e0=e[j]-(3.3 if tur=='ust' else 4.0);yk=(np.abs(e-e0)<2.2)&(h>h[j]-6);yh=np.median(h[yk]) if yk.sum()>3 else h[j]-1.;yer=np.array([xs,yan*e0,yon_*(min(yh,h[j])-.6)])
                bo=12.4*z*(1 if tur=='ust' else .92)*r.uniform(.93,1.05);yr=bo*.235;t=np.r_[-.17,-.10,-.04,.03,.09,np.linspace(.13,1,nr-5)];p=np.linspace(0,2*PI,ns,endpoint=False);T,P=np.meshgrid(t,p,indexing='ij')
                R=yr*np.where(T<.10,np.interp(T,[-.17,-.10,-.04,.03,.09],[.55,1.12,1.24,1.16,1.0]),(1-np.clip(T,0,1)**1.55)**.86)+.02;egik=.17*np.clip(T,0,1)**2*bo;dx=R*np.cos(P)*1.08+egik+T*bo*r.normal(-.05,.05);dy=R*np.sin(P)*.92+yan*(.10*T*bo-.13*np.clip(T,0,1)**2*bo)*(1 if tur=='ust' else .4);dz=yon_*T*bo
                G=np.stack([yer[0]+dx,yer[1]+dy,yer[2]+dz],-1).reshape(-1,3);xx=G[:,0]*ca-G[:,2]*sa+hs;yy=G[:,0]*sa+G[:,2]*ca+hb;n=len(G)
                for l,v in zip(V_,(xx,G[:,1],yy,np.full(n,float(tur=='ust')),np.full(n,float(tur=='alt')),T.ravel().clip(0,1))):l.append(v)
                c=np.arange(ns);d_=(c+1)%ns
                for y_ in range(nr-1):
                    A,B,C,D=y_*ns+c,y_*ns+d_,(y_+1)*ns+d_,(y_+1)*ns+c;f=np.r_[np.c_[A,B,C],np.c_[A,C,D]]
                    if yon_>0:pass
                    else:f=f[:,::-1]
                    Fs.append(f+k);Us.append(np.stack([(f%ns)/ns,(f//ns)/nr],-1))
                k+=n
    return tuple(np.concatenate(v).astype(np.float32) for v in V_[:5])+(np.concatenate(Fs),np.concatenate(Us).astype(np.float32),np.concatenate(V_[5]))
KG=(26362,26233) # taramada göz köşeleri
def gozler(S,a,b,ust,alt,L): # göz küresi: kutbu dışa bakar, üst çeneyle birlikte döner; uv = iris düzlemi
    r=.0040*L;n,m=22,14;V_=[[] for _ in range(5)];Fs=[];Us=[]
    for i,j in enumerate(KG):
        y=np.sign(a[j]);q=np.array([-.34,.86*y,.38]);q/=np.linalg.norm(q);e1=np.cross([0,0,1.],q);e1/=np.linalg.norm(e1);e2=np.cross(q,e1);h,p=np.meshgrid(np.linspace(0,PI,m),np.linspace(0,2*PI,n,endpoint=False),indexing='ij');h=h.ravel();p=p.ravel();u,w=np.sin(h)*np.cos(p),np.sin(h)*np.sin(p)
        G=np.array([S[j],a[j],b[j]])-q*r*.18+r*(u[:,None]*e1+w[:,None]*e2+np.cos(h)[:,None]*q);c=np.arange(n);f=np.concatenate([np.r_[np.c_[k*n+c,(k+1)*n+c,(k+1)*n+(c+1)%n],np.c_[k*n+c,(k+1)*n+(c+1)%n,k*n+(c+1)%n]] for k in range(m-1)]);U=np.where((h<PI/2)[:,None],np.c_[u,w]*.5+.5,1.)
        for l,v in zip(V_,(G[:,0],G[:,1],G[:,2],np.ones(n*m),np.zeros(n*m))):l.append(v.astype(np.float32))
        Fs.append(f+i*n*m);Us.append(U[f])
    return tuple(np.concatenate(v) for v in V_)+(np.concatenate(Fs),np.concatenate(Us).astype(np.float32))
def gozmt(): # kehribar iris, dikey yarık
    n=N('goz_');u=n('SeparateXYZ',{0:n('VectorMath',{0:n('UVMap').outputs[0],1:(.5,.5,0)},operation='SUBTRACT').outputs[0]});x=n.mt('ABSOLUTE',u.outputs[0]);y=u.outputs[1];r=n.mt('SQRT',n.mt('ADD',n.mt('MULTIPLY',x,x),n.mt('MULTIPLY',y,y)));g=n('TexNoise',{'Vector':n('UVMap').outputs[0],'Scale':34.,'Detail':4.}).outputs[0]
    c=n.mix(n.ara(g,.3,.7),(.62,.33,.03),(.95,.68,.14));c=n.mix(n.ara(r,.30,.40),c,(.035,.028,.016));c=n.mix(n.ara(n.mt('ADD',n.mt('MULTIPLY',x,5.6),n.mt('MULTIPLY',n.mt('MULTIPLY',y,y),8.)),.40,.52),(.002,.002,.002),c);return n.bag(Base_Color=c,Roughness=.06,Coat_Weight=1.,Coat_Roughness=.02,Specular_IOR_Level=.8)
class Kayman:
    def __init__(s,boy=10.,bas=1.24,ad='kayman',kuru=0.):
        s.kuru=kuru
        d=np.load(V('kayman.npz'));v,P=d['v'],d['P'];n=len(v);ix=np.empty(n,np.int32);p2=(P*P).sum(1)
        for i in range(0,n,30000):q=v[i:i+30000];ix[i:i+30000]=np.argmin(p2[None]-2*q@P.T,1)
        T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];Nn=np.c_[-T[:,1],T[:,0],0*T[:,0]];Nn/=np.linalg.norm(Nn,axis=1)[:,None];B=np.cross(T,Nn);A=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=v-P[ix];S=A[ix]+(q*T[ix]).sum(1);a=(q*Nn[ix]).sum(1);b=(q*B[ix]).sum(1);L=A[-1]
        hm=d['men'];i=np.argmin(np.abs(P[:,0]-hm[0]));s.men=(A[i],hm[2]-P[i,2]);k=boy/L;w=np.linspace(-.05*L,1.05*L,3000);kat=1+(bas-1)*ss(.30*L,.17*L,w);I=np.r_[0,np.cumsum((kat[1:]+kat[:-1])/2*np.diff(w))];I-=np.interp(0,w,I);s.kat=lambda x:np.interp(x,w,kat)
        s.disler=disler(S,a,b,d['ust'],d['alt'],s.men);n0=len(S);G_=gozler(S,a,b,d['ust'],d['alt'],L)
        # ağız içi: üst çenenin altı, alt çenenin üstü ve aradaki zar; boğaza doğru kararır
        f0=d['f'];fn=np.cross(v[f0[:,1]]-v[f0[:,0]],v[f0[:,2]]-v[f0[:,0]]);vn=np.stack([sum(np.bincount(f0[:,q],fn[:,l],n0) for q in range(3)) for l in range(3)],1);vn/=np.linalg.norm(vn,axis=1)[:,None]+1e-9;nb=(vn*B[ix]).sum(1);hs=s.men[0];on=S<1.04*hs;bi=(S/hs*40).clip(0,41).astype(int);gen=np.array([np.quantile(np.abs(a[bi==q]),.97) if (bi==q).sum()>9 else 1. for q in range(42)])[bi];ic_=on*np.clip(np.maximum(d['ust']*np.clip((-nb-.15)/.3,0,1),d['alt']*np.clip((nb-.15)/.3,0,1)),0,1);ara_=(S<1.12*hs)*(S>.40*hs)*np.clip((-(vn*T[ix]).sum(1)-.12)/.25,0,1)*((d['ust']<.97)&(d['alt']<.97));ic_=np.maximum(ic_*np.clip((.97*gen-np.abs(a))/(.10*gen),0,1),ara_)
        S,a,b,ust_,alt_,F_,U_,M_=(np.concatenate([x,g,y]) for x,g,y in zip((S,a,b,d['ust'],d['alt'],d['f'],d['u'],d['m']),(*G_[:5],G_[5]+n0,G_[6],np.full(len(G_[5]),d['m'].max()+1)),(*s.disler[:5],s.disler[5]+n0+len(G_[0]),s.disler[6],np.full(len(s.disler[5]),d['m'].max()+2))));s.S,s.a,s.b,s.ust,s.alt,s.k,s.L=S,a,b,ust_,alt_,k,L;s.IS=lambda x:np.interp(x,w,I)*k;s.LS=s.IS(L)
        s.o=ag(ad,v if len(v)==len(S) else s.poz(),F_.astype(np.int32),[s.mt(j) for j in range(d['m'].max()+1)]+[gozmt(),dismt()],U_,M_.astype(np.int32));h=S<.1*L;bn=np.zeros(len(S));bn[-len(s.disler[7]):]=s.disler[7];oznitelik(s.o,'boyun',bn);qi=np.zeros(len(S));qi[:n0]=ic_;oznitelik(s.o,'agizici',qi);oznitelik(s.o,'bogaz',ss(.30*hs,.92*hs,S));s.tepe=float((s.poz()[h,2]).max())
    def mt(s,j):
        n=N(f'kayman{j}');c=n.res(f'kayman{j}.png');g=n.gur(1.6,6);c=n.mix(1.,n('HueSaturation',{'Color':c,'Saturation':.78,'Value':.50}).outputs[0],n.mix(n.ara(g,.35,.68),(.62,.66,.52),(1.,.97,.86)),blend_type='MULTIPLY');et=n.mix(n.oz('bogaz').outputs['Fac'],n.mix(n.ara(n.gur(9,6),.35,.65),(.40,.235,.165),(.52,.33,.22)),(.010,.004,.003));c=n.mix(n.oz('agizici').outputs['Fac'],c,et);return n.bag(Base_Color=c,Roughness=n.ara(n.gur(14,5),.3,.7,.2+.22*s.kuru,.48+.2*s.kuru),Specular_IOR_Level=.5-.38*s.kuru,Coat_Weight=.22*(1-s.kuru),Coat_Roughness=.14,Normal=n.kab(n.gur(55,6),.3,.012))
    def poz(s,agiz=0.,dal=.0,faz=0.,lam=.9,don=0.,bas=0.,kuy=0.): # agiz 0 kapalı, 1 taramadaki kadar açık; dal: kuyruk salınımı (m)
        hs,hb=s.men;x,b=s.S-hs,s.b-hb;u=math.radians(23)*(agiz-1)*.98 if agiz<1 else math.radians(11)*(agiz-1);l=math.radians(-4)*(1-agiz) if agiz<1 else math.radians(9)*(agiz-1)
        aci=s.ust*u-s.alt*l;ca,sa=np.cos(aci),np.sin(aci);X=x*ca+b*sa+hs;Bb=-x*sa+b*ca+hb # burun -x yönünde: + açı üst çeneyi kaldırır
        kt=s.kat(X)*s.k;Sm=s.IS(X);W=np.linspace(-.6,s.LS+.6,500);q=np.clip(W/s.LS,0,1.2);y=dal*(.04+.96*q**1.7)*np.sin(2*PI*q/lam-faz)+don*q**1.6;z=bas*ss(.28,0,q)*(.28-q)*s.LS+kuy*q**1.5;dy=np.gradient(y,W);dz=np.gradient(z,W);c=1/np.sqrt(1+dy**2+dz**2);xx=-np.r_[0,np.cumsum((c[1:]+c[:-1])/2*np.diff(W))];xx-=np.interp(0,W,xx)
        F=np.c_[c,-dy*c,-dz*c];Lf=np.c_[-F[:,1],F[:,0],0*c];Lf/=np.linalg.norm(Lf,axis=1)[:,None];U=np.cross(F,Lf);g=lambda M:np.c_[tuple(np.interp(Sm,W,M[:,i]) for i in range(3))];return g(np.c_[xx,y,z])+g(Lf)*(-s.a*kt)[:,None]+g(U)*(Bb*kt)[:,None]
class Kaplumbaga:
    def __init__(s,boy=1.9,yara=False):
        d=np.load(V('kaplumbaga.npz'));K=d['K'];K=np.stack([-K[...,1],K[...,0],K[...,2]],-1);k=boy/np.ptp(K[0,:,0]);K=(K-np.array([(K[0,:,0].min()+K[0,:,0].max())/2,(K[0,:,1].min()+K[0,:,1].max())/2,K[0,:,2].min()]))*k;_w=np.exp(-(np.arange(-7,8)/2.6)**2);K=sum(w*np.roll(K,int(j),0) for w,j in zip(_w/_w.sum(),range(-7,8)));s.K=K;s.n=len(K);s.yuk=float(K[0,:,2].max())
        if yara: # iyileşmiş ısırık: arkadan küre biçiminde eksik
            c=np.array([-.36*boy,-.27*boy,.13*boy]);R=.21*boy;q=K-c;r=np.linalg.norm(q,axis=-1,keepdims=True);s.K=np.where(r<R,c+q/np.maximum(r,1e-4)*R,K)
        s.o=ag('kaplumbaga',s.K[0],d['f'],[s.mt(j,int(d['m'].max())+1) for j in range(d['m'].max()+1)],d['u'],d['m'])
    def mt(s,j,m):
        n=N(f'kap{j}')
        if not os.path.exists(V(f'kap{j}.png')) or os.path.getsize(V(f'kap{j}.png'))<9000:return n.bag(Base_Color=(.02,.016,.01),Roughness=.06,Coat_Weight=1.)
        c=n('HueSaturation',{'Color':n.res(f'kap{j}.png'),'Saturation':.62,'Value':.50}).outputs[0];g=n.gur(3.2,8);up=n.ara(n('SeparateXYZ',{0:n('NewGeometry').outputs['Normal']}).outputs[2],.1,.9);yos=n.mt('MULTIPLY',n.ara(g,.46,.66),up);c=n.mix(1.,c,(1.,.74,.44),blend_type='MULTIPLY');c=n.mix(n.mt('MULTIPLY',yos,.75),c,(.055,.065,.02));return n.bag(Base_Color=c,Roughness=n.ara(g,.35,.65,.34,.62),Specular_IOR_Level=.14,Normal=n.kab(n.mt('ADD',n.gur(26,8),n.mt('MULTIPLY',g,.7)),.45,.012))
    def poz(s,f): # f: döngü sayısı (kesintisiz)
        u=(f%1)*s.n;i=int(u)%s.n;return s.K[i]*(1-(u-int(u)))+s.K[(i+1)%s.n]*(u-int(u))
def kabukfosil(toz=0.):
    d=np.load(V('kabuk.npz'));n=N('fosil');r=n.oz('renk').outputs['Vector'];k=n.oz('kirik').outputs['Fac'];lum=n('RGBToBW',{0:r}).outputs[0];g=n.gur(2.3,8);c=n.mix(n.ara(n.mt('ADD',lum,n.mt('MULTIPLY',g,.35)),.2,.75),(.10,.058,.03),(.44,.31,.19));c=n.mix(n.ara(n.gur(5,9),.52,.7),c,(.52,.44,.34));bz=n('VectorMath',{0:n.obj(),1:n('VectorMath',{0:n('TexNoise',{'Vector':n.obj(),'Scale':55.,'Detail':3.}).outputs[1],3:.016},operation='SCALE').outputs[0]},operation='ADD').outputs[0];gz=n.mt('ADD',n('TexVoronoi',{'Vector':bz,'Scale':185.}).outputs[0],n.mt('MULTIPLY',n.mt('SUBTRACT',n.gur(40,4),.5),1.5));ct=n.ara(n('TexVoronoi',{'Vector':n('VectorMath',{0:n.obj(),1:n('VectorMath',{0:n('TexNoise',{'Vector':n.obj(),'Scale':5.,'Detail':7.}).outputs[1],3:.22},operation='SCALE').outputs[0]},operation='ADD').outputs[0],'Scale':4.2},feature='DISTANCE_TO_EDGE').outputs[0],.0,.022);ct=n.mt('MAXIMUM',ct,n.ara(n.gur(1.7,3),.44,.56));c=n.mix(ct,(.035,.02,.012),c);c=n.mix(1.,c,(1-.30*toz,1-.30*toz,1-.32*toz),blend_type='MULTIPLY');tz=n.mt('MULTIPLY',n.ara(n.mt('ADD',n('SeparateXYZ',{0:n.dun()}).outputs[2],n.mt('MULTIPLY',n.gur(5.5,9),.62)),.50,.38),toz);c=n.mix(tz,c,n.mix(n.gur(9,8),(.20,.135,.080),(.36,.25,.155)));kc=n.mix(n.ara(gz,.1,.5),(.09,.05,.028),(.60,.49,.36));iy=n('Value');n.iy=iy.outputs[0];ks=n.ara(n.gur(3.1,4),.3,.7,0,.55);il=n('MapRange',{0:n.mt('SUBTRACT',n.iy,ks),1:0.,2:.45,3:0.,4:1.}).outputs[0];kc=n.mix(il,kc,(.66,.55,.43))
    h=n.mt('ADD',n.mt('MULTIPLY',lum,.5),n.mt('ADD',n.mt('MULTIPLY',n.gur(38,8),.5),n.mt('ADD',n.mt('MULTIPLY',n.gur(210,6),.22),n.mt('MULTIPLY',ct,.45))));hk=n.mt('MULTIPLY',n.ara(gz,.05,.45),n.mt('SUBTRACT',1.,n.mt('MULTIPLY',il,.93)));n.bag(Base_Color=n.mix(k,c,kc),Roughness=n.ara(g,.3,.7,.5,.82),Normal=n.kab(hk,n.mt('MULTIPLY',k,.9),.008,Normal=n.kab(h,.55,.008)));o=ag('fosil',d['v'],d['f'],[n.m]);oznitelik(o,'renk',d['r'],'FLOAT_VECTOR');oznitelik(o,'kirik',d['k']);return o,d,iy
# --- çizim ---
T0=[0.]
def hazir(i):
    t=i/FPS;h=1/FPS;sc=bpy.context.scene;T0[0]=t
    for o,fn,d in DYN:
        kb=o.data.shape_keys.key_blocks;a,b=fn(t-h),fn(t+h);kb[0].data.foreach_set('co',a.astype(np.float32).ravel());kb[1].data.foreach_set('co',b.astype(np.float32).ravel());o.data.vertices.foreach_set('co',a.astype(np.float32).ravel());d.expression=f'(frame-{i-1})/2';o.data.update()
    for o,fn in HAR:
        o.animation_data_clear();q0=None
        for d in(-1,0,1):
            l,q,s=fn(t+d*h).decompose()
            if q0 and q0.dot(q)<0:q.negate()
            q0=q.copy();o.location,o.rotation_quaternion,o.scale=l,q,s
            for k in('location','rotation_quaternion','scale'):o.keyframe_insert(k,frame=i+d)
    for cd,fn in KAM:p,h_,mm,fs=fn(t)[:4];cd.lens=mm;cd.dof.focus_distance=fn(t)[4] if len(fn(t))>4 else (Vector(h_)-Vector(p)).length;cd.dof.aperture_fstop=fs
    for s_,v in ZAMAN:s_.default_value=t*v
    sc.frame_set(i)
def ciz(i,cik):
    sc=bpy.context.scene;z=time.time();hazir(i);sc.cycles.seed=i;sc.render.filepath=os.path.abspath(f'{cik}/{i:04d}.png');bpy.ops.render.render(write_still=True);print('KARE',i,round(time.time()-z,1),flush=True)
