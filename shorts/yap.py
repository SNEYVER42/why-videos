# Uzun videodan dikey Short (1–8 1. bölüm, 9 ve sonrası 2. bölüm): python3 yap.py <no> [film.mp4]; kesim listesi s<no>.py
import json,re,subprocess as sp,sys,os,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NO=sys.argv[1];B2=int(NO)>8;ON,KOK,SESM,ORT,KLIP=(.5,'../bolum2/','library_of_why_02_voice','ova','../bolum2/flow') if B2 else (3.6,'../','library_of_why_01_voice','bataklik','../flow');F=sys.argv[2] if len(sys.argv)>2 and sys.argv[2][0]!='-' else f'/home/claude/gonder/tam{2 if B2 else ""}.mp4';SR=48000;MUZ=('m2',40)
exec(open(f's{NO}.py').read());BAS=[0]
for a,b in P:BAS.append(BAS[-1]+b-a)
assert abs(SURE-BAS[-1])<.03,BAS;SURE=round(BAS[-1]*24)/24
W=[]
for w,a,b in json.load(open(KOK+'ses/zaman.json')):
    if w[0]=='-':W[-1]=(W[-1][0]+w,W[-1][1],b+ON)  # tireli kelime altyazıda tek
    else:W.append((w,a+ON,b+ON))
sn=lambda t:sum(float(x)*k for x,k in zip(t.replace(',','.').split(':'),(3600,60,1)))
A=[(sn(a),sn(b),t.replace('\n',' ').strip()) for a,b,t in re.findall(r'^\d+\n(\S+) --> (\S+)\n(.*?)(?:\n\n|\Z)',open(('../bolum2/' if B2 else '../')+'altyazi/en.srt').read(),re.S|re.M)]
A=[(a,b,re.sub('a hundred and forty(-seven)?',lambda m:'147' if m[1] else '140',t)) for a,b,t in A]  # zaman.json'da rakam
ts=lambda x:f'0:{int(x//60):02}:{x%60:05.2f}';S=[]
for i,(b,e) in enumerate(P):
    for a,z,t in A:
        if a>=e-.1 or z<=b+.1:continue
        k=t.split();w=[x for x in W if a-.12<=x[1]<z-.05]
        for j in range(len(w)-1,0,-1):  # would have -> would’ve
            if len(w)>len(k) and w[j][0]=='have' and w[j-1][0].lower() in('would','should','could'):w[j-1:j+1]=[('x',w[j-1][1],w[j][2])]
        assert len(w)==len(k),(t,w)
        kw=[(q,x[1]) for q,x in zip(k,w) if x[2]>b+.02 and x[1]<e-.12]
        if not kw:continue
        if a<=b+.3:kw[0]=(kw[0][0].capitalize(),kw[0][1])  # parça yeni cümleyle başlar, cümleyle biter
        if z>=e-.3:kw[-1]=(re.sub(r'[,.]*$','',kw[-1][0])+('' if kw[-1][0][-1]=='?' else '.'),kw[-1][1])
        g=[[]]
        for q in kw:
            if g[-1] and (len(g[-1])==3 or g[-1][-1][0][-1] in ',.' or sum(len(y[0]) for y in g[-1])>14):g.append([])
            g[-1].append(q)
        for n,q in enumerate(g):
            s=q[0][1] if n else max(a,b);f=g[n+1][0][1] if n+1<len(g) else min(z,e,w[-1][2]+.12)
            S.append((s-b+BAS[i],f-b+BAS[i],' '.join(r'{\c&H1FD2FF&}'+y+r'{\c&HFFFFFF&}' if re.sub(r'[^\w-]','',y).lower() in SARI else y for y,_ in q)))
assert all(S[i][0]<S[i][1]<=S[i+1][0]+.02 for i in range(len(S)-1)),S
open(f'/tmp/k/{NO}.ass','w').write('[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: A,Montserrat ExtraBold,96,&H00FFFFFF,&H00000000,&H80000000,0,1,7,2,8,80,80,400\n[Events]\nFormat: Layer,Start,End,Style,Text\n'+''.join(f'Dialogue: 0,{ts(a)},{ts(b)},A,{t}\n' for a,b,t in S))
if '--kuru' in sys.argv:print([(round(a,2),round(b,2),t) for a,b,t in S]);sys.exit()
# ses: konuşma parçaları + başa kusursuz dönen tek müzik ve ortam + kliplerin kendi sesi
N=int(SURE*SR)
def ac(p,l,ss=0,d=None):
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-ss',str(ss),'-i',p]+(['-t',str(d)] if d else [])+['-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
    if l is None:return x
    L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',sp.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128','-f','null','-'],input=x.tobytes(),capture_output=True).stderr.decode())[-1]);return x*10**((l-L)/20)
