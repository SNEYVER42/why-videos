# onaylı stego görselinde öndeki dikenlerden birini dibine yakın kırık kütük yapar (f38 referansı). Kullanım: stego_kirik.py girdi çıktı
import cv2,numpy as np,sys
im=cv2.imread(sys.argv[1]);assert im.shape[:2]==(1449,2576);o=im.copy();X,Y=1900,450
def m(p,s=1.2):
    a=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(a,[np.int32(p)+(X,Y)],255,cv2.LINE_AA);return cv2.GaussianBlur(a,(0,0),s)[...,None]/255.
def al(b,d,a):return np.uint8(b*(1-a)+d*a+.5)
diken=[(246,186),(300,212),(345,232),(400,250),(434,262),(430,272),(390,270),(330,264),(280,254),(240,242)]
zemin=np.roll(im,(-62,14),(0,1));o=al(o,zemin,m(diken))
# dikenin örttüğü kuyruk altı: soldaki aynı deriden
kuy=[(238,186),(300,206),(318,224),(300,234),(270,246),(236,254)]
deri=np.roll(im,(-12,95),(0,1));o=al(o,np.uint8(deri*.82),m(kuy,2.5))
# kütük: dikenin kökü, pürüzlü açık kırık yüzey
kut=[(188,184),(200,178),(222,182),(246,190),(251,197),(247,204),(252,211),(246,219),(250,227),(243,236),(222,229),(200,216),(190,203)]
o=al(o,im,m(kut,.8))
yuz=[(243,190),(249,191),(254,198),(250,204),(255,211),(249,218),(253,226),(244,237),(238,230),(241,221),(236,213),(241,204),(237,197)]
r=np.random.default_rng(3);g=cv2.GaussianBlur(r.normal(0,60,im.shape[:2]),(0,0),1.3)[...,None]
o=al(o,np.uint8(np.clip(np.array([128,160,182])+g*1.6,0,255)),m(yuz,.8))
cv2.imwrite(sys.argv[2],o,[1,95])
