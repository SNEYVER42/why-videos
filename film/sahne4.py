# Dördüncü grup: bataklık, öbür şüpheliler (canlı), çöl, terör kuşunun bacağı, kalça, kuruyan kıyı
import sahne2 as A2,sahne as S
from sahne import *
from ek import *
F4={};SURE=S.SURE
def sahne(f):F4[f.__name__]=f;return f
class Tur(Kayman): # kara kayman gövdesi, ağzı türe göre: Lf uzunluk, Wf en, Hf yükseklik, uc burun ucunun eni
    def __init__(s,boy,Lf=1.,Wf=1.,Hf=1.,uc=1.,**k):
        super().__init__(boy,**k);hs,hb=s.men;w0=-.05*s.L;I=s.IS;kb=float(s.kat(w0))*s.k;s.IS=lambda x:np.where(x<w0,I(w0)+(x-w0)*kb,I(np.maximum(x,w0)))
        ac=s.ust*(-math.radians(23)*.98)+s.alt*math.radians(4);c,n=np.cos(ac),np.sin(ac);x,b=s.S-hs,s.b-hb;X,B=x*c+b*n,-x*n+b*c;g=ss(0,-.45*hs,X);u=ss(-.55*hs,-.95*hs,X);s.a=s.a*(1+(Wf-1)*g)*(1+(uc-1)*u);X=np.where(X<0,X*Lf,X);B=B*(1+(Hf-1)*g);s.S,s.b=X*c-B*n+hs,X*n+B*c+hb # biçim kapalı ağızda verilir, yoksa çeneler çaprazlanır
        p=s.poz();s.o.data.vertices.foreach_set('co',p.astype(np.float32).ravel());s.o.data.update();s.tepe=float(p[s.S<.1*s.L,2].max());s.alti=float(p[:,2].min());s.burun=float(p[:,0].max())
def birlesik(ad,v,f,yer,mt): # yer: (N,3,3) dönüş*ölçek, (N,3) konum
    M,c=yer;n=len(c);V_=np.einsum('nij,vj->nvi',M,v)+c[:,None];return ag(ad,V_.reshape(-1,3),(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,f.shape[1]),[mt])
def midyeag(kapali=False):
    a,b=np.meshgrid(np.linspace(0,1,14),np.linspace(-1.25,1.25,20),indexing='ij');v=np.stack([a*np.sin(b),.40*np.sqrt(np.clip(a*(1-a)*4,0,1))*(1-.3*np.abs(b)/1.25),a*np.cos(b)-.5],-1).reshape(-1,3);i=np.arange(280).reshape(14,20);f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
    return (np.concatenate([v,v*[1,-1,1]]),np.concatenate([f,f[:,::-1]+280])) if kapali else (v,f)
def midyemt(ad='midye'):n=N(ad);w=n('TexWave',{'Vector':n.obj(),'Scale':26.,'Distortion':1.4,'Detail':2.}).outputs[1];return n.bag(Base_Color=n.mix(n.ara(n.gur(9,7),.3,.7),(.16,.12,.075),(.62,.54,.42)),Roughness=.46,Normal=n.kab(w,.16,.003))
def serp(n,toh,x,y,fz,boy,yat=1.,gom=0.):
    r=np.random.RandomState(toh);X=r.uniform(*x,n);Y=r.uniform(*y,n);b=r.uniform(*boy,n);R=np.array([don((0,0,1),r.uniform(0,6.28))@don((1,0,0),(PI/2 if r.rand()<.5 else -PI/2)*yat+r.normal(0,.28)) for _ in range(n)]);return R*b[:,None,None],np.c_[X,Y,fz(X,Y)+b*(.16-gom)]
# --- bataklık geniş ---
@sahne
def batak():
    T=SURE['batak'];A2.nehir(lambda x,y:abs(x+.4)<2.6 and y<6.5,1.3,33,(9,4,6));L=[(-3.4,-6.5,5.2,.4,.10),(4.6,-9.5,7.8,2.9,-.12),(-7.5,-15,9.5,.15,.16),(1.6,-13.5,4.0,1.2,.2),(8.5,-17,6.0,2.4,-.15),(-1.2,-4.0,1.7,5.6,.12)];E=[]
    for j,(x,y,b,a,v) in enumerate(L):
        k=Kayman(b,kuru=.5);dyn(k.o,(lambda k,j,b:lambda t:k.poz(0,.05*b,t*1.1+j))(k,j,b));il=(math.cos(a),math.sin(a));yr=(lambda k,x,y,a,v,j,b,il:lambda t:yon((x+il[0]*abs(v)*t,y+il[1]*abs(v)*t,-k.tepe+.020*b+.006*math.sin(t*1.2+j)),a,.012))(k,x,y,a,v,j,b,il);har(k.o,yr);E+=[(x+il[0]*(abs(v)*i*.7),y+il[1]*(abs(v)*i*.7),i*.7-2.5,.0035*b) for i in range(14)]
    su(SX,sik(-6,-46,6,360),lambda x,y,t:(halka(x,y,t,E),0*x));sis(.0035,(.18,.22,.12),(.46,.50,.32));kamera(cam(((-1.6,5.2,1.9),(.8,2.2,3.6)),((-.5,-7,.4),(.6,-13,.2)),27,5.6,T,lambda t:14.))
