# 2. bölümün kurgusu: zaman.json'daki sahneler sırayla, 2560x1440, 24 kare. python3 kurgu.py [sahne ...] (sahne verilirse yalnız onların kontrol kareleri)
import json,os,sys,subprocess as sp,numpy as np
from concurrent.futures import ProcessPoolExecutor
FPS=24;W,H=2560,1440;ON=.5;SON=.8 # konuşmadan önceki ve sonraki saniye
Z=json.load(open('zaman.json'));AD=list(Z);BIT=Z[AD[-1]][0]+Z[AD[-1]][1]
AR={'f01':(3.85,4.15),'f11':(0,2.5),'f16':(0,1.05),'f03':(1.35,2.65),'f04':(0,5.),'f29':(.75,5.2),'f26':(0,5.9),'f06':(.35,2.85),'f08':(1.3,2.7),'f17':(.2,1.6),'f28':(1.2,4.8),'f35':(0,3.3),'f39':(0,4.5)} # Flow klibinin kullanılabilir yeri: başı, uzunluğu
CEK={'f14':[(0,2.7),(3.3,2.8,1.7,0,.30)],'f05':[(0,3.2),(4.95,1.95,1.6,.06,0)],'f31':[(0,3.4),(3.4,2.15,1.65,.2,.25)],'f34':[(0,1.25),(2.65,2.35,1.5,1.,.45)]} # aynı klipten art arda çekimler: baş, uzunluk, yakınlık, merkez x, y. Aradaki bozuk kareler (bükülen kuyruk) atlanır.
SESB={'f34':1.04} # bu klibin sesi şu saniyeden başlar ki çarpma görüntüyle birlikte duyulsun
KIRP={'f03':(1.3,.6,.8),'f10':(1.55,.155,0),'f12':(1.28,0,.5),'f16':(1.45,.95,.6)} # yakınlık, merkez x, y
RENK={'f27':"selectivecolor=greens=-.35 .25 .35 .12:yellows=-.1 .12 .0 .05"}
# Gemini görselleri: çekimler (başlangıç sn, yakınlık baş, son, merkez baş, merkez son). Uzun kalan görsel iki ya da üç ayrı kadraja bölünür.
o=(.5,.5)
G={'g01':[(0,1.02,1.14,o,(.52,.62))],'g02':[(0,1.05,1.14,(.5,.45),(.62,.42))],'g03':[(0,1.02,1.09,o,(.52,.5)),(2.45,1.65,1.85,(.50,.62),(.54,.68))],
'g04':[(0,1.02,1.10,o,(.5,.5)),(3.45,1.75,1.95,(.50,.72),(.50,.76))],'g05':[(0,1.25,1.12,(.38,.45),(.58,.5))],'g06':[(0,1.42,1.50,(.37,.50),(.39,.50)),(3.05,2.1,2.3,(.26,.52),(.30,.51))],
'g07':[(0,1.02,1.12,o,(.49,.44)),(4.85,1.85,2.1,(.5,.30),(.5,.32))],'g08':[(0,1.02,1.08,o,o),(2.75,1.42,1.52,(.34,.58),(.42,.58)),(5.95,1.9,2.05,(.60,.38),(.63,.36))],
'g09':[(0,1.05,1.22,o,(.42,.55))],'g10':[(0,1.18,1.06,(.42,.45),(.54,.5))],'g11':[(0,1.05,1.32,(.5,.5),(.62,.44))],'g12':[(0,1.05,1.3,o,(.49,.5))],
'g13':[(0,1.03,1.3,o,(.60,.62))],'g16':[(0,1.03,1.10,o,o),(2.65,1.75,1.9,(.50,.80),(.50,.82))],
'g17':[(0,1.02,1.12,o,(.5,.54)),(3.95,1.55,1.5,(.22,.5),(.32,.5)),(6.0,1.55,1.5,(.78,.5),(.68,.5))],'g18':[(0,1.05,1.3,o,(.5,.55))],'g19':[(0,1.02,1.12,o,(.5,.48))],
'g20':[(0,1.05,1.12,o,(.45,.5)),(2.85,1.75,1.95,(.36,.5),(.345,.5))],'g21':[(0,1.2,1.35,(.5,.55),(.5,.6))],'g22':[(0,1.02,1.10,o,o),(2.6,1.06,1.13,(.48,.5),(.5,.5),'poster'),(5.0,1.9,2.05,(.40,.45),(.43,.46),'poster'),(7.0,2.15,2.3,(.55,.50),(.56,.53),'poster')],
'g23':[(0,1.05,1.15,o,(.5,.55))],'g24':[(0,1.02,1.10,o,o),(4.25,1.8,2.1,(.50,.54),(.505,.55))],'g25':[(0,1.05,1.25,o,(.5,.60))],'g26':[(0,1.05,1.4,o,(.58,.62))],'g27':[(0,1.05,1.18,(.45,.5),(.5,.52))],'g29':[(0,1.02,1.12,o,(.5,.55)),(3.4,1.6,1.8,(.36,.62),(.48,.64))]}
YAZI=[('147 MILLION YEARS AGO','b74',.5,2.5),('3 TONS','f02',2.6,4.6),('ALBANY COUNTY, 1999','g01',.2,3.0),('BIG AL, 17 YEARS OLD','f25',.5,3.8),
('2005','g29',.1,2.9),('HUNTER OR SCAVENGER?','g17',4.0,7.8),('CAN THE TAIL GET IT THERE?','g19',.3,3.5),('VERSION 1','f10',.05,1.9),('VERSION 2','b31',2.2,5.1),('A DIFFERENT ALLOSAURUS','f32',.4,3.4),('KENTROSAURUS, ABOUT 15 FEET','f35',2.6,5.3),('2014: ONE POSTER','g22',.4,2.55)]
def plan(): # sahne, ilk kare, son kare (hariç)
    P=[]
    for i,a in enumerate(AD):
        b=Z[AD[i+1]][0]+ON if i+1<len(AD) else BIT+ON+SON;P.append((a,0 if i==0 else round((Z[a][0]+ON)*FPS),round(b*FPS)))
    return P
