# 2. bölüm sahne listesi. Her sahne, anlatımda başladığı sözcüklere bağlı; ses gelince gerçek zaman aynı listeden çıkar.
# Kullanım: python3 sahneler.py  -> denetler, SAHNELER.md yazar. F=Flow G=Gemini B=Blender H=harita
import re,collections
L='''
#Açılış
About a hundred|F|Uçsuz kuru ova, akşamüstü, ufukta tek başına topallayan Allosaurus, çok uzak plan
There's a hole|B|RÖNTGEN: yürüyen Allosaurus'un derisi saydamlaşır, leğen kemiğindeki delik parlar
Something went in|B|Karanlık fonda kemik, alttan giren ışık çizgisi üstten çıkar
To hit it there|F|Yer hizasından, üzerinden geçen dev Allosaurus'un karnı ve bacakları
The only thing|B|Dört dikenli kuyruk ucu karanlıktan ışığa girer
But those spikes|B|Dikenlerin yönü yana, deliğin yönü yukarı: iki ok birbirini tutmaz
So how did|F|Tozun içinde ağır ağır sallanan Stegosaurus kuyruğu, arkadan yakın plan
#Kemik
The skeleton came|H|Uzaydan Kuzey Amerika'ya, oradan Wyoming, Albany County'ye iniş
1999, in Albany|G|1999 kazısı: rüzgârlı tepe, çadır, fırçayla çalışan iki kişi
It's a full-grown|F|Yetişkin Allosaurus sırttan sabah ışığına çıkar, başını kaldırır
Picture two cars|B|Arka arkaya iki araba, üstlerinde aynı boyda Allosaurus iskeleti
It was fifteen years|B|Depo rafında alçı ceketli kemik, takvim 1999'dan 2014'e akar, toz birikir
there still isn't|G|Boş dergi sayfası: başlık yeri var, makale yok
So most of what|G|Masanın çevresinde kemiğe eğilmiş araştırmacılar, yüzler gölgede
The hole is in|B|Allosaurus iskeleti yandan, kamera leğen kemiğinin alt ucuna iner, parça etiketli
The bone there|B|Kemiğin alt ucu ile insan ön kolu yan yana
It's round and wide|B|Kemiğin kesiti: geniş giriş, dar çıkış
If you took a carrot|G|Havuç ucundan kile saplanmış, el çekilirken koni delik kalır
So whatever did|B|Deliğin içi alçıyla doldurulur, çıkan kalıp sivri bir koni
Next to the hole|B|İltihap boşluğunun içine beyzbol topu oturur
Robert Bakker, who|F|Rodeo alanı, toz, uzun boynuzlu boğa kapıdan fırlar, insan yok
If you've ever broken|B|İnsan kolunun röntgeni, kırık haftalar içinde kaynar
There's no sign|B|Büyüteç altında deliğin kenarı: keskin, onarım yok
The researchers looked|B|Duvar takvimi: 7. gün ile 30. gün arası kırmızıya boyanır
Bakker thinks|F|Aksayan arka ayak çamura basar, iz kayık kalır, yakın plan
#Şüpheli
You find teeth|G|Kaya yüzeyinde diş ve pençe fosilleri, ıslak taş, üstten
But when they went|B|Karanlık masada diş, pençe, boynuz ve diken; uymayanlar tek tek söner
They measured spikes|B|Diken deliğe yavaşça iner ve tam oturur, ölçü çizgileri
If you had toy|G|Çocuk odası halısında plastik Stegosaurus oyuncağı, pencereden ışık
It had a tiny head|F|Stegosaurus eğreltiotu yer, küçük baş yakın planda
and four spikes|B|Denver iskeletinin kuyruğu, kamera dört dikenin çevresinde döner
Each one was close|B|Diken ile bir insan kolu yan yana, dibinde bilek kalınlığı
The whole animal|B|Terazide iki hayvan, kollar dengede
And the spikes were|B|Kemik dikenin üstüne boynuz kılıf büyür; yanında koç boynuzu
Scientists actually|G|Üniversite amfisi, tahtada tebeşirle "THAGOMIZER"
Gary Larson drew|G|Kendi çizimimiz: mağarada taş duvar önünde kuyruk resmi anlatan adam (Larson'ın çizimi kopyalanmaz)
Paleontologists liked|G|Müze etiketi yakın planda: "thagomizer" sözcüğü
In real life Thag|B|Zaman çizgisi: Stegosaurus bir uçta, mağara adamı öbür uçta, 140 milyon yıl
#Kuyruk
Hold your arm|B|Bölünmüş ekran: yana açılan insan kolu ve kuyruk iskeleti
Now say there's|B|Masa belirir, kol masanın altına girer, parmaklar yana bakar
so you've got|B|Bilek döner, parmaklar yukarı; yanda kuyruk ucu aynı dönüşü dener
A Stegosaurus would|F|Stegosaurus arkadan, kuyruğunu kaldırıp yavaşça kıvırır
Most dinosaurs|B|Uca doğru sertleşen başka bir dinozor kuyruğu, sırık gibi savrulur
Bakker works at|G|Kapanış saatinde boş müze salonu, iskeletlerin uzun gölgeleri
When he looked|B|Kuyruk omurları tek tek ayrılır, eklemler uca kadar oynar
and they reminded|F|Maymun kuyruğu dala dolanır, yakın plan
There were huge|B|Saydam deri altında kuyruk dibinin kasları gerilir
So the way Bakker|B|Yarı saydam şema: kuyruk alttan uzanır, uç döner, diken yukarı bakar ("Bakker's idea" etiketi)
And the hole doesn't|B|İki iz yan yana: savrulmanın yırttığı kemik ve düz saplanma deliği
Bakker's pretty sure|G|Karanlık odada eski televizyon, sokak lambasının ışığında dedektif gölgesi
and he told|G|Dava dosyası: masada fotoğraflar, ölçüler, kırmızı ip, diken çizimi
#Sen
Now you're|F|GÖZDEN: Allosaurus'un burnu kadrajın altında, ileride eğreltilerin arasında Stegosaurus
You're hungry|F|Avcının gözü çok yakın, göz bebeği daralır
It's got a small|F|Stegosaurus yandan, sakin yürür, başını kaldırmaz
You're watching|F|Sırt plakaları güneşe karşı, aralarından ışık sızar
You start working|F|Gözden: hayvanın çevresinde dönerek boynuna yaklaşma
and for a second|F|Gözden: boyun kadrajı doldurur, kuyruk görüntüden çıkar
You don't see it|F|Alt köşeden bulanık kuyruk girer, görüntü sarsılır, toz (darbe gösterilmez)
Something hits|F|Kuşlar ağaçlardan topluca havalanır, uzak plan
and after that|F|Arka ayak yere basar, titrer, geri çekilir
You walk away|F|Allosaurus kameradan uzağa topallar, solda bulanık Stegosaurus hâlâ ayakta
Maybe the first|F|Alacakaranlıkta yere çökmüş, soluyan Allosaurus
But the infection|B|Saydam gövdede kırmızılık kemikten bacağa ve karna yayılır
A few days later|F|Küçük otçul sürüsü koşup uzaklaşır, avcı olduğu yerde kalır
even the walk|F|Uzakta parlayan su, önde yere sürünen baş
I could tell you|B|Görüntü geri sarılır, izler geriye silinir
You were just|F|Sisli sabah, tok Allosaurus çalılıkların yanından geçer
and it decided|F|Çalıların arasından Stegosaurus'un gözü ve kalkan kuyruğu
I made both|B|İki sahne iki kart gibi yan yana, ortada tek kemik
The bone can't|G|Kemik siyah kadife üstünde, tek ışık, çok yakın
#Topallayanlar
There's a spot|H|Harita: Wyoming'den Utah, Moab'a kayan çizgi, kırmızı kayalar yükselir
and it's seven|G|Güneş altında çıplak kaya, üç parmaklı yedi iz, uzun gölgeler
They've got three|B|Tek izin üstünde dolaşan ışık, derinlik haritası renkleri
The steps on one|B|Yedi iz üstten, uzun ve kısa adım sırayla ölçülür
It was still doing|G|Otobüse yetişmeye çalışan takım elbiseli yaya, sabah kaldırımı
It could've been|B|İzin üstünde üç aday siluet sırayla belirir: Allosaurus ve iki başka et yiyen
There's another Allo|G|Müzede "BIG AL" levhası ve iskeletin gölgesi
Big Al was seventeen|F|Genç ve zayıf bir Allosaurus kurumuş nehir yatağında yürür
They counted|B|İskelette on dokuz nokta tek tek yanar, sayaç 19'da durur
He'd broken|B|Kaynamış kaburgalardan ayağa inen kamera: şişmiş orta parmak kemiği, her basışta ağırlık oku
So an Allosaurus could|F|Yağmurda aksayarak yürüyen Allosaurus, gece şimşeği
#Leş
This hole also|G|İki yana ayrılmış kitap ve makale yığını, ortada kemik fotoğrafı
In 2021|H|Harita: Moab'dan Oregon, Portland'a uçuş
There were enormous|F|Uzun boyunlu dev otçul sürüsü ovadan geçer, yer titrer
and when one|F|Yerde dev bir otçul leşi, uzaktan, tepesinde uçan sürüngenler (kansız)
So if you weigh|F|İki Allosaurus leşin iki yanında durur, birbirine hırlar
Then people asked|B|Konuşma balonları gibi yaralı kemik fotoğrafları art arda düşer
They said sure|B|Terazi: bir kefede "HUNT", öbüründe "CARCASS", hafifçe oynar
but they don't|F|Allosaurus uzaktan Stegosaurus'a bakar, yolunu değiştirir
I can't tell you|G|Tek kemik, çevresinde boş bir müze vitrini
But if a spike|F|İki hayvan burun buruna kadar yakın, donmuş an, aralarında toz
#Öbür kemikler
It isn't the only|H|Utah haritası: Cleveland-Lloyd noktası yanar, toprak katmanına inilir
In 2005|B|Üst üste yığılı yüzlerce kemik, kamera aralarından geçer
There aren't any|B|Kuyruk omurunda eksik parça, 1.5 inch ölçüsü
It looks like|B|Çizimle diken boşluğa girer, konturlar çakışır
This was a different|F|Kuyruğu eğri yaralı başka bir Allosaurus, nehir kıyısında, diri
The same quarry|B|Boyun plakası döner, kenarında U biçiminde eksik
and the front of|B|Allosaurus çenesinin önü U boşluğuna oturur
It's a shallow|F|Yerde yatan Stegosaurus, avcı plakanın kenarını çekiştirir (kansız, uzak)
The team went through|B|Elli bir diken ızgara gibi dizilir, "51 SPIKES"
About one in ten|B|Beş tanesi öne çıkar, uçları kırık ve yuvarlanmış
Those spikes had|F|Stegosaurus kuyruğunu kuru bir ağaç gövdesine vurur, kıymıklar uçar
They worked out|B|Kesitte diken eğri girer, bükülür, ucu kopar
#Kuyruk oraya döner mi
So a spike can|B|Test düzeneği: diken kemik bloğu deler, ağır çekim
What people can't|G|Kara tahtada iki farklı kuyruk çizimi, ortada soru işareti
One of the people|B|Tel kafes Stegosaurus kuyruğu, eklemlerde derece yayları
But he had|B|Kuyruk dar bir koninin içinde kalır, sınırlar kırmızı
With a tail like|B|Dar açılı kuyruk Allosaurus siluetinin altına yetişemez
Then Heinrich|H|Dünya döner: Berlin noktası, oradan Afrika, Tanzanya
Stegosaurus had|F|Kentrosaurus kıyı ormanında, omuz ve kuyruk dikenleriyle, daha küçük
and Mallison rebuilt|B|Kentrosaurus iskeleti ekranda parça parça kurulur
He thought the|B|Aynı kuyruğa kas katmanları eklenir, kalınlaşır
In his version|B|Üstten: kuyruk arkadaki yarım daireyi tarar, iz bırakır
A medium swing|B|Yandan savrulan kuyruk kaburga modeline çarpar, çatlak çizgileri
On the hardest|B|Kuyruk ucunda hız göstergesi, "90 MPH"
So that's a spike|B|Otoyolda araba ile diken yan yana gider, diken öne geçer
But that's a Kentro|B|Kentrosaurus ve Stegosaurus iskeletleri etiketli, boy farkı
I went looking|G|Gece çalışma masası, açık dizüstü, "0 results" ekranı
#Ne kadar emin
Back to the bone|G|Kemik müze masasında, üstünde tek lamba
In 2014|G|Kongre salonu, poster panolarının arasında yürüyen insanlar, arkadan
The two in Portland have|G|Portland, yağmurlu pencere, masada posterin çıktısı ve sorularla dolu not kâğıdı
The summary doesn't|B|Müze etiketi: numara ve koleksiyon satırları boş
So if another|B|Sonsuz depo koridoru, bütün çekmeceler etiketsiz
There's an expert|G|Işıklı masada fosil röntgenlerini inceleyen eldivenli eller
Steve Brusatte|G|Boş ofis: kitap dolu raflar, pencere önünde boş koltuk, masada diz üstü iskelet maketi
The idea that|B|Kuyruğun çevresinde her yöne açılan oklar, birer birer soru işaretine döner
and he'd like to|B|Tel kafes model bilgisayarda döner, "NOT TESTED" yazısı
So there's a hole|B|Kemik döner, yalnız kesin bilgiler işaretli: alttan, iyileşmemiş
A stegosaur spike|G|Gerçek dikenin ve deliğin eskiz defterindeki karakalem çizimi
As for how|B|Birinci ihtimal: kuyruk daha çok kıvrılır (yarı saydam)
Or maybe it|B|İkinci ihtimal: Allosaurus yan düşmüş, diken yandan gelir (yarı saydam)
or it had climbed|B|Üçüncü ihtimal: Allosaurus öbürünün üstüne çıkmış (yarı saydam)
Those last two|B|İki taslak "MY GUESS" damgasıyla soluklaşır
#Son
When that Allosaurus|F|Açılıştaki ova, farklı açı: hayvan uzaklaşırken kamera geldiği yöne döner
We don't have|F|Boş patika, sahipsiz izler, rüzgâr izleri siler
There's a different|H|Harita: Wyoming'den Denver'a iniş, müze binası
One of its spikes|B|Denver dikeni: dibinden kopuk, çevresi iltihaplı
One of the people|B|Karanlıkta kopan diken ucu yavaşça düşer
So using that|F|Tek dikeni eksik yaşlı Stegosaurus, akşam ışığında yalnız
And we don't know|B|İki hayvanın ayak izleri birbirine doğru ilerler, ortada durur
Everybody says|G|Eski müze duvar resmi: saldıran et yiyen, kaçan otçul (kendi çizimimiz)
But if you walk|F|Bugün: karlı çayırda bizon başını kaldırıp kameraya bakar
So maybe that|F|Stegosaurus çalıdan çıkar, durur, kuyruğu kalkar, siyaha geçiş
'''
T=' '.join(open(f'ses/{i}.txt').read() for i in (1,2,3,4));T=re.sub(r'\s+',' ',T)
# gerçek zaman: metin sözcükleri ses/zaman.json (Whisper) ile hizalanır
import json,difflib
N=lambda w:re.sub(r"[^a-z0-9]",'',w.lower())
_w=T.split();_z=json.load(open('ses/zaman.json'));_t=[None]*len(_w)
for i,j,n in difflib.SequenceMatcher(None,[N(w) for w in _w],[N(q[0]) for q in _z],autojunk=False).get_matching_blocks():
    for k in range(n):_t[i+k]=_z[j+k][1]
