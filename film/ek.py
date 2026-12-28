# İkinci grup sahnelerin araçları: kürklü yer tembeli, fosil iskelet, kafatasları
from ortak import *
V2=lambda a:os.path.abspath('varlik2/'+a)
def nor(v,f):
    a=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);n=np.stack([np.bincount(f.ravel(),np.repeat(a[:,k],3),len(v)) for k in range(3)],1);return n/np.linalg.norm(n,axis=1,keepdims=True).clip(1e-9)
def don(e,a):e=np.asarray(e,float)/np.linalg.norm(e);K=np.array([[0,-e[2],e[1]],[e[2],0,-e[0]],[-e[1],e[0],0]]);return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
class Tembel:
    """boy: omuz-kalça yüksekliği (m). Eklem: iki kemikli ters kinematik; ayaklar verilen yere basar."""
    B=['govde','bas','kuyruk']+[a+b for a in('oS','oG','aS','aG') for b in('u','a','p')]
    def __init__(s,boy=.95,tel=260000,tohum=2):
        d=np.load('tembel.npz');s.k=boy/1.80;s.v,s.f,s.w,m=d['v'].astype(float),d['f'],d['w'].astype(float),d['m'];s.J={}
        for q,y in(('S',1),('G',-1)):s.J['o'+q]=[np.array(p)*(1,y,1) for p in((1.0,.27,1.22),(1.12,.47,.60),(1.36,.45,.24))];s.J['a'+q]=[np.array(p)*(1,y,1) for p in((-.60,.25,1.25),(-.30,.42,.80),(-.42,.41,.24))]
        n=N('deri');g=n.gur(5,7);der=n.bag(Base_Color=n.mix(n.ara(g,.3,.7),(.035,.022,.014),(.075,.05,.032)),Roughness=.75,Normal=n.kab(n.gur(60,6),.5,.01));tir=duz('tirnak',(.10,.078,.05),.38,Coat_Weight=.3);goz=duz('goz',(.008,.005,.004),.05,Coat_Weight=1.)
        s.o=ag('tembel',s.v*s.k,s.f,[der,tir,goz],None,m);dyn(s.o,lambda t:s.kon(t)[0]);s.kn={}
        # kürk: her tel yüzey üçgenine bağlı ince şerit
        r=np.random.RandomState(tohum);F=s.f[m==0];a,b,c=(s.v[F[:,i]] for i in range(3));A=np.linalg.norm(np.cross(b-a,c-a),axis=1);mer=(a+b+c)/3;x,y,z=mer.T
        yuz=ss(1.42,1.98,x);ayak=np.clip((.26-z)/.16,0,1)*(np.abs(y)>.25);uzun=np.clip(1-.90*yuz-.74*ayak,.10,1)*(1+.35*np.clip((.95-z)/.5,0,1)*(np.abs(y)<.62)*(1-ayak));s.kl=uzun
        A=A*(.35+.65*uzun)*(1+4.5*yuz)*(1-.75*np.clip((x-2.03)/.05,0,1));ix=r.choice(len(F),tel,p=A/A.sum());u=np.sqrt(r.uniform(0,1,tel));q=r.uniform(0,1,tel);s.F=F[ix];s.bc=np.c_[1-u,u*(1-q),u*q];P=(s.v[s.F]*s.bc[...,None]).sum(1)
        n0=nor(s.v,s.f);nn=(n0[s.F]*s.bc[...,None]).sum(1);nn/=np.linalg.norm(nn,axis=1)[:,None]
        ak=np.tile([-1.,0,-.75],(tel,1));L_=np.abs(P[:,1])>.30;ak[L_&(P[:,2]<.9)]=(-.35,0,-1.);ba=P[:,0]>1.55;ak[ba]=(-1,0,.12);oy=np.stack([np.sin(P@k+f) for k,f in(((9,4,7),0),((-6,11,5),2),((7,-8,10),4))],1);oy2=np.stack([np.sin(P@k+f) for k,f in(((31,14,27),0),((-26,37,15),2),((17,-28,34),4))],1);ak=ak+.30*oy+.26*oy2+r.normal(0,.20,(tel,3))
        ak-=(ak*nn).sum(1)[:,None]*nn;ak/=np.linalg.norm(ak,axis=1)[:,None];kal=(.30+r.normal(0,.10,tel))*np.where(ba,.8,1);yn=ak+nn*np.clip(kal,.08,.8)[:,None];yn/=np.linalg.norm(yn,axis=1)[:,None]
        e1,e2,e3=s.taban(s.v[s.F]);s.yl=np.stack([(yn*e).sum(1) for e in(e1,e2,e3)],1);s.nl=np.stack([(nn*e).sum(1) for e in(e1,e2,e3)],1);s.L=.155*uzun[ix]*r.uniform(.65,1.25,tel)*s.k;s.g=(.0052*s.k/.53*(.55+.45*uzun[ix])*r.uniform(.7,1.3,tel))*.50*(1-.45*yuz[ix])
        k=5;i=np.arange(tel)[:,None]*(2*k-1);Q=np.array([(2*j,2*j+1,2*j+3) for j in range(k-2)]+[(2*j,2*j+3,2*j+2) for j in range(k-2)]+[(2*k-4,2*k-3,2*k-2)]);s.K=k;T=(i[:,None]+Q[None]).reshape(-1,3)
        n=N('kurk');sn=n.oz('kn').outputs['Vector'];ren=n.oz('kr').outputs['Fac'];uc=n.oz('ku').outputs['Fac'];c=n.mix(ren,(.058,.041,.027),(.235,.178,.120));c=n.mix(n.ara(uc,0,.9),n.mix(1.,c,(.42,.40,.40),blend_type='MULTIPLY'),n.mix(1.,c,(1.25,1.18,1.05),blend_type='MULTIPLY'));kn_=n('VectorMath',{0:n('VectorMath',{0:n('VectorMath',{0:n('NewGeometry').outputs['Incoming'],3:.55},operation='SCALE').outputs[0],1:sn},operation='ADD').outputs[0]},operation='NORMALIZE').outputs[0];km=n.bag(Base_Color=c,Roughness=.62,Specular_IOR_Level=.30,Sheen_Weight=.25,Sheen_Roughness=.4,Normal=kn_) # telin arkasından gelen ışık da görünür: kenarda kara çizgi kalmaz
        ou=next(q for q in n.t.nodes if q.type=='OUTPUT_MATERIAL');n.t.links.new(n('AddShader',{0:ou.inputs[0].links[0].from_socket,1:n('BsdfTranslucent',{'Color':n.mix(.45,c,(0,0,0)),'Normal':n('VectorMath',{0:kn_,3:-1.},operation='SCALE').outputs[0]}).outputs[0]}).outputs[0],ou.inputs[0])
        s.ko=ag('kurk',s.tel(0.),T,[km]);rk=np.clip(.5+.28*np.sin(P[:,0]*5+P[:,2]*4)+.25*oy[:,0]*.6+.22*oy2[:,1]*.6+r.normal(0,.16,tel)-.55*np.clip((.7-P[:,2])/.6,0,1)+.30*np.clip((P[:,2]-1.5)/.3,0,1),0,1);ma=np.exp(-((P[:,0]-1.84)/.10)**2-((np.abs(P[:,1])-.14)/.07)**2-((P[:,2]-1.06)/.055)**2);rk=np.clip(rk+.25*np.clip((P[:,0]-1.7)/.2,0,1)-1.1*ma-.9*np.clip((P[:,0]-2.0)/.08,0,1),0,1)
        oznitelik(s.ko,'kr',np.repeat(rk,2*k-1));oznitelik(s.ko,'ku',np.tile(np.r_[np.repeat(np.arange(k-1),2),k-1]/(k-1),tel));oznitelik(s.ko,'kn',np.zeros((tel*(2*k-1),3)),'FLOAT_VECTOR');s.P0=P
        def g(t):
            q=s.tel(t)
            if abs(t-T0[0]-1/FPS)<1e-6 or not s.kn.get('b'):s.kn['b']=1;s.ko.data.attributes['kn'].data.foreach_set('vector',np.repeat(s.sonn,2*k-1,0).astype(np.float32).ravel())
            return q
        dyn(s.ko,g);s._t=None # kurulum duruşu önbellekte kalırsa 1. kare bulanık çıkar
    def taban(s,T):e1=T[:,1]-T[:,0];e3=np.cross(e1,T[:,2]-T[:,0]);e1=e1/np.linalg.norm(e1,axis=1)[:,None].clip(1e-12);e3=e3/np.linalg.norm(e3,axis=1)[:,None].clip(1e-12);return e1,np.cross(e3,e1),e3
    hal=staticmethod(lambda t:{}) # t → dict(yer, yon, egim, yat, bas, basy, kuy, ayak={bacak:(dx,dy,dz)}, nefes)
    def kon(s,t):
        if s.__dict__.get('_t')==t:return s._c
        h=s.hal(t);R0=don((0,0,1),h.get('yon',0.));Rb=don((0,1,0),-h.get('egim',0.))@don((1,0,0),h.get('yat',0.));m=np.array([-.62,0,1.0]);g=np.array([0,0,h.get('cok',0.)]);v=s.v;X=np.zeros_like(v);gov=lambda p:(p-m)@Rb.T+m+g
        ne=h.get('nefes',.012*math.sin(t*2.1));sis_=np.exp(-((v[:,0]-.3)/.5)**2)[:,None]*ne*np.c_[0*v[:,0],np.sign(v[:,1])*np.minimum(np.abs(v[:,1])/.4,1),(v[:,2]-1.25)/.5];Vg=gov(v+sis_);X+=s.w[:,:1]*Vg
        for i,(ek,a,e) in((1,((1.12,0,1.30),h.get('bas',0.),h.get('basy',0.))),(2,((-.86,0,1.24),h.get('kuy',0.),h.get('kuyy',0.)))):ek=np.array(ek);X+=s.w[:,i:i+1]*gov((v-ek)@(don((0,0,1),e)@don((0,1,0),-a)).T+ek)
        for b,q in enumerate(('oS','oG','aS','aG')):
            A,B,C=s.J[q];hd=C+np.array(h.get('ayak',{}).get(q,(0,0,0)));A2=gov(A);l1,l2=np.linalg.norm(B-A),np.linalg.norm(C-B);d=hd-A2;D=np.linalg.norm(d);D2=min(D,(l1+l2)*.995);u=d/D;hd=A2+u*D2;kt=B-A-((B-A)@(C-A))/((C-A)@(C-A))*(C-A);kt=kt@Rb.T;kt-=kt@u*u;kt/=np.linalg.norm(kt);ca=cl((l1*l1+D2*D2-l2*l2)/(2*l1*D2),-1,1);B2=A2+u*l1*ca+kt*l1*math.sqrt(max(0,1-ca*ca))
            def ce(p,q_,p2,q2):
                x=(q_-p)/np.linalg.norm(q_-p);y=(q2-p2)/np.linalg.norm(q2-p2);c=np.cross(x,y);n=np.linalg.norm(c);return don(c,math.atan2(n,x@y)) if n>1e-7 else np.eye(3)
            pa=h.get('pati',{}).get(q,0.);i=3+b*3;X+=s.w[:,i:i+1]*((v-A)@ce(A,B,A2,B2).T+A2);X+=s.w[:,i+1:i+2]*((v-B)@ce(B,C,B2,hd).T+B2);X+=s.w[:,i+2:i+3]*((v-C)@don((0,1,0),-pa).T+hd)
        X=(X*s.k)@R0.T+np.array(h.get('yer',(0,0,0)));s._t,s._c=t,(X,R0);return s._c
    def tel(s,t):
        v,_=s.kon(t);T=v[s.F];P=(T*s.bc[...,None]).sum(1);e1,e2,e3=s.taban(T);y=s.yl[:,:1]*e1+s.yl[:,1:2]*e2+s.yl[:,2:]*e3;n=s.nl[:,:1]*e1+s.nl[:,1:2]*e2+s.nl[:,2:]*e3;s.sonn=n;ya=np.cross(y,n);ya/=np.linalg.norm(ya,axis=1)[:,None].clip(1e-9);k=s.K;O=np.empty((len(P),2*k-1,3));kat=y+np.array([0,0,-.55]);kat-=np.minimum((kat*n).sum(1)-.10,0)[:,None]*n;kat/=np.linalg.norm(kat,axis=1)[:,None]
        for j in range(k):
            u=j/(k-1);c=P-n*.004*s.k+(y*(u-.45*u*u)+kat*.45*u*u)*s.L[:,None]
            if j<k-1:w=ya*(s.g*(1-.55*u))[:,None]*.5;O[:,2*j]=c-w;O[:,2*j+1]=c+w
            else:O[:,-1]=c
        return O.reshape(-1,3)