# --- şüpheliler, canlı ---
def balikag():
    n,m=22,12;u,q=np.meshgrid(np.linspace(0,1,n),np.linspace(0,2*PI,m,endpoint=False),indexing='ij');h=.17*np.sin(PI*np.clip(u*1.04,0,1)**.72)**.9+.012;h=np.where(u>.86,.035+(u-.86)*1.05,h);e=np.where(u>.80,.012,h*.42);v=np.stack([.5-u,np.cos(q)*e,np.sin(q)*h],-1).reshape(-1,3);i=np.arange(n*m).reshape(n,m);j=np.roll(i,-1,1);f=np.stack([i[:-1],i[1:],j[1:],j[:-1]],-1).reshape(-1,4)
    d=np.array([(.12,0,.15),(-.02,0,.27),(-.20,0,.12),(.10,0,-.15),(.02,0,-.24),(-.06,0,-.15)]);return np.concatenate([v,d]),np.concatenate([f,[(n*m,n*m+1,n*m+2,n*m+2),(n*m+3,n*m+4,n*m+5,n*m+5)]])
def suruu(n,toh,merkez,yay,boy,kac): # kac(t) → sürünün kayması; timsahtan kaçar
    v,f=balikag();r=np.random.RandomState(toh);c=merkez+r.normal(0,1,(n,3))*yay;b=r.uniform(*boy,n);fz=r.uniform(0,6.28,n);yn=r.normal(0,.22,n);m=N('balik');z=m('SeparateXYZ',{0:m('NewGeometry').outputs['Normal']}).outputs[2];mt=m.bag(Base_Color=m.mix(m.ara(z,-.5,.7),(.62,.60,.48),(.075,.085,.05)),Metallic=.35,Roughness=.30,Normal=m.kab(m('TexVoronoi',{'Vector':m.dun(),'Scale':150.}).outputs[0],.25,.002))
    F=(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,4)
    def g(t):
        k=kac(t,c);a=yn+k[:,3];w=v[None]*b[:,None,None];w[...,1]+=(.10*b)[:,None]*np.sin(t*15+fz[:,None]-v[None,:,0]*5)*(.6-v[None,:,0])**1.6;C,S_=np.cos(a)[:,None],np.sin(a)[:,None];return np.stack([w[...,0]*C-w[...,1]*S_+(c[:,0]+k[:,0])[:,None],w[...,0]*S_+w[...,1]*C+(c[:,1]+k[:,1])[:,None],w[...,2]+(c[:,2]+k[:,2])[:,None]],-1).reshape(-1,3)
    return dyn(ag('balik',g(0),F,[mt]),g)
@sahne
def ince(): # ince burunlu: balık avcısı
    T=SURE['ince'];altisu(3.8,-4.2,0.);k=Tur(5.2,1.75,.34,.50);yk=lambda t:(-5.0+1.10*t+1.9*float(ss(2.0,3.0,t)),-.1,-1.75-.05*math.sin(t*1.4));dyn(k.o,lambda t:k.poz(.05+.75*float(ss(2.0,2.5,t))-.65*float(ss(2.75,2.95,t)),.55,t*4.2+2*float(ss(1.8,3,t)),.95));har(k.o,lambda t:yon(yk(t),.05*math.sin(t*1.3)+.10*float(ss(2.2,2.8,t)),.02,.05*math.sin(t)))
    def kac(t,c):
        b=np.array(yk(t));d=c+np.array([.32*t,0,0])-b;u=np.linalg.norm(d,axis=1)[:,None];it=float(ss(1.7,3.6,t));yn_=np.sign(d[:,1]+.02);return np.c_[.32*t+it*1.9*np.exp(-np.maximum(c[:,0]-1,0)/4),it*yn_*1.3*np.exp(-np.abs(c[:,1])*.5),it*np.sign(c[:,2]+1.7)*.55,it*yn_*.75]
    suruu(46,4,np.array([.9,-.1,-1.7]),np.array([1.25,.62,.42]),(.20,.34),kac);suparca(1000,((-5,-5,-4),(7,3,-.5)));sis(.075,DK,DA,parilti=.7);kamera(cam(((-1.5,-3.9,-2.15),(1.5,-3.3,-1.85)),((-2.1,0,-1.75),(.9,0,-1.74)),31,4.,T,lambda t:3.7))
