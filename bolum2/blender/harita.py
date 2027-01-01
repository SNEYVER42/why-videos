# Harita sahneleri h01–h06: gerçek uydu görüntüsü ve yükseklik verili dünya (1 birim 63,7 km). Veri: harita_veri.py → Release varlik3. Küre kodu film/sahne3.py'den uyarlandı.
import urllib.request as U,time
from kit import *
RD=100.;B=dict(us=((-126.,-100.),(35.,48.)),eu=((3.,24.),(45.,58.)))
WY=(-105.75,41.65);MO=(-109.55,38.57);PO=(-122.68,45.52);CL=(-110.69,39.32);DE=(-104.95,39.75);BE=(13.40,52.52);TZ=(39.2,-9.7)
class s:org=(0,0);P=None;ad='us'
def V3(ad):
    p=os.path.abspath('../../film/varlik3/'+ad)
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p),exist_ok=True)
        for i in range(6):
            try:U.urlretrieve('https://github.com/SNEYVER42/why-videos/releases/download/varlik3/'+ad,p+'.y');os.replace(p+'.y',p);break
            except Exception as e:print('KARE indirilemedi',ad,e,flush=True);time.sleep(5*i+3)
    if ad=='yama_us.jpg' and not os.path.exists(p[:-4]+'_s.jpg'): # Büyük Tuz Gölü uyduda yarı yeşil yarı kızıl: hata gibi durmasın diye mavi
        from scipy.ndimage import gaussian_filter as gf
        im=np.asarray(Image.open(p).convert('RGB'),np.float32).copy();x0,y0=2070,1044;q=im[y0+90:y0+385,x0+262:x0+500];r,g,b=(gf(q[...,i],1.2) for i in range(3));m=gf(((g>r*1.6)&(g>b*1.12)&(g>48)|(r>g*1.3)&(r<100)&(g<62)).astype(float),2.5);m=np.clip((m-.15)/.25,0,1)[...,None];q[:]=q*(1-m)+np.float32((38,82,112))*m;Image.fromarray(im.astype(np.uint8)).save(p[:-4]+'_y.jpg',quality=94);os.replace(p[:-4]+'_y.jpg',p[:-4]+'_s.jpg')
    return p[:-4]+'_s.jpg' if ad=='yama_us.jpg' else p
def kure(lo,la,h=0.): # s.org noktası (0,0,0), kuzey +y, doğu +x
    lo,la=np.radians(np.asarray(lo,float)-s.org[0]),np.radians(np.asarray(la,float));p0=math.radians(s.org[1]);x=np.cos(la)*np.sin(lo);y=np.cos(p0)*np.sin(la)-np.sin(p0)*np.cos(la)*np.cos(lo);z=np.sin(p0)*np.sin(la)+np.cos(p0)*np.cos(la)*np.cos(lo);r=RD+np.asarray(h,float);return np.stack([x*r,y*r,z*r-RD],-1)
