# Rat (Gegner): Gossenratte. Konservendose mit aufgerissenem Deckel als Helm, Gräte hinterm Ohr, geflickter Schwanz, große Nagezähne
from mob import *
S,T=neu(); E=V(.088,.575,.560); ER=.044
s=T('fell','#8a7aa8',.0074,7600,True,.8,src='#6a6470',tau=.045)
s.add(ell((0,.400,.160),(.170,.165,.200)),'body').add(ell((0,.405,-.140),(.205,.200,.230)),'body',.09).add(tube([(0,.440,.260),(0,.500,.360),(0,.520,.450)],[.145,.145,.140],7),'head',.07).add(tube([(0,.505,.540),(0,.465,.680),(0,.455,.770)],[.105,.066,.042],8),'head',.05)
s.add(tube([(.014,.622,.585),(.080,.640,.580),(.142,.615,.500)],[.020,.032,.012],8),'head',.016); auge(s,T,E,ER,.004,(-.65,1,0),.030,'#ffe6a0',.014)
for zz,bo,k_ in ((.198,'f*',.8),(-.223,'b*',1.15)): s.add(tube([(.120,.360,zz),(.140,.260,zz+.02),(.130,.160,zz-.01)],[.085*k_,.066*k_,.042],7),bo,.04)
m=T('zotteln','#5c4c80',.0076,4200,True,.8,src='#6a6470',tau=.045)
for i,zz in enumerate((.26,.15,.03,-.10,-.23)):
    for j in range(3): a=.05+j*.42; r=.165+.03*(i>1); m.add(zot((np.sin(a)*r,.410+np.cos(a)*r*.92,zz),(np.sin(a)*.5,.28,-1),(np.sin(a),np.cos(a),0),.170+.03*((i+j)%2),.040,.5),'body',.012)
for i in range(3): m.add(zot((.120-.01*i,.475-.035*i,.470-.02*i),(.8,-.5,-.8),(1,0,.3),.120,.032),'head',.01)
b=T('bauch','#ffe0c4',.0076,1300,True,.75,src='#8a7a80',tau=.03); b.add(ell((0,.345,.185),(.120,.115,.165)),'body').add(ell((.040,.445,.680),(.046,.036,.070)),'head',.02)
ha=T('haut','#ff9cae',.0064,3600,True,.5,src='#e0a0a8')
ha.add(ell((.185,.690,.360),(.098,.108,.026),rot(0,.35,-.25)),'head',0).cut(ell((.190,.692,.392),(.066,.076,.024),rot(0,.35,-.25)),.010)
for zz,bo in ((.205,'f*'),(-.205,'b*')):
    ha.add(tube([(.130,.175,zz-.015),(.128,.080,zz),(.128,.040,zz+.02)],[.036,.030,.034],6),bo,0)
    for x in (-.034,0,.034): ha.add(cap((.128+x*.5,.030,zz+.03),(.128+x*1.2,.020,zz+.095-abs(x)*.5),.016,.013),bo,.01)
