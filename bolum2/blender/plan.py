# is.json {"mod":"deneme"|"tam","sahneler":"hepsi"|[...],"makine":35,"ayar":"100 24","parca":kare} → iş listesi
import json,math
d=json.load(open('is.json'));z=json.load(open('../zaman.json'));S=d['sahneler'];S=[f'b{i:02d}' for i in range(1,71)] if S=='hepsi' else S;m=d.get('makine',35)
if d['mod']=='deneme':k=min(m,len(S));L=[';'.join(f'{a} o {d["ayar"]}' for a in S[i::k]) for i in range(k)]
else:
    L=[]
    for a in S:n=round(z[a][1]*24);p=math.ceil(n/d['parca']);L+=[f'{a} {i}/{p} {d["ayar"]}' for i in range(p)]
assert len(L)<=256,len(L);print('m='+json.dumps(L));print('p=%d'%m);print('mod='+d['mod'])
