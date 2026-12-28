# Yer tembelinin gövdesi: ölçüler Smithsonian Eremotherium iskeletinden (CC0). Koni ve elipslerden yumuşak birleşimli yüzey + kemik ağırlıkları → tembel.npz
# Yalnız gövde değişince çalıştırılır: python3 tembel_kur.py   (scipy, scikit-image ister). +x ileri, z=0 yer, birim: iskelet metresi (kalça ~1.7)
import numpy as np
from skimage.measure import marching_cubes
KEM=['govde','bas','kuyruk']+[a+b for a in('oS','oG','aS','aG') for b in('u','a','p')] # o ön, a arka; S sol(+y) G sağ; u üst, a alt, p pati
EK=dict(boyun=(1.12,0,1.42),ense=(1.62,0,1.16),kuy=(-.95,0,1.30),ost=(1.10,.36,1.10),dirsek=(1.12,.47,.60),bilek=(1.36,.45,.24),kalca=(-.62,.33,1.28),diz=(-.30,.42,.80),ayakb=(-.42,.41,.24))
def par():
    P=[] # (kemik, a, b, ra, rb, düzleştirme y)
    g=lambda k,a,b,ra,rb:P.append((k,np.array(a,float),np.array(b,float),ra,rb))
    g('govde',(-.62,0,1.36),(-.05,0,1.36),.40,.50);g('govde',(-.05,0,1.36),(.62,0,1.24),.50,.47);g('govde',(.62,0,1.24),(1.10,0,1.20),.47,.33);g('govde',(-.05,0,1.20),(.60,0,1.06),.42,.38);g('govde',(-.62,0,1.36),(-.85,0,1.22),.40,.27)
    g('bas',(1.10,0,1.25),(1.62,0,1.12),.29,.185);g('bas',(1.62,0,1.12),(1.80,0,1.05),.185,.165);g('bas',(1.80,0,1.05),(2.06,0,.90),.150,.088);g('bas',(1.72,0,1.02),(2.02,0,.83),.11,.062)
    g('kuyruk',(-.82,0,1.24),(-1.25,0,.90),.26,.18);g('kuyruk',(-1.25,0,.90),(-1.62,0,.56),.18,.115);g('kuyruk',(-1.62,0,.56),(-1.95,0,.36),.115,.05)
    for s,y in(('S',1),('G',-1)):
        m=lambda p:(p[0],p[1]*y,p[2]);g('o'+s+'u',m((1.0,.27,1.22)),m(EK['dirsek']),.24,.145);g('o'+s+'a',m(EK['dirsek']),m(EK['bilek']),.145,.10);g('o'+s+'p',m(EK['bilek']),m((1.50,.44,.11)),.105,.085);g('o'+s+'p',m((1.38,.45,.13)),m((1.24,.46,.10)),.095,.07)
        g('a'+s+'u',m((-.60,.25,1.25)),m(EK['diz']),.34,.215);g('a'+s+'a',m(EK['diz']),m(EK['ayakb']),.205,.135);g('a'+s+'p',m(EK['ayakb']),m((-.10,.42,.115)),.135,.095);g('a'+s+'p',m(EK['ayakb']),m((-.58,.41,.12)),.135,.10)
    return P
