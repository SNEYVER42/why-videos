# python3 sahne.py <sahne> <kare,kare | parça/toplam> [ölçek%] [örnek] → bl/<sahne>/0000.png
import sys
from ortak import *
SURE=dict(kemik=6.5,kurban=8,su=8,pusu=5.5,patlama=5.5,harita1=8.5,kesit=10,kazi=7,izdis=6,batak=7,yedi=8,sayim=10,kurek=5.5,ince=5,yassi=5,kucuk=4.5,supheli=8,olcu=7,cene=6,genc=7.5,harita2=8,col=7,kusbacak=6,kus=6,kuspusu=6,buluntu=6,kabuk=10,bosluk=5,kiyi=9,boy=8,dis=6,saldiri=5.5,fil1=4,fil2=3.5,kalca=6,iyilesme=6,kacis=7.5,yedinci=8,son=9,daglar=9,kuru=6.5,gece=9.5) # sıra = kurgu sırası
# İkinci açılar: "<sahne>_b" aynı seti başka kameradan çizer. (kamera ilk/son, bakılan ilk/son, mm, f, odak ya da None)
IKINCI=dict(
kemik_e=(((-.04,-.22,.20),(.04,-.17,.13)),((-.03,0,.01),(.03,0,.01)),100,8.,None),
kurban_d=(((2.4,.1,.65),(2.0,.2,.60)),((-.7,-1.1,.38),(-.7,-1.1,.36)),45,4.,None),
su_c=(((.3,-2.2,.22),(.5,-3.2,.16)),((1.2,-6.3,.08),(1.2,-6.0,.08)),100,4.,None),
batak_d=(((2.6,2.0,.80),(2.0,1.0,.70)),((-4,-9,.3),(-3,-9,.3)),45,4.,None),
kazi_c=(((-.6,-.55,.25),(-.3,-.6,.18)),((.3,-.08,-.28),(.3,-.08,-.28)),50,4.,None),
dis_c=(((-1.6,-1.2,.55),(-1.35,-1.05,.50)),((-.65,0,.40),(-.62,0,.42)),70,4.,None),
patlama_c=(((-2.4,-.2,.60),(-2.1,-.4,.50)),((-.6,-1.1,.40),(-.6,-1.1,.36)),40,4.,None),
kemik_c=(((-.26,-.10,.16),(-.16,-.14,.10)),((-.05,0,.01),(.03,0,.01)),85,8.,None),
kemik_d=(((.05,-.05,.36),(-.03,-.06,.30)),((.03,0,0),(-.03,0,0)),60,8.,None),
izdis_b=(((.10,-.13,.07),(.06,-.12,.045)),((0,0,.004),(0,0,0)),70,11.,None),
kurban_c=(((-2.3,-.2,.50),(-2.0,-.6,.45)),((-.7,-1.1,.38),(-.7,-1.1,.36)),40,4.,None),
patlama_b=(((1.6,.8,.50),(1.4,.6,.45)),((-.6,-1.1,.35),(-.6,-1.1,.30)),45,4.,None),
batak_c=(((1.6,1.2,1.20),(1.2,.4,.95)),((2.5,-9,.1),(1.2,-9,.1)),70,4.,None),
yedi_c=(((1.2,-.6,.35),(.8,-1.4,.30)),((1.5,-6.5,.05),(1.5,-6.5,.05)),85,4.,None),
genc_c=(((5.2,-2.4,-2.9),(6.0,-2.2,-2.6)),((-3,-.5,-1.9),(2,-.4,-1.8)),32,4.,None),
boy_c=(((.5,-1.2,-4.0),(1.5,-1.4,-3.9)),((-3.5,.3,-1.6),(2,.7,-1.5)),24,4.,None),
cene_b=(((-.75,1.1,.35),(-.45,.95,.22)),((-.10,0,.03),(-.05,0,.02)),60,5.6,None),
col_c=(((-3,-5,2.2),(-1,-6,2.0)),((5,-18,1.2),(4,-18,1.2)),35,8.,None),
kuru_b=(((1.6,1.0,.35),(1.0,.3,.30)),((-1.5,-5,0),(-.8,-5,0)),50,5.6,None),
daglar_c=(((30,-48,16),(16,-50,20)),((-10,60,8),(0,60,8)),60,11,90.),
buluntu_c=(((-1.6,-.9,.35),(-1.1,-1.1,.30)),((.1,0,.14),(0,0,.14)),60,4.,None),
kiyi_b=(((-2.9,.2,.40),(-2.2,.3,.38)),((-1.6,-1.55,.10),(-.8,-1.55,.10)),60,4.,None),
saldiri_c=(((.9,.5,.50),(.7,.3,.48)),((-1.0,-2.6,.30),(-1.1,-2.6,.34)),60,4.,None),
kucuk_b=(((-1.3,.1,.16),(-1.15,-.1,.14)),((-.72,-1.02,.04),(-.62,-1.02,.04)),70,4.,None),
su_b=(((2.3,-1.4,.36),(1.9,-2.5,.28)),((1.2,-6.3,.08),(1.2,-6.0,.08)),60,4.,None),
kurek_b=(((-3.9,-1.7,-1.95),(-1.7,-2.1,-1.75)),((-2.0,0,-1.75),(.7,0,-1.74)),38,4.,None),
ince_b=(((-2.9,-.95,-2.25),(-1.3,-1.15,-2.25)),((-1.5,0,-2.44),(.1,0,-2.44)),45,4.,None),
yassi_b=(((-1.0,-2.5,-1.25),(2.2,-2.6,-1.30)),((-2.9,.05,-1.42),(1.2,.1,-1.42)),38,5.,None),
kusbacak_b=(((.30,.55,.34),(.14,.40,.24)),((0,0,0),(.10,0,.006)),60,8.,None),
kalca_b=(((1.25,-1.25,.50),(.80,-1.35,.44)),((0,0,.10),(.05,0,.12)),50,5.6,None),
kacis_b=(((6.6,-2.2,-1.5),(8.6,-2.6,-1.0)),((.5,0,-1.7),(5.6,-.6,-.85)),35,4.,None),
kemik_b=(((.24,-.15,.09),(.13,-.13,.07)),((.02,0,.01),(-.07,0,.01)),90,8.,None),
kurban_b=(((-2.7,1.3,.42),(-2.3,.95,.40)),((-.7,-1.1,.38),(-.7,-1.1,.36)),50,4.,None),
kazi_b=(((.2,-.95,.55),(.05,-.65,.38)),((.3,-.08,-.28),(.3,-.08,-.28)),45,4.,None),
yedi_b=(((-2.5,.4,1.6),(2.0,.2,1.9)),((-.5,-7,.0),(.5,-7,.0)),50,4.,None),
supheli_b=(((-1.9,-2.2,.45),(2.2,-2.2,.50)),((-1.9,0,.2),(2.2,0,.2)),50,4.,None),
olcu_b=(((.2,-2.3,.55),(1.3,-1.9,.45)),((.2,-.1,.22),(1.2,-.1,.22)),50,4.,None),
genc_b=(((3.6,-3.6,-1.4),(2.2,-5.2,-2.4)),((-1.2,-.4,-1.8),(1.6,-.4,-1.75)),28,4.,None),
boy_b=(((3.8,-3.4,-1.4),(1.0,-5.2,-1.2)),((.6,.3,-1.9),(.4,.3,-1.9)),28,4.,None),
buluntu_b=(((1.7,-1.9,.95),(1.0,-1.45,.72)),((0,0,.12),(0,0,.14)),50,4.,None),
dis_b=(((.9,1.6,.25),(.6,1.5,.32)),((-.65,0,.40),(-.62,0,.42)),70,4.,None),
saldiri_b=(((-2.6,.3,.34),(-2.3,-.1,.36)),((-1.0,-2.6,.30),(-1.1,-2.6,.34)),35,4.,None),
son_b=(((1.7,1.3,.62),(1.2,1.05,.56)),((-.4,-1.8,.12),(.6,-3.6,.10)),50,4.,None),
daglar_b=(((-22,-50,24),(4,-54,30)),((-2,40,4),(2,44,4)),36,11,70.),
gece_b=(((-.7,-1.2,.18),(-.4,-1.6,.14)),((.30,-3.2,.06),(.32,-3.2,.05)),60,4.,None),
batak_b=(((-.6,2.6,1.25),(.4,1.6,.95)),((-3,-9,.1),(-1.5,-9,.1)),50,5.6,None),
col_b=(((4,-6,1.6),(1,-7,1.2)),((-3,-16,.8),(-4,-17,.8)),35,8,None),
kus_b=(((-.2,-1.7,1.9),(4.4,-1.8,2.2)),((-.2,1,2.1),(4.4,1,2.3)),42,4.,None),
)
_S={};
for _k,_v in SURE.items(): # ikinci açı kurguda aslından hemen sonra gelir
    _S[_k]=_v
    for _e in '_b','_c','_d','_e':
        if _k+_e in IKINCI:_S[_k+_e]=6.
