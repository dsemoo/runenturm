# Goldhood (Zwischenboss Sonnengrab): Königskobra der Grabkammer. Saphirschuppen, weit gespannte Haube mit goldenen Wächteraugen, Kopftuch und Stirnjuwel einer Königin, Goldringe um den Leib, geteilte Zunge
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.205,2.265,.800); ER=.090
s=T('schuppen','#2b74b8',.0125,15000,True,.34,src='#2a6a9a',tau=.035); b=T('bauch','#f2dca0',.0120,6000,True,.5,src='#f4e4b0',tau=.035); go=T('gold','#f0aa2c',.0090,8500,True,.2,1,src='#ffc84a',tau=.02)
# ---------- Leib: b0..b9 nach hinten ----------
ZB=[-.578*i for i in range(10)]; RB=[.430,.425,.405,.380,.345,.305,.265,.220,.170,.115]; YB=lambda r:r+.010
for i in range(10):
    a=ZB[i]+.10; e=(ZB[i]-.64) if i<9 else -5.95; r0=RB[i]; r1=RB[i+1] if i<9 else .012
    s.add(tube([(0,YB(r0),a),(0,YB((r0+r1)/2),(a+e)/2),(0,YB(r1),e)],[r0,(r0+r1)/2,r1],5),'b%d'%i,.05 if i else 0)
    b.add(custom(lambda p,a=a,e=e,r0=r0,r1=r1:(lambda t:(lambda R:smax(smax((np.sqrt(p[...,0]**2+(p[...,1]-R-.01)**2)-R-.014-.010*np.abs(np.sin(p[...,2]*19)))*.9,p[...,1]-R*.52,.03),np.maximum(p[...,2]-a,e-p[...,2]),.01))(r0+(r1-r0)*t))(np.clip((a-p[...,2])/(a-e),0,1)),(0,.25,(a+e)/2),.62),'b%d'%i,0)
# Rückenkamm aus goldenen Schuppen, Ringe
for i in range(9): z_=ZB[i]-.30; r=(RB[i]+RB[i+1])/2; go.add(tube([(0,2*r-.005,z_+.15),(0,2*r+.035,z_),(0,2*r+.090,z_-.17)],[.030,.090*r/.4,.006],7,((0,1,.3),.45)),'b%d'%i,0)
for i in (1,3,5,7): r=RB[i]; 
for i in (1,3,5,7): r=(RB[i]*.7+RB[i+1]*.3); z_=ZB[i]-.16; go.add(reif((0,YB(r),z_-.07),V(0,0,1),r+.006,.030),'b%d'%i,0).add(reif((0,YB(r),z_+.07),V(0,0,1),r+.010,.030),'b%d'%i,0).add(custom(lambda p,r=r,z_=z_:smax(np.abs(np.hypot(p[...,0],p[...,1]-YB(r))-r-.004)-.016,np.abs(p[...,2]-z_)-.072,.008),(0,r,z_),r+.06),'b%d'%i,0)
la=T('tuerkis','#39e0d0',.0085,2600,True,.12,.1,.45,src='#4af0e0')
for i in (1,3,5,7):
    r=(RB[i]*.7+RB[i+1]*.3); z_=ZB[i]-.16
    for a in (0,.62,1.24): la.add(ell((np.sin(a)*(r+.016),YB(r)+np.cos(a)*(r+.016),z_),(.040,.040,.046)),'b%d'%i,0)
