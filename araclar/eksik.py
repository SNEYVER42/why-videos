# hangi parça hâlâ yok: iki çalışma + Colab yayını
import json,urllib.request as u
A='https://api.github.com/repos/SNEYVER42/why-videos/';g=lambda x:json.load(u.urlopen(A+x));N=dict(kurban=22,pusu=24,yedi=32,kazi=16,genc=12,daglar=14,izdis=6,supheli=8,olcu=6,gece=50);T={(a,i) for a,n in N.items() for i in range(n)};var=set();cal=set();dus=set()
for r in('52240614943','52244591317'):
    p=1
    while 1:
        J=g(f'actions/runs/{r}/jobs?per_page=100&page={p}')['jobs'];p+=1
        for j in J:
            if j['name'].startswith('ciz ('):
                a,b=j['name'][5:].split(' ')[:2];k=(a,int(b.split('/')[0]));(var if j['conclusion']=='success' else dus if j['conclusion'] else cal if j['status']=='in_progress' else set()).add(k)
        if len(J)<100:break
import subprocess as sp
d='.';c=0 # depo kökünden çalıştır
for b in('kareler','kareler2','kareler3'):
    if sp.run('git fetch -q --depth 1 origin '+b,shell=True,cwd=d,capture_output=True).returncode==0:
        for a in sp.run('git ls-tree --name-only FETCH_HEAD',shell=True,cwd=d,capture_output=True,text=True).stdout.split():s,q=a[:-4].split('-');var.add((s,int(q.split('_')[0])));c+=1
print('Colab parça',c)
from collections import defaultdict as D
def yaz(ad,S):
    d=D(list);[d[a].append(i) for a,i in sorted(S)];print(ad,len(S),dict(d))
print('tamam',len(var),'/',len(T));yaz('çizilen',cal-var);yaz('düşen',dus-var-cal);yaz('sırada',T-var-cal-dus)
