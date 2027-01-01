# Sawmaster (Zwischenboss Lumberjack Lodge): tobsüchtiger Biber-Holzfäller. Riesige Nagezähne (einer aus Gold), Karohemd, verbeulter Schutzhelm mit Grubenlampe, Schuppenkelle und in jeder Faust eine Kreissäge mit Auspuff
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=V(.811,-.585,0); N=V(.585,.811,0); H=V(1.253,1.061,0); E=V(.140,2.050,.345); ER=.070
def zot(q,o,b,L,w,d=.5):
    q=V(*q); o=nz(V(*o)); b=V(*b); b=nz(b-o*(b@o)); return tube([tuple(q-o*L*.1),tuple(q+o*L*.35+b*L*.10),tuple(q+o*L*.72+b*L*.07),tuple(q+o*L-b*L*.04)],[w*.7,w,w*.62,.005],8,(tuple(b),d))
# ---------- Biberkopf und Pelz ----------
s=T('fell','#9a5a30',.0105,8500,True,.72,src='#7a4a28',tau=.035)
s.add(ell((0,1.960,.040),(.345,.320,.320)),'head').add(ell((.190,1.860,.160),(.190,.190,.190)),'head',.08).add(ell((.095,1.865,.400),(.150,.125,.140)),'head',.05).add(ell((0,1.930,.400),(.120,.100,.130)),'head',.05)
s.add(ell((.345,2.090,-.040),(.095,.105,.055)),'head',.03).cut(ell((.360,2.090,.010),(.056,.064,.040)),.02)
s.add(tube([(.020,2.120,.430),(.120,2.155,.420),(.250,2.180,.300)],[.040,.056,.026],9),'head',.025).cut(ell(tuple(E+V(.008,0,.035)),(.082,.068,.070)),.014).add(lid(E,ER,1,.012,(-.58,1,-.02),.018),'head',.007).add(lid(E,ER,0,.040,None,.017),'head',.008)
s.add(ell((0,1.110,.040),(.520,.480,.420)),'body').add(ell((0,1.450,.000),(.430,.300,.330)),'body',.10).add(ell((0,1.680,.020),(.260,.160,.230)),'head',.08)
s.add(cap((.840,1.360,0),(1.130,1.150,0),.140,.155),'fore*',.05).add(ell((.970,1.270,0),(.190,.160,.170),rot(0,0,-.62)),'fore*',.05); faust(s,None,tuple(H),U,N,1.22)
z=T('zotteln','#7c4424',.0100,5200,False,.78,src='#5a3420',tau=.04); z2=T('zotteln2','#c98a50',.0100,3800,False,.76,src='#a8703c',tau=.04)
for sd in (1,-1):
    for i in range(8): a=-.35+i*.30; (z if i%2 else z2).add(zot((sd*(.315+.02*np.sin(a)),1.930-.20*np.sin(a),.130-.02*i),(sd*.8,-.35-.45*np.sin(a),-.25),(sd*.4,.1,1),.20,.056),'head',.008)
    for k in range(8): a=k*pi/4; d_=V(sd*N[0],N[1],0)*np.cos(a)+V(0,0,1)*np.sin(a); z.add(zot(tuple(V(sd*.990,1.255,0)+d_*.150),tuple(V(sd*U[0],U[1],0)+d_*.30),tuple(d_),.21,.056),'fore'+'LR'[sd<0],.01)
    for i in range(3): z.add(zot((sd*(.060+.075*i),2.175+.012*i,.440-.055*i),(sd*.8,.25,-.15),(0,.2,1),.13,.034),'head',.01) # buschige Brauen
for i in range(9): x=(i-4)*.060; (z2 if i%2 else z).add(zot((x,1.770-.012*abs(i-4),.370-.018*abs(i-4)),(x*1.6,-1,.10),(0,0,1),.23-.018*abs(i-4),.048),'head',.008) # Kinnbart
for i in range(22): # heller Brustpelz im offenen Hemd
    r=i//4; y=1.600-r*.110; x=((i%4)-1.5+.5*(r%2))*.085*min(1,.45+.75*max(0,(y-.95)/.65)); zz=np.interp(y,[1.0,1.2,1.5,1.62],[.445,.455,.345,.290]); z2.add(zot((x,y,zz),(x*.6,-1,.10),(0,.1,1),.19,.056),'body',.008)