SURE=_S
def cam(P,H,mm,fs,T,oda=None): # tek yönlü, yumuşak kamera
    k=lambda t:t/T*.55+.45*float(ss(0,T,t));return lambda t:(tuple(lerp(P[0],P[1],k(t))),tuple(lerp(H[0],H[1],k(t))),mm,fs)+((oda(t),) if oda else ())
def kcam(*a,**k): # kamera toprağın hep en az 30 cm üstünde
    f=cam(*a,**k)
    def g(t):q=f(t);x,y,z=q[0];y0=float(kiyi(np.array(x),np.array(y)))+.30;return ((x,y,z+.5*(y0-z+math.hypot(y0-z,.05))),)+q[1:]
    return g
SY=sik(0,-46,14,300);SX=sik(0,-42,42,330)
def orman(kac,yogun=1.,arka=True,tohum=3):
    uzak=lambda x,y:kac(x,y) or abs(x)<4.2
    hafif();toprak(kiyi,np.linspace(-42,42,430),sik(1,-46,14,420,1.6),'brown_mud_leaves_01',.45,(.84,.66,.46))
    sac(['fern_02','calathea_orbifolia_01','anthurium_botany_01','weed_plant_02','nettle_plant'],int(90*yogun),(-9,9),(1.0,7),kiyi,(.8,1.7),tohum,.12,kac);sac(['grass_medium_01','grass_medium_02','moss_01'],int(130*yogun),(-9,9),(.35,6),kiyi,(.7,1.5),tohum+1,.03,kac);sac(['root_cluster_01','root_cluster_02','dry_branches_medium_01','stone_01','sand_rocks_small_01'],int(26*yogun),(-9,9),(.0,5),kiyi,(.7,1.4),tohum+2,-.03,uzak)
    if arka:
        sac(['jacaranda_tree','island_tree_01','island_tree_02','tree_small_02'],26,(-34,34),(-44,-31),kiyi,(.9,1.5),tohum+3,.3);sac(['shrub_02','shrub_04','fern_02','pachira_aquatica_01'],70,(-34,34),(-36,-28.5),kiyi,(1.6,3.2),tohum+4,-.05)
