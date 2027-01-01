# Kapakların 3D görüntüleri: python3 kapak.py → bl/k/x.png (B: röntgen Allosaurus), bl/k/c.png (C: delikli kemiğin yakın planı)
import sys
from sahne2 import *
from ortak import ciz
from kit import *
import bpy
def cek(ad,w,h):
    R=bpy.context.scene.render;R.resolution_x,R.resolution_y=w,h;os.makedirs('bl/k',exist_ok=True)
    for f in HER:f(0)
    ciz(0,'bl/k');os.rename('bl/k/0000.png',f'bl/k/{ad}.png');[L.clear() for L in(KAM,HAR,HER,DYN,YZ,ALT)]
if 'c' not in sys.argv:
    kur(100,40);mavi(.5);R=lambda t:.42;ver('allo',hayalet('ai',(.72,.88,1.),1.5,1.1,.10,.5,leke=(DEL,R)));ver('et_allo',hayalet('ae',(.35,.62,1.),1.0,2.0,.02,.5,leke=(DEL,R)))
    kamera(lambda t:((1.15,-5.6,1.15),(1.05,0,1.42),44,11.));cek('x',1920,1080)
kur(100,64);ver('kemik',fosil('fk',(.60,.47,.31),(.40,.28,.17),(.66,.54,.38),14.),(0,0,0),DEL);karanlik((0,0,0),.42,1500,1700);isik('AREA',(-.5,-.5,-.5),(0,0,-.05),7,(1,.88,.72),.25)
kamera(lambda t:((.13,-.33,-.47),(-.035,.0,.005),62,16.));cek('c',1280,720)
