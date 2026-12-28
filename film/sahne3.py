# Üçüncü grup: patlama (gerçek su), harita1, kesit, cene, harita2
import urllib.request as U,sahne2 as A2,sahne as S
from sahne import *
from ek import *
from ortak import _iv,_if
F3={};SURE=S.SURE
def sahne(f):F3[f.__name__]=f;return f
def V3(ad): # Release varlik3'ten iner
    p=os.path.abspath('varlik3/'+ad)
    if not os.path.exists(p):
        os.makedirs('varlik3',exist_ok=True)
        for i in range(6):
            try:U.urlretrieve('https://github.com/SNEYVER42/why-videos/releases/download/varlik3/'+ad,p+'.y');os.replace(p+'.y',p);break
            except Exception as e:print('KARE indirilemedi',ad,e,flush=True);time.sleep(5*i+3)
    return p
# --- pusu, gerçek su ---
def agkur(ad,v,f,mt,hiz): # her karede yeni ağ; hız bulanıklık için
    o=ag(ad,v,f,[mt]);a=o.data.attributes.new('velocity','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.asarray(hiz,np.float32).ravel());return o
@sahne
def patlama():
    from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
    from skimage.measure import marching_cubes
    d=np.load(V3('su.npz') if not os.path.exists('su.npz') else 'su.npz');H=d['H'].astype(np.float32);B,P,W,I,Y=d['B'],d['p'],d['v'],d['i'],d['yat'];dx,x0,y0=float(d['dx']),float(d['x0']),float(d['y0']);n,nx,ny=H.shape;sig=.045/dx
    for i in range(n): # kuru ve gövdenin kapattığı sütunlar komşudan dolar, seviye sıfıra çekilir
        q=H[i]>Y+.35*dx;q[:4]=q[-4:]=False;q[:,:4]=q[:,-4:]=False;j=edt(~q,return_indices=True)[1];h=H[i][j[0],j[1]];h=h-np.median(h[q&(Y<-.2)]);H[i]=gf(np.clip(h,-.16,.30),sig)
    H[1:-1]=.25*H[:-2]+.5*H[1:-1]+.25*H[2:];X_=x0+np.arange(nx)*dx;Y_=y0+np.arange(ny)*dx;ke=np.minimum.outer(np.minimum(np.arange(nx),nx-1-np.arange(nx)),np.full(ny,9**9));ke=np.minimum(ke,np.minimum(np.arange(ny),ny-1-np.arange(ny))[None])*dx;MA=ss(.10,.60,ke);KP=np.zeros_like(H);k_=np.zeros((nx,ny))
    for i in range(n):
        p=P[B[i]:B[i+1]].astype(float);p=p[p[:,2]>.05];a=np.zeros((nx,ny));np.add.at(a,(((p[:,0]-x0)/dx).astype(int).clip(0,nx-1),((p[:,1]-y0)/dx).astype(int).clip(0,ny-1)),1.);gx,gy=np.gradient(H[i],dx);k_=np.maximum(k_*.965,np.clip(gf(a,sig*1.6)*.55+np.clip(np.hypot(gx,gy)-.22,0,1)*1.3,0,1));k_=.86*k_+.14*gf(k_,1.2);KP[i]=k_
    def ara(Z,x,y,i):
        u=np.clip((x-x0)/dx,0,nx-1.001);v=np.clip((y-y0)/dx,0,ny-1.001);a,b=u.astype(int),v.astype(int);u=u-a;v=v-b;return Z[i][a,b]*(1-u)*(1-v)+Z[i][a+1,b]*u*(1-v)+Z[i][a,b+1]*(1-u)*v+Z[i][a+1,b+1]*u*v
    def yuzey(hal):
        def fn(x,y,t):
            q=np.clip(t*FPS,0,n-1.001);i=int(q);w=q-i;m=ara(MA[None],x,y,0)*((x>x0)&(x<X_[-1])&(y>y0)&(y<Y_[-1]));h=ara(H,x,y,i)*(1-w)+ara(H,x,y,i+1)*w;k=ara(KP,x,y,i)*(1-w)+ara(KP,x,y,i+1)*w;return hal(x,y,t)*(1-.7*m)+h*m,k*m*.32
        return su(sik(-.9,-42,42,560),sik(-1.5,-46,6,480),fn)
    A2.pusu(yuzey);bpy.context.scene.cycles.transmission_bounces=8;bpy.context.scene.cycles.max_bounces=8;mt=duz('sicrama',(.74,.68,.58),.10,Transmission_Weight=.74,IOR=1.33,Subsurface_Weight=.2,Subsurface_Scale=.03);E=[]
    def kare(t):
        while E:o=E.pop();m=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(m)
        i=min(n-1,int(round(t*FPS)));p=P[B[i]:B[i+1]].astype(np.float64);w=W[B[i]:B[i+1]].astype(np.float64);kid=I[B[i]:B[i+1]];q=p[:,2]>ara(H,p[:,0],p[:,1],i)*ara(MA[None],p[:,0],p[:,1],0)+.4*dx;p,w,kid=p[q],w[q],kid[q];q=np.linalg.norm(w,axis=1)>1.0;p,w,kid=p[q],w[q],kid[q] # sırtta duran su çizilmez
        if len(p)<30:return 0
        # toplu parçacıklar tek su tabakası, tek kalanlar ince damla
        g=dx*.36;lo=p.min(0)-6*g;hi=p.max(0)+6*g;N_=np.ceil((hi-lo)/g).astype(int)+1;D=np.zeros(N_,np.float32);u=((p-lo)/g).astype(int);np.add.at(D,tuple(u.T),1.);D=gf(D,1.15);es=.030;wn=(np.indices(N_).reshape(3,-1).T*g+lo);D*=(.62+.38*np.sin(wn@np.array([61.,37,23])+3*np.sin(wn@np.array([19.,-47,31])))*np.sin(wn@np.array([-29.,53,41])+2)).reshape(N_).astype(np.float32);iz=D[tuple(u.T)]<.045
        if D.max()>es*1.5:
            v,f,_,_=marching_cubes(D,es);s=np.zeros((*N_,3),np.float32);np.add.at(s,tuple(u.T),w.astype(np.float32));vj=np.round(v).astype(int);vz=np.stack([gf(s[...,l],2.)[tuple(vj.T)] for l in range(3)],1)/np.maximum(gf((lambda z:(np.add.at(z,tuple(u.T),1.),z)[1])(np.zeros(N_,np.float32)),2.)[tuple(vj.T)],1e-5)[:,None];E.append(agkur('tabaka',v*g+lo,f[:,::-1],mt,vz))
        z=np.flatnonzero(iz)
        if len(z):
            r=np.random.RandomState(7);K=r.normal(0,.55*dx,(4096,3));bo=(.0015+.0060*r.uniform(0,1,4096)**3);L=[(p[z]+K[(kid[z]*5+m)%4096],bo[(kid[z]*3+m)%4096],w[z]) for m in range(5)];c=np.concatenate([a for a,_,_ in L]);b=np.concatenate([a for _,a,_ in L]);h=np.concatenate([a for _,_,a in L]);E.append(agkur('damla',(c[:,None]+_iv[None]*b[:,None,None]).reshape(-1,3),(_if[None]+np.arange(len(c))[:,None,None]*12).reshape(-1,3),mt,np.repeat(h,12,0)))
        return 0
    S.ONCE.append(kare)
# --- Dünya: 1 birim 63,7 km; İquitos (0,0,0), kuzey +y, doğu +x ---
RD=100.;IQ=(-73.25,-3.75);TA=(-75.17,3.23);LO,LA=(-87.,-61.),(-15.,12.)
def kure(lo,la,h=0.):
    lo,la=np.radians(np.asarray(lo,float)-IQ[0]),np.radians(np.asarray(la,float));p0=math.radians(IQ[1]);x=np.cos(la)*np.sin(lo);y=np.cos(p0)*np.sin(la)-np.sin(p0)*np.cos(la)*np.cos(lo);z=np.sin(p0)*np.sin(la)+np.cos(p0)*np.cos(la)*np.cos(lo);r=RD+np.asarray(h,float);return np.stack([x*r,y*r,z*r-RD],-1)
yuk_=lambda h:np.where(h>0,h,h*.02)/63710.*7. # yükseklik 7 kat
def dunya(gun=(-60,45,60)):
    gok(None,0,.05,(.02,.03,.05));isik('SUN',gun,(0,0,0),5.6,(1,.95,.87),.01);hafif(1,3);V3('dunya.jpg');V3('yama.jpg');G=np.load(V3('dunya_h.npy')).astype(float);nx,ny=1440,720
    def agk(lo,la,h,uv,res,ad,al):
        n,m=lo.shape;i=np.arange(n*m).reshape(n,m);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);q=N(ad);t=q.res(res);b=q('RGBToBW',{0:t}).outputs[0];kr=q('SeparateColor',{0:t});de=q.ara(q.mt('SUBTRACT',kr.outputs[2],q.mt('MAXIMUM',kr.outputs[0],kr.outputs[1])),.0,.03);c=q('HueSaturation',{'Color':q('Gamma',{'Color':t,'Gamma':.74}).outputs[0],'Saturation':1.22,'Value':1.30}).outputs[0]
        o=ag(ad,kure(lo,la,h).reshape(-1,3),f,[q.bag(Base_Color=c,Roughness=q.ara(de,0,1,.95,.62),Specular_IOR_Level=q.ara(de,0,1,.05,.16),Normal=q.kab(b,.25,.03))],uv.reshape(-1,2)[f]);return o
    a=np.linspace(-180,180,nx+1);b=np.linspace(90,-90,ny+1);la,lo=np.meshgrid(b,a,indexing='ij');h=G[(np.clip((90-la)*8,0,1439)).astype(int),(np.clip((lo+180)*8,0,2879)).astype(int)];ic=(lo>LO[0]+.3)&(lo<LO[1]-.3)&(la>LA[0]+.3)&(la<LA[1]-.3);agk(lo,la,yuk_(h)-ic*.9,np.stack([(lo+180)/360,(la+90)/180],-1),'../varlik3/dunya.jpg','dunya',0)
    P=np.load(V3('yama_h.npy')).astype(float);k=3;P=(P[::k,::k]+P[1::k,1::k])/2;n,m=P.shape;la=np.linspace(LA[1],LA[0],n+1)[:-1]+(LA[0]-LA[1])/n/2;lo=np.linspace(LO[0],LO[1],m+1)[:-1]+(LO[1]-LO[0])/m/2;la,lo=np.meshgrid(la,lo,indexing='ij');ke=np.minimum.reduce([lo-LO[0],LO[1]-lo,la-LA[0],LA[1]-la]);agk(lo,la,yuk_(P)+.004-.014*ss(.35,0,ke),np.stack([(lo-LO[0])/(LO[1]-LO[0]),(la-LA[0])/(LA[1]-LA[0])],-1),'../varlik3/yama.jpg','yama',1);s.P=P
    def kabuk_(r,ad):
        a,b=np.meshgrid(np.linspace(0,PI,181),np.linspace(0,2*PI,361),indexing='ij');v=np.stack([r*np.sin(a)*np.cos(b),r*np.sin(a)*np.sin(b),r*np.cos(a)-RD],-1).reshape(-1,3);i=np.arange(181*361).reshape(181,361);f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);q=N(ad);o=ag(ad,v,f,[q.m]);o.visible_shadow=False;return q,next(x for x in q.t.nodes if x.type=='OUTPUT_MATERIAL')
    q,out=kabuk_(RD*1.022,'hava');g=q('NewGeometry');nv=q('VectorMath',{0:g.outputs['Normal'],1:g.outputs['Incoming']},operation='DOT_PRODUCT').outputs[1];on=q.mt('MULTIPLY',q.mt('SUBTRACT',1.,g.outputs['Backfacing']),q.mt('MAXIMUM',nv,0.));gc=q('Value');gs=q('VectorMath',{0:g.outputs['Normal'],1:tuple(Vector(gun).normalized())},operation='DOT_PRODUCT').outputs[1];st=q.mt('MULTIPLY',q.mt('MULTIPLY',q.mt('POWER',on,1.6),q.mt('EXPONENT',q.mt('MULTIPLY',on,-6.5))),q.mt('MULTIPLY',q.ara(gs,-.25,.35),gc.outputs[0]));q.t.links.new(q('AddShader',{0:q('BsdfTransparent').outputs[0],1:q('Emission',{'Color':(.22,.48,1.),'Strength':st}).outputs[0]}).outputs[0],out.inputs[0])
    q,out=kabuk_(RD*1.008,'bulut');p=q('VectorMath',{0:q.dun(),1:(0,0,RD)},operation='ADD').outputs[0];w=q('TexNoise',{'Vector':p,'Scale':.022,'Detail':3.}).outputs[1];p2=q('VectorMath',{0:p,1:q('VectorMath',{0:w,3:30.},operation='SCALE').outputs[0]},operation='ADD').outputs[0];a=q.mt('MULTIPLY',q.ara(q.gur(.035,9,p2),.50,.72),q.ara(q.gur(.18,8,p2),.30,.62));bl=q('Value');q.t.links.new(q('MixShader',{0:q.mt('MULTIPLY',a,bl.outputs[0]),1:q('BsdfTransparent').outputs[0],2:q('BsdfDiffuse',{'Color':(.88,.90,.93)}).outputs[0]}).outputs[0],out.inputs[0]);return gc.outputs[0],bl.outputs[0]
