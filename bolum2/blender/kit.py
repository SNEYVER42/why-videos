# Sahnelerin ortak parçaları: zamanla değişen malzeme, hayalet gövde, kuyruk bükme, omur zinciri, ayak izi, terazi ve kareye sonradan çizilen yazılar.
from sahne import *
import subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
_z=json.load(open('../zaman.json'));_k=json.load(open('../ses/zaman.json'));BAS={k:v[0] for k,v in _z.items()}
def an(ad,soz,n=1,yedek=None): # sözün sahne içindeki saniyesi
    L=[k[1]-BAS[ad] for k in _k if soz.lower() in k[0].lower() and BAS[ad]-.1<=k[1]<=BAS[ad]+SURE[ad]+.1]
    if len(L)<n and yedek is not None:return yedek
    if len(L)<n:raise SystemExit(f'{ad}: "{soz}" sözü bu sahnede yok')
    return L[n-1]
HER=[] # her karede çağrılır: fn(t)
def zd(n,fn):v=n('Value');HER.append(lambda t:setattr(v.outputs[0],'default_value',float(fn(t))));return v.outputs[0]
def gor(o,fn):
    for x in ([o] if hasattr(o,'data') else o):HER.append(lambda t,x=x:setattr(x,'hide_render',not fn(t)))
def isikd(l,fn):HER.append(lambda t:setattr(l.data,'energy',float(fn(t))));return l
def M(p=(0,0,0),r=(0,0,0),s=1.):return Matrix.LocRotScale(Vector(p),Euler(r,'XYZ'),Vector((s,)*3 if np.isscalar(s) else s))
def duzle(L):
    for x in L:
        if isinstance(x,(tuple,list)):yield from duzle(x)
        elif x is not None:yield x
def grup(fn,*o): # parçaları birlikte taşır
    e=bpy.data.objects.new('g',None);bpy.context.scene.collection.objects.link(e)
    for x in duzle(o):x.parent=e
    if callable(fn):har(e,fn)
    else:e.matrix_world=fn
    return e
ip=lambda t,*K:float(np.interp(t,[k[0] for k in K],[k[1] for k in K]))
yum=lambda a,b,t:float(ss(a,b,t))
# --- malzeme ---
def cikis(n,s):n.t.links.new(s,next(x for x in n.t.nodes if x.type=='OUTPUT_MATERIAL').inputs[0]);return n.m
def hayalet(ad,renk,g=1.6,us=2.,taban=.03,kat=.55,leke=None,ac=None,deri=None): # kenarı parlayan saydam gövde; leke: (merkez, yarıçap(t)) kırmızılık; ac(t): görünürlük; deri: 0 deri..1 saydam
    n=N(ad);f=n('LayerWeight',{'Blend':.5}).outputs['Facing'];k=n.mt('ADD',taban,n.mt('MULTIPLY',n.mt('POWER',f,us),kat));c=renk
    if leke:u=n('VectorMath',{0:n.obj(),1:tuple(leke[0])},operation='DISTANCE').outputs['Value'];y=n.mt('SUBTRACT',zd(n,leke[1]),n.mt('ADD',u,n.mt('MULTIPLY',n.gur(5.,4.),.35)));y=n.ara(y,-.25,.2);c=n.mix(y,renk,(1.,.07,.03));k=n.mt('ADD',k,n.mt('MULTIPLY',y,.045),True)
    if ac:k=n.mt('MULTIPLY',k,zd(n,ac))
    s=n('MixShader',{0:k,1:n('BsdfTransparent').outputs[0],2:n('Emission',{'Color':c,'Strength':g}).outputs[0]}).outputs[0]
    if deri:
        g_=n.gur(3.,8.);n.bag(Base_Color=n.mix(n.ara(g_,.35,.65),(.10,.075,.045),(.23,.17,.10)),Roughness=.7,Normal=n.kab(n.gur(38.,6.),.5,.02));s=n('MixShader',{0:zd(n,deri),1:n.b.outputs[0],2:s}).outputs[0]
    return cikis(n,s)
def tel(ad,renk,g=2.5,kal=.0022,ic=.02): # tel kafes
    n=N(ad);w=n('Wireframe',{'Size':kal}).outputs[0];return cikis(n,n('MixShader',{0:n.mt('ADD',ic,n.mt('MULTIPLY',w,.9)),1:n('BsdfTransparent').outputs[0],2:n('Emission',{'Color':renk,'Strength':g}).outputs[0]}).outputs[0])
