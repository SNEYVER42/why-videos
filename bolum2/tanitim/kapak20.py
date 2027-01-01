# 20 farklı kapak denemesi → kapak20/01.jpg..20.jpg. python3 kapak20.py [numara ...]; önce blender/kapak.py (x.png) ve blender/kapak20.py (alt.png)
import sys,os,subprocess as sp,numpy as np,cv2;from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
W,H=1280,720;BY,SR,KR='#FFFFFF','#FFD21F','#FF2A12';FD='/usr/share/fonts/truetype/google-fonts/ofl/';A=FD+'anton/Anton-Regular.ttf';G=lambda a:Image.open(f'../gorsel/{a}.jpg').convert('RGB');K={}
def kare(p,t):
    b=sp.run(['ffmpeg','-v','error','-ss',str(t),'-i',p,'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True,check=True).stdout;return Image.fromarray(cv2.imdecode(np.frombuffer(b,np.uint8),1)[...,::-1])
def kirp(im,x,y,w): # oran olarak sol üst köşe ve genişlik; 16:9
    a,b=im.size;k=(int(x*a),int(y*b),int((x+w)*a),int(y*b+w*a*9/16));assert k[2]<=a+1 and k[3]<=b+1,(k,im.size);return im.crop(k).resize((W,H),Image.LANCZOS)
def ton(im,p=1.,k=1.2,r=1.15):return ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(p)).enhance(k)).enhance(r).filter(ImageFilter.UnsharpMask(2,70,2))
def golge(im,y0,y1,g=.9,renk=(6,7,12)): # y0'dan y1'e koyulaşır
    L=Image.fromarray(np.repeat((np.clip((np.arange(H)-y0)/(y1-y0),0,1)*255*g).astype(np.uint8)[:,None],W,1));im=im.copy();im.paste(renk,mask=L);return im
def vin(im,g=.75):
    Y,X=np.mgrid[0:H,0:W];q=np.hypot((X-W/2)/W,(Y-H/2)/H)*1.5;return Image.fromarray((np.asarray(im,np.float32)*(1-g*np.clip(q-.45,0,1))[...,None]).astype(np.uint8))
def yaz(im,L,boy,xy,sag=False,kal=10):
    d=ImageDraw.Draw(im);f=ImageFont.truetype(A,boy);x,y=xy;x-=sum(d.textlength(s+' ',font=f) for s,_ in L) if sag else 0
    for s,r in L:d.text((x,y),s,font=f,fill=r,stroke_width=kal,stroke_fill='black');x+=d.textlength(s+' ',font=f)
def isi(im,p,r,g=(255,40,10)):
    i=Image.new('RGB',(W,H));ImageDraw.Draw(i).ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=g);return ImageChops.screen(im,ImageChops.add(i.filter(ImageFilter.GaussianBlur(r*.6)),i.filter(ImageFilter.GaussianBlur(r*.2))))
def yara(im,p,a,b): # derideki kızıl yara: koyu iç, kanlı kenar, yumuşak geçiş
    for e,c,bl in((9,(150,14,6),5),(2,(70,4,2),3),(-5,(22,0,0),3)):
        m=Image.new('L',(W,H));ImageDraw.Draw(m).ellipse([p[0]-a-e,p[1]-b-e,p[0]+a+e,p[1]+b+e],fill=235);im.paste(c,mask=m.filter(ImageFilter.GaussianBlur(bl)))
def ok(im,c,u,e,k=1.,r=KR):
    d=ImageDraw.Draw(im)
    for o,q in((9,'black'),(0,r)):d.polygon([(c,u-o*1.6),(c+62*k+o,u+82*k+o*.6),(c+25*k+o,u+82*k+o*.6),(c+25*k+o,e+o),(c-25*k-o,e+o),(c-25*k-o,u+82*k+o*.6),(c-62*k-o,u+82*k+o*.6)],fill=q)
