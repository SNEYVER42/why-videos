# f19 ve f30 kliplerindeki Stegosaurus'u öbür sahnelerdeki (f31, f34) zeytin yeşiline boyar. python3 f19_renk.py f19|f30 giris.mp4 cikis.mp4 [kontrol.jpg]; giriş boyanmamış klip olmalı
SON30=[(865,342),(905,332),(945,320),(975,312),(995,302),(1030,290),(1060,270),(1085,260)],[(1055,362),(1040,351),(940,351),(895,346)] # f30: hayvan yerinde durur, sınır baştan sona doğrusal kayar; kuyruğun son karedeki yeri
# f19 maskesi: ilk karede elle çizilen sınır + grabCut, sonraki karelere optik akışla taşınır; kızıl plakalar boyanmaz.
import cv2,numpy as np,subprocess as sp,sys
ad=sys.argv.pop(1);g,c=sys.argv[1:3];W,H=1280,720
v=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',g,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,H,W,3)
P,DA,DB,DL,ES=dict(f19=([(0,95),(58,34),(105,190),(120,215),(190,203),(198,320),(230,312),(243,375),(270,335),(335,350),(345,380),(400,400),(468,455),(466,492),(380,490),(300,495),(250,520),(250,570),(215,720),(108,720),(112,640),(0,695)],6.,2.,.12,11),f30=([(862,322),(900,314),(942,306),(975,299),(995,290),(1030,280),(1060,266),(1085,257),(1140,254),(1190,253),(1235,265),(1255,278),(1279,290),(1279,375),(1262,385),(1268,440),(1255,458),(1238,458),(1234,415),(1220,395),(1216,385),(1180,387),(1155,382),(1145,405),(1138,445),(1135,458),(1115,455),(1117,430),(1112,400),(1106,392),(1085,415),(1083,440),(1098,456),(1064,456),(1058,430),(1065,405),(1075,373),(1050,355),(1035,344),(940,339),(890,334)],5.5,.5,.10,99))[ad];P=np.int32(P)
kc=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)
def gc(im,m,r,it): # yarı boyda, sınırın r piksel çevresinde yeniden keser
    s=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA);k=cv2.resize(m,(W//2,H//2),interpolation=cv2.INTER_NEAREST);t=np.full(k.shape,cv2.GC_BGD,np.uint8);t[cv2.dilate(k,kc(r))>0]=cv2.GC_PR_BGD;t[k>0]=cv2.GC_PR_FGD
    b=cv2.copyMakeBorder(k,r,r,r,r,cv2.BORDER_REPLICATE);t[cv2.erode(b,kc(r))[r:-r,r:-r]>0]=cv2.GC_FGD;cv2.grabCut(s,t,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK);k=((t==1)|(t==3)).astype(np.uint8)
    k=cv2.morphologyEx(cv2.morphologyEx(k,cv2.MORPH_OPEN,kc(3)),cv2.MORPH_CLOSE,kc(5));n,l,st,_=cv2.connectedComponentsWithStats(k);k=(l==1+st[1:,4].argmax()).astype(np.uint8);return cv2.resize(k,(W,H),interpolation=cv2.INTER_NEAREST)
if ad=='f30':
    E=P.copy();E[:8]=SON30[0];E[-4:]=SON30[1];M=[cv2.fillPoly(np.zeros((H,W),np.uint8),[np.round(P+(E-P)*i/(len(v)-1)).astype(np.int32)],1) for i in range(len(v))]
else:
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[P],1);m=gc(v[0],m,7,4);M=[m];D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));gr=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in v]
    for i in range(1,len(v)):
        f=D.calc(gr[i],gr[i-1],None);M.append(gc(v[i],cv2.remap(M[-1],X+f[...,0],Y+f[...,1],cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE),5,1))
M=np.array(M,np.float32);A=[M[max(0,i-2):i+3].mean(0) for i in range(len(M))] # titremesin
alan=M.sum((1,2));assert alan.min()>.6*alan.max(),'maske koptu'
o=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',g,'-map','0:v','-map','1:a?','-c:v','libx264','-crf','14','-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy',c],stdin=sp.PIPE);K=[]
for i,(f,a) in enumerate(zip(v,A)):
    a=cv2.GaussianBlur(a,(0,0),2.2);L=cv2.cvtColor(f.astype(np.float32)/255,cv2.COLOR_BGR2LAB);r=cv2.GaussianBlur(np.clip((L[...,1]-ES)/7,0,1),(0,0),2.);w=a*(1-r);L[...,1]-=DA*w;L[...,2]-=DB*w;L[...,0]*=1-DL*w
    q=np.clip(cv2.cvtColor(L,cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8);o.stdin.write(q.tobytes())
    if i in(0,40,len(v)//2,len(v)-1):K.append(np.hstack([cv2.resize(q,(640,360)),cv2.resize(np.repeat((w*255).astype(np.uint8)[...,None],3,2),(640,360))]))
o.stdin.close();assert o.wait()==0
if len(sys.argv)>3:cv2.imwrite(sys.argv[3],np.vstack(K))
