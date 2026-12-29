# Bitmiş filmde yalnız verilen çekimleri değiştirir: python3 yama.py 39 82 (kurgu.py'deki çekim sıraları; toplam süre ve ses aynı kalmalı)
import sys,subprocess,kurgu
c=lambda k:subprocess.run(k,shell=True,check=True)
say=lambda f:int(subprocess.run(f'ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 {f}',shell=True,capture_output=True,text=True,check=True).stdout.strip().strip(','))
no=sorted(map(int,sys.argv[1:]));son=kurgu.P[-1][3];ara=[(kurgu.P[i][2],kurgu.P[i][3],i) for i in no]
S=sorted({x for a,b,_ in ara for x in(a,b)}-{0,son})
c('mkdir -p parca && ffmpeg -y -loglevel error -i eski.mp4 -map 0:v -c copy -f segment -segment_frames %s -reset_timestamps 1 parca/%%03d.mp4'%','.join(map(str,S)))
L=[];n=0
for j,(a,b) in enumerate(zip([0]+S,S+[son])):
    y=next((i for q,r,i in ara if q==a),None);f=f'parca/{j:03d}.mp4' if y is None else f'cikti/k{y:03d}.mp4'
    assert say(f)==b-a,(f,say(f),b-a);L.append(f);n+=b-a
assert n==son==say('eski.mp4')
open('l.txt','w').write(''.join(f"file '{x}'\n" for x in L))
c('ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i eski.mp4 -map 0:v -map 1:a -c copy -movflags +faststart cikti/library_of_why_01_cut.mp4')
c('ffmpeg -y -loglevel error -i cikti/library_of_why_01_cut.mp4 -vf scale=1280:-2 -c:v libx264 -crf 25 -preset medium -c:a aac -b:a 128k -movflags +faststart cikti/kurgu_onizleme.mp4')
assert say('cikti/kurgu_onizleme.mp4')==son;print('TAMAM',son,'kare')