class s:P=None
def yer_(lo,la,ek=0.):P=s.P;n,m=P.shape;h=float(P[int((LA[1]-la)/(LA[1]-LA[0])*n)][int((lo-LO[0])/(LO[1]-LO[0])*m)]);return Vector(kure(lo,la,float(yuk_(np.array(h)))+ek))
def isima(ad,renk,g):q=N(ad);e=q('Emission',{'Color':renk,'Strength':g});q.t.links.new(e.outputs[0],next(x for x in q.t.nodes if x.type=='OUTPUT_MATERIAL').inputs[0]);return q.m
def nokta(lo,la,t0,b=.16): # açılan halka + sabit nokta
    c=yer_(lo,la,.05);q=(c+Vector((0,0,RD))).to_track_quat('Z','Y');m=isima('nokta',(1.,.36,.08),6.);a=np.linspace(0,2*PI,72,endpoint=False);j=np.arange(72)
    hl=lambda r0,r1:ag('halka',np.concatenate([np.c_[r*np.cos(a),r*np.sin(a),0*a] for r in(r0,r1)]),np.c_[j,(j+1)%72,72+(j+1)%72,72+j],[m]);dk=hl(.0,1.);h1=hl(.86,1.)
    har(dk,lambda t:Matrix.LocRotScale(c,q,(b*.42*max(1e-3,float(ss(t0,t0+.4,t))),)*3))
    har(h1,lambda t:Matrix.LocRotScale(c,q,(b*(1.05+.10*math.sin((t-t0)*3.2))*max(1e-3,float(ss(t0+.15,t0+.8,t))),)*3))