def kil(ad,renk,rg=.6):n=N(ad);return n.bag(Base_Color=renk,Roughness=rg,Normal=n.kab(n.gur(30.,5.),.25,.006))
def ten():n=N('ten');g=n.gur(14.,6.);return n.bag(Base_Color=n.mix(n.ara(g,.35,.65),(.50,.29,.19),(.58,.36,.25)),Roughness=.5,Subsurface_Weight=.15,Subsurface_Scale=.01,Normal=n.kab(n.gur(220.,4.),.2,.0008))
def alci():n=N('alci');g=n.gur(9.,8.);return n.bag(Base_Color=n.mix(n.ara(g,.3,.7),(.62,.58,.50),(.80,.77,.70)),Roughness=.85,Normal=n.kab(n.gur(45.,8.),.6,.01))
def ahsap(a=(.16,.085,.04),b=(.07,.035,.016)):n=N('ahsap');g=n.gur(2.,7.,n('Mapping',{'Vector':n.obj(),'Scale':(1.,9.,9.)}).outputs[0]);return n.bag(Base_Color=n.mix(n.ara(g,.35,.65),a,b),Roughness=.45,Normal=n.kab(g,.2,.004))
def metal(renk=(.35,.36,.38),rg=.3):return duz('metal',renk,rg,Metallic=1.)
def boynuz():n=N('boynuz');g=n.gur(3.,7.,n('Mapping',{'Vector':n.obj(),'Scale':(1.,14.,14.)}).outputs[0]);return n.bag(Base_Color=n.mix(n.ara(g,.35,.65),(.09,.05,.025),(.30,.19,.10)),Roughness=.33,Normal=n.kab(g,.4,.004))
# --- biçim ---
def tup(P,r,mt,k=14):
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;a=np.array([0,0,1.]) if abs(T[0][2])<.9 else np.array([1.,0,0]);U=[]
    for q in T:a=a-q*(a@q);a/=np.linalg.norm(a)+1e-9;U.append(a.copy())
    U=np.array(U);W=np.cross(T,U);r=np.broadcast_to(r,len(P));t=np.arange(k)*2*PI/k;v=(P[:,None]+r[:,None,None]*(np.cos(t)[None,:,None]*U[:,None]+np.sin(t)[None,:,None]*W[:,None])).reshape(-1,3);n=len(P);f=[[i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j] for i in range(n-1) for j in range(k)];v=np.vstack([v,P[0],P[-1]]);m=n*k;f+=[[m,(j+1)%k,j,m] for j in range(k)]+[[m+1,(n-1)*k+j,(n-1)*k+(j+1)%k,m+1] for j in range(k)]
    f=[q for a_ in f for q in ([a_[:3]] if a_[0]==a_[3] else [[a_[0],a_[1],a_[2]],[a_[0],a_[2],a_[3]]])];return ag('tup',v,f,[mt])
def torna(R,Z,mt,k=64):
    n=len(R);t=np.arange(k)*2*PI/k;v=np.stack([np.outer(R,np.cos(t)),np.outer(R,np.sin(t)),np.repeat(np.asarray(Z,float)[:,None],k,1)],-1).reshape(-1,3);return ag('torna',v,[[i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j] for i in range(n-1) for j in range(k)],[mt])
def kutu(m,h,mt,bev=.004):
    x=np.array([[a,b,c] for a in(-1,1) for b in(-1,1) for c in(-1,1)],float)*h;o=ag('kutu',x,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],[mt],yer=tuple(m));o.data.polygons.foreach_set('use_smooth',np.zeros(6,bool))
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
def kivri(L,r,mt,egri=0.,yassi=1.,us=.85,n=40,k=26,x0=0.,uc=1.): # dibi x0'da, +X'e uzanan, +Z'ye kıvrılan koni; uc<1: ucu kırık
    s=np.linspace(0,uc,n);a=egri*s;P=np.c_[x0+np.cumsum(np.r_[0,np.cos(a[1:])*np.diff(s)])*L,0*s,np.cumsum(np.r_[0,np.sin(a[1:])*np.diff(s)])*L];R=r*(1-s*.985)**us
    if uc<1:R[-4:]*=[.93,.8,.55,.15]
    o=tup(P,R,mt,k)
    if yassi!=1:o.scale=(1,yassi,1)
    return o
