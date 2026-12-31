# Short 9–14 altyazı verisi: cümleler 2. bölümün çevirileri (bolum2/dil), zamanlar s<no>.py kesim listesinden
import sys
import os;_o=os.getcwd();sys.path.insert(0,'../bolum2/dil');from hazirla import yaz;os.chdir(_o)
_g={};exec(open(f's{NO}.py').read(),_g);SON=_g['SURE'];CIK=f'altyazi{NO}';KISA={};Z={};_t=0
A2=re.search(r"^A2='(.*)'$",open('../bolum2/dil/diller.py').read(),re.M)[1]
_sn=lambda t:sum(float(x)*k for x,k in zip(t.replace(',','.').split(':'),(3600,60,1)))
_R=[(_sn(b),_sn(c)) for b,c in re.findall(r'^\d+\n(\S+) --> (\S+)$',open('../bolum2/altyazi/en.srt').read(),re.M)]
_D={D:dict(l.split('|',1) for l in open(f'../bolum2/dil/{D}.txt').read().splitlines()) for D in 'tr es pt de fr it ro ar hi id fil vi th ko'.split()}
_I=[int(i) for i in _D['tr'] if i.isdigit()]
for a,b in _g['P']:
    for j,i in enumerate(_I):
        x,y=_R[i-1][0],_R[(_I[j+1]-2) if j+1<len(_I) else -1][1]
        if x<b-.25 and y>a+.25:Z[i]=(max(0,_t+max(x,a)-a),min(SON,_t+min(y,b)-a))
    _t+=b-a
_k=[*Z]
for p,q in zip(_k,_k[1:]):Z[p]=(Z[p][0],min(Z[p][1],Z[q][0]))
TAM={D:(S['H'],[yaz(S[str(i)]) for i in Z]) for D,S in _D.items()}
print(NO,[*Z])
