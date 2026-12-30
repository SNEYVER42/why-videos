# Modelleri çizime hazırlar -> veri/*.npz. Blender ekseni: X ileri, Z yukarı, metre.
# allo: eski dik müze duruşu yataya çevrilir, destekler silinir, doku renge pişirilir. kemik: gerçek kasık kemiği + metindeki delik ve iltihap boşluğu.
import zipfile,io,numpy as np,trimesh,os
from PIL import Image
from scipy.ndimage import binary_fill_holes,gaussian_filter
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
M='../model/'
def cevir(p):return np.stack([-p[:,2],-p[:,0],p[:,1]],1) # model (y yukarı, -z ileri) -> Blender
def kaydet(ad,v,f,c=None):
    k=np.unique(f);y=np.full(len(v),-1,np.int32);y[k]=np.arange(len(k));d=dict(v=v[k].astype(np.float32),f=y[f].astype(np.int32))
    if c is not None:d['c']=c[k].astype(np.uint8)
    np.savez_compressed(f'veri/{ad}.npz',**d);print(ad,len(k),len(f),d['v'].min(0).round(2),d['v'].max(0).round(2))
def allo():
    z=zipfile.ZipFile(M+'allosaurus.zip');V=[];T=[];F=[];C=[];mt=''
    for l in z.read('allosaurus.obj').decode('utf8','replace').split('\n'):
        a=l.split()
        if not a:continue
        if a[0]=='v':V.append(a[1:4])
        elif a[0]=='vt':T.append(a[1:3])
        elif a[0]=='usemtl':mt=a[1]
        elif a[0]=='f':
            q=[x.split('/')[:2] for x in a[1:]]
            for i in range(1,len(q)-1):F.append([q[0][0],q[i][0],q[i+1][0]]);C.append((mt,q[0][1],q[i][1],q[i+1][1]))
    V=np.array(V,float);T=np.array(T,float);F=np.array(F,int)-1;ad=np.array([c[0] for c in C]);Tf=np.array([c[1:] for c in C],int)-1;R=np.full((len(V),3),150.)
    for m in set(ad):
        im=np.asarray(Image.open(io.BytesIO(z.read(m+'_diffuse.jpg'))).convert('RGB').reduce(2),float);h,w=im.shape[:2];s=ad==m;uv=T[Tf[s]]%1
        R[F[s].ravel()]=im[((1-uv[...,1])*(h-1)).astype(int).ravel(),(uv[...,0]*(w-1)).astype(int).ravel()]
    u,i,inv=np.unique(np.round(V,5),axis=0,return_index=True,return_inverse=True);inv=inv.ravel();return u,inv[F],R[i]
# yandan (z,y) omurga çizgisi ve her noktada verilecek dönüş (derece, burun aşağı)
OM=np.array([[-2.75,3.45,4],[-2.1,3.45,4],[-1.78,3.42,14],[-1.62,3.1,22],[-1.45,2.88,28],[-.95,2.68,28],[-.62,2.45,31],[-.45,2.25,42],[-.3,2.0,42],[-.05,1.75,44],[.2,1.45,49],[.5,1.05,45],[.7,.8,38],[.95,.6,22],[1.4,.48,7],[2,.42,1],[3,.42,-1],[4,.45,-2],[5.15,.47,-3]])
KAL=np.array([-.33,1.82])
def omurga(p,sabit=None):
    n=60;K=[];A=[]
    for a,b in zip(OM[:-1],OM[1:]):
        for k in range(n):K.append(a[:2]+(b[:2]-a[:2])*k/n);A.append(a[2]+(b[2]-a[2])*k/n)
    K=np.array(K+[OM[-1,:2]]);A=np.deg2rad(np.array(A+[OM[-1,2]]));d=np.diff(K,axis=0);am=(A[1:]+A[:-1])/2
    don=lambda v,a:np.stack([v[...,0]*np.cos(a)-v[...,1]*np.sin(a),v[...,0]*np.sin(a)+v[...,1]*np.cos(a)],-1)
    D=np.vstack([[0,0],np.cumsum(don(d,am),0)]);h=np.argmin(((K-KAL)**2).sum(1));D+=K[h]-D[h]
    from scipy.spatial import cKDTree
    i=cKDTree(K).query(p)[1]
    if sabit is not None:i=np.where(sabit,h,i) # leğenle tek parça döner
    return D[i]+don(p-K[i],A[i])
def pozla(u,pub):
    p=u[:,[2,1]];q=omurga(p,pub);b=np.clip((p[:,1]-1.60)/(1.80-1.60),0,1);bacak=(p[:,1]<1.80)&(p[:,0]>-1.2)&(p[:,0]<.13)&(np.abs(u[:,0]-ORTA)>.10)&~pub&~((p[:,1]>1.05)&(p[:,0]>-.12)&(np.abs(u[:,0]-ORTA)<.16))
    h=omurga(KAL[None])[0]-KAL;w=np.where(bacak,1-b*b*(3-2*b),0)[:,None];q=q*(1-w)+(p+h)*w;return np.stack([u[:,0],q[:,1],q[:,0]],1)
