# kapak4: gerçek dört dikenli kuyruk + alttan görünen delikli kemik; kapak5: Allosaurus, alttan gelen ok. python3 kapak4.py kt.png kb.png (Blender'dan kuyruk ve saydam kemik)
import sys;from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
W,H=1280,720;SR='#FFD21F'
def yaz(im,boy,xy,alt=False):
    d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',boy);x,y=xy
    for s,r in(('FROM','#FFFFFF'),('BELOW?',SR)):
        d.text((x,y),s,font=f,fill=r,stroke_width=9,stroke_fill='black')
        if alt:y+=int(boy*1.1)
        else:x+=d.textlength('FROM ',font=f)
t,b=Image.open(sys.argv[1]).convert('RGB'),Image.open(sys.argv[2]);im=Image.new('RGB',(W,H),(4,6,10));im.paste(t.resize((1180,664),Image.LANCZOS),(-105,130))
b=b.resize((860,484),Image.LANCZOS);x,y=530,262;g=b.split()[3].filter(ImageFilter.GaussianBlur(22));im.paste((2,3,5),(x,y),g);im.paste(b,(x,y),b);yaz(im,178,(44,-6));im.save('kapak4.jpg',quality=94)
a=Image.open('../gorsel/allo.jpg').convert('RGB');cw=2000;ch=cw*9//16;x0,y0=430,95;im=a.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.LANCZOS);s=W/cw;p=((1372-x0)*s,(835-y0)*s)
im=ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(.80)).enhance(1.25)).enhance(1.15)
L=Image.new('L',(W,H));[L.paste(int(235*max(0,1-q/330)),(0,q,W,q+1)) for q in range(330)];im.paste((8,9,14),mask=L)
i=Image.new('RGB',(W,H));d=ImageDraw.Draw(i);d.ellipse([p[0]-46,p[1]-46,p[0]+46,p[1]+46],fill=(255,40,10));i=ImageChops.add(i.filter(ImageFilter.GaussianBlur(34)),i.filter(ImageFilter.GaussianBlur(12)));im=ImageChops.screen(im,i)
d=ImageDraw.Draw(im);c,u,e=p[0],p[1]+38,p[1]+215
for o,r in((9,'black'),(0,'#FF2A12')):d.polygon([(c,u-o*1.6),(c+62+o,u+82+o*.6),(c+25+o,u+82+o*.6),(c+25+o,e+o),(c-25-o,e+o),(c-25-o,u+82+o*.6),(c-62-o,u+82+o*.6)],fill=r)
yaz(im,168,(40,-14));im.save('kapak5.jpg',quality=94)