def uzakk(a=3000.):
    for cd,_ in KAM:cd.clip_end=a;cd.clip_start=.05;cd.dof.use_dof=False
@sahne
def harita1(): # uzaydan Peru'ya
    T=SURE['harita1'];hv,bl=dunya();nokta(*IQ,6.0,.30);u=lambda t:float(ss(-.4,7.6,t));c=yer_(*IQ)
    def k(t):q=u(t);z=math.exp(lerp(math.log(330),math.log(13.5),q));eg=float(lerp(.10,.78,ss(.35,1,q)));dn=float(lerp(-.55,.10,q))+.012*t;h=lerp((0,0,-RD),tuple(c),ss(0,.42,q));p=Vector(h)+Vector((math.sin(eg)*math.sin(dn),-math.sin(eg)*math.cos(dn),math.cos(eg)))*(z+RD*(1-float(ss(0,.42,q))));return tuple(p),tuple(h),38,8.
    kamera(k);uzakk();S.ONCE.append(lambda t:(setattr(hv,'default_value',float(lerp(16.,2.2,ss(.45,.95,u(t))))),setattr(bl,'default_value',float(lerp(.92,.0,ss(.50,.80,u(t)))))) and 0)
@sahne
def harita2(): # Peru → Kolombiya, 800 km kuzey
    T=SURE['harita2'];hv,bl=dunya((-70,25,42));nokta(*IQ,-2,.30);nokta(*TA,5.9,.30);u=lambda t:float(ss(1.0,5.9,t));n=241;q=np.linspace(0,1,n);lo,la=lerp(IQ[0],TA[0],q),lerp(IQ[1],TA[1],q);yol=kure(lo,la,.12+1.15*np.sin(PI*q)+lerp(float(yer_(*IQ).z),float((yer_(*TA)+Vector((0,0,RD))).length-RD),q));tg=np.gradient(yol,axis=0);tg/=np.linalg.norm(tg,axis=1)[:,None];e1=np.cross(tg,[0,0,1.]);e1/=np.linalg.norm(e1,axis=1)[:,None];e2=np.cross(e1,tg);ns=10;a=np.linspace(0,2*PI,ns,endpoint=False);V_=(yol[:,None]+.034*(np.cos(a)[None,:,None]*e1[:,None]+np.sin(a)[None,:,None]*e2[:,None]));i=np.arange(ns);f=np.concatenate([np.c_[j*ns+i,j*ns+(i+1)%ns,(j+1)*ns+(i+1)%ns,(j+1)*ns+i] for j in range(n-1)])
    def g(t):k=u(t)*(n-1);j=np.minimum(np.arange(n),k);b=j.astype(int).clip(0,n-2);w=(j-b)[:,None,None];return (V_[b]*(1-w)+V_[b+1]*w).reshape(-1,3)
    dyn(ag('yol',g(0),f,[isima('yol',(1.,.42,.10),5.)]),g)
    def k(t):q=float(ss(.6,6.6,t));m=Vector(kure(lerp(IQ[0],TA[0],.12+.88*q)+.5,lerp(IQ[1],TA[1],.10+.86*q),.1));return tuple(m+Vector((lerp(5.5,3.4,q),lerp(-9.5,-8.6,q),lerp(8.2,7.0,q)))),tuple(m),38,8.
    kamera(k);uzakk();S.ONCE.append(lambda t:(setattr(hv,'default_value',2.),setattr(bl,'default_value',0.)) and 0)
