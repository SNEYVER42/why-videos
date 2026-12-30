# Kodla modellenen parçalar (uzaklık alanından): insan kolu, omur, levhalar, boyun plakası, hayvan gövde zarfları -> veri/*.npz
import numpy as np
PI=np.pi
from scipy.ndimage import gaussian_filter,distance_transform_edt
from skimage.measure import marching_cubes
from hazirla import kaydet,bagli
r=np.random.RandomState(5)
def alan(lo,hi,v):
    n=[int((b-a)/v) for a,b in zip(lo,hi)];return np.stack(np.meshgrid(*[np.arange(k)*v+a for k,a in zip(n,lo)],indexing='ij'),-1).astype(np.float32)
def kap(X,a,b,ra,rb=None): # iki ucu farklı kalınlıkta kapsül
    a,b=np.array(a,np.float32),np.array(b,np.float32);rb=ra if rb is None else rb;d=b-a;t=np.clip(((X-a)@d)/(d@d+1e-9),0,1);return np.linalg.norm(X-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def bir(a,b,k=.012):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def kutu(X,m,h,y=.01):q=np.abs(X-np.array(m,np.float32))-np.array(h,np.float32)+y;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-y
def cik(ad,S,lo,v,tek=False):
    a,f,_,_=marching_cubes(S,0.,spacing=(v,)*3);a+=np.array(lo)
    if tek:l=bagli(f,len(a));f=f[l[f[:,0]]==np.bincount(l).argmax()]
    kaydet(ad,a,f)
gur=lambda X,s:(lambda q:q/q.std())(gaussian_filter(r.randn(*X.shape[:3]).astype(np.float32),s))
def kol(): # +X yönünde: omuz -0.62, bilek 0; el ayrı, bilekten döner
    lo,hi=(-.68,-.09,-.09),(.05,.09,.09);X=alan(lo,hi,.0035);S=kap(X,(-.62,0,0),(-.31,0,0),.052,.043);S=bir(S,kap(X,(-.30,0,0),(-.20,0,0),.043,.045),.03);S=bir(S,kap(X,(-.20,0,0),(0,0,0),.044,.027),.03);cik('kol',S,lo,.0035)
    lo,hi=(-.05,-.10,-.05),(.22,.10,.05);X=alan(lo,hi,.002);S=kap(X,(-.02,0,0),(.02,0,0),.027,.028);S=bir(S,kutu(X,(.055,0,0),(.045,.041,.0145),.013),.03)
    for y,L,k in((-.030,.066,.0085),(-.0105,.080,.0092),(.0105,.086,.0095),(.031,.076,.009)):S=bir(S,kap(X,(.09,y,0),(.098+L,y*1.12,-.004),k,k*.82),.007)
    S=bir(S,kap(X,(.02,-.034,0),(.085,-.078,-.012),.0125,.0095),.016);cik('el',S,lo,.002)
def omur(): # kuyruk omuru: gövde, üst çıkıntı, iki yan çıkıntı; 'eksik' olanda yan çıkıntıdan 3,8 cm'lik parça kopuk
    lo,hi=(-.09,-.21,-.09),(.09,.21,.24);X=alan(lo,hi,.0028);R=np.hypot(X[...,1],X[...,2]);S=np.maximum(R-(.046+3.2*X[...,0]**2),np.abs(X[...,0])-.062);S=bir(S,kutu(X,(-.018,0,.13),(.024,.009,.085),.008),.03);S=bir(S,np.maximum(np.abs(X[...,2]-.03)-(.011-.02*np.abs(X[...,1])),np.maximum(np.abs(X[...,0]+.005)-(.034-.02*np.abs(X[...,1])),np.abs(X[...,1])-.185)),.022);S=S+.0011*gur(X,3)
    cik('omur',S,lo,.0028);k=np.linalg.norm((X-np.array([-.028,-.125,.03]))*[1,1,.4],axis=-1)-(.019+.0022*gur(X,2));cik('omur_eksik',np.maximum(S,-k),lo,.0028,True)
def levha(): # kemik levha: düz saplanma deliği, savrulma yırtığı ve kesiti
    lo,hi=(-.17,-.05,-.13),(.17,.05,.13);v=.0022;X=alan(lo,hi,v);S=kutu(X,(0,0,0),(.15,.026,.105),.02)+.0016*gur(X,4);R=np.hypot(X[...,0],X[...,2]);g=gur(X,2)
    d=np.maximum(S,-(R-(.026-.28*(X[...,1]+.026)*.9)-.0011*g));cik('levha_delik',d,lo,v,True);k=d.copy();k[...,int(.13/v):]=1;cik('levha_kesit',k,lo,v,True)
    y=np.abs(X[...,2]+.02*np.sin(X[...,0]*30))-(.030*np.clip((X[...,0]+.12)/.25,0,1)**.8+.0055*g*np.clip((X[...,0]+.12)/.1,0,1));cik('levha_yirtik',np.maximum(S,-np.maximum(y,-(X[...,0]+.12))),lo,v,True)
def plaka(): # Stegosaurus boyun plakası; kenarında U biçiminde eksik
    lo,hi=(-.17,-.04,-.16),(.17,.04,.20);v=.0024;X=alan(lo,hi,v);x,z=X[...,0],X[...,2];w=.138*np.sin(PI*np.clip((z+.135)/.32,.0,1)**.72)**.62;sinir=np.where((z<-.13)|(z>.18),.4,(np.abs(x)-w)/.12);S=np.maximum(gaussian_filter(sinir*.12,3),np.abs(X[...,1])-(.013-.045*np.maximum(z,0)*.5))+.0011*gur(X,3)
    u=np.hypot(x-.105,np.minimum(z-.075,0)*1.)-.043;u=np.where(z>.075,np.hypot((x-.105),(z-.075)*.35)-.043,u);cik('plaka',np.maximum(S,-(u-.0012*gur(X,2))),lo,v,True)
def zarf(ad,cik_,v=.028,kal=.055,dol=.24): # iskeletten gövde: kaburgaların arası dolar, ince kemikler etlenir
    p=np.load(f'veri/{ad}.npz')['v'];lo=p.min(0)-.45;n=np.ceil((p.max(0)+.45-lo)/v).astype(int);G=np.zeros(n,bool);G[tuple(((p-lo)/v).astype(int).T)]=1;d=distance_transform_edt(~G)*v;D=d<dol;ic=distance_transform_edt(D)*v;S=np.minimum(d-kal,dol-ic-.05+0*d);S=gaussian_filter(np.clip(S,-.2,.2),1.5);cik(cik_,S.astype(np.float32),lo,v,True)
def insan(): # çubuk figür değil: basit müze mankeni, 1,75 m
    lo,hi=(-.35,-.45,-.03),(.35,.45,1.82);v=.011;X=alan(lo,hi,v);S=kap(X,(0,0,1.02),(0,0,1.36),.13,.16);S=bir(S,np.linalg.norm((X-np.array([.02,0,1.64]))*[1,1.15,.9],axis=-1)-.105,.03);S=bir(S,kap(X,(0,0,1.4),(.01,0,1.55),.055),.04)
    for y in(-1,1):
        for a,b,ra,rb in(((0,.09*y,.98),(.04,.11*y,.52),.085,.058),((.04,.11*y,.52),(-.02,.12*y,.07),.056,.038),((-.02,.12*y,.04),(.13,.13*y,.03),.04,.03),((0,.19*y,1.38),(-.03,.27*y,1.08),.05,.04),((-.03,.27*y,1.08),(.16,.25*y,.90),.038,.03)):S=bir(S,kap(X,a,b,ra,rb),.03)
    cik('insan',S,lo,v)
if __name__=='__main__':kol();omur();levha();plaka();insan();zarf('allo','et_allo');zarf('stego','et_stego',kal=.06,dol=.20)
