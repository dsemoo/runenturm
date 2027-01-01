# Snapvine (Boss Jungle Temple): gefräßige Fangpflanze. Zwiebelkörper auf lebenden Wurzeln, Dornenhals, riesige Klappfalle mit Zähnen und Blütenkranz, zwei Ranken mit kleinen Mäulern
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); HG=V(0,2.170,.020); RO=rot(-.20,0,0); RU=rot(.15,0,0); ob=lambda x,y,z_:tuple(HG+RO@V(x,y,z_)); un=lambda x,y,z_:tuple(HG+RU@V(x,y,z_))
E=V(*ob(.300,.515,.880)); ER=.118
# ---------- Kopf: zwei Fangblätter ----------
CO=V(0,.0,.640); RAo=V(.800,.520,.760); RAi=V(.690,.375,.640); RBo=V(.760,.380,.740); RBi=V(.650,.235,.620)
def lappen(R,c,ra,ri,sg): # halbe Schale mit dickem, gewelltem Rand
    def fn(p):
        q=(p-HG)@R-c; a=np.arctan2(q[...,0],q[...,2]); k=1+.022*np.cos(a*9); d=(ln(q/ra)/k-1)*float(ra[1])*1.02; i=(ln(q/ri)-1)*float(ri[1]); rim=np.hypot((np.hypot(q[...,0]/(ra[0]*.93),q[...,2]/(ra[2]*.93))-1)*.70,q[...,1]-sg*.02)-.075; return smin(smax(smax(d,-i,.03),-sg*q[...,1],.03),rim,.05)*.8
    return custom(fn,tuple(HG+R@(c+V(0,sg*.15,0))),1.0)
k=T('blatt','#55a832',.0140,12000,False,.46,tau=.03)
k.add(lappen(RO,CO,RAo,RAi,1),'head',0).add(lappen(RU,CO,RBo,RBi,-1),'jaw',0)
for sd in (1,-1): k.add(ell(ob(sd*.300,.455,.825),(.165,.165,.160)),'head',.06)
for a_ in (-.9,-.45,0,.45,.9): k.groove(tube([tuple(HG+RO@(CO+V(np.sin(a_)*np.sin(t)*.80,np.cos(t)*.52,-.0+np.cos(a_)*np.sin(t)*.76))) for t in np.linspace(.35,1.35,7)],[.001]*7,12),.020,.022)
# Hals, Zwiebel
k.add(tube([(0,1.180,-.020),(0,1.480,-.200),(0,1.800,-.260),(0,2.060,-.130),(0,2.150,-.020)],[.270,.205,.190,.215,.230],16),'body',.04).add(ell(tuple(HG+V(0,.02,-.06)),(.250,.220,.170)),'head',.06)
zw=T('zwiebel','#a33a86',.0135,4200,False,.48,tau=.05); zw.add(ell((0,.930,0),(.560,.520,.540)),'body').add(ell((0,1.230,-.02),(.300,.220,.290)),'body',.10)
for i in range(12): a=i*pi/6; zw.groove(tube([(np.sin(a)*.14,1.420,np.cos(a)*.14-.02),(np.sin(a)*.44,1.230,np.cos(a)*.43),(np.sin(a)*.57,.930,np.cos(a)*.55),(np.sin(a)*.40,.560,np.cos(a)*.39)],[.001]*4,10),.030,.028)
# ---------- Rachen, Zunge, Zähne ----------
ra=T('rachen','#e02a78',.0130,3600,False,.30,0,.10,tau=.02)
def futter(R,c,ri,sg): return custom(lambda p:(lambda q:smax(np.abs((ln(q/ri)-1)*float(ri[1]))-.016,-sg*q[...,1]-.02,.02))((p-HG)@R-c)*.8,tuple(HG+R@(c+V(0,sg*.1,0))),.85)
ra.add(futter(RO,CO,RAi,1),'head',0).add(futter(RU,CO,RBi,-1),'jaw',0)
zu=T('zunge','#ff7fb4',.0110,1900,False,.24,tau=.05); P_=[un(0,-.10,.18),un(.02,-.06,.60),un(.03,.030,1.10),un(.05,.045,1.44),un(.07,-.120,1.60),un(.09,-.330,1.58),un(.08,-.440,1.66)]; zu.add(tube(P_,[.090,.155,.170,.150,.130,.095,.030],20,((0,1,.25),.50)),'jaw').groove(tube([tuple(V(*q)+V(0,.05,.03)) for q in P_],[.001]*7,18),.026,.022)
z=T('zahn','#fff3d6',.0090,4200,False,.24)
def zaehne(R,ro,sg,n,L,bn,ph):
    for i in range(n):
        a=-2.05+4.10*(i+ph)/(n-1+2*ph)
        if bn=='jaw' and abs(a)<.25: continue # Platz für die Zunge
        o=V(np.sin(a),0,np.cos(a)); c=CO+V(np.sin(a)*ro[0]*.96,0,np.cos(a)*ro[2]*.96); l=L*(1.-.28*(i%2))*(1-.35*max(0,abs(a)-1.1)); z.add(tube([tuple(HG+R@(c-V(0,sg*-.02,0))),tuple(HG+R@(c+o*.085+V(0,-sg*l*.45,0))),tuple(HG+R@(c+o*.045+V(0,-sg*l,0)))],[.058,.046,.004],8),bn,0)
