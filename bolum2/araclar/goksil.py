# f28: uçan sürüngenleri gökyüzünden siler; yerine aynı noktanın 3 saniyelik zaman ortancasını koyar. Kullanım: goksil.py girdi.mp4 cikti.mkv
# shortcut: gökyüzü kutusu yalnız bu klibe göre ve kamera neredeyse sabit, başka klipte yeniden ölçülür
import cv2,numpy as np,sys
c=cv2.VideoCapture(sys.argv[1]);F=[]
while 1:
    k,f=c.read()
    if not k:break
    F.append(f)
H,x0,x1=222,130,1150;K=np.stack([f[:H,x0:x1] for f in F]);n=len(F)
o=cv2.VideoWriter(sys.argv[2],cv2.VideoWriter_fourcc(*'FFV1'),24,(1280,720))
for i,f in enumerate(F):
    a=max(0,min(i-36,n-73));t=np.median(K[a:a+73:2],0).astype(np.float32)
    d=np.abs(cv2.GaussianBlur(K[i],(0,0),1).astype(np.float32)-cv2.GaussianBlur(t,(0,0),1)).max(2)
    q,l,s,_=cv2.connectedComponentsWithStats(cv2.dilate(np.uint8(d>5),np.ones((5,5),np.uint8)))
    m=np.isin(l,[j for j in range(1,q) if s[j][4]>45]).astype(np.float32);m[165:,:132]=m[165:,870:]=0
    m=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),2)[...,None]
    f=f.copy();f[:H,x0:x1]=np.uint8(K[i]*(1-m)+t*m+.5);o.write(f)
o.release();print(n,'kare')
