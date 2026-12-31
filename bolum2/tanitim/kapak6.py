# kapak6: f03'ün 3,75. saniyesi (tam 4 diken) yakın plan + THIS DID IT?   python3 kapak6.py f03.png
import sys;from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H=1280,720;im=Image.open(sys.argv[1]).convert('RGB');x,y,w=690,395,1190;im=im.crop((x,y,x+w,y+w*9//16)).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))
im=ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(.86)).enhance(1.25)).enhance(1.2)
L=Image.new('L',(W,H));[L.paste(int(225*max(0,(q-430)/290)),(0,q,W,q+1)) for q in range(H)];im.paste((8,9,14),mask=L)
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',178);k=44
for s,r in(('THIS ','#FFFFFF'),('DID IT?','#FFD21F')):d.text((k,478),s,font=f,fill=r,stroke_width=9,stroke_fill='black');k+=d.textlength(s,font=f)
im.save('kapak6.jpg',quality=94)