def resim(im,gen,mt_g=.6,yer=(0,0,0),ad=None): # -Y'ye bakan resimli levha
    if isinstance(im,Image.Image):os.makedirs('bl/doku',exist_ok=True);y=f'bl/doku/{ad}.png';im.save(y)
    else:y=im;im=Image.open(y)
    b=gen*im.height/im.width;n=N('resim');c=n('TexImage',{'Vector':n('UVMap').outputs[0]},image=bpy.data.images.load(os.path.abspath(y),check_existing=True)).outputs[0];n.bag(Base_Color=c,Roughness=.6,Emission_Color=c,Emission_Strength=mt_g);return ag('resim',[[-gen/2,0,-b/2],[gen/2,0,-b/2],[gen/2,0,b/2],[-gen/2,0,b/2]],[[0,1,2,3]],[n.m],uv=[[0,0],[1,0],[1,1],[0,1]],yer=yer)
def yz3(s,p,boy,mt,r=(PI/2,0,0)):o=yazi(s,p,boy,mt=mt);o.rotation_euler=r;o.data.extrude=boy*.06;return o
def kesik(ad,mt,mas,don=None,c=False): # modelin yalnız mas(v) olan köşeleri
    d=np.load(f'veri/{ad}.npz');v,f=d['v'].astype(float),d['f'];s=mas(v);f=f[s[f].all(1)];k,i=np.unique(f,return_inverse=True);v=v[k];o=ag(ad,v if don is None else don(v),i.reshape(-1,3),[mt])
    if 'c' in d:a=o.data.attributes.new('renk','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[(d['c'][k]/255.)**2.2,np.ones(len(k))].astype(np.float32).ravel())
    return o
# --- eklemli eksen: kök noktası, parça parça dönüş ---
def eksen(K,yaw,pit,rol,R0=None): # K: dinlenme noktaları; açılar radyan, parça başına
    n=len(yaw);R=np.empty((n+1,3,3));R[0]=np.eye(3) if R0 is None else R0;D=np.empty((n+1,3));D[0]=K[0]
    for i in range(n):
        D[i+1]=D[i]+R[i]@(K[i+1]-K[i]);R[i+1]=R[i]@np.array(Matrix.Rotation(yaw[i],3,'Z')@Matrix.Rotation(pit[i],3,'Y')@Matrix.Rotation(rol[i],3,'X'))
    return D,R
NK=24;_x=np.linspace(-.72,-2.72,NK+1);KK=np.c_[_x,np.interp(-_x,[.6,.9,1.5,2.1,2.4,2.7],[-.28,-.21,-.07,-.06,-.09,-.17]),np.interp(-_x,[.6,.9,1.5,2.1,2.4,2.7],[1.96,1.98,2.0,2.0,2.03,2.08])] # Stegosaurus kuyruk ekseni
def buk(v,yaw,pit,rol): # Stegosaurus köşelerini büker; gövde sabit, uç katı
    v=np.asarray(v,float);D,R=eksen(KK,yaw,pit,rol);u=np.clip((_x[0]-v[:,0])/(_x[0]-_x[1]),0,NK);m=u>0;q=v[m];u=u[m];i=np.minimum(u.astype(int),NK-1);w=(u-i)[:,None];o=v.copy();a=D[i]+np.einsum('nij,nj->ni',R[i],q-KK[i]);b=D[i+1]+np.einsum('nij,nj->ni',R[i+1],q-KK[i+1]);o[m]=a*(1-w)+b*w;return o
def prof(a,b,top):x=np.zeros(NK);x[a:b]=top/(b-a);return x # açıyı a..b parçalarına yayar
def dikenler(v): # dört dikenin ucu ve dibi
    u=v[v[:,0]<-2.6];c=KK[-1];q=u-c;d=np.linalg.norm(q,axis=1);L=[]
    for _ in range(3):
        j=d.argmax();L.append(u[j].copy());y=q[j]/np.linalg.norm(q[j]);d=np.where((q@y)/(np.linalg.norm(q,axis=1)+1e-9)>.88,0,d)
    y=u[u[:,0]>-2.88];L.append(y[y[:,1].argmin()].copy());return np.array(L),c
_sv=np.load('veri/stego.npz')['v'].astype(float);DIK,DKC=dikenler(_sv)
def stego(mt,poz=None,ad='stego',mas=None):
    o=kesik(ad,mt,mas) if mas else ver(ad,mt)
    if poz:
        v=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3).astype(float);dyn(o,lambda t:buk(v,*poz(t)))
    return o