zaehne(RO,RAo,1,15,.330,'head',0); zaehne(RU,RBo,-1,14,.290,'jaw',.5)
# ---------- Augen ----------
T('auge','#ffe88a',.0062,900,True,.05,0,.25).add(ell(tuple(E),ER),'head')
l_=T('lid','#3c8a30',.0095,1900,True,.50); l_.add(lid(E,ER,1,.026,(-.70,1,.0),.024),'head',0).add(lid(E,ER,0,.060,None,.022),'head',.01)
l_.add(tube([tuple(E+V(-.190,.045,.100)),tuple(E+V(-.060,.145,.100)),tuple(E+V(.110,.225,.020)),tuple(E+V(.300,.360,-.120))],[.030,.070,.064,.005],10,((.2,1,.3),.55)),'head',.01)
# ---------- Blütenkranz hinter dem Kopf ----------
bl=T('bluete','#ff5a9e',.0110,7000,False,.50,tau=.03)
def petal(t,p0,d,o,L,w_,bn,bi=.35,dk=.020,wi=0.): # Blütenblatt: breit, spitz, nach außen gewölbt
    p0=V(*p0); d=nz(V(*d)); o=V(*o); o=nz(o-d*(o@d)); s_=np.cross(d,o)
    def fn(p):
        q=p-p0; y=q@d; x=q@s_; n=q@o; u=np.clip(y/L,0,1); W=w_*np.maximum(np.sin(pi*np.clip(u*.86+.14,0,1)),0)**.75; nn=n-bi*L*(u**2-u*.3)+.55*x*x/w_-.018*np.cos(np.minimum(np.abs(x)/w_,1)*9)*u+wi*np.sin(u*9)*x; e=np.hypot(np.maximum(np.abs(x)-W,0),np.maximum(np.maximum(y-L,-y),0)); return (np.hypot(e,nn)-dk)*.62
    t.add(custom(fn,tuple(p0+d*L*.5+o*bi*L*.3),L*1.0+w_),bn,.006)
for i in range(9): # äußerer Kranz
    a=-2.15+i*4.30/8; petal(bl,tuple(HG+V(np.sin(a)*.16,  .06+np.cos(a)*.16,-.10)),(np.sin(a),np.cos(a)*.95+.12,-.28),(0,.2,-1),.80-.08*(i%2),.215,'head')
