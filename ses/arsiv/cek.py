# Openverse'ten (yalnız cc0/pdm) her tür için 4 aday indirir; YAMNet ile adayların ve Flow kliplerinin içeriğini etiketler (konuşma/müzik denetimi).
import subprocess as sp,json,sys,glob,os,numpy as np
for l in open('liste.txt'):
    ad,a,b,q=l.strip().split(' ',3)
    if glob.glob(f'{ad}_*'):continue
    r=sp.run([sys.executable,'sfx_search.py','--query',q,'--min-ms',a,'--max-ms',b,'--max-results','4'],capture_output=True,text=True);print('##',ad,q,r.stderr[-300:])
    try:d=json.loads(r.stdout)
    except ValueError:print('ARAMA OKUNAMADI',r.stdout[:500]);continue
    for i,x in enumerate(d if isinstance(d,list) else d.get('results',[])):
        assert x['license'] in('cc0','pdm'),x
        print(ad,i,x.get('title'),x.get('duration_ms') or x.get('duration'),x['license'],x.get('foreign_landing_url') or x.get('source'))
        sp.run([sys.executable,'sfx_fetch.py','--audio-url',x['audio_url'],'--name',f'{ad}_{i}','--attribution',x['attribution'],'--dir','.','--credits','kaynak.txt'],check=False)
import tensorflow_hub as hub,csv
m=hub.load('https://tfhub.dev/google/yamnet/1');K=[r['display_name'] for r in csv.DictReader(open(m.class_map_path().numpy()))]
for f in sorted(glob.glob('*.mp3')+glob.glob('*.wav')+glob.glob('*.ogg')+glob.glob('*.flac'))+sorted(glob.glob('../../flow/*.mp4')):
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-vn','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
    if len(x)<1600:print(f,'BOŞ');continue
    x=x/max(1e-4,abs(x).max());p=m(x)[0].numpy();o=p.mean(0);t=o.argsort()[::-1][:5];print(os.path.basename(f),round(len(x)/16000,1),'sn',', '.join(f'{K[j]} {o[j]:.2f}' for j in t),'| konuşma en çok %.2f, müzik en çok %.2f'%(p[:,K.index('Speech')].max(),p[:,K.index('Music')].max()))
# klip20-26 etiketleme