@sahne
def kurek(): # kürek ağızlı: çamuru sürer, midye toplar
    T=SURE['kurek'];tb=lambda a,b:-2.6+puruz(a,b)*.6;altisu(6.0,None,0.);toprak(tb,sik(0,-45,45,420),sik(0,-45,45,420),'brown_mud_02',.5,(.72,.70,.50),False);k=Tur(2.3,.72,1.55,.72,1.35);x=lambda t:-2.1+.46*t;dyn(k.o,lambda t:k.poz(.42+.14*math.sin(t*3.1),.12,t*2.4));har(k.o,lambda t:yon((x(t),0,-2.6+.115+.02*math.sin(t*3.1)),.05*math.sin(t*1.5),-.13+.03*math.sin(t*3.1)))
    M,c=serp(520,6,(-3,4.5),(-1.8,1.6),tb,(.035,.075),.8,.35);c0=c.copy();v,f=midyeag(True)
    def g(t): # ağzın önündekiler itilir, geçtiği yerdekiler kaybolur
        q=c0.copy();u=q[:,0]-x(t);y=np.abs(q[:,1]);it=(y<.22);q[:,1]+=np.sign(q[:,1]+.01)*.12*np.clip(1-np.abs(u)/.25,0,1)*(y>=.15)*(y<.34);q[:,2]+=.05*np.clip(1-np.abs(u-.05)/.12,0,1)*it;q[it&(u<-.03),2]-=.4;return (np.einsum('nij,vj->nvi',M,v)+q[:,None]).reshape(-1,3)
    dyn(ag('midyeler',g(0),(f[None]+np.arange(len(c))[:,None,None]*len(v)).reshape(-1,4),[midyemt()]),g);r=np.random.RandomState(8);n=30000;t0=r.uniform(-3,T,n);yo=np.sign(r.uniform(-1,1,n));w=r.uniform(.05,.42,n);h=r.uniform(.02,.42,n)
    def bul(t):u=np.maximum(t-t0,0);p=np.c_[-2.1+.46*t0-.05*u+.04*np.sin(h*40+u),yo*(.08+w*(1-np.exp(-u*1.4))),-2.58+h*(1-np.exp(-u*1.1))-.03*u];p[(u<=0)|(p[:,2]<-2.58),2]=-2.75;return p
    tane('bulut',bul,r.uniform(.0009,.0032,n),duz('camur',(.34,.27,.16),.95));suparca(700,((-3,-3,-2.6),(4,2.5,-.6)));sis(.10,DK,DA,parilti=.7);kamera(cam(((-.55,-1.75,-2.02),(.95,-1.40,-2.12)),((-1.55,0,-2.44),(.10,0,-2.44)),34,4.,T))
@sahne
def yassi(): # yassı, uzun ağızlı dev: nasıl beslendiği bilinmiyor
    T=SURE['yassi'];altisu(4.0,-4.6,0.);k=Tur(8.2,1.45,1.35,.34,1.5);dyn(k.o,lambda t:k.poz(.10+.30*float(ss(1.2,3.8,t)),.75,t*1.6,.95));har(k.o,lambda t:yon((-2.2+.85*t,.1,-1.35-.05*math.sin(t*.9)),.08+.02*math.sin(t*.8),.02,.03*math.sin(t*.7)));suruu(60,9,np.array([3.4,.2,-1.7]),np.array([1.8,.9,.5]),(.06,.11),lambda t,c:np.c_[.25*t+0*c[:,0],.1*np.sin(t+c[:,0]),0*c[:,0],0*c[:,0]]);suparca(1200,((-5,-6,-4.4),(8,3,-.4)));sis(.072,DK,DA,parilti=.7);kamera(cam(((.6,-4.3,-2.2),(3.9,-3.3,-1.0)),((-2.6,0,-1.45),(.9,.1,-1.42)),31,4.,T,lambda t:4.2))
@sahne
def kucuk(): # en küçüğü: kıyıda, yaprakların arasında
    T=SURE['kucuk'];A2.nehir(lambda x,y:abs(x+.15)<1.0 and y<1.9,1.5,47,(5,4,6));k=Tur(1.45,.86,1.05,1.12,bas=1.05,kuru=.55);x=lambda t:-.55+.055*t+.16*float(ss(2.6,3.3,t));H=[(x(i*.4)+.0,-1.02,i*.4-1.5,.0035) for i in range(16)];dyn(k.o,lambda t:k.poz(0,.05,t*1.3));har(k.o,lambda t:yon((x(t),-1.02,-k.tepe+.034+.003*math.sin(t*1.6)),.05,.03));su(sik(-.2,-42,42,400),sik(-.6,-46,6,380),lambda x_,y,t:(halka(x_,y,t,H),0*x_));sis(.006,(.14,.17,.09),(.36,.40,.25));kamera(kcam(((.10,.35,.44),(-.10,.05,.38)),((-.72,-1.02,.03),(-.62,-1.02,.03)),44,4.,T))