def halka(im,p,a,b,w=13):
    d=ImageDraw.Draw(im)
    for o,r in((5,'black'),(0,KR)):d.ellipse([p[0]-a-o,p[1]-b-o,p[0]+a+o,p[1]+b+o],outline=r,width=w+2*o)
def egri(im,P,w=22): # ikinci dereceden eğri ok
    t=np.linspace(0,1,60)[:,None];P=np.array(P,float);q=(1-t)**2*P[0]+2*t*(1-t)*P[1]+t*t*P[2];u=(q[-1]-q[-6]);u/=np.linalg.norm(u);n=np.array([-u[1],u[0]]);d=ImageDraw.Draw(im)
    for o,r in((8,'black'),(0,KR)):
        v=q[:-3];[d.ellipse([x-w/2-o,y-w/2-o,x+w/2+o,y+w/2+o],fill=r) for x,y in np.concatenate([v[:-1]+(v[1:]-v[:-1])*k/6 for k in range(6)])];s=q[-1]-u*52;d.polygon([tuple(q[-1]+u*(30+o*1.5)),tuple(s+n*(46+o*1.5)-u*o),tuple(s-n*(46+o*1.5)-u*o)],fill=r)
LEVHA=2 # olay yerindeki numaralı levha sayısı
def siluet(): # allo.jpg'deki hayvanın maskesi
    global _S
    if '_S' not in globals():
        im=cv2.imread('../gorsel/allo.jpg');s=cv2.resize(im,(1288,725));m=np.full(s.shape[:2],cv2.GC_BGD,np.uint8);hls=[(50,370),(360,275),(640,238),(860,240),(1000,195),(1100,190),(1180,235),(1180,310),(1040,330),(930,400),(915,520),(850,512),(820,440),(770,430),(760,560),(830,600),(720,605),(690,540),(690,440),(660,450),(600,520),(600,600),(515,605),(530,480),(590,400),(420,335),(220,320),(60,372)]
        cv2.fillPoly(m,[np.int32(hls)],cv2.GC_PR_FGD);m[cv2.dilate((m>0).astype(np.uint8),np.ones((25,25)))*(m==0)>0]=cv2.GC_PR_BGD;cv2.grabCut(s,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);k=((m==1)|(m==3)).astype(np.uint8);k=cv2.morphologyEx(cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3))),cv2.MORPH_CLOSE,np.ones((7,7)));n,l,st,_=cv2.connectedComponentsWithStats(k);_S=(l==1+st[1:,4].argmax()).astype(np.uint8)*255
    return _S
def k(f):K[int(f.__name__[1:])]=f;return f
@k
def k1(): # canlı hayvan, doğal yara, ok
    im=ton(kirp(G('allo'),.167,.066,.776),.80,1.25);im=golge(im,330,0);p=(603,458);im=isi(im,p,30);yara(im,p,17,12);ok(im,p[0],p[1]+38,p[1]+235);yaz(im,(('IMPOSSIBLE?',SR),),160,(40,-12));return im
@k
def k2(): # röntgen, kalçaya yakın
    x=Image.open('../blender/bl/k/x.png').convert('RGB');s=.90;x=x.resize((int(1920*s),int(1080*s)),Image.LANCZOS);o=(-215,-82);im=Image.new('RGB',(W,H),(1,3,8));im.paste(x,o);im=ImageEnhance.Contrast(im).enhance(1.12);p=(768*s+o[0],664*s+o[1]);im=isi(im,p,48)
    d=ImageDraw.Draw(im);d.ellipse([p[0]-25,p[1]-21,p[0]+25,p[1]+21],fill=(24,0,4),outline=(255,232,220),width=6);ok(im,p[0],p[1]+40,H-12,1.05);yaz(im,(('HOW?',SR),),230,(34,-40));return im
