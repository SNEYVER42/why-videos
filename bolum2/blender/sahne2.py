# 2. bölümün kalan 66 Blender sahnesi. Her sahne: kurulum + kamera; T = sahnenin gerçek süresi (sn).
from kit import *
from kit import _sv,_k,_al
A2=np.deg2rad
KAL=(.2,0,1.8);H=DEL*[1,1,0]+[0,0,DA] # deliğin alt ağzı
def stu(p,b=1.,g=1.,**k):karanlik(p,b,900*g,500*g)
def bej(p=(0,0,0),b=1.,g=1.,renk=(.42,.38,.32)): # aydınlık müze ışığı
    p=np.array(p,float);gok(None,renk=tuple(c*.55 for c in renk));isik('AREA',p+b*np.array([-1.6,-2.,2.6]),p,190*b*b*g,(1,.95,.86),b*1.6);isik('AREA',p+b*np.array([2.4,-.6,1.2]),p,60*b*b*g,(.8,.9,1),b*1.4)
def mavi(g=1.):gok(None,renk=(.004*g,.011*g,.022*g)) # röntgen / teknik çizim fonu
def don(P0,r,a0,a1,z,mm,fs=5.6,T=1.,z1=None): # P0 çevresinde yay çizen kamera
    P0=np.array(P0,float)
    def f(t):u=float(ss(-.25*T,1.25*T,t));a=lerp(a0,a1,u);R=r if np.isscalar(r) else lerp(r[0],r[1],u);return P0+[math.cos(a)*R,math.sin(a)*R,z if z1 is None else float(lerp(z,z1,u))],P0,mm,fs
    kamera(f)
def allo_(mt=None,**k):return ver('allo',mt or muze(),**k)
def stegomt(ad='stg'):return fosil(ad,(.30,.20,.12),(.10,.062,.038),(.48,.36,.25),5.)

@sahne
def b01(): # röntgendeki yürüyen hayvan, delik parlar
    T=SURE['b01'];w=2*PI/1.5
    def yur(v):
        k=1-ss(1.15,1.75,v[:,2]);k=k*(v[:,0]>-.9)*(v[:,0]<1.4)*(np.abs(v[:,1]+.02)>.08);y=np.sign(v[:,1]+.02)
        def f(t):a=k*(y*.20*math.sin(w*t)+.02);x,z=v[:,0]-KAL[0],v[:,2]-KAL[2];q=v.copy();q[:,0]=KAL[0]+x*np.cos(a)+z*np.sin(a);q[:,2]=KAL[2]-x*np.sin(a)+z*np.cos(a)+.035*math.sin(w*t*2)*(v[:,2]>.3);return q
        return f
    for ad,m in(('allo',muze()),('et_allo',hayalet('et',(.45,.72,1.),.9,2.2,.015,.4))):
        o=ver(ad,m);v=np.load(f'veri/{ad}.npz')['v'].astype(float);dyn(o,yur(v))
    n=N('i');m=n.bag(Base_Color=(0,0,0),Emission_Color=(1,.12,.04),Emission_Strength=zd(n,lambda t:4.5*ss(.1,.9,t)));k=top_(DEL,.05,m);l=isikd(isik('POINT',DEL-[0,0,.1],DEL,1,(1,.2,.08),.05),lambda t:30*ss(.1,.9,t))
    n=N('yer');g=n.gur(1.2,9.);ag('yer',[[-60,-60,0],[60,-60,0],[60,60,0],[-60,60,0]],[[0,1,2,3]],[n.bag(Base_Color=n.mix(n.ara(g,.35,.65),(.16,.10,.06),(.30,.20,.12)),Roughness=.9,Normal=n.kab(n.gur(9.,9.),.8,.05))]);gok(None,renk=(.17,.10,.06));isik('SUN',(8,-6,3.2),(0,0,1),2.6,(1,.72,.45),.02);isik('AREA',(-6,5,4),(0,0,1.5),500,(.5,.65,1),4)
    kam([(1.6,-8.4,1.5),(1.0,-3.0,1.15)],[(.0,0,1.45),(.50,0,1.25)],[40,48],5.6,T)
@sahne
def b03(): # dikenler karanlıktan ışığa girer
    T=SURE['b03'];stego(stegomt(),mas=lambda v:v[:,0]<-1.6);gok(None,renk=(.003,.004,.006));u=DKC+[-.25,-.2,.1];isikd(isik('AREA',u+[-1.2,-1.4,1.6],u,1,(1,.78,.52),.8),lambda t:95*ss(-.9,1.7,t));isikd(isik('AREA',u+[-.6,1.9,.5],u,1,(.45,.65,1),.6),lambda t:110*ss(-.8,.4,t));isikd(isik('AREA',u+[.9,-1.2,-1.2],u,1,(1,.55,.3),.6),lambda t:26*ss(1.8,3.4,t))
    kam([u+[-2.5,-.55,-.25],u+[-1.75,-.75,.05]],[u,u+[.05,0,.02]],48,3.2,T)
@sahne
def b04(): # dikenler yana, delik yukarı
    T=SURE['b04'];stego(stegomt(),mas=lambda v:v[:,0]<-2.35);c=DKC;k=c+[-.10,-1.70,-.12];kemik_(tuple(k));stu(c+[-.1,-.8,0],.95,1.);sag=parla('ok1',(1,.32,.07),1.5);yes=parla('ok2',(.25,.65,1),1.5)
    for i,q in enumerate(DIK):
        y=q-c;y/=np.linalg.norm(y);O=ok(q+y*.03,q+y*.33,.010,sag);gor(O,lambda t,i=i:t>.5+i*.22)
    t1=an('b04','hole');O=ok(k+[0,0,-.42],k+[0,0,-.10],.013,yes)+ok(k+[0,0,.10],k+[0,0,.50],.013,yes);gor(O[:2],lambda t:t>t1);gor(O[2:],lambda t:t>t1+.35)
    yz('SIDEWAYS',c+[-.1,.25,.62],.6,boy=52,renk=TUR);yz('STRAIGHT UP',k+[0,-.0,.62],t1+.4,boy=52,renk=MAV)
    kam([c+[-4.3,-.95,.55],c+[-3.9,-.85,.40]],[c+[0,-.85,.05],c+[0,-.85,.07]],[42,42],8.,T)
def tepeler(y=900.): # ufukta sisli iki sıra tepe
    for k,(dy,yk,c,sd) in enumerate(((1.6,170.,(.105,.135,.175),4),(1.,80.,(.060,.058,.050),9))):
        r=np.random.RandomState(sd);x=np.linspace(-3500,5500,900);h=sum(np.sin(x/w+r.rand()*6.3)*w**.8 for w in(620,310,170,83,41,19,8));h=yk*(.45+.55*(h-h.min())/np.ptp(h));n=len(x);Y=0*x+y*dy;ag('tepe',np.vstack([np.c_[x,Y,0*x-20],np.c_[x,Y+60,h]]),[[i,i+1,n+i+1,n+i] for i in range(n-1)],[duz('tepe'+str(k),c,1.,Specular_IOR_Level=0.)])
@sahne
def b05(): # gerçek otopark görseli; arabaların arkasında aynı boyda iskelet belirir
    T=SURE['b05'];t2=an('b05','long');seffaf();allo_();gok(None,renk=(.36,.35,.36));isik('SUN',(4,-7,5),(0,0,0),4.2,(1,.80,.55),.03);bg=Image.open('../yeni/iki_araba.jpg').convert('RGB');ms=Image.open('../yeni/iki_araba_maske.png').convert('L');z=lambda t:1+.055*float(ss(-.1*T,1.1*T,t));C=(.5,.56)
    def alt(im,t):
        w,h=im.size;b=bg.resize((w,h),Image.LANCZOS);o=b.copy();k=yum(t2-.75,t2+.05,t);b.paste(im.convert('RGB'),(0,0),im.split()[3].point(lambda x:int(x*k)));b.paste(o,(0,0),ms.resize((w,h),Image.LANCZOS));s=z(t);return b.transform((w,h),Image.AFFINE,(1/s,0,C[0]*w*(1-1/s),0,1/s,C[1]*h*(1-1/s)),Image.BICUBIC)
    ALT.append(alt);u=lambda x,y:(lambda t:(C[0]+(x-C[0])*z(t),C[1]+(y-C[1])*z(t)));olc(u(.087,.155),u(.912,.155),'ABOUT 30 FEET',t2+.1,boy=60,yan=(0,-52));kamera(lambda t:((-1.226,-15.17,.95),(-1.226,0,.95),50,64.))
@sahne
def b06(): # depo rafı, yıllar akar, toz birikir
    T=SURE['b06'];ah=metal((.12,.14,.15),.5);r=np.random.RandomState(2)
    for z in(0,.75,1.5):kutu((0,0,z),(2.2,.38,.02),ah,.004)
    for x in(-2.1,-.80,.72,2.1):[kutu((x,y,.7),(.025,.025,1.3),ah,.003) for y in(-.36,.36)]
    kutu((0,.6,1),(6,.02,3),kil('duvar',(.10,.10,.10),.9),0);n=N('ceket');nz=n('SeparateXYZ',{0:n('NewGeometry').outputs['Normal']}).outputs[2];g=n.gur(7.,8.);toz=n.mt('MULTIPLY',n.ara(n.mt('ADD',nz,n.mt('MULTIPLY',g,.5)),.75,1.15),zd(n,lambda t:ss(.2,T-.4,t)),True);m=n.bag(Base_Color=n.mix(toz,n.mix(n.ara(g,.3,.7),(.58,.54,.46),(.76,.73,.66)),(.20,.165,.125)),Roughness=.9,Normal=n.kab(n.gur(30.,8.),.9,.012))
    for i,(x,z,L) in enumerate(((-1.35,.02,.5),(.95,.02,.62),(-.05,.77,.62),(-1.45,.77,.36),(1.45,.77,.38),(-1.1,1.52,.5),(.9,1.52,.55))):
        q=_iv_kure(26,18);q=q*(1+.07*np.sin(q[:,:1]*5+i)+.05*np.sin(q[:,1:2]*7+2*i));q=np.sign(q)*np.abs(q)**.8*[L,.21,.17];q[:,2]=np.maximum(q[:,2],-.10);ag('ceket',q+[x,-.02,z+.10],_KF,[m])
    kutu((-.05,-.262,.86),(.13,.004,.05),kil('etk',(.55,.48,.33),.8),.002);yz3('WY  1999',(-.05,-.268,.86),.042,duz('mur',(.03,.02,.02),.8));gok(None,renk=(.012,.013,.016));isik('AREA',(-1.2,-2.6,2.6),(0,0,.8),130,(1,.86,.66),.9);isik('AREA',(2.8,-1.5,1.8),(0,0,.8),45,(.5,.7,1),1.2);tortu(500,((-2,-2.4,.2),(2,-.4,2)),parla('tz',(1,.85,.65),.7),r=(.0008,.0022))
    yz(lambda t:str(int(round(1999+15*yum(.35,T-1.,t)))),(.80,.20),.2,boy=150);kam([(-.75,-2.5,1.20),(.05,-1.35,.98)],[(-.1,0,.92),(-.04,0,.86)],35,4.,T)
def _iv_kure(n,m):
    global _KF
    h,p=np.meshgrid(np.linspace(0,PI,m),np.arange(n)*2*PI/n,indexing='ij');v=np.stack([np.cos(h),np.sin(h)*np.cos(p),np.sin(h)*np.sin(p)],-1).reshape(-1,3);c=np.arange(n);_KF=np.concatenate([np.c_[k*n+c,k*n+(c+1)%n,(k+1)*n+(c+1)%n,(k+1)*n+c] for k in range(m-1)]);return v
def kol_el(mk,me,**k):return ver('kol',mk,**k),ver('el',me,**k)
@sahne
def b08(): # kemiğin alt ucu ile ön kol
    T=SURE['b08'];kemik_((0,0,0));grup(M((.27,-.02,.24),(0,-PI/2,0)),grup(M((0,0,0),(PI/2,0,0)),*rkol()));stu((-.05,0,.02),.5,1.1);isik('AREA',(-.1,-1.2,.3),(-.05,0,0),9,(1,.95,.9),.8);olc((.222,-.06,.06),(.318,-.06,.06),'',.5);olc((-.045,-.12,-.045),(-.045,-.12,.045),'',.75)
    yz('YOUR FOREARM',(.71,.90),.4,boy=46);yz('THE BONE',(.36,.90),.65,boy=46);kam([(-.10,-1.55,.12),(.05,-1.40,.07)],[(.03,0,.10),(.03,0,.08)],44,8.,T)
def el_kemik(km): # el kemikleri, 'el' modelinin kendi ekseninde
    O=[];b=lambda P,rr:tup(P,rr*(1+.35*np.abs(np.linspace(-1,1,8))**3),km);u=np.linspace(0,1,8)[:,None]
    for y in(-.030,-.0105,.0105,.031):
        for j,(L,rr) in enumerate(((.05,.0042),(.030,.0036),(.019,.003))):O.append(b(np.array([.04+[0,.056,.09][j],y*(.7+.12*j),0.])+u*[L,0,0],rr))
    A,B=np.array([.02,-.034,0.]),np.array([.085,-.078,-.012]) # başparmak derisinin ekseni (hazirla2.py kol())
    for a,c,rr in((.10,.50,.0042),(.56,.79,.0036),(.84,1.03,.003)):O.append(b(A+(B-A)*(a+u*(c-a)),rr))
    return O
def rkol(): # röntgen kol: saydam deri, içinde kemikler → (kol parçaları, el parçaları)
    t=hayalet('deri',(.35,.62,1.),.9,1.6,.05,.42);km=hayalet('kk',(.80,.92,1.),1.5,.9,.30,.55);K=[ver('kol',t)]
    for a,b,y,r in((-.262,-.006,.014,.0085),(-.262,-.006,-.014,.0075),(-.60,-.285,0.,.013)):x=np.linspace(a,b,40);K.append(tup(np.c_[x,0*x+y,0*x],r*(1+.55*np.exp(-((x-a)/.022)**2)+.7*np.exp(-((x-b)/.022)**2)),km))
    return K,[ver('el',t)]+el_kemik(km)
