# Crab (Gegner): Schatzkrabbe. Trägt eine morsche Piratentruhe als Panzer, eine Riesenschere, zornige Stielaugen, Seepocken
from mob import *
S,T=neu(); E=V(.135,.770,.270); ER=.072
s=T('panzer','#f2552e',.0078,6800,True,.34,src='#ff6a4a',tau=.022)
s.add(ell((0,.395,.010),(.400,.170,.315)),'abd').add(ell((.330,.400,.120),(.090,.070,.110)),'abd',.05)
for a in (-.9,-.3,.3,.9): s.add(ell((np.sin(a)*.350,.465,.020+np.cos(a)*.270),(.040,.030,.034)),'abd',.02)
s.add(tube([(.095,.460,.240),(.120,.600,.255),(.135,.720,.262)],[.048,.036,.046],7),'head',.02)
s.add(tube([(.058,.862,.318),(.140,.858,.332),(.215,.815,.300)],[.016,.027,.013],7),'head',0); auge(s,T,E,ER,.016,(-.50,1,0),.050,'#fff4d0',.014)
ba=T('bauch','#ffd9a0',.0082,1700,True,.45,src='#ffd8a8'); ba.add(ell((0,.300,.020),(.345,.145,.265)),'body')
s.cut(tube([(0,.330,.335),(.080,.325,.325),(.150,.350,.290)],[.020,.022,.008],8),.01); mu=T('mund','#5a1420',.0075,300,True,.5,src='#5a1a1a'); mu.add(ell((0,.325,.255),(.130,.045,.060)),'head')
z=T('zahn','#fff4d4',.0055,300,True,.3,src='#ffffff'); z.add(box((.030,.345,.318),(.022,.020,.011),.007),'head',0).add(box((.078,.342,.310),(.018,.017,.011),.007,rot(0,.3,0)),'head',0)
# ---------- Beine und Scheren ----------
dk=T('gelenk','#c2322e',.0068,5200,False,.38,src='#c83a34',tau=.02)
for i,(z0,z1,z2) in enumerate(((.040,.050,.070),(-.080,-.110,-.160),(-.200,-.280,-.370))):
    for sd in (-1,1):
        b=f'l{i+1}'+('L' if sd>0 else 'R'); dk.add(tube([(sd*.335,.350,z0),(sd*.470,.500,(z0+z1)/2),(sd*.600,.480,z1)],[.050,.056,.040],9),b,.01).add(tube([(sd*.600,.480,z1),(sd*.700,.270,(z1+z2)/2),(sd*.745,.015,z2)],[.044,.036,.005],9),b,.008).add(tube([(sd*.52,.535,(z0+z1)/2+.01),(sd*.55,.590,(z0+z1)/2+.01)],[.018,.003],4),b,.01)
def schere(sd,g,Q,b):
    Q=V(*Q); m=lambda x,y,zz:tuple(Q+V(sd*x,y,zz)*g)
    dk.add(tube([(sd*.340,.345,.160),(sd*.520,.400,.250),tuple(Q+V(sd*.02,-.02,-.10)*g)],[.056,.060,.052],9),b,.01)
    k_=T('schere','#ff6236',.0078,4200,False,.32,src='#ff6a4a',tau=.02) if 'schere' not in S else S['schere']
    k_.add(ell(m(0,0,.060),(.118*g,.140*g,.165*g),rot(0,sd*-.2,0)),b,.0).add(tube([m(.015,.060,.120),m(.040,.125,.280),m(-.010,.105,.420),m(-.065,.045,.470)],[.088*g,.080*g,.056*g,.006],11),b,.03).add(tube([m(-.030,-.060,.120),m(-.045,-.110,.260),m(-.045,-.070,.400),m(-.060,-.010,.450)],[.070*g,.058*g,.040*g,.006],10),b,.02)
    for zz,y,dy in ((.225,.055,-1),(.300,.055,-1),(.370,.050,-1)): z2.add(ell(m(-.005-.03*(zz>.3),y,zz),(.024*g,.030*g,.022*g)),b,0)
    for zz in (.235,.315): z2.add(ell(m(-.048,-.048,zz),(.020*g,.026*g,.020*g)),b,0)
    for a,zz in ((.5,.02),(.9,.12),(.2,.10)): sp.add(ell(m(.06*np.cos(a),.130*np.sin(a+.7),zz),(.022*g,.016*g,.022*g)),b,0)