# --- 1: tek kemik, kırk altı diş izi ---
def kemikag(): # fosil kaval kemiği (x boyunca 27 cm)
    nu,nv=760,520;U=np.linspace(0,1,nu);A=np.linspace(0,2*PI,nv,endpoint=False);u,a=np.meshgrid(U,A,indexing='ij');L=.27;uc=ss(.30,0,u);us=ss(.68,1,u);kap=np.sqrt(np.clip(1-((np.abs(u-.5)-.43)/.07).clip(0,1)**2,0,1))
    rx=(.0205+.030*uc**1.2+.023*us**1.3)*kap;ry=(.0165+.021*uc**1.3+.016*us)*kap;rx=rx*(1+.10*np.cos(2*a+.6)*uc+.07*np.cos(3*a)*us);ry=ry*(1+.05*np.cos(3*a+1))
    x=(u-.5)*L;y=np.cos(a)*rx+.006*np.sin(u*PI)-.012*np.exp(-((u-.05)/.06)**2)*np.cos(a)**2;z=np.sin(a)*ry+.004*np.sin(u*5);r=np.random.RandomState(9);p=np.stack([x,y,z],-1);n=np.stack([0*a,np.cos(a)/rx.clip(.003),np.sin(a)/ry.clip(.003)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
    for i in range(9):k=r.normal(0,1,3)*(30*1.3**i);p=p+n*(.00085/1.62**i*np.sin(p@k+r.uniform(0,6)))[...,None]
    de=np.zeros_like(u);I=[] # 46 iz: iki çenenin yaylarında sıra sıra; 5'i derin
    for s,(c0,cz,m) in enumerate(((.30,1.45,13),(.43,1.75,12),(.57,1.35,11),(.69,1.7,10))):
        for j in range(m):q=(j-(m-1)/2);I.append((c0+.012*q+r.normal(0,.004),cz+.062*q*(1 if s%2 else -1)+r.normal(0,.035),r.uniform(.0018,.0036),r.uniform(.0009,.0024)))
    for j in(4,17,20,29,41):c=I[j];I[j]=(c[0],c[1],.0062 if j==20 else .0047,.0062)
    assert len(I)==46
    for c,b,w,d in I:
        q=np.sqrt(((u-c)*L/1.25)**2+(((a-b+PI)%(2*PI)-PI)*.021)**2)/w;de+=d*np.clip(1-q*(1+.10*np.sin(9*a+u*140+c*50)),0,1)**1.1-d*.055*np.exp(-((q-1.2)/.22)**2)+(d*.10*np.exp(-(((a-b+PI)%(2*PI)-PI)*.021/w/.09)**2)*(q<1))
    p=p-n*de[...,None];v=p.reshape(-1,3);i=np.arange(nu*nv).reshape(nu,nv);j=np.roll(i,-1,1);f=np.stack([i[:-1],i[1:],j[1:],j[:-1]],-1).reshape(-1,4)
    m=N('kemik');oy=m.oz('oyuk').outputs['Fac'];g=m.gur(24,9);c=m.mix(m.ara(g,.3,.7),(.13,.085,.05),(.40,.31,.21));ck=m('TexNoise',{'Vector':m('Mapping',{'Vector':m.obj(),'Scale':(16,150,150)}).outputs[0],'Scale':1.,'Detail':6.}).outputs[0];ck=m.ara(m.mt('ABSOLUTE',m.mt('SUBTRACT',ck,.5)),.0,.022);ck=m.mt('MAXIMUM',ck,m.ara(m.gur(11,3),.46,.56));c=m.mix(ck,(.03,.018,.011),c);c=m.mix(m.ara(m.gur(60,8),.55,.75),c,(.10,.055,.03));c=m.mix(m.ara(oy,.0006,.005),c,(.045,.022,.012));o=ag('kemik',v,f,[m.bag(Base_Color=c,Roughness=m.ara(g,.3,.7,.38,.66),Subsurface_Weight=.08,Subsurface_Scale=.004,Normal=m.kab(m.mt('ADD',m.mt('ADD',m.gur(420,6),m.gur(1500,3)),m.mt('MULTIPLY',ck,.8)),.42,.0008))]);oznitelik(o,'oyuk',np.maximum(de,0).ravel())
    return o
def kemik():
    o=kemikag();gok(None,0,.02,(.5,.6,.8));T=SURE['kemik'];ag('zemin',[(-3,-3,-.045),(3,-3,-.045),(3,3,-.045),(-3,3,-.045)],[(0,1,2,3)],[duz('kadife',(.006,.006,.007),.9)])
    S=isik('AREA',(0,0,1),(0,0,0),1.,(1,.80,.58),.05,.30);har(S,lambda t:Matrix.LocRotScale(Vector((-.36+.30*float(ss(0,5,t)),.16,.13+.05*float(ss(0,5,t)))),(Vector((.02,0,.01))-Vector((-.36+.30*float(ss(0,5,t)),.16,.13+.05*float(ss(0,5,t))))).to_track_quat('-Z','Y'),None));S.data.energy=1.5;isik('AREA',(.25,.35,.02),(0,0,0),.45,(.45,.62,1),.05,.3)
    har(o,lambda t:Matrix.Rotation(.16*t/T-.05,4,'Z')@Matrix.Rotation(.30-.42*float(ss(0,T,t)),4,'X'));kamera(cam(((-.10,-.46,.52),(.012,-.15,.21)),((-.004,.0,.0),(.006,.0,.006)),85,5.6,T))
# --- 2: kahverengi su; hiçbir şey kıpırdamıyor, sonra gözler ---
def su_():
    gok('lakeside_sunrise',2.5,.55);isik('SUN',(0,-30,9),(0,0,0),2.2,(1,.70,.44),.02);orman(lambda x,y:abs(x-.1)<1.4 and y<2.6,.8);k=Kayman(10);R=[(1.2,-7.2,4.0,.02),(1.2,-7.0,4.7,.014),(1.0,-6.8,5.6,.01)];su(SX,sik(-6,-46,6,320),lambda x,y,t:(halka(x,y,t,R),0*x))
    dyn(k.o,lambda t:k.poz(.0,.35,t*.5));z=lambda t:-k.tepe-.5+.66*float(ss(3.6,7.0,t));har(k.o,lambda t:yon((1.2+.0*t,-6.3+.12*max(0,t-3.6)**1.2*.5,z(t)),PI/2+.10,.0));sis(.012,(.16,.10,.06),(.62,.42,.27));kamera(kcam(((-.15,1.5,.50),(.1,.55,.36)),((.35,-6,.16),(.95,-6,.10)),62,2.8,SURE['su'],lambda t:float(lerp(4.6,6.9,ss(2.5,5,t)))))
# --- 3: kurak yamaçta kabuk ---
def buluntu():
    gok('minedump_flats',1.2,.42);isik('SUN',(9,-1,2.6),(0,0,0),4.6,(1,.80,.58),.012);h=lambda x,y:puruz(x*1.3,y*1.3)*.7+.10*np.exp(-((np.hypot(x,y)-.72)/.35)**2)+.02*y+.03*np.maximum(np.hypot(x,y)-5,0);toprak(h,sik(0,-26,26,520),sik(0,-26,26,520),'dry_ground_01',.6,(1,.86,.70),False,.02);o,d,iy=kabukfosil(1.);o.matrix_world=Matrix.LocRotScale((0,0,.085),Euler((.30,-.20,1.9)),None);sac(['stone_01','sand_rocks_small_01','dry_branches_medium_01'],150,(-7,7),(-3,14),h,(.25,.8),5,-9,lambda x,y:math.hypot(x,y)<1.25 or(abs(x+1.5)<1.3 and y<-.6),.02)
    r=np.random.RandomState(3);n=500;c=np.c_[r.uniform(-5,5,n),r.uniform(-3,5,n),r.uniform(.05,1.1,n)];w=r.uniform(.5,1.2,n);tane('toz',lambda t:np.c_[c[:,0]+w*t,c[:,1]+.2*w*t,c[:,2]+.04*np.sin(t*2+c[:,0]*3)],r.uniform(.0008,.0026,n),duz('toz',(.6,.45,.3),.9));sis(.010,(.42,.33,.25),(.60,.55,.52));kamera(cam(((-2.5,-3.1,1.55),(-1.15,-1.75,.55)),((.2,.3,.1),(.0,-.02,.16)),42,3.2,SURE['buluntu']))
# --- 4: kabuk döner, eksik parça ve ölçü çubuğu ---
def kabuk():
    gok(None,0,.05,(.4,.5,.65));T=SURE['kabuk'];o,d,iy=kabukfosil();z=-float(d['v'][:,2].min());don=lambda t:.55-3.30*float(ss(.2,6.4,t))-.10*t/T;har(o,lambda t:yon((0,0,z),don(t)));m=N('masa');g=m.gur(3,9);ag('masa',[(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],[m.bag(Base_Color=(.012,.012,.013),Roughness=m.ara(g,.3,.7,.30,.5),Normal=m.kab(m.gur(60,6),.1,.002))])
    for i in range(6): # 60 cm: on santimlik kareler
        x=-.30+i*.1;y=-1.04;ag('olcu',[(x+a*.1,y+b*.035,c*.006) for a in(0,1) for b in(0,1) for c in(0,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],[duz('ol%d'%(i%2),(.75,.73,.68) if i%2 else (.02,.02,.02),.5)])
    isik('AREA',(-2.6,1.6,2.3),(0,0,.2),130,(1,.82,.62),.5,2.);isik('AREA',(2.8,-.4,1.5),(0,0,.2),46,(.55,.70,1),.6,1.6);isik('AREA',(-.8,-2.6,2.2),(0,-.3,.2),26,(1,.92,.82),1.,1.);k=cam(((-.55,-3.9,1.15),(.08,-3.25,1.0)),((0,0,.24),(.02,-.42,.17)),55,4.,T);kamera(k)
# --- 5: boşluğun içinden bakış: ısıran hâlâ orada ---
DK,DA=(.006,.012,.010),(.115,.135,.075) # su altı renkleri: koyu dip, yosunlu aydınlık
def altisu(gun=3.2,taban=None,yuz=0.):
    hafif(1,2);w=44.;ag('duvar',[(a*w,b*w,c) for c in(-12,yuz+.5) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],[duz('duvar',(.02,.02,.02),1)])
    gok(None,0,.35,(.10,.13,.07));isik('SUN',(1.5,-1,9),(0,0,0),gun,(.86,.95,.62),.06);x=np.linspace(-45,45,90)
    n=N('tavan');a=n('TexNoise',{'Vector':n.dun(),'Scale':.55,'Detail':4.,'Distortion':1.2,'W':0.},noise_dimensions='4D');ZAMAN.append((a.inputs['W'],.35));e=n('Emission',{'Color':(.62,.72,.36),'Strength':n.ara(a.outputs[0],.40,.72,.10,1.9)});out=next(q for q in n.t.nodes if q.type=='OUTPUT_MATERIAL');n.t.links.new(e.outputs[0],out.inputs[0]);v,f=izgara(x,x,lambda a,b:0*a+yuz);ag('tavan',v,f[:,::-1],[n.m]).visible_shadow=False
    if taban is not None:toprak(lambda a,b:taban+puruz(a,b)*1.6,sik(0,-45,45,340),sik(0,-45,45,340),'brown_mud_02',.4,(.55,.60,.42),False)
def suparca(n,kutu,t=1):tortu(n,kutu,duz('tortu',(.55,.6,.4),.9,Emission_Color=(.5,.6,.35),Emission_Strength=.10),t)
def bosluk():
    altisu(2.6,-3.2,2.6);T=SURE['bosluk'];o,d,iy=kabukfosil();M=Matrix.Rotation(.12,4,'X');o.matrix_world=M;k=Kayman(10);R=Matrix.Rotation(PI+.02,4,'Z');mr=M@Vector(d['mr']);dyn(k.o,lambda t:k.poz(.15+1.35*float(ss(2.2,4.3,t))-1.2*float(ss(4.62,4.85,t)),.5,t*1.4));har(k.o,lambda t:yon((mr.x+.10,mr.y+.55+4.6*(1-float(ss(-.8,5.2,t))),mr.z-.30),-PI/2-.02,.03))
    suparca(500,((-2,.4,-1),(2,5,1.2)));sis(.30,DK,DA,parilti=.0);kamera(cam(((-.02,-.42,.10),(.06,-.16,.06)),(tuple(mr+Vector((-.03,.5,.04))),tuple(mr+Vector((0,.6,.0)))),30,4.,T,lambda t:float(lerp(1.0,1.9,ss(.4,2.6,t)))))
# --- 6: kıyı; kaplumbağa sığda, arkasında gözler ---
def kiyi_():
    T=SURE['kiyi'];KARSI[0]=0;gok('river_walk_1',1.05,.62);isik('SUN',(6,3,7),(0,0,0),3.2,(1,.90,.70),.03);orman(lambda x,y:abs(x-.85)<1.75 and y<2.6,1.2,False);a=Kaplumbaga(1.9);k=Kayman(10,kuru=1.);X=lambda t:-1.9+.235*t;Yk=-1.55;ip=[(X(i*.62)+.55,Yk,i*.62-3,.012) for i in range(24)];E=[(-1.6,-7.4,4.4,.022),(-1.5,-7.2,5.3,.016)]
    su(SX,sik(-2.5,-46,6,330),lambda x,y,t:(halka(x,y,t,ip+E),0*x));dyn(a.o,lambda t:a.poz(t/4.6));har(a.o,lambda t:yon((X(t),Yk,-.30+.012*math.sin(t*1.9)),.03+.03*math.sin(t*.7),.02*math.sin(t*1.9),.015*math.sin(t*1.3)))
    dyn(k.o,lambda t:k.poz(0,.45,t*.6));har(k.o,lambda t:yon((-1.6+.05*t,-6.6+.16*max(0,t-4)**1.25*.6,-k.tepe-.55+.72*float(ss(3.8,7.6,t))),PI/2-.12,0));sis(.005,(.14,.17,.09),(.34,.38,.24));kamera(kcam(((1.2,1.25,.60),(.55,.95,.52)),((-1.1,-1.6,.12),(-.45,-2.6,.12)),36,2.8,T,lambda t:float(lerp(3.5,7.4,ss(4.6,6.6,t)))))
# --- 7: boyu; alttan geçiş ---
def boy():
    T=SURE['boy'];altisu(3.6,-4.6,0.);k=Kayman(10.);a=Kaplumbaga(1.9);dyn(k.o,lambda t:k.poz(.06,1.15,t*2.0,.95));har(k.o,lambda t:yon((-9.0+2.05*t,.35+.10*t,-1.55-.10*math.sin(t*.8)),.04+.02*math.sin(t*.9),.015,.04*math.sin(t*.8)));dyn(a.o,lambda t:a.poz(t/2.7));har(a.o,lambda t:yon((-1.7+.95*t,-2.45+.03*t,-2.85+.05*t),.08,.06,.08*math.sin(t*2.3)))
    suparca(1100,((-6,-6,-4.4),(8,1,-.6)));sis(.078,DK,DA,parilti=.7);kamera(cam(((-.6,-6.6,-3.75),(2.5,-7.6,-3.4)),((-1.6,.2,-1.9),(2.5,.4,-1.75)),24,4.,T,lambda t:6.4))
# --- 8: dişler ---
def dis():
    T=SURE['dis'];hafif();gok('mossy_forest',.9,.75);isik('SUN',(-3,7,3.4),(0,0,0),4.2,(1,.82,.60),.03);k=Kayman(10);su(SX,SY,None);dyn(k.o,lambda t:k.poz(.03+1.45*float(ss(.8,5.4,t)),.1,t*.3,bas=.07));har(k.o,lambda t:yon((0,0,-k.tepe+.36),0,.0))
    r=np.random.RandomState(6);n=170;c=np.c_[-r.uniform(.05,1.5,n),r.uniform(.12,.36,n)*np.sign(r.uniform(-1,1,n)),r.uniform(.12,.42,n)];t0=r.uniform(.4,T,n)
    def y(t):u=np.maximum(t-t0,0);q=c.copy();q[:,2]=np.maximum(c[:,2]-4.9*u*u,-.05);q[u<=0,2]=-.05;return q
    tane('damla',y,r.uniform(.003,.007,n),damlamt());sis(.003,(.10,.12,.07),(.25,.27,.17));kamera(cam(((2.6,2.5,.42),(1.75,2.1,.40)),((-.65,0,.38),(-.62,0,.44)),44,3.5,T,lambda t:float(lerp(3.7,2.9,t/T))))
# --- 9: saldırı ---
def saldiri():
    T=SURE['saldiri'];TB=2.62;KARSI[0]=0;gok('river_walk_1',1.16,.62);isik('SUN',(-7,-3,5),(0,0,0),3.0,(1,.86,.64),.03);orman(lambda x,y:abs(x+.55)<1.8 and y<2.6,1.1,False,8);a=Kaplumbaga(1.9);k=Kayman(10,kuru=.6);Yk=-2.6;X=lambda t:-.9+.24*t;yaw=.42;ileri=Vector((math.cos(yaw),math.sin(yaw),0))
    def bas(t): # burun ucu: bekler, fırlar, ısırır, geri çeker; tek sürekli yol
        s=float(ss(1.75,TB,t));g=float(ss(TB+.10,TB+2.6,t));uc=Vector((X(TB)-.18,Yk,.0));p=uc-ileri*(4.6*(1-s)+1.5*g);p.z=-k.tepe-.55+(.62+.14)*s-.26*g;return p
    kap=lambda t:.10+1.75*float(ss(1.85,2.40,t))-1.42*float(ss(2.46,TB,t));KB=yon(bas(TB),yaw,.0);kt=lambda t:yon((X(t),Yk,-.27+.012*math.sin(t*1.9)),.03,.02*math.sin(t*1.9),0)
    def kap_m(t): # ısırıktan sonra kaplumbağa çeneye bağlı: göreli yer korunur
        return kt(t) if t<=TB else Matrix.Translation(bas(t)-bas(TB))@Matrix.Translation(kt(TB).translation)@Matrix.Rotation(.5*float(ss(TB,TB+.9,t)),4,ileri)@Matrix.Translation(-kt(TB).translation)@kt(TB)
    dyn(k.o,lambda t:k.poz(kap(t),.5+.6*float(ss(1.6,2.2,t)),t*1.2+3*float(ss(1.6,2.8,t))));har(k.o,lambda t:yon(bas(t),yaw,.10*float(ss(1.8,2.45,t))-.14*float(ss(TB,TB+1.4,t)),.42*float(ss(TB+.1,TB+1.3,t))));dyn(a.o,lambda t:a.poz(t/(4.6)));har(a.o,kap_m);mt=damlamt();c=(X(TB)-.75,Yk-.2)
    for n,p,an,h,ac,sr,sd in((4200,(c[0]-.6,c[1]-.5),1.95,5.6,(35,84),.5,1),(6000,c,TB-.12,7.2,(25,86),.45,2),(3600,(c[0]-.5,c[1]-.3),TB+.35,5.2,(20,80),1.6,3)):y,r=damla(n,p,.42,h,ac,an,sr,sd,(.002,.0115));tane('d',y,r,mt)
    ip=[(X(i*.62)+.55,Yk,i*.62-3,.012) for i in range(9)];B=[(c[0]-.7,c[1]-.5,1.9,.16),(c[0],c[1],TB-.1,.24),(c[0]-.4,c[1],TB+.5,.17),(c[0]-.6,c[1]-.3,TB+1.1,.14)]
    def dalga(x,y,t):r=np.hypot(x-c[0]+.3,y-c[1]+.2);u=max(0,t-1.95);k_=np.exp(-(r/(.35+1.15*u**.8+.01))**4)*min(1,u*3)*math.exp(-u/2.2)*1.15;w=halka(x,y,t,ip+B);cal=sum(np.sin((x*math.cos(q)+y*math.sin(q))*f-t*math.sqrt(9.8*f)+q*5)/f**.75 for q,f in((.3,4.1),(1.5,5.3),(2.8,6.9),(4.1,8.8),(5.2,11.7),(.9,15.1),(3.5,19.3)));return w+.085*k_*cal,k_*.62*(.6+.9*np.clip(cal,-.4,.8))
    su(sik(-.7,-42,42,380),sik(-2.6,-46,6,360),dalga);sis(.005,(.14,.17,.09),(.34,.38,.24));kamera(kcam(((-.35,1.15,.62),(-.75,.95,.56)),((-.75,-2.6,.30),(-1.15,-2.7,.38)),31,4.,T,lambda t:3.75))
# --- 10: yedi ton ---
class Fil:
    def __init__(s,boy=3.6):
        d=np.load(V('fil.npz'));v=d['v'];v=np.c_[-v[:,1],v[:,0],v[:,2]]*boy/v[:,2].max();s.H=boy;s.x0,s.x1=v[:,0].min(),v[:,0].max();_,ti=np.unique(np.round(v,4),axis=0,return_inverse=True);ti=ti.ravel();E=ti[np.concatenate([d['f'],np.roll(d['f'],-1,1)]).reshape(2,-1)];E=np.concatenate([E,E[::-1]],1);nt=ti.max()+1;p=np.zeros((nt,3));p[ti]=v;ag_=np.exp(-(((p[:,0]-s.x0)/(s.x1-s.x0)-.60)/.085)**2-(p[:,1]/.42)**4-((p[:,2]/boy-.60)/.10)**2)[:,None];say=np.bincount(E[0],minlength=nt)[:,None].clip(1)
        for _ in range(60):p+=(np.stack([np.bincount(E[0],p[E[1],k],nt) for k in range(3)],-1)/say-p)*ag_*.8
        s.v=v=p[ti];M=[]
        for j in range(d['m'].max()+1):
            n=N(f'fil{j}');p=f'fil{j}.png'
            if os.path.exists(V(p)):rs=n.res(p);im=bpy.data.images.load(V(p));ort=tuple(np.median(np.array(im.pixels[:]).reshape(-1,4)[::97,:3],0)**2.2);gg=n.oz('gogus').outputs['Fac'];rs=n.mix(gg,rs,n.mix(n.ara(n.gur(2.5,9),.3,.7),tuple(q*.72 for q in ort),tuple(q*1.2 for q in ort)));c=n('HueSaturation',{'Color':rs,'Saturation':.34,'Value':.80}).outputs[0];tb=n.oz('taban').outputs['Fac'];c=n.mix(tb,c,n.mix(n.ara(n('TexVoronoi',{'Vector':n('VectorMath',{0:n.obj(),1:n('VectorMath',{0:n('TexNoise',{'Vector':n.obj(),'Scale':9.,'Detail':6.}).outputs[1],3:.12},operation='SCALE').outputs[0]},operation='ADD').outputs[0],'Scale':44.},feature='DISTANCE_TO_EDGE').outputs[0],.0,.05,.55,1.),(.022,.026,.030),n.mix(n.ara(n.gur(5,9),.3,.7),(.035,.045,.055),(.11,.13,.145))));M.append(n.bag(Base_Color=c,Roughness=.82,Normal=n.kab(n.mt('ADD',n('RGBToBW',{0:c}).outputs[0],n.mt('MULTIPLY',n.gur(22,8),.5)),.8,.02)))
            else:M.append(n.bag(Base_Color=(.62,.54,.40),Roughness=.35))
        s.o=ag('fil',v,d['f'],M,d['u'],d['m']);oznitelik(s.o,'gogus',np.clip(1.6*ag_[ti,0],0,1));oznitelik(s.o,'taban',1-ss(.004,.022,v[:,2]/boy))
    def poz(s,t,adim,sag=1): # adim(t) → (ileri 0–1, kaldırma 0–1); öteki üç ayak yerinde kalır
        v=s.v.copy();H=s.H;q=(v[:,0]-s.x0)/(s.x1-s.x0);z=v[:,2]/H;il,ka=adim(t);D=.75;g=.42*il*D;bacak=1-ss(.02,.40,z);hor=q>.72;gov=v[:,0]+g*(1-bacak);on=(q>.38)&(q<.60)&(v[:,1]*sag>0)&(z<.45);v[:,0]=np.where(on,v[:,0]+g*(1-bacak)+bacak*D*il,gov);v[:,2]+=np.where(on,bacak*ka*.42,0)-.02*math.sin(PI*il)*(1-bacak)
        h=np.clip((.62-z)/.55,0,1)*(q>.80)*(np.abs(s.v[:,1])<.42);v[:,1]+=h**1.6*.22*math.sin(t*1.1);v[:,0]+=h**1.6*.12*math.sin(t*.8+1);k=np.clip((np.abs(s.v[:,1])-.62)/.75,0,1)*(z>.5)*(q>.45);v[:,0]+=k**1.3*(-.16+.16*math.sin(t*1.7));return v
def bozkir(don=2.6):hafif(2);gok('minedump_flats',don,.85);isik('SUN',(-7,5,4.5),(0,0,0),3.6,(1,.80,.58),.015);h=lambda x,y:puruz(x,y)*.35*np.clip(np.hypot(x,y)/3,.12,1);toprak(h,sik(0,-60,60,420),sik(0,-60,60,420),'cracked_red_ground' if os.path.exists(V('ph/cracked_red_ground_Diffuse.jpg')) else 'dry_ground_01',.35,(.95,.86,.74),False,.02);return h
def tozlu(p,an,n=2600,s=4):y,r=damla(n,p,.20,2.2,(4,50),an,.12,s,(.001,.006),2.4,.0);tane('toz',y,r,duz('tozz',(.55,.38,.24),.95))
def fil1():
    T=SURE['fil1'];bozkir(3.05);f=Fil();ad=lambda t:(float(ss(.5,2.7,t)),math.sin(PI*float(ss(.5,2.7,t))));dyn(f.o,lambda t:f.poz(t,ad));f.o.location=(-1.6,0,-.02);tozlu((-1.6+f.x0+.49*(f.x1-f.x0)+.75,.62),2.62);sis(.008,(.40,.30,.22),(.62,.52,.44));kamera(cam(((3.6,2.0,.30),(3.2,1.8,.26)),((-.8,.2,1.75),(-.7,.2,1.55)),26,5.6,T,lambda t:4.2))
def fil2(): # ayak objektifin üstüne iner
    T=SURE['fil2'];bozkir();f=Fil();ad=lambda t:(.12+.60*float(ss(-.3,3.4,t)),math.cos(PI/2*float(ss(.2,3.45,t)))*.95+.62);dyn(f.o,lambda t:f.poz(t,ad));px=f.x0+.49*(f.x1-f.x0)+.75*.70;f.o.location=(-px,0,0);y0=.60;r=np.random.RandomState(8);n=240;c=np.c_[r.uniform(-.25,.25,n),y0+r.uniform(-.25,.25,n),r.uniform(.45,1.0,n)];t0=r.uniform(.1,3,n)
    def yy(t):u=np.maximum(t-t0,0);q=c.copy();q[:,2]=np.maximum(c[:,2]-2.*u*u,-.03);q[u<=0,2]=-.03;return q
    tane('toz',yy,r.uniform(.001,.004,n),duz('tozz',(.5,.35,.22),.95));sis(.008,(.40,.30,.22),(.62,.52,.44));kamera(cam(((.44,y0+.12,.045),(.17,y0+.05,.045)),((-.30,y0-.12,1.5),(-.04,y0-.02,1.0)),18,5.6,T,lambda t:float(lerp(1.3,.55,ss(0,3.2,t)))))
# --- 11: kırığın kenarı iyileşiyor ---
def iyilesme():
    T=SURE['iyilesme'];gok(None,0,.05,(.4,.5,.65));o,d,iy=kabukfosil();v,k,mr,R=d['v'],d['k'],d['mr'],float(d['R']);K=v[k>.6];u=K-mr;u/=np.linalg.norm(u,axis=1)[:,None];s=K[np.argmax(-u[:,1]*1.2+u[:,2]*.75-np.abs(u[:,0])*1.4)];kamera(cam((tuple(Vector(s)+Vector((-.02,.40,.20))),tuple(Vector(s)+Vector((.07,.31,.145)))),(tuple(Vector(s)+Vector((-.045,0,0))),tuple(Vector(s)+Vector((.02,0,-.004)))),72,5.6,T));isik('AREA',tuple(Vector(s)+Vector((-.6,.35,.35))),tuple(s),7,(1,.80,.60),.12,.4);isik('AREA',tuple(Vector(s)+Vector((.6,.5,.2))),tuple(s),2.2,(.5,.68,1),.2,.5);iyi=iy.outputs[0]
    def g(t):iyi.default_value=float(1.15*ss(.8,5.4,t));return 0
    ONCE.append(g)
# --- 12: çeneden kurtuluş ---
def kacis():
    T=SURE['kacis'];altisu(3.6,-5.2,0.);k=Kayman(10.);a=Kaplumbaga(1.9,True);dyn(k.o,lambda t:k.poz(1.7*float(ss(-1,.5,t))-1.55*float(ss(.95,1.22,t))+.35*float(ss(3,6,t)),.75+.3*float(ss(2,6,t)),t*1.5));har(k.o,lambda t:yon((-1.15-.16*t-1.35*float(ss(1.6,7.5,t)),.30+.9*float(ss(1.5,7.5,t)),-1.95-.65*float(ss(1.2,7.5,t))),.02+.25*float(ss(1.5,7.5,t)),-.06*float(ss(1,6,t)),.10*math.sin(t*.8)))
    yol=lambda t:.10+.55*t+1.05*float(ss(.5,2.2,t))*1.0+.16*max(0,t-1)**1.35;dyn(a.o,lambda t:a.poz(t/2.3));har(a.o,lambda t:yon((yol(t),-.05*t-.55*float(ss(1.2,6,t)),-1.75+.17*t),-.12*float(ss(.5,3,t)),.10+.05*math.sin(t*1.1),.16*math.sin(t*1.9)*math.exp(-t*.15)))
    r=np.random.RandomState(5);n=420;c=np.c_[r.normal(-.6,.5,n),r.normal(.1,.4,n),r.uniform(-2.4,-1.5,n)];t0=r.uniform(.7,2.0,n);w=r.uniform(.35,.8,n)
    def y(t):u=np.maximum(t-t0,0);q=c.copy();q[:,2]+=w*u;q[:,0]+=.05*np.sin(u*7+c[:,1]*9);q[:,2]=np.minimum(q[:,2],-.03);q[u<=0]=(0,40,-3);return q
    tane('kabarcik',y,np.where(t0>0,r.uniform(.004,.02,n),0),duz('kab',(.8,.9,.7),.05,Transmission_Weight=.8,IOR=1.1));suparca(1100,((-3,-4,-3.8),(7,3,-.4)));sis(.085,DK,DA,parilti=.7);kamera(lambda t:((yol(t)*.93+3.9-.10*t,-2.7+.05*t,-2.05+.13*t),(yol(t)*.80-.25,-.02*t,-1.74+.185*t),30,3.5,4.3))
# --- 13: izli kabukla güneşte; su hâlâ aynı su ---
def son():
    T=SURE['son'];KARSI[0]=0;gok('river_walk_1',1.5,.85);isik('SUN',(-6,4,7),(0,0,0),3.6,(1,.88,.66),.03);orman(lambda x,y:abs(x+.1)<1.8 and y<2.6,1.2,False,12);a=Kaplumbaga(1.9,True);k=Kayman(10,kuru=1.);Yk=-1.35;X=lambda t:-.2-.21*t;ip=[(X(i*.62)-.55,Yk,i*.62-3,.011) for i in range(22)];E=[(1.7,-8.2,1.0,.012),(1.7,-7.9,6.6,.02)]
    su(SX,sik(-2.5,-46,6,330),lambda x,y,t:(halka(x,y,t,ip+E),0*x));dyn(a.o,lambda t:a.poz(t/4.6));har(a.o,lambda t:yon((X(t),Yk,-.24+.012*math.sin(t*1.9)),PI-.05,.02*math.sin(t*1.9),.015*math.sin(t*1.3)));dyn(k.o,lambda t:k.poz(0,.3,t*.4));har(k.o,lambda t:yon((1.7,-7.4,-k.tepe+.15-.62*float(ss(6.3,8.8,t))),PI/2+.15,0));sis(.005,(.14,.17,.09),(.36,.40,.25));kamera(kcam(((-.55,1.25,.62),(.30,.95,.52)),((-.6,-1.4,.12),(1.1,-4.5,.08)),37,2.8,T,lambda t:float(lerp(2.75,8.4,ss(4.2,6.2,t)))))
taban=lambda a:a[:-2] if a in IKINCI else a
ONCE=[];AGIR={'su','kiyi','sayim','yedinci','batak','patlama','kus','kurban','saldiri','dis','yedi','son','kuspusu'}
F=dict(kemik=kemik,su=su_,buluntu=buluntu,kabuk=kabuk,bosluk=bosluk,kiyi=kiyi_,boy=boy,dis=dis,saldiri=saldiri,fil1=fil1,fil2=fil2,iyilesme=iyilesme,kacis=kacis,son=son)
if __name__=='__main__':
    ad,kr=sys.argv[1:3];ol=int(sys.argv[3]) if len(sys.argv)>3 else 100;orn=int(sys.argv[4]) if len(sys.argv)>4 else 48;n=round(SURE[ad]*FPS)
    if os.environ.get('KART') and taban(ad) in AGIR: # Colab: ağaçlı 5 sahne birden 40 GB kartı doldurdu
        import fcntl,time;yer=[open(f'/tmp/agir{i}','w') for i in range(3)]
        def al(y):
            try:fcntl.flock(y,fcntl.LOCK_EX|fcntl.LOCK_NB);return True
            except BlockingIOError:return False
        while not any(al(y) for y in yer):time.sleep(5)
    kur(ol,orn)
    if ad not in F:import sahne2;import sahne3,sahne4,sahne5;F.update(sahne5.F5);F.update(sahne2.F2);F.update(sahne4.F4);F.update(sahne3.F3);ONCE=sahne2.S.ONCE
    if ad in IKINCI:
        import ortak;P,H,mm,fs,o=IKINCI[ad];SURE[ad[:-2]]=max(SURE[ad],SURE[ad[:-2]]);ortak.ACI.append(cam(P,H,mm,fs,SURE[ad],(lambda t:o) if o else None))
    F[taban(ad)]();cik=f'bl/{ad}';os.makedirs(cik,exist_ok=True)
    if kr=='k':
        for t in(.3,SURE[ad]*.5,SURE[ad]-.3): # önü kapanıyor mu, kamera bir şeyin içinde mi
            i=int(t*FPS);[g(t) for g in ONCE];hazir(i);sc=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get();c=sc.camera;fr=[c.matrix_world@v for v in c.data.view_frame(scene=sc)];o=c.matrix_world.translation;fd=c.data.dof.focus_distance;Y=[]
            for a in np.linspace(.03,.97,20):
                for b in np.linspace(.03,.97,12):p=fr[0].lerp(fr[3],a).lerp(fr[1].lerp(fr[2],a),b);v=sc.ray_cast(dg,o,(p-o).normalized());Y.append(((v[1]-o).length/fd,v[4].name) if v[0] else (99,'-'))
            Y.sort();yk=[y for y in Y if y[0]<.45];print('KARE ön',ad,round(t,1),'yakın engel %%%d'%(100*len(yk)/len(Y)),'en yakın',round(Y[0][0],2),Y[0][1],'DIKKAT' if len(yk)>.22*len(Y) or Y[0][0]<.06 else 'tamam',flush=True)
        from mathutils.bvhtree import BVHTree
        def dn(o,t):
            f=next((g for a,g,_ in DYN if a==o),None);v=f(t) if f else np.array([q.co[:] for q in o.data.vertices]);m=next((g(t) for a,g in HAR if a==o),o.matrix_world);m=np.array(m);return v@m[:3,:3].T+m[:3,3]
        C=[o for o in bpy.data.objects if o.name.split('.')[0] in('kayman','kayman_dev','kaplumbaga','fil','kemik','fosil','tembel') and any(a==o for a,*_ in DYN+HAR)];son_={}
        for o in C:
            P=[dn(o,i/FPS) for i in range(n)];D=np.array([np.abs(P[i+1]-P[i]).max() for i in range(n-1)]);I_=np.array([np.abs(P[i+1]-2*P[i]+P[i-1]).max() for i in range(1,n-1)]);son_[o.name]=P;print('KARE hareket',ad,o.name,'en hızlı %.3f m (kare %d), en sert %.3f (kare %d), ortanca %.3f'%(D.max(),D.argmax(),I_.max(),I_.argmax()+1,np.median(I_)),flush=True)
        ik=next(((a,b) for a,b in(('kayman','kaplumbaga'),('kayman','tembel'),('kayman','kayman_dev')) if a in son_ and b in son_),None)
        if ik:
            f=[[tuple(q.vertices) for q in bpy.data.objects[a].data.polygons] for a in ik];print('KARE değen kareler',ad,[(i,len(BVHTree.FromPolygons(son_[ik[0]][i].tolist(),f[0]).overlap(BVHTree.FromPolygons(son_[ik[1]][i].tolist(),f[1])))) for i in range(0,n,6)],flush=True)
        sys.exit()
    L=range(int(kr.split('/')[0]),n,int(kr.split('/')[1])) if '/' in kr else [min(n-1,int(float(x)*FPS)) for x in kr.split(',')]
    for i in L:
        [g(i/FPS) for g in ONCE];ciz(i,cik)
        if '/' in kr:import bpy;from PIL import Image;p=f'{cik}/{i:04d}';Image.open(p+'.png').convert('RGB').save(p+'.jpg',quality=97,subsampling=0);os.remove(p+'.png')
    import resource;print('::notice::RAM %d MB'%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024),flush=True)
