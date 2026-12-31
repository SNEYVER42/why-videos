# Short dublajı: uzun videonun hazır İspanyolca/Portekizce sesinden cümleleri kesip Short'un cümle zamanlarına koyar (yeni ses üretilmez). yap.py <no> --dil=es kullanır.
import re,json,unicodedata,difflib,subprocess as sp,sys,numpy as np
AZ=1.2;ARA=.08 # en çok hızlanma, cümleler arası en az boşluk
nn=lambda w:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',w.lower()).encode('ascii','ignore').decode())
def altyazi(NO):
    g={'NO':NO,'re':re,'__name__':'x'};exec(open(f'a{NO}.py').read(),g);return g
def yerler(NO,d,KOK,ON):
    g=altyazi(NO);Z=g['Z'];m=dict(zip(Z,g['TAM'][d][1],strict=True))
    W=json.load(open(KOK+('ses/' if int(NO)>8 else 'ses/dil/')+f'{d}_zaman.json'));sn=lambda t:sum(float(x)*k for x,k in zip(t.replace(',','.').split(':'),(3600,60,1)))
    R=[sn(b)-ON for b in re.findall(r'^\d+\n(\S+) --> ',open(('../bolum2/' if int(NO)>8 else '../')+'altyazi/en.srt').read(),re.M)];C={}
    for i,t in m.items():
        T=[nn(x) for x in t.split()];K=[k for k,w in enumerate(W) if R[i-1]-7<w[1]<R[i-1]+16];a=K[0];D=[nn(W[k][0]) for k in K]
        B=[b for b in difflib.SequenceMatcher(None,T,D,autojunk=False).get_matching_blocks() if b.size]
        # rastgele tek kelime eşleşmesini at: en uzun bloğun çevresindeki beklenen aralık
        u=max(B,key=lambda b:b.size);B=[b for b in B if abs((b.b-b.a)-(u.b-u.a))<=6]
        s=a+B[0].b-B[0].a;e=a+B[-1].b+B[-1].size-1+(len(T)-B[-1].a-B[-1].size);C[i]=(s,e,sum(b.size for b in B)/len(T),t)
    return Z,W,C
def ses(NO,d,KOK,ON,SURE,ac,SR,N):
    Z,W,C=yerler(NO,d,KOK,ON);v=ac(KOK+('ses/' if int(NO)>8 else 'ses/dil/')+f'{d}_voice.mp3',-16);V=np.zeros((N,2),np.float32)
    h=SR//100;en=np.sqrt((v[:len(v)//h*h,0].reshape(-1,h)**2).mean(1));en=np.convolve(en,np.ones(3)/3,'same')
    def kes(a,b):
        a,b=min(a,b),max(a,b)
        i,j=max(0,int((a-.06)*100)),int((b+.06)*100)+1;return (i+int(en[i:j].argmin()))/100
    I=list(C);X=[]
    for i in I:
        s,e,_,_=C[i];b0=kes(W[s-1][2],W[s][1]) if s else 0.;b1=kes(W[e][2],W[e+1][1]) if e+1<len(W) else W[e][2]+.3
        x=v[int(b0*SR):int(b1*SR)];q=np.where(abs(x[:,0])>.008)[0];X.append(x[max(0,q[0]-int(.03*SR)):q[-1]+int(.09*SR)])
    bas=[Z[i][0] for i in I];
    def yerlestir(m): # m: hız tavanı
        son=0.;P=[]
        for k,x in enumerate(X):
            L=len(x)/SR;y=max(bas[k]+.05,son+ARA);sinir=(bas[k+1] if k+1<len(X) else SURE-.12)
            hz=min(m,max(1.,L/max(.3,sinir-y)));P.append((y,hz));son=y+L/hz
        return P,son
    for m in np.arange(1.1,1.41,.02):
        P,son=yerlestir(m)
        if son<=SURE-.1 and max(p[0]-b for p,b in zip(P,bas))<1.5:break
    print(NO,d,f'hız tavanı {m:.2f} bitiş {son:.2f}/{SURE:.2f} en çok kayma {max(p[0]-b for p,b in zip(P,bas)):.2f}')
    for i,x,(y,hz) in zip(I,X,P):
        s,e,o,t=C[i];print(f'  {i:3} {y:5.2f} hız {hz:.2f} uyum {o:.2f} | {t[:60]} || {" ".join(w[0] for w in W[s:e+1])[:200]}' if o<.8 else f'  {i:3} {y:5.2f} hız {hz:.2f}  … {" ".join(w[0] for w in W[s:e+1])[-28:]}')
        if hz>1.005:x=np.frombuffer(sp.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'atempo={hz:.4f}','-f','f32le','-'],input=x.tobytes(),capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
        x=x.copy();f=int(.01*SR);x[:f]*=np.linspace(0,1,f)[:,None];x[-f:]*=np.linspace(1,0,f)[:,None];a=int(y*SR);n=min(len(x),N-a);V[a:a+n]+=x[:n]
    return V,[(i,y,y+len(x)/SR/hz) for i,x,(y,hz) in zip(I,X,P)]