# Rassel aus Goldmünzen am Schwanzende
for k in range(3): go.add(reif((0,.10,-5.60-.10*k),V(0,0,1),.075-.016*k,.026),'b9',0)
# ---------- Hals und Haube ----------
s.add(tube([(0,.430,-.05),(0,.540,.240),(0,.980,.360),(0,1.420,.330)],[.430,.420,.370,.300],14),'hip',.06).add(tube([(0,.900,.350),(0,1.330,.330),(0,1.480,.330)],[.375,.330,.300],9),'n1',.06).add(tube([(0,1.380,.330),(0,1.750,.330),(0,2.060,.380)],[.305,.250,.220],9),'n2',.06)
def haube(p): # flacher Schild hinter Hals und Kopf, Rand leicht nach vorn gewölbt
    x=np.abs(p[...,0]); y=p[...,1]; u=np.clip((y-1.02)/1.30,0,1); w=.300+.610*np.maximum(np.sin(np.clip(u,0,1)**.80*pi),0)**.80; z0=.235+.30*(x/.9)**2; rip=.014*np.cos(x*30)*np.clip((x-.2)/.2,0,1)
    d=smax(x-w,np.maximum(1.02-y,y-2.36),.05); t=.034+.060*np.exp(-(x/.26)**2)+.022*np.exp(-((w-x)/.05)**2); return smax(d,np.abs(p[...,2]-z0-rip)-t,.03)*.75
s.add(custom(haube,(0,1.70,.35),1.15),'n2',.07)
go.add(custom(lambda p:(lambda x,y:(lambda u:(lambda w:smax(smax(np.abs(x-w)-.030,np.abs(p[...,2]-.245-.30*(x/.9)**2)-.056,.016),np.maximum(1.16-y,y-2.27),.01)*.7)(.300+.610*np.maximum(np.sin(u**.80*pi),0)**.80))(np.clip((y-1.02)/1.30,0,1)))(np.abs(p[...,0]),p[...,1]),(0,1.70,.35),1.15),'n2',0)
def bauchf(p): # breite Bauchschilde am aufgerichteten Hals
    y=p[...,1]; zf=np.interp(y,[.10,.40,.70,1.0,1.4,1.75,2.06],[.560,.655,.705,.722,.640,.592,.595]); w=np.interp(y,[.1,.5,1.0,1.5,2.0],[.27,.30,.28,.235,.18]); q=np.abs(((y/.118)%1)-.5); return smax(smax(np.abs(p[...,0])-w,np.maximum(.10-y,y-2.02),.04),np.abs(p[...,2]-zf+.30*p[...,0]**2/.35*1.1)-.020-.016*np.clip((q-.05)*4,0,1)*np.clip(1-(q-.38)*9,0,1),.02)*.6
