# Sese göre kurgu: ses/zaman.json'daki cümle zamanlarına göre 3D sahneler, Flow klipleri ve Gemini görselleri. Çıktı 2560x1440, 24 kare, sesli.
# Kullanım: python3 kurgu.py plan (yalnız denetim) | python3 kurgu.py
import re,os,sys,glob,subprocess
from concurrent.futures import ProcessPoolExecutor
FPS=24;W,H=2560,1440;ON=3.6;SON=549.4 # ON: konuşmadan önceki görüntü; zamanlar ses dosyasının saniyesi
ORTA=(.5,.5);CAMUR=(.48,.50)
# başlangıç sn, görüntü, görüntünün kaçıncı saniyesinden, yakınlaştırma, yakınlaştırma merkezi
A=lambda t,k,b,ad,b2,*e:(t,k,b) if os.path.exists(f'../flow/{k}.mp4') else (t,ad,b2,*e) # Flow klibi gelince o, yoksa 3D sahne
K=[(-3.6, 'klip7', 0),(-0.2, 'kemik', .4),(3.6, 'kemik_b', 0),A(7.2, 'klip8', 0, 'kurban', 0),*([(14.6, 'batak_c', 0),(17.6, 'klip9', 0),(20.9, 'klip10', 3.8)] if os.path.exists('../flow/klip9.mp4') else [(13.5, 'batak_c', 0),(16.7, 'kurban_b', 0),(19.0, 'patlama', 0)]),(23.7, 'kemik_d', 1),(24.8, 'sayim', 0),(37.0, 'klip2', 0),(43.2, 'supheli', 0),
(48.2, 'dis_b', 0),A(51.6, 'klip17', 0, 'boy', 3.9),(55.5, 'harita1', 0),(63.9, 's03', 0),(66.4, 'klip1', 0),(69.0, 'kazi', 1),(73.3, 's11', 0, 1.35, (.56, .6)),(76.2, 's12', 0, 1.06, (.52, .6)),(79.2, 'kemik_c', 0),(84.0, 'kemik_b', 3.6),(87.2, 'izdis_b', 0),
(90.4, 'kesit', 3.8),A(96.5, 'klip20', 0, 'batak', 0),(103.0, 'kiyi', 0),(110.2, 'batak_b', 0),(116.4, 'klip1', 2.6),(122.0, 'yedi', 0),(130.5, 'yedi_b', 0),(135.0, 'izdis', 1),(139.0, 'dis', 0),
(143.0, 'supheli_b', 0),(146.1, 'sayim', 2),A(152.6, 'klip27', .6, 'kurek', 0),A(156.4, 'klip21', 1.2, 'batak_d', 0),(161.3, 's15', 0),A(164.0, 'klip22', 2.2, 'ince', 0),*([(167.6, 'klip23', 0)] if os.path.exists('../flow/klip23.mp4') else [(167.6, 'yassi', 0),(172.6, 'yassi_b', 0)]),(177.2, 'kucuk', 0),(180.4, 'sayim', 2.4),
(188.0, 's20', 0, 1.75, (.38, .72)),(191.2, 's20', 0),(194.3, 'klip3', 0),(202.5, 'dis', 2.7),(205.7, 'supheli_b', 2.8),(210.1, 's07', 0),(215.0, 'olcu', 0),(221.6, 'olcu_b', 4.5),(223.8, 'genc', 5.8),A(225.5, 'klip12', 0, 'kurban_b', 0),
(229.8, 'batak_c', 2.4),*([(233.3, 'klip11', 0)] if os.path.exists('../flow/klip11.mp4') else [(233.3, 'batak_b', .5),(238.0, 'kucuk', 0, 1.4)]),A(241.4, 'klip12', 4.6, 'kurban', 0, 1.2),A(244.2, 'klip11', 8, 'kucuk', 2.6, 2.0),A(246.1, 'klip10', 0, 'patlama', 0),(250.0, 'cene_b', 3.4),(252.6, 'kemik_d', 0),(257.3, 'izdis_b', 3),A(260.9, 'klip11', 1, 'batak_d', 3.6),
(263.1, 'kemik_e', 0),A(268.5, 'klip8', 5.2, 'kurban', 5),(271.2, 's04', 0),(278.3, 's12', 0, 1.8, (.84, .60)),(284.2, 'kemik_c', 4),(286.3, 's13', 0, 1.5, (.28, .36)),(289.2, 's05', 0, 1.9, (.44, .42)),(293.4, 'kazi_b', 0),
(299.9, 'harita2', 2.4),(305.5, 'klip4', 0),*([(313.0, 'klip25', 0)] if os.path.exists('../flow/klip25.mp4') else [(313.0, 'kus', 0),(316.6, 'kus_b', 0)]),(321.7, 'kusbacak', 0),(326.8, 'klip5', 0),(334.6, 's22', 0),(339.0, 'klip15', 0),(341.4, 'kusbacak_b', 0),
A(344.2, 'klip18', 0, 'kuspusu', 0),(349.8, 'col_b', 0),(352.6, 'kusbacak_b', 2.9),A(355.7, 'klip15', 1.8, 'genc', 0),(361.9, 'buluntu', 0),(367.0, 'kabuk', 1),(375.0, 'buluntu_c', .3),*([(377.8, 's17', 0),(380.2, 's16', 0, 1.9, (.72, .32))] if os.path.exists('../flow/klip13.mp4') else [(378.0, 'saldiri', 0),(381.0, 'saldiri_b', 0)]),
A(384.9, 'klip29', .8, 'boy', 0),(389.7, 's05', 0, 2.1, (.62, .52)),(392.5, 'dis_b', 0),(395.9, 'fil1', 0),(398.7, 'fil2', 0),*([(402.0, 'klip30', 0),(405.6, 'kalca', 0),(411.9, 'kalca_b', 0),(413.6, 'klip29', 5.4, 1.8, (.34, .5))] if os.path.exists('../flow/klip30.mp4') else [(402.0, 'kiyi', 7.2),(403.8, 'kalca', 0),(411.9, 'kalca_b', 0)]),(416.2, 'iyilesme', 0),(422.0, 'klip14', 0),(427.6, 'sayim', 0),(434.2, 'yedi_c', 0),(438.2, 'supheli', 5),(441.2, 'kemik_d', 3),(444.2, 'sayim', 6.8, 1.25, (0.48, 0.5)),(447.4, 'yedinci', 0),(456.0, 'kiyi_b', 0),A(460.9, 'klip10', 3.7, 'pusu', 0),
(465.2, 'yedinci', 5.5, 1.1, (0.48, 0.5)),A(467.5, 'klip17', 3.4, 'saldiri_c', 0),A(472.5, 'klip16', 0, 'kuru', 0),A(476.5, 'klip31', 0, 'daglar', 0),(484.4, 'klip6', 4.7),(487.9, 'klip16', 4),(490.4, 'klip13', 3.8),(494.3, 'buluntu_b', 0),
A(497.6, 'klip26', 0, 'col_c', 0),(503.0, 'kucuk_b', 0),(505.4, 'buluntu_c', 0),(510.4, 's02', 0, 1.7, (.42, .6)),(515.2, 'kazi_c', 0),(518.2, 's15', 0, 1.25, (.5, .6)),A(521.3, 'klip32', 0, 'olcu_b', 0),A(526.6, 'klip19', 0, 'kucuk_b', 2.4),
(531.8, 'gece', 0),(541.6, 'son', 1.2)]
_mid=[(.201,.448,.056,.042),(.894,.446,.094,.034),(.892,.520,.080,.034)] # midyeci üç tür; sayim karesinde merkez x,y ve yarıçaplar (0-1)
HALKA=[(148.6,152.4,_mid),(180.7,183.2,_mid+[(.161,.556,.170,.052),(.568,.420,.120,.045),(.938,.948,.085,.075)]),(445.6,447.4,[(.477,.488,.145,.052)])] # başı, sonu (ses sn), halkalar
YAZI=[('NEAR IQUITOS, PERU',61.7,63.8),('13 MILLION YEARS DOWN',94.0,96.4),('7 KINDS OF CROCS. 1 SWAMP.',127.0,130.3),('ABOUT 13 FEET',219.4,221.5),('500 MILES NORTH: COLOMBIA',303.0,305.4),('ABOUT 2 FEET',372.4,374.9),('OVER 30 FEET',387.0,389.7),('7 TONS OF BITE FORCE',396.6,398.6),('3 INSTEAD OF 2',410.2,412.8)]
oku=lambda d,ad:eval(re.search(rf'^(?:.*;)?{ad}=(dict\(.*?\n?.*?\))(?: #|;|\n)',open(d).read(),re.M|re.S).group(1))
SURE=eval(re.search(r'^SURE=(dict\(.*?\))',open('sahne.py').read(),re.M).group(1))
def uzun(a):return dict(klip6=10,klip7=4,klip11=10,klip16=10,klip22=6,klip23=10,klip24=6,klip25=10,klip27=6,klip28=4,klip32=4).get(a,8) if a[:4]=='klip' else 12 if a[0]=='s' and a[1:].isdigit() else 6 if a[-2:] in('_b','_c','_d','_e') else SURE[a]
def plan():
    P=[]
    for i,k in enumerate(K):
        t,ad,bas,z,m=(*k,*(1.,ORTA)[len(k)-3:]) if len(k)<5 else k;s=K[i+1][0] if i+1<len(K) else SON;assert s>t,k
        a,b=round((t+ON)*FPS),round((s+ON)*FPS);var=uzun(ad)-bas;P.append((i,ad,a,b,bas,min(1.,var/((b-a)/FPS)),z,m))
    return P