na=T('nase','#2a171a',.0080,500,True,.22,src='#1a1014'); na.add(ell((0,2.005,.530),(.098,.066,.058)),'head').add(ell((.060,1.990,.520),(.050,.045,.048)),'head',.02)
mu=T('mund','#4a1420',.0100,250,True,.45,src='#2a1016'); mu.add(ell((0,1.755,.405),(.130,.060,.085)),'head',0)
zh=T('zahn','#fff0c6',.0070,900,False,.18,src='#fff0d0'); zh.add(box((.060,1.690,.515),(.052,.125,.020),.016,rot(.10,0,.03)),'head',0).cut(ell((.100,1.560,.53),(.036,.046,.06)),.006)
go=T('gold','#f0a92c',.0080,3200,False,.20,1,src='#ffd86a'); go.add(box((-.060,1.690,.515),(.052,.125,.020),.016,rot(.10,0,-.03)),'head',0)
T('auge','#fff2d0',.0052,800,True,.05,0,.40,src='#ff3a2a').add(ell(tuple(E),ER),'head')
# ---------- Schutzhelm ----------
he=T('helm','#ff9a1f',.0095,4200,False,.26,src='#ffa82a',tau=.03)
he.add(custom(lambda p:smax((ln((p-V(0,2.130,.000))/V(.410,.320,.420))-1)*.34,2.150-p[...,1],.03),(0,2.28,0),.44),'head').add(custom(lambda p:smax(np.hypot(p[...,0]/.47,(p[...,2]-.05)/.53)*.5-.5,np.abs(p[...,1]-2.165+.05*np.clip(p[...,2]-.1,0,1))-.022,.015),(0,2.165,.05),.56),'head',.02)
for x in (-.13,0,.13): he.add(tube([(x,2.330+.06*(x==0),.300),(x,2.450-.25*abs(x),.100),(x,2.450-.25*abs(x),-.160),(x,2.300,-.340)],[.026,.036,.036,.026],12),'head',.02)
he.cut(ell((-.250,2.420,.200),(.085,.070,.085)),.05) # Beule
ei=T('eisen','#5b5868',.0095,5200,False,.38,1,src='#5a5464',tau=.02); gl=T('licht','#fff2a0',.0085,900,False,.2,0,1.0,src='#ffe07a')
ei.add(zyl((0,2.290,.440),(0,.10,1),.088,.100,.050,.015),'head',0); go.add(reif((0,2.296,.492),nz(V(0,.1,1)),.092,.020),'head',0); gl.add(ell((0,2.294,.480),(.082,.082,.040)),'head',0)
ei.add(tube([(.400,2.200,.100),(.420,2.200,-.10),(.300,2.190,-.300),(0,2.180,-.400),(-.300,2.190,-.300),(-.420,2.200,-.10),(-.400,2.200,.100)],[.018]*7,26),'head',0)
bs=T('stift','#e83a2a',.0070,500,False,.4,src='#d8423a'); bs.add(cap((.385,2.080,.220),(.400,2.120,-.170),.026),'head',0); zh.add(tube([(.385,2.080,.215),(.380,2.072,.290)],[.026,.004],4),'head',0) # Bleistift hinterm Ohr
# ---------- Karohemd ----------
h=T('hemd','#d23a30',.0120,7500,False,.78,src='#b8702a',tau=.035)
def rumpf(p):
    a=(ln((p-V(0,1.110,.040))/V(.565,.525,.465))-1)*.46; b=(ln((p-V(0,1.450,.000))/V(.480,.345,.375))-1)*.36; d=smin(a,b,.10); off=.075+.20*np.clip((p[...,1]-.95)/.65,0,1); d=smax(np.abs(d)-.022,np.maximum(.800-p[...,1],p[...,1]-1.700+.25*np.abs(p[...,0])*0),.015); return smax(d,np.where(p[...,2]>0,off-np.abs(p[...,0]),-1),.02)
