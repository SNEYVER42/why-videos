# 3. düzeltme: 3 Flow klibi -> Library_of_Why_2_Flow_Duzeltme_3.html
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from prompt_uret import *
D3={
'f32':('allo',"The bank of a wide shallow river in clear morning light. An Allosaurus stands at the water in side view, facing left, the whole animal in the frame from the snout to the tip of the tail. It has exactly the same body and head as in the attached image: two small horns directly in front of the eyes, a smooth flat snout with no horn on the nose, a smooth back without spikes. Only its skin color is different: sandy yellow with dark brown bands. In the middle of the tail there is one small old scar: a closed pale dent in the skin, dry and smooth. No open wound, no pink or red color.","It drinks, raises its head with water dripping from it, then takes two strong steps to the left along the bank.","Still wide side view, the whole tail stays in the frame.","water, drops, firm steps"),
'f33':('allo',"Side view from far away in soft evening light. The big body of a dead Stegosaurus lies on the ground behind thick ferns. Only its back with the row of large plates is visible above the ferns; its head, neck, legs and tail are completely hidden behind the ferns. The Allosaurus from the attached image stands beside it on the right, whole body in the frame.","The Allosaurus lowers its head, closes its front teeth on the outer edge of one plate and tugs twice with short pulls of its own neck. Then it lets go and lifts its head. The dead body lies as still as a rock the whole time: it does not move, rise, breathe or change its shape, and every plate stays in its place.","Still shot with a long lens.","wind, dull scraping sound"),
}
PF38="""DURATION: 5 seconds. FORMAT: horizontal 16:9.
START FRAME: Use the attached image 'stego_kirik' as the exact first frame. Keep everything in it: the tail, the plates, the light, the ground.
SCENE: Close view of the tail of an old Stegosaurus in warm evening light. The tail carries three long whole spikes and one spike that is snapped off near its base, only a short rough stump is left.
ACTION: The body stands still. The tail sinks a little, slowly and tiredly, and rests there. The broken stump stays a short stump for the whole clip, it does not grow, and no new spike appears.
CAMERA: Very slow smooth push in toward the broken stump. One continuous take.
SOUND LIST: evening wind, one long tired breath.
STYLE LOCK: Photorealistic nature documentary footage, dry earthy colors, clear details. Real weight, smooth natural movement, no melting, no sliding. No blood, no text, no people, no other animal. No voices, no music."""
F.update(D3)
P3=H[:H.index('<h1>')].replace(': promptlar</title>',': Flow düzeltme 3</title>')+'<h1>Library of Why 2: Flow düzeltme 3</h1><p>Yalnız bu 3 klip kaldı.</p>'
kirik=lambda x:x.replace('stego_kirik','<b class="ref">stego_kirik</b>')
for k,a,p in(('f38',kirik('stego_kirik görselini BAŞLANGIÇ KARESİ olarak ver'),PF38),('f32',kir('ek: allo'),fp('f32')),('f33',kir('ek: allo'),fp('f33'))):
    P3+=f'<section><h2>{html.escape(k+": "+S[k][2])}</h2><p><b>{sure(S[k][1])} saniye</b>, {a}</p><details><summary>Promptu göster</summary><pre>{html.escape(p)}</pre></details><button>Kopyala</button></section>'
open('Library_of_Why_2_Flow_Duzeltme_3.html','w').write(P3+js)
print({k:sure(S[k][1]) for k in('f32','f33','f38')},P3.count('<button>'))
