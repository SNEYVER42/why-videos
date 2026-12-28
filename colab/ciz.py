# Colab ekran kartında sahne parçalarını çizer, her parçayı depodaki "kareler" dalına yükler.
# İş listesi: colab/is.json (öbür oturumlarda is2.json, is3.json); çalışırken depodan yeniden okunur, yeni iş eklenince devam eder.
# Yetki: oturumda üretilen SSH anahtarı; açık kısmı yalnız bu deponun Deploy keys sayfasına eklenir.
import os,re,json,time,tarfile,subprocess as sp,threading
KOK='/content/w';PY='/content/bv/bin/python';K_='/content/kareler';A_='/root/.ssh/why';BEKLE=15
OT=os.environ.get('OTURUM','');DAL='kareler'+OT # aynı anda birkaç oturum: her birinin dalı ve iş listesi (is2.json ...) ayrı
G=dict(os.environ,GIT_SSH_COMMAND=f'ssh -i {A_} -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new');UZAK='ssh://git@ssh.github.com:443/SNEYVER42/why-videos.git'
git=lambda k,**a:sp.run('git '+k,shell=True,cwd=K_,env=G,capture_output=True,text=True,**a)
os.makedirs('/root/.ssh',exist_ok=True);os.makedirs(K_,exist_ok=True)
if not os.path.exists(A_):sp.run(['ssh-keygen','-q','-t','ed25519','-N','','-C','colab'+OT,'-f',A_],check=True)
print('AÇIK ANAHTAR (gizli değil):',open(A_+'.pub').read().strip(),flush=True)
for d in range(120):
    if sp.run(['git','ls-remote',UZAK],env=G,capture_output=True).returncode==0:break
    if d==0:print('Anahtarın GitHub\'a eklenmesi bekleniyor ...',flush=True)
    time.sleep(10)
else:raise SystemExit('DURDU: anahtar 20 dakikada eklenmedi.')
if not os.path.exists(K_+'/.git'):
    git('init -q -b '+DAL);git(f'remote add origin {UZAK}');git('config user.name Colab');git('config user.email noreply@anthropic.com')
    if git('fetch -q --depth 1 origin '+DAL).returncode==0:git('reset -q --hard FETCH_HEAD')
kilit=threading.Lock();yaz=threading.Lock();bitti=set();basladi={};T=time.time()
var=lambda:set(os.listdir(K_))
def liste():
    sp.run('git pull -q',shell=True,cwd=KOK);return json.load(open(KOK+f'/colab/is{OT}.json'))
ad_=lambda i:i.replace(' ','-').replace('/','_')+'.tar'
def yukle(ad):
    with yaz:
        git(f'add {ad}');git(f'commit -q -m {ad}')
        for d in range(5):
            r=git('push -q origin '+DAL)
            if r.returncode==0:return True
            print('yükleme yeniden denenecek:',r.stderr[-300:],flush=True);time.sleep(5*(d+1))
    return False
def ciz(i,ayar):
    s,p=i.split();k,n=map(int,p.split('/'));z=time.time();r=sp.run([PY,'sahne.py',s,p,*ayar.split()],cwd=KOK+'/film',env=dict(os.environ,KART='1'),capture_output=True,text=True);o=r.stdout+r.stderr;K=[int(x) for x in re.findall(r'KARE (\d+) [\d.]+',o)]
    if r.returncode or not K or 'KARE kart YOK' in o:print('HATA',i,o[-900:],flush=True);return False
    with tarfile.open(f'{K_}/{ad_(i)}','w') as t:
        for x in K:t.add(f'{KOK}/film/bl/{s}/{x:04d}.jpg',f'{s}/{x:04d}.jpg')
    if not yukle(ad_(i)):print('HATA yükleme',i,flush=True);return False
    print(f'{i}: {len(K)} kare, {time.time()-z:.0f} sn | biten parça {len(bitti)+1} | geçen {(time.time()-T)/60:.0f} dk',flush=True);return True
def isci():
    son=time.time()
    while time.time()-son<BEKLE*60:
        with kilit:
            d=liste();A=var();i=next((x for x in d['isler'] if ad_(x) not in A and x not in bitti and basladi.get(x,0)<2 and x not in su_an),None)
            if i:basladi[i]=basladi.get(i,0)+1;su_an.add(i)
        if not i:time.sleep(45);continue
        ok=ciz(i,d['ayar'])
        with kilit:
            su_an.discard(i)
            if ok:bitti.add(i)
        son=time.time()
for x in ['fil.npz','fil0.png','fil2.png','iskelet.npz','iskelet0.png','kafa.npz','kafa0.png','kayman.npz','kayman0.png','kayman1.png','kus.npz']: # Release varlik: sonradan eklenen modeller
    h=f'{KOK}/film/varlik2/{x}'
    if not os.path.exists(h):sp.run(['curl','-sSfL','--retry','5','-o',h,'https://github.com/SNEYVER42/why-videos/releases/download/varlik/'+x],check=True)
GB=os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_PHYS_PAGES')/1e9;VR=int(sp.run('nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits',shell=True,capture_output=True,text=True).stdout.split()[0])/1e3
ISCI=max(2,min(8,int(GB//13),int(VR//7)));print(f'Bellek {GB:.0f} GB, kart {VR:.0f} GB: aynı anda {ISCI} sahne',flush=True)
su_an=set();W=[threading.Thread(target=isci) for _ in range(ISCI)] # 12,7 GB'lık T4 oturumunda iki sahne belleğe sığmıyor
print('Çizim başladı. Bu sayfayı kapatma.',flush=True);[w.start() for w in W];[w.join() for w in W]
print(f'\n===== BİTTİ: {len(bitti)} parça, {(time.time()-T)/60:.0f} dakika. Kareler GitHub\'da, ekran kartı bırakılıyor. =====',flush=True);time.sleep(5)
from google.colab import runtime;runtime.unassign()
