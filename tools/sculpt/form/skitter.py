# Skitter, die Spinnendiebin: Kapuze, Springspinnenaugen, Giftzähne, gegliederte Beine, vorn zwei Klingen
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); nz=lambda a:a/ln(a)
HC=V(0,1.362,.035); E=V(.096,1.352,.192); ER=.084
# ---------- Fell ----------
s=T('fell','#6a34a4',.0058,8200,True,.58,src='#5a2a7a',tau=.024)
s.add(ell((0,.850,0),(.168,.225,.140)),'body').add(ell((0,.535,-.01),(.172,.140,.170)),'hip',.08).add(cap((0,.98,0),(.17,.965,0),.088,.078),'body',.06).add(cap((0,1.02,.01),(0,1.18,.03),.092,.088),'body',.06)
s.add(cap((0,.560,-.10),(0,.600,-.27),.088,.080),'hip',.05)
s.add(ell((.245,.950,0),(.092,.084,.088),rot(0,0,-.6)),'arm*',.04).add(cap((.245,.950,0),(.465,.797,0),.066,.052),'arm*',.04).add(cap((.465,.797,0),(.650,.664,0),.056,.046),'fore*',.03)
s.add(ell(tuple(HC),(.222,.196,.206)),'head',.05).add(ell((.105,1.275,.120),(.096,.075,.096)),'head',.045)
s.add(ell((.058,1.218,.208),(.056,.082,.062),rot(.15,0,.08)),'head',.016) # Kieferklauen
s.add(tube([(.125,1.215,.170),(.172,1.160,.235),(.160,1.095,.285),(.122,1.065,.300)],[.032,.036,.033,.022],11),'head',.012) # Taster
s.cut(ell(tuple(E+V(.004,0,.056)),(.094,.084,.066)),.018).add(lid(E,ER,1,.016,(-.34,1,-.03)),'head',.009).add(lid(E,ER,0,.050),'head',.010)
def bein(i): a=.95-i*.62; d=V(np.cos(a),0,np.sin(a)); b=V(.16,.54,.12-i*.1); return lambda l,y,q=0: tuple(b+d*l+V(0,y,0)+V(-d[2],0,d[0])*q)
b=T('bein','#4a2380',.0056,6200,True,.50,src='#34184e',tau=.018)
for i in range(4): # Hüfte, Schenkel, Knie, Schiene, Fuß
    w=bein(i); n='sp%d*'%i; s.add(tube([w(-.01,-.02),w(.13,.09),w(.28,.25),w(.405,.345)],[.052,.066,.070,.050],12),n,.03)
    b.add(ell(w(.425,.352),(.056,.056,.056)),n).add(tube([w(.425,.350),w(.500,.220),w(.555,.060),w(.590,-.110)],[.050,.058,.048,.036],13),n,.020)
    if i: b.add(tube([w(.588,-.10),w(.625,-.28),w(.672,-.43),w(.725,-.535)],[.036,.040,.028,.005],12),n,.012)
    for l,y,L in ((.455,.285,.070),(.515,.165,.062),(.560,.030,.052)): b.add(tube([w(l+.030,y),w(l+.030+L*.6,y+L*.45),w(l+.030+L,y+L*1.1)],[.024,.016,.002],7),n,.012) # Dornen
    for l,y in ((.150,.170),(.255,.290)): s.add(tube([w(l,y-.02),w(l-.02,y+.045),w(l-.005,y+.085)],[.028,.020,.002],7),n,.014)