# --- çöl ---
@sahne
def col(): # bugün çöl, eskiden sulak alan
    T=SURE['col'];hafif(2);gok('minedump_flats',2.2,.95);isik('SUN',(-8,-3,4.4),(0,0,0),4.6,(1,.82,.60),.012);B=A2._alan(1024,1024,1.75,71,5);G=A2._alan(1024,1024,1.3,72,30)
    def al(Z,x,y,o):i=((x+60)*o)%1023;j=((y+60)*o)%1023;a,b=i.astype(int),j.astype(int);u,v=i-a,j-b;return Z[a,b]*(1-u)*(1-v)+Z[a+1,b]*u*(1-v)+Z[a,b+1]*(1-u)*v+Z[a+1,b+1]*u*v
    def h(x,y):
        x,y=np.asarray(x,float),np.asarray(y,float);m=np.hypot(x-.2,y+.2);ka=ss(3.2,13,m);t=np.clip(al(B,x,y,5.5)*.55+.35,0,2.6);o=1-np.abs(al(B,x+31,y+7,17));return ka*(2.6*np.tanh(t)*(1+.10*al(G,x,y,8))-.42*np.clip(o,0,1)**5*np.clip(t,0,1))+.02*al(G,x,y,16)+puruz(x,y)*.5
    v,f=izgara(np.linspace(-46,46,1100),np.r_[np.linspace(-62,-6,620),np.linspace(-5.9,9,520)],h);n=N('col');p=n.dun();z=n('SeparateXYZ',{0:p}).outputs[2];nz=n('SeparateXYZ',{0:n('NewGeometry').outputs['Normal']}).outputs[2];g=n.gur(1.3,9,p);g2=n.gur(14,9,p);bant=n.mt('ADD',n.mt('MULTIPLY',n('TexNoise',{'Vector':n('Mapping',{'Vector':p,'Scale':(.03,.03,3.2)}).outputs[0],'Scale':1.,'Detail':5.}).outputs[0],.8),n.mt('MULTIPLY',g,.2));c=n.mix(n.ara(bant,.40,.60),(.27,.075,.030),(.47,.185,.080));c=n.mix(n.ara(bant,.60,.66),c,(.50,.40,.30));c=n.mix(n.ara(nz,.86,.985),c,n.mix(g2,(.30,.125,.055),(.46,.235,.125)));cat=n.ara(n('TexVoronoi',{'Vector':n('VectorMath',{0:p,1:n('VectorMath',{0:n('TexNoise',{'Vector':p,'Scale':3.,'Detail':5.}).outputs[1],3:.35},operation='SCALE').outputs[0]},operation='ADD').outputs[0],'Scale':3.3},feature='DISTANCE_TO_EDGE').outputs[0],0.,.035);c=n.mix(cat,n.mix(1.,c,(.42,.36,.33),blend_type='MULTIPLY'),c);ag('col',v,f,[n.bag(Base_Color=c,Roughness=.92,Specular_IOR_Level=.15,Normal=n.kab(n.mt('ADD',n.mt('MULTIPLY',cat,.6),n.mt('ADD',n.mt('MULTIPLY',g2,.6),n.gur(70,8,p))),.6,.02))])
    o=kusag();o.matrix_world=Matrix.LocRotScale((.10,-.15,float(h(.1,-.15))+.018),Euler((.4,.03,.55)),None);sac(['stone_01','dry_branches_medium_01','stone_01'],60,(-8,8),(-10,2.4),h,(.25,.9),73,-9,lambda x,y:math.hypot(x-.1,y+.15)<.75,.02);r=np.random.RandomState(3);m=420;q=np.c_[r.uniform(-4,4,m),r.uniform(-6,2,m),r.uniform(.03,.9,m)];w=r.uniform(.5,1.3,m);tane('toz',lambda t:np.c_[q[:,0]+w*t*.8,q[:,1],q[:,2]+.03*np.sin(t*2+q[:,0]*3)],r.uniform(.0008,.0024,m),duz('toz',(.6,.42,.28),.9));sis(.010,(.55,.42,.33),(.66,.60,.55));kamera(cam(((-3.0,4.6,2.5),(-.20,.66,.40)),((1.2,-9,.9),(.10,-.15,.03)),38,5.6,T,None))
