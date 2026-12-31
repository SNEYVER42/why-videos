# Short dublajlarını (shorts/ses) büyük modelle dinler, beklenen metinle karşılaştırır -> shorts/ses/dinle.txt
import subprocess as sp,numpy as np,sys,os,io,contextlib,difflib,glob
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../../shorts');sys.path.insert(0,'.');import dublaj
from faster_whisper import WhisperModel
m=WhisperModel('large-v3',compute_type='int8')
with open('ses/dinle.txt','w') as f:
    for p in sorted(glob.glob('ses/*.m4a'),key=lambda p:(int(p[4:].split('_')[0]),p)):
        n,d=p[4:-4].split('_');t=' '.join(s.text for s in m.transcribe(np.frombuffer(sp.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout,np.float32),language=d)[0])
        with contextlib.redirect_stdout(io.StringIO()):_,W,C=dublaj.yerler(n,d,'../bolum2/' if int(n)>8 else '../',.5 if int(n)>8 else 3.6)
        B=' '.join(w[0] for s,e,_,_ in C.values() for w in W[s:e+1]);a,b=[[dublaj.nn(x) for x in q.split()] for q in(B,t)];S=difflib.SequenceMatcher(None,a,b,autojunk=False)
        r=f'{n} {d} benzerlik {S.ratio():.2f} | '+'; '.join(f'{" ".join(a[i:j])} -> {" ".join(b[k:l])}' for o,i,j,k,l in S.get_opcodes() if o!='equal');print(r);print(r,file=f)
