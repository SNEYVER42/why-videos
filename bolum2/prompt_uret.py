# 2. bölüm Gemini ve Flow promptları -> Library_of_Why_2_Promptlar.html, PROMPTLAR.md. Sahne adları sahneler.py ile aynı olmak zorunda (denetlenir).
import html,math,re
S={m[0]:(m[1],float(m[2]),m[3]) for m in re.findall(r'^\| ([fg]\d\d) \| (\S+) \| ([\d.]+) \| \w+ \| (.*?) \| .*\|$',open('SAHNELER.md').read(),re.M)}
ORT="""ORTAK KURALLAR
- Yatay 16:9, en yüksek çözünürlük.
- Gerçek belgesel fotoğrafı gibi: 35 mm kamera, doğal ışık, gerçek doku. 3D animasyon, plastik parlaklık, aşırı doygun renk yok. Bir sahnede "çizim" yazıyorsa yalnız o sahne çizim olur.
- Renkler: kum sarısı, toprak kahvesi, adaçayı yeşili, kiremit kırmızısı. Aydınlık ve net.
- Hiçbir insanın yüzü görünmesin: arkadan, uzaktan ya da yalnız elleri. Gerçek bir kişiye benzetme. Kadınlar sade ve kapalı giyimli olsun. Eller beş parmaklı ve düzgün.
- Sahnede istenen yazı dışında yazı, rakam, logo, filigran olmasın. İstenen yazı harfi harfine aynı olsun.
- Kan yok."""
REF=[('allo','Allosaurus referansı','Flow kliplerinde kullanılacak ana hayvan',f"""Bana tek bir fotoğraf üret: belgesel filmde ana karakter olacak yetişkin bir Allosaurus.

- Yandan tam boy duruyor, burnu sağa bakıyor, burnundan kuyruğunun ucuna kadar bütün gövdesi kadrajda. Gövdesi yere paralel, kuyruğu havada ve düz. Dik duran film canavarı gibi değil.
- Boyu yaklaşık dokuz metre. Güçlü arka bacaklar. Kısa ama kaslı kollar, her elde üç parmak ve kıvrık pençe, avuç içleri birbirine bakıyor. Her ayakta öne bakan üç parmak.
- Uzun ve dar kafa, gözlerinin hemen önünde iki küçük üçgen boynuz çıkıntısı, kehribar göz, ağzı kapalı.
- Derisi küçük pullu, tüysüz. Rengi: sırtı koyu kiremit kahvesi, yanlarında soluk ve düzensiz koyu şeritler, karnı kum rengi.
- Yer: kuru, tozlu, seyrek eğreltiotlu bir ova, uzakta kozalaklı ağaçlar. Çimen ve çiçek yok. Akşamüstü ışığı.
- Hayvan sağlıklı, yarası yok. Tek hayvan var.

{ORT}"""),
('stego','Stegosaurus referansı','Flow kliplerinde kullanılacak ikinci hayvan',f"""Bana tek bir fotoğraf üret: belgesel filmde ikinci karakter olacak yetişkin bir Stegosaurus.

- Yandan tam boy duruyor, başı sola bakıyor, burnundan kuyruğunun ucuna kadar bütün gövdesi kadrajda.
- Boyu yaklaşık yedi metre. Küçük, dar ve alçakta duran bir kafa. Kısa ön bacaklar, uzun arka bacaklar, kemerli sırt.
- Sırtında boynundan kuyruğuna kadar büyük, uçurtma biçimli kemik plakalar. Plakalar iki sıra hâlinde, çapraz ve sırayla dizili, karşılıklı çiftler değil.
- Kuyruğu yere değmiyor, havada. Kuyruğunun ucunda TAM DÖRT uzun diken var: iki sağda, iki solda. Dikenler yana ve biraz arkaya bakıyor, yukarı bakmıyor. Her biri yaklaşık bir metre.
- Derisi küçük pullu. Rengi: gövdesi gri yeşil, plakaları soluk pas kırmızısı, dikenleri açık boynuz rengi, uçları koyu.
- Yer: kuru, tozlu, eğreltiotlu bir ova, uzakta kozalaklı ağaçlar. Çimen ve çiçek yok. Akşamüstü ışığı.
- Tek hayvan var.

{ORT}"""),
('kemik','Yaralı kemik referansı','Gemini paketlerinde kemik hep aynı görünsün diye',f"""Bana tek bir fotoğraf üret: müzede çekilmiş bir fosil kemik.

- Allosaurus'un kalçasından aşağı uzanan kemik. Uzun, yassı bir çubuk gibi, yaklaşık 70 santim. Alt ucu öne ve arkaya doğru genişliyor, yandan bakınca bir çizmenin ayağına benziyor.
- O geniş alt uçta, kemiği alttan üste geçen TEK bir yuvarlak delik var. Alttaki ağzı daha geniş. Deliğin hemen yanında beyzbol topu büyüklüğünde, kenarları pürüzlü bir çukur var.
- Kemik koyu kahverengi, eski, ince çatlaklı, mat.
- Düz gri kumaş üstünde yatıyor, yandan yumuşak ışık alıyor. Alt ucu kameraya yakın, delik net görünüyor. Kemiğin tamamı kadrajda.
- El, etiket, cetvel yok.

{ORT}""")]
G={
'g01':"1999, Wyoming'de rüzgârlı, çıplak ve kurak bir tepe. Beyaz çadır, eski bir pikap. İki kişi diz çökmüş, topraktan çıkan büyük kemikleri fırçayla temizliyor, arkadan görünüyorlar. Geniş çekim, sabah ışığı.",
'g02':"Açık duran bilimsel bir derginin yakın çekimi. Sol sayfa bulanık yazılarla dolu, okunmuyor. Sağ sayfa tamamen boş, yalnız ince bir başlık çizgisi var. Üstten masa lambası ışığı.",
'g03':"Ekteki kemik görselindeki kemik büyük bir laboratuvar masasında. Üç araştırmacı masanın çevresinde eğilmiş bakıyor, yüzleri gölgede kalıyor. Birinin eldivenli parmağı deliği gösteriyor. Hafif üstten çekim.",
'g04':"Yakın çekim. Bir el, ucu aşağı bakan havucu gri kile bastırıp yeni çekmiş. Kilde üstü geniş, dibi dar, yuvarlak bir delik kalmış. Havuç deliğin hemen üstünde, ucunda biraz kil var.",
'g05':"Islak, kiremit kırmızısı bir kaya yüzeyi, tam üstten. Kayanın içinde yarı gömülü birkaç sivri fosil diş ve iki kıvrık fosil pençe duruyor. Alçaktan gelen ışık kabartıları belirginleştiriyor.",
'g06':"Bir çocuk odasının halısı, yere yakın çekim. Önde eski, boyası biraz aşınmış yeşil plastik bir Stegosaurus oyuncağı, sırtında plakalar, kuyruğunda dikenler. Arkada bulanık birkaç başka dinozor oyuncağı. Pencereden sıcak öğleden sonra ışığı. İnsan yok.",
'g07':"Üniversite amfisi, arka sıralardan çekim. Öğrenciler arkadan görünüyor. Öndeki yeşil kara tahtada tebeşirle çizilmiş dört dikenli bir kuyruk ucu, altında büyük harflerle yalnız şu yazı: THAGOMIZER",
'g08':"BU SAHNE ÇİZİM. Sulu boya ve kurşun kalemle yapılmış, tamamen özgün, sıcak renkli bir resim. Bir mağaranın içi, ortada ateş. Kürk giymiş bir mağara adamı taş duvara kömürle dört dikenli bir dinozor kuyruğu çizmiş, uzun bir sopayla onu gösteriyor. Önünde yerde oturan dört kişi onu izliyor, hepsi arkadan görünüyor. Bilinen hiçbir karikatürcünün tarzına benzemesin. Konuşma balonu ve yazı yok.",
'g09':"Müze vitrininin yakın çekimi. Önde küçük, krem rengi bir etiket, üstünde siyah harflerle yalnız şu sözcük: thagomizer. Etiketin arkasında bulanık, uzun bir fosil diken duruyor.",
'g10':"Kapanış saatinde boş bir doğa tarihi müzesi salonu. Yüksek pencerelerden akşam ışığı giriyor, büyük dinozor iskeletlerinin uzun gölgeleri cilalı zemine düşüyor. İnsan yok. Geniş çekim, alçaktan.",
'g11':"Gece, karanlık bir oturma odası. Eski tüplü televizyonun mavi ışığı boş koltuğa vuruyor. Ekranda yağmurlu bir sokakta fötr şapkalı bir dedektifin siyah silueti var. Bilinen hiçbir dizi ya da kişiye benzemiyor.",
'g12':"Karanlık odada bir masa, üstten çekim. Lamba ışığının altında açık bir dava dosyası: ekteki kemiğin siyah beyaz fotoğrafı, bir dinozor dikeninin karakalem çizimi, gümüş bir cetvel ve bunları birbirine bağlayan kırmızı ip. Okunan yazı yok.",
'g13':"Ekteki kemik görselindeki kemiğin alt ucu, siyah kadife üstünde, çok yakın çekim. Tek ışık yandan geliyor, delik derin ve karanlık. Kemiğin çatlakları tek tek görünüyor.",
'g14':"Utah çölünde güneş altında geniş, çıplak, düz bir kaya. Üstünde TAM YEDİ tane üç parmaklı büyük dinozor ayak izi tek sıra hâlinde uzaklaşıyor. Alçak güneş izlerin içine uzun gölge düşürüyor. Arkada kırmızı kaya duvarları. İnsan yok.",
'g15':"Sabah, bir Amerikan şehrinde kaldırım. Koyu takım elbiseli, elinde çanta olan bir adam hızlı adımlarla uzaklaşıyor, arkadan görünüyor, ceketinin eteği savruluyor. İleride durakta bekleyen bir otobüs var. Otobüste ve tabelalarda okunan yazı yok.",
'g16':"Müzede bir köşe. Önde pirinç bir levha, üstünde yalnız şu yazı: BIG AL. Arkadaki açık renk duvarda büyük, et yiyen bir dinozor iskeletinin keskin gölgesi var. İskeletin yalnız ayakları kadrajda.",
'g17':"Uzun bir ahşap masa, tam karşıdan. Solda ve sağda birbirine eş yükseklikte kitap ve kâğıt yığınları. Tam ortada, boşlukta, ekteki kemiğin tek bir fotoğrafı duruyor. Pencereden gri gün ışığı. Okunan yazı yok.",
'g18':"Karanlık müze salonunda büyük ve neredeyse boş bir cam vitrin. İçinde yalnız ekteki kemik duruyor, geri kalan bütün raflar boş. Vitrinin içinden yumuşak ışık yayılıyor. Geniş çekim.",
'g19':"Yeşil bir kara tahta, tam karşıdan. Solda tebeşirle çizilmiş düz ve sert bir dinozor kuyruğu, sağda kıvrılmış, esnek bir dinozor kuyruğu. İkisinin ucunda da dört diken var. Ortada tek bir büyük soru işareti. Başka yazı yok.",
'g20':"Gece bir çalışma odası. Masada açık dizüstü bilgisayar, ekranın ortasında yalnız şu yazı: 0 results. Klavyenin yanında yarım çay bardağı, bilim dergileri ve küçük bir Stegosaurus maketi. Pencerede gece ve şehir ışıkları. İnsan yok.",
'g21':"Karanlık müze deposunda uzun bir masa. Üstünde ekteki kemik, tam tepesinde sarkan tek bir lamba. Çevresi karanlık, raflar zor seçiliyor. Geniş çekim, kemik kadrajın ortasında küçük.",
'g22':"2014, büyük bir bilim kongresinin poster salonu. Sıra sıra panolarda renkli posterler asılı, yazıları okunmuyor. İnsanlar panoların arasında yürüyor, hepsi arkadan ya da uzaktan görünüyor. Önde, kadrajın ortasındaki posterde bir dinozor iskeletinin çizimi var ve önü boş.",
'g23':"Yağmurlu bir pencerenin önünde ahşap çalışma masası. Masada katlanmış büyük bir poster çıktısı, üstünde soru işaretleri çizilmiş bir not kâğıdı ve kurşun kalem. Camda yağmur damlaları, dışarıda bulanık çam ağaçları ve bir köprü. İnsan yok.",
'g24':"Karanlık odada ışıklı bir masa. Üstünde üç fosil kemiğin röntgen filmi yan yana. Mavi eldivenli iki el, bir filmin üstünde büyüteç tutuyor. Yakın çekim, yüz yok.",
'g25':"Eski bir üniversite binasında boş bir ofis. Tavana kadar kitap dolu raflar, pencerenin önünde arkası dönük boş bir koltuk, masada küçük bir et yiyen dinozor iskeleti maketi. Bulutlu gün ışığı. İnsan yok, okunan yazı yok.",
'g26':"BU SAHNE ÇİZİM. Açık bir eskiz defterinin fotoğrafı. Sayfada karakalemle çizilmiş uzun bir dinozor dikeni ve onun hemen altında, aynı genişlikte yuvarlak deliği olan bir kemik ucu var. İkisini kesik bir çizgi birleştiriyor. Defterin kenarında kurşun kalem ve silgi tozu. Yazı yok.",
'g27':"BU SAHNE ÇİZİM. Eski bir müzenin duvarındaki büyük, solmuş, çatlaklı bir yağlı boya duvar resmi, tamamen özgün. Solda koşarak saldıran büyük bir et yiyen dinozor, sağda ondan kaçan bir Stegosaurus. 1920'lerin renkleri: hardal, zeytin yeşili, kiremit. Resmin altında müzenin ahşap korkuluğu görünüyor. Kan yok, yazı yok.",
}
AL="the Allosaurus from the attached image 'allo'";ST="the Stegosaurus from the attached image 'stego'"
TOP="It limps on its right hind leg: it puts that foot down for only a moment and quickly shifts its weight to the left leg."
P="a dry dusty Late Jurassic plain with scattered ferns and distant conifer trees"
# ad: (görseller, sahne, eylem, kamera, ses)
F={
'f01':('allo',f"Extreme wide view of {P}, late afternoon sun low on the horizon. Very far away, small in the frame, {AL} walks alone from left to right.",f"The animal keeps walking slowly. {TOP} A little dust rises behind it.","Locked wide shot, almost no movement.","wind, very distant uneven heavy footsteps"),
'f02':('allo',f"Camera lies on the ground of {P}, looking slightly up. {AL} walks toward the camera, enormous from this low angle.","It walks calmly over the camera: one huge clawed foot lands beside the lens, then the pale belly passes above and covers the sky.","Still camera on the ground, small shake with each step.","deep heavy footsteps, dust, low breathing"),
'f03':('stego',f"Close view from behind of the tail end of {ST}, standing in floating golden dust on {P}.","The tail with its four long spikes swings slowly to the left and then slowly back to the right. The spikes point out to the sides the whole time.","Still camera, shallow depth of field, the four spikes sharp.","soft wind, low creak of heavy skin"),
'f04':('allo',f"A low ridge above {P} at sunrise, thin golden mist in the valley. {AL}, healthy, walks up from behind the ridge.","It reaches the top with firm even steps, stops, and slowly raises its head to look over the valley. It is not limping.","Slow gentle push in from the front side, whole animal in frame.","morning wind, distant small animal calls, heavy steps"),
'f05':('',"A dusty rodeo arena in Texas in bright afternoon light, wooden fences, an old wooden chute gate on the left. No people anywhere.","The gate swings open and a big brown longhorn bull with very wide horns bursts out, bucks twice and kicks up a large cloud of dust.","Low camera behind the fence, follows the bull smoothly.","gate slamming, hooves, dust, one snort of the bull"),
'f06':('allo',f"Very close ground level view of wet brown mud. Only the right hind foot and lower leg of {AL} are in the frame.","The three toed foot comes down weakly, slides a little sideways in the mud, then lifts again slowly and leaves a crooked smeared footprint that fills with water.","Still macro shot.","wet mud, slow heavy breath"),
'f07':('stego',f"Close side view of the small narrow head of {ST} among green ferns, soft morning light.","It bites off a fern leaf with its small beak and chews calmly.","Still close shot, shallow depth of field.","leaves tearing, quiet chewing, insects"),
'f08':('stego',f"Rear three quarter view of {ST} standing on {P}, clear daylight.","It lifts its tail a little higher, bends the end of the tail slowly to one side in a smooth curve, and holds it there.","Slow half circle around the tail, the four spikes always visible.","soft wind, low rumble from the animal"),
'f09':('',"Close view in a sunny rainforest canopy: a mossy branch and the long furry tail of a brown spider monkey. Only the tail and the lower back of the monkey are visible.","The tail curls slowly around the branch, twice, and grips it tightly.","Still close shot.","leaves, distant birds"),
'f10':('stego',f"First person view of a large predator, about three meters above the ground. The dark scaly top of its own snout is visible at the bottom of the frame. Ahead, between tall ferns, {ST} stands sideways about twenty meters away.","The view breathes slightly up and down and takes one slow step forward through the ferns.","First person view, slow and heavy.","slow deep breathing, one soft footstep, ferns brushing"),
'f11':('allo',f"Extreme close up of one amber eye of {AL}, scales around it very sharp, warm sunlight.","The vertical pupil slowly narrows and the eye turns slightly to follow something. It blinks once.","Still macro shot.","very quiet slow breathing"),
'f12':('stego',f"{ST} in full side view, walking from right to left through low ferns in soft daylight.","It walks calmly with its small head low to the ground and its tail held off the ground. It does not look up.","Smooth sideways movement at the same speed, whole animal in frame.","slow heavy steps, ferns, insects"),
'f13':('stego',f"Low back lit view along the back of {ST}, the setting sun directly behind its large kite shaped plates.","The animal breathes slowly, the plates rise and fall a little and sunbeams move between them.","Very slow slide along the row of plates.","wind, slow breath"),
'f14':('stego',f"First person view of a large predator about three meters above the ground, the dark scaly top of its own snout at the bottom of the frame. {ST} stands close, seen from the rear side.","The view moves slowly in a curve along the side of the Stegosaurus, from its hips toward its shoulders and neck. The tail stays visible at the right edge at first.","First person view, slow and careful, no fast turns.","quiet heavy steps, slow breathing"),
'f15':('stego',f"First person view very close to the side of the neck and shoulder of {ST}, sunlight on grey green scales.","The view moves closer until the neck fills almost the whole frame. The tail is not visible anymore.","Slow push in.","one held breath, wind stops"),
'f16':('stego',f"First person view close to the shoulder of {ST}. Bright dusty light.","A large blurred shape moves fast through the lower right corner of the frame, then the view shakes hard once and tilts, and thick dust covers everything. No contact is visible.","First person view, one strong shake.","one short rush of air, one dull heavy thud, dust"),
'f17':('',"Wide view of a line of tall Jurassic conifer trees across a dry plain in daylight. Many small pterosaurs sit in the treetops.","All of them take off at the same moment and spread across the pale sky.","Locked wide shot.","sudden wing beats, a few sharp calls, then silence"),
'f18':('allo',f"Close low view of the right hind leg of {AL} on dry dusty ground, from the hip down.","The leg takes weight, trembles, gives way a little, and the foot is quickly lifted off the ground again.","Still close shot.","one unsteady step, dust, a low short growl"),
'f19':('allo, stego',f"Rear view on {P} in warm afternoon light. In the left foreground {ST} stands still, large and out of focus. In the middle distance {AL} is walking away from the camera.",f"The Allosaurus goes farther away and does not look back. {TOP} The Stegosaurus only turns its head slightly after it.","Still camera, focus on the Allosaurus.","wind, uneven footsteps getting quieter"),
'f20':('allo',f"Blue dusk on {P}. {AL} rests on its belly on the ground, head raised slightly, seen from the front side.","It breathes slowly and heavily, then lowers its chin onto the ground and half closes its eyes.","Very slow push in, animal clearly visible.","slow heavy breathing, night insects"),
'f21':('allo',f"Wide view of {P} in bright daylight. {AL} stands on the left. On the right a small herd of eight slim two legged plant eating dinosaurs, each about as tall as a man.","The herd runs away to the right in a cloud of dust. The Allosaurus takes one step after them, stops and stays where it is.","Still wide shot.","many light fast feet, dust, one heavy step"),
'f22':('allo',f"Very low view over cracked dry ground in hot midday light. In the foreground the head of {AL} hangs low, seen from behind and to the side. Far ahead a thin strip of shining water with heat shimmer.","It takes two slow unsteady steps toward the water, its head stays low.","Slow follow just above the ground.","hot wind, dragging steps, tired breathing"),
'f23':('allo',f"Foggy early morning at the edge of dense fern bushes. {AL}, healthy and calm, walks along the bushes from left to right.","It walks relaxed with even steps, looks ahead, and passes the bushes without stopping.","Smooth sideways movement, soft light but the animal clearly visible.","soft steps on wet ground, drops falling from leaves"),
'f24':('stego',f"View through dark green fern leaves. Behind them one eye and part of the small head of {ST}, and farther back its tail.","The eye opens wider and turns toward the camera, and behind it the spiked tail rises slowly.","Slow small push in through the leaves.","leaves, one short sharp breath through the nose"),
'f25':('',"A dry cracked river bed between low sandy banks in pale hot light. A young slim Allosaurus, about seven meters long, yellowish brown with dark spots, clearly thinner than an adult, walks alone in side view.","It walks slowly, stops, lowers its head to sniff the dry ground, and walks on.","Smooth slow side follow, whole animal in frame.","dry cracking ground, wind"),
'f26':('',"Night rain on an open plain, seen from the side. A large dark grey green Allosaurus walks through shallow puddles, wet skin shining.","It walks on with a slight limp on its left hind leg. A lightning flash far behind lights up the whole animal for a moment.","Low camera, slow side follow, animal clearly visible.","steady rain, puddles, one distant thunder"),
'f27':('',"Wide low view of a green river plain. A herd of five gigantic long necked sauropods, each more than twenty meters long, walks past trees that look small beside them.","They walk slowly from right to left, legs like columns, the ground shakes and dust falls from the ferns in the foreground.","Still low camera, light shake with every step.","very deep slow footsteps, low long calls"),
'f28':('',"High wide view of a dry plain in evening light. A dead gigantic long necked sauropod lies on its side far away, clean and intact, like a small grey hill. No wounds, no blood.","Several pterosaurs circle slowly above it, two of them glide down and land on its back.","Very slow flight closer, staying far away.","wind, distant pterosaur calls"),
'f29':('',"Two adult Allosaurus with different colors, one reddish brown, one dark grey, stand face to face on both sides of the large grey back of a dead sauropod that is only partly visible in the foreground. No blood.","They lower their heads, stretch their necks toward each other and growl. The grey one takes one step back.","Still camera at eye level of the animals.","two deep growls, heavy step"),
'f30':('allo, stego',f"Wide side view on {P}. {AL}, healthy, on the left. {ST} about thirty meters away on the right, its spiked tail toward the Allosaurus.","The Allosaurus stops, looks at the Stegosaurus for a moment, then turns and walks away to the left. The Stegosaurus stays in its place.","Still wide shot, both animals fully in frame.","wind, slow steps"),
'f31':('allo, stego',f"{AL} on the left and {ST} on the right stand very close to each other on {P}, side view, golden back light, thick dust between them. They do not touch.","Both stand completely still and tense. Only the dust drifts, the chest of the Allosaurus rises and falls, and the tail of the Stegosaurus slowly lifts.","Very slow push in toward the narrow space between them.","wind, two different slow breaths, nothing else"),
'f32':('',"The green bank of a wide shallow river in clear morning light. A strong adult Allosaurus with sandy yellow skin and dark brown bands stands at the water. Its tail has one old healed bend near the middle.","It drinks, raises its head with water dripping from it, then walks away strongly, and the bent tail swings from side to side.","Slow side follow, the tail clearly visible.","water, drops, firm steps"),
'f33':('',"Wide view from far away in soft evening light. A dead Stegosaurus lies on its side in the ferns, intact and clean. An olive colored Allosaurus stands beside its neck. No blood, no wounds visible.","The Allosaurus takes the edge of one neck plate carefully between its front teeth and pulls twice, the plate moves a little.","Still far shot with a long lens.","wind, dull scraping sound"),
'f34':('stego',f"{ST} stands with its rear toward a thick dead grey tree trunk on {P}.","It swings its tail sideways once with full force against the trunk. The spikes hit the wood, bark and splinters fly, and the trunk shakes.","Still camera from the side, whole tail in frame.","rush of air, one loud wooden crack, splinters falling"),
'f35':('',"A coastal forest of ferns and conifers in Late Jurassic Africa, humid bright light, the sea visible behind the trees. A Kentrosaurus, four and a half meters long, brown with cream stripes, small plates on the neck and front back, long pairs of spikes on the rear back and tail, and one long spike on each shoulder.","It walks through the ferns from right to left, stops and swings its spiked tail once slowly in a wide arc.","Smooth side view, whole animal in frame.","distant waves, ferns, insects"),
'f36':('allo',f"Wide view on {P} at late afternoon, from the side of a long line of three toed footprints. {AL} is on the right, walking away.",f"The animal walks out toward the right edge. {TOP} At the same time the camera turns slowly left, away from the animal, along the footprints, until only the empty plain with the prints is visible.","One slow smooth pan from right to left.","wind, uneven steps fading away"),
'f37':('',"Close low view of old three toed footprints in dry fine sand leading toward a distant dark tree line, low evening sun, no animals.","Wind blows fine sand across the prints and they slowly disappear.","Very slow forward glide above the ground.","soft wind, moving sand"),
'f38':('',"An old Stegosaurus with scarred dark grey skin and faded brown plates stands alone on a hill at sunset, seen from behind and to the side. Its tail end has only three long spikes and one short broken stump.","It lowers its tail slowly and looks out over the valley, breathing calmly.","Slow half circle, the broken stump clearly visible.","evening wind, one long breath"),
'f39':('',"Present day. A snowy meadow in Yellowstone in clear cold morning light. A large American bison stands sideways about ten meters away, snow on its head and shoulders, steam from its nose.","It stops eating, raises its heavy head slowly and looks straight into the camera. It does not move closer.","Still camera, long lens.","quiet cold wind, one strong breath through the nose"),
'f40':('stego',f"Evening light at the edge of dark fern bushes. {ST} comes out of the bushes toward the right.","It takes two steps, stops, turns its head toward the camera, and its spiked tail rises slowly behind it.","Still camera, whole animal in frame.","ferns, two heavy steps, then silence"),
}
SIF="""STYLE LOCK: Photorealistic nature documentary footage, natural light, dry earthy colors, clear details, sharp eyes. The animal is bright and easy to see. No dark image, no animation look, no added glow, no blood.
ANIMAL LOCK: Each animal keeps its exact shape, size, color, legs, plates and spikes. Dinosaurs hold the body level and the tail off the ground. A Stegosaurus tail has four spikes unless stated otherwise. The tail spikes always point out to the sides and slightly backward, level with the ground, never up to the sky. Real weight, real muscles, smooth natural movement, no sliding, no teleporting, no melting.
PLANTS: Only ferns, cycads and conifers in prehistoric scenes. No grass, no flowers.
CAMERA RULE: One continuous take. No cuts, no zoom jumps.
SCENE LOCK: Nothing new appears except what is described. No text, no logos, no people.
SOUND RULE: Only the natural sounds listed. No voices, no music."""
SIF2=SIF.replace("PLANTS: Only ferns, cycads and conifers in prehistoric scenes. No grass, no flowers.\n","")
assert set(F)|set(G)==set(S),(set(S)^(set(F)|set(G)))
sure=lambda s:max(4,math.ceil(s+.5)) # Flow en az 4 sn; yarım saniye kesme payı
def fp(k):
    r,a,b,c,d=F[k];sn=sure(S[k][1]);assert sn<=10
    ref=''.join(f"REFERENCE: Use the attached image '{x}' as the exact look of the {dict(allo='Allosaurus',stego='Stegosaurus')[x]}. Take only the animal from it, not the background.\n" for x in r.split(', ') if x)
    return f"DURATION: {sn} seconds. FORMAT: horizontal 16:9.\n{ref}SCENE: {a[0].upper()+a[1:]}\nACTION: {b}\nCAMERA: {c}\nSOUND LIST: {d}.\n{SIF2 if k in('f05','f09','f39') else SIF}"
