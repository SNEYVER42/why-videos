# 1. videodan dikey Short: python3 yap.py film.mp4  (yeni ses yok; son cümle başa bağlanır)
import json,re,subprocess as sp,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F=sys.argv[1] if len(sys.argv)>1 else '/home/claude/gonder/tam.mp4'
FPS=24;P=[(3.6,16.75),(229.32,24.25)]  # film sn, süre
# çekimler: parça, başlangıç, bitiş, kadraj merkezi x (baş, son)
C=[(0,0,3.625,.49,.49),(0,3.625,7.2083,.52,.52),(0,7.2083,14.625,.44,.44),(0,14.625,16.75,.67,.67),
   (1,0,4.0833,.44,.44),(1,4.0833,7.5833,.62,.45),(1,7.5833,15.6667,.5,.5),(1,15.6667,18.4583,.44,.44),(1,18.4583,20.375,.5,.5),(1,20.375,24.25,.60,.60)]
KAY=[0,P[0][1]];SURE=sum(p[1] for p in P)
W=[(w[0],w[1]+3.6,w[2]+3.6) for w in json.load(open('../ses/zaman.json'))]
sn=lambda t:sum(float(x)*k for x,k in zip(t.replace(',','.').split(':'),(3600,60,1)))
A=[(sn(a),sn(b),t.replace('\n',' ').strip()) for a,b,t in re.findall(r'^\d+\n(\S+) --> (\S+)\n(.*?)(?:\n\n|\Z)',open('../altyazi/en.srt').read(),re.S|re.M)]
SARI={'forty-six','fifteen','thirteen','million','hundred','eyes','bumps','bite'}
ts=lambda x:f'0:{int(x//60):02}:{x%60:05.2f}'
S=[]
for i,(b,d) in enumerate(P):
    for a,z,t in A:
        if a<b-.1 or z>b+d+.6: continue
        k=t.split();w=[x for x in W if a-.12<=x[1]<z-.05];tam=len(w)==len(k)
        ba=[x[1] for x in w] if tam else [a+(z-a)*sum(map(len,k[:j]))/sum(map(len,k)) for j in range(len(k))]
        g=[];cur=[]
        for j,x in enumerate(k):
            cur.append(j)
            if len(cur)==3 or x[-1] in ',.' or sum(len(k[q]) for q in cur)>14: g.append(cur);cur=[]
        if cur: g[-1].extend(cur) if g and len(cur)==1 and k[g[-1][-1]][-1] not in ',.' else g.append(cur)
        for n,q in enumerate(g):
            s=max(ba[q[0]],a) if n else a;e=ba[g[n+1][0]] if n+1<len(g) else z
            m=' '.join((r'{\c&H1FD2FF&}'+k[j]+r'{\c&HFFFFFF&}') if re.sub(r'[^\w-]','',k[j]).lower() in SARI else k[j] for j in q)
            S.append((s-b+KAY[i],min(e-b+KAY[i],KAY[i]+d),m,tam))
assert all(S[i][0]<S[i][1]<=S[i+1][0]+.02 for i in range(len(S)-1)),S
open('/tmp/k/s.ass','w').write('[Script Info]\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: A,Montserrat ExtraBold,96,&H00FFFFFF,&H00000000,&H80000000,0,1,7,2,8,80,80,400\n[Events]\nFormat: Layer,Start,End,Style,Text\n'+''.join(f'Dialogue: 0,{ts(a)},{ts(b)},A,{t}\n' for a,b,t,_ in S))
f=[]
for n,(p,a,z,x0,x1) in enumerate(C):
    d=z-a;x=f"(({x0})+({x1}-{x0})*min(t/{d:.4f}\\,1))*iw-405"
    f.append(f"[{p}:v]trim={a}:{z},setpts=PTS-STARTPTS,crop=810:1440:x='{x}':y=0,scale=1080:1920:flags=lanczos,setsar=1[v{n}]")
f.append(''.join(f'[v{n}]' for n in range(len(C)))+f'concat=n={len(C)}:v=1:a=0,unsharp=5:5:0.5,ass=/tmp/k/s.ass[v]')
f.append(f"[2:a]atrim={P[0][0]}:{P[0][0]+P[0][1]+.06},asetpts=PTS-STARTPTS[a0];[2:a]atrim={P[1][0]-.06}:{P[1][0]+P[1][1]},asetpts=PTS-STARTPTS[a1];[a0][a1]acrossfade=d=0.12:c1=tri:c2=tri,afade=t=out:st={SURE-.04}:d=0.04[a]")
sp.run(['ffmpeg','-v','error','-y',*sum((['-ss',str(b),'-t',str(d+.1),'-i',F] for b,d in P),[]),'-i','../ses/library_of_why_01_mix.mp3','-filter_complex',';'.join(f),'-map','[v]','-map','[a]','-r','24','-c:v','libx264','-crf','22','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(SURE),'short_01.mp4'],check=True)
print(SURE,'sn',len(S),'yazı, kelime zamanı tutmayan:',sum(not s[3] for s in S))
for s in S:print(round(s[0],2),round(s[1],2),re.sub(r'\{.*?\}','',s[2]))
