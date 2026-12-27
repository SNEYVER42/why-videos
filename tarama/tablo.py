import json,glob,os
from PIL import Image,ImageDraw
L=[json.load(open(f)) for f in sorted(glob.glob('kare/*.json'))];N=[os.path.basename(f)[:2] for f in sorted(glob.glob('kare/*.json'))];os.makedirs('sonuc',exist_ok=True)
for g in dict.fromkeys(x['g'] for x in L):
    A=[(n,x) for n,x in zip(N,L) if x['g']==g];S=Image.new('RGB',(1120*2,430*-(-len(A)//2)));d=ImageDraw.Draw(S)
    for i,(n,x) in enumerate(A):
        X,Y=i%2*1120,i//2*430
        for j in(0,1):
            f=f'kare/{n}_{j}.png'
            if os.path.exists(f):S.paste(Image.open(f).convert('RGB'),(X+j*560,Y+30))
        d.text((X+6,Y+8),f"{n} {x['ad'][:46]} | {x['lis']} | {x['yuz']//1000}k | anim {x['anim']} | kemik {x.get('kemik',0)} | {x['mb']}MB",fill=(255,255,120),font_size=18)
    S.save(f'sonuc/{g}.jpg',quality=85)
json.dump(L,open('sonuc/liste.json','w'),ensure_ascii=False,indent=1)