def gp(ks):return f"Bana {len(ks)} ayrı görsel üret. Hepsi aynı belgesel filmin kareleri gibi dursun. Her birini ayrı dosya olarak ver, tek resimde birleştirme."+(" Ekteki 'kemik' görselindeki kemik, istenen sahnelerde aynen kullanılsın: aynı biçim, aynı renk, aynı tek delik.")+f"\n\n{ORT}\n\nSAHNELER\n\n"+'\n\n'.join(f'{k}: {G[k]}' for k in ks)
gk=sorted(G);A=[('1. Adım: üç referans görseli','Gemini uygulamasında her birini ayrı üret. Dosya adları: allo, stego, kemik. Beğenene kadar yenile, sonraki her şey bunlara bağlı. Bana gönder, kontrol edeyim.',[(f'{a}: {t}',n,p) for a,t,n,p in REF])]
A.append(('2. Adım: 27 Gemini görseli','Üç paket. Her pakete "kemik" görselini ekle. Dosya adları g01, g02 diye gitsin.',[(f'Paket {i+1}: {gk[i*9]}–{gk[i*9+8]}','Ek: kemik görseli',gp(gk[i*9:i*9+9])) for i in range(3)]))
A.append(('3. Adım: 40 Flow klibi','16:9. Önce 360p, tutarsa 1080p. Yanında yazan referans görselini ekle, "görsel yok" yazanda yalnız promptu yapıştır. Dosya adları f01, f02 diye gitsin. Önce f02, f08, f12 ve f19 dene: hayvanlar bunlarda tutuyorsa kalanı üret.',[(f'{k}: {S[k][2]}',f"{sure(S[k][1])} sn, filmde {S[k][0]}, "+(f'ek: {F[k][0]}' if F[k][0] else 'görsel yok'),fp(k)) for k in sorted(F)]))
K='/home/claude/ortak-hafiza/sohbetler/ekler/library-of-why/Library_of_Why_Flow_2.html'
import os
e=open(K if os.path.exists(K) else 'Library_of_Why_2_Promptlar.html').read();stil=e[e.index('<style>'):e.index('</style>')+8];js=e[e.rindex('<script>'):]
if 'details' not in stil:stil=stil.replace('</style>','details{margin:0 0 12px}summary{cursor:pointer}.ref{color:#d00000;font-weight:700;font-size:1.15em}</style>')
js=js.replace('b.previousElementSibling,',"b.parentElement.querySelector('pre'),")
# kopyalanan düğme kırmızı kalır, sayfa yeniden açılınca da (tarayıcı izin verirse)
js=js.replace("b.textContent='Kopyalandı';setTimeout(()=>b.textContent='Kopyala',1500)","isaret(b);try{localStorage.setItem(ad(b),1)}catch(e){}")
if 'isaret=' not in js:js=js.replace('<script>',"<script>const ad=b=>document.title+b.parentElement.querySelector('h2').textContent,isaret=b=>{b.textContent='Kopyalandı';b.style.background='#c00000'};document.querySelectorAll('button').forEach(b=>{try{if(localStorage.getItem(ad(b)))isaret(b)}catch(e){}});")
kir=lambda x,d=r'\b(allo|stego|kemik)\b':re.sub(d,r'<b class="ref">\1</b>',html.escape(x)) # referans görsel adları kırmızı
H='<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Library of Why 2: promptlar</title>'+stil+'<h1>Library of Why 2: promptlar</h1>';M='# Library of Why 2: promptlar\n'
for b,n,L in A:
    H+=f'<h2>{html.escape(b)}</h2><p>{kir(n)}</p>';M+=f'\n# {b}\n\n{n}\n'
    for t,q,p in L:H+=f'<section><h2>{kir(t,'^(allo|stego|kemik)(?=:)')}</h2><p>{kir(q)}</p><details><summary>Promptu göster</summary><pre>{html.escape(p)}</pre></details><button>Kopyala</button></section>';M+=f'\n## {t}\n\n{q}\n\n```\n{p}\n```\n'
