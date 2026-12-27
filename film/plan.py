# is.json {"sahneler":{ad:parça},"ayar":"100 22"} → iş listesi; öncelikli sahneler önce
import json
d=json.load(open('is.json'));L=[]
for ad,n in d['sahneler'].items():L+=[f'{ad} {i}/{n} {d["ayar"]}' for i in range(n)]
assert len(L)<=256;print('m='+json.dumps(L))