# ---------- Hinterleib ----------
LC=V(0,.735,-.580); LR=V(.295,.262,.365); Lr=rot(.28); surf=lambda u,v,k=1.: tuple(LC+Lr@(nz(V(np.sin(u),np.cos(u)*np.cos(v),-np.cos(u)*np.sin(v)))*LR*k))
l=T('leib','#3c1c6c',.0062,3200,True,.50,src='#34184e',tau=.03); l.add(ell(tuple(LC),tuple(LR),Lr),'tl').add(ell((0,.615,-.930),(.060,.050,.070),rot(.7)),'tl',.05)
for v in (-.45,.05,.50,.92): l.add(tube([surf(0,v,.96),surf(0,v+.06,1.13),surf(0,v+.20,1.25)],[.046,.032,.002],8),'tl',.022)
for v in (-.15,.35,.85): l.add(tube([surf(.52,v,.97),surf(.58,v+.06,1.09),surf(.60,v+.18,1.17)],[.036,.024,.002],8),'tl',.018)
gz=T('zeichen','#ff3fa4',.0050,1900,True,.3,0,1,src='#ff2f9a')
for v,u,r in ((-.10,.34,.022),(.28,.40,.026),(.66,.34,.022)): gz.add(tube([surf(.05,v+.22,.998),surf(u*.55,v+.06,.998),surf(u,v-.10,.998)],[r*.9,r,.004],10),'tl',0) # Winkel auf dem Rücken
for v in (.15,.62): gz.add(ell(surf(1.02,v,.985),(.030,.040,.048)),'tl',0)
# ---------- Klingen, Krallen, Zähne ----------
kl=T('klinge','#ffe4f4',.0050,1500,True,.14,.5,.25,src='#fff0fa'); w=bein(0)
kl.add(tube([w(.585,-.085),w(.650,-.245),w(.690,-.420),w(.655,-.600)],[.040,.060,.044,.003],15,((-np.sin(.95),0,np.cos(.95)),.38)),'sp0*',0)
kr=T('kralle','#ff6ab8',.0042,1200,True,.24,src='#ff8ac8'); klaue(s,kr,(.681,.642,0),U,N,.56)
z=T('zahn','#ff4fae',.0038,700,True,.18,0,.5,src='#ff2f9a'); z.add(tube([(.064,1.172,.244),(.068,1.110,.272),(.052,1.055,.268),(.030,1.022,.240)],[.027,.024,.015,.002],11),'head',0)
# ---------- Kapuze, Kragen, Tuch ----------
ka=T('kapuze','#2a1650',.0060,4600,True,.70,src='#34184e',tau=.03); AX=nz(V(0,.50,-.90)); KH=HC+V(0,.018,-.012)
ka.add(schale(tuple(KH),(.262,.240,.252),.017,AX,-.030),'head',0).add(tube([(0,1.560,-.120),(0,1.600,-.235),(0,1.560,-.345),(0,1.470,-.400)],[.125,.085,.048,.005],13),'head',.07)
ka.add(tube([(0,1.632,.130),(0,1.640,.185),(0,1.612,.235)],[.046,.036,.005],8,((0,1,.3),.55)),'head',.035) # Spitze über der Stirn
ka.add(reif((0,1.090,.005),nz(V(0,1,.16)),.150,.052,.8),'body',.010)
for i in range(6): a=(i+.5)*np.pi/6; o=V(np.sin(a),0,np.cos(a)); ka.add(tube([tuple(V(o[0]*.155,1.085,o[2]*.145)),tuple(V(o[0]*.215,1.005,o[2]*.200)),tuple(V(o[0]*.235,.930-.02*(i%2),o[2]*.215)),tuple(V(o[0]*.225,.850-.03*(i%2),o[2]*.200))],[.055,.066,.046,.003],11,(tuple(o),.24)),'body',.010)
ka.groove(reif((0,1.100,.005),nz(V(.10,1,.10)),.202,.001),.010,.014)
sm=T('saum','#ff3fa4',.0048,1500,True,.45,0,.35,src='#ff2f9a'); ek=np.sqrt(1-(.030/.25)**2); sb=V(1,0,0); sc=np.cross(AX,sb) # leuchtende Kante der Kapuze
sm.add(tube([tuple(KH-AX*.030+(sb*np.cos(t)*.262+sc*np.sin(t)*.243)*ek) for t in np.linspace(-np.pi/2,np.pi/2,11)],[.0165]*11,34),'head',0)
tu=T('tuch','#2a1650',.0058,800,True,.7,src='#34184e'); tu.add(bahn(0,.095,.640,.215,.035,.050,.165,.160,-.005,.012),'hip',0)
# ---------- Leder, Gold, Wurfmesser ----------
le=T('leder','#1f1030',.0054,2600,True,.5,src='#1a0c24'); le.add(ring(.655,.152,.134,.044,.020,-.002),'body',0).add(mansch((.572,.719,0),U,N,.064,.056,.058,.011,10),'fore*',0).add(box((.130,.625,.085),(.040,.044,.028),.012,rot(0,.95),.014),'body',.004)
gu=T('gurt','#1f1030',.0052,1100,False,.5,src='#1a0c24'); gu.add(reif((0,.800,.004),nz(V(.66,.75,0)),.178,.018,.45),'body',0)
g=T('gold','#ffc83e',.0046,2000,True,.24,1,src='#ffd24a')
for q,r in ((-.050,.066),(.050,.058)): g.add(reif(tuple(V(.572,.719,0)+U*q),U,r,.012),'fore*',0)
g.add(ell((0,.655,.136),(.050,.044,.022)),'body',0).cut(ell((0,.655,.158),(.030,.026,.018)),.006).add(reif((.0,1.058,.168),V(0,.1,1),.030,.011),'body',0)
gs=T('stein','#ff3fa4',.0042,600,True,.15,0,1,src='#ff2f9a'); gs.add(ell((0,.655,.149),(.028,.024,.014)),'body',0).add(ell((0,1.058,.168),(.026,.026,.016)),'body',0)
me=T('messer','#dfe8f6',.0042,1500,False,.20,1,src='#e8f4ff'); mg=T('messergriff','#ff3fa4',.0042,700,False,.4,src='#ff2f9a')
GA=nz(V(.75,-.66,0)); 
for t in (-.085,0,.085): q=V(0,.800,.188-abs(t)*.25)+GA*t; d=nz(V(.45,-.9,.06)); me.add(tube([tuple(q+d*.005),tuple(q+d*.055),tuple(q+d*.120)],[.018,.022,.002],9,((0,0,1),.32)),'body',0); mg.add(cap(tuple(q-d*.045),tuple(q-d*.004),.011,.012),'body',0).add(reif(tuple(q-d*.058),V(0,0,1),.013,.006),'body',.003)
# ---------- Augen ----------
T('auge','#ffffff',.0026,800,True,.05).add(ell(tuple(E),ER),'head')
NE=((.196,1.392,.140,.038),(.066,1.474,.186,.033),(.142,1.468,.158,.026))
ne=T('nebenauge','#12061c',.0040,1100,True,.06,src='#14081c'); ni=T('nebeniris','#ff3fa4',.0038,800,True,.2,0,1,src='#ff2f9a')
for x,y,zz,r in NE: q=V(x,y,zz); o=nz(q-HC+V(0,0,.12)); ne.add(ell(tuple(q),r),'head',0); ni.add(ell(tuple(q+o*r*.62),r*.56),'head',0)
for x,y,zz,r in NE: s.add(reif((x,y,zz-.004),nz(V(x,y,zz)-HC),r*.96,.010),'head',.014)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; k=np.clip(up*.5+.5,0,1)
    if n=='fell': c=lay(c,k*.45,(1.30,1.45,1.18)); c=lay(c,(1-k)*.45,(.58,.45,.80)); c=lay(c,blob(p,(.085,1.33,.225),(.15,.12,.09))*.55,(1.40,1.75,1.25)); c=lay(c,blob(p,(.06,1.18,.24),(.07,.05,.06))*.5,(1.5,1.1,1.2))
    elif n in('bein','leib'): c=lay(c,k*.45,(1.45,1.55,1.30)); c=lay(c,(1-k)*.40,(.58,.48,.78)); c=lay(c,np.clip((.12-y)/.12,0,1)*.5,(.45,.40,.60)) if n=='bein' else c
    elif n in('kapuze','tuch'): c=lay(c,k*.45,(1.5,1.6,1.45)); c=lay(c,(1-k)*.35,(.60,.50,.80))
    elif n=='klinge': c=lay(c,np.clip((.22-y)/.25,0,1)*.6,(1.,.52,.80))
    elif n=='gold': c=lay(c,np.clip(up,0,1)*.4,(1.05,1.18,1.6)); c=lay(c,np.clip(-up,0,1)*.5,(.80,.50,.45))
    elif n=='leder': c=lay(c,np.clip(up,0,1)*.4,(1.7,1.6,1.5))
    return c
auge=lambda p:augen(p,E,ER,'#ff2f9a',(-.05,-.02,1),.40,'#ffe6f6')
OFFEN={'kapuze','leder','gurt','tuch'}
STOFF=dict(fell='haar',bein='haar',leib='haar',klinge='glatt',kralle='horn',zahn='glatt',kapuze='stoff',tuch='stoff',saum='stoff',leder='leder',gurt='leder',gold='gold',messer='eisen',messergriff='stoff')
DICHTE=dict(auge=1.7,nebenauge=.8,nebeniris=.6,stein=.6,bein=.75,leib=.75)
wichtig=lambda p:(p[:,1]>1.13)&(np.abs(p[:,0])<.24)&(p[:,2]>.05)&(p[:,2]<1)
SCHATTEN=(.26,.08,.36)
