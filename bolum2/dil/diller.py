# dil/<d>.txt -> ../altyazi/<d>.srt ve renkli .ytt (altyazi/diller.py'nin 2. bölüm ayarı). es ve pt kendi seslerinin zamanını kullanır: python3 diller.py [dil ...]
import re,os,sys,glob,json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from hazirla import satir,oku,yaz
s=open('../../altyazi/diller.py').read()
def r(a,b):
    global s;assert s.count(a)>=1,a;s=s.replace(a,b)
A2='Allosaurus|Big Al|एलोसॉरस|बिग एल|อัลโลซอรัส|บิ๊กอัล|알로사우루스|빅 알|(?:ال)?[أا]لوصور[اً]*|بيغ آل'
r("os.chdir(os.path.dirname(os.path.abspath(__file__)))\n","");r("open('en.srt')","open('../altyazi/en.srt')");r("glob.glob('dil/*.txt')","([f'{d}.txt' for d in sys.argv[1:]] or glob.glob('*.txt'))")
r("Purussaurus|पुरुसॉरस|เพอร์รัสซอรัส|푸루사우루스|بوروسوروس",A2);r("C=[(int(a),b) for a,b in S if a.isdigit()]","C=[(i,yaz(b)) for i,b in satir(D)];SZ=sesz(D)")
r("a=Z[i][0];b=Z[C[j+1][0]-1][1] if j+1<len(C) else Z[max(Z)][1];","a,b=SZ[j] if SZ else (Z[i][0],Z[C[j+1][0]-1][1] if j+1<len(C) else Z[max(Z)][1]);")
r("open(f'{D}.","open(f'../altyazi/{D}.");r("parse(f'{D}.ytt')","parse(f'../altyazi/{D}.ytt')")
def sesz(D):
    p=f'../ses/{D}_zaman.json'
    if D not in('es','pt'):return None
    W=json.load(open(p));k=0;B=[]
    for i,t in satir(D):
        w=oku(t).split();assert [x[0] for x in W[k:k+len(w)]]==w,(i,w,W[k:k+len(w)]);B.append((W[k][1]+.5,W[k+len(w)-1][2]+.5));k+=len(w)
    assert k==len(W);return [(a,min(B[j+1][0],b+.6) if j+1<len(B) else b+.4) for j,(a,b) in enumerate(B)]
# sayılar bütün dillerde aynı mı (1. kontrol: İngilizce yerine Türkçe metin)
N=lambda d:{i:sorted(x.replace(',','.') for x in re.findall(r'\d+(?:[.,]\d+)?',yaz(t))) for i,t in satir(d)}
T=N('tr')
for f in glob.glob('*.txt'):
    d=f[:-4];fark=[(i,T[i],v) for i,v in N(d).items() if v!=T[i]]
    if fark:print('sayı farkı',d,fark)
exec(s)
