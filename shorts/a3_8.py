# Short 3–8 altyazı verisi: cümleler uzun videonun onaylı çevirileri, zamanlar s<no>.py kesim listesinden. Short'ta yarım kalan üç cümle ayrıca kısalır.
import json
_g={};exec(open(f's{NO}.py').read(),_g);SON=_g['SURE'];CIK=f'altyazi{NO}';KISA={};Z={}
_sn=lambda t:sum(float(x)*k for x,k in zip(t.replace(',','.').split(':'),(3600,60,1)))
_R=[(_sn(b),_sn(c)) for b,c in re.findall(r'^\d+\n(\S+) --> (\S+)$',open('../altyazi/en.srt').read(),re.M)]
_I=[int(l.split('|')[0]) for l in open('../altyazi/dil/tr.txt') if l.split('|')[0].isdigit()];_t=0
for a,b in _g['P']:
    for j,i in enumerate(_I):
        x,y=_R[i-1][0],_R[(_I[j+1]-2) if j+1<len(_I) else -1][1]
        if a>1 and x<b-.2 and y>a+.2:Z[i]=(max(0,_t+max(x,a)-a),min(SON,_t+min(y,b)-a))
    _t+=b-a
_k=[*Z]
for p,q in zip(_k,_k[1:]):Z[p]=(Z[p][0],min(Z[p][1],Z[q][0]))
Y148=dict(tr='Hâlâ bulamadığın bir tane var.',es='Y todavía te falta uno.',pt='E ainda tem um que você não achou.',de='Und einen hast du immer noch nicht gefunden.',fr="Et il y en a toujours un que tu n'as pas trouvé.",it="E ce n'è ancora uno che non hai trovato.",ro='Și mai e unul pe care nu l-ai găsit.',ar='وما زال هناك واحد لم تجده.',hi='और एक अब भी है जो आपको नहीं मिला।',id='Dan masih ada satu yang belum kamu temukan.',fil='At may isa ka pang hindi nakikita.',vi='Và vẫn còn một con bạn chưa tìm ra.',th='และยังมีอีกตัวที่คุณหาไม่เจอ',ko='그런데 아직 못 찾은 녀석이 하나 있습니다.')
Y44=dict(tr='Bugün dünyada böyle bir yer yok.',ko='오늘날 지구에 그런 곳은 없습니다.',th='ทุกวันนี้ไม่มีที่แบบนั้นบนโลก')
Y190=dict(th='ตัวใหญ่หายไปหลายล้านปีแล้ว')
_E=json.load(open('esp_por.json'));TAM={}
for D in Y148:
    S=_E[D] if D in _E else dict(l.split('|',1) for l in open(f'../altyazi/dil/{D}.txt').read().splitlines());H={'es':'ave del terror|perezoso','pt':'ave do terror|preguiça'}.get(D) or S['H']
    son='।' if D=='hi' else '.';kes=lambda s:re.split('[,،]',s)[0].rstrip()+son
    TAM[D]=(H,[Y148[D] if i==148 else Y44.get(D) or kes(S['44']) if i==44 else Y190.get(D) or kes(S['190']) if i==190 else S[str(i)] for i in Z])