# --- toprak kesiti: bugünün ormanından 13 milyon yıl aşağı ---
@sahne
def kesit():
    T=SURE['kesit'];gok('river_walk_1',1.05,1.5);isik('SUN',(3.2,9,5.2),(0,0,0),4.4,(1,.88,.68),.02);hafif(2);bpy.context.scene.render.motion_blur_shutter=.16;DB=-12.6;ust=lambda x,y:.10+.07*np.sin(x*.9+.6)+.05*np.sin(x*2.3+y)+puruz(x,y)*.8;yz=lambda x:-.02+0*x
    toprak(lambda x,y:ust(x,y),sik(0,-24,24,420),.03-np.r_[0,np.geomspace(.02,30,300)][::-1],'forest_ground_04',.5,(.80,.72,.55),False,.03)
    nx,nz=640,1500;X=np.linspace(-4.6,4.6,nx);q=np.linspace(0,1,nz);x,q=np.meshgrid(X,q,indexing='ij');us=ust(X,0*X-.06)[:,None];z=us+(DB-2.6-us)*q
    kat=[-.55,-1.7,-2.5,-4.1,-4.7,-6.5,-7.1,-8.9,-9.5,-11.2];dal=lambda x,i:.10*np.sin(x*(.5+.13*i)+i*1.7)+.05*np.sin(x*1.9+i*2.9)+.03*np.sin(x*4.7+i);A_=A2._alan(512,512,1.5,31,3);B_=A2._alan(512,512,.9,32,10);al=lambda Z,o:Z[(x*o*51).astype(int)%512,(z*o*51).astype(int)%512];cik=np.zeros_like(x);id_=np.zeros_like(x)
    for i,k in enumerate(kat):b=ss(.03,-.03,z-(k+dal(x,i)));id_+=b;cik+=b*(.10 if i%2 else -.10)
    y=-.05+cik+.035*al(A_,1.)+.012*al(B_,1.3);i=np.arange(nx*nz).reshape(nx,nz);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    n=N('kesit');kt=n.oz('kat').outputs['Fac'];p=n.dun();sz=n('SeparateXYZ',{0:p}).outputs[2];g=n.gur(1.1,8,p);g2=n.gur(9,9,p);ip=n('TexNoise',{'Vector':n('Mapping',{'Vector':p,'Scale':(.5,.5,9)}).outputs[0],'Scale':1.6,'Detail':7.,'Distortion':.4}).outputs[0]
    R=[(.050,.030,.016),(.20,.105,.050),(.30,.175,.085),(.36,.25,.14),(.17,.115,.072),(.33,.22,.12),(.050,.040,.034),(.21,.19,.155),(.036,.032,.030),(.155,.175,.17),(.115,.140,.145)];rm=n('ValToRGB',{0:n.mt('DIVIDE',kt,10.)});e=rm.color_ramp.elements
    while len(e)<11:e.new(.5)
    for j,c in enumerate(R):e[j].position=j/10;e[j].color=(*c,1)
    c=n.mix(1.,rm.outputs[0],n.mix(n.ara(n.mt('ADD',n.mt('MULTIPLY',ip,.6),n.mt('MULTIPLY',g,.4)),.34,.64),(.55,.52,.50),(1.35,1.30,1.22)),blend_type='MULTIPLY');ta=n('TexVoronoi',{'Vector':n('Mapping',{'Vector':p,'Scale':(1,1,1.5)}).outputs[0],'Scale':7.});cak=n.mt('MULTIPLY',n.ara(ta.outputs[0],.30,.22),n.ara(n('SeparateColor',{0:ta.outputs[1]}).outputs[0],.80,.84));c=n.mix(cak,c,n.mix(g2,(.13,.10,.075),(.30,.25,.20)));is_=n.ara(n.mt('ADD',sz,n.mt('MULTIPLY',g,1.2)),-6.2,-8.4)
    o=ag('kesit',np.stack([x,y,z],-1).reshape(-1,3),f,[n.bag(Base_Color=c,Roughness=n.mix(is_,(.92,)*3,n.mix(g2,(.34,)*3,(.72,)*3)),Specular_IOR_Level=.3,Normal=n.kab(n.mt('ADD',n.mt('ADD',n.mt('MULTIPLY',g2,.8),n.gur(38,8,p)),n.mt('ADD',n.mt('MULTIPLY',ip,.6),n.mt('MULTIPLY',cak,1.2))),.75,.03))]);oznitelik(o,'kat',id_)
    r=np.random.RandomState(8);yy=lambda a,b:float(y[int((a+4.6)/9.2*(nx-1)),min(nz-1,int(np.interp(-b,-z[int((a+4.6)/9.2*(nx-1))],np.arange(nz))))])
    def boru(P,r0,r1,mt,ns=9):
        P=np.array(P);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];e1=np.cross(t,[.1,1.,.05]);e1/=np.linalg.norm(e1,axis=1)[:,None];e2=np.cross(t,e1);a=np.linspace(0,2*PI,ns,endpoint=False);w=np.linspace(r0,r1,len(P))*(1+.18*np.sin(np.arange(len(P))*1.7));v=P[:,None]+w[:,None,None]*(np.cos(a)[None,:,None]*e1[:,None]+np.sin(a)[None,:,None]*e2[:,None]);i=np.arange(ns);ag('kok',v.reshape(-1,3),np.concatenate([np.c_[j*ns+i,j*ns+(i+1)%ns,(j+1)*ns+(i+1)%ns,(j+1)*ns+i] for j in range(len(P)-1)]),[mt])
    kk=N('kok');kk.bag(Base_Color=kk.mix(kk.gur(14,6),(.075,.045,.026),(.24,.155,.09)),Roughness=.85,Normal=kk.kab(kk.gur(60,6),.6,.006))
    for j in range(46): # kökler
        a=r.uniform(-3.6,3.6);b=float(ust(np.array(a),np.array(0.)))-.04;P=[];yn=r.uniform(-.8,.8);L=r.uniform(.5,1.9)
        for k in range(26):a+=yn*L/26+r.normal(0,.012);b-=L/26*r.uniform(.5,1.2);yn+=r.normal(0,.10);a=cl(a,-4.4,4.4);P.append((a,yy(a,b)+.012+r.normal(0,.004),b))
        w=r.uniform(.004,.024);boru(P,w,.0015,kk.m)
    kb=N('midye');kb.bag(Base_Color=kb.mix(kb.gur(20,7),(.30,.25,.19),(.68,.61,.50)),Roughness=.5,Normal=kb.kab(kb('TexWave',{'Vector':kb.obj(),'Scale':30.,'Distortion':1.2}).outputs[1],.4,.002));a_,b_=np.meshgrid(np.linspace(0,1,12),np.linspace(-1.25,1.25,18),indexing='ij');mv=np.stack([a_*np.sin(b_),.42*np.sqrt(np.clip(a_*(1-a_)*4,0,1))*(1-.3*np.abs(b_)/1.25),a_*np.cos(b_)-.5],-1).reshape(-1,3);i=np.arange(12*18).reshape(12,18);mf=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);vs,fs=[],[]
    for j in range(620): # midye yatakları
        a=r.uniform(-4,4);k=r.choice([7,9,9,9]);b=kat[k]+float(dal(np.array(a),k))-abs(r.normal(0,.16))-.03;b=b if j%4 else r.uniform(-12.4,-9.8);sz_=r.uniform(.022,.055)
        if abs(a-.05)<.36 and abs(b-DB)<.26:continue
        M=don(r.normal(0,1,3),r.uniform(0,6.28));M=don((0,1,0),r.uniform(0,6.28))@don((1,0,0),r.normal(0,.6));vs.append((mv*sz_)@M.T+[a,yy(a,b)+.004,b]);fs.append(mf+len(vs)*0+(len(vs)-1)*len(mv))
    ag('midye',np.concatenate(vs),np.concatenate(fs),[kb.m]);o=S.kemikag();yb=yy(.05,DB);o.matrix_world=Matrix.LocRotScale((.05,yb+.035,DB),Euler((.5,.32,.10)),(1.7,)*3)
    sac(['jacaranda_tree','tree_small_02','island_tree_02'],15,(-11,11),(-15,-3.2),ust,(.8,1.25),41,-9,gom=.1);sac(['fern_02','calathea_orbifolia_01','anthurium_botany_01','weed_plant_02','pachira_aquatica_01'],150,(-7,7),(-7,-.35),ust,(.7,1.5),42,-9);sac(['grass_medium_01','grass_medium_02','moss_01'],150,(-5,5),(-2.6,-.12),ust,(.6,1.2),43,-9)
    zk=lambda t:float(lerp(1.15,DB+.06,ss(.7,T-1.7,t)));yk=lambda t:float(lerp(5.4,1.35,ss(T-4.2,T-.6,t)));L_=isik('AREA',(0,3,0),(0,0,0),0.,(1,.86,.68),1.4,1.);har(L_,lambda t:Matrix.LocRotScale((-1.5,yk(t)*.75+.3,zk(t)+1.),(Vector((.1,0,zk(t)-.1))-Vector((-1.5,yk(t)*.75+.3,zk(t)+1.))).to_track_quat('-Z','Y'),None));S.ONCE.append(lambda t:setattr(L_.data,'energy',float(lerp(120,40,ss(T-4,T-.8,t)))) or 0)
    kamera(lambda t:((.25*math.sin(t*.4)+.12,yk(t),zk(t)+.05*yk(t)),(.05,0,zk(t)-.02),34,5.6))