yuk_=lambda h:np.where(h>0,h,h*.02)/63710.*7. # yükseklik 7 kat
def dunya(org,ad,gun=(-60,45,60)): # döner: hava ve bulut düğmesi
    s.org,s.ad=org,ad;LO,LA=B[ad];gok(None,0,.05,(.02,.03,.05));isik('SUN',gun,(0,0,0),5.6,(1,.95,.87),.01);hafif(1,3);G=np.load(V3('dunya_h.npy')).astype(float);nx,ny=1440,720
    def agk(lo,la,h,uv,res,ad):
        n,m=lo.shape;i=np.arange(n*m).reshape(n,m);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);q=N(ad);t=q('TexImage',{'Vector':q('UVMap').outputs[0]},image=bpy.data.images.load(V3(res),check_existing=True)).outputs[0];b=q('RGBToBW',{0:t}).outputs[0];kr=q('SeparateColor',{0:t});de=q.ara(q.mt('SUBTRACT',kr.outputs[2],q.mt('MAXIMUM',kr.outputs[0],kr.outputs[1])),.0,.03);c=q('HueSaturation',{'Color':q('Gamma',{'Color':t,'Gamma':.74}).outputs[0],'Saturation':1.22,'Value':1.30}).outputs[0]
        return ag(ad,kure(lo,la,h).reshape(-1,3),f,[q.bag(Base_Color=c,Roughness=q.ara(de,0,1,.95,.62),Specular_IOR_Level=q.ara(de,0,1,.05,.16),Normal=q.kab(b,.25,.03))],uv.reshape(-1,2)[f])
    a=np.linspace(-180,180,nx+1);b=np.linspace(90,-90,ny+1);la,lo=np.meshgrid(b,a,indexing='ij');h=G[(np.clip((90-la)*8,0,1439)).astype(int),(np.clip((lo+180)*8,0,2879)).astype(int)];ic=(lo>LO[0]+.3)&(lo<LO[1]-.3)&(la>LA[0]+.3)&(la<LA[1]-.3);agk(lo,la,yuk_(h)-ic*.9,np.stack([(lo+180)/360,(la+90)/180],-1),'dunya.jpg','dunya')
    P=np.load(V3(f'yama_{ad}_h.npy')).astype(float);k=3;P=P[:P.shape[0]//k*k,:P.shape[1]//k*k];P=(P[::k,::k]+P[1::k,1::k])/2;n,m=P.shape;la=LA[1]-(np.arange(n)+.5)*(LA[1]-LA[0])/n;lo=LO[0]+(np.arange(m)+.5)*(LO[1]-LO[0])/m;la,lo=np.meshgrid(la,lo,indexing='ij');ke=np.minimum.reduce([lo-LO[0],LO[1]-lo,la-LA[0],LA[1]-la]);agk(lo,la,yuk_(P)+.004-.014*ss(.35,0,ke),np.stack([(lo-LO[0])/(LO[1]-LO[0]),(la-LA[0])/(LA[1]-LA[0])],-1),f'yama_{ad}.jpg','yama');s.P=P
    def kabuk_(r,ad):
        a,b=np.meshgrid(np.linspace(0,PI,181),np.linspace(0,2*PI,361),indexing='ij');v=np.stack([r*np.sin(a)*np.cos(b),r*np.sin(a)*np.sin(b),r*np.cos(a)-RD],-1).reshape(-1,3);i=np.arange(181*361).reshape(181,361);f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);q=N(ad);o=ag(ad,v,f,[q.m]);o.visible_shadow=False;return q
    q=kabuk_(RD*1.022,'hava');g=q('NewGeometry');nv=q('VectorMath',{0:g.outputs['Normal'],1:g.outputs['Incoming']},operation='DOT_PRODUCT').outputs[1];on=q.mt('MULTIPLY',q.mt('SUBTRACT',1.,g.outputs['Backfacing']),q.mt('MAXIMUM',nv,0.));gc=q('Value');gs=q('VectorMath',{0:g.outputs['Normal'],1:tuple(Vector(gun).normalized())},operation='DOT_PRODUCT').outputs[1];st=q.mt('MULTIPLY',q.mt('MULTIPLY',q.mt('POWER',on,1.6),q.mt('EXPONENT',q.mt('MULTIPLY',on,-6.5))),q.mt('MULTIPLY',q.ara(gs,-.25,.35),gc.outputs[0]));cikis(q,q('AddShader',{0:q('BsdfTransparent').outputs[0],1:q('Emission',{'Color':(.22,.48,1.),'Strength':st}).outputs[0]}).outputs[0])
    q=kabuk_(RD*1.008,'bulut');p=q('VectorMath',{0:q.dun(),1:(0,0,RD)},operation='ADD').outputs[0];w=q('TexNoise',{'Vector':p,'Scale':.022,'Detail':3.}).outputs[1];p2=q('VectorMath',{0:p,1:q('VectorMath',{0:w,3:30.},operation='SCALE').outputs[0]},operation='ADD').outputs[0];a=q.mt('MULTIPLY',q.ara(q.gur(.035,9,p2),.50,.72),q.ara(q.gur(.18,8,p2),.30,.62));bl=q('Value');cikis(q,q('MixShader',{0:q.mt('MULTIPLY',a,bl.outputs[0]),1:q('BsdfTransparent').outputs[0],2:q('BsdfDiffuse',{'Color':(.88,.90,.93)}).outputs[0]}).outputs[0]);return gc.outputs[0],bl.outputs[0]
def yer_(lo,la,ek=0.):
    (a,b),(c,d)=B[s.ad];n,m=s.P.shape;h=float(s.P[int((d-la)/(d-c)*n)][int((lo-a)/(b-a)*m)]) if a<lo<b and c<la<d else 1000.;return Vector(kure(lo,la,float(yuk_(np.array(h)))+ek))
