# Kapak raporundan sonraki üç aday: kapak20.py'deki 3, 8 ve 14'ün düzeltilmiş halleri → son_A.jpg, son_B.jpg, son_C.jpg
from kapak20 import *
import kapak20
def a(): # yazı ve diken sağ alt köşeden uzak
    im=ImageEnhance.Contrast(Image.open('../blender/bl/k/alt.png').convert('RGB').resize((W,H),Image.LANCZOS)).enhance(1.2)
    m=Image.new('L',(W,H));e=ImageDraw.Draw(m);[e.line(q,fill=255,width=15,joint='curve') for q in(((578,296),(557,470),(524,726)),((580,296),(596,470),(623,726)))];x=Image.new('L',(W,H));ImageDraw.Draw(x).polygon([(579,300),(561,470),(532,720),(615,720),(592,470)],fill=255);im.paste((2,4,10),mask=ImageChops.subtract(m.filter(ImageFilter.GaussianBlur(2)),x.filter(ImageFilter.GaussianBlur(1)))) # dikenin koyu konturu
    yaz(im,(('STRAIGHT',BY),),172,(672,205));yaz(im,(('UP?',SR),),225,(672,385));return im
def b(): # delikli kemik, alttan ok
    im=ton(kirp(G('g13'),.10,.06,.90),1.22,1.25);m=Image.new('L',(W,H));ImageDraw.Draw(m).ellipse([690,440,850,592],outline=255,width=20);m=m.filter(ImageFilter.GaussianBlur(7));g=Image.new('L',(W,H));[g.paste(int(255*min(1,max(0,(y-470)/90))),(0,y,W,y+1)) for y in range(H)];im=ImageChops.screen(im,Image.composite(Image.new('RGB',(W,H),(255,150,70)),Image.new('RGB',(W,H)),ImageChops.multiply(m,g)));ok(im,772,578,H-6,.82);yaz(im,(('WRONG',BY),),150,(36,-12));yaz(im,(('ANGLE?',SR),),150,(36,150));return im
def c(): # olay yeri
    y=kapak20.yaz;kapak20.yaz=lambda im,L,boy,xy:y(im,(('COLD',BY),('CASE',SR)),165,(36,520))
    try:kapak20.LEVHA=1;im=kapak20.K[14]()
    finally:kapak20.yaz,kapak20.LEVHA=y,2
    ok(im,678,412,540,.85)
    return im
for n,f in(('A',a),('B',b),('C',c)):im=f();assert im.size==(W,H);im.save(f'son_{n}.jpg',quality=94)
