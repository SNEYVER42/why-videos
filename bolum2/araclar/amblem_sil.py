# Otoyol klibinde ön ızgaradaki amblemi siler: amblem ilk kareden izlenir, üstü yandaki ızgara dokusuyla kapanır. python3 amblem_sil.py giris.mp4 cikis.mp4 kontrol.jpg
import cv2,numpy as np,subprocess as sp,sys
g,c,k=sys.argv[1:4];W,H=1280,720;X0,Y0=729,403 # amblemin 0. karedeki merkezi
v=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',g,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,H,W,3)
if len(sys.argv)>4:cv2.imwrite(k,cv2.resize(v[int(sys.argv[4])][340:470,620:900],None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC));sys.exit()
B=15;gr=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in v];x,y=X0,Y0;P=[]
for i in range(len(v)):
    if i==0:T=gr[0][y-B:y+B,x-B:x+B];P.append((x,y));continue
    s=gr[i][y-B-6:y+B+6,x-B-6:x+B+6];m=cv2.matchTemplate(s,T,cv2.TM_CCOEFF_NORMED);_,q,_,l=cv2.minMaxLoc(m);assert q>.6,(i,q);x+=l[0]-6;y+=l[1]-6;P.append((x,y));T=gr[i][y-B:y+B,x-B:x+B] if i%6==0 else T
P=np.array(P,float);e=np.ones(9)/9;P=np.stack([np.convolve(np.pad(P[:,j],4,'edge'),e,'valid') for j in(0,1)],1)
Y,X=np.mgrid[0:H,0:W].astype(np.float32);el=lambda a,b,rx,ry:np.clip((1.12-np.sqrt(((X-a)/rx)**2+((Y-b)/ry)**2))/.14,0,1)
o=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',c],stdin=sp.PIPE);K=[]
F=np.float32
for i,(f,(a,b)) in enumerate(zip(v,P)):
    u=np.clip((X-a+10)/20,0,1);q=cv2.remap(f.astype(F),F(X-21),F(Y+1.2+3.*u),cv2.INTER_CUBIC);m=el(a,b+.5,11.7*(1+.06*i/len(v)),16*(1+.06*i/len(v)))[...,None];f=f*(1-m)+q*m # ızgara çizgileri sağa doğru yükselir: kayma soldan sağa büyür
    a2,b2=a-52.5,b+8;q=cv2.remap(f.astype(F),F(X+13),F(Y-.9),cv2.INTER_CUBIC);m=el(a2,b2,7.2,3.6)[...,None];f=f*(1-m)+q*m # soldaki küçük rozet
    f=np.clip(f,0,255).astype(np.uint8);o.stdin.write(f.tobytes())
    if i%27==0:K.append(cv2.resize(f[int(b)-45:int(b)+45,int(a)-90:int(a)+70],None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC))
o.stdin.close();assert o.wait()==0;cv2.imwrite(k,np.vstack([np.hstack(K[j:j+2]) for j in range(0,8,2)]))
