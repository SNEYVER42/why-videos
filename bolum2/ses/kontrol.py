# Okunan sesi yazıya döker, metinle karşılaştırır; kelime zamanlarını kurgu için kaydeder.
import re,json,difflib,subprocess
import numpy as np
from faster_whisper import WhisperModel
N=lambda s:re.sub(r"[^a-z0-9' ]",' ',re.sub(r'\[.*?\]',' ',s.lower().replace('’',"'")).replace('-',' ')).split()
# dosyayı ffmpeg açar: faster-whisper'ın kendi okuyucusu yeni PyAV ile düşüyor
X=np.frombuffer(subprocess.run('ffmpeg -v error -i bolum2/ses/anlatim.wav -ac 1 -ar 16000 -f f32le -',shell=True,capture_output=True,check=True).stdout,np.float32)
m=WhisperModel('small.en',compute_type='int8');W=[]
for s in m.transcribe(X,word_timestamps=True)[0]:W+=[(w.word.strip(),round(w.start,2),round(w.end,2)) for w in s.words]
json.dump(W,open('bolum2/ses/zaman.json','w'))
a=N(' '.join(open(f'bolum2/ses/{i}.txt').read() for i in(1,2,3,4)));b=[];Z=[]
for w,x,_ in W:
    for k in N(w):b.append(k);Z.append(x)
S=difflib.SequenceMatcher(None,a,b,autojunk=False)
with open('bolum2/ses/rapor.txt','w') as f:
    print(f'metin {len(a)} kelime, ses {len(b)} kelime, benzerlik {S.ratio():.3f}',file=f)
    for o,i,j,k,l in S.get_opcodes():
        if o!='equal':print(f'{Z[min(k,len(Z)-1)]:.1f} sn: "{" ".join(a[i:j])}" -> "{" ".join(b[k:l])}"',file=f)
