# Onaylı metin + ses/zaman.json -> YouTube altyazısı: en.ytt (renkli, srv3) ve en.srt (düz).
import json,re,difflib,html,os,sys,unicodedata
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
ON=3.6  # anlatım filmde bu saniyede başlar (film/kurgu.py)
D=sys.argv[1] if len(sys.argv)>1 else 'en' # en | es | pt: kendi sesinin zamanı
Z=json.load(open('ses/zaman.json' if D=='en' else f'ses/dil/{D}_zaman.json'))
M='\n\n'.join(open(f'ses/{i}.txt' if D=='en' else f'ses/dil/{D}{i}.txt').read().strip() for i in(1,2,3))
M=re.sub(r'\[\w+\]\s*','',M)
W=[(w,i==len(p.split())-1) for p in re.split(r'\n\s*\n',M) for i,w in enumerate(p.split())]
n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode())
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
    def puan(i): return abs(len(' '.join(w[:i]))-L/2)-(14 if w[i-1][-1]==',' else 7 if w[i] in('and','but','that','because','so','when','which','if','y','e','pero','mas','que','porque','así','então','cuando','quando','si','se') else 0)+(12 if w[i-1].lower() in KISA else 0)
    i=min(range(1,len(w)),key=puan); return bol(c[:i])+bol(c[i:])
KISA=set('a an the of to in on at by for from with that and but or un una el la los las de del al en con por para su lo que y o u um uma os as do da dos das no na nos nas em com ao à e daquele daquela aquele aquela'.split())
C=[];c=[]
for k,(w,son) in enumerate(W):
    c.append(k)
    if son or re.search(r'[.?!]$',w): C+=bol(c);c=[]
R={'P':'#FFA028','H':'#00C8F0','S':'#FFE14D'}  # dev timsah, öbür hayvanlar, sayılar
SAYI=r"(?:about |around |over )?(?:a hundred and seventy pounds|(?:forty-six|ninety|seven|six|four|five|two|three|nine|ten|fifteen|thirteen|thirty|five hundred)(?: tooth marks| million years| years| hundred miles| miles| feet| foot| inches| inch| tons| pounds| crocs| bones| tiny| eyes)|forty-six|half an inch|a few million years|In 2004|in 2025)"
_N='cuarenta y seis|quarenta e seis|ochenta|oitenta|cuarenta|quarenta|sesenta|sessenta|quince|quinze|trece|treze|diez|dez|nueve|nove|siete|sete|seis|cinco|cuatro|quatro|tres|três|dos|dois|duas|ochocientos|oitocentos'
if D!='en':SAYI=rf"(?:{_N})(?: marcas de dientes| marcas de dentes| millones de años| milhões de anos| años| anos| kilómetros| quilômetros| metros y medio| metros e meio| metros| kilos| quilos| toneladas| centímetros| cocodrilos| crocodilos| vértebras| ossos| patas| pernas| ojos| olhos)|cuarenta y seis|quarenta e seis|[Ee][nm] 20\d\d"
_H={'en':'sloths?|terror bird|turtle','es':'perezosos?|ave del terror|tortuga','pt':'preguiças?|ave do terror|tartaruga'}[D]
RX=re.compile(rf"(?P<P>Purussaurus)|(?P<H>\b(?:{_H})\b)|(?P<S>\b{SAYI}\b)")
def sat(t):  # iki satıra ortadan böl
    if len(t)<=40: return t
    i=min((m.start() for m in re.finditer(' ',t)),key=lambda i:abs(i-len(t)/2)); return t[:i]+'\n'+t[i+1:]
K=[]
for i,c in enumerate(C):
    a=S[c[0]][0]+ON; b=S[c[-1]][1]+ON+.35; nx=S[C[i+1][0]][0]+ON if i+1<len(C) else 1e9
    b=nx if nx-b<.5 else max(b,min(a+1.1,nx)); K.append((a,b,sat(' '.join(W[j][0] for j in c))))
def ts(x): x=round(x*1000);return f'{x//3600000:02}:{x//60000%60:02}:{x//1000%60:02},{x%1000:03}'
open(f'altyazi/{D}.srt','w').write('\n'.join(f'{i}\n{ts(a)} --> {ts(b)}\n{t}\n' for i,(a,b,t) in enumerate(K,1)))
ad={'W':1,'P':2,'H':3,'S':4}
def par(t):
    o=[];p=0;d=t.replace('\n',' ')
    for m in RX.finditer(d):
        if m.start()>p:o.append(('W',t[p:m.start()]))
        o.append((m.lastgroup,t[m.start():m.end()]));p=m.end()
    if p<len(t):o.append(('W',t[p:]))
    return ''.join(f'<s p="{ad[k]}">{html.escape(x,quote=False)}</s>' for k,x in o)
kalem=''.join(f'<pen id="{ad[k]}" b="1" fc="{r}" fo="254" bc="#000000" bo="0" et="3" ec="#000000"/>' for k,r in [('W','#FFFFFF'),*R.items()])
open(f'altyazi/{D}.ytt','w').write('<?xml version="1.0" encoding="utf-8"?>\n<timedtext format="3"><head>'+kalem+'<ws id="1" ju="2" pd="0" sd="0"/><wp id="1" ap="7" ah="50" av="94"/></head><body>\n'+'\n'.join(f'<p t="{round(a*1000)}" d="{round((b-a)*1000)}" wp="1" ws="1">{par(t)}</p>' for a,b,t in K)+'\n</body></timedtext>\n')
import xml.dom.minidom;xml.dom.minidom.parse(f'altyazi/{D}.ytt')
assert all(K[i][0]<K[i][1]<=K[i+1][0]+1e-6 for i in range(len(K)-1)) and ' '.join(t.replace('\n',' ') for *_,t in K)==' '.join(M.split())
print(len(K),'altyazı; en hızlı',sorted(((round(len(t)/(b-a),1),t[:50]) for a,b,t in K),reverse=True)[:4],'renkli',len(RX.findall(M.replace('\n',' '))),'son',ts(K[-1][1]))
