# Kapak 7'nin röntgen Allosaurus'u: python3 kapak.py → bl/k/x.png
import sys
from sahne2 import *
from ortak import ciz
from kit import *
kur(100,40);import bpy
bpy.context.scene.render.resolution_x=1920;bpy.context.scene.render.resolution_y=1080;os.makedirs('bl/k',exist_ok=True)
mavi(.5);R=lambda t:.42;ver('allo',hayalet('ai',(.72,.88,1.),1.5,1.1,.10,.5,leke=(DEL,R)));ver('et_allo',hayalet('ae',(.35,.62,1.),1.0,2.0,.02,.5,leke=(DEL,R)));m=parla('c',(1,.10,.03),16.);top_(DEL,.055,m)
kamera(lambda t:((1.15,-5.6,1.15),(1.05,0,1.42),44,11.))
for f in HER:f(0)
ciz(0,'bl/k');os.rename('bl/k/0000.png','bl/k/x.png')