def kusag(L=.62): # terör kuşunun kaval kemiği: uzun, ince, alt ucu iki başlı; 4 diş izi
    k=S.kemikag();mt=k.data.materials[0];bpy.data.objects.remove(k);nu,nv=900,320;u,a=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,2*PI,nv,endpoint=False),indexing='ij');kp=np.sqrt(np.clip(1-((np.abs(u-.5)-.465)/.035).clip(0,1)**2,0,1));us=ss(.22,.01,u);al=ss(.84,.965,u);rx=(.0175+.024*us**1.4+.019*al)*kp;ry=(.0150+.027*us**1.3+.011*al)*kp;rx=rx*(1+.16*np.cos(3*a+.4)*us);ry=ry*(1-.30*al*np.exp(-(np.cos(a)/.32)**2));x=(u-.5)*L;y=np.cos(a)*rx+.007*np.sin(u*PI);z=np.sin(a)*ry;p=np.stack([x,y,z],-1);n=np.stack([0*a,np.cos(a)/rx.clip(.003),np.sin(a)/ry.clip(.003)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);r=np.random.RandomState(12)
    for i in range(9):q=r.normal(0,1,3)*(28*1.3**i);p=p+n*(.0007/1.6**i*np.sin(p@q+r.uniform(0,6)))[...,None]
    de=np.zeros_like(u)
    for c,b,w,d in((.600,1.50,.0062,.0052),(.645,1.75,.0050,.0040),(.690,1.42,.0066,.0056),(.738,1.68,.0046,.0034)):q=np.sqrt(((u-c)*L/1.2)**2+((a-b)*.0165)**2)/w;de+=d*np.clip(1-q*(1+.10*np.sin(9*a+u*140)),0,1)**1.05-d*.06*np.exp(-((q-1.2)/.22)**2)
    p=p-n*de[...,None];i=np.arange(nu*nv).reshape(nu,nv);j=np.roll(i,-1,1);o=ag('kusk',p.reshape(-1,3),np.stack([i[:-1],i[1:],j[1:],j[:-1]],-1).reshape(-1,4),[mt]);oznitelik(o,'oyuk',np.maximum(de,0).ravel());return o
@sahne
def kusbacak(): # dört iz; tarama çizgisi üstünden geçer
    T=SURE['kusbacak'];o=kusag();gok(None,0,.02,(.5,.6,.8));ag('zemin',[(-4,-4,-.075),(4,-4,-.075),(4,4,-.075),(-4,4,-.075)],[(0,1,2,3)],[duz('kadife',(.010,.010,.012),.85)]);har(o,lambda t:Matrix.Rotation(.10*t/T-.05,4,'Z')@Matrix.Rotation(.12-.20*t/T,4,'X'));isik('AREA',(-.5,.35,.42),(0,0,0),7.5,(1,.82,.62),.10,.5);isik('AREA',(.55,.4,.10),(.05,0,0),2.6,(.5,.68,1),.08,.5);isik('AREA',(0,-.5,.5),(0,0,0),2.6,(1,.95,.88),.4,.3)
    xs=lambda t:float(lerp(-.36,.36,ss(2.0,4.9,t)));l=isik('AREA',(0,0,.3),(0,0,0),1.,(.15,.85,1.),.0016,.5);har(l,lambda t:Matrix.Translation((xs(t),0,.16)));S.ONCE.append(lambda t:setattr(l.data,'energy',.55*float(ss(1.8,2.1,t))*(1-float(ss(4.8,5.1,t)))) or 0);l.data.spread=.02
    kamera(cam(((-.18,-.62,.62),(.115,-.20,.30)),((-.01,0,0),(.108,.002,.006)),60,8.,T))
# --- kalça: iki omur, üç omur ---
def omurlar(n,ol): # yumuşak birleşimli hacimden kemik
    from skimage.measure import marching_cubes
    ad=.105;L=n*ad;h=.0036;lo=np.array([-L/2-.10,-.25,-.12]);N_=(((np.array([L/2+.10,.25,.23])-lo)/h).astype(int));G=np.stack(np.meshgrid(*[lo[i]+np.arange(N_[i])*h for i in range(3)],indexing='ij'),-1).astype(np.float32);D=np.full(N_,9.,np.float32)
    def yum(a,b,k):q=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-q)+a*q-k*q*(1-q)
    def kap(a,b,ra,rb,e=(1,1,1)):e=np.array(e,np.float32);P=G*e;a=np.array(a,np.float32)*e;b=np.array(b,np.float32)*e;d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
    for i in range(n):
        x=(i-(n-1)/2)*ad;g=kap((x-.036,0,0),(x+.036,0,0),.040,.040);g+=.007*np.exp(-((G[...,0]-x)/.022)**2);D=np.minimum(D,g);D=yum(D,kap((x-.004,0,.045),(x-.014,0,.165),.016,.013,(.42,1.35,1)),.018)
        for s in(-1,1):D=yum(D,kap((x,s*.026,.022),(x+(i-(n-1)/2)*-.010,s*.135,.012),.024,.034,(.72,1,1)),.022);D=yum(D,kap((x+.012,s*.024,.060),(x+.050,s*.022,.066),.011,.009),.012)
        D=np.maximum(D,-kap((x-.09,0,.052),(x+.09,0,.052),.0125,.0125))
    for s in(-1,1):D=yum(D,kap((-L/2-.02,s*.168,.060),(L/2+.015,s*.172,.050),.040,.034,(1,2.1,.62)),.012)
    r=np.random.RandomState(n)
    for j in range(9):q=r.normal(0,1,3)*(24*1.4**j);D+=.0027/1.36**j*np.sin(G@q.astype(np.float32)+r.uniform(0,6))
    v,f,_,_=marching_cubes(D,0);return (v*h+lo)*ol,f[:,::-1]