def dongu(x,g=1.2): # son g sn'yi başa geçişle bindir
    x=np.tile(x,(int((N+g*SR)//len(x))+1,1));k=int(g*SR);r=np.linspace(0,1,k)[:,None];y=x[:N].copy();y[:k]=y[:k]*np.sqrt(r)+x[N:N+k]*np.sqrt(1-r);return y
v=ac(f'{KOK}ses/{SESM}.mp3',-16);v=np.concatenate([np.zeros((int(ON*SR),2),np.float32),v]); # film saniyesi; (0,x) parçası = x sn sessizlik
V=np.zeros((N,2),np.float32)
for (a,b),o in zip(P,BAS):
    x=v[int(a*SR):int(b*SR)].copy();f=int(.012*SR);r=np.linspace(0,1,f)[:,None];x[:f]*=r;x[-f:]*=r[::-1];i=int(o*SR);n=min(len(x),N-i);V[i:i+n]+=x[:n]
DIL=next((x[6:] for x in sys.argv if x.startswith('--dil=')),'')
if DIL:
    import dublaj;V,DZ=dublaj.ses(NO,DIL,KOK,ON,SURE,ac,SR,N);json.dump(DZ,open(f'ses/{NO}_{DIL}.json','w'))
M=dongu(ac(f'{KOK}ses/muzik/{MUZ[0]}.mp3',-29,MUZ[1],45));E=dongu(ac(f'{KOK}ses/muzik/{ORT}.mp3',-35))
K={}
if not B2:q=open('../film/kurgu.py').read();exec('import os\n'+q[q.index('A=lambda'):q.index('YAZI=')],K)
o=0
def kaynak(a): # 'klip28:2.65' -> klip dosyası, sayı -> film
    if isinstance(a,str):k,t=a.split(':');return f'{KLIP}/{k}.mp4',float(t)
    return F,a
for c in C:
    if c[1] in SES:
        if isinstance(c[1],str):p,t=kaynak(c[1])
        else:k=[z for z in K['K'] if z[0]+3.6<=c[1]+.01][-1];p,t=f'../flow/{k[1]}.mp4',k[2]+c[1]-3.6-k[0]
        x=ac(p,SES[c[1]],t,c[0]-o);f=min(len(x)//3,int(.12*SR));r=np.linspace(0,1,f)[:,None];x=x.copy();x[:f]*=r;f=min(len(x)//3,int(.5*SR));x[-f:]*=np.linspace(1,0,f)[:,None];i=int(o*SR);n=min(len(x),N-i);E[i:i+n]+=x[:n]
    o=c[0]
b=SR//20;r=np.sqrt((V[:N//b*b,0].reshape(-1,b)**2).mean(1));g=np.zeros_like(r);u=0.
for i,y in enumerate(r):u+=(float(y>.012)-u)*(.35 if y>.012 else .05);g[i]=u
g=np.interp(np.arange(N),np.arange(len(g))*b+b/2,g).astype(np.float32)[:,None]
Y=(V+M*10**(-4*g/20)+E*10**(-2*g/20)).astype(np.float32)
sp.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','volume=1.5dB,alimiter=limit=0.82:level=disabled',*(['-c:a','aac','-b:a','192k',f'ses/{NO}_{DIL}.m4a'] if DIL else [f'/tmp/k/{NO}.wav'])],input=Y.tobytes(),check=True)
if DIL:sys.exit()
f=[];o=0
for n,(e,a,x0,x1,z0,z1,yc,h,*ek) in enumerate(C):
    k=round(e*24)-round(o*24);o=e
    f.append(f"[{n}:v]setpts=(PTS-STARTPTS)/{h},{'minterpolate=fps=24,setpts=PTS-STARTPTS,' if h<.6 else ''}fps=24,tpad=stop=24:stop_mode=clone,trim=end_frame={k},setpts=N/24/TB,scale=w='2*trunc(iw/ih*1920*({z0}+({z1-z0:.4f})*n/{k})/2)':h=-2:eval=frame:flags=bicubic,crop=1080:1920:x='max(0\\,min(iw-1080\\,({x0}+({x1-x0:.4f})*n/{k})*iw-540))':y='max(0\\,min(ih-1920\\,{yc}*ih-960))',{''.join(ek)}setsar=1[v{n}]")
f.append(''.join(f'[v{n}]' for n in range(len(C)))+f'concat=n={len(C)}:v=1:a=0,unsharp=5:5:0.4,ass=/tmp/k/'+NO+'.ass[v]')
I=[];o=0
for c in C:I+=['-ss',str(kaynak(c[1])[1]),'-t',str((c[0]-o)*c[7]+.1),'-i',kaynak(c[1])[0]];o=c[0]
sp.run(['ffmpeg','-v','error','-y',*I,'-i',f'/tmp/k/{NO}.wav','-filter_complex',';'.join(f),'-map','[v]','-map',f'{len(C)}:a','-r','24','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(SURE),f'short_{int(NO):02}.mp4'],check=True)
print(SURE,'sn',len(S),'yazı')
for s in S:print(round(s[0],2),re.sub(r'\{.*?\}','',s[2]),end=' | ')
