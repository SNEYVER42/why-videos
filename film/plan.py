# is.json {"sahneler":{ad:parça ya da [parça,[yalnız bunlar]]},"ayar":"100 22","makine":35} → iş listesi; öncelikli sahneler önce
import json
d=json.load(open('is.json'));L=[]
for ad,n in d['sahneler'].items():
    n,P=n if isinstance(n,list) else (n,range(n));L+=[f'{ad} {i}/{n} {d["ayar"]}' for i in P]
assert len(L)<=256;print('m='+json.dumps(L));print('p=%d'%d.get('makine',35))
