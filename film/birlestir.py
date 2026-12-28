# kareler → sahne videoları → tek film (2560x1440, 24 kare, sessiz)
import glob,os,subprocess,sys,ast,re,shutil
from PIL import Image,ImageDraw,ImageFont,ImageFilter
SURE=eval(re.search(r'^SURE=(dict\(.*?\))',open('sahne.py').read(),re.M).group(1));os.makedirs('cikti',exist_ok=True)
YAZI=dict(kabuk=('ABOUT 2 FEET',6.6,9.6),boy=('OVER 30 FEET',4.6,7.6),fil1=('7 TONS OF BITE FORCE',.9,3.7),yedi=('7 KINDS OF CROCS. 1 SWAMP.',5.3,7.7),olcu=('ABOUT 13 FEET',4.6,6.8)) # metin, giriş, çıkış (sn)
GEL=dict(kemik=1.2,kurban=.7,kazi=.5,yedi=.5,genc=.4,daglar=.5,gece=.4,kiyi=.5,kabuk=.4,iyilesme=.5,son=.5);GIT=dict(kemik=.7,buluntu=.4,bosluk=.18,fil2=.35,iyilesme=.3,kacis=.5,son=.5,pusu=.35,izdis=.4,olcu=.35,genc=.4,daglar=.4,gece=1.6);S=[]
RENK=dict(su="curves=all='0/0 0.12/0.24 0.35/0.60 0.7/0.88 1/1',eq=saturation=1.1",
    daglar="curves=all='0/0 0.25/0.15 0.5/0.48 0.75/0.82 1/1',eq=saturation=1.3",yedi="curves=all='0/0 0.12/0.17 0.4/0.52 1/1'",supheli="curves=all='0/0 0.1/0.19 0.35/0.56 0.7/0.88 1/1',eq=saturation=1.05",olcu="curves=all='0/0 0.1/0.21 0.35/0.60 0.7/0.90 1/1',eq=saturation=1.05",gece="curves=all='0/0 0.12/0.17 0.4/0.50 1/1'") # karanlık sahneyi açar
def yazi(ad,m):
    f=ImageFont.truetype('Montserrat.ttf',58)
    try:f.set_variation_by_axes([500])
    except Exception as e:print('yazı ağırlığı',e)
    I=Image.new('RGBA',(2560,1440));d=ImageDraw.Draw(I);x=150
    for g in(1,0):
        q=x
        for c in m:d.text((q,1230),c,font=f,fill=(0,0,0,255) if g else (250,246,238,255),stroke_width=9*g,stroke_fill=(0,0,0,255));q+=f.getlength(c)+9
        if g:a=I.getchannel('A').filter(ImageFilter.GaussianBlur(30)).point(lambda v:min(135,v));I=Image.new('RGBA',I.size);I.putalpha(a);d=ImageDraw.Draw(I)
    d.line((x,1212,x+90,1212),fill=(245,240,230,255),width=3);I.save(f'cikti/{ad}.png')
for ad,sn in SURE.items():
    n=round(sn*24);k={int(os.path.basename(p)[:4]):p for p in glob.glob(f'bl/{ad}/*.jpg')};ek=[i for i in range(n) if i not in k]
    if not k:print('SAHNE YOK',ad);continue
    if ek:print('EKSİK',ad,ek)
    os.makedirs(f'sira/{ad}',exist_ok=True)
    for i in range(n):shutil.copy(k[min(k,key=lambda j:abs(j-i))],f'sira/{ad}/{i:04d}.jpg')
    v='scale=2560:1440:flags=lanczos,unsharp=5:5:0.35,format=rgb24,vignette=PI/7,format=gbrp'
    if ad in RENK:v+=','+RENK[ad]+',format=gbrp'
    if ad in GEL:v+=f',fade=in:0:{round(GEL[ad]*24)}'
    if ad in GIT:q=round(GIT[ad]*24);v+=f',fade=out:{n-q}:{q}'
    a=['ffmpeg','-y','-loglevel','error','-framerate','24','-i',f'sira/{ad}/%04d.jpg']
    if ad in YAZI:
        m,b,c=YAZI[ad];yazi(ad,m);a+=['-loop','1','-framerate','24','-t',str(sn),'-i',f'cikti/{ad}.png'];v=f'[0]{v}[a];[1]format=rgba,fade=in:st={b}:d=0.5:alpha=1,fade=out:st={c-.4}:d=0.4:alpha=1[b];[a][b]overlay=shortest=1'
    v+=',noise=alls=3:allf=t,scale=out_range=tv:out_color_matrix=bt709,format=yuv420p'
    subprocess.run(a+['-filter_complex',v,'-frames:v',str(n),'-c:v','libx264','-crf','18','-preset','slow','-maxrate','24M','-bufsize','48M','-r','24','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',f'cikti/{ad}.mp4'],check=True);S.append(ad)
open('cikti/l.txt','w').write(''.join(f"file '{a}.mp4'\n" for a in S));subprocess.run('ffmpeg -y -loglevel error -f concat -safe 0 -i cikti/l.txt -c copy -movflags +faststart cikti/library_of_why_01_scenes.mp4 && ffmpeg -y -loglevel error -i cikti/library_of_why_01_scenes.mp4 -vf scale=1280:-2 -crf 23 -preset medium -c:v libx264 cikti/onizleme.mp4 && ffmpeg -y -loglevel error -i cikti/onizleme.mp4 -vf "fps=1/2,scale=384:-2,tile=8x11" -frames:v 1 cikti/kareler.jpg && ls -la cikti && ffprobe -v error -show_entries stream=width,height,avg_frame_rate,pix_fmt,color_space -show_entries format=duration,size -of compact cikti/library_of_why_01_scenes.mp4',shell=True,check=True)
