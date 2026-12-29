# Dublaj: 3 parça sesi paragraflara böler, her paragrafı İngilizcesinin başladığı saniyeye koyar; sığmayan en çok %15 hızlanır.
# Çıktı: dil/<d>_voice.mp3, dil/<d>_zaman.json (kelime, bas, son; altyazı için), dil/<d>_rapor.txt
import re,json,difflib,os,sys,subprocess as sp,unicodedata,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..');SR=48000;EN=1.15;ARA=.25
par=lambda s:re.split(r'\n\s*\n',re.sub(r'\[\w+\]\s*','',s.strip()))
n=lambda w:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',w.lower()).encode('ascii','ignore').decode())
def zaman(P,Z): # paragraf kelimelerini duyulan kelimelerle eşler
    W=[(i,w) for i,p in enumerate(P) for w in p.split()];S=[None]*len(W)
    for op,a,b,c,d in difflib.SequenceMatcher(None,[n(w) for _,w in W],[n(z[0]) for z in Z],autojunk=False).get_opcodes():
        if a==b or c==d:continue
        t0,t1=Z[c][1],Z[d-1][2]
        for k in range(a,b):S[k]=(Z[c+k-a][1],Z[c+k-a][2]) if op=='equal' else (t0+(t1-t0)*(k-a)/(b-a),t0+(t1-t0)*(k-a+1)/(b-a))
    for k in range(len(S)):S[k]=S[k] or ((S[k-1][1],)*2 if k else (0.,0.))
    return [(i,w,*s) for (i,w),s in zip(W,S)]
def ff(*a,g=None):return sp.run(['ffmpeg','-v','error',*a],input=g,capture_output=True,check=True).stdout
pcm=lambda p,sr=SR:np.frombuffer(ff('-i',p,'-f','f32le','-ac','1','-ar',str(sr),'-'),np.float32)
def main(d):
    from faster_whisper import WhisperModel
    E=par('\n\n'.join(open(f'{i}.txt').read() for i in(1,2,3)));ez=zaman(E,json.load(open('zaman.json')))
    e0=[min(z[2] for z in ez if z[0]==i) for i in range(len(E))]+[max(z[3] for z in ez)+1.]
    m=WhisperModel('medium',compute_type='int8');Y=np.zeros(int((e0[-1]+4)*SR),np.float32);son=0.;KZ=[];R=[];pi=0;duy=[];met=[]
    for f in(1,2,3):
        X=pcm(f'dil/{d}{f}.mp3');Z=[(w.word.strip(),w.start,w.end) for s in m.transcribe(pcm(f'dil/{d}{f}.mp3',16000),language=d,word_timestamps=True)[0] for w in s.words]
        P=par(open(f'dil/{d}{f}.txt').read());z=zaman(P,Z);duy+=[n(q[0]) for q in Z];met+=[n(q[1]) for q in z]
        h=SR//100;en=np.sqrt((X[:len(X)//h*h].reshape(-1,h)**2).mean(1))
        def kes(a,b): # iki paragraf arasındaki en sessiz an
            i,j=int(max(0,a-.05)*100),int((b+.05)*100)+1;g=np.convolve(en[i:j],np.ones(5)/5,'same');return (i+int(g.argmin()))/100
        bas=[[q for q in z if q[0]==i][0][2] for i in range(len(P))];bit=[[q for q in z if q[0]==i][-1][3] for i in range(len(P))]
        c=[0.]+[kes(bit[i],bas[i+1]) for i in range(len(P)-1)]+[len(X)/SR]
        for i in range(len(P)):
            x=X[int(c[i]*SR):int(c[i+1]*SR)];q=np.where(abs(x)>.006)[0];a0=max(0,q[0]-int(.04*SR));x=x[a0:q[-1]+int(.12*SR)]
            L=len(x)/SR;yer=max(e0[pi],son+ARA);hiz=min(EN,max(1.,L/max(.5,e0[pi+1]-ARA-yer)))
            if hiz>1.005:x=np.frombuffer(ff('-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',f'atempo={hiz:.4f}','-f','f32le','-',g=x.tobytes()),np.float32)
            s=int(yer*SR);k=int(.01*SR);x=x.copy();x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);Y=np.pad(Y,(0,max(0,s+len(x)-len(Y))));Y[s:s+len(x)]+=x
            son=yer+len(x)/SR;off=c[i]+a0/SR
            KZ+=[(q[1],round(yer+max(0,q[2]-off)/hiz,2),round(yer+max(0,q[3]-off)/hiz,2)) for q in z if q[0]==i]
            R.append(f'{pi+1:2} yer {yer:6.1f} kayma {yer-e0[pi]:+.2f} hız {hiz:.2f} süre {L:5.1f} | {P[i][:45]}');pi+=1
    assert pi==len(E);json.dump(KZ,open(f'dil/{d}_zaman.json','w'),ensure_ascii=False)
    ff('-y','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-b:a','192k',f'dil/{d}_voice.mp3',g=Y.astype(np.float32).tobytes())
    S=difflib.SequenceMatcher(None,met,duy,autojunk=False);R=[f'{d}: metinle benzerlik {S.ratio():.3f}, bitiş {son:.1f} (İngilizce {e0[-1]-1:.1f})']+R+['--- farklı duyulanlar']+[f'"{" ".join(met[a:b])}" -> "{" ".join(duy[c:e])}"' for o,a,b,c,e in S.get_opcodes() if o!='equal']
    open(f'dil/{d}_rapor.txt','w').write('\n'.join(R));print('\n'.join(R))
if __name__=='__main__':main(sys.argv[1])
