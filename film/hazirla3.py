# Dünya haritası verisi: NASA Blue Marble (kamu malı), Terrain Tiles yükseklik (Mapzen/AWS), Natural Earth nehirleri (kamu malı) → varlik3/
import io,json,math,os,urllib.request as U,numpy as np
from concurrent.futures import ThreadPoolExecutor as TP
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import map_coordinates as mc,gaussian_filter as gf
Image.MAX_IMAGE_PIXELS=None;os.makedirs('varlik3',exist_ok=True)
def al(u,n=4):
    for i in range(n):
        try:return U.urlopen(U.Request(u,headers={'User-Agent':'why-videos'}),timeout=300).read()
        except Exception as e:h=e
    raise RuntimeError(f'{u}: {h}')
def renk():
    N='world.topo.bathy.200407.3x%s.jpg'
    for o in('21600x10800','5400x2700'):
        for k in('https://eoimages.gsfc.nasa.gov/images/imagerecords/73000/73751/','https://assets.science.nasa.gov/content/dam/science/esd/eo/images/bmng/bmng-topography-bathymetry/july/'):
            try:b=al(k+N%o,2);print('RENK',k+N%o,len(b));return Image.open(io.BytesIO(b)).convert('RGB')
            except Exception as e:print('YOK',e)
    raise SystemExit('Blue Marble alınamadı')
def yuk(z,x0,x1,y0,y1): # karo aralığı → metre
    A=np.zeros(((y1-y0)*256,(x1-x0)*256),np.float32)
    def f(q):x,y=q;a=np.asarray(Image.open(io.BytesIO(al(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'))).convert('RGB'),np.float32);A[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
    with TP(12) as p:list(p.map(f,[(x,y) for x in range(x0,x1) for y in range(y0,y1)]))
    return A
def ornek(A,z,x0,y0,lo,la):n=256*2**z;s=np.sin(np.radians(np.clip(la,-85,85)));return mc(A,[(.5-np.log((1+s)/(1-s))/(4*math.pi))*n-y0*256-.5,(lo+180)/360*n-x0*256-.5],order=1,mode='nearest')
LO,LA=(-87.,-61.),(-15.,12.);D=180 # yama: derece başına nokta
I=renk();w,h=I.size;I.resize((8192,4096),Image.LANCZOS).save('varlik3/dunya.jpg',quality=93)
G=yuk(4,0,16,0,16);lo,la=np.meshgrid(-180+(np.arange(2880)+.5)/8,90-(np.arange(1440)+.5)/8);np.save('varlik3/dunya_h.npy',ornek(G,4,0,0,lo,la).astype(np.int16))
z=8;n=2**z;tx=lambda o:int((o+180)/360*n);ty=lambda a:int((.5-math.log((1+math.sin(math.radians(a)))/(1-math.sin(math.radians(a))))/(4*math.pi))*n);x0,x1,y0,y1=tx(LO[0]),tx(LO[1])+1,ty(LA[1]),ty(LA[0])+1;P=yuk(z,x0,x1,y0,y1)
nx,ny=int((LO[1]-LO[0])*D),int((LA[1]-LA[0])*D);lo,la=np.meshgrid(LO[0]+(np.arange(nx)+.5)/D,LA[1]-(np.arange(ny)+.5)/D);H=ornek(P,z,x0,y0,lo,la);np.save('varlik3/yama_h.npy',H.astype(np.int16))
k=w/360;C=np.asarray(I.crop((int((LO[0]+180)*k),int((90-LA[1])*k),int((LO[1]+180)*k),int((90-LA[0])*k))).resize((nx,ny),Image.BICUBIC),np.float32)/255
gy,gx=np.gradient(gf(H,.7));gol=np.clip(1+(-gx*.8+gy*.8)/420.,.55,1.45) # ince arazi gölgesi: uydu resmini keskinleştirir
r=np.random.RandomState(3);nz=gf(r.normal(0,1,(ny,nx)),1.2)*3+gf(r.normal(0,1,(ny,nx)),5)*9;C*=(gol*(1+.05*np.clip(nz,-2,2)))[...,None]
M=Image.new('L',(nx,ny));d=ImageDraw.Draw(M);S=0
for ad in('ne_10m_rivers_lake_centerlines',):
    for q in json.loads(al(f'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/{ad}.geojson'))['features']:
        g=q['geometry']
        if not g:continue
        gn=q['properties'].get('strokeweig') or .3
        for L in(g['coordinates'] if g['type']=='MultiLineString' else [g['coordinates']]):
            if any(LO[0]-2<a[0]<LO[1]+2 and LA[0]-2<a[1]<LA[1]+2 for a in L):d.line([((a[0]-LO[0])*D,(LA[1]-a[1])*D) for a in L],fill=255,width=max(3,int(gn*11)),joint='curve');S+=1
m=np.asarray(M.filter(ImageFilter.GaussianBlur(1.1)),np.float32)[...,None]/255*.85;C=C*(1-m)+np.array([.20,.19,.13])*m;Image.fromarray((C.clip(0,1)*255).astype(np.uint8)).save('varlik3/yama.jpg',quality=94);print('HAZIR nehir',S,H.min(),H.max(),C.shape,I.size)
