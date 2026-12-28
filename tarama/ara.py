# Objaverse (Sketchfab arşivi) içinde ticari kullanıma açık hayvan modeli arar, en iyilerini indirir, tek görselde gösterir
import gzip,json,re,urllib.request as U,os,sys,math
from concurrent.futures import ThreadPoolExecutor as TP
K='https://huggingface.co/datasets/allenai/objaverse/resolve/main/'
GR={'kus':(r'terror.?bird|phorusrhac|titanis|kelenken|andalgalornis|paraphysornis|gastornis|diatryma|brontornis|dromornis|seriema|cassowary|\bemu\b|ostrich|\brhea\b|secretary.?bird',22),'balik':(r'catfish|pacu|piranha|arapaima|tilapia|\bcarp\b|\bperch\b|\bbass\b.*fish|lungfish',12),'omur':(r'(?=.*(croc|gator|caiman))(?=.*(vertebra|sacr|pelvis|ilium|skeleton))',8)}
YOK=r'ninja|lego|toy|origami|cartoon|low.?poly|lowpoly|voxel|minecraft|chibi|cute|statue|figurine|carv|pot\b|vase|ring|necklace|logo|print|puzzle|stl|bank|slide|plush|robot|mask|head\b|tmnt|pokemon|squirtle|sword|bag|boot|shoe|teddy|gummy|polar|panda|tank|elephant seal|trunk only'
def al(u,n=4):
    for i in range(n):
        try:return U.urlopen(U.Request(u,headers={'User-Agent':'why-videos'}),timeout=180).read()
        except Exception as e:h=e
    print('INDIRILEMEDI',u,h);return b''
def meta(i):
    b=al(K+f'metadata/{i//1000:03d}-{i%1000:03d}.json.gz');out=[]
    if not b:return out
    for uid,m in json.loads(gzip.decompress(b)).items():
        if m.get('license') not in('by','cc0'):continue
        ad=(m.get('name')or'')+' '+' '.join(t['name'] for t in m.get('tags',[]))
        for g,(r,_) in GR.items():
            if re.search(r,m.get('name')or'',re.I) and not re.search(YOK,ad,re.I):
                out.append(dict(g=g,uid=uid,ad=m['name'],lis=m['license'],kim=m['user']['username'],url=m.get('viewerUrl'),yuz=m.get('faceCount')or 0,anim=m.get('animationCount')or 0,beg=m.get('likeCount')or 0,gor=m.get('viewCount')or 0,etk=ad[:160]))
    return out
if __name__=='__main__':
    with TP(12) as p:H=[x for l in p.map(meta,range(160)) for x in l]
    yol=json.loads(gzip.decompress(al(K+'object-paths.json.gz')));S=[];os.makedirs('glb',exist_ok=True)
    puan=lambda x:math.log1p(x['beg'])*2+math.log1p(x['gor'])*.5+min(3,x['anim'])*1.5+(2 if x['yuz']>8000 else 0)-(4 if x['yuz']<1500 else 0)
    for g,(_,n) in GR.items():
        A=sorted((x for x in H if x['g']==g),key=puan,reverse=True);print(g,len(A),'aday');S+=A[:n]
    def ind(x):
        b=al(K+yol[x['uid']])
        if b:open(f"glb/{x['uid']}.glb",'wb').write(b);x['mb']=round(len(b)/1e6,1)
    with TP(6) as p:list(p.map(ind,S))
    json.dump([x for x in S if 'mb' in x],open('liste.json','w'),ensure_ascii=False,indent=1)
    # Poly Haven (CC0): doğa parçaları ve gökyüzü listesi
    for t in('models','hdris','textures'):
        J=json.loads(al(f'https://api.polyhaven.com/assets?t={t}')or'{}')
        json.dump({k:','.join(v.get('categories',[])) for k,v in J.items() if re.search(r'plant|tree|nature|rock|ground|water|river|swamp|lake|forest|mud|sand|terrain|bark|leaf|leaves|cloud|sunrise|overcast',','.join(v.get('categories',[])+v.get('tags',[])),re.I)},open(f'ph_{t}.json','w'))
