# Onaylı metin + ses/zaman.json -> YouTube altyazısı: en.ytt (renkli, srv3) ve en.srt (düz).
import json,re,difflib,html,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
ON=3.6  # anlatım filmde bu saniyede başlar (film/kurgu.py)
Z=json.load(open('ses/zaman.json'))
M='\n\n'.join(open(f'ses/{i}.txt').read().strip() for i in(1,2,3))
M=re.sub(r'\[\w+\]\s*','',M)
W=[(w,i==len(p.split())-1) for p in re.split(r'\n\s*\n',M) for i,w in enumerate(p.split())]
n=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
S=[[None,None] for _ in W]
for op,a,b,c,d in difflib.SequenceMatcher(None,[n(w) for w,_ in W],[n(z[0]) for z in Z],autojunk=False).get_opcodes():
    if a==b or c==d: continue
    t0,t1=Z[c][1],Z[d-1][2]
    for k in range(a,b): S[k]=[Z[c+k-a][1],Z[c+k-a][2]] if op=='equal' else [t0+(t1-t0)*(k-a)/(b-a),t0+(t1-t0)*(k-a+1)/(b-a)]
for k,s in enumerate(S):  # seste karşılığı olmayan kelime öncekinin sonuna yaslanır
    if s[0] is None: S[k]=[S[k-1][1]]*2
# parçala: cümle sonunda, uzun cümle ortaya yakın virgül ya da bağlaçtan (en çok 72 harf, 2 satır)
def bol(c):
    w=[W[j][0] for j in c];L=len(' '.join(w))
    if L<=72: return [c]
    def puan(i): return abs(len(' '.join(w[:i]))-L/2)-(14 if w[i-1][-1]==',' else 7 if w[i] in('and','but','that','because','so','when','which','if') else 0)
    i=min(range(1,len(w)),key=puan); return bol(c[:i])+bol(c[i:])
C=[];c=[]
for k,(w,son) in enumerate(W):
    c.append(k)
    if son or re.search(r'[.?!]$',w): C+=bol(c);c=[]
R={'P':'#FFA028','H':'#00C8F0','S':'#FFE14D'}  # dev timsah, öbür hayvanlar, sayılar
SAYI=r"(?:about |around |over )?(?:a hundred and seventy pounds|(?:forty-six|ninety|seven|six|four|five|two|three|nine|ten|fifteen|thirteen|thirty|five hundred)(?: tooth marks| million years| years| hundred miles| miles| feet| foot| inches| inch| tons| pounds| crocs| bones| tiny| eyes)|forty-six|half an inch|a few million years|In 2004|in 2025)"
RX=re.compile(rf"(?P<P>Purussaurus)|(?P<H>\b(?:sloths?|terror bird|turtle)\b)|(?P<S>\b{SAYI}\b)")
def sat(t):  # iki satıra ortadan böl
    if len(t)<=40: return t
    i=min((m.start() for m in re.finditer(' ',t)),key=lambda i:abs(i-len(t)/2)); return t[:i]+'\n'+t[i+1:]
K=[]
for i,c in enumerate(C):
    a=S[c[0]][0]+ON; b=S[c[-1]][1]+ON+.35; nx=S[C[i+1][0]][0]+ON if i+1<len(C) else 1e9
    b=nx if nx-b<.5 else max(b,min(a+1.1,nx)); K.append((a,b,sat(' '.join(W[j][0] for j in c))))
def ts(x): x=round(x*1000);return f'{x//3600000:02}:{x//60000%60:02}:{x//1000%60:02},{x%1000:03}'
open('altyazi/en.srt','w').write('\n'.join(f'{i}\n{ts(a)} --> {ts(b)}\n{t}\n' for i,(a,b,t) in enumerate(K,1)))
ad={'W':1,'P':2,'H':3,'S':4}
def par(t):
    o=[];p=0;d=t.replace('\n',' ')
    for m in RX.finditer(d):
        if m.start()>p:o.append(('W',t[p:m.start()]))
        o.append((m.lastgroup,t[m.start():m.end()]));p=m.end()
    if p<len(t):o.append(('W',t[p:]))
    return ''.join(f'<s p="{ad[k]}">{html.escape(x,quote=False)}</s>' for k,x in o)
kalem=''.join(f'<pen id="{ad[k]}" b="1" fc="{r}" fo="254" bc="#000000" bo="0" et="3" ec="#000000"/>' for k,r in [('W','#FFFFFF'),*R.items()])
open('altyazi/en.ytt','w').write('<?xml version="1.0" encoding="utf-8"?>\n<timedtext format="3"><head>'+kalem+'<ws id="1" ju="2" pd="0" sd="0"/><wp id="1" ap="7" ah="50" av="94"/></head><body>\n'+'\n'.join(f'<p t="{round(a*1000)}" d="{round((b-a)*1000)}" wp="1" ws="1">{par(t)}</p>' for a,b,t in K)+'\n</body></timedtext>\n')
import xml.dom.minidom;xml.dom.minidom.parse('altyazi/en.ytt')
assert all(K[i][0]<K[i][1]<=K[i+1][0]+1e-6 for i in range(len(K)-1)) and ' '.join(t.replace('\n',' ') for *_,t in K)==' '.join(M.split())
print(len(K),'altyazı; en hızlı',sorted(((round(len(t)/(b-a),1),t[:50]) for a,b,t in K),reverse=True)[:4],'renkli',len(RX.findall(M.replace('\n',' '))),'son',ts(K[-1][1]))
