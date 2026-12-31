# 3. Gemini raporundan sonra: 2 Flow klibi ve 1 görsel -> Library_of_Why_2_Son_Uc.html
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from prompt_uret import *
F.update({
'f01':('allo',f"Wide side view on {P}, low late afternoon sun. {AL} walks from left to right, whole body in the frame from the snout to the tip of the tail, about half as wide as the frame, all of both hind legs and both feet clearly visible. It is the only animal.","It limps badly on its right hind leg. That foot touches the ground only for a moment, the hip sinks, the head dips, and it quickly steps over onto the strong left leg. The left steps are long and slow, the right steps are short and fast. Every step is uneven. It never runs.","Slow side follow at the same speed, constant distance, eye level.","wind, uneven heavy footsteps: one heavy, one light"),
'f03':('stego',f"View from directly behind {ST} on {P}, light dust in the air. The tail points toward the camera and fills the middle of the frame. Near its tip there are exactly four spikes: one pair on the left side, one pair on the right side. They point out to the sides, level with the ground. The tail tip itself is bare, there is no fifth spike and no spike on top.","Only the tail moves: it swings slowly from the left to the right once. The body and legs stand still.","Locked shot, no camera movement.","soft wind, one low rumble from the animal")})
Q29=f"""Bana tek bir görsel üret. Belgesel filmin bir karesi gibi dursun.

SAHNE: Utah'ta bir dinozor taş ocağı, gündüz. Kazılmış gri kahverengi kil taşı zeminin içinde yüzlerce koyu renkli dinozor kemiği karmakarışık yatıyor. Kemiklerin çoğu yarı yarıya taşa gömülü, yalnız üst yarıları görünüyor: omurlar, kaburgalar, uzun bacak kemikleri, düz kalça kemikleri, pençeler. Hepsi farklı biçimde ve boyda, hiçbiri birbirinin kopyası değil. Öne yakın bir köşede küçük bir fırça ve bir keski duruyor. Yukarıdan eğik bakış, geniş çekim. Yandan gelen güneş kemiklerin kenarlarına kısa gölge düşürüyor. İnsan yok, bütün iskelet yok, kafatası yok.

{ORT}"""
P5=H[:H.index('<h1>')].replace(': promptlar</title>',': son üç</title>')+'<h1>Library of Why 2: son üç parça</h1><p>Dosya adları f01, f03, g29. Üçünü birlikte gönder.</p>'
for k,t,s,p in(('f01','Açılış: topallayan Allosaurus','Flow, <b>8 saniye</b>, '+kir('ek: allo')+'. Topallama açıkça görünmeli.',fp('f01')),('f03','Stegosaurus kuyruğu, arkadan','Flow, <b>4 saniye</b>, '+kir('ek: stego')+'. Dikenleri say: tam 4 olmalı.',fp('f03')),('g29','Kemik dolu taş ocağı','Gemini görseli, ek yok.',Q29)):
    P5+=f'<section><h2>{k}: {html.escape(t)}</h2><p>{s}</p><details><summary>Promptu göster</summary><pre>{html.escape(p)}</pre></details><button>Kopyala</button></section>'
open('Library_of_Why_2_Son_Uc.html','w').write(P5+js)
print(fp('f01'),'\n\n',fp('f03')[:400],P5.count('<button>'))