z2=T('zacke','#ffe6b8',.0070,1000,False,.35,src='#ffffff'); sp=T('fleck','#ffb45a',.0062,900,False,.4,src='#ffb08a')
schere(-1,1.28,(-.560,.440,.420),'l0R'); schere(1,.86,(.560,.420,.440),'l0L')
# ---------- Truhe auf dem Rücken ----------
ho=T('holz','#8a5430',.0085,3200,False,.68,src='#ff6a4a'); ei=T('beschlag','#d89a34',.0075,3400,False,.34,1,src='#ffb08a'); R_=rot(-.18,0,.10); C=V(-.010,.660,-.085)
loc=lambda p:(p-C)@R_
def kiste(p): q=loc(p); return smax(np.maximum(np.abs(q[...,0])-.225,np.maximum(np.abs(q[...,2])-.155,np.abs(q[...,1])-.110)),-np.maximum(np.maximum(np.abs(q[...,0])-.195,np.abs(q[...,2])-.125),-q[...,1]-.0),.008)
ho.add(custom(kiste,tuple(C),.31),'abd',0); q_=lambda x,y,zz:tuple(C+R_@V(x,y,zz))
for yy in (-.040,.035): ho.groove(custom(lambda p,yy=yy:np.hypot(loc(p)[...,1]-yy,np.minimum(.155-np.abs(loc(p)[...,2]),.225-np.abs(loc(p)[...,0]))),tuple(C),.31),.008,.007)
D=V(0,.150,-.150); RL=rot(-.95,0,0) # Deckel aufgeklappt
def deckel(p): q=(loc(p)-D)@RL; l=np.hypot(q[...,1],q[...,2]-.155); return smax(smax(np.abs(l-.155)-.016,-q[...,1],.006),np.abs(q[...,0])-.225,.006)
ho.add(custom(deckel,q_(0,.28,-.14),.33),'abd',0)
for x in (-.150,.150):
    ei.add(custom(lambda p,x=x:(lambda q:smax(np.minimum(np.abs(np.maximum(np.abs(q[...,2])-.155,np.abs(q[...,1])-.110))-.013,9),np.abs(q[...,0]-x)-.026,.006))(loc(p)),tuple(C),.31),'abd',0)
    ei.add(custom(lambda p,x=x:(lambda q:smax(smax(np.abs(np.hypot(q[...,1],q[...,2]-.155)-.158)-.022,-q[...,1],.006),np.abs(q[...,0]-x)-.026,.006))((loc(p)-D)@RL),q_(0,.28,-.14),.33),'abd',0)
ei.add(box(q_(0,.055,.162),(.046,.052,.018),.010,R_),'abd',0)
go=T('gold','#ffc02e',.0062,3600,False,.22,1,src='#ffd84a'); rn=np.random.default_rng(6)
go.add(custom(lambda p:(lambda q:smax(q[...,1]-.095-.05*np.cos(q[...,0]*7)*np.cos(q[...,2]*9),np.maximum(np.maximum(np.abs(q[...,0])-.19,np.abs(q[...,2])-.12),-q[...,1]),.01)*.8)(loc(p)),tuple(C),.26),'abd',0)
for i in range(15): x,zz=rn.uniform(-.17,.17),rn.uniform(-.10,.11); go.add(zyl(q_(x,.128+.025*rn.random(),zz),tuple(R_@nz((rn.normal(0,.6),1,rn.normal(0,.6)))),.034,.034,.008,.004),'abd',.0)
go.add(zyl(q_(.100,.190,.02),tuple(R_@nz((.2,1,.1))),.030,.046,.030,.006),'abd',0)
ge=T('edelstein','#3affc8',.0060,500,False,.08,0,.55,src='#ff4a6a'); ge.add(custom(lambda p:(lambda q:(np.abs(q[...,0])*.72+np.abs(q[...,1])*.60+np.abs(q[...,2])*.72-.048)*.85)(loc(p)-V(-.090,.180,.040)),q_(-.09,.18,.04),.09),'abd',0)
al=T('alge','#3fae5a',.0070,900,False,.5,src='#3a8a4a')
for x,zz,L in ((.215,.10,.24),(.232,-.02,.18),(-.205,.155,.16)): al.add(tube([q_(x,.125,zz),q_(x*1.10,.05,zz*1.06+.01),q_(x*1.06,.125-L,zz*1.08+.012)],[.016,.030,.005],8,((.4,0,1),.45)),'abd',0)
po=T('pocke','#efe2d0',.0065,900,False,.6,src='#ffd8a8')
for a,r_ in ((.9,.042),(1.25,.030),(-1.15,.038),(2.3,.036)): q,g=s.auf((np.sin(a)*.38,.47,.01+np.cos(a)*.30)); po.add(zyl(tuple(q+g*.012),tuple(g),r_,r_*.55,.024,.006),'abd',0).cut(ell(tuple(q+g*.040),(r_*.42,)*3),.005)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('panzer','schere','gelenk'): c=lay(c,(1-q)*.45,(.78,.52,.58)); c=lay(c,q*.25,(1.08,1.28,1.1)); g=np.clip(np.sin(p[:,:1]*47)*np.sin(z_*43+1)*np.sin(y*39)-.45,0,1)*2; c=lay(c,np.clip(g,0,1)*.45,(1.05,1.55,1.5))
    elif n=='holz': c=lay(c,np.clip(np.sin(p[:,:1]*70+y*13)*.5+.1,0,1)*.3,(.62,.55,.5)); c=lay(c,(1-q)*.25,(.6,.55,.6))
    elif n=='zacke': c=lay(c,(1-q)*.3,(.9,.7,.6))
    elif n=='alge': c=lay(c,(1-q)*.3,(.6,.75,.8))
    return c
auge=lambda p:augen(p,E,ER,'#2a8ad8',(-.10,-.10,1),.24,'#fff4d0')
OFFEN={'holz'}
STOFF=dict(panzer='horn',bauch='horn',mund='haut',zahn='horn',gelenk='horn',schere='horn',zacke='horn',fleck='horn',holz='holz',beschlag='gold',gold='gold',edelstein='glut',alge='haut',pocke='horn')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,2]>.18)&(p[:,1]>.28)&(np.abs(p[:,0])<.22)
SCHATTEN=(.18,.12,.24)
