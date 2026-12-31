# Short 3–8 kapakları (1080x1920): filmin ya da klibin yazısız karesi + iki satır yazı -> kapak/3.jpg..8.jpg
import re,sys
exec(open('kapak.py').read().split("B,S=")[0])
sig=lambda s:[(t,next(q for q in range(p,60,-2) if gen(t,q)<=955),r) for t,p,r in s] # sığmayan yazıyı küçült
def gen(t,p):
    f=ImageFont.truetype('../film/Montserrat.ttf',p);f.set_variation_by_name('Black');return f.getlength(t)
B,S='white','#FFD21F';FILM=F
for n,f,(t,x,z,y),satir,ust in [
 (3,'../flow/klip17.mp4',(5,.45,1,.5),[('FIND ALL',185,B),('7 CROCS',205,S)],170),
 (4,FILM,(318.5,.52,1,.45),[('WHAT BIT',165,B),('THIS BIRD?',160,S)],1350),
 (5,FILM,(101.5,.5,1.05,.5),[('HOW LONG',175,B),('WOULD YOU',165,B),('LAST?',250,S)],250),
 (6,'../flow/klip26.mp4',(1.5,.5,1,.5),[('WHY DID THEY',122,B),('DISAPPEAR?',150,S)],1400),
 (7,FILM,(199.5,.58,1.02,.5),[('THE BITE WAS',128,B),('TOO SMALL',165,S)],1420),
 (8,FILM,(407.5,.54,1.03,.5),[('SO HEAVY',165,B),('ITS SPINE CHANGED',112,S)],1400)]:
    F=f;yaz(kare(t,1080,1920,x,z,y),sig(satir),ust).save(f'kapak/{n}.jpg',quality=93)
