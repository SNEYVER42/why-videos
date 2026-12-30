# 2. bölümün harita yamaları (ABD'nin batısı, Orta Avrupa) → varlik3/. 1. bölümün film/hazirla3.py kodunu başka sınırlarla çalıştırır, üstüne eyalet/ülke sınırlarını çizer.
s=open('../../film/hazirla3.py').read();a,b=s.index("LO,LA=("),s.index("I=renk()");c=s.index("z=8;n=2**z");exec(s[:a]);I=renk();w,h=I.size
for yad,sinir,dosya in(('us','LO,LA=(-126.,-100.),(35.,48.);D=180','ne_50m_admin_1_states_provinces_lines'),('eu','LO,LA=(3.,24.),(45.,58.);D=150','ne_50m_admin_0_boundary_lines_land')):
    exec(sinir);exec(s[c:].replace('varlik3/yama','varlik3/yama_'+yad));Y=f'varlik3/yama_{yad}.jpg';im=Image.open(Y);m=Image.new('L',im.size);d=ImageDraw.Draw(m)
    for q in json.loads(al(f'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/{dosya}.geojson'))['features']:
        g=q['geometry']
        for L in(g['coordinates'] if g['type']=='MultiLineString' else [g['coordinates']]):d.line([((p[0]-LO[0])*D,(LA[1]-p[1])*D) for p in L],fill=150,width=7,joint='curve')
    im.paste((238,232,214),(0,0),m.filter(ImageFilter.GaussianBlur(1.2)));im.save(Y,quality=94);print(yad,im.size)
