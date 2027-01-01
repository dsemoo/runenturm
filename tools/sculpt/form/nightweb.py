# Nightweb (Boss): Spinnenkönigin. Knochenkrone, böse Hauptaugen, Giftklauen, leuchtendes Netz auf dem Hinterleib, eingesponnene Opfer
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.170,1.120,1.120); ER=.104; HC=V(0,1.070,.800)
def zott(q,o,b,L,w,d=.55,sw=0):
    q=V(*q); o=nz(V(*o)); b=nz(V(*b)); t=nz(np.cross(o,b)); return tube([tuple(q-o*L*.12),tuple(q+o*L*.32+b*L*.10),tuple(q+o*L*.68+b*L*.06+t*sw*L*.5),tuple(q+o*L-b*L*.10+t*sw*L)],[w*.72,w,w*.70,.006],9,(tuple(b),d),.20,4,tuple(b))
# ---------- Vorderleib, Kopf ----------
s=T('fell','#5b2f9c',.0108,8600,True,.52,src='#8a44b0',tau=.035)
s.add(ell((0,1.030,.200),(.500,.330,.520)),'body').add(ell((0,.880,.150),(.400,.240,.460)),'body',.08).add(cap((0,1.060,-.250),(0,1.180,-.480),.240,.200),'body',.08)
s.add(ell(tuple(HC),(.400,.330,.350)),'head',.04).add(ell((.215,.930,.960),(.170,.135,.170)),'head',.06).add(ell((.120,.880,1.060),(.115,.180,.125),rot(.18,0,.06)),'head',.022)
s.add(tube([(.030,1.215,1.130),(.150,1.262,1.140),(.285,1.290,1.030),(.370,1.290,.880)],[.050,.066,.058,.026],12),'head',.030)
s.cut(ell(tuple(E+V(.004,-.004,.060)),(.114,.094,.085)),.022).add(lid(E,ER,1,.022,(-.58,1,-.02)),'head',.010).add(lid(E,ER,0,.055),'head',.012)
s.add(tube([(.255,.870,1.030),(.390,.770,1.160),(.400,.600,1.290),(.300,.480,1.370)],[.070,.076,.064,.040],11),'head',.022)
NE=((.330,1.200,.985,.050),(.075,1.330,1.050,.046),(.205,1.365,.990,.040))
for x,y,z_,r in NE: s.add(reif((x,y,z_),nz(V(x,y,z_)-HC),r*.98,.014),'head',.018)
for i in range(4): s.add(ell((.440,1.020,.400-i*.270),(.155,.150,.135)),'l%d*'%i,.05)
for k,(z_,y) in enumerate(((.560,1.300),(.330,1.345),(.090,1.345),(-.150,1.320))): s.add(tube([(0,y-.02,z_+.03),(0,y+.10,z_-.05),(0,y+.15,z_-.17)],[.060,.038,.004],8),'body',.022)
T('auge','#fffbe8',.0056,900,True,.05,src='#ffffff').add(ell(tuple(E),ER),'head')
ne=T('nebenauge','#5affd0',.0060,900,True,.08,0,.55,src='#5affd0')
for x,y,z_,r in NE: ne.add(ell((x,y,z_),r),'head',0)
z=T('zahn','#f4ecd8',.0068,1200,True,.2,src='#f0e6cc'); z.add(tube([(.130,.745,1.130),(.146,.620,1.215),(.120,.490,1.215),(.066,.395,1.150)],[.062,.054,.034,.004],13),'head',0)
gf=T('gift','#5affd0',.0060,700,True,.1,0,.7,src='#5affd0'); gf.add(tube([(.108,.462,1.200),(.082,.418,1.170),(.060,.382,1.140)],[.032,.022,.006],8),'head',0).add(ell((.056,.335,1.136),(.017,.027,.017)),'head',.02)
kl=T('krallen','#f4ecd8',.0070,500,True,.24,src='#f0e6cc'); kl.add(tube([(.300,.490,1.365),(.245,.405,1.400),(.185,.375,1.385)],[.034,.024,.004],8),'head',0)
# ---------- Knochenkrone ----------
kn=T('krone','#eee2c6',.0082,3000,True,.46,src='#e8dcc0')
for a,L,y0 in ((0,.46,1.395),(.52,.38,1.370),(1.02,.32,1.310),(1.50,.25,1.235)):
    o=V(np.sin(a),0,-.15-.10*np.cos(a)); q=V(np.sin(a)*.330,y0-.04,.800+np.cos(a)*.150); kn.add(tube([tuple(q),tuple(q+V(o[0]*.14,L*.50,o[2]*.20)),tuple(q+V(o[0]*.15,L,o[2]*.9))],[.062,.046,.004],10),'head',.014)
