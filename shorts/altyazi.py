# Short 1 altyazıları (14 dil): uzun videonun onaylı çevirileri + Short'ta kısalan iki cümle -> altyazi/<dil>.srt ve renkli .ytt
import re,html,os,xml.dom.minidom
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('altyazi',exist_ok=True)
Z={1:(0,3.3),3:(3.3,9.31),79:(9.31,11.83),80:(11.83,15.43),81:(15.43,21.35),84:(21.89,23.49),85:(23.49,25.01),86:(26.31,28.09),87:(28.09,31.5)}
KISA={ # 1. ve 79. cümle Short'ta kısaldı
'ar':('هذه عظمة ساق عليها 46 أثر سن.','وهذه المرة أنت الكسلان.'),
'de':('Das ist ein Beinknochen mit 46 Zahnspuren.','Und diesmal bist du das Faultier.'),
'fil':('Buto ito ng binti na may 46 na marka ng ngipin.','At ngayon, ikaw ang sloth.'),
'fr':('Voici un os de patte avec 46 marques de dents.',"Et cette fois, le paresseux, c'est toi."),
'hi':('यह टाँग की हड्डी है जिस पर दाँतों के 46 निशान हैं।','और इस बार स्लॉथ आप हैं।'),
'id':('Ini tulang kaki dengan 46 bekas gigi.','Dan kali ini kamulah kungkangnya.'),
'it':("Questo è l'osso di una zampa con 46 segni di denti.",'E stavolta il bradipo sei tu.'),
'ko':('이것은 이빨 자국이 46개나 있는 다리뼈입니다.','이번에는 당신이 나무늘보입니다.'),
'ro':('Acesta e un os de picior cu 46 de urme de dinți.','Iar acum leneșul ești tu.'),
'th':('นี่คือกระดูกขาที่มีรอยฟัน 46 รอย','คราวนี้คุณคือสลอธ'),
'tr':('Bu, üzerinde 46 diş izi olan bir bacak kemiği.','Bu sefer tembel hayvan sensin.'),
'vi':('Đây là khúc xương chân có 46 vết răng.','Và lần này bạn là con lười.')}
TAM={ # es ve pt'nin çevirisi kendi seslendirme metninden
'es':('perezoso',['Este es un hueso de pata con 46 marcas de dientes.','Era de un perezoso que bajó a la orilla de un pantano en Perú, hace 13 millones de años.','Y esta vez tú eres el perezoso.','Tienes sed, y seguramente has hecho esto 100 veces.','Miras el agua y no hay nada, solo un par de bultos, muy juntos, del tamaño de una nuez.','Ya has visto bultos antes.','Metes una pata.','Esos eran sus ojos.','No había terminado de crecer, y ya podía hacerle eso a una pata.']),
'pt':('preguiça',['Este é um osso de perna com 46 marcas de dentes.','Ele era de uma preguiça que desceu até a beira de um pântano no Peru, 13 milhões de anos atrás.','E desta vez você é a preguiça.','Você está com sede, e já deve ter feito isso umas 100 vezes.','Você olha para a água e não tem nada ali, só dois calombos, bem juntos, do tamanho de uma noz.','Você já viu calombos antes.','Você põe um pé na água.','Aqueles eram os olhos dele.','Ele ainda não tinha terminado de crescer, e já fazia aquilo com uma perna.'])}
K_=open('../altyazi/diller.py').read();exec(K_[K_.index('RENK='):K_.index('for f in sorted')])  # RENK, ts, bol
for D in sorted([*KISA,*TAM]):
    if D in TAM:H,m=TAM[D];C=dict(zip(Z,m,strict=True))
    else:
        S=dict(l.split('|',1) for l in open(f'../altyazi/dil/{D}.txt').read().splitlines());H=S['H'];C={i:S[str(i)] for i in Z if i not in(1,79)};C[1],C[79]=KISA[D]
    n=26 if D=='ko' else 40 if D in('th','hi') else 48;K=[]
    for i,(a,b) in Z.items():
        p=bol(C[i],n);L=sum(map(len,p));x=a
        for q in p:
            y=x+(b-a)*len(q)/L;r=bol(q,n//2+3);K.append((x,y,' \n'.join(r) if len(r)==2 else q));x=y
    RX=re.compile(rf'(?P<a3>{H})|(?P<a4>\d+(?:[.,]\d+)?)',re.I)
    def par(t):
        o=[];p=0
        for m in RX.finditer(t):o+=[(1,t[p:m.start()]),(int(m.lastgroup[1]),m[0])];p=m.end()
        return ''.join(f'<s p="{k}">{html.escape(x,quote=False)}</s>' for k,x in o+[(1,t[p:])] if x)
    open(f'altyazi/{D}.srt','w').write('\n'.join(f'{i}\n{ts(a)} --> {ts(b)}\n{t}\n' for i,(a,b,t) in enumerate(K,1)).replace(' \n','\n'))
    # av=28: gömülü İngilizce yazının (yüzde 21-26) hemen altı
    open(f'altyazi/{D}.ytt','w').write('<?xml version="1.0" encoding="utf-8"?>\n<timedtext format="3"><head>'+''.join(f'<pen id="{k}" b="1" fc="{r}" fo="254" bc="#000000" bo="0" et="3" ec="#000000"/>' for k,r in RENK.items())+'<ws id="1" ju="2" pd="0" sd="0"/><wp id="1" ap="1" ah="50" av="28"/></head><body>\n'+'\n'.join(f'<p t="{round(a*1000)}" d="{round((b-a)*1000)}" wp="1" ws="1">{par(t)}</p>' for a,b,t in K)+'\n</body></timedtext>\n')
    xml.dom.minidom.parse(f'altyazi/{D}.ytt')
    assert all(K[i][0]<K[i][1]<=K[i+1][0]+1e-6 for i in range(len(K)-1)) and K[-1][1]<=31.54
    assert ' '.join(t.replace(' \n',' ') for *_,t in K)==' '.join(C[i] for i in Z)
    print(D,len(K),'en hızlı',max((round(len(t)/(b-a),1),t.replace('\n','/')) for a,b,t in K),'satır',max(len(s) for *_,t in K for s in t.split('\n')))