@k
def k3(): # yerden bakış: diken izleyicinin önünden yukarı
    im=ImageEnhance.Contrast(Image.open('../blender/bl/k/alt.png').convert('RGB').resize((W,H),Image.LANCZOS)).enhance(1.15);yaz(im,(('STRAIGHT',BY),),170,(672,280));yaz(im,(('UP?',SR),),230,(672,452));return im
@k
def k4(): # iki araba boyunda iskelet
    im=ton(kirp(kare('/home/claude/w/bs/b05.mp4',3.42),.05,.10,.90),.95,1.2);im=golge(im,430,640,.8);yaz(im,(('THIS BIG.',BY),('STABBED.',SR)),150,(150,520));return im
@k
def k5(): # burun buruna
    im=ton(kirp(kare('../flow/f31.mp4',7.6),.10,.03,.72),.92,1.3);im=golge(im,430,690,.9);yaz(im,(('WHO HIT',BY),('FIRST?',SR)),165,(40,500));return im
@k
def k6(): # göz
    im=vin(ton(kirp(kare('../flow/f11.mp4',2.5),.0,.0,1.),.95,1.3),1.);im=golge(im,440,700,.85);yaz(im,(('IT GOT',BY),('STABBED',SR)),165,(40,500));return im
@k
def k7(): # kuyruk ucu, daire
    im=vin(ton(kirp(G('stego'),.50,.13,.50),.72,1.35),.8);halka(im,(935,452),185,92,15);yaz(im,(('THIS',BY),('TAIL?',SR)),190,(40,490));return im
@k
def k8(): # delikli kemik fotoğrafı
    im=ton(kirp(G('g13'),.10,.06,.90),1.12,1.3);halka(im,(778,495),105,98,15);yaz(im,(('WHAT',BY),),160,(40,-10));yaz(im,(('FITS?',SR),),160,(40,165));return im
@k
def k9(): # dosya ve damga
    im=vin(ton(kirp(G('g12'),.18,.09,.66),1.,1.25),.7);T=Image.new('RGBA',(900,300),(0,0,0,0));d=ImageDraw.Draw(T);f=ImageFont.truetype(A,180);d.text((450,142),'UNSOLVED',font=f,fill=(235,20,8,255),anchor='mm',stroke_width=7,stroke_fill=(252,244,228,255));d.rounded_rectangle([12,18,888,282],22,outline=(252,244,228,255),width=26);d.rounded_rectangle([17,23,883,277],20,outline=(235,20,8,255),width=16);T=T.rotate(11,Image.BICUBIC,expand=True);g=T.split()[3];im.paste((0,0,0),(192,196),g.filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*.75)));im.paste(T,(186,186),T);return im
@k
def k10(): # röntgen masası ve büyüteç
    im=ton(kirp(G('g24'),.13,.09,.74),.95,1.25);halka(im,(668,402),112,112,15);im=golge(im,470,700,.9);yaz(im,(('LOOK',BY),('CLOSER',SR)),160,(330,510));return im
@k
def k11(): # sabıka fotoğrafı
    im=ton(kirp(kare('../flow/f24.mp4',3.5),.0,.0,1.).convert('L').convert('RGB'),1.02,1.35,1.);im=vin(im,.7);T=Image.new('RGB',(620,230),(14,14,16));d=ImageDraw.Draw(T);d.rectangle([7,7,612,222],outline=(235,235,235),width=5);d.text((310,96),'SUSPECT',font=ImageFont.truetype(A,150),fill=(255,210,31),anchor='mm');d.text((310,196),'WYOMING  147 MILLION YEARS AGO',font=ImageFont.truetype(A,32),fill=(235,235,235),anchor='mm');im.paste(T.rotate(0),(30,470));return im
@k
def k12(): # eski tablo ve eğri ok
    im=ton(kirp(G('g27'),.06,.10,.80),.95,1.25);egri(im,((612,505),(450,660),(410,400)));yaz(im,(('LIKE',BY),('THIS?',SR)),170,(520,512));return im
