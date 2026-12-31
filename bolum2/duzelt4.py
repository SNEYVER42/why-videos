# Gemini film denetiminden sonra yeniden üretilecek 11 görsel. Kemik artık gerçek 3D modelden çizilen kemik_yan ve kemik_alt ile verilir.
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from prompt_uret import *
KEM="""KEMİK (çok önemli)
- Ekteki iki resim aynı gerçek kemiğin iki açısı. 'kemik_yan' kemiğin bütünü, 'kemik_alt' geniş ucunun alttan görünüşü.
- Bu bir bacak kemiği DEĞİL. İki ucu topuz gibi şişkin, klasik köpek kemiği biçiminde çizme.
- Biçimi ekteki gibi: ince ve uzun bir gövde, alt ucunda öne ve arkaya uzanan bir çizme tabanı. Arkaya giden kısım uzun ve sivri, öne giden kısım kısa ve yuvarlak. Yandan bakınca ters duran bir T ya da çizme gibi. Üst ucu iki kola ayrılıyor ve kırık bitiyor.
- TEK yuvarlak delik var, çizmenin tabanında, ön kısma yakın. Delik tabandan yukarı doğru gidiyor. Kemik yandan görünüyorsa delik görünmez, gövdeye başka delik açma.
- Biçimi ve oranları ekten aynen al. Yüzeyini gerçek fosil gibi yap: koyu kahverengi, mat, ince çatlaklı."""
B={
'g03':"Kemik büyük bir laboratuvar masasında, kahverengi bez üstünde yan yatıyor. Çizme biçimli ucu kameraya yakın ve tabanı bize dönük, delik görünüyor. Üç araştırmacı masanın çevresinde eğilmiş bakıyor, yüzleri gölgede. Birinin eldivenli parmağı deliği gösteriyor. Hafif üstten çekim.",
'g12':"Karanlık odada bir masa, üstten çekim. Lamba ışığının altında açık bir dava dosyası: solda kemiğin yandan çekilmiş siyah beyaz fotoğrafı, sağda bir dinozor dikeninin karakalem çizimi, gümüş bir cetvel ve bunları bağlayan kırmızı ip. İp, fotoğraftaki kemiğin çizme biçimli ucuna gidiyor. Okunan yazı yok.",
'g13':"Kemiğin çizme biçimli ucu, 'kemik_alt' resmindeki açıyla, siyah kadife üstünde, çok yakın çekim. Tek ışık yandan geliyor, tabandaki delik derin ve karanlık. Çatlaklar tek tek görünüyor.",
'g17':"Uzun bir ahşap masa, tam karşıdan. Solda ve sağda birbirine eş yükseklikte kitap ve kâğıt yığınları. Tam ortada, boşlukta, kemiğin yandan çekilmiş tek bir fotoğrafı duruyor. Pencereden gri gün ışığı. Okunan yazı yok.",
'g18':"Karanlık müze salonunda büyük ve neredeyse boş bir cam vitrin. İçinde yalnız kemik var, ince metal ayaklarla dik tutuluyor: gövdesi yukarıda, çizme biçimli ucu altta, 'kemik_yan' resmindeki gibi. Bütün öbür raflar boş. Vitrinin içinden yumuşak ışık yayılıyor. Geniş çekim.",
'g21':"Karanlık müze deposunda uzun bir masa. Üstünde kemik yan yatıyor, tam tepesinde sarkan tek bir lamba. Çizme biçimli ucu açıkça seçiliyor. Çevresi karanlık, raflar zor seçiliyor. Geniş çekim, kemik kadrajın ortasında küçük.",
'g24':"Karanlık odada ışıklı bir masa. Üstünde üç röntgen filmi yan yana, üçünde de aynı kemik: ortadaki film çizme biçimli ucun alttan yakın çekimi, tek deliğiyle; yanlardakiler kemiğin yandan bütünü. Mavi eldivenli iki el ortadaki filmin üstünde büyüteç tutuyor. Yakın çekim, yüz yok.",
'g26':"BU SAHNE ÇİZİM. Açık bir eskiz defterinin fotoğrafı. Sayfada karakalemle çizilmiş kemik: çizme biçimli ucu, tabanındaki delik görünecek açıyla. Deliğin hemen altında, ucu yukarı bakan uzun bir dinozor dikeni. İkisini kesik bir çizgi birleştiriyor. Defterin kenarında kurşun kalem ve silgi tozu. Yazı yok.",
'g28':"Müze çekim masasında kemiğin tek başına fotoğrafı. Düz gri kumaş üstünde, 'kemik_yan' resmindeki gibi yandan, bütünü kadrajda. Yandan yumuşak ışık. El, etiket, cetvel yok."}
DK=" Dikenler kuyruğun iki yanından yana ve arkaya uzanıyor, sırttaki plakalar gibi yukarı bakmıyor: iki tanesi sağa, iki tanesi sola."
O={'g07':G['g07'].replace('dört dikenli bir kuyruk ucu','dört dikenli bir kuyruk ucu (kuyruğa üstten bakılıyor)')+DK,'g08':G['g08']+DK.replace('Dikenler','Duvardaki çizimde kuyruğa üstten bakılıyor. Dikenler'),
'g20':G['g20'].replace('yarım çay bardağı','düz beyaz, kulplu bir kahve kupası')}
gp3=lambda S_,ek:f"Bana {len(S_)} ayrı görsel üret. Hepsi aynı belgesel filmin kareleri gibi dursun. Her birini ayrı dosya olarak ver, tek resimde birleştirme.\n\n{ORT}\n\n{ek}SAHNELER\n\n"+'\n\n'.join(f'{k}: {v}' for k,v in S_.items())
R=lambda s:s.replace('kemik_yan','<b class="ref">kemik_yan</b>').replace('kemik_alt','<b class="ref">kemik_alt</b>')
P=H[:H.index('<h1>')].replace(': promptlar</title>',': kemik düzeltmesi</title>')+'<h1>Library of Why 2: kemik düzeltmesi</h1><p>İki paket. Dosya adları g03, g07 diye gitsin, bitince hepsini tek seferde bana gönder.</p>'
for t,q,p in(('Paket 1: doğru kemikle 9 görsel','Ek: kemik_yan ve kemik_alt. İkisini de ekle.',gp3(B,KEM+'\n\n')),('Paket 2: 3 küçük düzeltme','Görsel ekleme.',gp3(O,''))):
    P+=f'<section><h2>{html.escape(t)}</h2><p>{R(q)}</p><details><summary>Promptu göster</summary><pre>{html.escape(p)}</pre></details><button>Kopyala</button></section>'
assert O['g20']!=G['g20'] and 'üstten' in O['g07']
open('Library_of_Why_2_Kemik_Duzeltme.html','w').write(P+js)