h.add(custom(rumpf,(0,1.22,.02),.80),'body')
for sd in (1,-1):
    L='LR'[sd<0]; f=lambda q,sd=sd:(sd*q[0],q[1],q[2]); u_=V(sd*U[0],U[1],0)
    h.add(tube([f((.420,1.560,0)),f((.600,1.545,0)),f((.740,1.450,0)),f((.850,1.360,0))],[.200,.225,.205,.190],11),'arm'+L,.05).add(tube([f((.845,1.362,0)),f((.915,1.310,0))],[.212,.214],4),'arm'+L,.012)
    h.add(tube([(sd*.110,1.700,.230),(sd*.200,1.640,.345),(sd*.255,1.520,.385)],[.060,.070,.015],9,((.2*sd,.2,1),.4)),'body',.01) # Kragen
    go.add(ell((sd*.150 if 0 else .165,1.330-.0*sd,.455),.001),'body',0)
for y in (.90,1.03,1.16,1.29): go.add(ell((.150+.06*np.clip((y-.95)/.65,0,1)*2,y,.520-.30*(y-1.05)**2-.05*(y>1.2)),(.026,.026,.014)),'body',0)
# ---------- Gürtel, Hosenträger, Hose, Stiefel ----------
le=T('leder','#5e3722',.0105,5200,False,.55,src='#4a2c1a',tau=.03); je=T('jeans','#41649c',.0120,4800,True,.75,src='#3a4a68',tau=.04)
le.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.560,(p[...,2]-.03)/.480)-1)*.5-.022,np.abs(p[...,1]-.840)-.062,.012),(0,.84,.03),.62),'body',0)
go.add(zahnrad((0,.840,.520),(0,0,1),.120,.022,10,.20,.045),'body',0); ei.add(ell((0,.840,.520),.040),'body',0)
for sd in (1,-1):
    le.add(tube([(sd*.300,.880,.440),(sd*.335,1.120,.480),(sd*.320,1.400,.375),(sd*.300,1.640,.200),(sd*.270,1.690,-.02),(sd*.300,1.500,-.345),(sd*.250,1.150,-.440),(sd*.200,.880,-.440)],[.048]*8,26,((0,.25,1),.42)),'body',0); go.add(ell((sd*.318,1.000,.490),(.040,.040,.018)),'body',0)
le.add(box((-.490,.720,.250),(.085,.110,.065),.03,rot(0,-1.0,.06)),'hip',0); ei.add(box((-.500,.870,.262),(.020,.090,.014),.006,rot(0,-1.0,.16)),'hip',0).add(box((-.505,.960,.266),(.055,.030,.026),.01,rot(0,-1.0,.16)),'hip',0) # Werkzeugtasche
je.add(ell((0,.740,.010),(.470,.235,.380)),'hip').add(cap((.255,.720,0),(.318,.400,.02),.215,.175),'leg*',.05).add(cap((.318,.400,.02),(.335,.250,.02),.178,.190),'shin*',.03).add(reif((.335,.235,.02),V(0,1,0),.168,.042),'shin*',.02)
bo=T('stiefel','#7a4526',.0105,2800,True,.5,src='#3a2a20'); bo.add(ell((.345,.150,.110),(.165,.140,.270)),'shin*').add(cap((.338,.130,-.02),(.336,.240,-.01),.145,.150),'shin*',.05); so=T('sohle','#2b1b18',.0100,900,True,.7,src='#1d1510'); so.add(custom(lambda p:smax((np.hypot((p[...,0]-.345)/.180,(p[...,2]-.105)/.300)-1)*.2,np.abs(p[...,1]-.030)-.032,.01),(.345,.03,.105),.33),'shin*')
ka=T('kappe','#8d90a4',.0090,900,True,.26,1,src='#d9a441'); ka.add(custom(lambda p:smax((ln((p-V(.345,.140,.130))/V(.172,.135,.265))-1)*.15,np.maximum(.215-p[...,2],.050-p[...,1]),.014),(.345,.13,.28),.22),'shin*')
# ---------- Biberkelle ----------
ke=T('kelle','#4d3230',.0110,3200,True,.55,src='#3a2a28'); ke.add(tube([(0,.720,-.320),(0,.620,-.560),(0,.640,-.820),(0,.800,-1.080),(0,.960,-1.200)],[.150,.190,.300,.290,.170],15,((0,1,.45),.30)),'hip',0)
for i in range(7):
    for sg in (1,-1): ke.groove(tube([(-.34,.66+.06*abs(i-2),-.30-.16*i+sg*.20),(0,.66+.055*abs(i-2),-.30-.16*i),(.34,.66+.06*abs(i-2),-.30-.16*i-sg*.20)],[.001]*3,9),.016,.016)
