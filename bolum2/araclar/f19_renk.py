# f19 klibinde öndeki Stegosaurus'u öbür sahnelerdeki yeşile boyar. python3 f19_renk.py giris.mp4 cikis.mp4 [kontrol.jpg]
# Maske: ilk karede elle çizilen sınır + grabCut, sonraki karelere optik akışla taşınır; kızıl plakalar boyanmaz.
import cv2,numpy as np,subprocess as sp,sys
g,c=sys.argv[1:3];W,H=1280,720
v=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',g,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,H,W,3)
P=np.int32([(0,95),(58,34),(105,190),(120,215),(190,203),(198,320),(230,312),(243,375),(270,335),(335,350),(345,380),(400,400),(468,455),(466,492),(380,490),(300,495),(250,520),(250,570),(215,720),(108,720),(112,640),(0,695)])
kc=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)
def gc(im,m,r,it): # yarı boyda, sınırın r piksel çevresinde yeniden keser
    s=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA);k=cv2.resize(m,(W//2,H//2),interpolation=cv2.INTER_NEAREST);t=np.full(k.shape,cv2.GC_BGD,np.uint8);t[cv2.dilate(k,kc(r))>0]=cv2.GC_PR_BGD;t[k>0]=cv2.GC_PR_FGD
    b=cv2.copyMakeBorder(k,r,r,r,r,cv2.BORDER_REPLICATE);t[cv2.erode(b,kc(r))[r:-r,r:-r]>0]=cv2.GC_FGD;cv2.grabCut(s,t,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK);k=((t==1)|(t==3)).astype(np.uint8)
    k=cv2.morphologyEx(cv2.morphologyEx(k,cv2.MORPH_OPEN,kc(3)),cv2.MORPH_CLOSE,kc(5));n,l,st,_=cv2.connectedComponentsWithStats(k);k=(l==1+st[1:,4].argmax()).astype(np.uint8);return cv2.resize(k,(W,H),interpolation=cv2.INTER_NEAREST)
m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[P],1);m=gc(v[0],m,7,4);M=[m];D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));gr=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in v]
for i in range(1,len(v)):
    f=D.calc(gr[i],gr[i-1],None);M.append(gc(v[i],cv2.remap(M[-1],X+f[...,0],Y+f[...,1],cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE),5,1))
M=np.array(M,np.float32);A=[M[max(0,i-2):i+3].mean(0) for i in range(len(M))] # titremesin
alan=M.sum((1,2));assert alan.min()>.6*alan.max(),'maske koptu'
o=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',g,'-map','0:v','-map','1:a?','-c:v','libx264','-crf','14','-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy',c],stdin=sp.PIPE);K=[]
for i,(f,a) in enumerate(zip(v,A)):
    a=cv2.GaussianBlur(a,(0,0),2.2);L=cv2.cvtColor(f.astype(np.float32)/255,cv2.COLOR_BGR2LAB);r=cv2.GaussianBlur(np.clip((L[...,1]-11)/7,0,1),(0,0),2.);w=a*(1-r);L[...,1]-=9.5*w;L[...,2]-=1*w;L[...,0]*=1-.12*w
    q=np.clip(cv2.cvtColor(L,cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8);o.stdin.write(q.tobytes())
    if i in(0,40,72,110,len(v)-1):K.append(np.hstack([cv2.resize(q,(640,360)),cv2.resize(np.repeat((w*255).astype(np.uint8)[...,None],3,2),(640,360))]))
o.stdin.close();assert o.wait()==0
if len(sys.argv)>3:cv2.imwrite(sys.argv[3],np.vstack(K))