def yazi():
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    f=ImageFont.truetype('../film/Montserrat.ttf',80);f.set_variation_by_axes([600]);Y={}
    for m,a,t0,t1 in YAZI:
        w=int(sum(f.getlength(c)+10 for c in m))+240;I=Image.new('L',(w,250));T=Image.new('L',(w,250));d,e=ImageDraw.Draw(I),ImageDraw.Draw(T);x=110
        for c in m:d.text((x,85),c,font=f,fill=255,stroke_width=12);e.text((x,85),c,font=f,fill=255);x+=f.getlength(c)+10
        g=np.minimum(np.asarray(I.filter(ImageFilter.GaussianBlur(26)),np.float32)/255,.6);y=np.asarray(T,np.float32)/255;A=y+g*(1-y);Y[a]=(np.float32((225,242,250))*(y/np.maximum(A,1e-4))[...,None],A[...,None],t0,t1)
    return Y
def koy(x,Y,t): # soldan açılan yazı ve altındaki çizgi
    import cv2
    R,A,t0,t1=Y
    if not t0<=t<=t1:return x
    ss=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)));h,w=A.shape[:2];ac=ss((t-t0)/.7);so=ss((t1-t)/.35);m=np.clip((ac*(w+200)-np.arange(w))/200,0,1).astype(np.float32)[None,:,None]*so;y0,x0=1120,60;x=x.copy();r=x[y0:y0+h,x0:x0+w].astype(np.float32);B=A*m;x[y0:y0+h,x0:x0+w]=(r*(1-B)+R*B).astype(np.uint8)
    n=int((w-220)*ac)
    if n>2 and so>.02:q=x[y0+70:y0+74,x0+110:x0+110+n].astype(np.float32);x[y0+70:y0+74,x0+110:x0+110+n]=(q*(1-.9*so)+np.float32((60,150,255))*.9*so).astype(np.uint8)
    return x