# ---------- Kreissägen ----------
bl=T('blatt','#c9d2e0',.0095,5600,False,.20,1,src='#d0d8e4')
def saege(sd,bo_,R,HZ,n,g):
    h0=V(sd*H[0],H[1],4.); u_=V(sd*U[0],U[1],0); n_=V(sd*N[0],N[1],0); w=lambda u,n1,z_:tuple(h0+u_*u+n_*n1+V(0,0,z_)); C_=V(*w(0,0,HZ)); zc=V(0,0,1)
    def f(p):
        q=p-C_; x=q@u_*sd; zz=q[...,2]; l=np.hypot(x,zz); a=np.arctan2(zz,x); fr=(a*n/(2*pi))%1; d=(l-R*(1-.13*fr))*.62; sl=np.abs(((a*6/(2*pi)+.15+.35*l/R)%1)-.5)*2*pi/6*l; d=smax(d,-np.maximum(sl-.022*g,np.abs(l-R*.60)-R*.17),.008); return smax(d,np.abs(q@n_)-.014-.016*np.clip((l-R*.82)/(R*.1),0,1)*0-.012*np.clip((R*.5-l)/(R*.1),0,1),.006)
    bl.add(custom(f,tuple(C_),R+.02),bo_,0)
    ei.add(zyl(tuple(C_),tuple(n_),.115*g,.115*g,.070,.015),bo_,0); go.add(zahnrad(tuple(C_),tuple(n_),.090*g,.092,6,.0),bo_,0)
    for i in range(6): a=i*pi/3; ei.add(ell(tuple(C_+(u_*np.cos(a)+zc*np.sin(a))*.165*g+n_*.034),.022),bo_,0).add(ell(tuple(C_+(u_*np.cos(a)+zc*np.sin(a))*.165*g-n_*.034),.022),bo_,0)
    le.add(cap(w(0,0,-.17),w(0,0,.19),.060),bo_,0); [le.add(reif(w(0,0,-.13+.048*k),nz(V(.1,.1,1)),.056,.016),bo_,.008) for k in range(7)]; go.add(ell(w(0,0,-.200),(.078,.078,.050)),bo_,0)
    he.add(box(w(0,0,.330),(.125*g,.135*g,.150*g),.03,rot(0,0,float(np.arctan2(u_[1],u_[0]))),.05),bo_,0); ei.add(box(w(0,0,.330),(.140*g,.150*g,.030),.012,rot(0,0,float(np.arctan2(u_[1],u_[0])))),bo_,0)
    for k in (-1,1): ei.add(tube([w(0,.085*g*k,.400),w(0,.075*g*k,.400+(HZ-.4)*.5),w(0,.055*k*g,HZ)],[.050*g,.042*g,.060*g],8),bo_,0)
    for k in range(3): ei.add(box(w(-.130*g,0,.265+.060*k),(.020,.090*g,.014),.006,rot(0,0,float(np.arctan2(u_[1],u_[0])))),bo_,0)
    P_=[w(.10*g,.10*g,.260),w(.20*g,.14*g,.230),w(.24*g,.20*g,.120),w(.24*g,.26*g,-.02)]; go.add(tube(P_,[.040*g,.042*g,.042*g,.054*g],13),bo_,0); gl.add(ell(P_[3],(.040*g,.040*g,.022)),bo_,0)
    def schutz(p): q=p-C_; x=q@u_*sd; zz=q[...,2]; l=np.hypot(x,zz); d=smax(np.abs(l-R*.80)-R*.235,np.abs(np.abs(q@n_)-.055)-.014,.010); k_=smax(np.abs(l-R*1.03)-.016,np.abs(q@n_)-.066,.010); return smax(np.minimum(d,k_),zz+R*.42-.10*R*np.cos(x*6/R),.015)
    he.add(custom(schutz,tuple(C_),R*1.08),bo_,0)
