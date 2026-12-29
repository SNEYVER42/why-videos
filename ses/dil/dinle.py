# Şüpheli yerleri büyük modelle yeniden dinler: dil bas son
import subprocess as sp,numpy as np,os
from faster_whisper import WhisperModel
os.chdir(os.path.dirname(os.path.abspath(__file__)));m=WhisperModel('large-v3',compute_type='int8')
with open('dinle.txt','w') as f:
    for d,a,b in(('es',98,104),('es',152,160),('es',312,319),('es',334,341),('es',205,222),('pt',0,8),('pt',160,172),('pt',444,451)):
        x=np.frombuffer(sp.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f'{d}_voice.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout,np.float32)
        t=' '.join(s.text for s in m.transcribe(x,language=d)[0]);print(d,a,b,t);print(d,a,b,t,file=f)