b.add(custom(lambda p:smax(bauchf(p),p[...,1]-.62,.0),(0,.4,.6),.50),'hip',0).add(custom(lambda p:smax(bauchf(p),np.abs(p[...,1]-1.0)-.385,.0),(0,1.0,.6),.55),'n1',0).add(custom(lambda p:smax(bauchf(p),1.380-p[...,1],.0),(0,1.7,.6),.52),'n2',0)
# goldene Wächteraugen auf der Haube
ro=T('rot','#d8352e',.0085,900,True,.3,0,.15,src='#c83a3a'); sw=T('schwarz','#171022',.0080,500,True,.2,src='#14101a'); HC=lambda x,y,dz=0:(x,y,.235+.30*(x/.9)**2+.050+dz); HN=nz(V(-.33,0,1)); HR=rot(0,-.33,0)
go.add(custom(lambda p:(lambda q:np.maximum(np.maximum(np.hypot(q[...,0],(np.abs(q[...,1])+.090))-.215,-9),np.abs(q[...,2])-.020))((p-V(*HC(.545,1.800)))@HR),HC(.545,1.800),.26),'n2',0)
ro.add(ell(HC(.545,1.800,.022),(.098,.092,.022),HR),'n2'); sw.add(ell(HC(.545,1.800,.042),(.040,.070,.016),HR),'n2')
go.add(tube([HC(.380,1.690),HC(.420,1.590),HC(.520,1.560),HC(.560,1.610),HC(.520,1.640)],[.020,.024,.022,.018,.008],15),'n2',0).add(tube([HC(.350,1.965),HC(.540,2.035),HC(.730,1.960)],[.012,.030,.010],10),'n2',0)
for i in range(5): la.add(ell(HC(.300+.10*i,1.400+.045*i*(i>1)+.02*i,-.004),(.028,.034,.020),HR),'n2',0)
# ---------- Kopf ----------
s.add(ell((0,2.160,.520),(.330,.240,.340)),'head').add(tube([(0,2.180,.620),(0,2.110,.900),(0,2.070,1.060)],[.270,.205,.140],9,((0,1,0),.78)),'head',.07).add(ell((.120,2.065,.960),(.110,.075,.120)),'head',.04).add(ell((.215,2.120,.700),(.145,.130,.190)),'head',.05)
s.add(tube([(.050,2.300,.960),(.170,2.375,.895),(.330,2.385,.690),(.400,2.400,.540)],[.036,.060,.050,.010],12),'head',.025).cut(ell(tuple(E+V(.020,-.004,.026)),(.100,.078,.098)),.014).add(lid(E,ER,1,.004,(-.50,1,-.02),.021),'head',.007).add(lid(E,ER,0,.040,None,.018),'head',.008).cut(ell((.060,2.130,1.150),(.022,.018,.035),rot(0,.3,.4)),.008)
mu=T('mund','#c02c4a',.0100,900,True,.35,src='#ff3a5a'); mu.add(ell((0,1.985,.760),(.220,.060,.250)),'head',0)
b.add(tube([(0,1.870,.560),(0,1.800,.800),(0,1.775,1.030),(0,1.790,1.160)],[.220,.200,.150,.085],11,((0,1,.15),.42)),'jaw',0); mu.add(tube([(0,1.900,.620),(0,1.850,.840),(0,1.825,1.060)],[.165,.150,.095],8,((0,1,.15),.35)),'jaw',0)
z=T('zahn','#fff4d8',.0070,1400,True,.16,src='#fff6e0'); z.add(tube([(.125,2.030,1.000),(.140,1.900,1.050),(.130,1.770,1.030),(.118,1.690,.985)],[.040,.034,.020,.004],12),'head',0).add(tube([(.085,1.820,1.090),(.095,1.900,1.100),(.090,1.945,1.085)],[.024,.017,.004],6),'jaw',0)
for z_ in (.78,.90): z.add(tube([(.190,2.010,z_),(.200,1.960,z_+.01),(.195,1.920,z_)],[.022,.016,.004],5),'head',0)
gi=T('gift','#6affda',.0070,300,True,.05,0,.8,src='#4af0e0'); gi.add(tube([(.118,1.680,.985),(.118,1.620,.985)],[.010,.022],4),'head',0)
zu=T('zunge','#ff4a66',.0075,900,True,.3,src='#ff3a5a'); zu.add(tube([(0,1.880,.950),(0,1.850,1.250),(0,1.890,1.420),(0,1.870,1.520)],[.046,.040,.036,.034],12,((0,1,0),.4)),'jaw',0).add(tube([(.004,1.872,1.500),(.060,1.900,1.600),(.120,1.960,1.700)],[.030,.022,.004],8,((0,1,0),.6)),'jaw',.008)
T('auge','#fff0b8',.0055,900,True,.05,0,.5,src='#ff3a2a').add(ell(tuple(E),ER),'head')
# ---------- Königlicher Kopfschmuck ----------
def tuch(p): # Kopftuch: Kappe über dem Hinterkopf mit Streifen, hinten ein Zopfbund
    q=(p-V(0,2.190,.470))/V(.372,.270,.345); l=ln(q); a=p[...,2]-.720+.55*(2.42-p[...,1]); return smax(np.abs(l-1)*.30-.020,smax(a,2.140-p[...,1],.02),.012)
