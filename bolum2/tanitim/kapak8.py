# 5. Gemini raporundan sonraki üç kapak: A kapak5.jpg (net yara), B kapak7.jpg (HOW?), C kapak8.jpg (delikli kemik). python3 kapak8.py x.png c.png (blender/kapak.py çıktıları)
import sys,numpy as np;from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
W,H=1280,720;SR='#FFD21F';F='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def yaz(im,L,boy,xy):
    d=ImageDraw.Draw(im);f=ImageFont.truetype(F,boy);x,y=xy
    for s,r in L:d.text((x,y),s,font=f,fill=r,stroke_width=10,stroke_fill='black');x+=d.textlength(s+' ',font=f)
def isi(im,p,r,g=(255,40,10)):
    i=Image.new('RGB',(W,H));ImageDraw.Draw(i).ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=g);return ImageChops.screen(im,ImageChops.add(i.filter(ImageFilter.GaussianBlur(r*.6)),i.filter(ImageFilter.GaussianBlur(r*.2))))
def delik(im,p,a,b,ic,kn,sd=3,n=40): # kenarı düzensiz delik: koyu iç, açık kenar
    r=np.random.RandomState(sd);t=np.linspace(0,2*np.pi,n,endpoint=False);z=1+.05*np.sin(3*t+1)+.04*np.sin(5*t+r.rand()*6)+r.uniform(-.03,.03,n);S=4;k=Image.new('RGBA',(W*S,H*S),(0,0,0,0));d=ImageDraw.Draw(k)
    for e,c in((6,kn),(0,ic)):d.polygon([((p[0]+(a+e)*q*np.cos(u))*S,(p[1]+(b+e)*q*np.sin(u))*S) for q,u in zip(z,t)],fill=c)
    k=k.resize((W,H),Image.LANCZOS);im.paste(k,(0,0),k)
def ok(im,c,u,e,k=1.): # yukarı bakan kırmızı ok: uç (c,u), alt e
    d=ImageDraw.Draw(im)
    for o,r in((9,'black'),(0,'#FF2A12')):d.polygon([(c,u-o*1.6),(c+62*k+o,u+82*k+o*.6),(c+25*k+o,u+82*k+o*.6),(c+25*k+o,e+o),(c-25*k-o,e+o),(c-25*k-o,u+82*k+o*.6),(c-62*k-o,u+82*k+o*.6)],fill=r)
# A
a=Image.open('../gorsel/allo.jpg').convert('RGB');cw=2000;ch=cw*9//16;x0,y0=430,95;im=a.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.LANCZOS);s=W/cw;p=((1372-x0)*s,(835-y0)*s-14)
im=ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(.80)).enhance(1.25)).enhance(1.15);L=Image.new('L',(W,H));[L.paste(int(235*max(0,1-q/330)),(0,q,W,q+1)) for q in range(330)];im.paste((8,9,14),mask=L)
im=isi(im,p,34);delik(im,p,25,20,(38,2,0,255),(255,74,40,255));ok(im,p[0],p[1]+44,p[1]+225);yaz(im,(('FROM','#FFFFFF'),('BELOW?',SR)),168,(40,-14));im.save('kapak5.jpg',quality=94)
# B
x=Image.open(sys.argv[1]).convert('RGB');s=.775;x=x.resize((int(1920*s),int(1080*s)),Image.LANCZOS);ox,oy=-205,-6;im=Image.new('RGB',(W,H),(1,3,8));im.paste(x,(ox,oy));im=ImageEnhance.Contrast(im).enhance(1.12);p=(768*s+ox,664*s+oy)
im=isi(im,p,44);delik(im,p,21,17,(20,0,4,255),(255,232,220,255));ok(im,p[0],p[1]+36,H-14,1.05);yaz(im,(('HOW?',SR),),230,(34,-40));im.save('kapak7.jpg',quality=94)
DL=(768,395,112,104) # c.png'de deliğin merkezi ve yarıçapları
# C: deliğin içi koyulaşır, kenarı kızarır
im=Image.open(sys.argv[2]).convert('RGB');im=ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.25)).enhance(1.15).filter(ImageFilter.UnsharpMask(2,90,2));x,y,a,b=DL
m=Image.new('L',(W,H));ImageDraw.Draw(m).ellipse([x-a,y-b,x+a,y+b],fill=255);ic=np.asarray(m.filter(ImageFilter.GaussianBlur(7)),np.float32)[...,None]/255;h=np.asarray(m.filter(ImageFilter.GaussianBlur(26)),np.float32)[...,None]/255*(1-ic);q=np.asarray(im,np.float32);q=q*(1-ic)+q*ic*np.float32((.42,.12,.09));q=255-(255-q)*(1-np.clip(h*1.5,0,.85)*np.float32((1,.16,.05)));im=Image.fromarray(np.clip(q,0,255).astype(np.uint8))
yaz(im,(('WHAT','#FFFFFF'),('DID THIS?',SR)),150,(36,505));im.save('kapak8.jpg',quality=94)
