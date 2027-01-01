# Kapak raporundan sonraki üç aday: kapak20.py'deki 3, 8 ve 14'ün düzeltilmiş halleri → son_A.jpg, son_B.jpg, son_C.jpg
from kapak20 import *
import kapak20
def a(): # yazı ve diken sağ alt köşeden uzak
    im=ImageEnhance.Contrast(Image.open('../blender/bl/k/alt.png').convert('RGB').resize((W,H),Image.LANCZOS)).enhance(1.2);yaz(im,(('STRAIGHT',BY),),172,(672,205));yaz(im,(('UP?',SR),),225,(672,385));return im
def b(): # delikli kemik, alttan ok
    im=ton(kirp(G('g13'),.10,.06,.90),1.12,1.3);ok(im,772,572,H-6,.82);yaz(im,(('WRONG',BY),),150,(36,-12));yaz(im,(('ANGLE?',SR),),150,(36,150));return im
def c(): # olay yeri
    y=kapak20.yaz;kapak20.yaz=lambda im,L,boy,xy:y(im,(('COLD',BY),('CASE',SR)),165,(36,520))
    try:im=kapak20.K[14]()
    finally:kapak20.yaz=y
    return im
for n,f in(('A',a),('B',b),('C',c)):im=f();assert im.size==(W,H);im.save(f'son_{n}.jpg',quality=94)
