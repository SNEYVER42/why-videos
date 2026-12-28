# Okunan sesi yazıya döker, metinle karşılaştırır; kelime zamanlarını kurgu için kaydeder.
import re,json,difflib
from faster_whisper import WhisperModel
N=lambda s:re.sub(r"[^a-z0-9' ]",' ',re.sub(r'\[.*?\]',' ',s.lower().replace('’',"'")).replace('-',' ')).split()
m=WhisperModel('small.en',compute_type='int8');W=[]
for s in m.transcribe('ses/anlatim.wav',word_timestamps=True)[0]:W+=[(w.word.strip(),round(w.start,2),round(w.end,2)) for w in s.words]
json.dump(W,open('ses/zaman.json','w'))
a=N(' '.join(open(f'ses/{i}.txt').read() for i in(1,2,3)));b=[];Z=[]
for w,x,_ in W:
    for k in N(w):b.append(k);Z.append(x)
S=difflib.SequenceMatcher(None,a,b,autojunk=False)
with open('ses/rapor.txt','w') as f:
    print(f'metin {len(a)} kelime, ses {len(b)} kelime, benzerlik {S.ratio():.3f}',file=f)
    for o,i,j,k,l in S.get_opcodes():
        if o!='equal':print(f'{Z[min(k,len(Z)-1)]:.1f} sn: "{" ".join(a[i:j])}" -> "{" ".join(b[k:l])}"',file=f)
