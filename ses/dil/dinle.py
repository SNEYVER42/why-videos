# Şüpheli yerleri büyük modelle yeniden dinler: dil bas son
import subprocess as sp,numpy as np,os
from faster_whisper import WhisperModel
os.chdir(os.path.dirname(os.path.abspath(__file__)));m=WhisperModel('large-v3',compute_type='int8')
with open('dinle.txt','w') as f:
    for d,a,b in(('pt',394.5,406),('pt',405.3,416.5),('pt',318,323),('es',227,235)):
        x=np.frombuffer(sp.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f'../../bolum2/ses/{d}_voice.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout,np.float32)
        t=' '.join(s.text for s in m.transcribe(x,language=d)[0]);print(d,a,b,t);print(d,a,b,t,file=f)
