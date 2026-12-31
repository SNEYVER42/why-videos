# Short altyazıları (14 dil): python3 altyazi.py <no>; uzun videonun onaylı çevirileri + Short'ta kısalan iki cümle (a<no>.py) -> .srt ve renkli .ytt
import re,html,os,sys,xml.dom.minidom
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NO=sys.argv[1];exec(open(f'a{NO}.py').read());os.makedirs(CIK,exist_ok=True)
K_=open('../altyazi/diller.py').read();exec(K_[K_.index('RENK='):K_.index('for f in sorted')])  # RENK, ts, bol
for D in sorted([*KISA,*TAM]):
    if D in TAM:H,m=TAM[D];C=dict(zip(Z,m,strict=True))
    else:
        S=dict(l.split('|',1) for l in open(f'../altyazi/dil/{D}.txt').read().splitlines());H=S['H'];C={i:S[str(i)] for i in Z if i not in KE};C[KE[0]],C[KE[1]]=KISA[D]
    C={i:re.sub(r'(\d) ','\\1\u00a0',t) for i,t in C.items()}  # sayı biriminden ayrılmasın
    n=26 if D=='ko' else 40 if D in('th','hi') else 48;K=[]
    for i,(a,b) in Z.items():
        p=bol(C[i],n);L=sum(map(len,p));x=a
        for q in p:
            y=x+(b-a)*len(q)/L;r=bol(q,len(q)-1) if len(q)>n//2+3 else [q];K.append((x,y,' \n'.join(r) if len(r)==2 else q));x=y
    RX=re.compile(rf'(?P<a2>{globals().get('A2') or 'Purussaurus|पुरुसॉरस|เพอร์รัสซอรัส|푸루사우루스|بوروسوروس'})|(?P<a3>{H})|(?P<a4>\d+(?:[.,]\d+)?)',re.I)
    def par(t):
        o=[];p=0
        for m in RX.finditer(t):o+=[(1,t[p:m.start()]),(int(m.lastgroup[1]),m[0])];p=m.end()
        return ''.join(f'<s p="{k}">{html.escape(x,quote=False)}</s>' for k,x in o+[(1,t[p:])] if x)
    open(f'{CIK}/{D}.srt','w').write('\n'.join(f'{i}\n{ts(a)} --> {ts(b)}\n{t}\n' for i,(a,b,t) in enumerate(K,1)).replace(' \n','\n'))
    # av=28: gömülü İngilizce yazının (yüzde 21-26) hemen altı
    open(f'{CIK}/{D}.ytt','w').write('<?xml version="1.0" encoding="utf-8"?>\n<timedtext format="3"><head>'+''.join(f'<pen id="{k}" b="1" fc="{r}" fo="254" bc="#000000" bo="0" et="3" ec="#000000"/>' for k,r in RENK.items())+'<ws id="1" ju="2" pd="0" sd="0"/><wp id="1" ap="1" ah="50" av="28"/></head><body>\n'+'\n'.join(f'<p t="{round(a*1000)}" d="{round((b-a)*1000)}" wp="1" ws="1">{par(t)}</p>' for a,b,t in K)+'\n</body></timedtext>\n')
    xml.dom.minidom.parse(f'{CIK}/{D}.ytt')
    assert all(K[i][0]<K[i][1]<=K[i+1][0]+1e-6 for i in range(len(K)-1)) and K[-1][1]<=SON+1e-6
    assert ' '.join(t.replace(' \n',' ') for *_,t in K)==' '.join(C[i] for i in Z)
    print(D,len(K),'en hızlı',max((round(len(t)/(b-a),1),t.replace('\n','/')) for a,b,t in K),'satır',max(len(s) for *_,t in K for s in t.split('\n')))