kn.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.350,(p[...,2]-.800)/.265)-1)*.27-.030,np.abs(p[...,1]-1.345+.62*p[...,0]**2)-.038,.016),(0,1.300,.800),.42),'head',.03)
for a in (.26,.77,1.26): kn.cut(ell((np.sin(a)*.368,1.345-.62*(np.sin(a)*.350)**2,.800+np.cos(a)*.285),(.022,.022,.022)),.006)
ge=T('stein','#5affd0',.0064,500,True,.10,0,.8,src='#5affd0'); ge.add(ell((0,1.440,.975),(.046,.062,.034)),'head',0)
# ---------- Fellkragen ----------
k1=T('kragen','#9a62e0',.0108,5200,False,.66,src='#b06ad8',tau=.04); k2=T('kragen2','#3d2078',.0108,4200,False,.66,src='#4c2470',tau=.04)
for t,z_,r,hh,L,w in ((k1,.560,.330,.5,.24,.090),(k2,.430,.400,0,.27,.098),(k1,.290,.450,.5,.26,.098)):
    for i in range(13):
        a=(i+hh-6.5)*.36; o=V(np.sin(a),np.cos(a),0); t.add(zott((o[0]*r*1.05,1.020+o[1]*r*.74,z_),(o[0],o[1]*.9,-.75),(0,0,1),L*(1.08-.22*((i*5)%3)/2),w,.50,sw=.14*(-1)**i),'body',.016)
# ---------- Hinterleib mit Netz ----------
LC=V(0,1.440,-1.060); LR=V(.700,.640,.800); Lr=rot(.24); c0=nz(V(0,.80,.48)); t1=V(1,0,0); t2=np.cross(c0,t1)
def auf(rho,phi,k=1.): d=c0*np.cos(rho)+(t1*np.cos(phi)+t2*np.sin(phi))*np.sin(rho); return tuple(LC+Lr@(d*LR*k/1.)) 
l=T('leib','#2f1a66',.0118,5600,True,.42,src='#4c2470',tau=.04); l.add(ell(tuple(LC),tuple(LR),Lr),'abd').add(cap((0,1.180,-.480),(0,1.280,-.640),.200,.260),'abd',.10).add(ell((0,1.080,-1.760),(.150,.120,.160)),'abd',.08)
for x in (.060,): l.add(tube([(x,1.080,-1.820),(x*1.5,1.050,-1.960),(x*1.6,1.070,-2.040)],[.058,.042,.010],8),'abd',.02)
for v,u in ((.2,1.45),(.75,1.45),(-.35,1.45)): l.add(tube([auf(u,v,.96),auf(u+.05,v,1.12),auf(u+.14,v,1.22)],[.070,.046,.004],8),'abd',.03)
ne_=T('netz','#5affd0',.0076,6500,False,.25,0,.9,src='#5affd0')
for i in range(8): a=i*pi/4+.3927; ne_.add(tube([auf(r,a,1.003) for r in (.04,.35,.70,1.02)],[.022,.018,.015,.005],12),'abd',.010)
for r in (.30,.56,.82):
    for i in range(8): a=i*pi/4+.3927; ne_.add(tube([auf(r,a,1.003),auf(r*.84,a+.3927,1.004),auf(r,a+.7854,1.003)],[.015]*3,8),'abd',.008)
ne_.add(ell(auf(0,0,1.0),(.058,.052,.058)),'abd',.02)
for q,u in ((1.42,.26),(1.66,.22),(1.88,.17)): ne_.add(tube([auf(q-.13,pi/2-u,1.003),auf(q+.05,pi/2,1.006),auf(q-.13,pi/2+u,1.003)],[.005,.030,.005],12),'abd',.008)
for rho,n_,hh,L,t in ((1.20,15,0,.24,k1),(1.46,15,.5,.25,k2),(2.10,15,0,.30,k1),(2.36,12,.5,.30,k2)):
    for i in range(n_):
        a=(i+hh)*2*pi/n_; f=np.sin(a)
        if (rho<2 and f>.80) or f<-.55: continue
        q=V(*auf(rho,a,.985)); o=nz(q-LC); d=V(*auf(rho+.3,a))-q; t.add(zott(tuple(q),tuple(nz(d)+o*.42),tuple(o),L,.095,.5,sw=.12*(-1)**i),'abd',.016)
# ---------- Eingesponnene Opfer ----------
sd_=T('seide','#e9ecfa',.0092,3200,False,.62,src='#e4e8f4',tau=.05); kno=T('knochen','#e8dcc0',.0074,900,False,.5,src='#e8dcc0')
def kokon(c,r,R,n_):
    sd_.add(ell(c,r,R),'abd',.02)
    for i in range(n_): t=(i-(n_-1)/2)/(n_*.5)*.82; ax=R@nz(V(.25*(-1)**i,1,.18)); sd_.groove(reif(tuple(V(*c)+R@V(0,r[1]*t,0)),ax,r[0]*np.sqrt(1-t*t),.001),.016,.020)