@k
def k13(): # ikiye bölünmüş ekran
    a=ton(kirp(G('allo'),.60,.14,.40),.85,1.35,1.3);b=ton(kirp(kare('../flow/f24.mp4',3.5),.08,.05,.92),.95,1.3,1.1).transpose(Image.FLIP_LEFT_RIGHT);a=a.transform((W,H),Image.AFFINE,(1,0,330,0,1,0));m=Image.new('L',(W,H));ImageDraw.Draw(m).polygon([(700,0),(W,0),(W,H),(560,H)],fill=255);im=a;b=b.transform((W,H),Image.AFFINE,(1,0,-430,0,1,0));im.paste(b,mask=m);d=ImageDraw.Draw(im);d.line([(700,-5),(560,H+5)],fill='white',width=14);im=golge(im,480,700,.85);yaz(im,(('WHO',BY),('WON?',SR)),190,(330,480));return im
@k
def k14(): # olay yeri: tebeşir çizgisi
    im=ton(kirp(Image.open('../yeni/iki_araba.jpg').convert('RGB'),.02,.69,.30),.42,1.3,.35);im=ImageChops.multiply(im,Image.new('RGB',(W,H),(200,215,255)));S=cv2.resize(siluet(),None,fx=.93,fy=.93);o=np.zeros((H,W),np.uint8);h,w=S.shape;y0=-8;q0=-y0;q=S[q0:];o[:q.shape[0],40:40+w]=q[:,:W-40];C,_=cv2.findContours(o,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);r=np.random.RandomState(1);M=np.zeros((H,W),np.uint8);cv2.drawContours(M,C,-1,255,13);M=cv2.GaussianBlur(M,(0,0),1.6).astype(float)*np.clip(cv2.GaussianBlur(r.rand(H,W),(0,0),1.1)*3.2-.75,.35,1);im.paste((244,244,238),mask=Image.fromarray(M.astype(np.uint8)))
    p=(int(40+.93*686),int(y0+.93*425));im=isi(im,p,34);d=ImageDraw.Draw(im)
    for n,(x,y) in enumerate(((p[0]+150,p[1]+75),(1060,500))[:LEVHA],1):d.polygon([(x-46,y+60),(x-26,y-44),(x+26,y-44),(x+46,y+60)],fill=(255,205,20),outline='black');d.text((x,y+6),str(n),font=ImageFont.truetype(A,72),fill='black',anchor='mm')
    T=Image.new('RGB',(1700,74),(255,205,20));e=ImageDraw.Draw(T);[e.text((i*560+20,37),'CRIME SCENE  DO NOT CROSS',font=ImageFont.truetype(A,46),fill='black',anchor='lm') for i in range(4)];T=T.rotate(-5,expand=True,resample=Image.BICUBIC);mm=Image.new('L',(1700,74),255).rotate(-5,expand=True,resample=Image.BICUBIC);im.paste(T,(-160,-62),mm);yaz(im,(('WHO',BY),('DID IT?',SR)),140,(36,548));return im
@k
def k15(): # düz sarı zemin, siyah siluet
    im=Image.new('RGB',(W,H),(255,206,10));S=Image.fromarray(siluet()).resize((1198,674),Image.LANCZOS);im.paste((12,12,14),(60,92),S);p=(60+int(686*.93),92+int(425*.93));d=ImageDraw.Draw(im);d.ellipse([p[0]-24,p[1]-24,p[0]+24,p[1]+24],fill=(255,255,255));ok(im,p[0],p[1]+34,p[1]+225,1.15);d.text((36,-14),'FROM BELOW?',font=ImageFont.truetype(A,165),fill=(12,12,14));return im
@k
def k16(): # gece, yatan hayvan
    im=ton(kirp(kare('../flow/f20.mp4',2.0),.06,.10,.80),1.25,1.35,1.2);yaz(im,(('IT NEVER',BY),),150,(36,-14));yaz(im,(('HEALED',SR),),150,(36,150));return im