def nokta(yer,t0,b=.16): # açılan halka + sabit nokta
    c=yer_(*yer,.05);q=(c+Vector((0,0,RD))).to_track_quat('Z','Y');m=parla('nokta',(1.,.30,.05),2.6);a=np.linspace(0,2*PI,72,endpoint=False);j=np.arange(72)
    hl=lambda r0,r1:ag('halka',np.concatenate([np.c_[r*np.cos(a),r*np.sin(a),0*a] for r in(r0,r1)]),np.c_[j,(j+1)%72,72+(j+1)%72,72+j],[m]);dk=hl(.0,1.);h1=hl(.84,1.)
    for x in(dk,h1):x.visible_shadow=False
    har(dk,lambda t:Matrix.LocRotScale(c,q,(b*.42*max(1e-3,yum(t0,t0+.4,t)),)*3));har(h1,lambda t:Matrix.LocRotScale(c,q,(b*(1.05+.10*math.sin((t-t0)*3.2))*max(1e-3,yum(t0+.15,t0+.8,t)),)*3));return tuple(c)
def yolu(A,C,t0,t1,yk,r=.034): # A'dan C'ye büyüyen yay
    n=241;q=np.linspace(0,1,n);yk0,yk1=((yer_(*z)+Vector((0,0,RD))).length-RD for z in(A,C));yol=kure(lerp(A[0],C[0],q),lerp(A[1],C[1],q),.10+yk*np.sin(PI*q)+lerp(yk0,yk1,q));tg=np.gradient(yol,axis=0);tg/=np.linalg.norm(tg,axis=1)[:,None];e1=np.cross(tg,[0,0,1.]);e1/=np.linalg.norm(e1,axis=1)[:,None];e2=np.cross(e1,tg);ns=10;a=np.linspace(0,2*PI,ns,endpoint=False);V_=yol[:,None]+r*(np.cos(a)[None,:,None]*e1[:,None]+np.sin(a)[None,:,None]*e2[:,None]);i=np.arange(ns);f=np.concatenate([np.c_[j*ns+i,j*ns+(i+1)%ns,(j+1)*ns+(i+1)%ns,(j+1)*ns+i] for j in range(n-1)])
    def g(t):k=yum(t0,t1,t)*(n-1);j=np.minimum(np.arange(n),k);b=j.astype(int).clip(0,n-2);w=(j-b)[:,None,None];return (V_[b]*(1-w)+V_[b+1]*w).reshape(-1,3)
    o=ag('yol',g(0),f,[parla('yol',(1.,.30,.05),1.3)]);o.visible_shadow=False;dyn(o,g)
def cek(fn,hv,bl,hava,bulut): # kamera; hava(t), bulut(t)
    kamera(fn)
    for cd,_ in KAM:cd.clip_end=3000.;cd.clip_start=.05;cd.dof.use_dof=False
    HER.append(lambda t:(setattr(hv,'default_value',float(hava(t))),setattr(bl,'default_value',float(bulut(t)))))
def bak(c,z,eg,dn): # c'ye z uzaktan bakan kamera yeri; eg: eğim, dn: yön
    return tuple(Vector(c)+Vector((math.sin(eg)*math.sin(dn),-math.sin(eg)*math.cos(dn),math.cos(eg)))*z)
@sahne
def h01(): # uzaydan Wyoming'e
    T=SURE['h01'];hv,bl=dunya(WY,'us');c=nokta(WY,.75,.24);u=lambda t:float(ss(-.35,1.55,t))
    def k(t):q=u(t);d=ss(0,.45,q);h=lerp((0,0,-RD),c,d);return bak(h,math.exp(lerp(math.log(300),math.log(10.5),q))+RD*(1-float(d)),float(lerp(.06,.62,ss(.35,1,q))),float(lerp(-.5,.10,q))),tuple(h),38,8.
    cek(k,hv,bl,lambda t:lerp(16.,2.2,ss(.45,.95,u(t))),lambda t:lerp(.9,0.,ss(.45,.78,u(t))));yz('WYOMING',c,.85,boy=70,kay=(210,-190))
@sahne
def h02(): # Wyoming → Moab
    T=SURE['h02'];hv,bl=dunya(MO,'us',(-70,-25,38));a=nokta(WY,-2,.18);t1=an('h02','Utah');c=nokta(MO,t1-.35,.16);yolu(WY,MO,.7,t1-.2,.7);u=lambda t:yum(.4,t1+.4,t)
    def k(t):q=u(t);h=lerp(np.array(a),np.array(c),q);return bak(h,float(lerp(9.5,5.6,q)),float(lerp(.72,1.02,q)),float(lerp(-.45,.35,q))+.03*t),tuple(h),38,8.
    cek(k,hv,bl,lambda t:2.,lambda t:0.);yz('WYOMING',a,.2,2.3,boy=54,kay=(-190,-170));yz('MOAB, UTAH',c,t1,boy=64,renk=TUR,kay=(-250,-150))
