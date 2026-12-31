# kapak7 (B): röntgen Allosaurus, yarada parlama. python3 kapak7.py x.png (blender/kapak.py çıktısı)
import sys,numpy as np;from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
W,H=1280,720;SR='#FFD21F';F='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def yaz(im,L,boy,xy):
    d=ImageDraw.Draw(im);f=ImageFont.truetype(F,boy);x,y=xy
    for s,r in L:d.text((x,y),s,font=f,fill=r,stroke_width=9,stroke_fill='black');x+=d.textlength(s+' ',font=f)
def isi(im,p,r,g=(255,40,10)):
    i=Image.new('RGB',(W,H));ImageDraw.Draw(i).ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=g);return ImageChops.screen(im,ImageChops.add(i.filter(ImageFilter.GaussianBlur(r*.75)),i.filter(ImageFilter.GaussianBlur(r*.26))))
def ok(im,c,u,e,k=1.): # yukarı bakan kırmızı ok: uç (c,u), alt e
    d=ImageDraw.Draw(im)
    for o,r in((9,'black'),(0,'#FF2A12')):d.polygon([(c,u-o*1.6),(c+62*k+o,u+82*k+o*.6),(c+25*k+o,u+82*k+o*.6),(c+25*k+o,e+o),(c-25*k-o,e+o),(c-25*k-o,u+82*k+o*.6),(c-62*k-o,u+82*k+o*.6)],fill=r)
x=Image.open(sys.argv[1]).convert('RGB');s=.775;x=x.resize((int(1920*s),int(1080*s)),Image.LANCZOS);ox,oy=-205,-6;im=Image.new('RGB',(W,H),(1,3,8));im.paste(x,(ox,oy))
im=ImageEnhance.Contrast(im).enhance(1.12);p=(768*s+ox,664*s+oy) # yara
im=isi(im,p,50);ok(im,p[0],p[1]+30,H-14,1.05);yaz(im,(('STABBED','#FFFFFF'),('HERE',SR)),150,(34,-22));im.save('kapak7.jpg',quality=94)
