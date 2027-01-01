# Arachnex (Zwischenboss Clockwork): Uhrwerkspinne. Der Hinterleib ist eine aufziehbare Taschenuhr mit Plasmaherz hinter Glas, das Gesicht eine gesprungene Porzellanmaske mit einem Kamera-Auge, Beine aus Zeigern und Kolben
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a)
m=T('messing','#dca03c',.0115,11000,False,.24,1,src='#e0b060',tau=.02); st=T('stahl','#7f8aa6',.0110,8500,False,.30,1,src='#8a909c',tau=.02); d=T('eisen','#413f56',.0115,7000,False,.42,1,src='#5a5464',tau=.02); k=T('kupfer','#b5622f',.0130,4200,False,.32,1,src='#b0703a',tau=.02)
pl=T('plasma','#58ecff',.0095,2600,False,.12,0,1.0,src='#5af0ff'); ni=T('nieten','#f4c765',.0090,1800,False,.22,1,src='#e0b060')
# ---------- Rumpf: gestapelte Zahnräder ----------
st.add(ell((0,1.170,.020),(.560,.240,.580)),'body',0); m.add(zahnrad((0,1.150,0),(0,1,0),.760,.060,20,.13),'body',0); k.add(zyl((0,1.300,0),(0,1,0),.560,.440,.070,.03),'body',0); m.add(zahnrad((0,1.400,0),(0,1,0),.360,.036,12,.18,.10,4),'body',0); d.add(zyl((0,1.440,0),(0,1,0),.080,.050,.070),'body',0); d.add(ell((0,.980,0),(.440,.170,.460)),'body',0); pl.add(ell((0,.850,.02),(.190,.090,.190)),'body',0)
for i in range(10): a=i*pi/5; ni.add(ell((np.sin(a)*.500,1.345,np.cos(a)*.500),.030),'body',0)
# ---------- Maske mit Kamera-Auge ----------
HC=V(0,1.260,.720); pz=T('porzellan','#f2ece2',.0095,5200,False,.16,src='#14202a',tau=.03)
d.add(ell((0,1.250,.640),(.370,.340,.300)),'head',0); m.add(cap((0,1.220,.300),(0,1.240,.560),.170,.200),'head',.02)
def maske(p): q=(p-HC)/V(.450,.480,.360); w=p-HC; a=ln(q)-1; kinn=np.hypot(w[...,0]/(.450-.27*np.clip(-w[...,1]/.45,0,1)**1.3),w[...,1]/.50)-1; return smax(smax(np.abs(a*.38)-.024,kinn*.40,.02),.06-w[...,2],.01)
pz.add(custom(maske,tuple(HC+V(0,0,.1)),.62),'head',0)
EZ=V(.165,1.335,1.000); nE=nz(V(.34,.12,1)); pz.cut(ell(tuple(EZ),(.155,.155,.20)),.014).add(tube([(.030,1.440,1.070),(.160,1.530,1.060),(.330,1.545,.960)],[.022,.040,.016],9),'head',.02).add(tube([(-.030,1.430,1.070),(-.150,1.480,1.060),(-.330,1.560,.950)],[.022,.040,.016],9),'head',.02)
pz.cut(custom(lambda p:smax(ln((p-V(-.175,1.325,1.03))/V(.125,.070,.20))*.07-.07,(p-V(-.175,1.325,1.03))@nz(V(.42,1,0))-.022,.01),(-.175,1.325,1.03),.22),.012)
pz.add(tube([(0,1.330,1.070),(0,1.220,1.115),(0,1.170,1.125)],[.026,.036,.030],8),'head',.03).cut(tube([(-.150,1.085,1.000),(-.070,1.035,1.050),(.070,1.035,1.050),(.170,1.110,.990)],[.016,.024,.024,.014],12),.008)
for P_ in ([(-.06,1.70,.90),(-.10,1.60,1.00),(-.04,1.52,1.05),(-.11,1.43,1.05),(-.06,1.30,1.08)],[(-.10,1.60,1.00),(-.22,1.58,.98),(-.27,1.66,.90)],[(.17,1.10,1.00),(.24,1.02,.94),(.21,.96,.92)]): pz.groove(tube(P_,[.001]*len(P_),12),.040,.011)
pz.cut(ell((-.300,1.060,.930),(.085,.075,.16),rot(.2,.3,.6)),.010); m.add(zahnrad((-.255,1.075,.870),nz(V(-.5,-.1,.85)),.085,.016,9,.24,.022),'head',0) # Stück fehlt, Räderwerk sichtbar
# Kamera: Ringe, Irisblenden, Linse
m.add(zyl(tuple(EZ+nE*.02),nE,.165,.150,.060),'head',0).add(reif(tuple(EZ+nE*.085),nE,.138,.026),'head',.006); d.add(zyl(tuple(EZ+nE*.055),nE,.122,.118,.045),'head',0); pl.add(ell(tuple(EZ+nE*.075),(.082,.082,.055),np.stack([nz(np.cross(V(0,1,0),nE)),nz(np.cross(nE,np.cross(V(0,1,0),nE))),nE],1)),'head',0)
u1=nz(np.cross(V(0,1,0),nE)); u2=nz(np.cross(nE,u1))
for i in range(6): a=i*pi/3; o=u1*np.cos(a)+u2*np.sin(a); t_=u1*np.cos(a+1.9)+u2*np.sin(a+1.9); st.add(tube([tuple(EZ+nE*.108+o*.112),tuple(EZ+nE*.112+o*.085+t_*.045),tuple(EZ+nE*.108+o*.052+t_*.060)],[.040,.030,.006],6,(tuple(nE),.28)),'head',0)
for i in range(8): a=i*pi/4; ni.add(ell(tuple(EZ+nE*.100+(u1*np.cos(a)+u2*np.sin(a))*.150),.014),'head',0)
ro=T('linse','#ff3348',.0080,700,False,.08,0,1.0,src='#ff3a4a'); ro.add(ell((-.170,1.318,.955),(.075,.050,.060)),'head',0)
for x,y,zz,r in ((-.080,1.640,.930,.036),(.040,1.655,.945,.032),(.150,1.650,.915,.028)): ro.add(ell((x,y,zz),r),'head',0); m.add(reif((x,y,zz),nz(V(x,y,zz)-HC),r*1.05,.011),'head',0)
# Bohrer und Giftkolben
for sd in (1,-1):
    B0=V(sd*.245,.930,.920); m.add(ell(tuple(B0),(.095,.090,.095)),'head',0); d.add(tube([tuple(B0),tuple(B0+V(sd*.06,-.10,.13)),tuple(B0+V(0,-.20,.26))],[.058,.055,.046],8),'head',.01)
    o=nz(V(-sd*.20,-.60,.62)); q=B0+V(0,-.20,.26); 
    def bohr(p,q=q,o=o): w=p-q; y=w@o; r_=w-y[...,None]*o; v1=nz(np.cross(o,V(1,0,0))); v2=np.cross(o,v1); a=np.arctan2(r_@v2,r_@v1); R=.074*np.clip(1-y/.300,0,1)*(1+.24*np.cos(a+y*58)); return np.maximum((ln(r_)-R)*.6,-y-.01)
    st.add(custom(bohr,tuple(q+o*.15),.20),'head',0); m.add(reif(tuple(q),o,.062,.020),'head',0)
