# Beşinci grup: terör kuşu (yürüyüş) ve onu sudan izleyen timsah
import sahne2 as A2,sahne as S
from sahne import *
from ek import *
F5={};SURE=S.SURE
def sahne(f):F5[f.__name__]=f;return f
class Kus:
    """Müze modelinin ağı (tek duruş) → iki bacak ters kinematikle yürür, boyun ve baş döner, gövde tüylenir. +x ileri, z=0 yer, boy 2,7 m."""
    J={'S':((.25,1.15),(.36,.62),(.98,.13),.30),'G':((.05,1.10),(-.38,.75),(-.60,.12),-.24)} # kalça, bilek, ayak (x,z), y
    taban=Tembel.taban;tel=Tembel.tel;TC=1.30;YOL=.92;BAS=.62;hiz=YOL/(BAS*TC)
    def __init__(s,tel=120000):
        d=np.load(V2('kus.npz'));f=d['f'];f=f[d['v'][f[:,0],0]>0];v,i=np.unique(np.round(d['v'],3),axis=0,return_inverse=True);f=i.ravel()[f];q=np.unique(f);y=np.zeros(len(v),int);y[q]=np.arange(len(q));v=v[q];f=y[f];f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
        v=(v-[0,0,v[:,2].min()])*(2.7/np.ptp(v[:,2]))*[-1,-1,1];b=v[(v[:,2]>1.25)&(v[:,2]<1.75)][:,:2];c=b.mean(0);e=np.linalg.eigh(np.cov((b-c).T))[1][:,1];h=v[v[:,2]>2.3][:,:2].mean(0);e=e*np.sign((h-c)@e);v=v-[*c,0];v=np.c_[v[:,:2]@e,v[:,:2]@np.array([-e[1],e[0]]),v[:,2]];s.v,s.f,s.k=v,f,1.;x,y,z=v.T
        s.w={}
        for ad,(H,A,F,yy) in s.J.items():
            P=np.c_[x,z];H,A,F=map(np.array,(H,A,F));uz=lambda a,b:np.linalg.norm(P-a-np.clip(((P-a)@(b-a))/((b-a)@(b-a)),0,1)[:,None]*(b-a),axis=1);du,da=uz(H,A),uz(A,F);yan=(y*np.sign(yy)>-.02);W=ss(1.20,1.00,z)*yan*np.maximum(ss(.27,.17,np.minimum(du,da)),z<.85);alt=ss(-.05,.05,(P-A)@((F-A)/np.linalg.norm(F-A)-(H-A)/np.linalg.norm(H-A)));ay=ss(-.03,.07,(P-F)@np.array([1,-.25]))*(z<.34) if ad=='S' else ss(.02,-.06,z-.12)*1.;s.w[ad]=(W,alt,ay)
        n=N('kusderi');gg=n.oz('gaga').outputs['Fac'];bk=n.oz('bacak').outputs['Fac'];g=n.gur(9,8);pul=n('TexVoronoi',{'Vector':n('Mapping',{'Vector':n.obj(),'Scale':(1,1,.7)}).outputs[0],'Scale':46.}).outputs[0];c=n.mix(n.ara(g,.3,.7),(.035,.024,.016),(.085,.058,.036));c=n.mix(bk,c,n.mix(n.ara(pul,.1,.6),(.27,.20,.125),(.10,.072,.045)));cz=n('TexNoise',{'Vector':n('Mapping',{'Vector':n.obj(),'Scale':(4,30,30)}).outputs[0],'Scale':1.,'Detail':6.}).outputs[0];c=n.mix(gg,c,n.mix(n.ara(cz,.3,.7),(.30,.19,.075),(.60,.45,.22)));mt=n.bag(Base_Color=c,Roughness=n.mix(gg,(.68,)*3,(.33,)*3),Normal=n.kab(n.mt('ADD',n.mt('MULTIPLY',pul,bk),n.mt('MULTIPLY',g,.4)),.45,.006))
        s.o=ag('kus',v,f,[mt]);gaga=np.clip(ss(1.47,1.60,x+.12*(z-2.3))*(z>1.85),0,1);bac=ss(1.02,.90,z);oznitelik(s.o,'gaga',gaga);oznitelik(s.o,'bacak',bac);dyn(s.o,lambda t:s.kon(t)[0])
        m=duz('kusgoz',(.55,.24,.03),.05,Coat_Weight=1.);mk=duz('kusbebek',(.004,.003,.003),.04,Coat_Weight=1.);s.goz=[]
        yk=(np.abs(x-1.54)<.035)&(np.abs(z-2.46)<.035);a,b=np.meshgrid(np.linspace(0,PI,12),np.linspace(0,2*PI,18,endpoint=False),indexing='ij');kr=np.stack([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)],-1).reshape(-1,3);j=np.arange(11*18);kf=np.stack([j,j+18,j//18*18+18+(j+1)%18,j//18*18+(j+1)%18],-1)
        for u in(np.argmax(np.where(yk,y,-9)),np.argmin(np.where(yk,y,9))): # göz: baş yüzeyindeki noktaya bağlı
            ic=np.sign(y[u]-y[yk].mean())
            for r_,dy,mm in((.026,-.010,m),(.0135,.0085,mk)):dyn(ag('kgoz',kr*r_,kf,[mm]),(lambda u,r_,dy,ic:lambda t:kr*r_*[1,.8 if r_>.02 else .55,1]+s.kon(t)[0][u]+s.don_(t)@np.array([0,ic*dy,0]))(u,r_,dy,ic))
        # tüyler: yüzeye bağlı şeritler, geriye yatık
        r=np.random.RandomState(5);a,b,c=(v[f[:,i]] for i in range(3));mer=(a+b+c)/3;A=np.linalg.norm(np.cross(b-a,c-a),axis=1);X,Y,Z=mer.T;bas=ss(1.98,2.16,Z)*(X>.95);uzun=(.35+.65*ss(1.9,1.35,Z))*(1-.72*bas)*(1-.93*ss(1.12,.98,Z))*(1-np.clip(ss(1.28,1.38,X)*(Z>1.85),0,1));A=A*np.clip(uzun*1.3,0,1)*(1+1.6*(Z>1.6));ix=r.choice(len(f),tel,p=A/A.sum());u=np.sqrt(r.uniform(0,1,tel));q=r.uniform(0,1,tel);s.F=f[ix];s.bc=np.c_[1-u,u*(1-q),u*q];P=(v[s.F]*s.bc[...,None]).sum(1);n0=nor(v,f);nn=(n0[s.F]*s.bc[...,None]).sum(1);nn/=np.linalg.norm(nn,axis=1)[:,None]
        ak=np.tile([-1.,0,-.30],(tel,1));bo=(Z[ix]>1.65)&(X[ix]>.75);ak[bo]=(-.45,0,-1.);oy=np.stack([np.sin(P@k+e_) for k,e_ in(((9,4,7),0),((-6,11,5),2),((7,-8,10),4))],1);ak=ak+.16*oy+r.normal(0,.12,(tel,3));ak-=(ak*nn).sum(1)[:,None]*nn;ak/=np.linalg.norm(ak,axis=1)[:,None];yn=ak+nn*np.clip(.16+r.normal(0,.07,tel),.04,.5)[:,None];yn/=np.linalg.norm(yn,axis=1)[:,None];e1,e2,e3=s.taban(v[s.F]);s.yl=np.stack([(yn*e).sum(1) for e in(e1,e2,e3)],1);s.nl=np.stack([(nn*e).sum(1) for e in(e1,e2,e3)],1);s.L=.125*uzun[ix]*r.uniform(.7,1.25,tel);s.g=(.0035+.0125*uzun[ix])*r.uniform(.7,1.2,tel)
        k=5;i=np.arange(tel)[:,None]*(2*k-1);Q=np.array([(2*j,2*j+1,2*j+3) for j in range(k-2)]+[(2*j,2*j+3,2*j+2) for j in range(k-2)]+[(2*k-4,2*k-3,2*k-2)]);s.K=k;T=(i[:,None]+Q[None]).reshape(-1,3);n=N('tuy');sn=n.oz('kn').outputs['Vector'];ren=n.oz('kr').outputs['Fac'];uc=n.oz('ku').outputs['Fac'];c=n.mix(ren,(.020,.015,.012),(.21,.135,.075));c=n.mix(n.ara(uc,.55,1.),c,n.mix(1.,c,(1.7,1.55,1.35),blend_type='MULTIPLY'));kn_=n('VectorMath',{0:n('VectorMath',{0:n('VectorMath',{0:n('NewGeometry').outputs['Incoming'],3:.35},operation='SCALE').outputs[0],1:sn},operation='ADD').outputs[0]},operation='NORMALIZE').outputs[0];s.ko=ag('tuyler',s.tel(0.),T,[n.bag(Base_Color=c,Roughness=.52,Specular_IOR_Level=.35,Sheen_Weight=.2,Normal=kn_)])
        rk=np.clip(.30+.22*np.sin(P[:,0]*7+P[:,2]*5)+.22*oy[:,0]+r.normal(0,.17,tel)+.38*(P[:,2]<1.30)+.25*(bo&(P[:,0]>1.05)),0,1);oznitelik(s.ko,'kr',np.repeat(rk,2*k-1));oznitelik(s.ko,'ku',np.tile(np.r_[np.repeat(np.arange(k-1),2),k-1]/(k-1),tel));oznitelik(s.ko,'kn',np.zeros((tel*(2*k-1),3)),'FLOAT_VECTOR');s.kn=0
        def g(t):
            q=s.tel(t)
            if abs(t-T0[0]-1/FPS)<1e-6 or not s.kn:s.kn=1;s.ko.data.attributes['kn'].data.foreach_set('vector',np.repeat(s.sonn,2*k-1,0).astype(np.float32).ravel())
            return q
        dyn(s.ko,g);s._t=None
    hal=staticmethod(lambda t:dict(yer=(0,0,0),yon=0.,fi=t,bas=0.,basy=0.)) # fi: adım döngüsü
    def don_(s,t):h=s.hal(t);return don((0,0,1),h['yon']+h.get('basy',0.))
    def kon(s,t):
        if s.__dict__.get('_t')==t:return s._c
        h=s.hal(t);v=s.v.copy();fi=h['fi'];dz=.028*math.sin(4*PI*fi+.6)-.035;yal=.030*math.sin(2*PI*fi)
        # boyun ve baş
        w=ss(1.45,2.05,v[:,2])*(v[:,0]>.55);a=h.get('bas',0.)+.05*math.sin(4*PI*fi+1.2);p=np.array([.95,0,1.55]);th=a*w;C,S_=np.cos(th),np.sin(th);q=v-p;v=np.c_[q[:,0]*C+q[:,2]*S_,q[:,1],-q[:,0]*S_+q[:,2]*C]+p;w=ss(1.55,2.30,s.v[:,2])*(s.v[:,0]>.55);th=(h.get('basy',0.)-.30)*w;C,S_=np.cos(th),np.sin(th);q=v-p;v=np.c_[q[:,0]*C-q[:,1]*S_,q[:,0]*S_+q[:,1]*C,q[:,2]]+p
        v[:,2]+=dz;v[:,1]+=yal
        for ad,o in(('S',0.),('G',.5)):
            H,A,F,yy=s.J[ad];H,A,F=map(np.array,(H,A,F));W,alt,ay=s.w[ad];u=(fi+o)%1;B=s.BAS;x0=.12
            if u<B:x=x0+s.YOL*(.5-u/B);z=0.;eg=.55*float(ss(.72,1.,u/B))
            else:q=(u-B)/(1-B);x=x0+s.YOL*(-.5+float(ss(0,1,q)));z=.30*math.sin(PI*q)**1.2;eg=.55*(1-float(ss(0,.45,q)))+.35*math.sin(PI*q)-.22*float(ss(.6,.9,q))*(1-float(ss(.92,1.,q)))
            Fz=.125+z+.16*max(eg,0);H2=H+[0,dz];hd=np.array([x,Fz]);l1,l2=np.linalg.norm(A-H),np.linalg.norm(F-A);d=hd-H2;D=np.linalg.norm(d);D2=min(D,(l1+l2)*.997);e=d/D;hd=H2+e*D2;ca=cl((l1*l1+D2*D2-l2*l2)/(2*l1*D2),-1,1);nr=np.array([e[1],-e[0]]);nr=nr*np.sign(nr@np.array([-1,0]));A3=H2+e*l1*ca+nr*l1*math.sqrt(max(0,1-ca*ca))
            def dn(P,a,b,a2,b2):t=math.atan2(*(b2-a2)[::-1])-math.atan2(*(b-a)[::-1]);C,S_=math.cos(t),math.sin(t);q=P-a;return np.c_[q[:,0]*C-q[:,1]*S_,q[:,0]*S_+q[:,1]*C]+a2
            P=s.v[:,[0,2]];U=dn(P,H,A,H2,A3);L_=dn(P,A,F,A3,hd);C,S_=math.cos(-eg),math.sin(-eg);q=P-F;Y=np.c_[q[:,0]*C-q[:,1]*S_,q[:,0]*S_+q[:,1]*C]+hd;R=U*(1-alt)[:,None]+L_*alt[:,None];R=R*(1-ay)[:,None]+Y*ay[:,None];v[:,0]=v[:,0]*(1-W)+R[:,0]*W;v[:,2]=v[:,2]*(1-W)+R[:,1]*W
        v=v@don((0,0,1),h['yon']).T+np.array(h['yer']);s._t,s._c=t,(v,None);return s._c
def orman5(yk,toh):
    KARSI[0]=1;kac=lambda x,y:abs(y-yk)<.85 or y<yk and abs(x-1)<2.2;hafif();gok('river_walk_1',1.05,1.0);toprak(kiyi,np.linspace(-42,42,430),sik(1,-46,30,460,1.6),'brown_mud_leaves_01',.45,(.84,.66,.46))
    sac(['fern_02','calathea_orbifolia_01','anthurium_botany_01','weed_plant_02','nettle_plant','pachira_aquatica_01'],230,(-11,13),(.8,9),kiyi,(.8,1.8),toh,.1,kac);sac(['grass_medium_01','grass_medium_02','moss_01'],240,(-9,11),(.3,6),kiyi,(.7,1.4),toh+1,.03,lambda x,y:abs(y-yk)<.35);sac(['jacaranda_tree','island_tree_01','island_tree_02','tree_small_02'],26,(-20,24),(6.5,20),kiyi,(.8,1.3),toh+2,.2);sac(['shrub_02','shrub_04'],40,(-18,22),(5,15),kiyi,(1.2,2.4),toh+3,.1)
yurur=lambda x0,yk,fz=0.:lambda t:(lambda x:dict(yer=(x,yk,float(np.mean([kiyi(np.array(x+a),np.array(yk+b)) for a in(-.5,0,.5) for b in(-.3,.3)]))-.02),yon=0.,fi=t/Kus.TC+fz))(x0+Kus.hiz*t)
@sahne
def kus():
    T=SURE['kus'];yk=2.6;orman5(yk,51);isik('SUN',(4,-7,5.5),(0,0,0),4.0,(1,.86,.64),.03);k=Kus();y=yurur(-3.4,yk);k.hal=lambda t:{**y(t),'bas':.10*math.sin(t*.9),'basy':.05-.55*float(ss(2.4,3.3,t))+.25*float(ss(4.6,5.6,t))};su(SX,SY,lambda x,y_,t:(0*x,0*x));sis(.005,(.16,.19,.10),(.40,.44,.28));kamera(cam(((.4,-3.1,1.05),(1.9,-1.9,1.55)),((-1.7,yk,1.75),(3.1,yk,2.15)),30,4.,T))
@sahne
def kuspusu(): # timsah sudan bakar, kuş kıyıda yürür
    T=SURE['kuspusu'];yk=2.3;orman5(yk,57);isik('SUN',(5,-8,5.5),(0,0,0),3.8,(1,.86,.64),.03);b=Kus();y=yurur(-2.6,yk,.3);b.hal=lambda t:{**y(t),'bas':.25+.08*math.sin(t),'basy':.10+.30*math.sin(t*.8)};k=Kayman(4.6,kuru=.55);yr=lambda t:yon((.75,-2.55+.07*t,-k.tepe+.085+.006*math.sin(t*1.2)),PI/2+.10,.012);dyn(k.o,lambda t:k.poz(0,.10,t*1.1));har(k.o,yr);E=[(.75,-2.6+.05*i,i*.7-2,.006) for i in range(12)];su(sik(.7,-42,42,380),sik(-2.8,-46,8,360),lambda x,y_,t:(halka(x,y_,t,E),0*x));sis(.005,(.16,.19,.10),(.40,.44,.28))
    kamera(kcam(((1.75,-6.1,.62),(1.35,-5.5,.50)),((.55,-1,.62),(.75,-1,.66)),34,2.8,T,lambda t:float(lerp(3.1,8.4,ss(2.2,3.6,t))) if t<9 else 3.))
