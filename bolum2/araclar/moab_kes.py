# 3. Gemini raporu: Moab ayak izleri (h02 g14 b33 b34 g15 b35, 31,4 sn) üç dilden çıkar. BİR KEZ çalışır: zaman.json, ses zamanları, konuşmalar ve altyazılar kayar.
# dil/*.txt ve ses/3.txt bilerek eski hâlde: altyazıları dil/diller.py ile yeniden üretirsen bu kesimi de yeniden uygula.
import json,re,os,subprocess as sp
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
CIK=['h02','g14','b33','b34','g15','b35'];Z=json.load(open('zaman.json'));assert all(a in Z for a in CIK),'zaten kesilmiş'
A,B=Z['h02'][0],Z['g16'][0];D=B-A;assert abs(D-sum(Z[a][1] for a in CIK))<.02
json.dump({('g29' if a=='b40' else a):[round(b-(D if b>=B else 0),3),d] for a,(b,d) in Z.items() if a not in CIK},open('zaman.json','w'))
for d in('','es_','pt_'):
    p=f'ses/{d}zaman.json';W=json.load(open(p));assert not [w for w in W if w[1]<A<w[2] or w[1]<B<w[2]],d
    json.dump([[w[0],round(w[1]-(D if w[1]>=B else 0),3),round(w[2]-(D if w[1]>=B else 0),3)] for w in W if not A<=w[1]<B],open(p,'w'),ensure_ascii=False)
for v in('library_of_why_02','es','pt'):
    p=f'ses/{v}_voice.mp3';br=sp.run(['ffprobe','-v','error','-show_entries','stream=bit_rate','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip().split('\n')[0]
    sp.run(['ffmpeg','-y','-v','error','-i',p,'-filter_complex',f'[0]asplit[a][b];[a]atrim=0:{A},afade=out:st={A-.02}:d=0.02[x];[b]atrim={B},asetpts=PTS-STARTPTS,afade=in:d=0.02[y];[x][y]concat=n=2:v=0:a=1','-b:a',br,'/tmp/k.mp3'],check=True);os.replace('/tmp/k.mp3',p)
a,b=A+.5-.1,B+.5-.1 # altyazı saati
sn=lambda x:sum(float(q)*k for q,k in zip(x.replace(',','.').split(':'),(3600,60,1)))
def yz(t):m=round(t*1000);return f'{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}'
for f in sorted(os.listdir('altyazi')):
    p='altyazi/'+f;s=open(p,encoding='utf-8').read()
    if f.endswith('.srt'):
        O=[]
        for k in s.strip().split('\n\n'):
            l=k.split('\n');u,v=map(sn,l[1].split(' --> '))
            if a<=u<b:continue
            c=D if u>=b else 0;v=min(v,a+.1) if u<a else v;O.append(f'{len(O)+1}\n{yz(u-c)} --> {yz(v-c)}\n'+'\n'.join(l[2:]))
        open(p,'w',encoding='utf-8').write('\n\n'.join(O)+'\n');n=len(O)
    elif f.endswith('.ytt'):
        def g(m):
            u,v=int(m[1])/1000,int(m[2])/1000
            if a<=u<b:return ''
            v=min(v,a+.1-u) if u<a else v;return f'<p t="{round((u-(D if u>=b else 0))*1000)}" d="{round(v*1000)}"{m[3]}</p>'+m[4]
        s,n=re.subn(r'<p t="(\d+)" d="(\d+)"(.*?)</p>(\n?)',g,s,flags=re.S);open(p,'w',encoding='utf-8').write(s)
    print(f,n)
print('kesilen',round(D,2))
