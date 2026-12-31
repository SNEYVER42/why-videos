# Short 9–14 kapakları (1080x1920) -> kapak/9.jpg..14.jpg
import re
exec(open('kapak.py').read().split('B,S=')[0]);q=open('kapak3_8.py').read();exec(q[q.index('sig='):q.index('B,S=\'white')])
B,S='white','#FFD21F';FILM='/home/claude/gonder/tam2.mp4'
for n,f,(t,x,z,y),satir,ust in [
 (9,'../bolum2/flow/f03.mp4',(3.75,.72,1.1,.62),[('HIT FROM',165,B),('BELOW',235,S)],1380),
 (10,FILM,(199.3,.50,1,.5),[('TRY THIS',175,B),('WITH YOUR ARM',130,S)],1400),
 (11,FILM,(163.6,.52,1,.5),[('NAMED AFTER',135,B),('A CARTOON',165,S)],150),
 (12,FILM,(249.6,.5,1,.5),[("NOW YOU'RE",150,B),('THE ALLOSAURUS',110,S)],1430),
 (13,FILM,(367.5,.33,1.05,.5),[('19 INJURED',145,B),('BONES',235,S)],1380),
 (14,FILM,(642.6,.72,1.15,.5),[('IT BROKE',165,B),('ITS OWN SPIKE',130,S)],1380)]:
    F=f;yaz(kare(t,1080,1920,x,z,y),sig(satir),ust).save(f'kapak/{n}.jpg',quality=93)