_t[0]=0.
for i in range(len(_t)): # eşleşmeyen sözcük (147, Mallison): iki yanından ara değer
    if _t[i] is None:
        a=i-1;b=next((k for k in range(i,len(_t)) if _t[k] is not None),None);_t[i]=_t[a]+(.3 if b is None else (_t[b]-_t[a])/(b-a))
SON=660.18
R=[];pos=0;bol=''
for s in L.strip().split('\n'):
    if s[0]=='#':bol=s[1:];continue
    a,k,d=s.split('|');i=T.find(a,pos);assert i>=0,('metinde yok ya da sırası yanlış',a,T[pos:pos+80])
    assert k in 'FGBH';pos=i+1;R.append([bol,i,k,d,a])
assert R[0][1]==0
c=collections.Counter(r[3] for r in R);assert max(c.values())==1,'tekrar eden sahne'
z=lambda i:_t[len(T[:i].split())]-(.12 if i else 0) # görüntü sözden 0,12 sn önce gelir
B=[z(r[1]) for r in R]+[SON]
say=collections.Counter();AD=dict(F='Flow',G='Gemini',B='Blender',H='Harita');O=[];b0=''
for n,r in enumerate(R):
    if r[0]!=b0:b0=r[0];O+=['',f'## {b0}','','| Sahne | Başlar | Süre | Araç | Görüntü | Söz |','|---|---|---|---|---|---|']
    say[r[2]]+=1;sn=B[n+1]-B[n];ad=f'{r[2].lower()}{say[r[2]]:02d}'
    O.append(f'| {ad} | {int(B[n]//60)}:{int(B[n]%60):02d} | {sn:.1f} | {AD[r[2]]} | {r[3]} | {r[4]}… |')
D=[B[n+1]-B[n] for n in range(len(R))]
top={AD[k]:(v,round(sum(d for d,r in zip(D,R) if r[2]==k))) for k,v in say.items()}
print(len(R),'sahne',top,'ort',round(sum(D)/len(D),1),'toplam',round(B[-1]))
print('kısa',[(r[4],round(d,1)) for d,r in zip(D,R) if d<2]);print('uzun',[(r[4],round(d,1),r[2]) for d,r in zip(D,R) if d>8])
bas=f"# 2. bölüm sahne listesi \n\n{len(R)} sahne, hiçbiri tekrar etmiyor. "+', '.join(f'{k} {v[0]} ({v[1]} sn)' for k,v in top.items())+f". Ortalama {sum(D)/len(D):.1f} sn. Süreler gerçek sesten (ses/zaman.json); `python3 sahneler.py` ile yenilenir.\n"
open('SAHNELER.md','w').write(bas+'\n'.join(O)+'\n')
json.dump({re.search(r'\| (\w+)',o)[1]:[round(B[n],3),round(B[n+1]-B[n],3)] for n,o in enumerate(x for x in O if re.match(r'\| [fgbh]\d',x))},open('zaman.json','w'))
