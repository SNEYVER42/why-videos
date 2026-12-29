# 1. videodan dikey Short, v3 (ikinci Gemini notlarından sonra): python3 yap.py film.mp4
import json,re,subprocess as sp,sys,os,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F=sys.argv[1] if len(sys.argv)>1 else '/home/claude/gonder/tam.mp4';SR=48000
P=[(3.6,6.90),(10.94,16.95),(231.02,253.25)]  # konuşma parçaları, film sn
BAS=[0]
for a,b in P:BAS.append(BAS[-1]+b-a)
SURE=round(BAS[-1]*24)/24
# çıktı bitişi, film başı, x baş, x son, yakınlık baş, son, y merkezi, hız
C=[(1.36,23.17,.80,.64,1,1,.5,.9),(3.30,4.9,.49,.49,1,1.08,.45,1),(6.30,10.9,.42,.39,1,1,.5,1),(9.31,480.1,.5,.5,1,1,.5,.45),
   (11.84,229.34,.44,.44,1,1,.5,1),(15.41,15.0,.41,.42,1,1,.5,.88),(18.45,240.2,.83,.83,1,1.1,.5,1),
   (21.35,233.42,.62,.53,1,1.06,.42,.78),(23.47,245.02,.44,.44,1,1,.5,1),(25.01,13.35,.40,.40,1,1.04,.5,1),
   (26.31,246.62,.44,.44,1.05,1.1,.5,.75),(28.07,247.8,.5,.5,1,1.18,.6,1),(SURE,249.71,.60,.60,1,1,.5,1)]
W=[(w[0],w[1]+3.6,w[2]+3.6) for w in json.load(open('../ses/zaman.json'))]
sn=lambda t:sum(float(x)*k for x,k in zip(t.replace(',','.').split(':'),(3600,60,1)))
A=[(sn(a),sn(b),t.replace('\n',' ').strip()) for a,b,t in re.findall(r'^\d+\n(\S+) --> (\S+)\n(.*?)(?:\n\n|\Z)',open('../altyazi/en.srt').read(),re.S|re.M)]
SARI={'forty-six','thirteen','million','hundred','eyes','bumps'}
ts=lambda x:f'0:{int(x//60):02}:{x%60:05.2f}';S=[]
for i,(b,e) in enumerate(P):
    for a,z,t in A:
        if a>=e-.1 or z<=b+.1:continue
        k=t.split();w=[x for x in W if a-.12<=x[1]<z-.05];assert len(w)==len(k),(t,w)
        kw=[(q,x[1]) for q,x in zip(k,w) if x[1]>=b-.05]
        if i and a<=b+.3:kw[0]=(kw[0][0].capitalize(),kw[0][1])  # parça yeni cümleyle başlar, cümleyle biter
        if z>=e-.3:kw[-1]=(kw[-1][0].rstrip(',.')+'.',kw[-1][1])
        g=[[]]
        for q in kw:
            if g[-1] and (len(g[-1])==3 or g[-1][-1][0][-1] in ',.' or sum(len(y[0]) for y in g[-1])>14):g.append([])
            g[-1].append(q)
        for n,q in enumerate(g):
            s=q[0][1] if n else max(a,b);f=g[n+1][0][1] if n+1<len(g) else min(z,e,w[-1][2]+.12)
            S.append((s-b+BAS[i],f-b+BAS[i],' '.join(r'{\c&H1FD2FF&}'+y+r'{\c&HFFFFFF&}' if re.sub(r'[^\w-]','',y).lower() in SARI else y for y,_ in q)))
assert all(S[i][0]<S[i][1]<=S[i+1][0]+.02 for i in range(len(S)-1)),S
open('/tmp/k/s.ass','w').write('[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: A,Montserrat ExtraBold,96,&H00FFFFFF,&H00000000,&H80000000,0,1,7,2,8,80,80,400\n[Events]\nFormat: Layer,Start,End,Style,Text\n'+''.join(f'Dialogue: 0,{ts(a)},{ts(b)},A,{t}\n' for a,b,t in S))
# ses: konuşma parçaları + başa kusursuz dönen tek müzik ve ortam + kliplerin kendi sesi
N=int(SURE*SR)
def ac(p,l,ss=0,d=None):
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-ss',str(ss),'-i',p]+(['-t',str(d)] if d else [])+['-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
    if l is None:return x
    L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',sp.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128','-f','null','-'],input=x.tobytes(),capture_output=True).stderr.decode())[-1]);return x*10**((l-L)/20)