open('Library_of_Why_2_Promptlar.html','w').write(H+js);open('PROMPTLAR.md','w').write(M)
# yalnız Flow sayfası: önce dört deneme klibi, sonra kalanlar
D4=['f02','f08','f12','f19'];FL={t[:3]:(t,q,p) for t,q,p in A[2][2]};assert len(FL)==40
X=H[:H.index('<h1>')].replace(': promptlar</title>',': Flow</title>')+'<h1>Library of Why 2: Flow klipleri</h1><p>'+kir('Kırmızı yazan görseli zipten al, Flow klibine ekle. "görsel yok" yazanda yalnız promptu yapıştır. Yatay 16:9. Süre başlığın altında yazıyor.')+'</p>'
X+='<p>Önce <b>f02, f08, f12, f19</b> kliplerini 360p dene, yanlarında ÖNCE DENE yazıyor.</p>'
sira=[]
for r,b in(('allo','allo'),('stego','stego'),('allo, stego','allo ve stego'),('','görsel yok')): # referansa göre, içinde kısadan uzuna
    ks=sorted((k for k in F if F[k][0]==r),key=lambda k:(sure(S[k][1]),k));sira+=ks
    X+=f'<h2 style="margin-top:34px;font-size:22px">{kir(b)}: {len(ks)} klip</h2>'
    for k in ks:
        t,q,p=FL[k];X+=f'<section><h2>{html.escape(t)}{" · ÖNCE DENE" if k in D4 else ""}</h2><p><b>{sure(S[k][1])} saniye</b>, {kir(q.split(", ",1)[1])}</p><details><summary>Promptu göster</summary><pre>{html.escape(p)}</pre></details><button>Kopyala</button></section>'
assert sorted(sira)==sorted(F)
open('Library_of_Why_2_Flow.html','w').write(X+js)
print(len(F),'klip, toplam',sum(sure(S[k][1]) for k in F),'sn;',len(G),'görsel;',sum(1 for k in F if F[k][0]),'referanslı klip; en uzun',max(len(fp(k)) for k in F))
print(js[:600])