def kaynak(ad):
    import cv2
    if ad[:4]=='klip':
        c=cv2.VideoCapture(f'../flow/{ad}.mp4');L=[]
        while True:
            o,f=c.read()
            if not o:break
            L.append(cv2.imencode('.jpg',f,[1,97])[1])
        return lambda i:cv2.imdecode(L[min(i,len(L)-1)],1),len(L)
    if ad[1:].isdigit():f=cv2.resize(cv2.imread(f'../gemini/{ad}.png'),(W,H),interpolation=cv2.INTER_LANCZOS4);return lambda i:f,12*FPS
    F={int(os.path.basename(p)[:4]):p for p in glob.glob(f'bl/{ad}/*.jpg')};n=round(uzun(ad)*FPS)
    if not F:return None,0
    ek=[i for i in range(n) if i not in F]
    if ek:print('EKSİK KARE',ad,len(ek),ek[:8],flush=True)
    return lambda i:cv2.imread(F[min(F,key=lambda j:abs(j-i))]),n
def cek(p):
    import cv2,numpy as np
    cv2.setNumThreads(1);i,ad,a,b,bas,hiz,z,m=p;al,n=kaynak(ad)
    if not al and ad[-2:] in('_b','_c','_d','_e'):print('SAHNE YOK, aslı kondu',ad,flush=True);ad=ad[:-2];al,n=kaynak(ad);z*=1.25
    if not al:print('SAHNE YOK',ad,flush=True);al,n=(lambda i:np.zeros((H,W,3),np.uint8)),b-a+1;bas=0
    sabit=ad[1:].isdigit();v='format=gbrp' if sabit or ad[:4]=='klip' else 'unsharp=5:5:0.35,format=rgb24,vignette=PI/7,format=gbrp'
    r=RENK.get(ad) or RENK.get(ad[:-2] if ad[-2:-1]=='_' else ad)
    if r:v+=','+r+',format=gbrp'
    if i==0:v+=',fade=in:0:14'
    if K[i][0]==20.9:v+=f',fade=out:{b-a-8}:8' # saldırıdan kemiğe kısa kararma
    if b==P[-1][3]:v+=f',fade=out:{b-a-30}:30'
    v+=',noise=alls=3:allf=t,scale=out_range=tv:out_color_matrix=bt709,format=yuv420p'
    f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf',v,'-c:v','libx264','-crf','18','-preset','medium','-maxrate','20M','-bufsize','40M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',f'cikti/k{i:03d}.mp4'],stdin=subprocess.PIPE)
    def boy(x,zz):
        h,w=x.shape[:2];s=W/w*zz;cx=min(max(m[0]*w,w/2/zz),w-w/2/zz);cy=min(max(m[1]*h,h/2/zz),h-h/2/zz)
        return cv2.warpAffine(x,np.float32([[s,0,W/2-s*cx],[0,s,H/2-s*cy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    on={}
    def kare(j):
        if j not in on:
            if len(on)>2:on.clear()
            on[j]=boy(al(j),z)
        return on[j]
    for q in range(b-a):
        if sabit:x=boy(al(0),z*(1.02+.07*q/(b-a)))
        else:
            g=min(bas*FPS+q*hiz,n-1);j=int(g);u=g-j;x=kare(j)
            if u>.02 and j+1<n:x=cv2.addWeighted(x,1-u,kare(j+1),u,0)
        t=(a+q)/FPS-ON
        for yi,(s,g0,g1) in enumerate(YAZI):
            if g0<=t<=g1:
                Y=np.load(f'cikti/y{yi}.npy');o=min(1,(t-g0)/.5,(g1-t)/.4);r=x[1140:1390].astype(np.float32);A=Y[...,3:]*o;x=x.copy();x[1140:1390]=(r*(1-A)+Y[...,:3]*A).astype(np.uint8)
        for g0,g1,E in HALKA:
            if g0<=t<=g1 and ad=='sayim':
                y=x.copy();ox,oy=(W/2-W*z*min(max(m[0],.5/z),1-.5/z)),(H/2-H*z*min(max(m[1],.5/z),1-.5/z))
                for u,v_,rx,ry in E:cv2.ellipse(y,(round(u*W*z+ox),round(v_*H*z+oy)),(round(rx*W*z),round(ry*H*z)),0,0,360,(225,245,255),7,cv2.LINE_AA)
                o=.9*min(1,(t-g0)/.35,(g1-t)/.25);x=cv2.addWeighted(y,o,x,1-o,0)
        f.stdin.write(x.tobytes())
    f.stdin.close();assert f.wait()==0,ad;return f'k{i:03d}.mp4'
def yazilar():
    import numpy as np
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    f=ImageFont.truetype('Montserrat.ttf',84);f.set_variation_by_axes([500])
    for k,(m,*_) in enumerate(YAZI):
        I=Image.new('L',(W,H));d=ImageDraw.Draw(I);T=Image.new('L',(W,H));e=ImageDraw.Draw(T);x=150
        for c in m:d.text((x,1225),c,font=f,fill=255,stroke_width=11);e.text((x,1225),c,font=f,fill=255);x+=f.getlength(c)+12
        e.line((150,1212,240,1212),fill=250,width=3);g=np.asarray(I.filter(ImageFilter.GaussianBlur(30)),np.float32)[1140:1390]/255;g=np.minimum(g,.53);y=np.asarray(T,np.float32)[1140:1390]/255
        A=y+g*(1-y);R=np.zeros((250,W,4),np.float32);R[...,:3]=np.float32((238,246,250))*(y/np.maximum(A,1e-4))[...,None];R[...,3]=A;np.save(f'cikti/y{k}.npy',R)
P=plan();s=open('birlestir.py').read();RENK=eval(re.search(r'^RENK=(dict\(.*?\)) # karanlık',s,re.M|re.S).group(1));RENK.update({q:"curves=all='0/0 0.25/0.17 0.5/0.52 0.75/0.86 1/1',colorbalance=rs=-.07:bs=.07:rm=-.05:bm=.05,eq=saturation=1.25:gamma=1.3" for q in('genc','boy','ince','yassi','kurek','kacis','bosluk')});RENK['bosluk']+=',eq=gamma=1.8:contrast=1.15';RENK['harita1']=RENK['harita2']="curves=all='0/0 0.12/0.20 0.4/0.56 0.75/0.88 1/1'"
RENK['klip32']="hue=h='38*clip((t-.6)/1.6,0,1)+145*clip((t-2.6)/1.8,0,1)':s='1-.25*clip((t-2.6)/1.8,0,1)'" # "rengi kimse bilmiyor": deri kahve, yeşil, mavi
if __name__=='__main__':
    yavas=[(p[1],round(p[2]/FPS-ON,1),round(p[5],2)) for p in P if p[5]<.8];print(len(P),'çekim,',P[-1][3]/FPS,'sn; belirgin yavaşlayan:',yavas);assert all(p[5]>.55 for p in P),'görüntü yetmiyor'
    gor={};tek=0
    for _,ad,a,b,bas,h,*_ in P:
        fr={int(bas*FPS+q*h) for q in range(b-a)};tek+=len(fr&gor.get(ad,set()))/h;gor[ad]=gor.get(ad,set())|fr
    print('tekrar görünen: %.0f sn'%(tek/FPS))
    kul={p[1] for p in P};print('kullanılmayan:',sorted((set(SURE)|{'s03','s04','s05','s07'})-kul))
    if sys.argv[1:]==['plan']:sys.exit()
    os.makedirs('cikti',exist_ok=True);yazilar();secim=P if len(sys.argv)<2 else [P[int(x)] for x in sys.argv[1:]]
    with ProcessPoolExecutor(os.cpu_count()) as X:L=list(X.map(cek,secim))
    open('cikti/k.txt','w').write(''.join(f"file '{x}'\n" for x in L))
    if secim is not P:sys.exit()
    c=lambda k:subprocess.run(k,shell=True,check=True)
    c(f"ffmpeg -y -loglevel error -f concat -safe 0 -i cikti/k.txt -i ../ses/library_of_why_01_mix.mp3 -filter_complex '[1:a]apad[a]' -map 0:v -map '[a]' -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart cikti/library_of_why_01_cut.mp4")
    c("ffmpeg -y -loglevel error -i cikti/library_of_why_01_cut.mp4 -vf scale=1280:-2 -c:v libx264 -crf 25 -preset medium -c:a aac -b:a 128k -movflags +faststart cikti/kurgu_onizleme.mp4 && ffmpeg -y -loglevel error -i cikti/kurgu_onizleme.mp4 -vf fps=1/4,scale=320:-2,tile=10x14 -frames:v 1 cikti/kurgu_kareler.jpg && ls -la cikti/*cut* cikti/kurgu* && ffprobe -v error -show_entries format=duration,size -of compact cikti/library_of_why_01_cut.mp4")
    # denetim: her çekimin ilk, orta ve son karesi (satırda 2 çekim, sayfada 20) + donmuş/siyah bölümler
    import cv2,numpy as np
    ist={n:(i,j) for i,_,a,b,*_ in P for j,n in enumerate((a+2,(a+b)//2,b-3))};v=cv2.VideoCapture('cikti/kurgu_onizleme.mp4');S=[np.zeros((2250,2400,3),np.uint8) for _ in range((len(P)+19)//20)];n=0
    while True:
        o,f=v.read()
        if not o:break
        if n in ist:
            i,j=ist[n];f=cv2.resize(f,(400,225),interpolation=cv2.INTER_AREA);cv2.putText(f,f'{i} {P[i][1]} {n/FPS:.0f}s',(8,22),0,.6,(0,0,0),4);cv2.putText(f,f'{i} {P[i][1]} {n/FPS:.0f}s',(8,22),0,.6,(255,255,255),1);q=i%20;y=q//2*225;x=(q%2*3+j)*400;S[i//20][y:y+225,x:x+400]=f
        n+=1
    os.makedirs('deneme',exist_ok=True)
    for k,z in enumerate(S):cv2.imwrite(f'deneme/cekim{k}.jpg',z,[1,85])
    r=subprocess.run("ffmpeg -hide_banner -i cikti/kurgu_onizleme.mp4 -vf freezedetect=n=-52dB:d=0.8,blackdetect=d=0.3 -an -f null -",shell=True,capture_output=True,text=True).stderr
    print('DENETİM kare',n);print('\n'.join(re.findall(r'(freeze_start: [\d.]+|freeze_duration: [\d.]+|black_start.*)',r)))