def uz(p,a,b,ra,rb):d=b-a;h=np.clip(((p-a)@d)/(d@d),0,1);return np.linalg.norm(p-a-h[...,None]*d,axis=-1)-(ra+(rb-ra)*h)
def yum(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def pence(a,yon,yan,boy,r,n=10,m=8): # içe kıvrık tırnak
    t=np.linspace(0,1,m);q=np.linspace(0,2*np.pi,n,endpoint=False);asagi=np.array([0,0,-1.]);V=[]
    for u in t:
        c=a+yon*boy*np.sin(u*1.25)/1.25*1.1+asagi*boy*(1-np.cos(u*1.25))*.75;d=yon*np.cos(u*1.25)+asagi*np.sin(u*1.25);d/=np.linalg.norm(d);w=np.cross(d,yan);rr=r*(1-u**1.6)+.002;V.append(c+rr*(np.cos(q)[:,None]*yan*.7+np.sin(q)[:,None]*w*1.15))
    V=np.concatenate(V);i=np.arange(n);j=(i+1)%n;F=[]
    for k in range(m-1):F+=[np.c_[k*n+i,k*n+j,(k+1)*n+j],np.c_[k*n+i,(k+1)*n+j,(k+1)*n+i]]
    return V,np.concatenate(F)
def goz(c,r,n=12,m=8):
    a,b=np.meshgrid(np.linspace(0,np.pi,m),np.linspace(0,2*np.pi,n,endpoint=False),indexing='ij');V=c+r*np.stack([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)],-1).reshape(-1,3);i=np.arange(n);j=(i+1)%n;return V,np.concatenate([np.r_[np.c_[k*n+i,(k+1)*n+i,(k+1)*n+j],np.c_[k*n+i,(k+1)*n+j,k*n+j]] for k in range(m-1)])
if __name__=='__main__':
    P=par();h=.02;lo=np.array([-2.1,-.80,-.02]);N=((np.array([2.25,.80,2.0])-lo)/h).astype(int);G=np.stack(np.meshgrid(*[lo[i]+np.arange(N[i])*h for i in range(3)],indexing='ij'),-1).astype(np.float32);D=None
    for k,a,b,ra,rb in P:d=uz(G,a,b,ra,rb);D=d if D is None else yum(D,d,.10)
    v,f,_,_=marching_cubes(D,0);v=v*h+lo
    W=np.zeros((len(v),len(KEM)))
    for k,a,b,ra,rb in P:W[:,KEM.index(k)]=np.maximum(W[:,KEM.index(k)],np.exp(-np.maximum(uz(v,a,b,ra,rb),0)/.045)*np.exp(-np.maximum(-uz(v,a,b,ra,rb),0)/.6))
    for s,y in(('S',1),('G',-1)): # karşı taraf bacağı çekmesin
        for k in range(len(KEM)):
            if KEM[k][1:2]==s and KEM[k][0] in'oa':W[:,k]*=np.clip(.5+v[:,1]*y/.12,0,1)
    W/=W.sum(1,keepdims=True)
    # ağırlıkları yüzey üstünde yumuşat
    E=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);E=np.concatenate([E,E[:,::-1]]);say=np.bincount(E[:,0],minlength=len(v))[:,None]
    for _ in range(14):W=.5*W+.5*np.stack([np.bincount(E[:,0],W[E[:,1],k],len(v)) for k in range(W.shape[1])],1)/say
    for _ in range(3):v=.5*v+.5*np.stack([np.bincount(E[:,0],v[E[:,1],k],len(v)) for k in range(3)],1)/say
    M=np.zeros(len(f),int);V_,F_,W_,M_=[v],[f],[W],[M];n=len(v)
    def ekle(vf,kem,mi):
        global n;w=np.zeros((len(vf[0]),len(KEM)));w[:,KEM.index(kem)]=1;V_.append(vf[0]);F_.append(vf[1]+n);W_.append(w);M_.append(np.full(len(vf[1]),mi));n+=len(vf[0])
    for s,y in(('S',1),('G',-1)):
        for i,dy in enumerate((-.055,0,.055)):
            ekle(pence(np.array([1.50,.44*y+dy,.10]),np.array([.86,dy*2,-.05]),np.array([0,1.,0]),.21,.026),'o'+s+'p',1);ekle(pence(np.array([-.09,.42*y+dy,.11]),np.array([.95,dy*2,0.]),np.array([0,1.,0]),.17,.026),'a'+s+'p',1)
        ekle(goz(np.array([1.835,.147*y,1.070]),.021),'bas',2)
        ekle(goz(np.array([2.128,.034*y,.905]),.015),'bas',2)
    v,f,W,M=[np.concatenate(x) for x in(V_,F_,W_,M_)];np.savez_compressed('tembel.npz',v=v.astype(np.float32),f=f.astype(np.int32),w=W.astype(np.float32),m=M.astype(np.int32));print(len(v),len(f),v.min(0),v.max(0))