@sahne
def kalca():
    T=SURE['kalca'];gok(None,0,.004,(.4,.5,.65));m=N('masa');g=m.gur(3,9);ag('masa',[(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],[m.bag(Base_Color=(.016,.016,.018),Roughness=m.ara(g,.3,.7,.50,.64),Normal=m.kab(m.gur(60,6),.1,.002))]);n=N('kalca');g=n.gur(7,9);ck=n.gur(26,8);c=n.mix(n.ara(g,.3,.7),(.20,.125,.070),(.58,.44,.28));c=n.mix(n.ara(ck,.56,.68),c,(.09,.052,.028));vr=n('Value');uc=n.mt('MULTIPLY',n.ara(n.mt('ABSOLUTE',n.mt('SUBTRACT',n('SeparateXYZ',{0:n.obj()}).outputs[0],0.)),.085,.055),vr.outputs[0]);mt=n.bag(Base_Color=c,Roughness=n.ara(g,.3,.7,.45,.75),Normal=n.kab(n.mt('ADD',n.gur(60,8),n.mt('MULTIPLY',ck,.8)),.5,.004),Emission_Color=(1.,.48,.14),Emission_Strength=n.mt('MULTIPLY',uc,.34))
    a=omurlar(2,1.05);b=omurlar(3,1.55);oa=ag('iki',a[0],a[1],[mt.copy()]);ob=ag('uc',b[0],b[1],[mt]);na=oa.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];oa.data.materials[0].node_tree.links.remove(na.links[0]);na.default_value=0
    har(oa,lambda t:Matrix.LocRotScale((-.46,.02,-float(a[0][:,2].min())),Euler((0,0,.95+.10*t/T)),None));har(ob,lambda t:Matrix.LocRotScale((.36,.02,-float(b[0][:,2].min())),Euler((0,0,.95+.10*t/T)),None));S.ONCE.append(lambda t:setattr(vr.outputs[0],'default_value',float(ss(2.9,3.7,t))) or 0)
    isik('AREA',(-1.3,-.9,1.5),(0,0,.1),46,(1,.86,.66),.3,.9);isik('AREA',(1.6,.9,.9),(.2,0,.1),26,(.5,.68,1),.3,1.);isik('AREA',(.2,-1.8,.7),(.1,0,.1),12,(1,.94,.86),.7,.7);kamera(cam(((-.10,-1.95,1.0),(.20,-1.45,.86)),((-.04,0,.10),(.06,0,.12)),41,8.,T))
# --- su çekildi ---
@sahne
def kuru():
    T=SURE['kuru'];hafif(2);gok('minedump_flats',2.2,.95);isik('SUN',(6,-5,4.2),(0,0,0),4.2,(1,.84,.62),.015);h=lambda x,y:puruz(x,y)*.55+.020*(y+1.0)*np.where(y<3,1,0)-.10*ss(-1.5,-6,y);toprak(h,sik(0,-30,30,520),sik(-.5,-44,8,520),'brown_mud_dry',.55,(1.,.88,.72),False,.03);v,f=midyeag();M,c=serp(1500,5,(-6,6),(-9,2.2),h,(.035,.085),1.,.30);birlesik('midyeler',v,f,(M,c),midyemt());M,c=serp(260,15,(-1.6,1.6),(-1.6,1.5),h,(.05,.10),1.,.2);birlesik('midyeler2',v,f,(M,c),midyemt('m2'))
    sv=lambda t:float(lerp(-.105,-.155,ss(.3,T-.5,t)));o=su(sik(0,-30,30,260),sik(-9,-44,8,260),lambda x,y,t:(0*x+sv(t),0*x),(.07,.055,.03),.006);sac(['dry_branches_medium_01','stone_01'],34,(-9,9),(-12,1),h,(.6,1.4),16,-9,lambda x,y:abs(x)<1.2 and y>-1.5,.03);sac(['dead_tree_trunk','dead_tree_trunk_02'],4,(-14,14),(-22,-13),h,(.30,.45),18,-9,gom=.05);sis(.012,(.50,.42,.33),(.66,.60,.52));kamera(cam(((-1.1,2.1,.46),(.55,1.5,.62)),((-.15,-.6,.0),(.3,-3.8,.0)),32,5.6,T,lambda t:float(lerp(2.5,4.2,t/T))))