def bagli(f,n):return connected_components(coo_matrix((np.ones(len(f)*2),(np.r_[f[:,0],f[:,1]],np.r_[f[:,1],f[:,2]])),shape=(n,n)),directed=False)[1]
def yazla():
    global ORTA
    u,f,c=allo();ORTA=np.median(u[(u[:,2]<-.4)&(u[:,2]>-1.4)&(u[:,1]>2.3)][:,0])
    z,y=u[:,2],u[:,1];sil=(z>.7)&(y<.2)|(np.abs(z-.925)<.035)&(y<.52)|(np.abs(z-2.625)<.03)&(y<.3)|(np.abs(z-3.93)<.03)&(y<.39)|(y<.3)&(c[:,0]-c[:,2]>75)|(y<.022);f=f[~sil[f].any(1)]
    kes=(z<-.42)&(z>-1.12)&(y>1.45)&(y<1.98)&(y<1.77+(z+1.1)*.42);l=bagli(f[kes[f].all(1)],len(u));t=np.argmin((z+.85)**2+(y-1.55)**2+(u[:,0]-ORTA)**2);pub=(l==l[t])&kes;print('kasık',pub.sum(),'orta',ORTA)
    k=bagli(f,len(u));f=f[np.bincount(k)[k[f[:,0]]]>3000]
    q=pozla(u,pub);b=cevir(q);b[:,1]+=ORTA;b[:,2]-=np.percentile(b[(z>-1.1)&(z<.1)&(y<.15)][:,2],2)
    x,h=b[:,0],b[:,2];sil=(h<.079)|(x<-.7)&(h<.6)|(h<.355)&((x>-.15)&(x<-.079)|(x>.32)&(x<.386));e=np.max([np.linalg.norm(b[f[:,i]]-b[f[:,(i+1)%3]],axis=1) for i in range(3)],0);f=f[~sil[f].any(1)&(e<.12)] # müze altlığı, ayak arkası direkler
    k=bagli(f,len(b));f=f[np.bincount(k)[k[f[:,0]]]>3000];b[:,2]-=.079;kaydet('allo',b,f,c);return b,f,c,pub
def kemik(b,f,pub):
    g=f[pub[f].all(1)];m=trimesh.Trimesh(b,g,process=True);v=.002;p=m.sample(4000000);lo=p.min(0)-.03;n=np.ceil((p.max(0)+.03-lo)/v).astype(int);G=np.zeros(n,bool);G[tuple(((p-lo)/v).astype(int).T)]=1
    for x in range(n[0]):G[x]|=binary_fill_holes(G[x])
    for y in range(n[1]):G[:,y]|=binary_fill_holes(G[:,y])
    for z in range(n[2]):G[:,:,z]|=binary_fill_holes(G[:,:,z])
    X=np.stack(np.meshgrid(*[np.arange(k)*v for k in n],indexing='ij'),-1)+lo;cx,cy=.605,-.100;q=p[(np.hypot(p[:,0]-cx,p[:,1]-cy)<.008)&(p[:,2]<p[:,2].min()+.17)];alt,ust=q[:,2].min(),q[:,2].max() # ucun her yanı kemikle çevrili yeri
    print('kemik kutu',lo.round(3),(p.max(0)).round(3),'delik',cx,cy,alt.round(3),ust.round(3),'kalınlık',(ust-alt).round(3))
    r=np.random.RandomState(1);gur=lambda s:(lambda q:q/q.std())(gaussian_filter(r.randn(*n).astype(np.float32),s))
    S=gaussian_filter(G.astype(np.float32),1.1)
    R=np.hypot(X[...,0]-cx,X[...,1]-cy);u=np.clip((X[...,2]-alt)/(ust-alt),-.3,1.3);yr=.030-.0165*u;kes=np.clip((yr+.0012*gur(3)-R)/v+.5,0,1);S=np.minimum(S,1-kes)       # altta geniş, üstte dar
    bos=np.array([cx-.066,cy+.010,ust-.004]);d=np.linalg.norm((X-bos)*[1,1.15,1.1],axis=-1);kes=np.clip((.034+.0045*gur(5)-d)/v+.5,0,1);S=np.minimum(S,1-kes)               # iltihap boşluğu
    from skimage.measure import marching_cubes
    K=S.copy();K[:,:int((cy-lo[1])/v)]=0;kv,kf,_,_=marching_cubes(K,.5,spacing=(v,)*3);kv+=lo;q=bagli(kf,len(kv));kf=kf[q[kf[:,0]]==np.bincount(q).argmax()];kaydet('kesit',kv,kf[:,::-1]) # delikten geçen düzlemde kesilmiş yarı
    vv,ff,_,_=marching_cubes(S,.5,spacing=(v,)*3);vv+=lo;l=bagli(ff,len(vv));ff=ff[l[ff[:,0]]==np.bincount(l).argmax()]
    kaydet('kemik',vv,ff[:,::-1]);np.savez('veri/olcu.npz',delik=[cx,cy,alt,ust],bos=bos)
def basit(ad,p,don=cevir):
    s=trimesh.load(p,force='mesh',process=False);v=don(np.asarray(s.vertices));f=np.asarray(s.faces);v[:,2]-=v[:,2].min();kaydet(ad,v,f)
if __name__=='__main__':
    b,f,c,pub=yazla();kemik(b,f,pub)
    basit('stego',M+'stegosaurus.glb',lambda v:np.stack([v[:,0],-v[:,2],v[:,1]],1))
    basit('diken',M+'diken.glb',lambda v:v-v.mean(0))
