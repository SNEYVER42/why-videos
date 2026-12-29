# altyazi/dil/<dil>.txt (cümle|çeviri; numara = en.srt'deki ilk satır) -> <dil>.srt ve renkli <dil>.ytt. Süre cümle içinde harf sayısına göre bölünür.
import re,html,os,glob,xml.dom.minidom
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sn=lambda t:sum(float(x)*k for x,k in zip(t.replace(',','.').split(':'),(3600,60,1)))
Z={int(m[1]):(sn(m[2]),sn(m[3])) for m in re.finditer(r'^(\d+)\n(\S+) --> (\S+)$',open('en.srt').read(),re.M)}
RENK={1:'#FFFFFF',2:'#FFA028',3:'#00C8F0',4:'#FFE14D'}  # düz, dev timsah, öbür hayvanlar, sayılar
def ts(x): x=round(x*1000);return f'{x//3600000:02}:{x//60000%60:02}:{x//1000%60:02},{x%1000:03}'
def bol(t,n):  # uzun cümleyi ortaya yakın noktalama ya da boşluktan böl
    if len(t)<=n or ' ' not in t.strip(): return [t]
    i=min((m.start() for m in re.finditer(' ',t)),key=lambda i:abs(i-len(t)/2)-(n*.2 if t[i-1] in ',.:;?!،؟।' else 0))
    return bol(t[:i],n)+bol(t[i+1:],n)
for f in sorted(glob.glob('dil/*.txt')):
    D=os.path.basename(f)[:-4];S=[l.split('|',1) for l in open(f).read().splitlines()]
    H=next(b for a,b in S if a=='H');C=[(int(a),b) for a,b in S if a.isdigit()]
    n=36 if D=='ko' else 56 if D in('th','hi') else 76
    RX=re.compile(rf"(?P<a2>Purussaurus|पुरुसॉरस|เพอร์รัสซอรัส|푸루사우루스|بوروسوروس)|(?P<a3>{H})|(?P<a4>\d+(?:[.,]\d+)?)",re.I)
    K=[]
    for j,(i,t) in enumerate(C):
        a=Z[i][0];b=Z[C[j+1][0]-1][1] if j+1<len(C) else Z[max(Z)][1];p=bol(t,n);L=sum(map(len,p));x=a
        for q in p:
            y=x+(b-a)*len(q)/L;K.append((x,y,' \n'.join(bol(q,n//2+4)) if len(bol(q,n//2+4))==2 else q));x=y
    def par(t):
        o=[];p=0
        for m in RX.finditer(t):
            o+=[(1,t[p:m.start()]),(int(m.lastgroup[1]),m[0])];p=m.end()
        return ''.join(f'<s p="{k}">{html.escape(x,quote=False)}</s>' for k,x in o+[(1,t[p:])] if x)
    open(f'{D}.srt','w').write('\n'.join(f'{i}\n{ts(a)} --> {ts(b)}\n{t}\n' for i,(a,b,t) in enumerate(K,1)).replace(' \n','\n'))
    open(f'{D}.ytt','w').write('<?xml version="1.0" encoding="utf-8"?>\n<timedtext format="3"><head>'+''.join(f'<pen id="{k}" b="1" fc="{r}" fo="254" bc="#000000" bo="0" et="3" ec="#000000"/>' for k,r in RENK.items())+'<ws id="1" ju="2" pd="0" sd="0"/><wp id="1" ap="7" ah="50" av="94"/></head><body>\n'+'\n'.join(f'<p t="{round(a*1000)}" d="{round((b-a)*1000)}" wp="1" ws="1">{par(t)}</p>' for a,b,t in K)+'\n</body></timedtext>\n')
    xml.dom.minidom.parse(f'{D}.ytt')
    assert all(K[i][0]<K[i][1]<=K[i+1][0]+1e-6 for i in range(len(K)-1)) and ' '.join(t.replace(' \n',' ') for *_,t in K)==' '.join(t for _,t in C)
    v=sorted(((round(len(t)/(b-a),1),round(a),t[:46].replace('\n','')) for a,b,t in K),reverse=True)
    print(D,len(K),'satır, en uzun',max(len(t) for *_,t in K),'en hızlı',v[:2],'kısa',round(min(b-a for a,b,_ in K),2))