# --- çene: tek ısırık ---
@sahne
def cene():
    T=SURE['cene'];TB=2.55;gok(None,0,.004,(.4,.5,.65));k=Kayman(3.96,kuru=.3);kp=lambda t:1.35-(1.35-CK)*float(ss(TB-.42,TB,t))+.55*float(ss(3.9,5.6,t));CK=.33
    v=k.poz(CK);dv=v[-len(k.disler[7]):];xm=float(np.quantile(dv[:,0],.50));u=np.abs(dv[:,0]-xm)<.05;us_=k.ust[-len(dv):]>.5;za=float(np.quantile(dv[u&us_][:,2],.03));zb=float(np.quantile(dv[u&~us_][:,2],.97)) if (u&~us_).any() else za-.03;zm=(za+zb)/2;print('KARE cene',round(xm,3),round(za,3),round(zb,3),flush=True);z0=-zm+.02
    SF=[]
    for m in list(k.o.data.materials)[:-1]: # deri: ısırıkta saydamlaşır, dişler ve kemik görünür
        q=N('',m);out=next(x for x in q.t.nodes if x.type=='OUTPUT_MATERIAL');yz=out.inputs[0].links[0].from_socket;lw=q('LayerWeight',{'Blend':.35}).outputs[1];w=q('Value');SF.append(w.outputs[0]);fa=q.mt('ADD',q.mt('MULTIPLY',q.mt('SUBTRACT',1.,w.outputs[0]),1.),q.mt('MULTIPLY',w.outputs[0],q.mt('ADD',.05,q.mt('MULTIPLY',q.mt('POWER',lw,2.2),.75))));q.t.links.new(q('MixShader',{0:fa,1:q('BsdfTransparent',{'Color':(.93,.95,.97)}).outputs[0],2:yz}).outputs[0],out.inputs[0])
    bpy.context.scene.cycles.transparent_max_bounces=24;S.ONCE.append(lambda t:[setattr(x,'default_value',float(ss(TB+.15,TB+1.2,t))) for x in SF] and 0)
    dyn(k.o,lambda t:k.poz(kp(t),.03,.3));har(k.o,lambda t:yon((-xm,0,z0+.004*math.sin(max(0,t-TB)*38)*math.exp(-max(0,t-TB)*7)*(t>TB))));o=S.kemikag();sg=.50;har(o,lambda t:Matrix.LocRotScale((0,0,.005+.003*math.sin(max(0,t-TB)*38)*math.exp(-max(0,t-TB)*7)*(t>TB)),Euler((.3,0,PI/2)),(sg*1.25,sg,sg)))
    isik('AREA',(.9,1.5,1.2),(-.05,0,.02),88,(1,.88,.70),.4,1.2);isik('AREA',(-1.2,-1.4,.7),(0,0,0),46,(.5,.68,1),.4,1.4);isik('AREA',(1.6,-.5,.1),(0,0,0),30,(1,.92,.82),.5,.5)
    kamera(cam(((.62,1.42,.20),(.36,1.02,.12)),((-.10,0,.03),(-.05,0,.02)),50,5.6,T))
