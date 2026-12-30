# Flow kliplerinin sesinde konuşma/müzik var mı (YAMNet) → klip_etiket.json {klip: [konuşma en çok, müzik en çok]}
import subprocess as sp,json,glob,csv,numpy as np,tensorflow_hub as hub
m=hub.load('https://tfhub.dev/google/yamnet/1');K=[r['display_name'] for r in csv.DictReader(open(m.class_map_path().numpy()))];D={}
for f in sorted(glob.glob('../flow/f??.mp4')):
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-vn','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
    if len(x)<1600:continue
    p=m(x/max(1e-4,abs(x).max()))[0].numpy();o=p.mean(0);D[f[-7:-4]]=[round(float(p[:,[i for i,k in enumerate(K) if any(s in k for s in S)]].max()),2) for S in(('Speech','Conversation','Narration','Singing'),('Music',))];print(f[-7:-4],D[f[-7:-4]],[K[j] for j in o.argsort()[::-1][:3]])
json.dump(D,open('klip_etiket.json','w'))
