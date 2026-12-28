# İkinci grup: kurban, pusu, kazi, izdis, yedi, supheli, olcu, genc, daglar, gece  (süreler sahne.py SURE içinde)
import sahne as S
from sahne import *
from ek import *
from ortak import _iv,_if
SURE=S.SURE;F2={}
def sahne(f):F2[f.__name__]=f;return f
KG=(26362,26233) # kaymanın göz köşeleri
def gozparla(k,poz,yer,g,renk=(1.,.34,.06),r=.030): # göz ışıması: başla birlikte gider; g(t) güç
    m=N('gozisi');e=m('Emission',{'Color':renk,'Strength':0.});out=next(q for q in m.t.nodes if q.type=='OUTPUT_MATERIAL');m.t.links.new(e.outputs[0],out.inputs[0]);S.ONCE.append(lambda t:setattr(e.inputs['Strength'],'default_value',float(g(t))) or 0);v=poz(0.) if callable(poz) else poz;olc=k.LS/10.
    for j in KG:
        p=v[j]*1.;a,b=np.meshgrid(np.linspace(0,PI,9),np.linspace(0,2*PI,14,endpoint=False),indexing='ij');q=np.stack([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)],-1).reshape(-1,3)*r*olc**.8;i=np.arange(8*14);f=np.stack([i,i+14,i//14*14+14+(i+1)%14,i//14*14+(i+1)%14],-1);o=ag('goz',q,f,[m.m]);p=p+np.array([.012,np.sign(p[1])*.010,.006])*olc
        har(o,(lambda p:lambda t:yer(t)@Matrix.Translation(p))(Vector(p)))
def bacak(s,yer,yaw,fz,ek={}): # ayakları zemine oturtur
    c,n=math.cos(yaw),math.sin(yaw);A={}
    for q in('oS','oG','aS','aG'):
        d=np.array(ek.get(q,(0,0,0)),float);p=(s.J[q][2]+d)*s.k;x,y=yer[0]+c*p[0]-n*p[1],yer[1]+n*p[0]+c*p[1];d[2]+=(float(fz(np.array(x),np.array(y)))-yer[2])/s.k;A[q]=tuple(d)
    return A
def adim(fi,gen=.60,kal=.16): # yürüyüş: fi döngü; en çok bir ayak havada
    A={}
    for q,o in(('aS',0.),('oS',.25),('aG',.5),('oG',.75)):
        p=(fi+o)%1
        if p<.78:A[q]=(gen*(.5-p/.78),0,0)
        else:u=(p-.78)/.22;A[q]=(gen*(-.5+float(ss(0,1,u))),0,kal*math.sin(PI*u))
    return A
NEHIR=dict(don=1.05,g=.70)
def nehir(kac,yog=1.2,toh=5,gun=(7,1.5,5),arka=True):
    KARSI[0]=1;gok('river_walk_1',NEHIR['don'],NEHIR['g']);isik('SUN',gun,(0,0,0),3.6,(1,.86,.64),.03);orman(kac,yog,arka,toh)
    if not arka:sac(['shrub_02','shrub_04','fern_02','pachira_aquatica_01','calathea_orbifolia_01'],150,(-26,26),(-33,-26.5),kiyi,(.8,1.9),toh+4,.0);sac(['root_cluster_01','dry_branches_medium_01','stone_01'],30,(-24,24),(-28,-25.5),kiyi,(.8,1.8),toh+5,-.1)
XS,YS=-.55,-1.15 # tembelin durduğu yer
zy=lambda x,y=YS:float(np.mean([kiyi(np.array(x+a),np.array(y+b)) for a in(-.5,0,.5) for b in(-.2,.2)]))
def yurur(s,t,T1=4.0,n=1.75): # n döngüde gelir, durur, başını suya eğer
    fi=n*float(1-(1-cl(t/T1))**1.7) if t<T1 else n;yol=.60*s.k/.78*(fi-n);x=XS+yol;y=YS;z=zy(x);e=float(ss(T1-.4,T1+2.2,t));A=adim(fi)
    if fi==n:pass
    return dict(yer=(x,y,z),yon=0.,egim=-.10*e,bas=-.06-.62*e+.03*math.sin(t*1.7)*(1-e)+.03*math.sin(t*2.6)*e,basy=.10*math.sin(t*.9)*(1-e*.6),kuy=.04*math.sin(t*1.2),kuyy=.09*math.sin(t*.8),yat=.02*math.sin(2*PI*fi*2)*(1-e),ayak=bacak(s,(x,y,z),0.,kiyi,A))
def ayakhalka(s,hal,T,a=.014):
    K=[]
    for i in range(int(T*24)):
        t=i/24;h0,h1=hal(t),hal(t+1/24)
        for q in h0['ayak']:
            u0,u1=h0['ayak'][q][2],h1['ayak'][q][2];f=lambda h:h['ayak'][q][2]-0
            if abs(u1-u0)>.012 and i%3==0:p=(s.J[q][2]+np.array(h0['ayak'][q]))*s.k;K.append((h0['yer'][0]+p[0],h0['yer'][1]+p[1],t,a))
    return K
@sahne
def kurban():
    T=SURE['kurban'];nehir(lambda x,y:abs(x-.1)<2.1 and y<3.0,arka=False);s=Tembel(.95);s.hal=lambda t:yurur(s,t);H=[(XS-1.2-i*.02,YS+.1,i*.5-3,.008) for i in range(8)]+ayakhalka(s,s.hal,T)+[(XS+1.02*.95,YS+.03,5.6+i*.45,.007) for i in range(6)]
    su(SX,sik(-1.6,-46,6,360),lambda x,y,t:(halka(x,y,t,H),0*x));sis(.005,(.14,.17,.09),(.34,.38,.24));kamera(kcam(((.75,2.75,.95),(.05,2.15,.72)),((-.85,-1.1,.34),(-.35,-1.15,.24)),36,4.,T,lambda t:float(lerp(4.0,3.35,t/T))))
@sahne
def pusu(gercek=False): # gercek: su fizik hesabından gelir (sahne3.patlama)
    T=SURE['pusu'];TB=1.72;nehir(lambda x,y:x<-1.2 and y<2.4 or abs(x+.2)<1.6 and y<1.2,gun=(.5,7,5.5));s=Tembel(.95);k=Kayman(4.1,kuru=.5);z0=zy(XS);yaw=.86;il=Vector((math.cos(yaw),math.sin(yaw),0));du=lambda t:yurur(s,20.+t)
    inc=(s.J['aG'][1]*.45+s.J['aG'][2]*.55)*s.k;isir=Vector((XS+inc[0],YS+inc[1],0.));kap=lambda t:.05+1.75*float(ss(1.02,1.50,t))-1.42*float(ss(1.54,TB,t))
    def uc(t): # burun ucu: bekler, fırlar, ısırır, dibe çeker
        a=float(ss(.95,TB,t));g=float(ss(TB+.12,TB+3.4,t));sal=.10*math.sin((t-TB)*7.5)*float(ss(TB+.2,TB+.7,t))*(1-.6*g);p=isir+il*.27-il*(2.7*(1-a)+1.15*g);p+=Vector((-il.y,il.x,0))*sal;p.z=-k.tepe-.20+.33*a+.10*float(ss(0,.8,t))*(1-a)+.13*float(ss(TB-.35,TB+.1,t))-.10*g;return p
    def hal(t):
        h=du(t);b=float(ss(TB-.10,TB+.35,t));g=float(ss(TB+.12,TB+3.4,t));c=uc(t)-uc(TB) if t>TB else Vector((0,0,0));e=h['ayak'];x,y,z=h['yer'];sar=math.sin((t-TB)*8.5)*float(ss(TB,TB+.4,t))*(1-.5*g);by=c*.80;yo=.20*g+.05*sar;h.update(yer=(x+by.x,y+by.y,z-.05*g),yon=yo,egim=-.10+.27*b-.10*g+.035*sar,yat=-.10*b+.06*sar,bas=h['bas']+.72*b+.10*sar,basy=-.45*b+.12*sar,kuyy=.3*b*math.sin(t*6),nefes=.02*math.sin(t*9)*b)
        R=don((0,0,1),yo);yy=np.array(h['yer']);A={}
        for q in('oS','oG','aS'): # basan ayaklar çamurda sürüklenir
            w0=np.array([x,y,z])+(s.J[q][2]+np.array(e[q]))*s.k;w=w0+np.array(by)*(.78 if q!='aS' else .9);w[2]=float(kiyi(np.array(w[0]),np.array(w[1])))+s.J[q][2][2]*s.k+.05*abs(sar)*(q!='aS')*b;A[q]=tuple((R.T@(w-yy))/s.k-s.J[q][2])
        w=np.array([x,y,z])+(s.J['aG'][2]+np.array(e['aG']))*s.k+np.array(c)+np.array([0,0,.06*b]);A['aG']=tuple((R.T@(w-yy))/s.k-s.J['aG'][2]);h['ayak']=A;return h
    s.hal=hal;dyn(k.o,lambda t:k.poz(kap(t),.16+.20*float(ss(.8,1.4,t)),t*1.5+3*float(ss(.9,2,t))));har(k.o,lambda t:yon(uc(t),yaw,.09*float(ss(1.0,1.5,t))-.10*float(ss(TB,TB+1.,t)),.35*math.sin((t-TB)*3.2)*float(ss(TB+.3,TB+1.2,t))))
    mt=damlamt();c=(isir.x-.15,isir.y-.15);pusu.K=dict(T=T,TB=TB,k=k,s=s,merkez=c)
    if gercek=='kati':return
    for n,p,an,h,ac,sr,sd in(() if gercek else ((2600,(c[0]-.5,c[1]-.6),1.12,4.2,(35,84),.45,1),(5200,c,TB-.14,5.2,(25,86),.45,2),(3200,(c[0]-.2,c[1]-.25),TB+.35,3.8,(20,80),1.1,3),(2600,(c[0]-.6,c[1]-.65),TB+1.3,3.2,(20,80),1.6,4))):y,r=damla(n,p,.30,h,ac,an,sr,sd,(.0018,.009));tane('d',y,r,mt)
    B=[(XS+1.0,YS,i*.45-3,.006) for i in range(9)]+[(c[0]-.5,c[1]-.6,1.05,.10),(c[0],c[1],TB-.1,.17),(c[0]-.3,c[1]-.3,TB+.5,.12),(c[0]-.5,c[1]-.5,TB+1.2,.10),(c[0]-.7,c[1]-.7,TB+2,.08)]
    def dalga(x,y,t):
        r=np.hypot(x-c[0]+.2,y-c[1]+.2);u=max(0,t-1.1);k_=np.exp(-(r/(.30+.85*u**.8+.01))**4)*min(1,u*3)*math.exp(-u/3.);cal=sum(np.sin((x*math.cos(q)+y*math.sin(q))*f-t*math.sqrt(9.8*f)+q*5)/f**.75 for q,f in((.3,5.1),(1.5,6.7),(2.8,8.9),(4.1,11.8),(5.2,14.7),(.9,18.1),(3.5,23.3)));return halka(x,y,t,B)+.075*k_*cal,k_*.60*(.6+.9*np.clip(cal,-.4,.8))
    su(sik(-.9,-42,42,420),sik(-1.5,-46,6,380),dalga) if not gercek else gercek(lambda x,y,t:halka(x,y,t,B[:9]));sis(.005,(.14,.17,.09),(.34,.38,.24));kamera(kcam(((-3.75,.75,.80),(-3.55,.35,.66)),((-.85,-1.30,.30),(-1.25,-1.65,.22)),30,4.,T,lambda t:float(lerp(3.4,3.35,t/T))))
@sahne
def kazi():
    T=SURE['kazi'];gok('river_walk_1',2.3,.62);isik('SUN',(5,3.5,4.2),(0,0,0),3.8,(1,.84,.62),.02);L,W=1.55,.95
    def h(x,y):
        k=.05*np.sin(x*3.1+1)+.04*np.sin(y*4.3)+.02*np.sin(x*9+y*7);ic=ss(-.045,.045,np.minimum(L+k-np.abs(x),W+k-np.abs(y)));yig=.55*np.exp(-((x-2.9)/.8)**2-((y+1.2)/1.0)**2);return .10*puruz(x*2,y*2)*3+puruz(x,y)*.25-.34*ic+yig+.05*np.exp(-((np.minimum(L-np.abs(x),W-np.abs(y))+.12)/.10)**2)
    toprak(h,np.unique(np.r_[np.linspace(-2.2,2.2,760),sik(0,-24,24,220)]),np.unique(np.r_[np.linspace(-1.5,1.5,560),sik(0,-24,24,220)]),'brown_mud_dry',.55,(.92,.74,.56),False,.02,True)
    d=np.load(V2('iskelet.npz'));v=d['v']/1000.;v=np.c_[-v[:,1],v[:,0]-.09,v[:,2]]*.62;R=don((0,0,1),.10)@don((1,0,0),1.32);v=(v-[-.05,0,.10])@R.T;v[:,2]*=.86;al=np.quantile(v[:,2],.40);v+=[.05,.05,-.36-al]
    n=N('fosilk');g=n.gur(7,9);ck=n.gur(28,8);c=n.mix(n.ara(g,.3,.7),(.16,.095,.05),(.50,.36,.22));c=n.mix(n.ara(ck,.56,.68),c,(.07,.04,.022));tz=n.ara(n.mt('ADD',n('SeparateXYZ',{0:n.dun()}).outputs[2],n.mt('MULTIPLY',n.gur(9,8),.16)),-.17,-.27);c=n.mix(tz,c,n.mix(n.gur(12,8),(.17,.11,.065),(.30,.20,.12)));ag('iskelet',v,d['f'],[n.bag(Base_Color=c,Roughness=n.ara(g,.3,.7,.5,.85),Normal=n.kab(n.mt('ADD',n.gur(60,8),n.mt('MULTIPLY',ck,.8)),.55,.006))])
    # ip karelaj, kazıklar, fırça, ölçü çubuğu
    ah=N('ahsap');ah.bag(Base_Color=ah.mix(ah.ara(ah('TexNoise',{'Vector':ah('Mapping',{'Vector':ah.obj(),'Scale':(6,60,60)}).outputs[0],'Scale':1.,'Detail':6.}).outputs[0],.35,.65),(.22,.12,.055),(.46,.29,.15)),Roughness=.55);ip=duz('ip',(.72,.68,.58),.9);me=duz('metal',(.55,.53,.50),.32,Metallic=1.);kil=duz('kil',(.13,.09,.05),.7)
    def boru(a,b,ra,rb,m,ns=14,k=2,sar=0.):
        a,b=map(np.array,(a,b));d_=b-a;e=np.cross(d_,[0,0,1.]);e=e if np.linalg.norm(e)>1e-6 else np.array([1.,0,0]);e/=np.linalg.norm(e);w=np.cross(d_,e);w/=np.linalg.norm(w);t=np.linspace(0,1,k);q=np.linspace(0,2*PI,ns,endpoint=False);rr=(ra(t) if callable(ra) else lerp(ra,rb,t));V_=(a+t[:,None]*d_-np.array([0,0,1.])*(sar*4*t*(1-t))[:,None])[:,None]+rr[:,None,None]*(np.cos(q)[:,None]*e+np.sin(q)[:,None]*w);V_=np.concatenate([V_.reshape(-1,3),[a,b-[0,0,0]]]);i=np.arange(ns);j=(i+1)%ns;f=[np.c_[u*ns+i,u*ns+j,(u+1)*ns+j,(u+1)*ns+i] for u in range(k-1)]+[np.c_[i*0+k*ns,j,i,i],np.c_[i*0+k*ns+1,(k-1)*ns+i,(k-1)*ns+j,(k-1)*ns+j]];return ag('boru',V_,np.concatenate(f)[:,:],[m])
    def ipz(a,b): # ip iki kazığın ucuna bağlı, arada toprağa değmez
        t=np.linspace(0,1,60);X=a[0]+t*(b[0]-a[0]);Y=a[1]+t*(b[1]-a[1]);H_=h(X,Y);z0,z1=H_[0]+.14,H_[-1]+.14;e=max(0.,float((H_+.035-(z0+t*(z1-z0))).max()));boru((*a,z0+e),(*b,z1+e),.0022,.0022,ip,6,30,.012);return e
    for x in(-1.72,-.57,.57,1.72):
        for y in(-1.12,1.12):z=float(h(np.array(x),np.array(y)));boru((x,y,z-.06),(x+.006,y,z+(.34 if x>1 else .17)),.013,.012,ah.m)
        ipz((x,-1.12),(x,1.12))
    for y in(-1.12,1.12):ipz((-1.72,y),(1.72,y))
    fx,fy=-.98,.62;fz=float(h(np.array(fx),np.array(fy)))+.020;fa=np.array([fx,fy,fz]);u=np.array([math.cos(.6),math.sin(.6),.0]);boru(fa,fa+u*.17+[0,0,.004],lambda t:.0085+.006*np.sin(t*PI*.9+.35)**2,0,ah.m,16,14);boru(fa-u*.032,fa+u*.004,.0135,.0125,me,16,2)
    r=np.random.RandomState(3);nt=1600;w=np.cross(u,[0,0,1.]);a=r.uniform(0,2*PI,nt);q=np.sqrt(r.uniform(0,1,nt))*.012;P=fa-u*.030+np.outer(q*np.cos(a),w)+np.outer(q*np.sin(a)*.6,[0,0,1.]);D=-u*.055*r.uniform(.85,1.05,nt)[:,None]+np.outer(q*np.cos(a)*.6,w)+np.outer(-.006*r.uniform(0,1,nt),[0,0,1.]);ya=np.outer(np.full(nt,.0005),w);ag('kil',np.stack([P-ya,P+ya,P+D],1).reshape(-1,3),np.arange(nt*3).reshape(-1,3),[kil])
    for i in range(5):x=-.55+i*.1;zz=float(h(np.array(-.3),np.array(-.70)))+.008;ag('olcu',[(x+a_*.1,-.72+b*.03,zz+c_*.007) for a_ in(0,1) for b in(0,1) for c_ in(0,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],[duz('ol%d'%(i%2),(.75,.73,.68) if i%2 else (.02,.02,.02),.5)])
    sac(['grass_medium_01','grass_medium_02','fern_02','weed_plant_02','nettle_plant'],170,(-9,9),(-11,-2.4),h,(.7,1.5),7,-9,lambda x,y:math.hypot(x-2.9,y+1.2)<1.6,.03);sac(['stone_01','sand_rocks_small_01','dry_branches_medium_01'],26,(-4,4),(-3,1.6),h,(.2,.5),8,-9,lambda x,y:abs(x)<2.0 and abs(y)<1.35,.02);sis(.012,(.16,.17,.10),(.42,.44,.30));kamera(cam(((-1.75,1.55,.62),(-.35,1.50,.40)),((-.25,-.05,-.30),(.55,-.10,-.24)),35,4.,T))
def kirik(ad,yer,r,mt): # köşeli kırıntı
    n=len(r);q=np.random.RandomState(1);w=_iv[None]*q.uniform(.45,1.5,(n,12,1))*q.uniform(.5,1.3,(n,1,3));w[...,2]*=.6;f=(_if[None]+np.arange(n)[:,None,None]*12).reshape(-1,3);g=lambda t:(yer(t)[:,None]+w*np.asarray(r)[:,None,None]).reshape(-1,3);o=ag(ad,g(0),f,[mt]);o.data.polygons.foreach_set('use_smooth',np.zeros(len(f),bool));return dyn(o,g)
@sahne
def izdis(): # diş kemiğe basar, çekilir; ortasında ince çizgi olan iz kalır
    T=SURE['izdis'];gok(None,0,.004,(.5,.6,.8));nx,ny=620,420;X,Y=np.linspace(-.075,.075,nx),np.linspace(-.045,.045,ny);x,y=np.meshgrid(X,Y,indexing='ij');i=np.arange(nx*ny).reshape(nx,ny);f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);r=np.random.RandomState(5);z0=-y*y/.11
    for j in range(9):k=r.normal(0,1,2)*(45*1.32**j);z0=z0+.0007/1.55**j*np.sin(x*k[0]+y*k[1]+r.uniform(0,6))
    bas=lambda t:float(ss(1.3,2.7,t));cik=lambda t:float(ss(3.1,4.4,t));eg=.12
    def iz(px,py,w,d,a,p):
        c,s_=math.cos(a),math.sin(a);u=((x-px)*c+(y-py)*s_)/w;v=(-(x-px)*s_+(y-py)*c)/(w*.86);q=np.sqrt(u*u+v*v);ku=.10*np.sin(9*np.arctan2(v,u)+3)+.06*np.sin(17*np.arctan2(v,u));ic=np.clip(1-q*(1+ku*.5),0,1)**.9;return p*(-d*ic+d*.13*np.exp(-((q-1.13-ku*.4)/.16)**2)-d*.34*np.exp(-(v/.060)**2)*(q<1.18)*np.clip(1.25-q,0,1))
    es=[(-.044,.008,.0032,.0019,.5,1),(-.030,.011,.0040,.0030,.45,1),(.032,.010,.0036,.0024,.35,1),(.046,.006,.0028,.0015,.3,1)];z1=z0+sum(iz(*e) for e in es);izz=iz(0,.0,.0066,.0050,.42,1.)
    def g(t):return np.stack([x,y,z1+izz*bas(t)],-1).reshape(-1,3)
    m=N('kemik2');a_=m.oz('oyuk').outputs['Fac'];gg=m.gur(26,9);c=m.mix(m.ara(gg,.3,.7),(.20,.135,.08),(.52,.41,.28));ck=m('TexNoise',{'Vector':m('Mapping',{'Vector':m.obj(),'Scale':(18,170,170)}).outputs[0],'Scale':1.,'Detail':6.}).outputs[0];ck=m.ara(m.mt('ABSOLUTE',m.mt('SUBTRACT',ck,.5)),.0,.016);ck=m.mt('MAXIMUM',ck,m.ara(m.gur(15,3),.42,.52));c=m.mix(ck,(.06,.036,.02),c);c=m.mix(m.ara(a_,.0004,.004),c,(.085,.045,.022));o=ag('kemik2',g(0),f,[m.bag(Base_Color=c,Roughness=m.ara(gg,.3,.7,.42,.68),Subsurface_Weight=.10,Subsurface_Scale=.003,Normal=m.kab(m.mt('ADD',m.mt('ADD',m.gur(520,6),m.gur(1700,3)),m.mt('MULTIPLY',ck,.8)),.42,.0007))]);oznitelik(o,'oyuk',np.zeros(nx*ny));sb=-(z1-z0).ravel()
    def gk(t):
        if abs(t-T0[0]-1/FPS)<1e-6:o.data.attributes['oyuk'].data.foreach_set('value',np.maximum(sb-(izz*bas(t)).ravel(),0).astype(np.float32))
        return g(t)
    dyn(o,gk) # diş: konik, iki kenarında ince sırt
    nr,ns=90,96;t_=np.linspace(0,1,nr);p=np.linspace(0,2*PI,ns,endpoint=False);TT,PP=np.meshgrid(t_,p,indexing='ij');R=.0135*(TT**.72)*(1-.16*TT)+.0004;R=R*(1+.055*np.exp(-((np.minimum(np.abs(PP-0),2*PI-PP))/.07)**2)+.055*np.exp(-((PP-PI)/.07)**2)+.010*np.sin(PP*22)*np.clip(TT*2,0,1));eg_=.012*TT**2;q=np.stack([R*np.cos(PP)*1.05+eg_,R*np.sin(PP)*.92,TT*.062],-1).reshape(-1,3);i=np.arange((nr-1)*ns);ff=np.stack([i,i+ns,i//ns*ns+ns+(i+1)%ns,i//ns*ns+(i+1)%ns],-1)
    n=N('dis2');yk=n('SeparateXYZ',{0:n.obj()}).outputs[2];gn=n('TexNoise',{'Vector':n('Mapping',{'Vector':n.obj(),'Scale':(420,420,26)}).outputs[0],'Scale':1.,'Detail':6.}).outputs[0];c=n.mix(n.ara(yk,.010,.055),(.72,.65,.49),(.44,.33,.19));c=n.mix(n.ara(gn,.52,.80,0,.30),c,(.30,.20,.10));do=ag('disbuyuk',q,ff,[n.bag(Base_Color=c,Roughness=n.ara(gn,.3,.7,.16,.34),Subsurface_Weight=.15,Subsurface_Scale=.004,Coat_Weight=.45,Coat_Roughness=.05,Normal=n.kab(gn,.30,.0004))]);zt=float(z1[nx//2,ny//2])
    har(do,lambda t:yon((.0,0,zt+.0265*(1-float(ss(-.3,1.35,t)))+.0004-.0056*bas(t)+.047*cik(t)+.030*float(ss(3.4,5.,t))),.42,.0,.0))
    r=np.random.RandomState(2);nk=70;a=r.uniform(0,2*PI,nk);ro=r.uniform(.0062,.0105,nk);t0=r.uniform(1.6,2.7,nk);hh=np.array([float(z1[int((ro_*math.cos(a1)+.075)/.15*(nx-1)),int((ro_*math.sin(a1)+.045)/.09*(ny-1))]) for ro_,a1 in zip(ro*1.35,a)])
    def kir(t):u=np.clip((t-t0)/.22,0,1);rr=ro*(1+.35*u);z=hh+.0002+.0035*4*u*(1-u)-.004*(u<=0);return np.c_[rr*np.cos(a),rr*np.sin(a),z]
    kirik('kirinti',kir,r.uniform(.00018,.00055,nk),duz('kr',(.46,.36,.25),.8));isik('AREA',(-.16,.10,.075),(0,0,0),.42,(1,.82,.60),.03,.14);isik('AREA',(.16,.06,.05),(0,0,0),.10,(.50,.68,1),.05,.14);isik('AREA',(-.02,-.05,.16),(0,0,.01),.10,(1,.94,.86),.06,.06)
    kamera(cam(((-.052,-.108,.078),(-.010,-.044,.092)),((.0,.004,.012),(.0,.001,-.002)),70,8.,T,lambda t:float(lerp(.137,.104,ss(1.5,T,t)))))
def gece_gok(g=1.):gok(None,0,g*3.2,(.010,.017,.030));isik('SUN',(-6,-9,9),(0,0,0),1.15,(.55,.72,1.),.05)
@sahne
def yedi(): # yedi çift göz
    T=SURE['yedi'];KARSI[0]=1;gece_gok(1.5);orman(lambda x,y:abs(x)<2.2 and y<3.2,.9,True,9);D=[(-.55,-4.6,4.0,.05,1.0),(1.55,-6.2,5.4,-.12,1.9),(-2.5,-7.4,3.0,.22,2.6),(3.9,-9.4,4.6,-.28,3.2),(-.4,-10.6,6.0,.03,3.8),(-5.2,-12.2,5.0,.30,4.3),(2.0,-14.5,7.6,-.06,5.0)];K=[]
    for j,(x,y,b,a,t0) in enumerate(D):
        k=Kayman(b,kuru=.2);p=k.poz(0.,.2,j);n=len(p);k.o.data.vertices.foreach_set('co',p.astype(np.float32).ravel());k.o.data.update();al=PI/2+a
        yr=(lambda k,x,y,al,j,t0:lambda t:yon((x+.03*math.sin(t*.5+j),y+.035*t,-k.tepe-.30*k.LS/10+.44*k.LS/10*float(ss(t0-1.6,t0+.6,t))+.012*math.sin(t*1.1+j*2)),al,.02))(k,x,y,al,j,t0);har(k.o,yr);gozparla(k,p,yr,(lambda t0,j:lambda t:7.5*float(ss(t0,t0+.35,t))*(1-.95*math.exp(-((t-t0-2.1-j*.13)/.07)**2)))(t0,j),r=.040)
    H=[(x,y+.3,t0-1.1,.010*b/4) for x,y,b,a,t0 in D];su(SX,sik(-5,-46,6,340),lambda x,y,t:(halka(x,y,t,H),0*x));sis(.030,(.018,.030,.046),(.046,.074,.112));kamera(kcam(((-.25,.70,.70),(.25,-.45,.56)),((.1,-6,.05),(.15,-7.5,.05)),34,2.8,T,lambda t:float(lerp(6.0,8.5,ss(1.5,4,t)))))
_KF=[]
def kafa(ad,Lf=1.,Wf=1.,Hf=1.,boy=1.,uc=1.): # tarama → tür: burun boyu, eni, yüksekliği
    if not _KF:
        d=np.load(V2('kafa.npz'));v,i=np.unique(np.round(d['v'],3),axis=0,return_inverse=True);i=i.ravel();_KF.append((v,i[d['f']],d['u']))
    v,f,u=_KF[0];v=v.copy();s_=np.clip((60-v[:,1])/235,0,1);g=ss(0,1,s_)[:,None][:,0];y=np.where(v[:,1]<60,60-(60-v[:,1])*Lf,v[:,1]);x=v[:,0]*(1+(Wf-1)*g)*(1+(uc-1)*ss(.72,1.,s_));mz=70;z=v[:,2]-(v[:,2].min());z=z*(1+(Hf-1)*g);q=np.c_[-y,x,z]*boy/335.;q-=[(q[:,0].min()+q[:,0].max())/2,0,q[:,2].min()]
    n=N('kafa'+ad);c=n.res('../varlik2/kafa0.png');g_=n.gur(6,8);c=n.mix(1.,c,n.mix(n.ara(g_,.3,.7),(.50,.36,.24),(.92,.76,.56)),blend_type='MULTIPLY');return ag('kafa'+ad,q,f,[n.bag(Base_Color=c,Roughness=n.ara(g_,.3,.7,.42,.7),Normal=n.kab(n.gur(90,8),.35,.0025))],u)
@sahne
def supheli(): # dört kafatası; ışıklar tek tek söner, biri kalır
    T=SURE['supheli'];gok(None,0,.003,(.4,.5,.65));m=N('masa');g=m.gur(3,9);ag('masa',[(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],[m.bag(Base_Color=(.012,.012,.013),Roughness=m.ara(g,.3,.7,.50,.64),Normal=m.kab(m.gur(60,6),.1,.002))])
    D=[('ince',dict(Lf=1.75,Wf=.30,Hf=.42,boy=.84),-1.95,1.7),('kisa',dict(Lf=.66,Wf=1.22,Hf=.80,boy=.72,uc=1.25),-.98,2.7),('yassi',dict(Lf=1.45,Wf=1.12,Hf=.36,boy=.84,uc=1.35),.08,3.7),('dev',dict(Lf=1.04,Wf=1.16,Hf=1.16,boy=1.04),1.50,99)]
    for ad,k,x,t0 in D:
        o=kafa(ad,**k);o.matrix_world=Matrix.LocRotScale((x,.10 if ad!='dev' else -.02,0),Euler((0,0,-PI/2+.62)),None);I=[isik('SPOT',(x-.45,-.9,1.9),(x,0,.12),190 if ad!='dev' else 330,(1,.86,.66),1.,spot_size=.62 if ad!='dev' else .80,spot_blend=.7,shadow_soft_size=.10),isik('AREA',(x+.5,1.3,.9),(x,0,.15),1.6 if ad!='dev' else 5,(.5,.68,1),.3,.7)]
        for l in I:e=l.data.energy;S.ONCE.append((lambda l,e,t0:lambda t:setattr(l.data,'energy',e*(1-float(ss(t0,t0+.30,t)))*(1+(.35*float(ss(4.0,5.5,t)) if t0>50 else 0))) or 0)(l,e,t0))
    kamera(cam(((-.20,-6.1,1.12),(1.15,-2.75,.62)),((-.16,0,.14),(1.50,0,.27)),43,5.6,T))
@sahne
def olcu(): # ışık burundan kuyruğa ilerler, yanında ayak ölçüsü
    T=SURE['olcu'];gok(None,0,.004,(.4,.5,.65));m=N('masa');g=m.gur(3,9);ag('masa',[(-90,-90,0),(90,-90,0),(90,90,0),(-90,90,0)],[(0,1,2,3)],[m.bag(Base_Color=(.014,.014,.015),Roughness=m.ara(g,.3,.7,.50,.64),Normal=m.kab(m.gur(60,6),.1,.002))]);k=Kayman(3.96,kuru=.35);dyn(k.o,lambda t:k.poz(.18+.05*math.sin(t*1.3),.05,.4));p=k.poz(.18,.05,.4);z=-float(np.quantile(p[:,2],.004));x1,x0=float(p[:,0].max()),float(p[:,0].min());har(k.o,lambda t:yon((-x0-1.98-(x1-x0-3.96)/2,.0,z)));il=lambda t:float(lerp(2.25,-2.35,ss(.5,4.6,t)))
    be=duz('be',(.80,.78,.72),.5);w=N('isik');e=w('Emission',{'Color':(1.,.62,.25),'Strength':5.});w.t.links.new(e.outputs[0],next(q for q in w.t.nodes if q.type=='OUTPUT_MATERIAL').inputs[0]);ku=lambda x,y,a,b,mt,h=.006:ag('ku',[(x+i*a,y+j*b,l*h) for i in(-.5,.5) for j in(-.5,.5) for l in(0,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],[mt])
    for i in range(14):x=1.98-i*.3048;o=ku(0,0,.012,.15 if i%13 else .30,be);har(o,(lambda x:lambda t:Matrix.LocRotScale((x,-1.12+.0,-.03+.031*float(ss(0,.25,(x+.0-il(t))))),None,None))(x))
    sr=ku(0,0,1,.010,w.m,.004);har(sr,lambda t:Matrix.LocRotScale(((1.98+max(il(t),-1.985))/2,-1.02,.004),None,(max(.002,1.98-max(il(t),-1.985)),1,1)))
    A=isik('AREA',(0,0,2),(0,0,0),60,(1,.86,.66),.16,2.2);har(A,lambda t:Matrix.LocRotScale((il(t)+.10,-.35,1.75),Vector((-.10,.35,-1.5)).to_track_quat('-Z','Y'),None));G=isik('AREA',(0,-3.6,2.6),(0,0,.2),0.,(1,.88,.72),2.4,1.2);G2=isik('AREA',(-.5,3.4,1.6),(0,0,.3),0.,(.5,.68,1),3.6,1.);S.ONCE.append(lambda t:(setattr(G.data,'energy',230*float(ss(3.9,5.4,t))),setattr(G2.data,'energy',6+34*float(ss(3.6,5.2,t)))) and 0)
    kamera(cam(((1.35,-4.1,1.15),(-.02,-5.0,1.30)),((.9,-.1,.25),(.0,-.25,.20)),41,5.6,T))
@sahne
def genc(): # önce genç, arkasından yetişkin
    T=SURE['genc'];altisu(3.6,-4.6,0.);a=Kayman(4.0);b=Kayman(10.6,ad='kayman_dev');dyn(a.o,lambda t:a.poz(.05,.42,t*3.4,.95));har(a.o,lambda t:yon((-3.4+1.75*t,-2.35+.10*t,-2.05-.05*math.sin(t*1.1)),.03+.03*math.sin(t*1.2),.02,.05*math.sin(t*1.1)));dyn(b.o,lambda t:b.poz(.10+.10*float(ss(4,7,t)),1.15,t*1.7,.95));har(b.o,lambda t:yon((-7.6+1.95*t,-.10*t+.55,-1.70-.10*math.sin(t*.7)),-.03+.02*math.sin(t*.9),.0,.03*math.sin(t*.7)))
    suparca(1100,((-6,-6,-4.4),(9,2,-.6)));sis(.072,DK,DA,parilti=.7);kamera(cam(((-1.3,-6.7,-2.75),(2.5,-7.9,-2.65)),((-1.5,-1.,-1.95),(2.6,-.4,-1.75)),24,4.,T,lambda t:float(lerp(4.6,7.4,ss(2.4,4.6,t)))))
def _alan(n,m,us,toh,lo=0.,hi=1e9): # doğal dağılımlı gürültü alanı
    r=np.random.RandomState(toh);fx=np.fft.fftfreq(n)[:,None]*n;fy=np.fft.rfftfreq(m)[None]*m*(n/m);k=np.hypot(fx,fy);k[0,0]=1;A=k**(-us)*(k>=lo)*(k<=hi);A[0,0]=0;z=np.fft.irfft2(A*np.exp(2j*PI*r.uniform(0,1,A.shape)),(n,m));return z/z.std()
@sahne
def daglar(): # And Dağları yükselir, bataklık nehre döner (1 birim = 100 m)
    T=SURE['daglar'];gok('qwantani_dusk_2',.6,.55);next(q for q in bpy.context.scene.world.node_tree.nodes if q.type=='MAPPING').inputs['Rotation'].default_value[0]=.065;isik('SUN',(-9,2.5,3.6),(0,0,0),8.5,(1,.80,.58),.012);hafif(2);nx,ny=1100,1000;X=np.linspace(-150,150,nx);Y=-60+260*np.linspace(0,1,ny)**1.45;x,y=np.meshgrid(X,Y,indexing='ij')
    def orn(z,ol):i=((x+150)/300*ol*(z.shape[0]-1))%(z.shape[0]-1);j=((y+60)/300*ol*(z.shape[1]-1))%(z.shape[1]-1);a,b=i.astype(int),j.astype(int);u,v=i-a,j-b;return z[a,b]*(1-u)*(1-v)+z[a+1,b]*u*(1-v)+z[a,b+1]*(1-u)*v+z[a+1,b+1]*u*v
    B=_alan(1024,1024,2.1,4,9);C=_alan(1024,1024,2.0,6,24);G=_alan(1024,1024,1.7,8,4)
    H=np.load('dag.npz')['h'].astype(float);q=((x+150)/300*1024)%1024;p=np.clip((y+60)/300*1024,0,1022.9);j,k=q.astype(int),p.astype(int);u,v=q-j,p-k;j1=(j+1)%1024;dag=(H[k,j]*(1-u)*(1-v)+H[k,j1]*u*(1-v)+H[k+1,j]*(1-u)*v+H[k+1,j1]*u*v)*1.35;dag=np.maximum(dag+.22*orn(C,1.7)*np.clip(dag/6,0,1),0);eteg=ss(8,60,y)*(1.2+1.6*np.clip(orn(B,1.3)+.4,0,3));ny_=lambda y:16*np.sin(y*.045+.6)+7*np.sin(y*.105+2)+2.2*np.sin(y*.24);dn=np.abs(x-ny_(y));gen=2.1+.9*np.sin(y*.07);kan=np.exp(-(dn/gen)**4);vadi=np.exp(-(dn/(11+.12*np.maximum(y,0)))**2);dag*=1-.72*vadi*np.exp(-np.maximum(y-60,0)/90)
    duzl=.30*orn(G,2.)+.16*orn(B,2.4)+.05*orn(C,2.6);tab=duzl*(1-.6*kan)+.28-1.15*kan-.10*vadi+eteg*(1-vadi*.9);i=np.arange(nx*ny).reshape(nx,ny);f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);yk=lambda t:float(.10+.90*ss(.8,T-1.2,t));sv=lambda t:float(lerp(.50,-.42,ss(1.2,T-1.5,t)))
    g=lambda t:np.stack([x,y,tab+dag*yk(t)],-1).reshape(-1,3);n=N('arazi');p=n.dun();z=n('SeparateXYZ',{0:p}).outputs[2];nz=n('SeparateXYZ',{0:n('NewGeometry').outputs['Normal']}).outputs[2];g1=n.gur(.22,9,p);g2=n.gur(2.6,7,p);ta=n('TexVoronoi',{'Vector':p,'Scale':3.4,'Randomness':1.}).outputs[0];or_=n.mix(n.ara(n.mt('ADD',g1,n.mt('MULTIPLY',g2,.4)),.5,.9),(.016,.036,.010),(.070,.098,.026));ka=n.mix(n.ara(g2,.3,.7),(.085,.070,.055),(.22,.185,.15));ku=n.mix(g2,(.20,.155,.095),(.34,.27,.17));SU_=n('Value');S.ONCE.append(lambda t:setattr(SU_.outputs[0],'default_value',sv(t)) or 0);kiy=n.ara(n.mt('SUBTRACT',n.mt('ADD',z,n.mt('MULTIPLY',g2,.12)),SU_.outputs[0]),.04,.20);c=n.mix(kiy,ku,or_);tas=n.mt('MULTIPLY',n.ara(nz,.80,.58),n.ara(z,3.,9.));tas=n.mt('MAXIMUM',tas,n.ara(n.mt('ADD',z,n.mt('MULTIPLY',g1,9.)),21.,27.));c=n.mix(tas,c,ka);kar=n.mt('MULTIPLY',n.ara(n.mt('ADD',z,n.mt('MULTIPLY',g1,11.)),26.,32.),n.ara(nz,.42,.66));c=n.mix(kar,c,(.80,.83,.88));h=n.mix(tas,n.mix(ta,(1,1,1),(0,0,0)),n.mix(g2,(0,0,0),(1,1,1)));dyn(ag('arazi',g(0),f,[n.bag(Base_Color=c,Roughness=.9,Specular_IOR_Level=.15,Normal=n.kab(h,.75,.16))]),g)
    w=N('gol');q=w.gur(5.,4,w.dun());wm=w.bag(Base_Color=(.030,.034,.020),Roughness=.06,IOR=1.33,Normal=w.kab(q,.12,.02));o=ag('gol',[(-400,-90,0),(400,-90,0),(400,320,0),(-400,320,0)],[(0,1,2,3)],[wm]);har(o,lambda t:Matrix.Translation((0,0,sv(t))));sis(.0022,(.36,.36,.38),(.56,.47,.42));kamera(cam(((-9,-56,11.5),(5,-38,15.5)),((-3,30,2.5),(4,70,14)),30,11,T,lambda t:70.))
@sahne
def gece(): # gece deresi, el feneri, iki göz
    T=SURE['gece'];KARSI[0]=0;gece_gok(3.);isik('AREA',(3,-9,7),(0,-4,0),260,(.50,.68,1.),5.);dere=lambda x,y:np.where(y>-3.6,kiyi(x,y),lerp(-.9,1.1,ss(-4.2,-6.6,y+.4*np.sin(x*.9)))+puruz(x,y));toprak(dere,sik(0,-22,22,420),sik(-1,-18,10,420,1.8),'brown_mud_leaves_01',.45,(.74,.68,.58));hafif(1,3);kac=lambda x,y:abs(x-.1)<1.35 and -4.6<y<2.8
    sac(['fern_02','calathea_orbifolia_01','anthurium_botany_01','weed_plant_02','nettle_plant','pachira_aquatica_01'],300,(-7,7),(-11,-4.7),dere,(.9,2.0),21,.10,kac);sac(['fern_02','calathea_orbifolia_01','weed_plant_02'],60,(-6,6),(.5,4),dere,(.7,1.4),22,.06,kac);sac(['root_cluster_01','root_cluster_02','dry_branches_medium_01'],10,(-6,6),(-6.4,-5.0),dere,(.8,1.5),23,-.2,lambda x,y:abs(x)<1.0);sac(['jacaranda_tree','tree_small_02','island_tree_02'],12,(-9,9),(-15,-9),dere,(.8,1.2),24,.2)
    k=Kayman(1.55,kuru=.1);yr=lambda t:yon((.42+.01*math.sin(t*.6),-3.05+.012*t,-k.tepe+.030+.004*math.sin(t*1.2)-.10*float(ss(7.6,8.6,t))),PI/2-.12,.03);p=k.poz(0.,.05,0.);k.o.data.vertices.foreach_set('co',p.astype(np.float32).ravel());k.o.data.update();har(k.o,yr)
    hed=lambda t:Vector(lerp((-2.5,-3.9,.25),(.40,-2.75,.02),ss(.9,3.5,t)))+Vector((.05*math.sin(t*1.7)+.02*math.sin(t*4.1),.03*math.sin(t*2.3),.02*math.sin(t*1.9)));el=lambda t:Vector((.42+.01*math.sin(t*1.3),1.55,1.02+.01*math.sin(t*1.8)))
    sp=isik('SPOT',(0,0,1),(0,-3,0),4200,(1,.95,.86),1.,spot_size=.62,spot_blend=1.,shadow_soft_size=.03);har(sp,lambda t:Matrix.LocRotScale(el(t),(hed(t)-el(t)).to_track_quat('-Z','Y'),None))
    def vur(t):d=(Vector(yr(t)@Vector(p[KG[0]]))-el(t)).normalized();return 9.*float(ss(.970,.994,d.dot((hed(t)-el(t)).normalized())))
    gozparla(k,p,yr,vur,(1.,.45,.10),.060);r=np.random.RandomState(6);nb=70;c=np.c_[r.uniform(-1.5,1.7,nb),r.uniform(-3.2,-1.2,nb),r.uniform(.1,1.1,nb)];fz=r.uniform(0,6.28,(nb,3));tane('sinek',lambda t:c+.16*np.sin(fz+t*np.array([1.7,2.1,2.6]))+.03*np.sin(fz*3+t*7),r.uniform(.0010,.0022,nb),duz('sinek',(.7,.65,.55),.8));H=[(.42,-2.9,i*1.6-1,.004) for i in range(7)]
    su(sik(.3,-22,22,340),sik(-2.9,-9,6,320),lambda x,y,t:(halka(x,y,t,H),0*x),(.03,.024,.012));sis(.020,(.012,.018,.027),(.030,.045,.066));kamera(cam(((.12,1.75,.92),(.30,.55,.52)),((-.5,-3.3,.10),(.42,-3.0,.04)),46,2.8,T,lambda t:float(lerp(5.,3.55,ss(2,T,t)))))