PAR=[(3.0,.572,.590),(3.5,.570,.583),(4.0,.548,.597),(4.5,.540,.583),(5.0,.540,.597),(5.5,.555,.597),(6.0,.561,.570),(6.5,.555,.597),(7.2,.555,.570)] # f01: yaranın kare içindeki yeri (sn, x, y)
def parla(x,t): # yara yerinde kırmızı parlama
    import cv2
    k=min(1,max(0,(t-3.1)/.7));k*=.80+.20*np.cos((t-3.8)*4.2)
    if k<=0:return x
    T=[p[0] for p in PAR];cx,cy=np.interp(t,T,[p[1] for p in PAR])*W,np.interp(t,T,[p[2] for p in PAR])*H;r=240;a,b=int(cx)-r,int(cy)-r;Y,X=np.mgrid[b:b+2*r,a:a+2*r];q=(X-cx)**2+(Y-cy)**2;p=x[b:b+2*r,a:a+2*r].astype(np.float32);hay=1-np.clip((cv2.GaussianBlur(p,(0,0),7).mean(-1)-105)/35,0,1);g=(.62*np.exp(-q/(2*36**2))+.30*np.exp(-q/(2*72**2)))*k*hay;x=x.copy();x[b:b+2*r,a:a+2*r]=np.clip(255-(255-p)*(1-np.clip(g,0,1)[...,None]*np.float32((.07,.17,1.))),0,255).astype(np.uint8);return x
