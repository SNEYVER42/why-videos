# Kapaklar 1280x720. Sağ alt köşe boş kalır (YouTube süre yazısı orada).
import os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def yap(ad,src,z,m,satir,xy,boy,golge):
    im=Image.open(f'../gemini/{src}.png').convert('RGB');w,h=im.size;cw,ch=w/z,w/z*9/16
    x=min(max(m[0]*w-cw/2,0),w-cw);y=min(max(m[1]*h-ch/2,0),h-ch)
    im=im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((1280,720),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2))
    im=ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.18)).enhance(1.2)
    g=Image.new('L',(1280,720));p=g.load()
    for i in range(1280):
        for j in range(720):
            t=(1-i/1280) if golge=='sol' else i/1280 if golge=='sag' else 1-j/720 if golge=='ust' else j/720
            p[i,j]=int(215*max(0,(t-.42)/.58))
    im.paste((0,0,0),mask=g);d=ImageDraw.Draw(im);f=ImageFont.truetype(F,boy);y=xy[1]
    for t,r in satir:
        d.text((xy[0],y),t,font=f,fill=r,stroke_width=8,stroke_fill='black');y+=int(boy*1.13)
    im.save(ad+'.jpg',quality=93)
W,S='#FFFFFF','#FFD21F'
yap('kapak1','s13',1.45,(.62,.60),[('JUST',W),('A KID',S)],(50,30),190,'sol')
yap('kapak2','s16',1.75,(.70,.34),[('NOT EVEN',W),('GROWN',S)],(620,40),150,'sag')
yap('kapak3','s05',1.7,(.45,.42),[('46',S),('TOOTH MARKS',W)],(50,300),150,'alt')