def dikenmt(taban,c=(1,.42,.12),g=1.6):return hayalet(taban,c,g,1.2,.55,.45)
# --- omur zinciri ---
_om=np.load('veri/omur.npz')
def zincir(n,mt,poz): # poz(t) → (merkez n×3, dönüş n×3×3, ölçek n)
    v,f=_om['v'].astype(float),_om['f'];h=.007;_,i,k=np.unique(np.round(v/h),axis=0,return_index=True,return_inverse=True);k=k.ravel();f=k[f];f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])];v=v[i];F=(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,3)
    def g(t):P,R,s=poz(t);return (P[:,None]+np.einsum('nij,mj->nmi',R,v)*np.asarray(s)[:,None,None]).reshape(-1,3)
    return dyn(ag('zincir',g(0),F,[mt]),g)
def kuyrukp(n,L,yaw,pit,kok=(0,0,0),incel=.25): # -X yönüne uzanan, uca doğru küçülen kuyruk: merkez, dönüş, ölçek
    s=np.linspace(1,incel,n);b=s/s.sum()*L;K=np.array(kok,float)+np.c_[-np.r_[0,np.cumsum(b[:-1])],np.zeros(n),np.zeros(n)];D,R=eksen(K,yaw[:n-1],pit[:n-1],np.zeros(n-1));return D,R,b/.118
class Kentro: # bilgisayarda kurulan Kentrosaurus kuyruğu: omurlar + çift çift dikenler (4,5 m'lik hayvanın kuyruğu)
    def __init__(s,mt,dmt,aci,L=2.5,kok=(0,0,1.15),n=26,kur_=None,kas=None):
        s.n,s.L,s.kok,s.aci=n,L,kok,aci;s.poz=lambda t:kuyrukp(n,L,*aci(t),kok,.22);kr=kur_ or (lambda t:np.ones(n))
        def p(t):P,R,o=s.poz(t);u=kr(t)[:n];return P+np.c_[0*u,0*u,(1-u)*.9],R,o*np.clip(u,1e-3,1)
        s.o=zincir(n,mt,p);s.d=[]
        for i in range(4,n,3):
            for y in(-1,1):
                b=.34+.30*i/n;o=kivri(b,.030,dmt,.12,k=16,n=14);yo=Euler((0,0,0)).to_matrix()
                def f(t,i=i,y=y):P,R,_=s.poz(t);u=max(1e-3,float(kr(t)[i]));q=Matrix(R[i].tolist())@Matrix.Rotation(PI-y*math.radians(lerp(38,20,i/n) if i<n-3 else 14),3,'Z')@Matrix.Rotation(-math.radians(lerp(38,8,i/n)),3,'Y');return Matrix.Translation(Vector(P[i])+Vector((0,0,(1-u)*.9)))@q.to_4x4()@Matrix.Scale(u,4)
                har(o,f);s.d.append(o)
        if kas:
            k=18;A=np.arange(k)*2*PI/k;m=ag('kas',np.zeros((n*k,3)),[[i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j] for i in range(n-1) for j in range(k)],[kas[0]])
            def g(t):P,R,_=s.poz(t);r=(lerp(.21,.03,np.linspace(0,1,n)**.8))*kas[1](t);q=np.stack([0*A,np.cos(A),np.sin(A)*1.05-.05],-1);return (P[:,None]+np.einsum('nij,mj->nmi',R,q)*r[:,None,None]).reshape(-1,3)
            dyn(m,g);s.kas=m
    def uc(s,t):return s.poz(t)[0][-1]
# --- ayak izi ---
def _kap(x,y,a,b,r0,r1):d=np.subtract(b,a);t=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/(d@d),0,1);return np.hypot(x-a[0]-t*d[0],y-a[1]-t*d[1])-(r0+(r1-r0)*t)
def izd_(x,y,tip): # tek izin derinliği (0..1), ayak +X'e bakar, boy ~0,4 m
    if tip=='et':D=np.minimum.reduce([_kap(x,y,(-.07,0),(-.07+.30*math.cos(a)*q,.30*math.sin(a)*q),.043,.013) for a,q in((-.62,.88),(0,1.08),(.60,.92))])
    else:D=np.minimum(np.hypot(x/1.15,y)-.15,np.minimum.reduce([_kap(x,y,(.10,.0),(.17,.11*k),.05,.035) for k in(-1,0,1)]))
    return ss(.022,-.022,D)-.22*np.exp(-((D-.045)/.022)**2)