b2=T('bluete2','#ffc23e',.0110,3200,False,.50,tau=.03)
for i in range(8): a=-1.9+i*3.80/7; petal(b2,tuple(HG+V(np.sin(a)*.16,.06+np.cos(a)*.16,-.09)),(np.sin(a),np.cos(a)+.10,-.16),(0,.2,-1),.56,.130,'head',.30)
# ---------- Blätter an der Zwiebel ----------
bt=T('laub','#3f9a3a',.0120,6000,False,.52,tau=.04)
for i in range(7): a=i*2*pi/7+.22; petal(bt,(np.sin(a)*.20,1.290,np.cos(a)*.20),(np.sin(a),.42+.16*(i%2),np.cos(a)),(0,-1,0),.74+.08*(i%2),.185,'body',.42,.020)
for i in range(6): a=i*2*pi/6; petal(bt,(np.sin(a)*.36,.660,np.cos(a)*.36),(np.sin(a),.05,np.cos(a)),(0,-1,0),.56,.150,'body',.42,.020)
# ---------- Dornen, Warzen ----------
do=T('dorn','#e8b04a',.0085,1500,False,.30)
for i in range(13): t=.06+i*.066; c=curve([(0,1.180,-.020),(0,1.480,-.200),(0,1.800,-.260),(0,2.060,-.130)],30)[min(29,int(t*30))]; a=i*2.4; o=V(np.sin(a),.12,np.cos(a)); do.add(tube([tuple(c+o*.17),tuple(c+o*.25+V(0,.02,0)),tuple(c+o*.33+V(0,-.02,0))],[.048,.030,.003],7),'body',0)
sp=T('sporen','#b8ff4a',.0085,1700,False,.3,0,.9)
for a,t in ((-.75,.62),(-.30,.42),(.28,.50),(.70,.70),(1.15,.95),(-1.20,.95),(.0,.86),(-.02,.20)): c=HG+RO@(CO+V(np.sin(a)*np.sin(t)*.80,np.cos(t)*.52,np.cos(a)*np.sin(t)*.76-.02)); sp.add(ell(tuple(c),(.052,.036,.052) if abs(a)>.1 else (.064,.040,.064)),'head',0)
# ---------- Ranken mit kleinen Mäulern ----------
v_=T('ranke','#3f8f34',.0110,8500,True,.50,tau=.04); AP=[(.380,1.330,.020),(.680,1.520,.060),(.980,1.440,.180),(1.110,1.180,.330),(1.060,.980,.480)]; v_.add(tube(AP,[.105,.090,.080,.078,.085],18),'arm*')
MC=V(1.060,.920,.580); RM=rot(.25,-.16,0); m3=lambda x,y,z_:tuple(MC+RM@V(x,y,z_)); rm=T('kleinrachen','#e02a78',.0100,900,True,.35,0,.1); zk=T('kleinzahn','#fff3d6',.0070,1700,True,.24)
def klein(sg):
    R=RM@rot(-.48*sg,0,0)
    def fn(p): q=(p-MC)@R; q=q-V(0,0,.150); return smax(smax((ln(q/V(.205,.150,.230))-1)*.150,-sg*q[...,1],.02),-(ln(q/V(.155,.100,.180))-1)*.10,.02)
    v_.add(custom(fn,tuple(MC+R@V(0,sg*.05,.15)),.27),'arm*',.01); rm.add(custom(lambda p:(lambda q:smax(np.abs((ln(q/V(.160,.104,.185))-1)*.104)-.010,-sg*q[...,1],.01))((p-MC)@R-V(0,0,.150)),tuple(MC+R@V(0,sg*.05,.15)),.24),'arm*',0)
    for i in range(8): a=-1.75+i*.5+(0 if sg>0 else .22); q=V(np.sin(a)*.185,0,.150+np.cos(a)*.208); o=V(np.sin(a),0,np.cos(a)); zk.add(tube([tuple(MC+R@q),tuple(MC+R@(q+o*.02-V(0,sg*.05,0))),tuple(MC+R@(q-V(0,sg*.105,0)))],[.026,.019,.003],6),'arm*',0)
