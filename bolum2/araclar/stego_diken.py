# Gemini'nin stego görselinde yukarı bakan dört dikeni yana ve arkaya yatırır. Kullanım: stego_diken.py girdi çıktı
# shortcut: koordinatlar yalnız 30 Aralık 15:35 görseline göre, başka görselde yeniden çizilir
import cv2,numpy as np,sys
im=cv2.imread(sys.argv[1]);assert im.shape[:2]==(1449,2576);H,W=im.shape[:2]
def m(p,g=0):
    a=np.zeros((H,W),np.uint8);cv2.fillPoly(a,[np.array(np.float32(p)*16,np.int32)],255,cv2.LINE_AA,4)
    return cv2.dilate(a,np.ones((2*g+1,)*2,np.uint8)) if g else a
Y1=[(2080,650),(2083,640),(2100,627),(2140,611),(2175,590),(2215,557),(2250,526),(2284,504),(2289,505),(2270,532),(2245,560),(2215,595),(2190,620),(2160,645),(2140,657),(2125,670),(2110,672),(2098,668),(2085,657)]
Y2=[(2191,645),(2195,632),(2225,620),(2260,606),(2300,584),(2335,557),(2370,536),(2398,521),(2402,524),(2380,545),(2350,570),(2320,593),(2290,615),(2260,640),(2235,655),(2215,661),(2200,657)]
U1=[(2045,622),(2037,580),(2033,535),(2036,500),(2042,470),(2046,461),(2050,466),(2053,500),(2060,550),(2075,595),(2091,620)]
U2=[(2152,612),(2147,585),(2146,550),(2149,520),(2155,485),(2164,470),(2168,475),(2169,520),(2175,555),(2181,585),(2170,598)]
KUYRUK=m([(1990,620),(2040,621),(2085,618),(2110,623),(2150,620),(2185,617),(2215,620),(2260,622),(2300,609),(2343,606),(2349,614),(2330,630),(2260,660),(2200,687),(2100,718),(1990,742)])
def al(b,d,a):a=(cv2.GaussianBlur(a,(0,0),1)/255.)[...,None];return np.uint8(b*(1-a)+d*a+.5)
def tasi(b,p,dx,dy,g=5):
    k=np.roll(b,(-dy,-dx),(0,1));a=m(p,g);return al(b,k,cv2.min(a,255-KUYRUK))   # zemini yandan kopyala
B=tasi(im,U1,58,0);B=tasi(B,U2,-52,0);B=tasi(B,Y1,-10,-75);B=tasi(B,Y2,15,-75)
t=cv2.min(cv2.max(m(Y1,5),m(Y2,5)),KUYRUK);t2=cv2.max(t,cv2.min(cv2.max(m(U1,4),m(U2,4)),KUYRUK))
dis=np.zeros((H,W),np.uint8);dis[560:760,1980:2420]=255;dis[cv2.erode(KUYRUK,np.ones((7,7),np.uint8))>200]=0   # zemin rengi kuyruğa sızmasın
k=cv2.inpaint(B,cv2.max(dis,np.uint8(t2>20)*255),6,cv2.INPAINT_TELEA)
doku=np.roll(im,85,1).astype(float);doku-=cv2.GaussianBlur(doku,(0,0),9)   # pul dokusu
k=np.uint8(np.clip(k+doku*.8,0,255));B=al(B,k,t2)
# gölgedeki iki yukarı diken
for p in([(2255,1078),(2268,1045),(2290,1025),(2318,1010),(2316,1035),(2322,1068),(2300,1072)],[(2366,1062),(2385,1032),(2410,1015),(2440,1002),(2418,1030),(2416,1058)]):B=tasi(B,p,0,-75,6)
def don(p,kok,yeni,aci,ol,en=1):
    x,y=kok;M=np.float64([[1,0,-x],[0,1,-y],[0,0,1]]);r=np.deg2rad(aci);c,s=np.cos(r),np.sin(r)
    T=np.float64([[1,0,yeni[0]],[0,1,yeni[1]],[0,0,1]])@np.diag([ol,ol*en,1])@np.float64([[c,-s,0],[s,c,0],[0,0,1]])@M
    f=lambda a:cv2.warpAffine(a,T[:2],(W,H),flags=cv2.INTER_CUBIC)
    return f(im),f(cv2.erode(m(p),np.ones((3,3),np.uint8)))
C=B
for a in((U1,(2067,618),(2064,626),62,.72),(U2,(2164,610),(2176,628),64,.68)):
    d,s=don(*a);C=al(C,d,cv2.min(s,255-KUYRUK))
for a in((Y1,(2104,650),(2106,650),55,1),(Y2,(2214,642),(2215,642),45,.95)):
    d,s=don(*a)
    g=cv2.GaussianBlur(np.roll(s,(9,-3),(0,1)),(0,0),5);C=np.uint8(C*(1-(cv2.min(g,KUYRUK)/255.*.45)[...,None]));C=al(C,d,s)
cv2.imwrite(sys.argv[2],C,[1,95])