def izler(L,X,Y,adim=.012,renk=((.33,.15,.085),(.52,.29,.17)),guc=None,der=.055,hz=None): # L: (x,y,yön,boy,tip); guc(t) → iz başına 0..1
    x=np.arange(X[0],X[1],adim);y=np.arange(Y[0],Y[1],adim);r=np.random.RandomState(3);a,b=np.meshgrid(x,y,indexing='ij');tb=.010*np.sin(a*1.7+b*2.3)+.006*np.sin(a*5.1-b*3.7+1);Z=[]
    for px,py,yn,bo,tip in L:u=(a-px)*math.cos(yn)+(b-py)*math.sin(yn);w=-(a-px)*math.sin(yn)+(b-py)*math.cos(yn);Z.append(izd_(u/bo,w/bo,tip).ravel())
    Z=np.array(Z,np.float32) if Z else np.zeros((1,a.size),np.float32);v,f=izgara(x,y,lambda p,q:0*p+0.);v[:,2]=tb.ravel();n=N('kaya');g=n.gur(2.,9.);c=n.mix(n.ara(g,.33,.67),*renk);c=n.mix(n.ara(n.gur(26.,6.),.5,.75,0,.45),c,(.16,.08,.05));dn=n.oz('der').outputs['Fac'];c=n.mix(n.mt('MULTIPLY',dn,.45,True),c,(.08,.04,.028));h=n.mt('ADD',n.gur(20.,9.),n.mt('MULTIPLY',g,.7))
    if hz:q=n.ara(dn,-.2,1.);R=n('ValToRGB',{0:q});e=R.color_ramp;e.elements[0].color=(.6,.02,.01,1);e.elements[1].color=(.02,.03,.55,1);[setattr(e.elements.new(p),'color',k) for p,k in((.22,(.9,.45,.02,1)),(.45,(.65,.85,.05,1)),(.7,(.0,.55,.6,1)))];c=n.mix(zd(n,hz),c,R.outputs[0])
    n.bag(Base_Color=c,Roughness=.85,Normal=n.kab(h,.5,.012));k=np.ones(len(Z)) if guc is None else np.asarray(guc(0),float);v0=v.copy();v[:,2]-=der*(k@Z);o=ag('iz',v,f,[n.m]);oznitelik(o,'der',(np.ones(len(Z))@Z))
    if guc:
        def q(t):w=v0.copy();w[:,2]-=der*(np.asarray(guc(t),float)@Z);return w
        dyn(o,q)
    return o
def cift_iz(n,x0,uz,ks,yan=.24,yn=0.,bo=1.,tip='et'): # uzun ve kısa adım sırayla
    L=[];x=x0
    for i in range(n):L.append((x,yan*(1 if i%2 else -1),yn,bo,tip));x+=uz if i%2==0 else ks
    return L
# --- terazi, araba ---
def terazi(sal,sol,sag,mt=None,g=1.25,ip_=.85,p=(0,0,0)): # sal(t): kol açısı
    mt=mt or metal((.55,.40,.20),.28);p=np.array(p,float);t0=p+[0,0,1.75];D=lambda t,y:t0+[y*g*math.cos(sal(t)),0,y*g*math.sin(sal(t))]
    cubuk(p,p+[0,0,1.8],(.045,.028),mt);torna([0,.36,.36,.10,.05],[0,0,.03,.07,.16],mt).location=p;o=cubuk((-g,0,0),(g,0,0),.022,mt);har(o,lambda t:Matrix.Translation(t0)@Matrix.Rotation(-sal(t),4,'Y'))
    for y,L in((-1,sol),(1,sag)):
        tb=torna(np.r_[0,np.linspace(.1,.52,9),.53,.51,0],np.r_[-.09,-.09+.09*np.linspace(0,1,9)**2.4,.012,.0,-.075],mt);tb.location=(0,0,-ip_);T=[cubuk((0,0,0),(.5*math.cos(a),.5*math.sin(a),-ip_),.005,mt,8) for a in(.5,.5+2*PI/3,.5+4*PI/3)];grup(lambda t,y=y:Matrix.Translation(D(t,y)),tb,T,L)
