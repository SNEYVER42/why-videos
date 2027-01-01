# 20 kapak denemesinin 3D görüntüsü: python3 kapak20.py → bl/k/alt.png (yerden bakış)
from sahne2 import *
from ortak import ciz
import bpy,sys
def cek(ad):
    R=bpy.context.scene.render;R.resolution_x,R.resolution_y=1280,720;os.makedirs('bl/k',exist_ok=True)
    for f in HER:f(0)
    ciz(0,'bl/k');os.rename('bl/k/0000.png',f'bl/k/{ad}.png');[L.clear() for L in(KAM,HAR,HER,DYN,YZ,ALT)]
P=int(sys.argv[1]) if len(sys.argv)>1 else 100
kur(P,48);mavi(.5);leke=(DEL,lambda t:.45);ver('allo',hayalet('ai',(.80,.90,1.),1.6,1.,.14,.5,leke=leke));ver('et_allo',hayalet('ae',(.35,.62,1.),1.,2.,.02,.5,leke=leke))
grup(Matrix.Translation(Vector(DEL)+Vector((0,0,.03)))@Matrix.Rotation(-PI/2,4,'Y')@Matrix.Translation((-1.02,0,0)),kivri(1.02,.085,fosil('dk',(.70,.52,.32),(.38,.26,.15),(.86,.72,.52),12.),.06,k=36)) # ucu delikte, yukarı bakan diken
isik('AREA',(.2,-1.6,.5),tuple(DEL-[0,0,.5]),70,(1,.82,.6),.6);isik('AREA',(2.,1.,.6),tuple(DEL-[0,0,.5]),60,(.5,.7,1),.6)
kamera(lambda t:((1.45,-1.25,.12),(.66,0,1.02),25,16.));cek('alt')
