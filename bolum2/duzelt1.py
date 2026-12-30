# 1. düzeltme turu (30 Aralık): stego + 12 görsel -> Library_of_Why_2_Duzeltme_1.html
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from prompt_uret import *
STEGO=f"""Ekteki 'stego' görselindeki Stegosaurus'un aynısını yeniden üret. Hayvanın kafası, gövdesi, bacakları, rengi, derisi, sırt plakaları, duruşu, kamera açısı, arka plan ve ışık hiç değişmesin. Yalnız kuyruğunun ucundaki dikenleri düzelt.

- Kuyruğunun ucunda TAM DÖRT uzun diken var: iki tanesi kuyruğun sağ yanından, iki tanesi sol yanından çıkıyor.
- Dikenler yatay duruyor: boğanın boynuzları gibi iki yana ve biraz arkaya uzanıyor, yere paralel. Hiçbir diken gökyüzüne bakmıyor, hiçbirinin ucu kuyruğun sırt çizgisinden belirgin biçimde yukarı çıkmıyor.
- Kameraya yakın taraftaki iki diken kuyruğun yanından bize ve arkaya doğru uzanıyor, bütünüyle görünüyor. Öbür taraftaki iki diken kuyruğun arkasında kalıyor, yalnız uçları seçiliyor.
- Dikenler kuyruğun üstünden değil, yanlarından çıkıyor. Kuyruk havada, yere değmiyor.
- Dikenler açık boynuz rengi, uçları koyu, her biri yaklaşık bir metre.
- Tek hayvan var. Çimen ve çiçek yok.

{ORT}"""
KEMIK="""EKTEKİ KEMİK (çok önemli)
Kemiğin göründüğü her sahnede ekteki 'kemik' görselindeki kemiğin aynısını kullan.
- Bir ucu dar, gövdesi uzun ve ince bir çubuk gibi. Öbür ucu öne ve arkaya genişliyor, çizme ayağına benziyor.
- Tek yuvarlak delik o geniş uçta. Hemen yanında, kenarı pürüzlü bir çukur var. Gövdenin ortasında ve dar uçta delik yok.
- Rengi koyu kahverengi, mat, ince çatlaklı.
- İki ucu da topuzlu bir uyluk kemiği ya da köpek kemiği çizme. Kısa ve tombul yapma."""
D={
'g03':"Ekteki kemik büyük bir laboratuvar masasında, kahverengi çuval bezinin üstünde boylu boyunca yatıyor. Geniş, delikli ucu kameraya yakın. Üç araştırmacı masanın çevresinde eğilmiş bakıyor, yalnız saçları ve omuzları görünüyor. Birinin eldivenli parmağı geniş uçtaki deliği gösteriyor. Hafif üstten çekim, pencereden gün ışığı.",
'g12':"Karanlık odada bir masa, tam üstten çekim. Lamba ışığının altında açık bir dava dosyası. Solda ekteki kemiğin siyah beyaz fotoğrafı. Sağda tek bir dinozor dikeninin karakalem çizimi: uzun, hafif kıvrık, ucu sivri bir koni, dip tarafı biraz kalın, başka kemik eklenmemiş. Yanında gümüş bir cetvel. Kırmızı bir ip fotoğrafı çizime bağlıyor. Okunan yazı yok.",
'g13':"Ekteki kemiğin yalnız geniş ucu, siyah kadife üstünde, çok yakın çekim. Yuvarlak delik ve yanındaki pürüzlü çukur birlikte görünüyor. Tek ışık yandan geliyor, delik derin ve karanlık. Kemiğin çatlakları tek tek seçiliyor.",
'g17':"Uzun bir ahşap masa, tam karşıdan. Solda ve sağda birbirine eş yükseklikte kitap ve kâğıt yığınları. Tam ortada, boşlukta, ekteki kemiğin beyaz kenarlı tek bir fotoğrafı duruyor, kemik fotoğrafta baştan sona görünüyor. Pencereden gri gün ışığı. Okunan yazı yok.",
'g18':"Karanlık müze salonunda büyük ve neredeyse boş bir cam vitrin. Orta rafta yalnız ekteki kemik duruyor, boylu boyunca, geniş ucu sağda. Bütün öbür raflar boş. Vitrinin içinden yumuşak ışık yayılıyor. Geniş çekim.",
'g21':"Karanlık müze deposunda uzun bir masa. Üstünde ekteki kemik boylu boyunca yatıyor, tam tepesinde sarkan tek bir lamba. Çevresi karanlık, raflar zor seçiliyor. Geniş çekim, kemik kadrajın ortasında.",
'g24':"Karanlık odada ışıklı bir masa. Üstünde ekteki kemiğin üç ayrı röntgen filmi yan yana: soldakinde kemiğin tamamı, ortadakinde yalnız delikli geniş ucu, sağdakinde aynı ucun yandan görünüşü. Kemiğin çevresinde et ya da deri gölgesi yok, yalnız kemik var. Mavi eldivenli iki el ortadaki filmin üstünde büyüteç tutuyor. Yakın çekim, yüz yok.",
'g26':"BU SAHNE ÇİZİM. Açık bir eskiz defterinin fotoğrafı. Sayfada karakalemle çizilmiş iki şey var. Üstte uzun, ucu sivri, koni biçimli bir dinozor dikeni, ucu aşağı bakıyor. Hemen altında ekteki kemiğin delikli geniş ucu: yuvarlak delik ve yanındaki pürüzlü çukur. Kesik bir çizgi dikenin ucundan deliğin tam ortasına iniyor. Defterin kenarında kurşun kalem ve silgi tozu. Yazı yok.",
'g14':"Utah çölünde güneş altında geniş, çıplak, düz bir kaya, yüksekten ve yandan çekilmiş. Kayanın üstünde soldan sağa ilerleyen tek bir ayak izi sırası var ve bütün sıra kadrajın içinde. Toplam YEDİ iz: 1, 2, 3, 4, 5, 6, 7. Yedinci izden sonra kaya bomboş, başka hiçbir iz yok. Her iz büyük ve üç parmaklı, parmak uçları sağa bakıyor, sağ ve sol ayak sırayla basmış. Alçak güneş izlerin içine gölge düşürüyor. Arkada kırmızı kaya duvarları. İnsan yok.",
'g16':"Doğa tarihi müzesi. Önde, net, pirinç bir levha, üstünde yalnız şu yazı: BIG AL. Arkasında, biraz bulanık, bir kaide üstünde ayakta duran TAM bir Allosaurus iskeleti var, yandan görünüyor: kafatası, boyun, kaburgalar, iki kol, iki arka bacak ve havada yatay uzanan kuyruk. Bütün kemikler birbirine bağlı, yerde ayrı duran ya da duvarın içine giren kemik yok. Gözünün önünde küçük boynuz çıkıntısı, her elde üç parmak. İnsan yok.",
'g22':"2014, büyük bir bilim kongresinin poster salonu. Sıra sıra panolarda renkli posterler asılı, yazıları okunmuyor. İnsanlar panoların arasında yürüyor, hepsi arkadan görünüyor, hiç yüz yok. Önde, kadrajın ortasındaki posterde yandan çizilmiş bir Allosaurus iskeleti var: iki ayak üstünde, gövdesi ve kuyruğu yere paralel, kısa kollarında üçer parmak. Posterin önü boş.",
'g27':"BU SAHNE ÇİZİM. Eski bir müzenin duvarındaki büyük, solmuş, çatlaklı bir yağlı boya duvar resmi, tamamen özgün. Solda koşarak saldıran bir Allosaurus: gözünün önünde küçük boynuz, her elinde üç parmak. Sağda ondan kaçan bir Stegosaurus: küçük alçak kafa, sırtında iki sıra çapraz plaka, kuyruğunun ucunda TAM DÖRT diken, iki sağ yanda, iki sol yanda, yana ve arkaya bakıyor. Beşinci diken yok. 1920'lerin renkleri: hardal, zeytin yeşili, kiremit. Resmin altında müzenin ahşap korkuluğu görünüyor. Kan yok, yazı yok.",
}
assert set(D)<set(G) and len(D)==12
def pk(ks,ek=''):return f"Bana {len(ks)} ayrı görsel üret. Hepsi aynı belgesel filmin kareleri gibi dursun. Her birini ayrı dosya olarak, tam çözünürlükte ver, tek resimde birleştirme.\n\n{ek}{ORT}\n\nSAHNELER\n\n"+'\n\n'.join(f'{k}: {D[k]}' for k in ks)
k=list(D);k1,k2,h=k[:4],k[4:8],k[8:]
L=[('stego: dikenleri düzelt','Ek: stego görseli. Yeni dosyanın adı yine stego.',STEGO),
('Paket 1: '+', '.join(k1),'Ek: kemik görseli',pk(k1,KEMIK+'\n\n')),('Paket 2: '+', '.join(k2),'Ek: kemik görseli',pk(k2,KEMIK+'\n\n')),('Paket 3: '+', '.join(h),'görsel yok',pk(h))]
P=H[:H.index('<h1>')]+'<h1>Library of Why 2: düzeltme 1</h1><p>'+kir('Dört prompt. Paketlerde yazan görseli mutlaka ekle. Önce stego.')+'</p>'
for t,q,p in L:P+=f'<section><h2>{kir(t,"^(allo|stego|kemik)(?=:)")}</h2><p>{kir(q)}</p><details><summary>Promptu göster</summary><pre>{html.escape(p)}</pre></details><button>Kopyala</button></section>'
open('Library_of_Why_2_Duzeltme_1.html','w').write(P+js)