go.add(custom(tuch,(0,2.25,.42),.46),'head',0); go.add(tube([(.345,2.160,.560),(.395,1.990,.560),(.390,1.800,.600),(.370,1.640,.640)],[.046,.072,.085,.088],11,((.35,.1,1),.34)),'head',.01)
go.add(tube([(0,2.425,.735),(.160,2.395,.700),(.300,2.280,.620),(.365,2.150,.555)],[.034]*4,14),'head',0).add(tube([(0,2.440,.745),(0,2.560,.800),(0,2.660,.740),(0,2.720,.800)],[.050,.066,.046,.012],12),'head',.01).add(ell((.045,2.560,.770),(.070,.085,.030)),'head',.01) # Uräus
la.add(ell((0,2.465,.800),(.050,.058,.034)),'head',0).add(ell((.155,2.425,.725),(.030,.030,.026)),'head',0).add(ell((.290,2.320,.650),(.028,.028,.026)),'head',0); ro.add(ell((.022,2.655,.800),(.014,.016,.014)),'head',0)
# Halskragen aus Gold, Perlen
for k,(y,r,x) in enumerate(((1.300,.345,.0),(1.225,.372,.0),(1.150,.395,.0))): P=[(np.sin(a)*r*1.02,y-.090*np.cos(a),.335+np.cos(a)*(r+.055)) for a in np.linspace(0,1.9,13)]; (go if k!=1 else la).add(tube(P,[.036]*13,22),'n1',0)
for i in range(5): a=i*.34; r=.400; go.add(tube([(np.sin(a)*r,1.120-.09*np.cos(a),.345+np.cos(a)*(r+.055)),(np.sin(a)*(r+.02),1.050-.09*np.cos(a),.350+np.cos(a)*(r+.065)),(np.sin(a)*(r+.02),.970-.09*np.cos(a),.350+np.cos(a)*(r+.055))],[.026,.044,.006],7),'n1',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='schuppen':
        c=lay(c,(1-q)*.35,(.58,.55,.85)); r_=np.clip(np.sin(z_*5.44+1.1)*3,0,1)*(z_<.0); c=lay(c,r_*.55,(.62,.55,1.05)); h_=(y>1.05)&(z_>.0)
        u=np.clip((y-1.02)/1.30,0,1); w=.300+.610*np.maximum(np.sin(u**.80*pi),0)**.80; f=np.clip((x-.26)/.06,0,1)*(y>1.05)*(y<2.3)*(z_<.72)*(no[:,2:3]>0); c=c*(1-f*.85)+np.array([.19,.12,.38])*f*.85; s_=np.clip(np.cos((w-x)*34)*3-1.6,0,1)*f*.7; c=c*(1-s_)+np.array([.25,.80,.82])*s_
        c=lay(c,blob(p,tuple(E),(.14,.11,.12))*.5,(.45,.40,.65)); c=lay(c,np.clip((z_-.9)/.2,0,1)*(y>1.9)*.4,(.80,.85,1.1))
    elif n=='bauch': c=lay(c,(1-q)*.3,(.85,.70,.60)); c=lay(c,np.clip((z_<.0)*1.,0,1)*.25,(.9,.8,.75))
    elif n=='gold':
        f=((np.hypot(x/.372,(z_-.47)/.345)<1.12)&(y>2.17)&(y<2.50)&(z_<.70))|((y<2.13)&(y>1.60)&(x>.30)&(z_>.45)&(z_<.75)&(x<.48)); k_=(((y+z_*.0)/.062)%1<.46)*f*.92; c=c*(1-k_)+np.array([.10,.24,.66])*k_
    return c
auge=lambda p:augen(p,E,ER,'#ff5a1e',(.12,-.10,1),.14,'#ffe9a0',2.8)
OFFEN={'schuppen','bauch','gold'}
STOFF=dict(schuppen='schuppen',bauch='schuppen',gold='gold',tuerkis='glut',rot='glatt',schwarz='glatt',mund='haut',zahn='horn',gift='glut',zunge='haut')
DICHTE=dict(auge=1.5,mund=.5)
wichtig=lambda p:(p[:,1]>1.66)&(p[:,1]<2.45)&(np.abs(p[:,0])<.42)&(p[:,2]>.55)
SCHATTEN=(.10,.10,.26)
