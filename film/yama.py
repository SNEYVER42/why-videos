# Bitmiş filmde yalnız verilen çekimleri değiştirir: python3 yama.py 39 82 (kurgu.py'deki çekim sıraları; toplam süre aynı kalmalı; ses ses/ içindeki karışımdan gelir)
import sys,subprocess,kurgu
c=lambda k:subprocess.run(k,shell=True,check=True)
say=lambda f:int(subprocess.run(f'ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 {f}',shell=True,capture_output=True,text=True,check=True).stdout.strip().strip(','))
no=sorted(map(int,sys.argv[1:]));son=kurgu.P[-1][3];ara=[(kurgu.P[i][2],kurgu.P[i][3],i) for i in no]
S=sorted(({a for a,_,_ in ara}^{b for _,b,_ in ara})-{0,son}) # yan yana değişen çekimlerin iç sınırı eski filmde anahtar kare olmayabilir, yalnız dış sınırlardan kes
c('mkdir -p parca && ffmpeg -y -loglevel error -i eski.mp4 -map 0:v -c copy -f segment -segment_frames %s -reset_timestamps 1 parca/%%03d.mp4'%','.join(map(str,S)))
L=[];n=0
for j,(a,b) in enumerate(zip([0]+S,S+[son])):
    f=[f'cikti/k{i:03d}.mp4' for q,r,i in ara if a<=q<b] or [f'parca/{j:03d}.mp4']
    assert sum(map(say,f))==b-a,(f,b-a);L+=f;n+=b-a
assert n==son==say('eski.mp4')
open('l.txt','w').write(''.join(f"file '{x}'\n" for x in L))
c('ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i ../ses/library_of_why_01_mix.mp3 -filter_complex "[1:a]apad[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart cikti/library_of_why_01_cut.mp4')
c('ffmpeg -y -loglevel error -i cikti/library_of_why_01_cut.mp4 -vf scale=1280:-2 -c:v libx264 -crf 25 -preset medium -c:a aac -b:a 128k -movflags +faststart cikti/kurgu_onizleme.mp4')
assert say('cikti/kurgu_onizleme.mp4')==son;print('TAMAM',son,'kare')
