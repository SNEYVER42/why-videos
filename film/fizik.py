# python3 fizik.py [hücre cm] → su.npz : pusu sahnesinin gerçek su hesabı (yüzey + sıçrayan parçacıklar)
import sys,subprocess as sp,numpy as np,sahne2 as A
from ortak import *
dx=float(sys.argv[1] if len(sys.argv)>1 else 3)/100;kur(10,1);A.nehir=lambda *a,**k:0;A.pusu('kati');D=A.pusu.K;k,s=D['k'],D['s'];F=round(D['T']*FPS)+1
X0,X1,Y0,Y1,Z0,Z1=-3.35,1.25,-4.2,.75,-.95,1.55;nx,ny,nz=(round((b-a)/dx) for a,b in((X0,X1),(Y0,Y1),(Z0,Z1)));xx,yy=np.meshgrid(X0+np.arange(nx)*dx,Y0+np.arange(ny)*dx,indexing='ij');yat=np.maximum(kiyi(xx,yy),Z0+2.2*dx).astype(np.float32)
fk=next(g for o,g,_ in DYN if o==k.o);mk=next(g for o,g in HAR if o==k.o);S_=np.random.RandomState(0).permutation(len(k.S))[:220000]
def yer(t):M=np.array(mk(t));return (fk(t)[S_]@M[:3,:3].T+M[:3,3]),s.kon(t)[0].copy()
def sutun(p,v,ust): # katı: her sütunda en alt ve en üst nokta arası dolu
    a=np.full((nx,ny),9.,np.float32);b=np.full((nx,ny),-9.,np.float32);w=np.zeros((3,nx,ny),np.float32);n=np.zeros((nx,ny));q=p[:,2]<ust;p,v=p[q],v[q];i=np.round((p[:,0]-X0)/dx).astype(int);j=np.round((p[:,1]-Y0)/dx).astype(int);q=(i>=0)&(j>=0)&(i<nx)&(j<ny);i,j,p,v=i[q],j[q],p[q],v[q];np.minimum.at(a,(i,j),p[:,2].astype(np.float32));np.maximum.at(b,(i,j),p[:,2].astype(np.float32));np.add.at(n,(i,j),1)
    for l in range(3):np.add.at(w[l],(i,j),v[:,l])
    return np.concatenate([a[None],b[None],w/np.maximum(n,1)])
P=yer(-1/FPS);Q=yer(0);L=[]
for i in range(F):
    N=yer((i+1)/FPS);L.append(np.stack([sutun(Q[m],np.clip((N[m]-P[m])*FPS/2,-7,7),(9.,.34)[m]) for m in(0,1)]));P,Q=Q,N
with open('/tmp/g.bin','wb') as g:np.array([nx,ny,nz,F,2],np.int32).tofile(g);np.array([dx,Z0],np.float32).tofile(g);yat.tofile(g);np.array(L,np.float32).tofile(g)
sp.run('gcc -O3 -march=native -ffast-math -fopenmp fizik.c -o /tmp/fizik -lm && /tmp/fizik /tmp/g.bin /tmp/c.bin',shell=True,check=True)
H,B,PZ=[],[0],[]
with open('/tmp/c.bin','rb') as g:
    for i in range(F):H.append(np.fromfile(g,np.float32,nx*ny).reshape(nx,ny));m=int(np.fromfile(g,np.uint32,1)[0]);d=np.fromfile(g,np.dtype([('p','f4',6),('i','u4')]),m);PZ.append(d);B.append(B[-1]+m)
d=np.concatenate(PZ);p=d['p'][:,:3]*dx+[X0,Y0,Z0];H=np.array(H);print('SU hücre',dx,'yüzey',H[:,5:-5,5:-5].min(),H.max(),'sıçrayan en çok',np.diff(B).max(),'en yüksek',p[:,2].max() if len(p) else 0,flush=True)
np.savez_compressed('su.npz',H=H.astype(np.float16),yat=yat,B=np.array(B),p=p.astype(np.float16),v=d['p'][:,3:].astype(np.float16),i=d['i'],dx=dx,x0=X0,y0=Y0)
