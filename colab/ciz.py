# Colab ekran kartında sahne parçalarını çizer, her parçayı GitHub'a (Release "kareler") yükler.
# İş listesi: colab/is.json; çalışırken depodan yeniden okunur, yeni iş eklenince devam eder.
import os,re,json,time,io,tarfile,subprocess as sp,threading,queue,requests
KOK='/content/w';PY='/content/bv/bin/python';API='https://api.github.com/repos/SNEYVER42/why-videos';BEKLE=15
def baslik():
    from google.colab import userdata
    try:t=userdata.get('GH').strip()
    except Exception:raise SystemExit('DURDU: Soldaki anahtar simgesinde adı GH olan gizli anahtar yok ya da "Not defteri erişimi" kapalı.')
    H={'Authorization':'Bearer '+t,'Accept':'application/vnd.github+json'};r=requests.get(API+'/releases/tags/kareler',headers=H,timeout=60)
    if r.status_code==404:r=requests.post(API+'/releases',headers=H,json=dict(tag_name='kareler',name='Colab kareleri',prerelease=True),timeout=60)
    if r.status_code>=300:raise SystemExit(f'DURDU: GitHub anahtarı çalışmadı ({r.status_code}). Anahtarda why-videos deposu ve Contents: Read and write seçili mi?')
    return H,r.json()['id']
H,RID=baslik();kilit=threading.Lock();bitti=set();basladi={};T=time.time()
def var():
    A={};p=1
    while 1:
        r=requests.get(f'{API}/releases/{RID}/assets?per_page=100&page={p}',headers=H,timeout=60).json();A.update({a['name']:a['id'] for a in r if a['state']=='uploaded'});p+=1
        if len(r)<100:return A
def liste():
    sp.run(f'cd {KOK} && git pull -q',shell=True);return json.load(open(KOK+'/colab/is.json'))
ad_=lambda i:i.replace(' ','-').replace('/','_')+'.tar'
def yukle(ad,b):
    for d in range(5):
        try:
            r=requests.post(f"https://uploads.github.com/repos/SNEYVER42/why-videos/releases/{RID}/assets?name={ad}",headers={**H,'Content-Type':'application/x-tar'},data=b,timeout=600)
            if r.status_code<300 or r.status_code==422:return True
        except requests.RequestException as e:print('yükleme yeniden denenecek:',type(e).__name__)
        time.sleep(5*(d+1))
    return False
def ciz(i,ayar):
    s,p=i.split();k,n=map(int,p.split('/'));z=time.time();r=sp.run([PY,'sahne.py',s,p,*ayar.split()],cwd=KOK+'/film',env=dict(os.environ,KART='1'),capture_output=True,text=True);o=r.stdout+r.stderr;K=[int(x) for x in re.findall(r'KARE (\d+) [\d.]+',o)]
    if r.returncode or not K or 'KARE kart YOK' in o:print('HATA',i,o[-900:],flush=True);return False
    b=io.BytesIO()
    with tarfile.open(fileobj=b,mode='w') as t:
        for x in K:t.add(f'{KOK}/film/bl/{s}/{x:04d}.jpg',f'{s}/{x:04d}.jpg')
    if not yukle(ad_(i),b.getvalue()):print('HATA yükleme',i,flush=True);return False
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
su_an=set();W=[threading.Thread(target=isci) for _ in range(2)];print('Çizim başladı. Bu sayfayı kapatma.',flush=True);[w.start() for w in W];[w.join() for w in W]
print(f'\n===== BİTTİ: {len(bitti)} parça, {(time.time()-T)/60:.0f} dakika. Kareler GitHub\'da, ekran kartı bırakılıyor. =====',flush=True);time.sleep(5)
from google.colab import runtime;runtime.unassign()