# --- sayım bataklığı: aynı kare üç kez gelir; ortadaki çamur şeridi yetişkin Purussaurus'un sırtı ---
class Camurlu(Kayman): # sırtı kurumuş çamur ve yosunla kaplı
    def mt(s,j):n=N(f'camurlu{j}');g=n.gur(5,8);c=n.mix(n.ara(g,.30,.70),(.105,.066,.036),(.185,.125,.072));c=n.mix(n.ara(n.gur(2.2,6),.56,.72),c,(.085,.095,.030));return n.bag(Base_Color=c,Roughness=n.ara(g,.3,.7,.50,.85),Normal=n.kab(n.gur(16,8),.6,.03))
def balikcil(ad,b=.62): # ak balıkçıl: gövde, S boyun, gaga, bacak; +x ileri, ayak z=0
    V_,F_=[],[]
    def boru(P,R,m=10):
        P=np.array(P,float);R=np.array(R,float);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];y=np.array([0,1.,0]);u=np.cross(y,t);u/=np.linalg.norm(u,axis=1)[:,None];a=np.linspace(0,2*PI,m,endpoint=False);k=sum(len(v) for v in V_);V_.append((P[:,None]+R[:,None,None]*(np.cos(a)[None,:,None]*u[:,None]+np.sin(a)[None,:,None]*y)).reshape(-1,3));i=np.arange((len(P)-1)*m);F_.append(np.stack([i,i//m*m+(i+1)%m,i//m*m+m+(i+1)%m,i+m],-1)+k)
    q=np.linspace(0,1,14);boru(np.c_[-.30+.52*q,0*q,.52+.10*q],.105*np.sin(PI*np.clip(q*.96+.03,0,1))**.7);q=np.linspace(0,1,18);boru(np.c_[.18+.13*np.sin(q*5.2)+.05*q,0*q,.58+.40*q],.034-.012*q);boru(np.c_[.10+.10*q+.02,0*q,.985+.012*q],.036*np.sin(PI*np.clip(q,.02,.98))**.6);n1=len(F_)
    boru([(.215,0,.997),(.30,0,.985),(.37,0,.972)],[.014,.009,.002]);[boru([(-.04,y,.50),(-.07,y,.26),(-.03,y,.0)],[.011,.008,.008]) for y in(-.035,.035)];nf=[len(f) for f in F_];M_=np.r_[np.zeros(sum(nf[:n1]),np.int32),np.ones(nf[n1],np.int32),np.full(sum(nf[n1+1:]),2,np.int32)]
    return ag(ad,np.concatenate(V_)*b/.62,np.concatenate(F_).astype(np.int32),[duz('bktuy',(.80,.79,.75),.75),duz('bkgaga',(.75,.42,.06),.4),duz('bkbacak',(.05,.045,.04),.5)],None,M_)
def kanat(ad,yn,b=.62):x,y=np.meshgrid(np.linspace(-.16,.14,6),np.linspace(0,.62,10),indexing='ij');i=np.arange(60).reshape(6,10);o=ag(ad,np.c_[x.ravel(),y.ravel(),0*x.ravel()],np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4).astype(np.int32),[duz('bktuy',(.80,.79,.75),.75)]);return o,(lambda ac:np.c_[(x*(1-.55*y/.62)-.10*y).ravel(),(yn*(.05+y*np.cos(ac))).ravel(),(.62+y*np.sin(ac)-.05*(x/.15)**2).ravel()]*b/.62)
def sayim_(ad,goz): # goz: gözün açıldığı an (sn) ya da None
    T=SURE[ad];A2.nehir(lambda x,y:abs(x+.2)<3.4 and y<6.5,1.3,33,(9,4,6));E=[]
    L=[(-4.6,-7.6,3.4,.35,dict(Lf=.80,Wf=1.35,Hf=.85)),(5.2,-12.5,3.8,2.7,dict(Lf=.72,Wf=1.55,Hf=.72,uc=1.35)),(-6.4,-13.0,4.4,.10,dict(Lf=1.0,Wf=1.7,Hf=.55,uc=1.6)),(3.0,-6.4,4.6,3.35,dict(Lf=1.75,Wf=.34,Hf=.50)),(.6,-16.0,6.4,.25,dict(Lf=1.45,Wf=1.35,Hf=.34,uc=1.5))]
    for j,(x,y,b,a,k_) in enumerate(L):
        k=Tur(b,kuru=.5,**k_);dyn(k.o,(lambda k,j,b:lambda t:k.poz(0,.03*b,t*.8+j))(k,j,b));har(k.o,(lambda k,x,y,a,j,b:lambda t:yon((x,y,-k.tepe+.030*b+.005*math.sin(t*1.1+j)),a,.012))(k,x,y,a,j,b));E+=[(x,y,i*1.3-3+j*.2,.002*b) for i in range(12)]
    k=Kayman(1.5,kuru=.7);h=A2.kiyi if hasattr(A2,'kiyi') else kiyi;xk,yk=-1.75,.55;p=k.poz(0,.05,.4,don=.12);k.o.data.vertices.foreach_set('co',p.astype(np.float32).ravel());k.o.data.update();k.o.matrix_world=yon((xk,yk,float(h(np.array(xk),np.array(yk)))-float(p[:,2].min())-.015),-.75,0.)
    d=Camurlu(7.6,kuru=1.);bs=lambda t:-.085+.045*float(ss(goz-.25,goz+.9,t)) if goz else -.085;p=d.poz(0,.12,.6,bas=-.085,kuy=-.05);g=p[(d.S>.24*d.L)&(d.S<.62*d.L)];dyn(d.o,lambda t:d.poz(0,.12,.6,bas=bs(t),kuy=-.05));M=yon((3.5,-9.6,-float(g[:,2].max())+.17),.06,0.);d.o.matrix_world=M
    dn=lambda q:np.array(M@Vector(q));sirt=lambda f:(lambda u:u[np.argmax(u[:,2])])(p[np.abs(d.S-f*d.L)<.012*d.L])
    for i,(f,a) in enumerate(((.33,2.7),(.44,.4),(.52,2.2))): # kuşlar
        q=dn(sirt(f));kt=(goz-.55+.16*i) if goz else 99;ob=[(balikcil(f'balikcil{i}',.44),None)]+[kanat(f'kanat{i}{u}',u,.44) for u in(-1,1)]
        def yr(t,q=q,a=a,kt=kt,i=i):u=max(0,t-kt);s_=1 if i else -1;return yon((q[0]+s_*(1.2*u*u+.6*u),q[1]-.5*u*u,q[2]-.02+1.9*u-.15*u*u),(lerp(a,0 if s_>0 else PI,float(ss(0,.35,u)))+(0 if u else .10*math.sin(t*.5+i*2))),0.)
        for o,kn in ob:
            har(o,yr)
            if kn:dyn(o,(lambda kn,kt,i:lambda t:kn(1.25*math.sin((t-kt)*17+i)*.9+.15) if t>kt else kn(0.)*0+[-.02,0,.38])(kn,kt,i))
    if goz: # göz: başın kameraya bakan yanında, kapak açılınca görünür
        iw=max(A2.KG,key=lambda q:dn(p[q])[1]);e_=lambda t:dn(d.poz(0,.12,.6,bas=bs(t),kuy=-.05)[iw]);e=e_(T);a_,b_=np.meshgrid(np.linspace(0,PI,14),np.linspace(0,2*PI,20,endpoint=False),indexing='ij');kr=np.stack([np.sin(a_)*np.cos(b_),np.sin(a_)*np.sin(b_),np.cos(a_)],-1).reshape(-1,3);j=np.arange(13*20);kf=np.stack([j,j+20,j//20*20+20+(j+1)%20,j//20*20+(j+1)%20],-1).astype(np.int32);ac=lambda t:max(.02,float(ss(goz,goz+.45,t)))
        dyn(ag('goz',kr*.05,kf,[duz('goziris',(.42,.25,.04),.05,Coat_Weight=1.)]),lambda t:e_(t)+kr*[.040,.034,.034*ac(t)]+[0,-.004,-.004]);dyn(ag('bebek',kr*.05,kf,[duz('gozbebek',(.003,.003,.002),.04,Coat_Weight=1.)]),lambda t:e_(t)+kr*[.007,.012,.028*ac(t)]+[0,.0245,-.002]);HD=e
    su(SX,sik(-6,-46,6,360),lambda x,y,t:(halka(x,y,t,E),0*x));sis(.0035,(.18,.22,.12),(.46,.50,.32));P,H=(.1,4.6,2.05),(.1,-9.5,-.05)
    if goz:z=lambda t:float(ss(goz-.2,T-.6,t));kamera(lambda t:(P,tuple(lerp(np.array(H),HD,z(t))),30*8.5**z(t),5.6,float(np.linalg.norm(HD-np.array(P)))))
    else:kamera(lambda t:(P,H,30,8.,14.))
@sahne
def sayim():sayim_('sayim',None)
@sahne
def yedinci():sayim_('yedinci',2.2)