def dongu(x,g=1.2): # son g sn'yi başa geçişle bindir
    x=np.tile(x,(int((N+g*SR)//len(x))+1,1));k=int(g*SR);r=np.linspace(0,1,k)[:,None];y=x[:N].copy();y[:k]=y[:k]*np.sqrt(r)+x[N:N+k]*np.sqrt(1-r);return y
v=ac('../ses/library_of_why_01_voice.mp3',-16);V=np.zeros((N,2),np.float32)
for (a,b),o in zip(P,BAS):
    x=v[int((a-3.6)*SR):int((b-3.6)*SR)].copy();f=int(.012*SR);r=np.linspace(0,1,f)[:,None];x[:f]*=r;x[-f:]*=r[::-1];i=int(o*SR);n=min(len(x),N-i);V[i:i+n]+=x[:n]
M=dongu(ac('../ses/muzik/m2.mp3',-29,40,45));E=dongu(ac('../ses/muzik/bataklik.mp3',-35))
K={};q=open('../film/kurgu.py').read();exec('import os\n'+q[q.index('A=lambda'):q.index('YAZI=')],K);o=0
for c in C: # saldırı kliplerinin sesi
    if c[1] in(23.17,249.71):
        k=[z for z in K['K'] if z[0]+3.6<=c[1]+.01][-1];x=ac(f'../flow/{k[1]}.mp4',-21,k[2]+c[1]-3.6-k[0],c[0]-o);f=min(len(x)//3,int(.12*SR));r=np.linspace(0,1,f)[:,None];x=x.copy();x[:f]*=r;f=min(len(x)//3,int(.5*SR));x[-f:]*=np.linspace(1,0,f)[:,None];i=int(o*SR);n=min(len(x),N-i);E[i:i+n]+=x[:n];print(k[1],round(len(x)/SR,2))
    o=c[0]
b=SR//20;r=np.sqrt((V[:N//b*b,0].reshape(-1,b)**2).mean(1));g=np.zeros_like(r);u=0.
for i,y in enumerate(r):u+=(float(y>.012)-u)*(.35 if y>.012 else .05);g[i]=u
g=np.interp(np.arange(N),np.arange(len(g))*b+b/2,g).astype(np.float32)[:,None]
Y=(V+M*10**(-4*g/20)+E*10**(-2*g/20)).astype(np.float32)
sp.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','volume=1.5dB,alimiter=limit=0.82:level=disabled','/tmp/k/s.wav'],input=Y.tobytes(),check=True)
f=[];o=0
for n,(e,a,x0,x1,z0,z1,yc,h) in enumerate(C):
    k=round(e*24)-round(o*24);o=e
    f.append(f"[{n}:v]setpts=(PTS-STARTPTS)/{h},{'minterpolate=' if h<.6 else ''}fps=24,tpad=stop=24:stop_mode=clone,trim=end_frame={k},setpts=PTS-STARTPTS,scale=w='2*trunc(iw*1.3334*({z0}+({z1-z0:.4f})*n/{k})/2)':h=-2:eval=frame:flags=bicubic,crop=1080:1920:x='max(0\\,min(iw-1080\\,({x0}+({x1-x0:.4f})*n/{k})*iw-540))':y='max(0\\,min(ih-1920\\,{yc}*ih-960))',{'eq=saturation=.5:brightness=-.09:contrast=.85,gblur=5,' if a==233.42 else ''}setsar=1[v{n}]")
f.append(''.join(f'[v{n}]' for n in range(len(C)))+f'concat=n={len(C)}:v=1:a=0,unsharp=5:5:0.4,ass=/tmp/k/s.ass[v]')
I=[];o=0
for c in C:I+=['-ss',str(c[1]),'-t',str((c[0]-o)*c[7]+.1),'-i',F];o=c[0]
sp.run(['ffmpeg','-v','error','-y',*I,'-i','/tmp/k/s.wav','-filter_complex',';'.join(f),'-map','[v]','-map',f'{len(C)}:a','-r','24','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(SURE),'short_01.mp4'],check=True)
print(SURE,'sn',len(S),'yazı')
for s in S:print(round(s[0],2),re.sub(r'\{.*?\}','',s[2]),end=' | ')
