import glob,os
from PIL import Image,ImageDraw
os.makedirs('deneme',exist_ok=True);F=sorted(glob.glob('bl/*/*.png'));A=list(dict.fromkeys(f.split('/')[1] for f in F));n=max(1,len(F));K=3;S=Image.new('RGB',(960//1*K//1*2//3,360*-(-n//K)));w=640
for i,f in enumerate(F):
    m=Image.open(f).convert('RGB').resize((w,360));ImageDraw.Draw(m).text((6,4),f[3:-4],fill=(255,240,60),font_size=20);S.paste(m,(i%K*w,i//K*360))
S.save('deneme/tablo.jpg',quality=84);open('deneme/gunluk.txt','w').write('\n'.join(f'== {f}\n'+open(f).read() for f in sorted(glob.glob('bl/*.txt'))))

import numpy as np # karanlık denetimi
with open('deneme/gunluk.txt','a') as g:
    for f in F:a=np.asarray(Image.open(f).convert('L').resize((192,108)),float);g.write(f"\nPARLAKLIK {f[3:-4]} ort {a.mean():.0f} üst%5 {np.percentile(a,95):.0f}"+(' KARANLIK' if a.mean()<28 else ''))