def araba(renk,boy=4.5,hiz=0.): # sıradan aile arabası (OSRF prius_description, Apache 2.0, model/KAYNAK.md), +X'e bakar, tekerlek yerde; hiz: m/sn, tekerlek döner
    D=os.path.abspath('../model/prius');k=boy/4.62;O=[]
    def al(f):bpy.ops.object.select_all(action='DESELECT');bpy.ops.wm.obj_import(filepath=f'{D}/{f}.obj',forward_axis='Y',up_axis='Z',use_split_objects=True);return list(bpy.context.selected_objects)
    dk=lambda n,f:n('TexImage',{'Vector':n('UVMap').outputs[0]},image=bpy.data.images.load(f'{D}/{f}.png',check_existing=True)).outputs[0]
    n=N('boya');c=dk(n,'Hybrid');h=n('SeparateColor',{0:c},mode='HSV').outputs;b=n.mt('MULTIPLY',n.ara(h[1],.22,.08),n.ara(h[2],.05,.12));bo=n.bag(Base_Color=n.mix(b,c,n('VectorMath',{0:renk,3:n.ara(h[2],.1,.6,.62,1.)},operation='SCALE').outputs[0]),Roughness=n.mt('SUBTRACT',.45,n.mt('MULTIPLY',b,.17)),Coat_Weight=b,Coat_Roughness=.04,Metallic=n.mt('MULTIPLY',b,.25))
    n=N('ickis');ic=n.bag(Base_Color=dk(n,'Hybrid_Interior'),Roughness=.7);cm=duz('cam',(.012,.016,.020),.04,Alpha=.80,Coat_Weight=1.);n=N('teker');c=dk(n,'Wheels3');te=n.bag(Base_Color=c,Roughness=.42,Metallic=n.mt('MULTIPLY',n.ara(n('SeparateColor',{0:c},mode='HSV').outputs[2],.3,.6),.7))
    A=Matrix.Scale(k,4)@Matrix.Rotation(PI/2,4,'Z')
    for o in al('hybrid_body'):
        for m in o.material_slots:m.material={'H':bo,'W':cm}.get(m.name[0],ic) if 'Interior' not in m.name else ic
        o.parent=None;o.matrix_world=A@Matrix.Scale(.01,4);O.append(o)
    t0=al('wheel')[0];t0.material_slots[0].material=te
    for i,(x,y) in enumerate(((.767,-1.41),(-.767,-1.41),(.793,1.45),(-.793,1.45))):
        q=t0 if i==0 else t0.copy()
        if i:bpy.context.scene.collection.objects.link(q)
        fn=lambda s,x=x,y=y:A@M((x,y,.305),(hiz*s/(.305*k),0,PI if x<0 else 0),.01)
        if hiz:har(q,fn)
        else:q.matrix_world=fn(0)
        O.append(q)
    return O
def goz(yuk=25.,don=0.,g=.12): # Blender'ın kendi gökyüzü: yükseklik ve yön derece
    gok(None,renk=(0,0,0));n=N('',bpy.context.scene.world);s=n('TexSky');s.sun_elevation=math.radians(yuk);s.sun_rotation=math.radians(don);b=bpy.context.scene.world.node_tree.nodes['Background'];n.t.links.new(s.outputs[0],b.inputs[0]);b.inputs[1].default_value=g
# --- kareye çizilen yazı ---
BEJ=(255,244,222);TUR=(255,150,64);KIR=(255,82,62);MAV=(130,205,255);_F={}
YZ=[] # fn(çizim, t, w, h)
def yf(b):
    if b not in _F:
        _F[b]=ImageFont.truetype('../../film/Montserrat.ttf',b)
        try:_F[b].set_variation_by_axes([700])
        except Exception:pass
    return _F[b]
def izd(p,t): # 3D nokta → kare oranı
    P,H,mm=KAM[0][1](t)[:3];P,H=np.array(P,float),np.array(H,float);w=H-P;w/=np.linalg.norm(w);r=np.cross(w,[0,0,1]);r/=np.linalg.norm(r);u=np.cross(r,w);q=np.array(p,float)-P;d=max(q@w,1e-3);return .5+(q@r)/d*mm/36,.5-(q@u)/d*mm/36*16/9