no_=T('nase','#ff4a6a',.0054,350,True,.2,src='#ff8a9a'); no_.add(ell((0,.478,.808),(.036,.030,.028)),'head').cut(ell((.016,.474,.834),(.008,.007,.01)),.003)
sw=T('schwanz','#ff8fa6',.0066,2400,False,.5,src='#e0a0a8'); sw.add(tube([(0,.440,-.300),(0,.430,-.430),(0,.400,-.600)],[.062,.050,.044],7),'tail',.02).add(tube([(0,.400,-.600),(0,.350,-.780),(0,.330,-.960),(.03,.370,-1.140),(.05,.460,-1.290)],[.044,.038,.032,.024,.006],16,None,.10,0,(0,1,0),18),'tail2',.01)
vb=T('verband','#fff4dc',.0060,700,False,.75,src='#fff0c0')
for i in range(3): vb.add(reif((0,.340+.001*i,-.800-.036*i),nz((.15*(-1)**i,.15,1)),.040,.015),'tail2',.004)
z=T('zahn','#fff2b0',.0050,500,True,.25,src='#fff0c0'); z.add(box((.017,.395,.755),(.016,.048,.010),.007,rot(.15,0,.03)),'head',0)
kf=T('kiefer','#b89ac0',.0064,500,True,.7,src='#8a7a80'); kf.add(tube([(0,.420,.560),(0,.392,.660),(0,.392,.712)],[.058,.040,.024],6,((0,1,0),.6)),'jaw')
T('mund','#3a1020',.0060,250,True,.5,src='#2a1016').add(tube([(0,.428,.600),(0,.420,.740)],[.046,.024],5,((0,1,0),.5)),'head')
bt=T('borsten','#f6ecff',.0046,500,True,.5,src='#fff0c0')
for o in (.10,-.10,-.35): bt.add(tube([(.045,.465,.735),(.130,.470+o*.07,.755),(.215,.450+o*.20,.720)],[.0052,.0046,.002],6),'head',0)
# ---------- Dosenhelm ----------
do=T('dose','#c9d2e6',.0066,3200,False,.28,1,src='#fff0c0'); et=T('etikett','#ff4a2e',.0062,900,False,.5,src='#ff3a3a'); C=V(-.030,.680,.420); AX=nz((-.30,1,-.28)); u0=nz(np.cross(AX,V(0,0,1))); v0=np.cross(AX,u0)
def df(p): q=p-C; y=q@AX; l=np.hypot(q@u0,q@v0); rr=.112+.004*np.cos(y*190); return smax(np.abs(l-rr)-.010,np.abs(y-.060)-.085,.006)
do.add(custom(df,tuple(C+AX*.06),.19),'head',0).add(zyl(tuple(C+AX*.140),tuple(AX),.106,.106,.010,.006),'head',0)
DC=C+AX*.155-v0*.115; da=nz(AX*.45-v0*.9); do.add(zyl(tuple(DC+nz(AX*.9+v0*.45)*.10),tuple(da),.098,.098,.008,.005),'head',.01)
et.add(custom(lambda p:(lambda q:smax(np.abs(np.hypot(q@u0,q@v0)-.124)-.008,np.abs(q@AX-.060)-.046,.004))(p-C),tuple(C+AX*.06),.18),'head',0)
# ---------- Gräte ----------
g=T('graete','#fff6e2',.0052,800,False,.5,src='#fff0c0'); A=V(.205,.760,.395); O=nz((.55,.75,-.25)); W=nz(np.cross(O,V(0,0,1)))
g.add(tube([tuple(A-O*.10),tuple(A+O*.03),tuple(A+O*.19)],[.009,.009,.008],6),'head',0)
for i in range(4): t=-.03+i*.045; L=.060-.009*i; g.add(tube([tuple(A+O*t-W*L-O*.02),tuple(A+O*t+O*.006),tuple(A+O*t+W*L-O*.02)],[.005,.008,.005],6),'head',.004)
for sd in (-1,1): g.add(tube([tuple(A+O*.18),tuple(A+O*.235+W*sd*.045)],[.008,.014],4),'head',.006)
g.add(ell(tuple(A-O*.125),(.034,.034,.020)),'head',.006).cut(ell(tuple(A-O*.125+V(.008,0,.022)),(.009,.009,.012)),.002)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('fell','zotteln'): c=lay(c,(1-q)*.4,(.62,.58,.72)); c=lay(c,q*.2,(1.2,1.15,1.15)); c=lay(c,blob(p,tuple(E),(.075,.065,.07))*.6,(.42,.34,.5))
    elif n=='haut': c=lay(c,(1-q)*.3,(.85,.6,.7))
    elif n=='dose': k=np.clip(np.sin(p[:,:1]*61)*np.sin(z_*53+2)*np.sin(y*47)*2-.6,0,1); c=c*(1-k*.6)+np.array([.50,.26,.14])*k*.6
    elif n=='etikett': k=(np.abs(y-.752+.28*(p[:,:1]+.03))<.014); c=np.where(k,np.array([1.,.92,.6]),c)
    elif n=='verband': c=lay(c,(1-q)*.3,(.8,.7,.65))
    return c
auge=lambda p:augen(p,E,ER,'#ff3a2a',(-.05,-.06,1),.26,'#ffe9a8')
OFFEN={'dose','etikett','zotteln'}
STOFF=dict(fell='haar',zotteln='haar',bauch='haar',haut='haut',nase='glatt',schwanz='haut',verband='stoff',zahn='horn',kiefer='haar',mund='haut',borsten='horn',dose='eisen',etikett='glatt',graete='horn')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,2]>.44)&(p[:,1]>.38)&(p[:,1]<.68)&(np.abs(p[:,0])<.18)
SCHATTEN=(.16,.11,.24)
