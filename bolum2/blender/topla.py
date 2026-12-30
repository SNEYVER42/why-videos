# İşlerin çıktısını birleştirir. deneme: tablolar (deneme/tablo_N.jpg) ve süre listesi; tam: sahne başına mp4 (cikti/bNN.mp4)
import sys,glob,os,re,subprocess,json
from collections import defaultdict
K=sys.argv[2]
if sys.argv[1]=='deneme':
    from PIL import Image,ImageDraw,ImageFont
    S=defaultdict(list)
    for p in sorted(glob.glob(f'{K}/**/[bh][0-9]*/[0-9]*.png',recursive=True)):S[p.split('/')[-2]].append(p)
    os.makedirs('deneme',exist_ok=True);[os.remove(p) for p in glob.glob('deneme/tablo_*.jpg')];F=ImageFont.truetype('../../film/Montserrat.ttf',20);A=sorted(S);w,h=426,240
    for q in range(0,len(A),14):
        W=Image.new('RGB',(w*6+10,h*7),(40,0,40))
        for i,a in enumerate(A[q:q+14]):
            for j,p in enumerate(S[a][:3]):x=(i%2)*(w*3+10)+j*w;W.paste(Image.open(p).convert('RGB').resize((w,h)),(x,i//2*h))
            ImageDraw.Draw(W).text(((i%2)*(w*3+10)+5,i//2*h+3),a,font=F,fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
        W.save(f'deneme/tablo_{q//14+1}.jpg',quality=88)
    print('sahne',len(A))
else:
    z=json.load(open('../zaman.json'));os.makedirs('cikti',exist_ok=True);S=defaultdict(list);kotu=0
    for p in glob.glob(f'{K}/**/[bh][0-9][0-9]_*.mp4',recursive=True):a,i=re.search(r'([bh]\d\d)_(\d+)\.mp4',p).groups();S[a].append((int(i),os.path.abspath(p)))
    for a in sorted(S):
        open('l.txt','w').write(''.join(f"file '{p}'\n" for _,p in sorted(S[a])));subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','l.txt','-c','copy',f'cikti/{a}.mp4'],check=True)
        n=int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'cikti/{a}.mp4'],capture_output=True,text=True).stdout.strip().strip(','));g=round(z[a][1]*24);print(a,n,g,'' if n==g else 'EKSİK KARE');kotu+=n!=g
        if n!=g:os.remove(f'cikti/{a}.mp4')
    print('eksik sahne',kotu)