klein(1); klein(-1)
for t_,sd in ((.28,1),(.55,-1)): c=curve(AP,30)[int(t_*29)]; petal(v_,tuple(c),(.25*sd,.9,-.35*sd),(.3,-.3,1),.27,.085,'arm*',.3,.016)
# ---------- Wurzeln ----------
w=T('wurzel','#7a5a34',.0135,7500,False,.74,tau=.05)
for i in range(6):
    a=(i+.5)/6*2*pi; o=V(np.sin(a),0,np.cos(a)); s_=V(o[2],0,-o[0]); q=(-1)**i; P_=[tuple(o*.300+V(0,.720,0)),tuple(o*.560+V(0,.700,0)),tuple(o*.740+V(0,.430,0)+s_*.05*q),tuple(o*.860+V(0,.130,0)),tuple(o*1.060+V(0,.050,0)-s_*.10*q),tuple(o*1.290+V(0,.060,0)+s_*.06*q),tuple(o*1.420+V(0,.170,0)+s_*.16*q)]; R_=[.150,.150,.128,.112,.090,.062,.012]
    for j,(a0,b0) in enumerate(((0,3),(2,5),(4,7))): w.add(tube(P_[a0:b0],R_[a0:b0],12,None,.18,5,tuple(s_),.8),'t%d%s'%(i,('','b','c')[j]),.03)
    for g_,L in ((.35,.24),(-.45,.20)): w.add(tube([P_[3],tuple(V(*P_[3])+(o*np.cos(g_*2)+s_*np.sin(g_*2))*L*.6+V(0,-.07,0)),tuple(V(*P_[3])+(o*np.cos(g_*2)+s_*np.sin(g_*2))*L*1.25+V(0,-.09,0))],[.060,.042,.006],8),'t%db'%i,.03)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=p[:,:1]; z_=p[:,2:3]
    if n=='blatt':
        c=lay(c,(1-q)*.40,(.50,.66,.62)); g=(p-HG)@RO-CO; h=(p-HG)@RU-CO; s1=np.clip(np.cos(np.arctan2(g[:,:1],g[:,2:3])*8)*2.2-1.0,0,1)*(g[:,1:2]>.10)*(z_>.1); c=lay(c,s1*.45,(.62,.72,.50))
        for a_,ro in ((g,RAo),(h,RBo)): d=np.abs(np.hypot(a_[:,:1]/ro[0],a_[:,2:3]/ro[2])-.95); r_=np.clip((.13-d)/.07,0,1)*(np.abs(a_[:,1:2])<.11)*(z_>.15); c=c*(1-r_*.8)+np.array([.93,.20,.42])*r_*.8
        c=lay(c,np.clip((1.7-y)/.5,0,1)*.4,(.75,.80,.85)); c=lay(c,blob(p,tuple(E),(.20,.18,.18))*.5,(.62,.70,.60))
    elif n=='zwiebel': c=lay(c,np.clip((y-.95)/.45,0,1)*.75,(.95,1.9,.60)); c=lay(c,(1-q)*.45,(.55,.45,.70)); 
    elif n=='rachen': g=(p-HG)-np.array([0,0,.6]); c=lay(c,np.clip((.35-z_)/.5,0,1)*.8,(.30,.20,.34)); k=np.clip(np.sin(x*22)*np.sin(z_*22)*3-1.5,0,1); c=lay(c,k*.5,(1.2,2.6,1.7))
    elif n in('bluete','bluete2'): d=ln(p-HG)[:,None]; c=lay(c,np.clip((.50-d)/.4,0,1)*.7,(.62,.35,.75) if n=='bluete' else (1.0,.62,.5)); c=lay(c,np.clip((d-.50)/.3,0,1)*.45,(1.05,1.5,1.25)); c=lay(c,(1-q)*.2,(.75,.6,.85))
    elif n=='laub': d=np.hypot(x,z_); c=lay(c,np.clip((d-.45)/.4,0,1)*.5,(1.75,1.35,.8)); c=lay(c,(1-q)*.45,(.50,.62,.66))
    elif n=='ranke': d=ln((np.c_[np.abs(x),y,z_]-MC))[:,None]; c=lay(c,np.clip((.42-d)/.15,0,1)*.45,(1.5,1.3,.9)); c=lay(c,(1-q)*.4,(.5,.66,.62))
    elif n=='wurzel': c=lay(c,(1-q)*.45,(.55,.48,.62)); c=lay(c,np.clip((y-.40)/.35,0,1)*.6,(.85,1.35,.75)); c=lay(c,np.clip(up,0,1)*.25,(1.3,1.25,1.1))
    elif n=='zahn': c=lay(c,0*x,(1,1,1))
    elif n=='zunge': c=lay(c,np.clip((.6-z_)/.5,0,1)*.6,(.6,.4,.6))
    return c
auge=lambda p:augen(p,E,ER,'#e8481e',(-.06,-.20,1),.26,'#fff08a',2.4)
OFFEN={'blatt','rachen','bluete','laub'}
STOFF=dict(blatt='haut',zwiebel='haut',rachen='haut',zunge='haut',zahn='horn',lid='haut',bluete='haut',bluete2='haut',laub='haut',dorn='horn',sporen='glut',ranke='haut',kleinrachen='haut',kleinzahn='horn',wurzel='holz')
DICHTE=dict(auge=1.6,rachen=.7)
wichtig=lambda p:(p[:,1]>1.95)&(p[:,1]<3.1)&(np.abs(p[:,0])<.60)&(p[:,2]>.45)
SCHATTEN=(.14,.10,.24)
