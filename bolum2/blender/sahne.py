# 2. bölümün Blender sahneleri. Kullanım (bolum2/blender içinde): python3 sahne.py <ad> <saniye,saniye | ilk/adım> <ölçek%> <örnek>
import sys,os,json,math,numpy as np
sys.path.insert(0,'../../film')
import bpy
from ortak import *
from mathutils import Matrix,Vector
SURE={k:v[1] for k,v in json.load(open('../zaman.json')).items()};F={}
def sahne(f):F[f.__name__]=f;return f
OL=np.load('veri/olcu.npz');DX,DY,DA,DU=OL['delik'];DEL=np.array([DX,DY,(DA+DU)/2])
def ver(ad,mt,yer=None,merkez=None):
    d=np.load(f'veri/{ad}.npz');v=d['v']-(0 if merkez is None else np.asarray(merkez));o=ag(ad,v,d['f'],[mt],yer=yer);o.data.polygons.foreach_set('use_smooth',np.ones(len(d['f']),bool))
    if 'c' in d:a=o.data.attributes.new('renk','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[(d['c']/255.)**2.2,np.ones(len(v))].astype(np.float32).ravel())
    return o
def fosil(ad='fosil',a=(.34,.21,.125),b=(.13,.075,.045),c=(.60,.45,.30),ol=9.,rg=.5):
    n=N(ad);g=n.gur(ol,8.);h=n.gur(ol*7,6.);r=n.mix(n.ara(g,.36,.66),b,a);r=n.mix(n.ara(h,.5,.78,0,.55),r,c);cu=n.ara(n('NewGeometry').outputs['Pointiness'],.40,.50)
    r=n.mix(cu,(.035,.02,.013),r);return n.bag(Base_Color=r,Roughness=n.ara(h,.3,.7,rg-.12,rg+.18),Normal=n.kab(n.mt('ADD',n.gur(ol*18,5.),n.mt('MULTIPLY',g,.6)),.35,.0016),Specular_IOR_Level=.35)
def muze(): # Allosaurus'un kendi rengi, biraz sıcak
    n=N('muze');c=n.oz('renk').outputs['Color'];h=n('HueSaturation',{'Color':c,'Saturation':1.05,'Value':.95}).outputs[0];cu=n.ara(n('NewGeometry').outputs['Pointiness'],.42,.52);return n.bag(Base_Color=n.mix(cu,(.02,.013,.009),h),Roughness=.55,Normal=n.kab(n.gur(60.,6.),.25,.004))
def karanlik(p=(0,0,0),b=1.,sicak=900,soguk=500,g=1.): # stüdyo: yandan sıcak ana ışık, arkadan soğuk kenar ışığı
    p=np.array(p,float);gok(None,renk=(.006,.008,.012));isik('AREA',p+b*np.array([1.6,-2.2,2.2]),p,sicak*b*b*g/6,(1,.80,.58),b*1.1);isik('AREA',p+b*np.array([-2.2,1.9,1.3]),p,soguk*b*b*g/9,(.55,.75,1),b*.9);isik('AREA',p+b*np.array([-1.5,-2.4,.3]),p,260*b*b*g/6,(.8,.88,1),b*2.5)
def zemin(z,r=(.012,.013,.016),b=60):
    n=N('zemin');return ag('zemin',[[-b,-b,z],[b,-b,z],[b,b,z],[-b,b,z]],[[0,1,2,3]],[n.bag(Base_Color=r,Roughness=n.ara(n.gur(3.,6.),.3,.7,.28,.5))])
def kam(P,H,mm,fs=4.,sure=1.,odak=None): # P,H: başlangıç ve bitiş; yumuşak geçiş
    def f(t):u=float(ss(-.12*sure,1.12*sure,t));return (lerp(P[0],P[1],u),lerp(H[0],H[1],u),mm if np.isscalar(mm) else float(lerp(mm[0],mm[1],u)),fs)+(() if odak is None else (odak,))
    kamera(f)
FN=None
def yazi(s,p,boy=.1,renk=(1,.92,.78),g=2.2,mt=None,kam_bak=True,ac=None):
    c=bpy.data.curves.new('yazi','FONT');c.body=s;c.size=boy;c.align_x='CENTER';c.align_y='CENTER';c.font=bpy.data.fonts.load(os.path.abspath('../../film/Montserrat.ttf'),check_existing=True)
    if mt is None:n=N('yz');mt=n.bag(Base_Color=(0,0,0),Emission_Color=renk,Emission_Strength=g)
    c.materials.append(mt);o=bpy.data.objects.new('yazi',c);bpy.context.scene.collection.objects.link(o);o.location=p;return o
def parla(ad,renk,g):n=N(ad);return n.bag(Base_Color=(0,0,0),Emission_Color=renk,Emission_Strength=g)
def cubuk(a,b,r,mt,k=24):
    a,b=np.array(a,float),np.array(b,float);w=(b-a)/np.linalg.norm(b-a);u=np.cross(w,[0,0,1] if abs(w[2])<.9 else [1,0,0]);u/=np.linalg.norm(u);v=np.cross(w,u);t=np.arange(k)*2*PI/k;h=np.cos(t)[:,None]*u+np.sin(t)[:,None]*v
    r0,r1=(r,r) if np.isscalar(r) else r;return ag('cubuk',np.vstack([a+h*r0,b+h*r1]),[[i,(i+1)%k,(i+1)%k+k,i+k] for i in range(k)],[mt])
def ok(a,b,r,mt):a,b=np.array(a,float),np.array(b,float);u=(b-a)/np.linalg.norm(b-a);c=b-u*r*6;return cubuk(a,c,r,mt),cubuk(c,b,(r*2.8,1e-4),mt)

# ---------- sahneler ----------
def kemik_(yer=(0,0,0)):return ver('kemik',fosil(),yer,DEL)
@sahne
def b02(): # delik: alttan giren ışık üstten çıkar
    kemik_();karanlik((0,0,0),.42,700,420)
    n=N('isin');m=n.bag(Base_Color=(0,0,0),Emission_Color=(1,.55,.2),Emission_Strength=7.);r=cubuk((0,0,-.5),(0,0,0),.0026,m);T=SURE['b02']
    har(r,lambda t:Matrix.Translation((0,0,-.5))@Matrix.Diagonal((1,1,max(.001,2.0*float(ss(.8,2.6,t))),1))@Matrix.Translation((0,0,.5)))
    kam([(-.34,-.40,-.42),(-.30,-.40,.42)],[(.05,0,0),(.05,0,.02)],45,5.6,T)
@sahne
def b16(): # diken deliğe iner ve oturur: gerçek yön, alttan yukarı
    kemik_();karanlik((0,0,0),.42,700,420);T=SURE['b16']
    isik('AREA',(-.7,-.8,-.5),(0,0,-.1),9,(1,.86,.7),.5)
    d=np.load('veri/diken.npz')['v'];i=ver('diken',fosil('dk',(.36,.25,.15),(.16,.10,.06),(.62,.50,.36),30.));uc=d[d[:,0]>d[:,0].max()-.004].mean(0);R=Matrix.Rotation(-PI/2,4,'Y') # ucu +X'te, yukarı çevrilir
    u=R@Vector(uc);har(i,lambda t:Matrix.Translation((-u.x,-u.y,-u.z+float(lerp(-.30,.075,ss(.5,T-1.4,t)))))@R)
    kam([(-.55,-.80,-.42),(-.36,-.52,-.26)],[(.06,0,-.10),(.05,0,-.02)],45,5.6,T)
@sahne
def b07(): # iskelet yandan, kamera leğenin alt ucuna iner
    ver('allo',muze());zemin(-.03);T=SURE['b07'];karanlik((0,0,1.5),2.6,1500,1100);isik('AREA',(-5,-5,4),(-3,0,1.6),260,(1,.85,.65),2.);isik('AREA',(4,-3,4),(2.6,0,2.3),200,(1,.85,.65),1.5)
    kam([(-.9,-11.4,1.9),(1.35,-1.35,1.0)],[(-1.2,0,1.35),(DX+.06,DY,DA+.08)],[42,60],4.,T)
@sahne
def b17(): # kuyruk ucu, kamera dört dikenin çevresinde döner
    n=N('stego');g=n.gur(3.,8.);m=fosil('stego',(.30,.20,.12),(.10,.062,.038),(.48,.36,.25),5.);o=ver('stego',m);v=np.load('veri/stego.npz')['v'];u=v[v[:,0]<-2.8].mean(0);T=SURE['b17'];zemin(-.01);karanlik(u,1.3,700,600)
    def f(t):a=-2.5+1.0*float(ss(-.5,T+.5,t));return u+np.array([math.cos(a)*1.75,math.sin(a)*1.75,.75-.25*t/T]),u+[.1,0,.02],38,4.
    kamera(f)
@sahne
def b05(): # iki araba üstünde aynı boyda iskelet
    pass
if __name__=='__main__':
    ad,kr,ol,orn=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);kur(ol,orn);F[ad]();os.makedirs(f'bl/{ad}',exist_ok=True);n=round(SURE[ad]*FPS)
    L=range(int(kr.split('/')[0]),n,int(kr.split('/')[1])) if '/' in kr else [min(n-1,int(float(x)*FPS)) for x in kr.split(',')]
    for i in L:
        ciz(i,f'bl/{ad}')