_al=lambda t,a,b:float(np.clip((t-a)/.28,0,1)*np.clip((b-t)/.22,0,1))
def yz(s,p,t0=.35,t1=99.,boy=50,renk=BEJ,kay=None,nk=True): # p: (x,y) oran ya da 3D nokta (sabit/işlev); kay: piksel kayma, aradaki ince çizgiyle
    def f(d,t,w,h):
        k=_al(t,t0,t1)
        if k<=0:return
        q=p(t) if callable(p) else p;x,y=izd(q,t) if len(q)==3 else q;x*=w;y*=h;o=w/1920;c=int(255*k)
        if kay:
            X,Y=x+kay[0]*o,y+kay[1]*o;e=.5+.5*float(ss(t0,t0+.4,t));d.line([(x,y),(x+(X-x)*e,y+(Y-y)*e)],fill=(*renk,c),width=max(1,round(3*o)))
            if nk:r=7*o;d.ellipse([x-r,y-r,x+r,y+r],fill=(*renk,c))
            x,y=X,Y+(-boy*.75 if kay[1]<=0 else boy*.75)*o
        d.text((x,y+(1-k)*14*o),s(t) if callable(s) else s,font=yf(max(8,round(boy*o))),fill=(*renk,c),anchor='mm')
    YZ.append(f)
def olc(a,b,s,t0=.3,t1=99.,boy=46,renk=TUR,yan=(0,-46)): # iki nokta arasında ölçü çizgisi
    A,B=(lambda t:a(t) if callable(a) else a),(lambda t:b(t) if callable(b) else b)
    def f(d,t,w,h):
        k=_al(t,t0,t1)
        if k<=0:return
        o=w/1920;P,Q=[np.array(izd(z(t),t) if len(z(t))==3 else z(t))*[w,h] for z in(A,B)];m=(P+Q)/2;e=float(ss(t0,t0+.55,t));P,Q=m+(P-m)*e,m+(Q-m)*e;u=(Q-P)/(np.linalg.norm(Q-P)+1e-6);n=np.array([-u[1],u[0]])*15*o;c=(*renk,int(255*k));W=max(1,round(4*o));d.line([tuple(P),tuple(Q)],fill=c,width=W);[d.line([tuple(z-n),tuple(z+n)],fill=c,width=W) for z in(P,Q)]
        if s:d.text(tuple(m+np.array(yan)*o),s,font=yf(max(8,round(boy*o))),fill=c,anchor='mm')
    YZ.append(f)
def halka2(p,r,t0=.3,t1=99.,renk=KIR,kal=6): # noktayı çevreleyen halka
    def f(d,t,w,h):
        k=_al(t,t0,t1)
        if k<=0:return
        q=p(t) if callable(p) else p;x,y=izd(q,t) if len(q)==3 else q;x*=w;y*=h;o=w/1920;R=r*o*(1.25-.25*k);d.arc([x-R,y-R,x+R,y+R],-90,-90+360*float(ss(t0,t0+.5,t)),fill=(*renk,int(255*k)),width=max(1,round(kal*o)))
    YZ.append(f)
ALT=[] # fn(saydam kare, t) → arkasına fotoğraf ya da klip konmuş kare
def seffaf():R=bpy.context.scene.render;R.film_transparent=True;R.image_settings.color_mode='RGBA'
def video(yol): # klibin t. saniyesindeki kare
    def f(t,boy):
        b=subprocess.run(['ffmpeg','-v','error','-i',yol,'-vf',f"select=gte(n\\,{round(t*FPS)}),scale={boy[0]}:{boy[1]}:flags=lanczos",'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout;assert len(b)==boy[0]*boy[1]*3,(yol,t);return Image.frombytes('RGB',boy,b)
    return f
def ustyaz(yol,t):
    if not YZ and not ALT:return
    im=ALT[0](Image.open(yol).convert('RGBA'),t) if ALT else Image.open(yol).convert('RGB');k=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(k)
    for f in YZ:
        q=Image.new('RGBA',im.size,(0,0,0,0));f(ImageDraw.Draw(q),t,*im.size);k=Image.alpha_composite(k,q)
    a=k.split()[3].filter(ImageFilter.GaussianBlur(im.width/240)).point(lambda x:min(255,int(x*1.5)));im.paste((0,0,0),(0,0),a.point(lambda x:int(x*.62)));im.paste(k,(0,0),k);im.save(yol)
