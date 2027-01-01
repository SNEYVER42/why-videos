# 2. bölümün sesi: konuşma + 3 müzik + ortam + Flow kliplerinin kendi sesi (YAMNet: konuşma ya da müzik duyulan klip kapalı). ses/klip_etiket.json iş akışında üretilir.
import subprocess as sp,re,os,sys,json,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.argv=sys.argv[:1];sys.path.insert(0,os.path.abspath('..'));os.chdir('..');from kurgu import ON,SON,BIT,Z,AR,SESB;os.chdir('ses')
D=os.environ.get('DIL','en');CIK='library_of_why_02_mix'+('' if D=='en' else '_'+D)+'.mp3';SR=48000;TOP=BIT+ON+SON;N=int(TOP*SR);t=np.arange(N)/SR-ON
def ac(p,hedef=None,enc=99):
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2);y=np.tile(x,(max(1,int(np.ceil(3.2*SR/len(x)))),1));L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',sp.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128','-f','null','-'],input=y.tobytes(),capture_output=True).stderr.decode())[-1]);print(p,round(len(x)/SR,1),'sn',L,'LUFS',flush=True);return x if hedef is None else x*10**(min(enc,hedef-L)/20)
def koy(x,s):
    y=np.zeros((N,2),np.float32);a=int((s+ON)*SR);x=x[max(0,-a):];a=max(0,a);n=min(len(x),N-a);y[a:a+n]=x[:n];return y
rampa=lambda a,b,f:np.clip(np.minimum((t-a)/f,(b-t)/f),0,1).astype(np.float32)[:,None]
def uzat(x,sn,g=5.): # sonunu başına yumuşak geçişle bağlayarak uzatır
    e=np.flatnonzero(np.sqrt((x[:len(x)//4800*4800].reshape(-1,4800*2)**2).mean(1))>10**(-50/20));x=x[e[0]*4800:(e[-1]+1)*4800];k=int(g*SR);r=np.linspace(0,1,k,dtype=np.float32)[:,None];y=x.copy()
    while len(y)<sn*SR:y=np.concatenate([y[:-k],y[-k:]*np.sqrt(1-r)+x[:k]*np.sqrt(r),x[k:]])
    return y[:int(sn*SR)]
V=koy(ac('library_of_why_02_voice.mp3' if D=='en' else f'{D}_voice.mp3',-16),0);A1,B1=Z['f10'][0],Z['g16'][0];A2=Z['f36'][0]
M=koy(uzat(ac('muzik/m1.mp3',-32),A1+6),-ON)*rampa(-ON-.1,A1+2.5,3.5)+koy(uzat(ac('muzik/m2.mp3',-31),B1-A1+4),A1-1)*rampa(A1-1,B1+2,3)+koy(uzat(ac('muzik/m3.mp3',-32),A2-B1+6),B1-1)*rampa(B1-1,A2+3,4)+koy(uzat(ac('muzik/m1.mp3',-32),BIT-A2+6),A2-1)*rampa(A2-1,BIT+SON+1.2,3.)
for a,b in((306.3,308.4),(520.9,522.9)):M*=1-rampa(a,b,.25) # iki espride müzik susar
E=np.zeros((N,2),np.float32);don=lambda x:np.tile(x,(N//len(x)+1,1))[:N]
ova,depo=don(ac('muzik/ova.mp3',-38)),don(ac('muzik/depo.mp3',-42));ET=json.load(open('klip_etiket.json'));gecis=ac('muzik/gecis.mp3',-30);kemik=ac('muzik/kemik.mp3',-30)
for a,(b,d) in Z.items():
    m=rampa(b-.25,b+d+.25,.5)
    if a[0]=='f':
        E+=ova*m;k,mu=ET.get(a,(1,1))
        if k>.25 or mu>.25 or a=='f38':print('klip sesi kapalı',a,k,mu);continue
        x=ac(f'../flow/{a}.mp4',{'f16':-25,'f17':-27,'f34':-26,'f26':-29}.get(a,-32),14);o=int(SESB.get(a,AR.get(a,(0,))[0])*SR);x=x[o:o+int((d+.3)*SR)];r=np.clip(np.minimum(np.arange(len(x)),len(x)-np.arange(len(x)))/(.3*SR),0,1).astype(np.float32)[:,None];E+=koy(x*r,b)
    else:E+=depo*m
    if a[0]=='h':E+=koy(gecis,b-.35)
for a,g in(('b08',.3),('b15',.4),('b38',.5),('b41',.3),('b68',.4)):E+=koy(kemik,Z[a][0]+g)
k=SR//20;r=np.sqrt((V[:N//k*k,0].reshape(-1,k)**2).mean(1));g=np.zeros_like(r);u=0.
for i,q in enumerate(r):u+=(float(q>.012)-u)*(.35 if q>.012 else .05);g[i]=u
g=np.interp(np.arange(N),np.arange(len(g))*k+k/2,g).astype(np.float32)[:,None];MM=M*10**(-5*g/20);EE=E*10**(-3*g/20);Y=V+MM+EE;print('tepe',float(abs(Y).max()))
sp.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','volume=1dB,alimiter=limit=0.82:level=disabled','-b:a','256k',CIK],input=Y.astype(np.float32).tobytes(),check=True);ac(CIK)
for a in('b01','b09','g08','b22','f14','f20','b36','b45','b56','g22','f39'):
    b,d=Z[a];s=slice(int((b+ON)*SR),int((b+d+ON)*SR));q=lambda z:round(float(20*np.log10(np.sqrt((z[s]**2).mean())+1e-9)),1);print(a,'konuşma',q(V),'müzik',q(MM),'ortam',q(EE),'dB')