@sahne
def h03(): # Wyoming → Portland
    T=SURE['h03'];org=(-114.,43.);hv,bl=dunya(org,'us',(-55,-35,45));a=nokta(WY,-2,.30);t1=an('h03','Portland');c=nokta(PO,t1-.1,.34);yolu(WY,PO,.15,t1,2.2,.055);u=lambda t:yum(-.3,t1+.5,t)
    def k(t):q=u(t);h=lerp(np.array(a),np.array(c),q);return bak(h+[0,0,.4*math.sin(PI*q)],float(12.5+5.5*math.sin(PI*q)-2.2*yum(t1,T+.6,t)),float(lerp(.82,.80,q)),float(lerp(.75,.35,q))-.03*t),tuple(h),38,8.
    cek(k,hv,bl,lambda t:2.4,lambda t:0.);yz('WYOMING',a,.05,1.7,boy=50,kay=(-170,-130));yz('2021',(.5,.10),.2,boy=78);yz('PORTLAND, OREGON',c,t1+.15,boy=62,renk=TUR,kay=(250,-190))
@sahne
def h04(): # Utah: Cleveland-Lloyd ocağı
    T=SURE['h04'];hv,bl=dunya(CL,'us',(-65,40,34));t1,t2=an('h04','Utah'),an('h04','Cleveland');c=nokta(CL,t2-.2,.15);u=lambda t:yum(.6,T-.2,t);h0=np.array(kure(-111.6,39.5,.1))
    def k(t):q=u(t);h=lerp(h0,np.array(c),yum(.8,t2+.3,t));return bak(h,math.exp(lerp(math.log(17.5),math.log(4.0),q)),float(lerp(.10,.92,yum(1.2,T,t))),float(lerp(.0,-.55,q))),tuple(h),38,8.
    cek(k,hv,bl,lambda t:2.2,lambda t:0.);yz('UTAH',tuple(kure(-111.7,38.9,.25)),.5,t2-.1,boy=96);yz('CLEVELAND-LLOYD QUARRY',c,t2+.1,boy=54,renk=TUR,kay=(250,-200))
@sahne
def h05(): # Berlin, sonra Tanzanya
    T=SURE['h05'];org=(22.,75.);hv,bl=dunya(org,'eu',(-40,-75,62));kut=Vector((0,math.cos(math.radians(75.)),math.sin(math.radians(75.))));b=nokta(BE,.75,.9);z=nokta(TZ,2.75,1.7);m0=Vector((0,0,RD));B_,Z_=((Vector(x)+m0).normalized() for x in(b,z))
    def k(t):q=yum(1.9,3.3,t);y=B_.slerp(Z_,q);h=y*RD-m0;d=float(lerp(lerp(75,42,yum(-.3,1.7,t)),105,yum(1.8,3.1,t)));gun=-(kut-y*kut.dot(y)).normalized();return tuple(h+(y+gun*(.42-.30*q)).normalized()*d),tuple(h),38,8.
    cek(k,hv,bl,lambda t:lerp(3.,9.,yum(1.8,3.1,t)),lambda t:.45*yum(1.9,3.1,t));yz('BERLIN',b,1.0,2.6,boy=66,renk=TUR,kay=(210,-170));yz('TANZANIA',z,3.0,boy=66,renk=TUR,kay=(210,-150))
@sahne
def h06(): # Wyoming → Denver
    T=SURE['h06'];hv,bl=dunya(DE,'us',(-70,30,36));a=nokta(WY,-2,.13);t1=an('h06','Denver');c=nokta(DE,t1-.45,.14);yolu(WY,DE,.15,t1-.35,.45);u=lambda t:yum(-.2,t1+.5,t)
    def k(t):q=u(t);h=lerp(np.array(a),np.array(c),q);return bak(h,float(lerp(7.8,4.8,q)),float(lerp(.60,.95,q)),float(lerp(.55,1.05,q))+.03*t),tuple(h),38,8.
    cek(k,hv,bl,lambda t:2.,lambda t:0.);yz('WYOMING',a,.05,1.6,boy=50,kay=(-180,-150));yz('DENVER',c,t1-.15,boy=76,renk=TUR,kay=(-220,-170))