def kaynak(a,n):
    import cv2
    if a[0]=='g':
        C=G[a];R={}
        for r in {c[5] if len(c)>5 else a for c in C}:im=cv2.imread(f'gorsel/{r}.jpg');k=max(1.,3000/im.shape[1]);R[r]=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4) if k>1 else im
        for q in range(n):
            t=q/FPS;i=max(j for j,c in enumerate(C) if c[0]<=t+1e-6);t0,z0,z1,m0,m1=C[i][:5];im=R[(C[i]+(a,))[5]];h,w=im.shape[:2];t1=C[i+1][0] if i+1<len(C) else n/FPS;u=(t-t0)/(t1-t0);u=u+.25*(u*u*(3-2*u)-u);z=z0*(z1/z0)**u;s=max(W/w,H/h)*z;cx,cy=(w*(m0[0]+(m1[0]-m0[0])*u),h*(m0[1]+(m1[1]-m0[1])*u));cx=min(max(cx,W/2/s),w-W/2/s);cy=min(max(cy,H/2/s),h-H/2/s)
            yield cv2.warpAffine(im,np.float32([[s,0,W/2-s*cx],[0,s,H/2-s*cy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        return
    p=f'flow/{a}.mp4' if a[0]=='f' else f'blender/cikti/{a}.mp4';v=''
    if not os.path.exists(p):yield from (np.zeros((H,W,3),np.uint8) for _ in range(n));return
    if a in CEK: # çekimlerin hızı aynı, süreleri uzunluklarıyla orantılı
        C=CEK[a];TL=sum(c[1] for c in C);e=[round(n*sum(c[1] for c in C[:i])/TL) for i in range(len(C)+1)]
        for c,x,y in zip(C,e,e[1:]):yield from klip(a,p,c[0],c[1],y-x,*(c[2:] or (1,.5,.5)))
    elif a[0]=='f':
        L=float(sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout);yield from klip(a,p,*AR.get(a,(0,L)),n,*KIRP.get(a,(1,.5,.5)))
    else:yield from oku(p,'',n)
def klip(a,p,bas,L,n,z,mx,my): # klibin bas..bas+L arası n kareye yayılır
    hiz=min(1.,L/(n/FPS));assert hiz>.55,(a,hiz);v=f'trim=start={bas}:duration={L},setpts=(PTS-STARTPTS)/{hiz:.5f},'+('minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,' if hiz<.97 else 'fps=24,')
    v+=f'crop=iw/{z}:ih/{z}:(iw-ow)*{mx}:(ih-oh)*{my},' if z>1 else '';yield from oku(p,v+(RENK[a]+',' if a in RENK else ''),n)
def oku(p,v,n):
    f=sp.Popen(['ffmpeg','-v','error','-i',p,'-vf',v+f'tpad=stop=60:stop_mode=clone,trim=end_frame={n},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.3,format=bgr24','-f','rawvideo','-'],stdout=sp.PIPE)
    for q in range(n):
        b=f.stdout.read(W*H*3);assert len(b)==W*H*3,(p,q,n);yield np.frombuffer(b,np.uint8).reshape(H,W,3)
    f.stdout.close();f.wait()
def cek(i):
    import cv2;cv2.setNumThreads(1);a,b,e=P[i];n=e-b;Y=YA.get(a);son=i==len(P)-1;v='noise=alls=3:allf=t,scale=out_range=tv:out_color_matrix=bt709,format=yuv420p'
    if i==0:v='fade=in:0:10,'+v
    if son:v=f'fade=out:{n-26}:26,'+v
    f=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf',v,'-c:v','libx264','-crf','18','-preset','medium','-maxrate','22M','-bufsize','44M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',f'cikti/{i:03d}.mp4'],stdin=sp.PIPE);K=[]
    for q,x in enumerate(kaynak(a,n)):
        t=q/FPS-(ON if i==0 else 0)
        if a=='f01':x=parla(x,t+3.1) # PAR saatleri filmin başından; f01 3,1. saniyede girer
        if Y:x=koy(x,Y,t)
        f.stdin.write(x.tobytes())
        if q in(2,n//2,n-3):K.append(cv2.resize(x,(400,225),interpolation=cv2.INTER_AREA))
    f.stdin.close();assert f.wait()==0,a
    K=np.concatenate(K,1);[cv2.putText(K,f'{a} {b/FPS:.0f}s',(6,20),0,.6,c,w) for c,w in(((0,0,0),4),((0,255,255),1))];return K
P=plan();YA=None
if __name__=='__main__':
    import cv2;assert P[0][1]==0 and all(x[2]==y[1] for x,y in zip(P,P[1:]));assert set(G)=={a for a in AD if a[0]=='g'};assert all(c[-1][0]<Z[a][1]-1 for a,c in G.items());YA=yazi();os.makedirs('cikti',exist_ok=True);S=[i for i,p in enumerate(P) if len(sys.argv)<2 or p[0] in sys.argv[1:]]
    yok=[a for a in AD if not os.path.exists({'g':f'gorsel/{a}.jpg','f':f'flow/{a}.mp4'}.get(a[0],f'blender/cikti/{a}.mp4')) and (len(sys.argv)<2 or a in sys.argv)];print('EKSİK SAHNE (siyah kondu)',yok) if yok else None
    with ProcessPoolExecutor(os.cpu_count()) as X:K=list(X.map(cek,S))
    for k in range(0,len(K),20):
        q=K[k:k+20];q+=[np.zeros_like(K[0])]*(len(q)%2);cv2.imwrite(f'cikti/tablo_{k//20}.jpg',np.concatenate([np.concatenate(q[j:j+2],1) for j in range(0,len(q),2)]),[1,85])
    if len(sys.argv)>1:sys.exit()
    open('cikti/l.txt','w').write(''.join(f"file '{i:03d}.mp4'\n" for i in S));F='cikti/library_of_why_02.mp4';c=lambda *k:sp.run(['ffmpeg','-y','-v','error',*k],check=True)
    c('-f','concat','-safe','0','-i','cikti/l.txt','-i','ses/library_of_why_02_mix.mp3','-filter_complex','[1:a]apad[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',F);c('-i',F,'-vf','scale=1280:-2','-c:v','libx264','-crf','25','-preset','medium','-c:a','aac','-b:a','128k','-movflags','+faststart','cikti/onizleme_02.mp4')
    n=int(sp.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',F],capture_output=True,text=True).stdout.strip().strip(','));print('kare',n,'beklenen',P[-1][2],'sn',n/24);assert n==P[-1][2]
    r=sp.run(['ffmpeg','-hide_banner','-i','cikti/onizleme_02.mp4','-vf','freezedetect=n=-52dB:d=1,blackdetect=d=.3','-an','-f','null','-'],capture_output=True,text=True).stderr;print('\n'.join(l.split('] ')[-1] for l in r.splitlines() if 'freeze_' in l or 'black_start' in l))
