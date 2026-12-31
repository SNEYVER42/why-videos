# Kapak parçaları: python3 kapak.py x (röntgen Allosaurus, kapak7) | d (saydam zeminli diken, kapak8)
import sys
from sahne2 import *
from ortak import ciz
from kit import *
w=sys.argv[1];kur(100,40);import bpy
bpy.context.scene.render.resolution_x=1920;bpy.context.scene.render.resolution_y=1080;os.makedirs('bl/k',exist_ok=True)
if w=='x':
    mavi(.5);R=lambda t:.42;ver('allo',hayalet('ai',(.72,.88,1.),1.5,1.1,.10,.5,leke=(DEL,R)));ver('et_allo',hayalet('ae',(.35,.62,1.),1.0,2.0,.02,.5,leke=(DEL,R)));m=parla('c',(1,.10,.03),16.);top_(DEL,.055,m)
    kamera(lambda t:((1.15,-5.6,1.15),(1.05,0,1.42),44,11.))
else:
    kivri(.9,.075,fosil('dk',(.52,.42,.30),(.26,.18,.11),(.74,.64,.50),14.),.10,k=40);gok(None,renk=(.10,.09,.08));isik('AREA',(.2,-1.6,1.2),(.45,0,0),60,(1,.9,.75),.6);isik('AREA',(.4,1.2,.4),(.45,0,0),50,(1,.75,.5),.6);bpy.context.scene.render.film_transparent=True;bpy.context.scene.render.image_settings.color_mode='RGBA';kamera(lambda t:((.45,-2.4,.05),(.45,0,.03),70,11.))
for f in HER:f(0)
ciz(0,'bl/k');os.rename('bl/k/0000.png',f'bl/k/{w}.png')
