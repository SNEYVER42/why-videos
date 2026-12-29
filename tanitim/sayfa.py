# Paylaşım sayfası (kopyala düğmeli) ve paket: python3 sayfa.py
import html,os,re,zipfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
AD=dict(es='İspanyolca',pt='Portekizce',tr='Türkçe',fr='Fransızca',de='Almanca',it='İtalyanca',ro='Rumence',ar='Arapça',hi='Hintçe',id='Endonezce',fil='Filipince',vi='Vietnamca',th='Tayca',ko='Korece')
M={d:dict(l.split('|',1) for l in open(f'../altyazi/dil/{d}.txt').read().splitlines() if l[:2] in('T|','D|')) for d in AD if d not in('es','pt')}
M['es']=dict(T='El animal que mordió este hueso ni siquiera era adulto',D='Una pata de perezoso de hace 13 millones de años, hallada en Perú, tiene 46 marcas de dientes. Tardaron unos 15 años en saber quién las hizo. Los dientes coincidían con Purussaurus, un caimán gigante, pero las marcas eran demasiado pequeñas para él.')
M['pt']=dict(T='O animal que mordeu este osso nem era adulto',D='Uma perna de preguiça de 13 milhões de anos, achada no Peru, tem 46 marcas de dentes. Levou uns 15 anos para descobrir quem fez aquilo. Os dentes batiam com o Purussaurus, um jacaré gigante, mas as marcas eram pequenas demais para ele.')
BAS="Whatever Bit This Bone Wasn't Even Full Grown"
ACK=open('aciklama.txt').read().strip()
TAG="purussaurus, giant caiman, prehistoric crocodile, ground sloth, terror bird, extinct animals, prehistoric animals, fossils, paleontology, amazon, peru, miocene, prehistoric predators, bite force, giant crocodile"
YOR="So what do you think, was the sloth still alive when it got bitten, or was it already dead? And tell me honestly how many crocs you counted the first time."
KAYNAK=ACK[ACK.index('STUDIES'):]
for t in [BAS]+[m['T'] for m in M.values()]:assert len(t)<=100,t
assert len(ACK.encode())<5000 and len(TAG)<500 and all(len((m['D']+KAYNAK).encode())<5000 for m in M.values()),len(ACK)
n=0
def kutu(b,t):
    global n;n+=1
    r=min(12,max(1,sum(1+len(x)//44 for x in t.split('\n'))))
    return f'<div class=k><div class=b><b>{b}</b><button onclick="kop({n},this)">Kopyala</button></div><textarea id=t{n} rows={r} readonly dir=auto>{html.escape(t)}</textarea></div>'
IND='https://github.com/SNEYVER42/why-videos/releases/download/bolum-1/library_of_why_01_cut.mp4'
A=[('Videoyu indir',f'Bilgisayarda aç: <a href="{IND}">library_of_why_01_cut.mp4</a> (1,08 GB). Yüklemeye en geç 19:00\'da başla; YouTube\'un 2K görüntüyü hazırlaması zaman alıyor.'),
('Doğru kanala gir','studio.youtube.com, sağ üstte <b>Library of Why</b> yazmalı. Türk kanallarından birindeysen hesabı değiştir.'),
('Yükle','Oluştur, Video yükle, dosyayı seç.'),
('Başlık ve açıklama','Aşağıdaki İngilizce başlığı ve açıklamayı yapıştır.'),
('Kapak','<b>kapak1.jpg</b> yükle. Kapak testi (Test et ve karşılaştır) çıkıyorsa üçünü birden ekle.'),
('Çocuklar','"Hayır, çocuklara özel değil" seç.'),
('Daha fazla göster','Değiştirilmiş içerik: <b>Evet</b>. Etiketleri yapıştır. Video dili: İngilizce. Kategori: Eğitim. Yorumlar açık.'),
('Bitiş ekranı','Son 10 saniyeye yalnız <b>Abone ol</b> ekle. Kanalda başka video olmadığı için video kutusu koyma.'),
('Planla','Görünürlük, Planla: <b>29 Aralık 2026, 22:00</b>. Saat dilimi İstanbul olmalı. Kaydet.'),
('Altyazılar','Videonun <b>Diller</b> (Altyazılar) sayfası, dil ekle, Dosya yükle, <b>Zamanlama ile</b>. Önce <b>en.ytt</b> yükle ve önizlemede renklere bak. Renkler çıktıysa öbür 14 dilde de .ytt kullan. Çıkmadıysa ya da hata verdiyse .srt dosyalarını yükle.'),
('Sesler','Aynı sayfada İspanyolca satırında Dublaj, Ekle: <b>ses_ispanyolca.mp3</b>. Portekizce satırında <b>ses_portekizce.mp3</b>. Dublaj seçeneği yoksa kanalda bu özellik henüz açılmamıştır, atla. İngilizce ses zaten videonun içinde.'),
('Çeviri başlıkları','Aynı sayfada her dilin Başlık ve Açıklama kutusuna aşağıdakini yapıştır. Vaktin azsa önce İspanyolca ve Portekizce, kalanı yayından sonra eklenebilir.'),
('22:00\'den sonra','Videoyu aç, aşağıdaki yorumu yaz ve sabitle. Aynı videoyu Türk hesaplarında paylaşma.')]
H='<!doctype html><html lang=tr><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Library of Why 1. video paylaşım</title><style>body{font:16px/1.5 system-ui,sans-serif;max-width:760px;margin:auto;padding:16px;background:#fff;color:#1b1f1d}h1{font-size:24px}h2{font-size:19px;margin-top:32px}li{margin:0 0 12px}.k{margin:14px 0}.b{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;gap:8px}button{font:inherit;padding:9px 16px;border:0;border-radius:8px;background:#1f6b4a;color:#fff}textarea{width:100%;box-sizing:border-box;font:15px/1.45 system-ui,sans-serif;padding:10px;border:1px solid #b9c4be;border-radius:8px;background:#f6f8f7;color:inherit}details{border-top:1px solid #d5dcd8;padding:10px 0}summary{font-weight:600;padding:6px 0}a{color:#1f6b4a}@media(prefers-color-scheme:dark){body{background:#141816;color:#e8ece9}textarea{background:#1d2320;border-color:#3a443f}details{border-color:#333c37}a{color:#7fd0a8}}</style>'
H+='<h1>Library of Why, 1. video</h1><p>Yayın: 29 Aralık 2026, 22:00 (New York 14:00)</p><h2>Adım adım</h2><ol>'+''.join(f'<li><b>{a}.</b> {b}</li>' for a,b in A)+'</ol>'
H+='<h2>İngilizce metinler</h2>'+kutu('Başlık',BAS)+kutu('Açıklama',ACK)+kutu('Etiketler',TAG)+kutu('Sabit yorum (yayından sonra)',YOR)
H+='<h2>Öbür 14 dil</h2>'+''.join(f'<details><summary>{AD[d]} ({d})</summary>'+kutu('Başlık',M[d]['T'])+kutu('Açıklama',M[d]['D']+'\n\n'+KAYNAK)+'</details>' for d in AD)
H+='<script>function kop(n,b){var t=document.getElementById("t"+n);t.focus();t.select();t.setSelectionRange(0,1e6);var ok=0;try{ok=document.execCommand("copy")}catch(e){}if(navigator.clipboard)navigator.clipboard.writeText(t.value).catch(function(){});b.textContent=ok?"Kopyalandı":"Seçildi";setTimeout(function(){b.textContent="Kopyala"},1500)}</script></html>'
G='/home/claude/gonder/';open(G+'Library_of_Why_1_Paylasim.html','w').write(H)
D=['en']+list(AD)
with zipfile.ZipFile(G+'Library_of_Why_1_Paket.zip','w',zipfile.ZIP_DEFLATED) as z:
    z.write(G+'Library_of_Why_1_Paylasim.html','1_ONCE_BUNU_AC.html')
    for d in D:
        for u in('ytt','srt'):z.write(f'../altyazi/{d}.{u}',f'altyazi_{"renkli_ytt" if u=="ytt" else "yedek_srt"}/{d}.{u}')
    for a,b in(('es','ispanyolca'),('pt','portekizce')):z.write(f'../ses/library_of_why_01_mix_{a}.mp3',f'sesler/ses_{b}.mp3')
    for i in(1,2,3):z.write(f'kapak{i}.jpg',f'kapaklar/kapak{i}.jpg')
    print(len(z.namelist()),'dosya',len(ACK),'harf açıklama')