saege(1,'off',.640,.940,18,1.0); saege(-1,'wep',.850,1.120,22,1.25)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=p[:,:1]; z_=p[:,2:3]; ax=np.abs(x)
    if n=='fell': c=lay(c,(1-q)*.35,(.68,.56,.60)); c=lay(c,blob(p,(.07,1.86,.48),(.20,.12,.12))*.75,(1.45,1.5,1.6)); c=lay(c,blob(p,tuple(E),(.12,.10,.11))*.55,(.48,.40,.45)); c=lay(c,blob(p,(.36,2.09,.02),(.05,.06,.05))*.7,(1.4,.9,1.0))
    elif n=='hemd':
        arm=ax>.52; u=np.where(arm,(ax*U[0]+y*U[1]),y); w_=np.where(arm,z_*1.,np.arctan2(x,z_+.02)*.46); k1=(np.abs(((u/.185)%1)-.5)<.25)*1.; k2=(np.abs(((w_/.185)%1)-.5)<.25)*1.; c=lay(c,(k1+k2)*.36,(.22,.16,.30)); l_=np.clip((.045-np.minimum(np.abs(((u/.185+.5)%1)-.5),np.abs(((w_/.185+.5)%1)-.5)))/.02,0,1); c=lay(c,l_*.55,(1.25,3.6,2.2)); c=lay(c,(1-q)*.25,(.70,.60,.72))
    elif n=='jeans': c=lay(c,(1-q)*.3,(.66,.68,.82)); c=lay(c,blob(p,(.32,.52,.18),(.13,.13,.14))*.6,(1.6,1.45,1.3)); c=lay(c,np.clip((.25-y)/.03,0,1)*.5,(1.5,1.4,1.3))
    elif n=='helm': k_=np.clip(np.sin(x*23+y*9)*np.sin(y*19+z_*15)*3-2.1,0,1)*(z_<3); c=lay(c,k_*.6,(.62,.52,.55)); c=lay(c,(1-q)*.25,(.85,.66,.62)); w_=(z_>3)*(((z_*5+ax*3)%1)<.5); c=lay(c,w_*.0,(1,1,1))
    elif n=='zahn': c=lay(c,np.clip((1.62-y)/.06,0,1)*.35,(1,.92,.75))
    elif n=='stiefel': c=lay(c,(1-q)*.3,(.62,.55,.60)); c=lay(c,np.clip((.13-y)/.08,0,1)*.45,(.62,.55,.55))
    elif n=='blatt': c=lay(c,np.clip(np.sin(z_*90)*.5+.5,0,1)*.12,(.8,.85,.95))
    elif n=='kelle': c=lay(c,q*.35,(1.5,1.35,1.3))
    return c
auge=lambda p:augen(p,E,ER,'#e8421c',(-.05,-.10,1),.20,'#fff4d8')
OFFEN={'fell','zotteln','zotteln2','hemd','helm','leder','jeans'}
STOFF=dict(fell='haar',zotteln='haar',zotteln2='haar',nase='haut',mund='haut',zahn='horn',gold='gold',helm='glatt',eisen='eisen',licht='glut',stift='holz',hemd='stoff',leder='leder',jeans='stoff',stiefel='leder',sohle='leder',kappe='eisen',kelle='schuppen',blatt='eisen')
DICHTE=dict(auge=1.6,mund=.4)
wichtig=lambda p:(p[:,1]>1.56)&(p[:,1]<2.20)&(np.abs(p[:,0])<.34)&(p[:,2]>.22)&(p[:,2]<1.)
SCHATTEN=(.20,.10,.16)