# ---------- Taschenuhr ----------
AC=V(0,1.540,-.820); UN=nz(V(0,.86,.38)); v1=V(1,0,0); v2=nz(np.cross(UN,v1)); uhr=lambda x,y,h=0:tuple(AC+v1*x+v2*y+UN*h); R3=np.stack([v1,v2,UN],1)
k.add(ell(tuple(AC-UN*.06),(.700,.700,.430),R3),'abd',0); m.add(custom(lambda p:(lambda q:(lambda l,h:smax(np.abs(l-.680)-.060,np.abs(h-.10)-.125,.03))(np.hypot(q[...,0],q[...,1]),q[...,2]))((p-AC)@R3),tuple(AC),.78),'abd',0)
for i in range(24): a=i*pi/12; m.add(cap(uhr(np.cos(a)*.735,np.sin(a)*.735,.02),uhr(np.cos(a)*.735,np.sin(a)*.735,.18),.026),'abd',.01)
k.cut(custom(lambda p:(lambda q:np.maximum(np.hypot(q[...,0],q[...,1])-.630,.10-q[...,2]))((p-AC)@R3),tuple(AC+UN*.2),.70),.01)
zi=T('zifferblatt','#1b2450',.0130,900,False,.30,src='#14202a'); zi.add(zyl(uhr(0,0,.110),UN,.635,.635,.018),'abd',0)
for i in range(12): a=i*pi/6; L=.085 if i%3==0 else .05; m.add(cap(uhr(np.sin(a)*(.585-L),np.cos(a)*(.585-L),.140),uhr(np.sin(a)*.575,np.cos(a)*.575,.140),.020 if i%3==0 else .013),'abd',0)
m.add(zahnrad(uhr(.235,.160,.150),UN,.185,.018,14,.16,.035,5),'abd',0).add(zahnrad(uhr(-.250,-.130,.155),UN,.165,.018,12,.18,.030,4),'abd',0); st.add(zahnrad(uhr(-.190,.235,.140),UN,.125,.016,10,.2,.025),'abd',0).add(zahnrad(uhr(.205,-.235,.150),UN,.135,.016,11,.2,.03),'abd',0)
pl.add(ell(uhr(0,0,.180),(.150,.150,.110),R3),'abd',0)
for i in range(5): a=i*1.257+.4; P_=[uhr(np.cos(a)*.12,np.sin(a)*.12,.19),uhr(np.cos(a+.16)*.27,np.sin(a+.16)*.27,.215),uhr(np.cos(a-.10)*.39,np.sin(a-.10)*.39,.19),uhr(np.cos(a+.06)*.53,np.sin(a+.06)*.53,.165)]; pl.add(tube(P_,[.030,.020,.016,.005],10),'abd',.01)
for a in (.3,1.35,2.4,3.45,4.5,5.55): d.add(tube([uhr(np.cos(a)*.640,np.sin(a)*.640,.20),uhr(np.cos(a)*.450,np.sin(a)*.450,.335),uhr(np.cos(a)*.18,np.sin(a)*.18,.405),uhr(0,0,.415)],[.034,.028,.026,.03],10),'abd',.006) # Käfig statt Glas
m.add(ell(uhr(0,0,.425),(.095,.095,.050),R3),'abd',0)
# Aufziehschlüssel
d.add(cap(uhr(0,0,.42),uhr(0,0,.70),.046),'abd',0); m.add(reif(uhr(0,0,.565),UN,.056,.020),'abd',0)
for sg in (1,-1): m.add(custom(lambda p,sg=sg:(lambda q:smax(np.abs(np.hypot((q[...,0]-sg*.200)/1.15,q[...,2]-.840)-.145)-.046,np.abs(q[...,1])-.036,.014))((p-AC)@R3),uhr(sg*.2,0,.84),.26),'abd',.02)
m.add(ell(uhr(0,0,.760),(.080,.045,.090),R3),'abd',.03)
# Bügelkrone hinten mit Stachel
B1=AC-v2*.0+V(0,-.16,-.70); m.add(zyl(tuple(AC+V(0,-.23,-.66)),nz(V(0,-.30,-1)),.120,.100,.070,.02),'abd',0); d.add(tube([tuple(AC+V(0,-.25,-.72)),tuple(AC+V(0,-.28,-.90)),tuple(AC+V(0,-.16,-1.04))],[.085,.060,.006],9),'abd',0)
# ---------- Beine ----------
KN=((1.240,1.900,1.370),(1.670,1.900,.520),(1.690,1.900,-.460),(1.280,1.900,-1.320)); FU=((1.580,-.020,1.840),(2.230,-.020,.720),(2.250,-.020,-.630),(1.640,-.020,-1.780)); HU=(.400,.140,-.120,-.380)
for i in range(4):
    for sd in (1,-1):
        b='l%d'%i+'LR'[sd<0]; f=lambda q:V(sd*q[0],q[1],q[2]); h_,kn,fu=f((.560,1.150,HU[i])),f(KN[i]),f(FU[i]); o=nz(kn-h_); sei=nz(np.cross(o,V(0,1,0))); auf=nz(np.cross(sei,o)); auf=auf if auf[1]>0 else -auf; L=ln(kn-h_)
        d.add(ell(tuple(h_),(.145,.140,.135)),b,0).add(tube([tuple(h_),tuple(h_+o*L*.5+auf*.05),tuple(kn)],[.075,.066,.070],9),b,.02)
        m.add(tube([tuple(h_+o*L*.14+auf*.075),tuple(h_+o*L*.45+auf*.165),tuple(h_+o*L*.78+auf*.145),tuple(h_+o*L*.95+auf*.120)],[.090,.130,.105,.040],11,(tuple(auf),.42)),b,0); ni.add(ell(tuple(h_+o*L*.30+auf*.172),.024),b,0).add(ell(tuple(h_+o*L*.66+auf*.205),.024),b,0)
        st.add(cap(tuple(h_+o*L*.15-auf*.12),tuple(h_+o*L*.60-auf*.11),.030),b,0); k.add(cap(tuple(h_+o*L*.55-auf*.11),tuple(kn-auf*.06),.046),b,0)
        m.add(zahnrad(tuple(kn),sei,.175,.050,11,.20),b,0); d.add(zyl(tuple(kn),sei,.085,.085,.090),b,0); ni.add(ell(tuple(kn+sei*.092),.040),b,0).add(ell(tuple(kn-sei*.092),.040),b,0)
        w=nz(fu-kn); aus=nz(np.cross(sei,w)); aus=aus if aus@f((1,0,.3*np.sign(HU[i])))>0 else -aus; L2=ln(fu-kn)
        st.add(tube([tuple(kn),tuple(kn+w*L2*.22+aus*.100),tuple(kn+w*L2*.50+aus*.085),tuple(kn+w*L2*.82+aus*.030)],[.085,.125,.095,.050],13,(tuple(sei),.50)),b,.0).cut(ell(tuple(kn+w*L2*.36+aus*.100),.052),.01)
        m.add(reif(tuple(kn+w*L2*.66+aus*.060),w,.078,.024),b,0); d.add(tube([tuple(kn+w*L2*.10-aus*.06),tuple(kn+w*L2*.40-aus*.035),tuple(kn+w*L2*.64+aus*.01)],[.030,.030,.026],8),b,0)
        pl.add(tube([tuple(kn+w*L2*.76+aus*.036),tuple(kn+w*L2*.88+aus*.018),tuple(fu)],[.050,.042,.005],8,(tuple(sei),.55)),b,0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=p[:,:1]; z_=p[:,2:3]
    if n=='porzellan':
        c=lay(c,(1-q)*.25,(.80,.80,.95)); c=lay(c,blob(p,(.24,1.17,1.0),(.10,.085,.2))*.75,(1.,.48,.55)); c=lay(c,np.clip(blob(p,(0,1.05,1.06),(.13,.045,.12),0)*1.6,0,1),(.78,.10,.20)); c=lay(c,np.clip((.99-z_)/.10,0,1)*.4,(.60,.58,.75))
        t_=(np.abs(p[:,0]+.175+.02*np.sin(p[:,1]*40))<.020)&(p[:,1]<1.27)&(p[:,1]>1.09); c=lay(c,t_[:,None]*.85,(.15,.12,.22)) # Öltränen
    elif n=='stahl': c=lay(c,(1-q)*.3,(.68,.68,.86)); c=lay(c,np.clip((.8-y)/.6,0,1)*.45,(.72,.95,1.25))
    elif n in('messing','kupfer'): c=lay(c,(1-q)*.3,(.72,.56,.56)); g_=np.clip(np.sin(x*10+y*6)*np.sin(y*12-z_*7)*np.sin(z_*9+x*4)*3-1.5,0,1); c=c*(1-g_*.55)+np.array([.20,.52,.47])*g_*.55
    return c
OFFEN={'messing','stahl','kupfer','porzellan','eisen'}
STOFF=dict(messing='gold',stahl='eisen',eisen='eisen',kupfer='gold',plasma='glut',nieten='gold',porzellan='glatt',linse='glut',zifferblatt='glatt')
DICHTE=dict(linse=.8)
wichtig=lambda p:(p[:,1]>.90)&(p[:,1]<1.72)&(np.abs(p[:,0])<.44)&(p[:,2]>.84)
SCHATTEN=(.14,.10,.26)