def kesit_():return ver('kesit',fosil('ks',(.36,.23,.14),(.17,.10,.06),(.62,.48,.33),12.),(0,0,0),DEL)
YA,YU=.030,.0135 # deliğin alt ve üst yarıçapı
@sahne
def b09(): # kesit: geniş giriş, dar çıkış
    T=SURE['b09'];kesit_();stu((0,0,0),.40,1.25);isik('AREA',(0,-.9,.05),(0,0,0),5,(1,.95,.9),.7);h=(DU-DA)/2;t1,t2=an('b09','wide'),an('b09','narrower');olc((-YA,-.004,-h-.012),(YA,-.004,-h-.012),'WIDE',t1,boy=54,yan=(-190,40));olc((-YU,-.004,h+.012),(YU,-.004,h+.012),'NARROW',t2,boy=54,yan=(225,-6),renk=MAV);yp=parla('gec',(1,.30,.07),1.6);O=ok((0,-.004,0),(0,-.004,.150),.0034,yp);[har(o,lambda t:M((0,0,-h-.030),(0,0,0),(1,1,max(.01,yum(t1+.5,t2+.25,t))))) for o in O];gor(O,lambda t:yum(t1+.5,t2+.25,t)>.12);kam([(.10,-.80,.16),(-.03,-.52,.02)],[(-.07,0,.03),(-.03,0,.01)],58,8.,T)
@sahne
def b10(): # deliğin alçı kalıbı: sivri koni
    T=SURE['b10'];kesit_();h=(DU-DA)/2;t1=an('b10','point');z=np.linspace(-h-.012,h+.02,40);r=np.interp(z,[-h-.012,h,h+.02],[YA*1.08,YU,.0015]);r[-6:]*=np.linspace(1,.9,6);k=torna(np.r_[0,r],np.r_[z[0],z],alci())
    har(k,lambda t:Matrix.Translation((.150*yum(t1-1.1,t1+.2,t),-.16*yum(t1-1.5,t1-.4,t),0))@Matrix.Translation((0,0,-h-.012))@Matrix.Diagonal((1,1,max(.01,yum(0.,.95,t)),1))@Matrix.Translation((0,0,h+.012))@Matrix.Rotation(1.4*t,4,'Z'));bej((0,0,0),.45,.62,(.24,.26,.30))
    kam([(.0,-.66,.08),(.07,-.62,.04)],[(-.03,0,.01),(.055,0,.01)],52,8.,T)
@sahne
def b11(): # iltihap boşluğuna beyzbol topu
    T=SURE['b11'];kesit_();bo=np.load('veri/olcu.npz')['bos']-DEL;t1=an('b11','baseball');R=.0335;s=ag('top',_iv_kure(64,40)*R,_KF,[N('deri').bag(Base_Color=(.78,.75,.68),Roughness=.5)]);a=np.linspace(0,2*PI,200);q=np.c_[np.cos(a)+.38*np.cos(3*a)*0,np.sin(a),0*a];e=.44;x=np.stack([np.cos(a)*(1-e)+e*np.cos(3*a),np.sin(a)*(1-e)-e*np.sin(3*a),2*math.sqrt(e*(1-e))*np.sin(2*a)],1);x/=np.linalg.norm(x,axis=1)[:,None];kr=duz('dikis',(.55,.03,.03),.6);D=[]
    y=np.gradient(x,axis=0);y/=np.linalg.norm(y,axis=1)[:,None];w=np.cross(x,y)
    for i in range(0,200,3):D+=[cubuk((x[i]*.998)*R,(x[i]+w[i]*g*.13+y[i]*.05)/np.linalg.norm(x[i]+w[i]*g*.13+y[i]*.05)*R*1.012,.0007,kr,6) for g in(-1,1)]
    grup(lambda t:Matrix.Translation(Vector(bo+np.array([.24,-.34,.12])*(1-yum(t1-1.0,t1+.35,t))+[0,-.004,0]))@Matrix.Rotation(3.2*(1-yum(t1-1.2,t1+.35,t))+.4,4,'Z')@Matrix.Rotation(.7,4,'X'),s,D)
    stu((.03,0,0),.42,1.1);isik('AREA',(.1,-.9,.25),(.05,0,0),6,(1,.95,.9),.6);yz('INFECTION ATE THIS AWAY',(.5,.10),.5,t1-.5,boy=46,renk=KIR);halka2(tuple(bo),118,.45,t1-.4);kam([(-.28,-.62,.10),(-.12,-.46,.05)],[(-.06,0,.02),(-.055,0,.025)],56,8.,T)
@sahne
def b12(): # röntgen: kırık haftalar içinde kaynar
    T=SURE['b12'];mavi(1.4);t=hayalet('deri',(.35,.62,1.),.8,1.6,.03,.35);grup(M((0,0,0),(PI/2,0,0)),*kol_el(t,t));km=hayalet('kk',(.80,.92,1.),1.5,.9,.30,.55);t0,t1=1.1,T-.5;d=lambda t:1-yum(t0,t0+1.2,t)
    for z,r in((.014,.0085),(-.014,.0075)):
        def ke(x0,x1,r=r):x=np.linspace(x0,x1,30);return x
        for a,b,s in((-.262,-.132,-1),(-.130,-.006,1)):
            x=np.linspace(a,b,30);R=r*(1+.55*np.exp(-((x+.262)/.02)**2)+.8*np.exp(-((x+.006)/.022)**2));o=tup(np.c_[x-(-.131),0*x,0*x],R,km);har(o,lambda t,z=z,s=s:Matrix.Translation((-.131+s*.004*d(t),0,z))@Matrix.Rotation(s*.13*d(t),4,'Y'))
        n=hayalet('nasir'+str(z),(1,.86,.55),1.7,.8,.25,.55,ac=lambda t:yum(t0+.8,t0+1.8,t));o=ag('nasir',_iv_kure(28,18)*[.024,.0145,.0145],_KF,[n]);har(o,lambda t,z=z:M((-.131,0,z),(0,0,0),max(.01,yum(t0+.6,T-.6,t))))
    grup(M((0,0,0),(PI/2,0,0)),el_kemik(km))
    yz(lambda t:f'WEEK {1+int(np.clip((t-t0)/(t1-t0)*6,0,5))}',(.80,.16),.4,boy=76,renk=MAV);kam([(-.20,-.62,.02),(-.12,-.50,.0)],[(-.10,0,0),(-.11,0,0)],44,11.,T)
@sahne
def b13(): # büyüteç altında deliğin kenarı
    T=SURE['b13'];kemik_();stu((0,0,-.05),.32,1.2);isik('AREA',(-.25,-.3,-.35),(0,0,-.04),2.2,(1,.93,.85),.12);x=np.linspace(-1,1,25);R=.040;c=np.array([.0,0.,-.105]);z=.007*(1-np.linspace(0,1,16)**2);r=np.linspace(0,1,16)*R;cam=N('cam').bag(Base_Color=(1,1,1),Roughness=0.,Transmission_Weight=1.,IOR=1.45)
    l=torna(np.r_[r,r[::-1]],np.r_[z,-z[::-1]],cam);h=tup(np.array([[math.cos(a)*R*1.03,math.sin(a)*R*1.03,0] for a in np.linspace(0,2*PI,60)]),.0035,metal((.6,.45,.22),.22));s=cubuk((0,-R*1.05,0),(0,-R*3.6,0),(.005,.0075),ahsap());yn=Vector((.05,-.10,-.28));mm=yn.to_track_quat('Z','Y').to_matrix().to_4x4();grup(lambda t:Matrix.Translation(Vector((0,0,-.035))+yn.normalized()*.10+Vector((.13*(1-yum(-.2,1.,t)),0,0)))@mm,l,h,s)
    kam([(.10,-.16,-.44),(.05,-.10,-.33)],[(-.02,0,-.04),(-.005,0,-.035)],56,8.,T)