RA=rot(.35,0,-.42); kokon((.720,1.300,-.930),(.190,.330,.190),RA,6); RB=rot(.5,0,.50); kokon((-.700,1.200,-1.230),(.160,.250,.160),RB,5)
for P,r in (([(.60,1.62,-.86),(.30,1.98,-.96),(-.20,2.02,-1.10),(-.58,1.44,-1.26)],.020),([(.70,1.14,-1.02),(.52,.94,-1.20),(0,.79,-1.20),(-.50,.94,-1.20),(-.68,1.10,-1.26)],.018)): sd_.add(tube(P,[r]*len(P),16),'abd',.02)
kno.add(tube([(.800,1.020,-.900),(.860,.900,-.850),(.875,.800,-.820)],[.026,.022,.026],8),'abd',0).add(ell((.880,.770,-.810),(.046,.040,.034)),'abd',.02)
for i in (-1,0,1): kno.add(tube([(.880+i*.030,.755,-.805),(.888+i*.050,.690,-.780),(.886+i*.046,.650,-.765)],[.017,.015,.008],7),'abd',.006)
# ---------- Beine ----------
AN=(.92,.34,-.24,-.80); ZZ=(.400,.120,-.150,-.430)
def bein(i): d=V(np.cos(AN[i]),0,np.sin(AN[i])); b_=V(.470,1.,ZZ[i]); k=(1.,.96,.94,1.04)[i]; return lambda l,y,q=0: tuple(b_+d*l*k+V(0,y,0)+V(-d[2],0,d[0])*q)
b=T('bein','#2f1a66',.0102,9000,True,.38,src='#4c2470',tau=.03); pl=T('panzer','#7a46c8',.0098,4200,True,.34,src='#8a44b0',tau=.03); gl=T('gelenk','#5affd0',.0084,1500,True,.2,0,.55,src='#5affd0'); kl2=T('spitze','#f4ecd8',.0084,1400,True,.24,src='#f0e6cc')
for i in range(4):
    w=bein(i); n='l%d*'%i
    b.add(tube([w(-.02,0),w(.22,.24),w(.46,.56),w(.640,.760)],[.110,.125,.118,.092],12),n,.03).add(ell(w(.680,.790),(.105,.105,.105)),n,.03).add(tube([w(.690,.790),w(.900,.560),w(1.080,.170),w(1.190,-.250)],[.092,.108,.090,.062],13),n,.03).add(tube([w(1.190,-.250),w(1.290,-.560),w(1.370,-.780)],[.066,.064,.044],9),n,.02)
    kl2.add(tube([w(1.355,-.740),w(1.410,-.880),w(1.460,-.985)],[.052,.038,.004],8),n,0)
    pl.add(tube([w(.150,.270),w(.320,.520),w(.520,.765)],[.070,.112,.070],10,((0,.75,.1),.60)),n,.02).add(tube([w(.740,.870),w(.960,.640),w(1.120,.240)],[.064,.100,.046],10),n,.02)
    for l_,y,L in ((.800,.800,.19),(.960,.600,.17),(1.085,.330,.14)): pl.add(tube([w(l_,y),w(l_+L*.6,y+L*.55),w(l_+L*.9,y+L*1.15)],[.050,.032,.003],7),n,.018)
    gl.add(reif(w(1.190,-.250),nz(V(*w(1.24,-.40))-V(*w(1.14,-.05))),.062,.020),n,0).add(reif(w(.610,.725),nz(V(*w(.66,.78))-V(*w(.50,.60))),.098,.018),n,0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; k=np.clip(up*.5+.5,0,1)
    if n=='fell': c=lay(c,k*.40,(1.35,1.40,1.15)); c=lay(c,(1-k)*.40,(.55,.45,.75)); c=lay(c,blob(p,(.17,1.13,1.16),(.18,.14,.12))*.55,(.45,.36,.60)); c=lay(c,blob(p,(.12,.86,1.14),(.13,.18,.10))*.45,(1.55,1.35,1.20))
    elif n in('kragen','kragen2'): c=lay(c,(1-k)*.35,(.62,.55,.80)); c=lay(c,np.clip((.45-p[:,2:3])/.5,0,1)*.35,(1.3,1.35,1.15))
    elif n in('bein','leib'): c=lay(c,k*.45,(1.55,1.60,1.35)); c=lay(c,(1-k)*.40,(.60,.50,.80))
    elif n=='panzer': c=lay(c,k*.35,(1.3,1.35,1.15)); c=lay(c,(1-k)*.30,(.65,.55,.80))
    elif n in('krone','knochen','zahn','spitze','krallen'): c=lay(c,(1-k)*.45,(.72,.60,.66)); c=lay(c,np.clip((.16-y)/.16,0,1)*.6,(.55,1.02,.95)) if n=='spitze' else c
    elif n=='seide': c=lay(c,(1-k)*.45,(.68,.72,.95))
    return c
auge=lambda p:augen(p,E,ER,'#2fe8b0',(-.10,-.05,1),.22,weiss='#eafff4')
OFFEN={'fell','kragen','kragen2','leib'}
STOFF=dict(fell='haut',kragen='haar',kragen2='haar',bein='schuppen',panzer='schuppen',leib='haar',krone='horn',zahn='horn',spitze='horn',krallen='horn',knochen='horn',seide='stoff')
DICHTE=dict(auge=1.5,nebenauge=.7,bein=.75,panzer=.8,leib=.8)
wichtig=lambda p:(p[:,1]>.72)&(p[:,1]<1.46)&(np.abs(p[:,0])<.42)&(p[:,2]>.80)
SCHATTEN=(.14,.08,.30)