@k
def k17(): # kara tahta
    im=ton(kirp(G('g19'),.02,.03,.96),.95,1.3);im=golge(im,470,700,.85);yaz(im,(('CAN IT',BY),('BEND?',SR)),165,(300,500));return im
@k
def k18(): # ağaca çarpma
    im=ton(kirp(kare('../flow/f34.mp4',3.05),.36,.16,.64),.88,1.35);im=golge(im,450,700,.85);yaz(im,(('THROUGH',BY),('BONE?',SR)),165,(40,500));return im
@k
def k19(): # müzedeki diken
    im=ton(kirp(G('g09'),.10,.05,.88),.92,1.3);im=golge(im,250,455,.97);yaz(im,(('THE',BY),('WEAPON?',SR)),190,(40,470));return im
@k
def k20(): # gazete
    im=Image.new('RGB',(W,H),(232,224,204));r=np.random.RandomState(3);im=Image.fromarray(np.clip(np.asarray(im,np.float32)+cv2.GaussianBlur(r.normal(0,1,(H,W)),(0,0),2)[...,None]*9,0,255).astype(np.uint8));d=ImageDraw.Draw(im);S='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf';s_=(24,22,20)
    d.text((W/2,44),'THE JURASSIC TIMES',font=ImageFont.truetype(S,54),fill=s_,anchor='mm');[d.line([(40,y),(W-40,y)],fill=s_,width=w) for y,w in((84,5),(92,2))];d.text((W/2,182),'DINOSAUR STABBED',font=ImageFont.truetype(A,168),fill=s_,anchor='mm')
    a=kirp(G('allo'),.04,.10,.90).convert('L').resize((820,461)).crop((0,40,820,431));a=np.asarray(ImageEnhance.Contrast(a).enhance(1.5),np.float32);Y,X=np.mgrid[0:391,0:820];n=(np.sin((X+Y)*.9)+np.sin((X-Y)*.9))*32;im.paste(Image.fromarray(np.where(a+n>122,226,34).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7)).convert('RGB'),(40,300));d.rectangle([40,300,860,691],outline=s_,width=3)
    for c in(892,1078):[d.rectangle([c,y,c+(162 if (y//20)%7 else 105),y+7],fill=(112,106,96)) for y in range(430,690,20)]
    d.text((1066,360),'NO ONE KNOWS HOW',font=ImageFont.truetype(A,46),fill=s_,anchor='mm');p=(40+int((.533-.04)/.90*820),300-40+int((.576-.10)*461/.9));halka(im,(p[0],p[1]+4),52,44,10);return im
if __name__=='__main__':
    os.makedirs('kapak20',exist_ok=True)
    for n in [int(x) for x in sys.argv[1:]] or sorted(K):im=K[n]();assert im.size==(W,H);im.save(f'kapak20/{n:02d}.jpg',quality=94)
    def sayfa(N,sut,w,ad): # numaralı tablo
        h=w*9//16;st=-(-len(N)//sut);b=max(22,w//16);T=Image.new('RGB',(sut*(w+14)+14,st*(h+b+18)+10),(24,24,26));d=ImageDraw.Draw(T);f=ImageFont.truetype(A,b)
        for i,n in enumerate(N):x,y=14+i%sut*(w+14),6+i//sut*(h+b+18);T.paste(Image.open(f'kapak20/{n:02d}.jpg').resize((w,h),Image.LANCZOS),(x,y+b+10));d.text((x+2,y),f'KAPAK {n}',font=f,fill='white')
        T.save('kapak20/'+ad,quality=92)
    sayfa(range(1,11),2,1100,'Kapaklar_1_10.jpg');sayfa(range(11,21),2,1100,'Kapaklar_11_20.jpg');sayfa(range(1,21),5,210,'Telefon_boyu.jpg')
