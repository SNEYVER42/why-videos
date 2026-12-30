# 2. düzeltme: 14 Flow klibi -> Library_of_Why_2_Flow_Duzeltme_2.html (tarifler prompt_uret.py D2)
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from prompt_uret import *
P2=H[:H.index('<h1>')].replace(': promptlar</title>',': Flow düzeltme 2</title>')+'<h1>Library of Why 2: Flow düzeltme 2</h1><p>'+kir('Yalnız bu 14 klip yeniden üretilecek. Kırmızı yazan görseli zipten ekle.')+'</p>'
n=0
for r,b in(('allo','allo'),('stego','stego'),('allo, stego','allo ve stego'),('','görsel yok')):
    ks=sorted((k for k in D2 if F[k][0]==r),key=lambda k:(sure(S[k][1]),k));n+=len(ks)
    P2+=f'<h2 style="margin-top:34px;font-size:22px">{kir(b)}: {len(ks)} klip</h2>'
    for k in ks:P2+=f'<section><h2>{html.escape(k+": "+S[k][2])}</h2><p><b>{sure(S[k][1])} saniye</b>, {kir("ek: "+r if r else "görsel yok")}</p><details><summary>Promptu göster</summary><pre>{html.escape(fp(k))}</pre></details><button>Kopyala</button></section>'
assert n==14
open('Library_of_Why_2_Flow_Duzeltme_2.html','w').write(P2+js)
print(n,'klip',sum(sure(S[k][1]) for k in D2),'sn;',[(k,sure(S[k][1])) for k in D2])