@sahne
def b14(): # duvar takvimi: 7. gün ile 30. gün arası
    T=SURE['b14'];im=Image.new('RGB',(1400,1300),(236,229,214));d=ImageDraw.Draw(im);d.rectangle([0,0,1400,210],fill=(150,38,28));d.text((700,105),'DAYS SINCE THE WOUND',font=yf(82),fill=(255,244,230),anchor='mm');K=[]
    for i in range(30):
        x,y=60+(i%7)*183,250+(i//7)*203;d.rectangle([x,y,x+173,y+193],fill=(247,242,230),outline=(180,168,148),width=3);d.text((x+86,y+96),str(i+1),font=yf(76),fill=(50,42,36),anchor='mm');K.append(((x+86.5)/1400-.5,.5-(y+96.5)/1300))
    G=1.4;B=1.3;o=resim(im,G,.25,ad='takvim');gok(None,renk=(.03,.03,.034));kutu((0,.06,0),(4,.04,3),kil('duvar',(.17,.19,.20),.9),0);isik('AREA',(-1.6,-1.8,1.7),(0,0,0),58,(1,.92,.8),.5);isik('AREA',(1.6,-2,-.4),(0,0,0),12,(.6,.75,1),1.2)
    t1,t2=an('b14','week'),an('b14','month');km=N('kir');m=cikis(km,km('MixShader',{0:.62,1:km('BsdfTransparent').outputs[0],2:km('BsdfDiffuse',{'Color':(.75,.03,.02)}).outputs[0]}).outputs[0])
    for i in range(6,30):
        x,z=K[i][0]*G,K[i][1]*B;q=ag('k',np.array([[-.086,0,-.096],[.086,0,-.096],[.086,0,.096],[-.086,0,.096]]),[[0,1,2,3]],[m]);a=lerp(t1-.1,t2+.1,(i-6)/23);har(q,lambda t,x=x,z=z,a=a:M((x,-.004,z),(0,0,0),(max(.01,yum(a,a+.22,t)),1,1)))
    kutu((0,-.004,.66),(.72,.012,.02),metal(),.004);kam([(-.55,-2.35,.10),(.12,-1.75,-.05)],[(-.05,0,0),(.06,0,-.10)],42,8.,T)
@sahne
def b15(): # diş, pençe, diken: uymayanlar söner
    T=SURE['b15'];gok(None,renk=(.004,.005,.007));n=N('masa');ag('masa',[[-3,-3,0],[3,-3,0],[3,3,0],[-3,3,0]],[[0,1,2,3]],[n.bag(Base_Color=(.018,.02,.024),Roughness=n.ara(n.gur(5.,7.),.3,.7,.25,.45))])
    f=lambda a,o:fosil(a,(.33,.21,.12),(.12,.07,.04),(.55,.42,.28),o);d=kivri(.115,.019,f('dis',30.),.75,.55,.75);d.location=(-.62,0,.012);d.rotation_euler=(PI/2,0,.5);p=kivri(.21,.034,f('penc',20.),1.35,.5,.8);p.location=(-.17,-.02,.02);p.rotation_euler=(PI/2,0,.35);k=ver('diken',f('dkn',24.),(0,0,0));k.scale=(1.5,)*3;k.location=(.45,0,-.0);k.rotation_euler=(0,0,.45)
    t1,t2,t3=an('b15','thick'),an('b15','shape'),an('b15','only')
    for x,a,b in((-.57,.1,t1+.3),(-.10,.35,t2+.3),(.47,.6,99)):isikd(isik('AREA',(x-.1,-.35,.95),(x,0,.02),1,(1,.84,.62),.16),lambda t,a=a,b=b:9.5*ss(a,a+.5,t)*(1-ss(b,b+.6,t)))
    isik('AREA',(0,1.4,.5),(0,0,0),5,(.5,.7,1),1.6);yz('TOOTH',(-.57,-.22,.0),.4,t1+.6,boy=44);yz('CLAW',(-.10,-.24,.0),.65,t2+.6,boy=44);yz('STEGOSAUR SPIKE',(.45,-.27,.0),t3,boy=52,renk=TUR)
    kam([(-.35,-1.35,.80),(.36,-1.02,.62)],[(-.12,0,.0),(.40,0,.0)],42,5.6,T)
@sahne
def b18(): # diken ile insan kolu
    T=SURE['b18'];m=fosil('dkn',(.33,.22,.13),(.13,.08,.045),(.55,.42,.28),14.);o=kivri(.90,.036,m,.16,k=32,x0=0);o.location=(-.47,0,.30);torna([0,.03,.055,.05,.0],[-.03,-.028,-.01,.02,.03],m,40).matrix_world=M((-.47,0,.30),(0,PI/2,0));grup(M((.30,0,.0),(0,0,0)),grup(M((-.10,0,0),(PI/2,0,0)),*rkol()));stu((0,0,.12),.95,1.1);isik('AREA',(0,-2,.2),(0,0,.12),20,(1,.95,.9),1.6)
    t1,t2=an('b18','three'),an('b18','wrist');olc((-.47,-.04,.46),(.42,-.04,.46),'CLOSE TO 3 FEET',t1,boy=54);olc((-.462,-.05,.262),(-.462,-.05,.338),'',t2,renk=MAV);olc((.20,-.05,-.03),(.20,-.05,.03),'',t2+.15,renk=MAV);yz('SAME THICKNESS',(.5,.90),t2+.3,boy=48,renk=MAV)
    kam([(-.35,-2.05,.30),(.02,-1.95,.18)],[(-.05,0,.16),(-.02,0,.14)],42,8.,T)
@sahne
def b19(): # terazide iki hayvan, denge
    T=SURE['b19'];s=lambda t:.30*math.exp(-t*1.1)*math.cos(t*3.2);k=.105;m1,m2=kil('k1',(.42,.17,.09)),kil('k2',(.24,.27,.14));a=ver('et_allo',m1);a.matrix_world=M((.03,0,-.83),(0,0,.5),k);st=ver('et_stego',m2);st.matrix_world=M((.10,.10,-.83),(0,0,PI+.35),k*1.05)
    terazi(s,[a],[st]);zemin(0,(.10,.08,.065));bej((0,0,1.1),1.9,.5,(.20,.17,.14));yz('ALLOSAURUS',(-1.25,0,.55),.5,boy=44);yz('STEGOSAURUS',(1.25,0,.55),.7,boy=44);yz('ABOUT 3 TONS EACH',(.5,.10),1.3,boy=58,renk=TUR);kam([(-.7,-5.6,1.7),(.1,-4.9,1.35)],[(0,0,1.15),(0,0,1.12)],42,5.6,T)
@sahne
def b20(): # boynuz kılıf dikenin üstüne büyür; koç boynuzu
    T=SURE['b20'];m=fosil('dkn',(.40,.28,.17),(.16,.10,.06),(.64,.50,.35),14.);o=kivri(.72,.036,m,.14,k=32);n=boynuz();q=N('',n);x=q('SeparateXYZ',{0:q.obj()}).outputs[0];y=zd(q,lambda t:lerp(-.05,1.05,yum(.5,2.9,t)));a=q.ara(q.mt('SUBTRACT',y,q.mt('ADD',x,q.mt('MULTIPLY',q.gur(16.,5.),.06))),0,.012);cikis(q,q('MixShader',{0:a,1:q('BsdfTransparent').outputs[0],2:q.b.outputs[0]}).outputs[0]);w=kivri(.92,.047,n,.15,k=36,x0=0)
    grup(M((-.62,0,.30),(0,.0,.18)),o,w);t1=an('b20','ram');s=np.linspace(0,1,120);a=s*2*PI*1.35;R=lerp(.20,.085,s);b=tup(np.c_[np.cos(a)*R,-s*.20,np.sin(a)*R],(1-s*.93)*.058*(1+.05*np.sin(s*170)),boynuz(),24);har(b,lambda t:M((.46,.0,.02-.8*(1-yum(t1-.9,t1+.1,t))),(0,.3,.5)));stu((0,0,.1),.8,1.);isik('AREA',(.2,-1.6,.6),(.1,0,.1),14,(1,.94,.85),1.)
    yz('KERATIN',(.33,.09),an('b20','keratin'),boy=66,renk=TUR);yz("RAM'S HORN",(.82,.93),t1,boy=46);kam([(-.55,-1.75,.45),(.0,-1.65,.22)],[(-.18,0,.18),(-.02,0,.10)],42,5.6,T)
@sahne
def b21(): # 140 milyon yıllık çizgi
    T=SURE['b21'];L=60.;gok(None,renk=(.05,.03,.025));n=N('yer');g=n.gur(.8,9.);ag('yer',[[-40,-40,0],[L+60,-40,0],[L+60,60,0],[-40,60,0]],[[0,1,2,3]],[n.bag(Base_Color=n.mix(n.ara(g,.3,.7),(.045,.032,.027),(.075,.05,.04)),Roughness=.8)]);k=parla('cz',(1,.5,.18),3.);kutu((L/2,-2.2,.01),(L/2,.03,.01),k,0)
    for i in range(16):kutu((i*L/14.7,-2.2,.01),(.02,.28 if i%5 else .5,.012),k,0)
    stego(stegomt()).matrix_world=M((-.6,0,0));ver('insan',kil('insan',(.50,.44,.38)),(L,-.8,0));isik('SUN',(-3,-6,4),(0,0,0),2.2,(1,.75,.5),.03);isik('AREA',(-3,-5,4),(0,0,1),420,(1,.8,.6),2);isik('AREA',(L-3,-5,3),(L,-.8,1),200,(1,.8,.6),1.5);u=lambda t:yum(1.1,T-2.7,t);ms=lambda t:147*(1-u(t))
    yz('STEGOSAURUS',(-.4,0,3.35),.3,2.2,boy=54);yz(lambda t:f'{ms(t):.0f} MILLION YEARS AGO',(.5,.065),.5,T-3.05,boy=60,renk=TUR);yz('TODAY',(.5,.065),T-2.75,boy=60,renk=TUR)
    def f(t):q=u(t);x=lerp(-.4,L,q);d=lerp(9.5,5.6,yum(T-3.4,T-1.2,t));h=lerp(1.6,1.52,yum(T-3.4,T-1.2,t));return (x+1.2-1.6*q,-d,h+.5),(x,0,h-.25),35,5.6
    kamera(f)
@sahne
def b22(): # kol ile kuyruk aynı şey
    T=SURE['b22'];s=stego(stegomt(),mas=lambda v:v[:,0]<-.75);s.matrix_world=M((.85,0,-1.22));k=2.5;grup(M((-.35,0,-.12),(0,0,PI),k),grup(M((0,0,0),(PI/2,0,0)),*rkol()));stu((-1,0,.5),2.4,1.);isik('AREA',(-1.2,-5,1.6),(-1,0,.7),170,(1,.95,.9),2.2);mavi(1.2)
    t1,t2,t3=an('b22','arm',2),an('b22','fingers',2),an('b22','spikes');yz('ARM',(.55,-.1,-.12),t1,boy=50,kay=(60,130));yz('TAIL',(-.55,-.1,.75),t1+.35,boy=50,kay=(60,-130),renk=TUR);yz('FINGERS',(-.75,-.1,-.12),t2,boy=50,kay=(-40,120));yz('SPIKES',(-2.35,-.4,1.0),t3,boy=50,kay=(-30,130),renk=TUR)
    kam([(-1.45,-5.2,.75),(-1.05,-4.7,.55)],[(-1.17,0,.40),(-1.0,0,.40)],42,8.,T)
def masali(poz,z=.17): # masa ve altındaki kol; poz(t): bilek açısı
    a=ahsap();kutu((.12,0,z),(.42,.36,.018),a,.006);[kutu((x,y,z-.42),(.022,.022,.40),a,.004) for x in(-.27,.51) for y in(-.32,.32)]
@sahne
def b23(): # masa belirir, kol altına girer, parmaklar yana bakar
    T=SURE['b23'];t1,t2=an('b23','table'),an('b23','under');a=ahsap();P=[kutu((.12,0,.17),(.42,.36,.018),a,.006)]+[kutu((x,y,-.25),(.022,.022,.40),a,.004) for x in(-.27,.51) for y in(-.32,.32)];grup(lambda t:M((0,0,1.1*(1-yum(t1-.5,t1+.25,t)))),P);t3=an('b23','get');x=lambda s:-.62+.50*yum(t3-.5,t3+1.1,s);grup(lambda s:M((x(s),-.02,-.02)),*rkol());bej((0,0,0),1.25,.8,(.02,.03,.045));mavi(1.4);r=parla('ok',(1,.3,.07),1.5);t4=an('b23','sideways');O=ok((.13,-.02,-.02),(.36,-.02,-.02),.007,r);gor(O,lambda s:s>t4);yz('SIDEWAYS',(.40,-.02,-.10),t4+.1,boy=50,renk=TUR);b=parla('ok2',(.2,.6,1),1.5);t5=t2;O=ok((.0,-.30,-.20),(.0,-.30,.12),.007,b);gor(O,lambda s:t5<s<t4-.3);yz('HIT IT FROM HERE',(.0,-.30,-.27),t5+.1,t4-.4,boy=46,renk=MAV)
    kam([(-.75,-1.95,.42),(-.15,-1.75,-.10)],[(-.02,0,.05),(.04,0,.02)],42,5.6,T)
@sahne
def b24(): # bilek döner, parmaklar yukarı
    T=SURE['b24'];t1=an('b24','turn');a=ahsap();kutu((.05,0,.215),(.42,.36,.018),a,.006);[kutu((x,y,-.2),(.022,.022,.40),a,.004) for x in(-.33,.43) for y in(-.32,.32)];u=lambda s:yum(t1-.35,t1+.55,s);_,e=rkol();grup(lambda s:Matrix.Rotation(-1.20*u(s),4,'Y'),e);bej((0,0,0),.9,.85,(.02,.03,.045));mavi(1.4);b=parla('ok2',(1,.3,.07),1.5);O=ok((.13,-.05,.0),(.13,-.05,.17),.0055,b);gor(O,lambda s:s>t1+.5);kam([(.30,-1.05,-.12),(.20,-.88,-.08)],[(.0,0,.05),(.02,0,.06)],46,5.6,T)
@sahne
def b25(): # uca doğru sertleşen kuyruk, sırık gibi savrulur
    T=SURE['b25'];n=30;t1=an('b25','stiffer');m=fosil('om',(.36,.27,.17),(.14,.09,.055),(.58,.47,.33),8.)
    def poz(t):y=np.zeros(n-1);y[:7]=.55*math.sin(2.1*t-.6)/7;p=np.zeros(n-1);p[:7]=-.02;return kuyrukp(n,3.6,y,p,(1.5,0,1.1),.28)
    zincir(n,m,poz);rm=fosil('cub',(.46,.33,.20),(.20,.12,.07),(.62,.50,.35),12.)
    for y,z in((.05,.055),(-.05,.055),(.03,-.05),(-.03,-.05)):
        k=ag('sert',np.zeros((22*8,3)),[[i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j] for i in range(21) for j in range(8)],[rm]);A=np.arange(8)*PI/4
        def g(t,y=y,z=z):P,R,s=poz(t);i=np.arange(8,30);q=np.stack([0*A,.009*np.cos(A),.009*np.sin(A)],1);return (P[i][:,None]+np.einsum('nij,nmj->nmi',R[i],(q[None]+np.array([0,y,z]))*s[i][:,None,None]*[1,1,1])).reshape(-1,3)
        dyn(k,g)
    stu((-.3,0,1.),2.,1.1);zemin(0);isik('AREA',(0,-4,2),(-.4,0,1),90,(1,.95,.9),2);yz('STIFF',lambda t:poz(t)[0][20]+[0,0,.06],t1,boy=60,kay=(0,-150),renk=TUR);yz('LIKE A POLE',(.5,.90),an('b25','pole'),boy=54);kam([(-1.6,-4.3,3.3),(-.2,-4.6,2.4)],[(-.3,0,1.),(-.35,0,1.)],36,5.6,T)
@sahne
def b26(): # omurlar ayrılır, eklemler uca kadar oynar
    T=SURE['b26'];n=22;t1=an('b26','joints');m=fosil('om',(.31,.21,.13),(.11,.068,.04),(.50,.38,.26),8.)
    def poz(t):
        a=yum(t1-1.,t1+.6,t);i=np.arange(n-1);y=.13*a*np.sin(2.6*t-i*.42);p=.06*a*np.cos(2.1*t-i*.36);P,R,s=kuyrukp(n,2.4+1.1*a,y,p,(1.25,0,1.),.35);return P,R,s*2.4/(2.4+1.1*a)
    zincir(n,m,poz);karanlik((-.3,0,1.),1.7,1100,900);isik('AREA',(-1,-3.4,1.6),(-.4,0,1),60,(1,.93,.85),1.5);u=lambda t:float(np.clip((t-t1-.3)/1.6,0,1))*(n-1);km=parla('isr',(1,.4,.1),6.);tane('nk',lambda t:np.array([poz(t)[0][int(round(u(t)))]+[0,0,.0]]),[.03],km);yz('MOVES ALL THE WAY TO THE TIP',(.5,.90),an('b26','way'),boy=50);kam([(1.9,-2.3,1.6),(-1.2,-3.0,1.35)],[(.5,0,1.02),(-.75,0,1.0)],[40,38],4.,T)
@sahne
def b27(): # kuyruk dibinin kasları
    T=SURE['b27'];s_=lambda t:(prof(0,NK,.35*math.sin(1.9*t)),prof(0,NK,-.12),np.zeros(NK));mavi(1.2);stego(fosil('kem',(.42,.34,.25),(.18,.13,.09),(.62,.52,.4),5.),s_,mas=lambda v:v[:,0]<.75);stego(hayalet('et',(.35,.60,1.),.7,2.2,.012,.32),s_,'et_stego',mas=lambda v:v[:,0]<.9);t1=an('b27','muscles');r=np.random.RandomState(1);n=N('kas');g=n.gur(6.,6.,n('Mapping',{'Vector':n.obj(),'Scale':(1.,10.,10.)}).outputs[0]);km=n.bag(Base_Color=n.mix(n.ara(g,.35,.65),(.35,.025,.018),(.62,.09,.055)),Roughness=.35,Normal=n.kab(g,.5,.006),Emission_Color=(.8,.05,.03),Emission_Strength=.12)
    for i in range(12):
        a=2*PI*i/12+.2;L=1.7+.4*r.rand();x=np.linspace(0,1,26);w=.030+.062*np.sin(PI*x**.7);P=np.c_[-.42-L*x,-.20+.07*x+np.cos(a)*(.15*np.sin(PI*(.18+.72*x))+.03),1.90+.05*x+np.sin(a)*(.19*np.sin(PI*(.18+.72*x))+.02)];o=tup(P,w,km,14)
        q=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',q);q=q.reshape(-1,3).astype(float);c=np.vstack([np.repeat(P,14,0),P[:1],P[-1:]])
        def f(t,q=q,c=c,a=a,i=i):k=yum(t1-.4+i*.03,t1+.5+i*.03,t);g_=1+.20*math.sin(1.9*t+(0 if math.cos(a)>0 else PI));return buk(c+(q-c)*max(.001,k*g_),*s_(t))
        dyn(o,f)
    isik('AREA',(-3,-4,4),(-1.2,0,1.9),420,(1,.9,.8),1.5);isik('AREA',(0,4,3),(-1,0,1.9),260,(.5,.7,1),2);yz('HUGE MUSCLES',(-1.0,-.2,2.2),t1+.4,boy=54,kay=(-60,330),renk=KIR);kam([(-3.6,-3.9,2.9),(-2.3,-3.7,2.4)],[(-1.2,0,1.85),(-1.05,0,1.9)],42,5.6,T)

# --- iki hayvan yarı saydam: kuyruk alttan nasıl gelir ---
DU_=lambda v:(v[:,0]<-2.62)&(np.linalg.norm(v-DKC,axis=1)>.10) # yalnız dikenler; iki yüzey üst üste binmesin
def top_(p,r,mt):o=ag('top',_iv_kure(32,20)*r,_KF,[mt]);o.location=tuple(p);return o
def ikili(tur,u,yer=None,parlak=1.): # tur: 'alt' (Bakker), 'kivrik', 'yan' (yerde yatan), 'ust' (tırmanmış); u(t): 0..1
    al=_sv[_sv[:,0]<-2.6][::7]
    def son(a,k=1.):
        if tur=='yan':return prof(0,16,.5*k),prof(0,8,-a*k)+prof(12,NK,a*.9*k),np.zeros(NK)
        if tur=='kivrik':return prof(8,NK,.75*k),prof(0,8,-a*k)+prof(9,20,a*1.7*k),prof(8,NK,PI/2*k)
        return np.zeros(NK),prof(0,8,-a*k)+prof(10,20,a*1.15*k),prof(8,NK,PI/2*k)
    hd=.80 if tur=='yan' else DA+.055;ix=(lambda w:w[:,1].argmin()) if tur=='yan' else (lambda w:w[:,2].argmax());lo,hi=.02,1.5
    for _ in range(26):
        a=(lo+hi)/2;w=buk(al,*son(a));lo,hi=(a,hi) if w[ix(w)][2]>hd else (lo,a)
    w=buk(al,*son(a));uc=w[ix(w)];p=lambda t:son(a,float(u(t)));kok=yer if yer is not None else Matrix.Identity(4)
    if tur=='yan':m=Matrix.Rotation(.35,4,'Z')@Matrix.Rotation(PI/2,4,'X')
    elif tur=='ust':m=Matrix.Rotation(-.62,4,'Y')
    else:m=Matrix.Rotation(PI/2+.45,4,'Z')
    q=m@Vector(H+[0,0,.03]);am=Matrix.Translation(Vector(uc)-q)@m
    S=[stego(hayalet('se',(.62,.85,.42),.8*parlak,2.,.02,.42),p,'et_stego'),stego(hayalet('si',(.85,.95,.7),.7*parlak,1.4,.03,.28),p,mas=lambda v:~DU_(v)),stego(dikenmt('sd',(1,.33,.05),g=1.15*parlak),p,mas=DU_)];Al=[ver('et_allo',hayalet('ae',(.40,.66,1.),.8*parlak,2.,.02,.42)),ver('allo',hayalet('ai',(.7,.85,1.),.7*parlak,1.4,.03,.28))]
    for o in Al:o.matrix_world=am
    if yer is not None:grup(kok,S,Al)
    d=kok@(am@Vector(H));l=isikd(isik('POINT',d,d,1,(1,.2,.05),.03),lambda t:0.);n=parla('v',(1,.12,.04),12.);k=top_(d,.05*kok.to_scale()[0],n);gor(k,lambda t:u(t)>.96);return np.array(d)
def izgarali(z=0.,b=14,renk=(.10,.25,.40)): # teknik çizim zemini
    m=parla('izg',renk,.35)
    for i in range(-b,b+1):kutu((i,0,z),(.004,b,.001),m,0);kutu((0,i,z),(b,.004,.001),m,0)
@sahne
def b28(): # Bakker'ın fikri
    T=SURE['b28'];mavi();t1,t2=an('b28','under'),an('b28','upward');u=lambda t:.55*yum(t1-1.,t1+.6,t)+.45*yum(t2-1.2,t2+.15,t);d=ikili('alt',u);izgarali();yz("BAKKER'S IDEA",(.5,.93),.4,boy=62,renk=TUR);kam([d+[-5.8,4.6,1.3],d+[-2.3,4.2,-.25]],[d+[.7,0,.30],d+[.35,0,.0]],36,11.,T)
@sahne
def b29(): # savrulma yırtığı ile saplanma deliği
    T=SURE['b29'];km=fosil('lv',(.40,.28,.18),(.18,.11,.065),(.62,.49,.34),11.);t1,t2=1.1,an('b29','stab');dm=boynuz()
    for x,ad,a in((-.21,'levha_yirtik',t1),(.21,'levha_delik',t2)):
        d=kutu((x,0,0),(.15,.0255,.105),km,.018);gor(d,lambda t,a=a:t<a);o=ver(ad,km,(x,0,0));gor(o,lambda t,a=a:t>=a)
    s=kivri(.5,.036,dm,.05,k=30);har(s,lambda t:Matrix.Translation((-.62+.95*yum(t1-.35,t1+.45,t),-.30,-.02))@Matrix.Rotation(PI/2-1.0+1.5*yum(t1-.35,t1+.45,t),4,'Z')@Matrix.Translation((-.17,0,0)));gor(s,lambda t:t<t1+.6)
    s2=kivri(.5,.036,dm,.0,k=30);har(s2,lambda t:Matrix.Translation((.21,-.80+.36*(yum(t2-.16,t2+.04,t)-yum(t2+.22,t2+.9,t)),0))@Matrix.Rotation(PI/2,4,'Z'));gor(s2,lambda t:t>t2-.9)
    r=np.random.RandomState(1)
    for x,a in((-.21,t1),(.21,t2)):c=r.normal(0,1,(60,3))*[.05,.01,.04]+[x,-.03,0];w=r.normal(0,.35,(60,3))+[0,-.5,.25];p=tane('kr',lambda t,a=a,c=c,w=w:c+w*max(0,t-a)+np.array([0,0,-1.6])*max(0,t-a)**2,r.uniform(.0015,.0055,60),km);gor(p,lambda t,a=a:a<=t<a+1.3)
    stu((0,0,0),.75,1.15);isik('AREA',(.2,-1.4,.7),(0,0,0),11,(1,.94,.86),.5);yz('BIG SWING',(-.21,-.03,-.155),t1+.5,boy=54);yz('QUICK STAB',(.21,-.03,-.155),t2+.3,boy=54,renk=TUR);kam([(-.30,-1.5,.30),(.06,-1.28,.10)],[(-.02,0,-.01),(.02,0,-.01)],46,8.,T)
@sahne
def b30(): # iltihap kemikten bacağa ve karna yayılır
    T=SURE['b30'];mavi(1.2);R=lambda t:.10+1.0*yum(.6,T-.2,t);ver('allo',hayalet('ai',(.72,.86,1.),.9,1.2,.06,.4,leke=(DEL,R)));ver('et_allo',hayalet('ae',(.38,.62,1.),.7,2.1,.015,.38,leke=(DEL,R)));halka2(tuple(DEL),64,.2,1.6);yz('LEG MUSCLES',(.35,-.3,.85),an('b30','leg'),boy=48,kay=(-260,120),renk=KIR);yz('GUT',(1.05,-.3,1.45),an('b30','gut'),boy=48,kay=(260,150),renk=KIR);kam([(-1.4,-5.4,1.7),(.2,-4.6,1.35)],[(.3,0,1.35),(.45,0,1.3)],42,8.,T)
@sahne
def b31(): # görüntü geri sarılır, izler silinir
    T=SURE['b31'];L=cift_iz(9,-3.6,.98,.78,.22);n=len(L);g=lambda t:[1-yum(.7+(n-1-i)*.38,1.15+(n-1-i)*.38,t) for i in range(n)];izler(L,(-13,8),(-3.2,12),.026,((.17,.12,.08),(.30,.22,.14)),g);gok(None,renk=(.10,.075,.06));isik('SUN',(-6,3,1.7),(0,0,0),3.2,(1,.70,.42),.01);x=lambda t:lerp(4.2,-3.6,yum(-.2,T+.4,t));kamera(lambda t:((x(t)+1.7,-1.6,1.45),(x(t)-.6,.05,0),35,4.))
    def f(d,t,w,h): # geri sarma işareti
        o=w/1920;k=int(255*_al(t,.15,99)*(.55+.45*math.cos(t*7)))
        for i in range(2):x,y=(1700+i*62)*o,120*o;d.polygon([(x,y),(x+58*o,y-40*o),(x+58*o,y+40*o)],fill=(*BEJ,k))
    YZ.append(f)
@sahne
def b32(): # iki uydurma sahne, ortada tek kemik
    T=SURE['b32'];gok(None,renk=(.012,.013,.017));k=kemik_((0,-.25,-.02));har(k,lambda t:M((.07,-.25,.0),(0,0,-.3+.35*t)))
    for s,f,a in((-1,'f14',.05),(1,'f23',.22)):
        c=[resim(f'../kare/{f}.jpg',.92,.55),kutu((0,.008,0),(.475,.006,.275),duz('cer',(.75,.72,.66),.6),.004)];grup(lambda t,s=s,a=a:M((s*(.72+1.2*(1-yum(a,a+.5,t))),.05,.02),(0,0,-s*.22),1),c)
    isik('AREA',(-.8,-1.6,1.3),(0,-.2,0),24,(1,.88,.7),.6);isik('AREA',(1.,.9,.6),(0,-.2,0),16,(.5,.7,1),.8);kam([(0,-3.35,.15),(0,-3.0,.08)],[(0,0,.02),(0,0,.0)],42,8.,T)
@sahne
def b33(): # tek izde gezen ışık, sonra derinlik renkleri
    T=SURE['b33'];t1=an('b33','toes');izler([(0,0,PI/2,1.,'et')],(-1.7,1.7),(-1.5,2.2),.0065,der=.05,hz=lambda t:.85*ss(t1+.35,t1+1.2,t)*(1-ss(T-1.,T-.4,t)));gok(None,renk=(.018,.02,.026))
    l=isik('AREA',(1,0,.3),(0,0,0),20,(1,.85,.65),.12);har(l,lambda t:(lambda p:Matrix.LocRotScale(p,(-p).to_track_quat('-Z','Y'),None))(Vector((math.cos(2.6-1.0*t)*1.0,math.sin(2.6-1.0*t)*1.0,.34))));isik('AREA',(0,0,2),(0,0,0),9,(.6,.75,1),1.)
    for i,a in enumerate((-.62,0,.62)):yz(str(i+1),(-.27*math.sin(a),.10+.24*math.cos(a),.02),t1+i*.16,T-.9,boy=64)
    kam([(.25,-1.15,1.05),(-.12,-.75,1.15)],[(0,.03,0),(0,.05,0)],38,5.6,T)
@sahne
def b34(): # yedi iz: kısa ve uzun adım
    T=SURE['b34'];L=cift_iz(7,-3.55,1.38,.98,.20,bo=1.1);izler(L,(-6.5,6.5),(-3.4,4.4),.015);gok(None,renk=(.16,.17,.20));isik('SUN',(-5,-4,2.6),(0,0,0),3.4,(1,.84,.64),.01);t1=an('b34','shorter')-.3
    for i in range(6):a,b=L[i],L[i+1];u=i%2==0;olc((a[0],-.72,.0),(b[0],-.72,.0),'LONG' if u else 'SHORT',.45+i*.42 if t1<.5 else min(.45+i*.42,T-1),boy=36,renk=MAV if u else TUR,yan=(0,42))
    kam([(-.75,-2.4,7.2),(.25,-2.2,6.7)],[(-.75,-.25,0),(.25,-.25,0)],[34,34],11.,T)
@sahne
def b35(): # izi kim bıraktı: üç aday
    T=SURE['b35'];izler([(0,-1.7,PI/2,1.5,'et')],(-7,7),(-3.4,7),.02,((.15,.09,.06),(.25,.15,.10)));gok(None,renk=(.20,.105,.05));isik('SUN',(-2,9,2.4),(0,0,1),3.4,(1,.60,.30),.02);isik('AREA',(0,-5,3),(0,-1.5,0),60,(.6,.7,1),2.);t1,t2=an('b35','allosaurus'),an('b35','two')
    for i,(x,s,sy,ti,ad) in enumerate(((-2.55,(.44,.44,.44),1,t1-.2,'ALLOSAURUS?'),(.35,(.40,.36,.48),-1,t2,'?'),(3.65,(.44,.50,.38),1,t2+.35,'?'))):
        n=hayalet(f'sl{i}',(.010,.008,.010),1.,.01,1.,0.,ac=lambda t,ti=ti:.96*yum(ti,ti+.6,t));o=ver('et_allo',n);o.matrix_world=M((x,2.4,0),(0,0,0 if sy>0 else PI),s);yz(ad,(x+(.25 if sy>0 else -.25),2.4,2.75*s[2]+.30),ti+.3,boy=46 if i==0 else 80)
    kam([(-.5,-6.9,1.8),(.5,-6.2,1.35)],[(.45,1.0,.75),(.5,1.,.75)],31,8.,T)
@sahne
def b36(): # on dokuz yaralı kemik
    T=SURE['b36'];allo_();zemin(-.03);karanlik((-.3,0,1.4),2.8,1300,1200);isik('AREA',(0,-6,3.5),(0,0,1.4),260,(1,.9,.75),2.5);v=np.load('veri/allo.npz')['v'];r=np.random.RandomState(6);Q=[]
    for (a,b,c,d),n in(((.6,2.0,1.1,1.9),6),((-3.6,-.9,1.6,2.1),5),((.6,1.1,.0,.15),3),((1.5,1.9,.8,1.3),2),((-.5,.4,1.5,2.1),2),((2.3,2.6,2.1,2.5),1)):
        s=v[(v[:,0]>a)&(v[:,0]<b)&(v[:,2]>c)&(v[:,2]<d)&(v[:,1]<np.median(v[:,1])-.03)]
        for _ in range(n):
            for _ in range(60):
                q=s[r.randint(len(s))]
                if all(np.linalg.norm(q-z)>.22*(1 if c>.2 else .3) for z in Q):break
            Q.append(q)
    assert len(Q)==19;Q=np.array(Q);tt=.35+np.arange(19)*(T-1.5)/19;R=np.full(19,1.);tane('n',lambda t:np.where((t>=tt)[:,None],Q-[0,.02,0],[0,0,-50]),np.full(19,.042),parla('n',(1,.10,.04),9.))
    yz(lambda t:str(int((t>=tt).sum())),(.87,.66),.35,boy=170,renk=KIR);yz('INJURED BONES',(.87,.79),.35,boy=40);kam([(-1.8,-8.8,2.),(-.3,-7.9,1.6)],[(-.6,0,1.3),(-.5,0,1.3)],40,5.6,T)
@sahne
def b37(): # kaburgalardan şişmiş ayak parmağına
    T=SURE['b37'];allo_();n=N('yer');ag('yer',[[-9,-9,0],[9,-9,0],[9,9,0],[-9,9,0]],[[0,1,2,3]],[n.bag(Base_Color=(.05,.042,.036),Roughness=.7)]);p=np.array([.86,-.52,.035]);t1,t2=an('b37','toe'),an('b37','weight');karanlik((.8,0,.9),2.1,1100,900);isik('AREA',(1.6,-3.,2.),(1.2,0,1.4),70,(1,.9,.78),1.);isik('AREA',(1.9,-1.9,.8),p,18,(1,.9,.78),.5)
    q=N('sis_');m=q.bag(Base_Color=(.42,.10,.055),Roughness=.45,Emission_Color=(1,.10,.03),Emission_Strength=zd(q,lambda t:.05+.35*ss(t1-.4,t1+.2,t)*(.6+.4*math.sin(t*5))),Normal=q.kab(q.gur(38.,6.),.7,.008));o=ag('sis',_iv_kure(40,28)*[.085,.052,.050],_KF,[m]);har(o,lambda t:M(p,(0,0,-.1),1+.04*math.sin(t*5)));km=parla('ok',(1,.3,.07),1.5);vur=lambda t:max(0,t-t2+.25)%.95
    O=grup(lambda t:M((p[0],p[1],p[2]+.09+.22*(1-yum(0,.28,vur(t)))),(0,0,0),1. if t>t2-.25 else .001),ok((0,0,.30),(0,0,0),.012,km));yz('BROKEN RIBS',(1.35,-.35,1.45),.35,2.1,boy=48,kay=(200,-150));yz('INFECTED TOE',p,t1,boy=50,kay=(330,150),renk=KIR)
    def f(t):u=yum(1.3,t1+.2,t);v=yum(t1,T+.5,t);return lerp(lerp((2.4,-3.4,1.75),(2.0,-2.05,.55),u),(1.7,-1.75,.42),v),lerp((1.25,-.1,1.42),p+[0,0,.10],u),lerp(40,50,u),4.
    kamera(f)
@sahne
def b38(): # yaralı kemik fotoğrafları art arda düşer
    T=SURE['b38'];a=ahsap((.12,.07,.04),(.05,.028,.015));kutu((0,0,-.03),(2.,1.4,.03),a,0);gok(None,renk=(.012,.012,.014));isik('AREA',(-.8,.9,1.5),(0,0,0),34,(1,.86,.66),.5);isik('AREA',(1.2,-1.2,1.),(0,0,0),7,(.6,.75,1),1.)
    kes=lambda f,b,ad:(lambda im:im.crop([int(im.width*b[0]),int(im.height*b[1]),int(im.width*b[2]),int(im.height*b[3])]).resize((900,600)).save(f'bl/doku/{ad}.png'))(Image.open(f).convert('RGB'));os.makedirs('bl/doku',exist_ok=True)
    for i,(f,b,x,y,r) in enumerate((('../kare/g24.jpg',(.12,.46,.36,.745),-.52,.16,.22),('../kare/g17.jpg',(.35,.385,.65,.74),.50,.20,-.20),('../kare/g24.jpg',(.40,.38,.62,.64),-.30,-.22,-.12),('../kare/g28.jpg',(.12,.04,.90,.964),.36,-.20,.15),('../kare/g13.jpg',(.32,.218,.98,1.),.02,.0,-.04))):
        kes(f,b,f'ft{i}');c=[resim(f'bl/doku/ft{i}.png',.52,.12,yer=(0,-.003,0)),kutu((0,0,0),(.285,.0022,.20),duz('kg',(.80,.78,.72),.6),.001)];t0=.15+i*.55;grup(lambda t,x=x,y=y,r=r,t0=t0,i=i:Matrix.Translation((x,y,.005+i*.006+.9*(1-yum(t0,t0+.42,t))))@Matrix.Rotation(r+.5*(1-yum(t0,t0+.42,t)),4,'Z')@Matrix.Rotation(-PI/2+.35*(1-yum(t0,t0+.42,t)),4,'X'),c)
    halka2((.02,-.03,.04),150,T-1.2);kam([(.1,-1.15,1.75),(.02,-.55,1.35)],[(0,0,0),(.01,.0,0)],40,8.,T)
@sahne
def b39(): # HUNT mı CARCASS mı
    T=SURE['b39'];m=kil('ta',(.30,.11,.06));m2=kil('tb',(.12,.18,.20));P=[]
    for s,k in(('HUNT',m),('CARCASS',m2)):b=kutu((0,0,-.70),(.40,.10,.13),k,.02);P.append([b])
    sl=lambda t:-.10+.09*math.sin(2.6*t)*math.exp(-.25*t);[yz(w,lambda t,y=y:(y*1.25*math.cos(sl(t)),-.13,1.05+y*1.25*math.sin(sl(t))),-.3,boy=40) for w,y in(('HUNT',-1),('CARCASS',1))];terazi(sl,P[0],P[1],metal((.40,.42,.45),.25));zemin(0,(.03,.035,.042));stu((0,-.2,1.1),1.9,.9);isik('AREA',(0,-5,2.4),(0,0,1),150,(1,.95,.88),1.6);kam([(.7,-5.0,1.5),(.1,-4.4,1.25)],[(0,0,1.15),(0,0,1.12)],40,5.6,T)
@sahne
def b40(): # üst üste yüzlerce kemik
    T=SURE['b40'];r=np.random.RandomState(4);ms=[fosil(f'y{i}',a,b,c,9.) for i,(a,b,c) in enumerate((((.20,.13,.085),(.07,.045,.03),(.34,.25,.17)),((.30,.19,.11),(.11,.07,.04),(.48,.36,.24)),((.14,.10,.08),(.05,.035,.03),(.27,.20,.15))))]
    K=[ver('kemik',ms[0],None,DEL+[0,0,.2]),ver('omur',ms[1]),ver('omur',ms[2])];s=np.linspace(0,1,24);K.append(tup(np.c_[s*.9-.45,.05*np.sin(s*PI),0*s],.034+.05*(np.abs(s-.5)*2)**5,ms[1],18));K.append(tup(np.c_[np.cos(s*2.1)*.42,0*s,np.sin(s*2.1)*.42-.3],.017*(1-.5*s),ms[2],10));K.append(tup(np.c_[s*.55-.27,0*s,.0*s],.022+.028*(np.abs(s-.5)*2)**4,ms[0],14));K.append(kivri(.16,.028,ms[1],1.2,.5))
    B=[o.data for o in K];[bpy.data.objects.remove(o) for o in K];w=[.10,.2,.15,.16,.20,.14,.05]
    for i in range(620):
        x=r.uniform(-1.2,6.6);y=r.normal(0,1.15);z=.30*abs(y)**1.2-.02+r.uniform(0,.16)
        if abs(y)<.30 and z>.17:z=.1*r.rand()
        o=bpy.data.objects.new('k',B[r.choice(7,p=w)]);bpy.context.scene.collection.objects.link(o);o.matrix_world=M((x,y,z),(r.normal(0,.5),r.normal(0,.35),r.uniform(0,6.28)),r.uniform(.8,1.35))
    n=N('top');ag('yer',[[-9,-9,-.05],[14,-9,-.05],[14,9,-.05],[-9,9,-.05]],[[0,1,2,3]],[n.bag(Base_Color=n.mix(n.ara(n.gur(5.,9.),.3,.7),(.07,.05,.038),(.14,.10,.07)),Roughness=.95,Normal=n.kab(n.gur(24.,9.),1.,.03))]);gok(None,renk=(.012,.012,.015));isik('AREA',(4,-2.5,3.2),(2.4,0,.2),190,(1,.80,.55),.7);isik('AREA',(-1.,2.6,2.),(2,0,.2),110,(.5,.68,1),1.3);kam([(-1.6,-.05,.75),(2.6,.05,.62)],[(1.2,0,.20),(5.2,0,.22)],30,2.8,T)
@sahne
def b41(): # omurda 1,5 inçlik eksik
    T=SURE['b41'];ver('omur_eksik',fosil('om',(.31,.20,.125),(.12,.075,.045),(.52,.40,.27),14.));stu((0,0,.05),.45,1.2);isik('AREA',(.1,-.6,.7),(0,-.05,.03),4,(1,.93,.85),.3);c=np.array([-.028,-.125,.04]);olc(c+[0,-.021,.004],c+[0,.021,.004],'1.5 INCHES',.7,boy=56,yan=(480,-150));kam([(-.42,-.62,.42),(-.32,-.50,.44)],[(0,-.02,.04),(-.005,-.06,.04)],52,8.,T)
@sahne
def b42(): # çizim: diken boşluğa oturur
    T=SURE['b42'];gok(None,renk=(.012,.035,.075));m=hayalet('ciz',(.80,.92,1.),1.5,1.7,.02,.85);ver('omur_eksik',m);t1=an('b42','fit',yedek=T-1.6);d=kivri(.34,.0225,hayalet('dc',(1,.55,.2),1.8,1.4,.05,.85),.05,k=30);c=np.array([-.028,-.125,.03]);har(d,lambda t:Matrix.Translation((c[0],c[1],c[2]-.21-.32*(1-yum(1.6,t1,t))))@Matrix.Rotation(-PI/2,4,'Y'));z=parla('iz',(.12,.30,.55),.4)
    for i in range(-14,15):kutu((.40,i*.05,.05),(.0004,.0004,.9),z,0);kutu((.40,0,.05+i*.05),(.0004,.9,.0004),z,0)
    yz('IT FIT',(.80,.18),t1+.1,boy=92,renk=TUR);don((-.01,-.05,.03),.85,PI+.75,PI+.25,.20,50,11.,T,.34)
@sahne
def b43(): # boyun plakası döner, U biçimli eksik
    T=SURE['b43'];p=ver('plaka',fosil('pl',(.36,.24,.155),(.15,.095,.058),(.56,.44,.31),7.));t1=an('b43','U',yedek=2.8);har(p,lambda t:Matrix.Rotation(lerp(-1.5,.12,yum(-.6,t1+.2,t)),4,'Z'));stu((0,0,.02),.62,1.2);isik('AREA',(.5,-1.,.6),(0,0,.03),5.5,(1,.92,.82),.35);a=np.linspace(PI*.42,PI*1.62,40);cc=np.array([.105*math.cos(.12),.105*math.sin(.12)-.02,.075])
    def f(d,t,w,h):
        k=_al(t,t1+.1,99);o=w/1920
        if k<=0:return
        e=int(2+38*yum(t1+.1,t1+.9,t));Q=[izd(cc+[math.cos(x)*.045,0,math.sin(x)*.045],t) for x in a[:e]];d.line([(x*w,y*h) for x,y in Q],fill=(*TUR,int(255*k)),width=max(1,round(8*o)),joint='curve')
    YZ.append(f);yz('U-SHAPED BITE?',(.79,.20),t1+.7,boy=50,renk=TUR);kam([(-.12,-1.28,.16),(.06,-1.02,.09)],[(0,0,.025),(.015,0,.03)],50,8.,T)
@sahne
def b44(): # çenenin önü U'ya oturur
    T=SURE['b44'];ver('plaka',fosil('pl',(.36,.24,.155),(.15,.095,.058),(.56,.44,.31),7.));v=np.load('veri/allo.npz')['v'];uc=v[v[:,0]>v[:,0].max()-.03].mean(0);hz=v[(v[:,0]>2.5)][:,2];mz=uc[2];k=.42;q=kesik('allo',muze(),lambda v:v[:,0]>2.35,lambda v:(v-uc)*k,c=True);t1=T-.9;e=Vector((.062,0,.085));har(q,lambda t:Matrix.Translation(e+Vector((.42,0,.30))*(1-yum(.2,t1,t)))@Matrix.Rotation(PI-.55,4,'Y')@Matrix.Rotation(PI/2,4,'X'));stu((.12,0,.12),.7,1.2);isik('AREA',(.3,-1.2,.7),(.1,0,.1),7,(1,.93,.85),.4);kam([(.18,-1.35,.30),(.12,-1.05,.18)],[(.14,0,.12),(.10,0,.11)],46,8.,T)
def ellibir(): # 51 diken: 6 sıra; numara, konum
    return [((j-4)*.155,-(i-2.5)*.150) for i in range(6) for j in range(9)][:51]
def dkn_ag(mt,kirik=False):
    o=ver('diken',mt);v=np.load('veri/diken.npz')['v'].astype(float).copy();v[:,2]-=.02
    if kirik:s=v[:,0]>.115;c=.115;k=v[s];d=k[:,0]-c;v[s,0]=c+d*.16;w=np.sqrt(np.clip(1-(d/.106)**2,0,1));m=v[(v[:,0]>c-.006)&(v[:,0]<c+.002)][:,1:].mean(0);v[s,1:]=m+(v[s,1:]-m)*(1.0+.9*(d/.106))[:,None]*w[:,None]
    o.data.vertices.foreach_set('co',v.astype(np.float32).ravel());o.data.update();return o
KIRIK=(4,13,24,33,47)
def tepsi(f51): # siyah kadife üstünde dizili dikenler
    P=ellibir();m=fosil('dk',(.33,.22,.135),(.13,.08,.05),(.55,.42,.29),20.);A=dkn_ag(m).data;B=dkn_ag(fosil('dkk',(.40,.26,.15),(.16,.10,.055),(.62,.48,.33),20.),True).data
    for o in list(bpy.context.scene.collection.objects):
        if o.type=='MESH':bpy.data.objects.remove(o)
    for i,(x,y) in enumerate(P):o=bpy.data.objects.new('d',B if i in KIRIK else A);bpy.context.scene.collection.objects.link(o);har(o,lambda t,i=i,x=x,y=y:f51(t,i,x,y))
    n=N('kad');ag('kad',[[-4,-4,-.03],[4,-4,-.03],[4,4,-.03],[-4,4,-.03]],[[0,1,2,3]],[n.bag(Base_Color=(.012,.013,.018),Roughness=.9)]);gok(None,renk=(.012,.013,.016))
@sahne
def b45(): # elli bir diken
    T=SURE['b45'];t0=lambda i:i*.016-.15;tepsi(lambda t,i,x,y:M((x,y,.6*(1-yum(t0(i),t0(i)+.4,t))),(0,0,PI/2),.40*max(.001,yum(t0(i),t0(i)+.2,t))));isik('AREA',(-1.1,.6,1.1),(0,0,0),22,(1,.84,.62),.4);isik('AREA',(1.2,-.8,.8),(0,0,0),9,(.55,.72,1),.7);yz('51 SPIKES',(.5,.5),.5,boy=170);kam([(.1,-.55,1.60),(0,-.12,1.50)],[(0,0,0),(0,-.01,0)],38,8.,T)
@sahne
def b46(): # beşinin ucu kırık ve yuvarlanmış
    T=SURE['b46'];t1=an('b46','five');k={j:i for i,j in enumerate(KIRIK)}
    def f(t,i,x,y):
        if i not in k:return M((x,y,0),(0,0,PI/2),.40)
        u=yum(.4+k[i]*.12,t1-.0+k[i]*.12,t);X=(k[i]-2)*.185;return Matrix.Translation(Vector(lerp((x,y,0),(X,-.34,.66),u)))@Matrix.Rotation(PI/2,4,'Z')@Matrix.Rotation(-.55*u,4,'Y')@Matrix.Rotation(.5*math.sin(t*1.1+i)*u,4,'X')@Matrix.Scale(lerp(.40,.72,u),4)
    tepsi(f);isik('AREA',(-1.1,.6,1.5),(0,-.2,.6),44,(1,.84,.62),.4);isik('AREA',(1.2,-1.2,1.),(0,-.1,.4),13,(.6,.75,1),.7);t2=an('b46','healed',yedek=T-1.2)
    yz('5 BROKEN TIPS',(.5,.10),t1,boy=66,renk=TUR);yz('ALL HEALED OVER',(.5,.90),t2,boy=52);kam([(.05,-1.0,1.55),(0,-1.05,1.28)],[(0,-.03,.10),(0,-.16,.42)],38,5.6,T)
@sahne
def b47(): # diken eğri girer, bükülür, ucu kopar
    T=SURE['b47'];km=fosil('lv',(.40,.28,.18),(.18,.11,.065),(.62,.49,.34),11.);ver('levha_kesit',km);t1,t2=an('b47','angles'),an('b47','snap');dm=fosil('dks',(.55,.45,.30),(.25,.18,.11),(.75,.65,.48),26.);L,r=.34,.033;s=np.linspace(0,1,60);kr=.62 # kr: kopma yeri
    y0=lambda t:-.62+.335*yum(.3,t1-.2,t);def_=lambda t:.16+.34*yum(t1-.1,t2,t)
    R=lambda q:r*(1-q*.985)**.85
    def yarim(a,b,uc):
        q=np.linspace(a,b,34);w=R(q);rr=np.random.RandomState(3);A=np.arange(24)*2*PI/24;f=[[i*24+j,i*24+(j+1)%24,(i+1)*24+(j+1)%24,(i+1)*24+j] for i in range(33) for j in range(24)];zz=rr.normal(0,.010,24)
        def g(t):
            e=def_(t)*(1 if t<t2 else (.0 if uc==0 else 1));th=.16+(e-.16)*np.clip((1-q)/(1-kr),0,1)**1.5 if uc==0 else np.full(34,.16);G=yum(t2,t2+1.1,t) if uc==0 and t>=t2 else 0;c=np.array([.0,.0]);kx=np.zeros((34,2));u=np.stack([np.sin(-th),np.cos(th)],1);d=np.diff(q,prepend=q[0])*L;kx=np.cumsum(u*d[:,None],0);ref=kx[-1] if uc==0 else kx[0];ucp=np.array([math.sin(-.16),math.cos(.16)]);k0=np.array([.0,.035])-ucp*(1-kr)*L*.72;kx=kx-ref+k0-(ucp*.24*G);n=np.stack([u[:,1],-u[:,0]],1);z=np.outer(w,np.sin(A));xx=np.outer(w,np.cos(A));P=np.stack([kx[:,0][:,None]+n[:,0][:,None]*xx,kx[:,1][:,None]+n[:,1][:,None]*xx,z-.0],-1);m=0 if uc else -1;P[m,:,:2]+=np.outer(zz,ucp);return P.reshape(-1,3)+[0,-(1-yum(.3,t1-.2,t))*.30,0]
        return dyn(ag('yr',g(0),f,[dm]),g)
    yarim(0,kr,0);yarim(kr,1,1);rn=np.random.RandomState(2);c=rn.normal(0,.008,(50,3))+[.0,-.04,.02];w=rn.normal(0,.22,(50,3))+[0,-.15,.25];p=tane('kr',lambda t:c+w*max(0,t-t2)*math.exp(-max(0,t-t2)*.8),rn.uniform(.0008,.003,50),dm);gor(p,lambda t:t2<=t<t2+1.6)
    stu((0,-.05,0),.55,1.2);isik('AREA',(.15,-.25,.95),(0,-.05,0),5.5,(1,.94,.86),.35);yz('STUCK',(.76,.22),t1+.3,t2-.1,boy=60);yz('SNAP',(.76,.22),t2+.05,boy=92,renk=KIR);kam([(.10,-.34,.80),(.03,-.20,.62)],[(0,-.10,0),(0,-.06,0)],46,8.,T)
@sahne
def b48(): # test düzeneği: diken bloğu deler
    T=SURE['b48'];km=fosil('lv',(.40,.28,.18),(.18,.11,.065),(.62,.49,.34),11.);t1=.85;d=kutu((0,0,0),(.15,.0255,.105),km,.018);gor(d,lambda t:t<t1);o=ver('levha_delik',km);gor(o,lambda t:t>=t1);c=metal((.30,.32,.35),.32);[kutu((x,0,0),(.022,.05,.17),c,.004) for x in(-.165,.165)];kutu((0,0,-.18),(.30,.09,.015),c,.004);y=lambda t:-.50+.16*yum(-.2,t1+.05,t)+.13*yum(t1-.1,T+.3,t);s=kivri(.36,.030,boynuz(),0.,k=36);m=cubuk((-.32,0,0),(.01,0,0),.026,c,40);m2=cubuk((-.7,0,0),(-.32,0,0),.045,c,40);grup(lambda t:Matrix.Translation((0,y(t),0))@Matrix.Rotation(PI/2,4,'Z'),s,m,m2)
    r=np.random.RandomState(1);n=160;c0=r.normal(0,.012,(n,3))*[1,.2,1]+[0,.03,0];w=r.normal(0,.10,(n,3))+[0,.30,.05];p=tane('kr',lambda t:c0+w*max(0,t-t1)*np.exp(-max(0,t-t1)*.5)+np.array([0,0,-.05])*max(0,t-t1)**2,r.uniform(.0008,.006,n)**1.,km);gor(p,lambda t:t>=t1);bej((0,0,0),.6,.62,(.22,.25,.28));isik('AREA',(.6,.7,.4),(0,.05,0),7,(1,.85,.65),.2);kam([(.52,.62,.26),(.46,.50,.17)],[(0,0,0),(0,.0,0)],48,5.6,T)
# --- sayısal kuyruk modelleri ---
def yayl(c,r,a0,a1,e1,e2,mt,k=.008):a=np.linspace(a0,a1,40);return tup(np.array([np.array(c)+r*(math.cos(x)*np.array(e1)+math.sin(x)*np.array(e2)) for x in a]),k,mt,8)
def telkuyruk(poz,renk=(.35,.85,1.)):return stego(hayalet('ti',renk,1.1,1.2,.12,.6),poz,mas=lambda v:v[:,0]<-.55),stego(tel('tl',renk,1.0,.0012,.0),poz,'et_stego',mas=lambda v:v[:,0]<-.55)
def yelpaze(c,r,a,renk,z0=0.,ad='yel'): # iki yana a kadar açılan saydam yelpaze
    x=np.linspace(PI-a,PI+a,50);n=N(ad);m=cikis(n,n('MixShader',{0:.16,1:n('BsdfTransparent').outputs[0],2:n('Emission',{'Color':renk,'Strength':1.2}).outputs[0]}).outputs[0]);return ag(ad,np.vstack([[c],np.c_[c[0]+r*np.cos(x),c[1]+r*np.sin(x),np.full(50,c[2])]]),[[0,i,i+1] for i in range(1,50)],[m])
@sahne
def b49(): # az oynayan kuyruk: yana biraz, yukarı birkaç derece
    T=SURE['b49'];mavi(1.1);t1,t2=3.2,an('b49','up',yedek=T-1.5);y=lambda t:.42*math.sin(2.2*t)*(1-ss(t2-.5,t2,t));p=lambda t:.10*math.sin(3.*t)*ss(t2-.3,t2+.2,t);poz=lambda t:(np.full(NK,y(t)/NK),np.full(NK,p(t)/NK),np.zeros(NK));telkuyruk(poz);izgarali(0,8);c=KK[0];o1=yayl(c+[0,0,-.02],2.75,PI-.26,PI+.26,(1,0,0),(0,1,0),parla('y1',(1,.45,.12),1.5));gor(o1,lambda t:t>t1-.2);o2=yayl(c+[0,.13,0],2.95,PI-.06,PI+.06,(1,0,0),(0,0,1),parla('y2',(1,.45,.12),1.5));gor(o2,lambda t:t>t2)
    yz('THE NUMBERS ON ONE TAIL',(.5,.10),an('b49','numbers'),an('b49','hard')-.5,boy=50);yz('HARD ENOUGH FOR BONE',(.5,.10),an('b49','hard')-.2,boy=54,renk=TUR)
    def f(t):u=yum(t2-1.3,t2+.4,t);return lerp((-4.6,-3.2,5.),(-2.6,-5.6,2.3),u)+np.array([.10*t,0,0]),(-1.9,-.1,1.9),38,11.
    kamera(f)
@sahne
def b50(): # dar koninin içinde kalan kuyruk
    T=SURE['b50'];mavi(1.1);poz=lambda t:(np.full(NK,.30*math.sin(2.8*t)/NK),np.full(NK,.07*math.cos(2.3*t)/NK),np.zeros(NK));telkuyruk(poz);izgarali(0,8);c=KK[0]+[.1,0,0];n=hayalet('kn',(1,.10,.05),1.4,1.6,.05,.5);k=32;a=np.arange(k)*2*PI/k;L=3.3;o=ag('koni',np.vstack([[c],np.c_[np.full(k,c[0]-L),c[1]+np.cos(a)*L*.30,c[2]+.12+np.sin(a)*L*.14]]),[[0,1+i,1+(i+1)%k] for i in range(k)],[n]);har(o,lambda t:Matrix.Translation(Vector(c))@Matrix.Diagonal((max(.01,yum(.3,1.3,t)),1,1,1))@Matrix.Translation(-Vector(c)));tup(np.vstack([np.c_[np.full(k+1,c[0]-L),c[1]+np.cos(np.r_[a,0])*L*.30,c[2]+.12+np.sin(np.r_[a,0])*L*.14]]),.010,parla('kc',(1,.12,.05),1.5),8);yz('SIDE TO SIDE: A LITTLE',(.5,.09),an('b50','little')-.2,boy=54,renk=KIR);yz('UP AND DOWN: A FEW DEGREES',(.5,.91),an('b50','degrees')-.5,boy=54,renk=KIR);kam([(-6.8,-2.6,3.1),(-5.4,-4.4,2.6)],[(-1.9,0,1.9),(-2.,0,1.95)],38,11.,T)
@sahne
def b51(): # yan profil: kuyruğun dar konisi göğse varır, yaranın altına inemez
    T=SURE['b51'];mavi(1.1);a=lambda t:.07*math.sin(2.6*t);poz=lambda t:(np.zeros(NK),np.full(NK,a(t)/NK),np.zeros(NK));telkuyruk(poz);m=Matrix.Translation((-6.45,0,0))
    for o in(ver('et_allo',hayalet('ae',(.40,.66,1.),.8,2.,.02,.42)),ver('allo',hayalet('ai',(.7,.85,1.),.8,1.4,.03,.34))):o.matrix_world=m
    izgarali(0,8);d=np.array(m@Vector(H));c=KK[0];R=3.0;x=np.linspace(-.13,.13,24);y=np.c_[c[0]-R*np.cos(x),0*x+.25,c[2]+R*np.sin(x)+.03];n=N('kon');q=cikis(n,n('MixShader',{0:zd(n,lambda t:.17*yum(.2,.9,t)),1:n('BsdfTransparent').outputs[0],2:n('Emission',{'Color':(1,.45,.10),'Strength':1.1}).outputs[0]}).outputs[0]);ag('kon',np.vstack([[[c[0],.25,c[2]]],y]),[[0,i,i+1] for i in range(1,24)],[q]);k=parla('ke',(1,.45,.10),1.5);e=[tup(np.linspace([c[0],.25,c[2]],y[j],12),.012,k,8) for j in(0,-1)]+[tup(y,.012,k,8)];gor(e,lambda t:t>.55)
    halka2(tuple(d),44,.9,renk=KIR);b=parla('ok2',(1,.12,.05),1.5);O=ok(d-[0,0,.95],d-[0,0,.10],.022,b);gor(O,lambda t:t>1.5);yz('THE TAIL ONLY REACHES HERE',(.70,.13),.6,boy=46,renk=TUR);yz('THE STAB CAME FROM HERE',(.47,.90),1.6,boy=46,renk=KIR);kam([(-4.6,-14.6,1.55),(-4.5,-13.4,1.5)],[(-4.6,0,1.50),(-4.5,0,1.45)],50,64.,T)
def kentmt():return hayalet('kn',(.45,.90,1.),1.1,1.3,.10,.6),hayalet('kd',(1,.40,.08),.95,1.2,.35,.6)
duzk=lambda a=0.,b=0.,n=25:(np.full(n,a/n),np.full(n,b/n))
@sahne
def b52(): # Kentrosaurus kuyruğu ekranda parça parça kurulur
    T=SURE['b52'];mavi(1.2);n=26;Kentro(*kentmt(),lambda t:duzk(.12*math.sin(1.5*t),-.10),kok=(1.1,0,1.1),kur_=lambda t:ss(0,.35,t-.1-np.arange(n)*.068));izgarali(0,8);yz('KENTROSAURUS TAIL',(.5,.11),.4,boy=58,renk=MAV);yz('COMPUTER MODEL',(.5,.18),.7,boy=34);kam([(.9,-3.8,1.9),(-.7,-3.9,1.55)],[(.0,0,1.05),(-.15,0,1.05)],40,11.,T)
@sahne
def b53(): # kas katmanları eklenir
    T=SURE['b53'];mavi(1.2);t1=an('b53','muscles');t0=an('b53','stiff');a=lambda t:duzk(.75*math.sin(1.9*(t-t0))*ss(t0-.3,t0+.8,t),-.10);Kentro(*kentmt(),a,kok=(1.1,0,1.1),kas=(hayalet('ks',(1,.12,.07),1.2,1.2,.16,.55),lambda t:.45+.35*ss(t0,t0+.5,t)*0+.62*yum(t1-.5,t1+.6,t)));izgarali(0,8);yz('TOO STIFF',(.27,.11),t0,boy=56);yz('MUSCLES TOO SMALL',(.70,.11),t1,boy=56,renk=KIR);kam([(2.9,-2.7,1.9),(1.3,-3.5,1.7)],[(.35,0,1.08),(.1,0,1.08)],40,11.,T)
@sahne
def b54(): # üstten: yarım daireyi tarar
    T=SURE['b54'];mavi(1.2);w=lambda t:PI/2*math.cos(PI*np.clip((t-.6)/(T-1.7),0,1));f=lambda t:1.25*w(t);kt=Kentro(*kentmt(),lambda t:(np.r_[np.full(12,f(t)*.80/12),np.full(13,f(t)*.0/13)],np.zeros(25)),kok=(0,0,1.1));izgarali(0,8);c=np.array([.0,0,.9]);n=N('yl');q=n('SeparateXYZ',{0:n.obj()});aci=n.mt('ARCTAN2',q.outputs[1],n.mt('MULTIPLY',q.outputs[0],-1.));k=n.ara(n.mt('SUBTRACT',zd(n,lambda t:math.atan2(*(lambda u:(u[1],-u[0]))(kt.uc(t)))),aci),0,.02);k=n.mt('MULTIPLY',k,.22);m=cikis(n,n('MixShader',{0:k,1:n('BsdfTransparent').outputs[0],2:n('Emission',{'Color':(1,.5,.15),'Strength':1.3}).outputs[0]}).outputs[0]);x=np.linspace(PI/2,1.5*PI,70);ag('yel',np.vstack([[c],np.c_[2.55*np.cos(x),2.55*np.sin(x),np.full(70,.9)]]),[[0,i,i+1] for i in range(1,70)],[m]);tup(np.c_[2.58*np.cos(x),2.58*np.sin(x),np.full(70,.9)],.010,parla('ky',(1,.5,.15),3.),8)
    yz('THE WHOLE HALF CIRCLE',(.76,.90),an('b54','half'),boy=54,renk=TUR);kam([(-.6,-1.0,8.2),(-.75,-.45,7.4)],[(-.7,0,.9),(-.8,0,.9)],36,11.,T)
@sahne
def b55(): # kaburga modeli çatlar
    T=SURE['b55'];mavi(1.2);t1=an('b55','break',yedek=1.6);t1=min(t1,T-.9);y=lambda t:lerp(1.35,-.12,yum(t1-.55,t1+.12,t));Kentro(*kentmt(),lambda t:duzk(y(t),0.),kok=(1.75,0,1.1));m=hayalet('kb',(.95,.95,.88),1.4,1.,.25,.6);r=np.random.RandomState(1)
    for i in range(7):
        x0=-1.15+i*.17;s=np.linspace(0,1,40);P=np.c_[0*s,-.28*np.sin(s*PI*.95),1.55-.95*s]
        for a,b,g in((0,.5,1),(.5,1,-1)):
            q=(s>=a-1e-6)&(s<=b+.02);o=tup(P[q]-P[20],.021,m,12);ds=abs(i-3);har(o,lambda t,g=g,x0=x0,ds=ds:Matrix.Translation(Vector((x0,0,0))+Vector(P[20]))@Matrix.Rotation(g*.42*max(0,1-ds*.3)*yum(t1,t1+.22+.05*ds,t),4,'X'))
    c=r.normal(0,.03,(70,3))+[-.62,-.26,1.08];w=r.normal(0,.6,(70,3))+[0,.6,.3];p=tane('kr',lambda t:c+w*max(0,t-t1)*math.exp(-max(0,t-t1)*1.4),r.uniform(.002,.008,70),parla('kt',(1,.8,.5),2.5));gor(p,lambda t:t>=t1);izgarali(0,8);yz('ENOUGH TO BREAK RIBS',(.5,.90),t1,boy=54,renk=KIR);kam([(.9,-3.6,2.2),(.4,-3.1,1.8)],[(-.2,-.2,1.1),(-.3,-.2,1.1)],38,11.,T)
def ibre(cx,cy,r,mx,fn,t0=.2): # hız göstergesi
    def f(d,t,w,h):
        k=int(255*_al(t,t0,99));o=w/1920;x,y,R=cx*w,cy*h,r*o;v=fn(t);d.arc([x-R,y-R,x+R,y+R],150,390,fill=(*BEJ,k),width=max(1,round(5*o)));d.arc([x-R,y-R,x+R,y+R],150,150+240*v/mx,fill=(*TUR,k),width=max(2,round(16*o)))
        for i in range(11):a=math.radians(150+24*i);d.line([(x+math.cos(a)*R*.86,y+math.sin(a)*R*.86),(x+math.cos(a)*R*.95,y+math.sin(a)*R*.95)],fill=(*BEJ,k),width=max(1,round(4*o)))
        a=math.radians(150+240*v/mx);d.line([(x+math.cos(a)*R*.62,y+math.sin(a)*R*.62),(x+math.cos(a)*R*.84,y+math.sin(a)*R*.84)],fill=(*KIR,k),width=max(1,round(9*o)));d.text((x,y),f'{v:.0f}',font=yf(max(8,round(r*.62*o))),fill=(*BEJ,k),anchor='mm');d.text((x,y+r*.48*o),'MPH',font=yf(max(8,round(r*.2*o))),fill=(*BEJ,k),anchor='mm')
    YZ.append(f)
@sahne
def b56(): # en sert savuruş: 90 mil
    T=SURE['b56'];mavi(1.2);t1=an('b56','90');w=lambda t:1.45*math.cos(PI*2*np.clip(t/T,0,1)**1.7*1.5);Kentro(*kentmt(),lambda t:(np.linspace(1.7,.3,25)*w(t)/25,np.zeros(25)),kok=(.9,0,1.1));izgarali(0,8);ibre(.80,.32,190,100,lambda t:89*yum(.3,t1+.15,t));kam([(-4.4,-2.2,2.6),(-3.9,-2.9,2.0)],[(-.5,-.35,1.05),(-.5,-.40,1.05)],34,8.,T)
@sahne
def b57(): # gerçek otoyol klibinde araba; diken kendi şeridinde hızla sollayıp çıkar
    T=SURE['b57'];t1=an('b57','faster');seffaf();bpy.context.scene.render.motion_blur_shutter=1.;gok(None,renk=(.30,.31,.34));isik('SUN',(-7,-3,3.2),(0,0,0),3.6,(1,.80,.56),.03);X=lambda t:-3.9+8.4*max(0.,(t-t1+.25)/1.35)**1.25
    g=ag('golge',[[-20,-9,0],[20,-9,0],[20,9,0],[-20,9,0]],[[0,1,2,3]],[duz('g',(.1,.1,.1),1.)]);g.is_shadow_catcher=True
    grup(lambda t:M((X(t),-4.7,.34),(0,0,.03)),kivri(1.75,.10,fosil('dky',(.34,.25,.15),(.16,.11,.065),(.50,.40,.27),9.),.10,k=30,x0=-.87));kl=video('../yeni/araba_t.mp4')
    ALT.append(lambda im,t:Image.alpha_composite(kl(t,im.size).convert('RGBA'),im).convert('RGB'));yz('CAR',(.36,.225),.3,boy=50);yz('SPIKE',lambda t:(X(t)+.05,-4.7,.66),t1-.1,t1+1.25,boy=54,renk=TUR);kamera(lambda t:((0,-10.3,1.5),(0,0,.92),50,64.))
@sahne
def b73(): # ağır çekim: diken Allosaurus kafatasını burnundan kırar
    T=SURE['b73'];t1=an('b73','crush');c=np.array([2.82,.20,2.28]);P=np.array([3.20,.36,2.262]);d=np.load('veri/allo.npz');v,f=d['v'].astype(float),d['f'];s=(v[:,0]>2.64)|(v[:,0]>2.57)&(v[:,2]<2.19);f=f[s[f].all(1)];m=v[f].mean(1);r=np.random.RandomState(4)
    ust=m[:,2]>2.185;yk=m[ust&(np.linalg.norm(m-P,axis=1)<.40)];S=yk[r.choice(len(yk),46,replace=False)];D=((m[:,None]-S[None])**2).sum(-1);k=D.argmin(1)+1;k[~ust|(np.linalg.norm(m-P,axis=1)+.05*np.sin(m@[61.,47.,53.])>.34)]=0 # 0: sağlam kalan; 1..46: kopan parçalar
    w,i=np.unique(np.c_[np.repeat(k,3),f.ravel()],axis=0,return_inverse=True);i=i.reshape(-1);V=v[w[:,1]];K=w[:,0];M_=np.array([V[K==q].mean(0) if (K==q).any() else P for q in range(47)]);n=M_-P;uz=np.linalg.norm(n,axis=1);n/=uz[:,None]+1e-6
    hz=(n*[.55,.55,.75]+r.normal(0,.10,(47,3))+[-.10,-.05,.10])*np.clip(1.15-uz*2.,.25,1.)[:,None]*.62;eks=r.normal(0,1,(47,3));eks/=np.linalg.norm(eks,axis=1)[:,None];don_=r.uniform(.3,1.3,47);gec=uz*.55;hz[0]=0;don_[0]=0
    o=ag('kafa',V,i.reshape(-1,3),[muze()]);a=o.data.attributes.new('renk','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[(d['c'][w[:,1]]/255.)**2.2,np.ones(len(V))].astype(np.float32).ravel())
    def g(t):
        q=V.copy();q[:,0]-=.085*yum(t1,t1+.6,t);s_=np.maximum(0.,t-t1-gec);y=(1-np.exp(-.75*s_))/.75
        for j in range(1,47):
            z=K==j
            if y[j]>0:R=np.array(Matrix.Rotation(don_[j]*y[j],3,Vector(eks[j])));q[z]=(q[z]-M_[j])@R.T+M_[j]+hz[j]*y[j]
        return q
    dyn(o,g);uc=lambda t:3.235+.95*(1-float(np.clip(t/t1,0,1))**2.2)-.36*(1-math.exp(-1.5*max(0.,t-t1)))
    grup(lambda t:Matrix.Translation((uc(t),.36,2.262))@Matrix.Rotation(PI,4,'Z')@Matrix.Translation((-1.02,0,0)),kivri(1.02,.075,fosil('dky',(.40,.29,.17),(.18,.12,.07),(.58,.46,.31),9.),.05,k=36));stu(c,1.05,1.1)
    p0=P+r.normal(0,.03,(170,3));h=np.c_[r.uniform(-.25,.45,170),r.normal(0,.28,170),r.normal(.10,.28,170)];kv=r.normal(0,1,(170,4,3))*(r.uniform(.03,.075,170)**2)[:,None,None];kf=(np.array([[0,1,2],[0,3,1],[1,3,2],[2,3,0]])[None]+np.arange(170)[:,None,None]*4).reshape(-1,3);g2=lambda t:((p0+h*max(0.,t-t1)*math.exp(-.35*max(0.,t-t1)))[:,None]+kv).reshape(-1,3);p=dyn(ag('krk',g2(0),kf,[fosil('krk',(.62,.50,.34),(.40,.30,.19),(.74,.62,.45),20.)]),g2);gor(p,lambda t:t>=t1)
    yz('ENOUGH TO CRUSH A SKULL',(.5,.90),an('b73','solid')-.1,boy=54,renk=KIR);kam([c+[.50,-2.05,.10],c+[.40,-1.75,.06]],[c+[.30,0,-.01],c+[.18,0,-.01]],42,5.6,T)
@sahne
def b74(): # açılış: kapak A'nın hareketli hali; yerden bakış, diken alttan girer
    T=SURE['b74'];mavi(.5);t1=1.15;lk=(DEL,lambda t:.10+.36*yum(t1-.05,t1+.45,t));ver('allo',hayalet('ai',(.80,.90,1.),1.6,1.,.14,.5,leke=lk));ver('et_allo',hayalet('ae',(.35,.62,1.),1.,2.,.02,.5,leke=lk))
    z=lambda t:-.95*(1-float(np.clip(t/t1,0,1))**2.4)+.03*yum(t1,t1+.1,t);grup(lambda t:Matrix.Translation(Vector(DEL)+Vector((0,0,z(t))))@Matrix.Rotation(-PI/2,4,'Y')@Matrix.Translation((-1.02,0,0)),kivri(1.02,.085,fosil('dk',(.70,.52,.32),(.38,.26,.15),(.86,.72,.52),12.),.06,k=36))
    isik('AREA',(.2,-1.6,.5),tuple(DEL-[0,0,.5]),70,(1,.82,.6),.6);isik('AREA',(2.,1.,.6),tuple(DEL-[0,0,.5]),60,(.5,.7,1),.6);kam([(1.62,-1.42,.12),(1.40,-1.20,.12)],[(.68,0,1.04),(.65,0,1.02)],25,16.,T)
@sahne
def b58(): # iki farklı kuyruk, boy farkı
    T=SURE['b58'];mavi(1.3);t1=an('b58','kentrosaurus');Kentro(*kentmt(),lambda t:duzk(.18*math.sin(1.6*t),-.05),L=1.9,kok=(1.05,-.9,.75));s=stego(hayalet('st',(.75,.95,.55),1.,1.3,.06,.5),lambda t:(np.full(NK,.12*math.sin(1.4*t+1)/NK),np.zeros(NK),np.zeros(NK)),mas=lambda v:v[:,0]<-.70);s.location=(1.75,.9,-.55);izgarali(0,8);yz('KENTROSAURUS',(.1,-.9,.42),t1,boy=48,renk=MAV);yz('STEGOSAURUS',(.1,.9,2.62),t1+.45,boy=48,renk=(190,240,140));kam([(-1.7,-5.8,2.5),(-.6,-5.4,2.1)],[(-.0,0,1.25),(.0,0,1.25)],40,11.,T)
@sahne
def b59(): # müze etiketi: numara ve koleksiyon boş
    T=SURE['b59'];im=Image.new('RGB',(1500,900),(238,230,210));d=ImageDraw.Draw(im);k=(42,34,28);d.rectangle([30,30,1470,870],outline=k,width=6);d.text((90,150),'Allosaurus, pubis',font=yf(96),fill=k,anchor='lm');d.text((90,280),'Albany County, Wyoming',font=yf(62),fill=k,anchor='lm');d.line([90,365,1410,365],fill=k,width=4)
    for y,s in((500,'Specimen no.'),(700,'Collection')):d.text((90,y),s,font=yf(66),fill=k,anchor='lm');d.line([620,y+42,1410,y+42],fill=(120,108,92),width=4)
    a=ahsap((.13,.075,.04),(.055,.03,.016));kutu((0,0,-.03),(2,1.4,.03),a,0);c=[resim(im,.60,.12,ad='etiket',yer=(0,-.004,0)),kutu((0,0,0),(.30,.003,.18),duz('kg',(.75,.70,.60),.7),.002)];grup(M((0,0,.008),(-PI/2,0,.10)),c);k_=kemik_((.10,.52,.12));k_.rotation_euler=(1.35,.1,1.2);gok(None,renk=(.012,.012,.014));isik('AREA',(-.6,.8,.9),(0,0,0),13,(1,.86,.66),.3);isik('AREA',(.8,-.8,.8),(0,0,0),4,(.6,.75,1),.8);t1,t2=an('b59','number'),an('b59','collection');R=Matrix.Rotation(.10,4,'Z');q=lambda x,y:tuple(R@Vector((x/1500*.6-.3,.18-y/900*.36,.013)));yz('?',q(1010,480),t1-.1,boy=120,renk=KIR);yz('?',q(1010,680),t2-.2,boy=120,renk=KIR);kam([(-.10,-.62,.62),(-.03,-.57,.60)],[(0,.04,0),(0,.03,0)],46,8.,T)
@sahne
def b60(): # sonsuz depo, etiketsiz çekmeceler
    T=SURE['b60'];m=kil('dolap',(.20,.235,.22),.5);c=metal((.45,.40,.30),.3);bz=duz('bos',(.72,.68,.58),.8);S=[kutu((0,0,0),(.46,.018,.13),m,.008),kutu((0,-.025,.03),(.085,.006,.032),c,.003),kutu((0,-.030,.03),(.072,.004,.022),bz,.001),tup(np.array([[-.06,-.018,-.05],[-.055,-.045,-.055],[.055,-.045,-.055],[.06,-.018,-.05]]),.006,c,8)];D=[(o.data,o.modifiers[0].width if o.modifiers else 0) for o in S];[bpy.data.objects.remove(o) for o in S];r=np.random.RandomState(1)
    for i in range(26):
        for y in(-1,1):
            for z in range(9):
                p=M((i*1.0,y*(.98-(.12 if r.rand()<.04 else 0)),.16+z*.29),(0,0,0 if y>0 else PI))
                for d,b in D:
                    o=bpy.data.objects.new('c',d);bpy.context.scene.collection.objects.link(o);o.matrix_world=p@Matrix.Identity(4)
                    if b:x=o.modifiers.new('b','BEVEL');x.width=b;x.segments=2
    kutu((13,0,-.02),(16,1.4,.02),duz('zm',(.10,.10,.10),.22),0);[kutu((13,y*1.02,1.4),(16,.02,1.6),kil('ic',(.06,.07,.065),.8),0) for y in(-1,1)];kutu((13,0,2.95),(16,1.4,.02),kil('tv',(.10,.10,.10),.9),0);l=parla('fl',(.85,.95,1.),6.)
    for i in range(0,26,3):kutu((i+.5,0,2.9),(.55,.07,.015),l,.01);isik('AREA',(i+.5,0,2.85),(i+.5,0,0),26,(.85,.95,1.),.6)
    gok(None,renk=(.004,.005,.006));kam([(-1.4,.0,1.55),(4.6,.0,1.45)],[(4,.0,1.35),(12,.0,1.3)],28,4.,T)
@sahne
def b61(): # her yöne oklar, tek tek soru işareti
    T=SURE['b61'];stego(stegomt(),mas=lambda v:v[:,0]<-1.7);c=DKC+[-.12,-.05,.02];karanlik(c,1.4,900,800);isik('AREA',c+[-2,-1,.6],c,20,(1,.94,.86),.8);k=parla('ok',(1,.35,.08),1.5);t1=an('b61','every',yedek=1.2)
    for i in range(8):
        a=2*PI*i/8+.2;y=np.array([-.25,math.cos(a),math.sin(a)]);y/=np.linalg.norm(y);t0=.5+i*.14;t2=t1+1.+i*.22;O=ok(c+y*.72,c+y*1.10,.015,k);gor(O,lambda t,t0=t0,t2=t2:t0<t<t2);yz('?',tuple(c+y*.92),t2-.05,boy=110,renk=KIR)
    kam([c+[-4.1,-.9,.5],c+[-3.7,.4,.2]],[c,c],36,8.,T)
@sahne
def b62(): # ekranda dönen model: denenmedi
    T=SURE['b62'];s=kesik('stego',hayalet('tl',(.35,.9,1.),1.3,1.1,.15,.6),lambda v:v[:,0]<-.5,lambda v:v-[-1.9,-.1,1.98]);har(s,lambda t:M((0,-.02,.62),(0,.0,.4+1.0*t),(.26,.26,.26)));p=duz('pl',(.018,.019,.021),.35);kutu((0,.32,.62),(.60,.012,.36),N('ekr').bag(Base_Color=(.004,.012,.022),Roughness=.2,Emission_Color=(.01,.035,.06),Emission_Strength=1.),0);[kutu((x,.10,.62),(.012,.24,.37),p,.006) for x in(-.61,.61)];[kutu((0,.10,z),(.62,.24,.012),p,.006) for z in(.25,.99)];kutu((0,.15,.13),(.05,.03,.14),p,.008);kutu((0,.12,.0),(.20,.14,.012),p,.006);kutu((0,.2,-.04),(1.8,.8,.03),ahsap((.13,.08,.05),(.06,.035,.02)),0);gok(None,renk=(.008,.010,.014));isik('AREA',(-1.4,-1.2,1.6),(0,0,.3),16,(1,.8,.55),.4);isik('AREA',(0,-.2,.62),(0,-1,.1),3,(.4,.8,1),.8);klv=[kutu((x*.052-.31,-.36+y*.052,-.0),(.022,.022,.009),p,.004) for x in range(13) for y in range(4)]
    t1=an('b62','test',yedek=1.5);yz('NOT TESTED YET',(0,-.05,.36),min(t1,T-1.5),boy=66,renk=KIR);kam([(-.65,-1.95,.95),(-.15,-1.65,.72)],[(0,0,.52),(0,0,.58)],42,4.,T)
@sahne
def b63(): # kesin bilinenler
    T=SURE['b63'];k=ver('kemik',fosil(),None,DEL);t1,t2,t3=an('b63','hole'),an('b63','below'),an('b63','never',yedek=T-1.3);a=lambda t:-.10+.28*yum(-.5,T+.5,t);har(k,lambda t:Matrix.Rotation(a(t),4,'Z'));stu((0,0,.05),.55,1.15);isik('AREA',(-.3,-.9,-.5),(0,0,-.03),4,(1,.88,.72),.4);yz('A HOLE',(0,0,-.04),t1,boy=52,kay=(400,-10));yz('FROM BELOW',(0,-.0,-.06),t2,boy=52,kay=(400,190),renk=TUR);yz('NEVER HEALED',lambda t:tuple(Matrix.Rotation(a(t),3,'Z')@Vector((-.06,-.02,.05))),t3,boy=52,kay=(-430,-150),renk=KIR);kam([(.30,-.66,-.74),(.24,-.60,-.66)],[(-.04,0,.0),(-.04,0,.0)],46,8.,T)
@sahne
def b64(): # 1. ihtimal: kuyruk daha çok kıvrılır
    T=SURE['b64'];mavi();d=ikili('kivrik',lambda t:yum(.4,T-1.2,t));izgarali();yz('THE TAIL TWISTS MORE',(.5,.93),an('b64','tail'),boy=56,renk=TUR);kam([d+[2.9,-4.9,-.62],d+[1.5,-3.5,-.74]],[d+[.55,0,.25],d+[.25,0,.08]],32,11.,T) # yerden, öbür yandan: b28'e benzemesin
@sahne
def b65(): # 2. ihtimal: Allosaurus yere düşmüş
    T=SURE['b65'];mavi();d=ikili('yan',lambda t:yum(.2,T-1.3,t));izgarali();yz('IT HAD FALLEN OVER',(.5,.93),an('b65','fallen')-.2,boy=56,renk=TUR);kam([d+[-1.2,-6.6,4.4],d+[-.4,-5.4,3.4]],[d+[.8,-.2,.3],d+[.7,-.2,.3]],36,11.,T)
@sahne
def b66(): # 3. ihtimal: üstüne çıkmış
    T=SURE['b66'];mavi();d=ikili('ust',lambda t:yum(.1,T-1.1,t));izgarali();yz('IT HAD CLIMBED ON TOP',(.5,.93),an('b66','climbed')-.2,boy=56,renk=TUR);kam([d+[2.0,-8.6,1.6],d+[1.3,-7.4,1.2]],[d+[1.1,0,.75],d+[1.1,0,.7]],36,11.,T)
@sahne
def b67(): # iki taslak: benim tahminim
    T=SURE['b67'];mavi(.8);t1=an('b67','guessing',yedek=1.3)
    for tur,x in(('yan',-2.6),('ust',2.2)):
        q=ikili(tur,lambda t:1.,M((x+(1.28 if tur=='yan' else .80),0,.28),(0,0,.0),.33),.75);b=parla('cr',(.35,.55,.75),1.5);[kutu((x+s*2.05,.0,1.05),(.012,.012,1.55),b,0) for s in(-1,1)];[kutu((x,.0,1.05+s*1.55),(2.05,.012,.012),b,0) for s in(-1,1)]
    def f(d,t,w,h):
        k=_al(t,t1,99);o=w/1920
        if k<=0:return
        g=Image.new('RGBA',(int(700*o),int(190*o)),(0,0,0,0));e=ImageDraw.Draw(g);e.rounded_rectangle([8*o,8*o,692*o,182*o],18*o,outline=(*KIR,int(255*k)),width=max(1,round(10*o)));e.text((350*o,95*o),'MY GUESS',font=yf(max(8,round(104*o))),fill=(*KIR,int(255*k)),anchor='mm');s=1+.5*(1-yum(t1,t1+.18,t));g=g.resize((int(g.width*s),int(g.height*s)))
        for x in(.28,.735):r=g.rotate(9,expand=True,resample=Image.BICUBIC);d._image.paste(r,(int(x*w-r.width/2),int(.5*h-r.height/2)),r)
    YZ.append(f);kam([(-.2,-11.2,1.35),(-.2,-10.4,1.15)],[(-.2,0,1.05),(-.2,0,1.05)],40,11.,T)
@sahne
def b68(): # Denver: dibinden kopmuş, iltihaplı diken
    T=SURE['b68'];ek=DIK[1]-DKC;L=np.linalg.norm(ek);y=ek/L;kes=lambda v:~((v[:,0]<-2.62)&(((v-DKC)@y+.018*np.sin(v[:,0]*90)+.012*np.sin(v[:,2]*140))>.27)&(np.linalg.norm((v-DKC)-((v-DKC)@y)[:,None]*y,axis=1)<.17)&(v[:,1]<DKC[1]-.14)&(v[:,0]<-2.80));stego(stegomt(),mas=lambda v:(v[:,0]<-1.7)&kes(v));p=DKC+y*.255;q=N('ilt');m=q.bag(Base_Color=q.mix(q.ara(q.gur(20.,6.),.35,.65),(.28,.06,.03),(.50,.17,.09)),Roughness=.45,Emission_Color=(1,.10,.03),Emission_Strength=zd(q,lambda t:.04+.22*ss(t2-.3,t2+.3,t)*(.7+.3*math.sin(4*t))),Normal=q.kab(q.gur(30.,7.),.9,.012));t1,t2=an('b68','snapped'),an('b68','infected');a=_iv_kure(44,30);a=a*(1+.10*np.sin(a[:,:1]*6+1)*np.cos(a[:,1:2]*5)+.05*np.sin(a[:,2:]*11));o=ag('ur',a*[.045,.062,.060],_KF,[m]);R=Vector(y).to_track_quat('X','Z').to_matrix().to_4x4();o.matrix_world=Matrix.Translation(Vector(p-y*.035))@R
    karanlik(p,.9,900,650);isik('AREA',p+[-.9,-.7,.5],p,7,(1,.92,.82),.3);yz('BROKEN OFF',tuple(p),t1,boy=52,kay=(-330,-170));yz('INFECTED',tuple(p),t2,boy=52,kay=(-430,250),renk=KIR);kam([p+[-1.7,-1.1,.55],p+[-.95,-.85,.22]],[p+[.12,.14,.0],p+[.03,.05,.0]],44,5.6,T)
@sahne
def b69(): # kopan uç karanlıkta düşer
    T=SURE['b69'];o=kesik('diken',fosil('dks',(.42,.30,.19),(.18,.115,.07),(.64,.51,.36),26.),lambda v:v[:,0]+.010*np.sin(v[:,1]*260)+.008*np.sin(v[:,2]*330)>-.03,lambda v:v-[.09,0,.02]);y=lambda t:lerp(.23,-.11,min(1,max(0,t/T)**1.35));har(o,lambda t:Matrix.Translation((0,0,y(t)))@Matrix.Rotation(.5+.95*t,4,'Y')@Matrix.Rotation(.6*t,4,'X'));gok(None,renk=(.003,.004,.006));isik('AREA',(-.8,-.5,.9),(0,0,0),10,(1,.76,.48),.25);isik('AREA',(.7,.8,.2),(0,0,0),12,(.4,.62,1),.4);tortu(260,((-.6,-.5,-.6),(.6,.6,.6)),parla('tz',(1,.8,.6),1.1),r=(.0006,.0018),ak=(.004,.0,.010));kam([(.05,-.98,.06),(-.03,-.80,-.02)],[(0,0,.07),(0,0,-.02)],48,2.8,T)
@sahne
def b70(): # iki iz birbirine doğru, ortada durur
    T=SURE['b70'];A=[(-3.9+i*.86,.18*(1 if i%2 else -1),0.,1.,'et') for i in range(4)];B=[(3.9-i*.70,.24*(1 if i%2 else -1),PI,1.15,'ot') for i in range(5)];g=lambda t:[yum(.08+i*.30,.24+i*.30,t) for i in range(4)]+[yum(.16+i*.25,.32+i*.25,t) for i in range(5)];izler(A+B,(-5,5),(-3,3),.013,((.15,.10,.065),(.27,.19,.12)),g);gok(None,renk=(.09,.075,.07));isik('SUN',(-5,-4,2.2),(0,0,0),3.4,(1,.72,.45),.01);kam([(0,-2.4,6.4),(0,-2.0,5.7)],[(0,0,0),(0,0,0)],34,11.,T)
@sahne
def b71(): # kapanış: soru üstte, iki iskelet karşı karşıya; alt yarı YouTube bitiş ekranı için boş
    T=SURE['b71'];o=allo_(yer=(-4.3,0,0));s_=stego(stegomt());s_.matrix_world=M((4.1,0,0),(0,0,PI));ag('yer',[[-60,-60,0],[60,-60,0],[60,60,0],[-60,60,0]],[[0,1,2,3]],[duz('mat',(.030,.027,.024),1.,Specular_IOR_Level=0.)]);stu((0,0,1.2),4.2,1.1);yz('WHO HIT FIRST?',(.5,.085),.5,boy=96,renk=TUR);kam([(-.5,-15.,1.9),(.2,-13.8,1.8)],[(0,0,.12),(0,0,.12)],34,11.,T)
@sahne
def b72(): # kemikleri bulunamayan hayvan: boş müze kaidesi
    T=SURE['b72'];gok(None,renk=(.006,.007,.010));n=N('zmn');g=n.gur(2.,7.);ag('yer',[[-20,-20,0],[20,-20,0],[20,20,0],[-20,20,0]],[[0,1,2,3]],[n.bag(Base_Color=n.mix(n.ara(g,.3,.7),(.030,.026,.024),(.050,.043,.038)),Roughness=n.ara(g,.3,.7,.22,.38))]);kutu((0,3.4,2),(12,.05,4),kil('duvar',(.09,.075,.07),.9),0)
    k=kil('kaide',(.10,.10,.105),.55);kutu((0,0,.22),(2.5,.85,.22),k,.02);kutu((0,0,.46),(2.42,.77,.025),kil('kum',(.42,.33,.23),.95),.01);me=metal((.30,.30,.32),.35)
    for x,h in((-1.25,1.55),(1.05,1.35)): # iskeleti taşıyan boş ayaklar
        cubuk((x,0,.48),(x,0,h),.024,me);torna([0,.12,.12,.03],[.485,.485,.505,.52],me).location=(x,0,0);a=np.linspace(PI*1.08,PI*1.92,24);tup(np.c_[0*a+x,.20*np.cos(a),h+.20+.20*np.sin(a)],.018,me)
    cubuk((-1.9,0,1.62),(1.7,0,1.40),.014,me)
    pr=metal((.62,.46,.22),.32);kutu((0,-.90,.24),(.78,.02,.155),pr,.008);mu=parla('mur',(1,.90,.70),1.1);yz3('STEGOSAURUS',(0,-.925,.285),.155,mu);yz3('NO BONES FOUND',(0,-.925,.155),.082,mu)
    for x,e in((-1.3,260),(1.3,260)):isik('SPOT',(x,-1.8,4.6),(x*.7,0,.6),e,(1,.82,.58),.12,spot_size=.75,spot_blend=.6)
    isik('AREA',(0,-3.2,1.2),(0,-.9,.25),16,(1,.92,.8),.6);isik('AREA',(-3,2.6,2.6),(0,0,.8),60,(.45,.65,1),1.5);tortu(160,((-2.4,-1.6,.6),(2.4,1.,3.)),parla('tz',(1,.85,.65),.5),r=(.001,.003));kam([(-1.1,-5.3,1.30),(-.2,-4.0,.95)],[(0,0,.85),(0,0,.66)],38,5.6,T)
