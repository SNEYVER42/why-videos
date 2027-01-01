# Sahneleri çizer. python3 ciz.py <ad> <kareler> <ölçek%> <örnek>; kareler: "o" (kontrol için 3 kare), "2.8,4" (saniye) ya da "i/n" (n parçanın i.si). "kur": çizmeden bütün sahneleri kurup denetler.
import sys,os,time
from sahne2 import *
import sahne2,kit
if any(x[0]=="h" for a in sys.argv[1:] for x in [a] if x[1:].isdigit()):import harita # veri indirir
def ac(ad,ol,orn):
    for L in(DYN,HAR,KAM,ZAMAN,HER,YZ,ALT):L.clear()
    kur(ol,orn);F[ad]();assert len(KAM)==1,ad
def kare(i):
    for f in HER:f(i/FPS)
if __name__=='__main__':
    a=sys.argv
    if a[1]=='kur':
        from ortak import hazir
        kotu=0
        for ad in (a[2:] or sorted(F)):
            z=time.time()
            try:
                ac(ad,20,1);n=round(SURE[ad]*FPS);im=Image.new('RGB',(480,270))
                for i in(0,n//2,n-1):
                    kare(i);hazir(i);bpy.context.view_layer.update();d=ImageDraw.Draw(Image.new('RGBA',(480,270)));[f(d,i/FPS,480,270) for f in YZ]
                print(ad,'tamam',round(time.time()-z,1),flush=True)
            except BaseException as e:
                import traceback;kotu+=1;print(ad,'HATA',repr(e)[:200],traceback.extract_tb(e.__traceback__)[-1][:2],flush=True)
        print('hatalı',kotu,'sahne',len(F));sys.exit(kotu>0)
    ad,kr,ol,orn=a[1],a[2],int(a[3]),int(a[4]);ac(ad,ol,orn);n=round(SURE[ad]*FPS);os.makedirs(f'bl/{ad}',exist_ok=True)
    if kr=='o':L=[int(n*u) for u in(.12,.55,.93)]
    elif '/' in kr:i,p=map(int,kr.split('/'));L=range(n*i//p,n*(i+1)//p)
    else:L=[min(n-1,int(float(x)*FPS)) for x in kr.split(',')]
    for i in L:
        if os.path.exists(f'bl/{ad}/{i:04d}.png.ok'):continue
        kare(i);ciz(i,f'bl/{ad}');ustyaz(f'bl/{ad}/{i:04d}.png',i/FPS);open(f'bl/{ad}/{i:04d}.png.ok','w').close()
