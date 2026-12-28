import numpy as np,subprocess
from PIL import Image
N=1024;r=np.random.RandomState(8)
def al(us,lo=0):
    fx=np.fft.fftfreq(N)[:,None]*N;fy=np.fft.rfftfreq(N)[None]*N;k=np.hypot(fx,fy);k[0,0]=1;A=k**-us*(k>=lo);A[0,0]=0;z=np.fft.irfft2(A*np.exp(2j*np.pi*r.uniform(0,1,A.shape)),(N,N));return z/z.std()
y=np.arange(N)[:,None]/N*300-60;ss=lambda a,b,t:(lambda x:x*x*(3-2*x))(np.clip((t-a)/(b-a),0,1))
kal=ss(34,95,y+10*al(2.2))*(.085*(1+.30*al(2.2,2)))*(1+.25*np.sin(np.arange(N)/N*2*np.pi*3+1)*.5);np.clip(kal,0,None).astype(np.float32).tofile('/tmp/dn/kal.f32')
subprocess.run('gcc -O3 -march=native -ffast-math -o /tmp/dn/dag /tmp/dn/dag.c -lm && time /tmp/dn/dag',shell=True,check=True,executable='/bin/bash')
h=np.fromfile('/tmp/dn/dag.f32',np.float32).reshape(N,N);print(np.percentile(h[600:],[5,50,95,99.9]))
gx,gy=np.gradient(h,300/N);s=(1-(gx*.5+gy*.8)*.6)/np.sqrt(1+gx**2+gy**2);Image.fromarray(np.uint8(np.clip(s*150,0,255))).save('/tmp/dn/dag.png')
