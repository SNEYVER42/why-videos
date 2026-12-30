# Short 1 kapakları (1080x1920): filmin kareleri + kısa yazı -> kapak/k1..k3.jpg
import subprocess as sp,io
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
F='/home/claude/gonder/tam.mp4'
def kare(t,w,h,x,z=1,y=.5): # film sn t'den, x,y merkezli w*h kırpım
    m=Image.open(io.BytesIO(sp.run(['ffmpeg','-v','error','-ss',str(t),'-i',F,'-frames:v','1','-f','image2','-c:v','png','-'],capture_output=True,check=True).stdout)).convert('RGB')
    k=h*z/m.height;m=m.resize((round(m.width*k),round(m.height*k)),Image.LANCZOS)
    a=int(min(max(x*m.width-w/2,0),m.width-w));b=int(min(max(y*m.height-h/2,0),m.height-h))
    return ImageEnhance.Color(ImageEnhance.Contrast(m.crop((a,b,a+w,b+h))).enhance(1.1)).enhance(1.12)
def yaz(m,satir,y):
    d=ImageDraw.Draw(m)
    for t,p,r in satir:
        f=ImageFont.truetype('../film/Montserrat.ttf',p);f.set_variation_by_name('Black');w=d.textlength(t,font=f);assert w<=960,(t,w)
        d.text((540-w/2,y),t,font=f,fill=r,stroke_width=12,stroke_fill='black');y+=int(p*1.06)
    return m
B,S='white','#FFD21F'
yaz(kare(24.2,1080,1920,.67),[('JUST ONE',180,B),('BITE?',250,S)],1330).save('kapak/k1.jpg',quality=93)
yaz(kare(249.4,1080,1920,.5,1.3,.6),[('NOT EVEN',172,B),('FULL GROWN',130,S)],1440).save('kapak/k2.jpg',quality=93)
m=Image.new('RGB',(1080,1920),'black');m.paste(kare(5.6,1080,800,.38,1.25,.42),(0,0));m.paste(kare(23.8,1080,1120,.66,1.12),(0,800))
yaz(m,[('46',330,S),('TOOTH MARKS',118,B)],560).save('kapak/k3.jpg',quality=93)
