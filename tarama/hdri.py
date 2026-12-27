# aday gökyüzlerinin küçük resimleri
import json,re,urllib.request as U,io
from PIL import Image,ImageDraw
g=lambda u:U.urlopen(U.Request(u,headers={'User-Agent':'why-videos'})).read()
J=json.loads(g('https://api.polyhaven.com/assets?t=hdris'));A=[k for k,v in J.items() if re.search(r'river|swamp|lake|jungle|tropic|pond|mangrove|wetland|creek|marsh|dam\b',k+' '+' '.join(v['tags']),re.I) and 'outdoor' in v['categories'] and not re.search('urban|bridge|street|snow|winter|pier',' '.join(v['tags']+v['categories']))]
A=sorted(A,key=lambda k:-J[k].get('download_count',0))[:24];S=Image.new('RGB',(1640,6*225));d=ImageDraw.Draw(S)
for i,k in enumerate(A):
    try:S.paste(Image.open(io.BytesIO(g(f'https://cdn.polyhaven.com/asset_img/thumbs/{k}.png?width=410&height=205'))).convert('RGB').resize((410,205)),(i%4*410,i//4*225+20))
    except Exception as e:print(k,e)
    d.text((i%4*410+4,i//4*225+2),k,fill=(255,255,0),font_size=15)
S.save('sonuc/hdri.jpg',quality=82)
