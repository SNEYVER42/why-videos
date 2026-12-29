# Konuşma + müzik + ortam sesi. Zamanlar konuşma dosyasının saniyesi; çıktı film zamanında (konuşma ON sn gecikmeli).
import subprocess as sp,re,os,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)));SR=48000;ON=3.6;N=int(553*SR);t=np.arange(N)/SR-ON
def ac(p,hedef=None): # hedef: LUFS
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
    L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',sp.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1]);ac.L=L;print(p,round(len(x)/SR,1),'sn',L,'LUFS',flush=True)
    return x if hedef is None else x*10**((hedef-L)/20)
def koy(x,s):
    y=np.zeros((N,2),np.float32);a=int((s+ON)*SR);n=min(len(x),N-a);y[a:a+n]=x[:n];return y
def rampa(a,b,f):return np.clip(np.minimum((t-a)/f,(b-t)/f),0,1).astype(np.float32)[:,None]
D=os.environ.get('DIL','');V=koy(ac(f'dil/{D}_voice.mp3' if D else 'library_of_why_01_voice.mp3',-16),0)
M=koy(ac('muzik/m1.mp3',-32),-1.4)*rampa(-1.5,197,4)+koy(ac('muzik/m2.mp3',-32),193.5)*rampa(193.5,352,4)+koy(ac('muzik/m3.mp3',-32),346)*rampa(346,551,4)
O={'bataklik':(-37,[(7.2,37),(96.5,122),(146.1,187.3),(225.5,250),(427.6,438),(444.2,467.5),(518.2,531.8)]),'col':(-37,[(63.9,73.3),(305.5,313),(472.5,476.5),(494.3,497.6)]),'gece':(-33,[(-4.5,-.4),(531.8,546)])}
E=np.zeros((N,2),np.float32)
for ad,(l,ar) in O.items():
    x=ac(f'muzik/{ad}.mp3',l);E+=np.tile(x,(N//len(x)+1,1))[:N]*sum(rampa(a-.5,b+.5,1.) for a,b in ar)
# Flow kliplerinin kendi sesi: çekim zamanı kurgu.py'nin K listesinden, görüntüyle aynı an
q=open('../film/kurgu.py').read();G={};exec('import os\n'+q[q.index('A=lambda'):q.index('YAZI=')],G)
SERT={'klip9':-22,'klip10':-23,'klip13':-27,'klip18':-31} # LUFS; öbür klipler -32, en çok 12 dB yükseltilir
ARSIV={q:('sualti_3.mp3',-36) for q in('genc','boy','ince','yassi','kurek','kacis','bosluk')}|{'kazi':('kazi_0.mp3',-33),'daglar':('gumbur_2.mp3',-33)}
for c,d in zip(G['K'],G['K'][1:]+[(549.4,)]):
    q=c[1].split('_')[0]
    if q in ARSIV: # 3D sahnelere Openverse cc0 kaydı
        x=ac('arsiv/'+ARSIV[q][0],ARSIV[q][1]);E+=np.roll(np.tile(x,(N//len(x)+1,1))[:N],int((c[0]+ON)*SR),0)*rampa(c[0]-.2,d[0]+.2,.4)
    if q[:4]!='klip' or q in('klip3','klip8'):continue # klip3'ün sesinde müzik, klip8'de konuşmaya benzer ses var (arsiv/rapor.txt)
    x=ac(f'../flow/{c[1]}.mp4');L=ac.L;h=SERT.get(c[1],-32);a=int(c[2]*SR);x=x[a:a+int((d[0]-c[0])*SR)]*10**(min(12,h-L)/20)
    r=np.clip(np.minimum(np.arange(len(x)),len(x)-np.arange(len(x)))/(.12*SR),0,1).astype(np.float32)[:,None];E+=koy(x*r,c[0])
E+=koy(ac('arsiv/kemik_2.mp3',-27),23.4)+koy(ac('muzik/su1.mp3',-29),490.6) # 3D saldırının su vuruşu
E*=1+.98*rampa(-4.2,.1,.5) # konuşma başlamadan önceki açılış suyu +6 dB: duyulur ama anlatımdan kısık
# konuşurken müzik 5 dB, ortam 2 dB kısılır
k=SR//20;r=np.sqrt((V[:N//k*k,0].reshape(-1,k)**2).mean(1));g=np.zeros_like(r);u=0.
for i,q in enumerate(r):u+=(float(q>.012)-u)*(.35 if q>.012 else .05);g[i]=u
g=np.interp(np.arange(N),np.arange(len(g))*k+k/2,g).astype(np.float32)[:,None]
Y=V+M*10**(-5*g/20)+E*10**(-2*g/20);print('tepe',float(abs(Y).max()))
f=lambda z:sp.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','volume=1dB,alimiter=limit=0.82:level=disabled','-b:a','256k',z],input=Y.astype(np.float32).tobytes(),check=True)
C=f'library_of_why_01_mix{"_"+D if D else ""}.mp3';f(C);ac(C)
for a,b in((40,55),(110,120),(260,280),(395,420),(500,510)):
    s=slice(int((a+ON)*SR),int((b+ON)*SR));d=lambda z:round(float(20*np.log10(np.sqrt((z[s]**2).mean())+1e-9)),1);print(f'{a}-{b} sn: konuşma {d(V)}, müzik {d(M*10**(-5*g/20))}, ortam {d(E)} dB')
