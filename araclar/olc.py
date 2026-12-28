# Film denetimi (depo kökünde): python3 araclar/olc.py onizleme.mp4 -> sahne başına parlaklık, ani sıçrama, donuk kare
import sys,subprocess as sp,numpy as np,re
SU=eval(re.search(r'^SURE=(dict\(.*?\))',open('film/sahne.py').read(),re.M).group(1))
W,H=320,180;b=sp.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-vf',f'scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout;F=np.frombuffer(b,np.uint8).reshape(-1,H,W).astype(np.float32);print('kare',len(F),'ilk/son parlaklık',F[0].mean().round(1),F[-1].mean().round(1))
D=np.abs(np.diff(F,axis=0)).mean((1,2));o=0
for a,s in SU.items():
    n=round(s*24);f=F[o:o+n];d=D[o:o+n-1];m=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))]);S=[(i,round(float(d[i]),1),round(float(m[i]),1)) for i in range(len(d)) if d[i]>3*m[i]+1.2];don=[i for i in range(1,len(d)-1) if d[i]<.25*m[i] and m[i]>.4]
    print(f'{a:9s} {o/24:6.1f}s ort {f.mean():5.1f} enaz {f.mean((1,2)).min():5.1f} üst%5 {np.percentile(f,95):4.0f}',('SIÇRAMA %s'%S[:6]) if S else '',('DONUK %s'%don[:8]) if don else '');o+=n
