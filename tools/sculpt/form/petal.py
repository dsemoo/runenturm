# Petal, die Falterhüterin: gewölbte Schwalbenschwanzflügel, gefiederte Fühler, Pelzkragen, Blattkleid, Blüten in den Händen (4 m davor)
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); nz=lambda a:a/ln(a)
HC=V(0,1.372,.0); E=V(.118,1.392,.138); ER=.104
def blatt(q,o,b,L,w,d=.28,sp=.72,bie=.06): # Ansatz, Richtung, Flachseite: breit in der Mitte, spitz
    q=V(*q); o=nz(V(*o)); b=nz(V(*b)); return tube([tuple(q-o*L*.05),tuple(q+o*L*.34+b*L*.04),tuple(q+o*L*.70+b*L*.02),tuple(q+o*L-b*L*bie)],[w*.55,w,w*sp,.003],10,(tuple(b),d))
# ---------- Haut und Kopf ----------
s=T('haut','#8a4e2c',.0054,5400,True,.52,src='#7a4a2a',tau=.024)
s.add(ell((0,.800,0),(.138,.215,.118)),'body').add(ell((0,.585,0),(.142,.110,.128)),'hip',.06).add(cap((0,.94,0),(.14,.925,0),.072,.062),'body',.05).add(cap((0,.98,0),(0,1.18,.0),.068,.070),'body',.05)
s.add(ell((.200,.928,0),(.074,.070,.070)),'arm*',.035).add(cap((.20,.93,0),(.400,.787,0),.056,.044),'arm*',.035).add(cap((.40,.787,0),(.560,.672,0),.046,.040),'fore*',.03)
s.add(cap((.100,.560,0),(.145,.300,0),.084,.056),'leg*',.05).add(cap((.145,.300,0),(.182,.110,0),.056,.046),'shin*',.03)
s.add(ell(tuple(HC),(.212,.198,.198)),'head',.04).add(ell((.095,1.290,.095),(.092,.076,.088)),'head',.045)
s.cut(ell(tuple(E+V(.010,0,.060)),(.110,.116,.082)),.018).add(lid(E,ER,1,.095,(.05,1,-.06)),'head',.010)
g=T('gesicht','#ffe2ae',.0050,1300,True,.55,src='#ffe6b0'); g.add(ell((0,1.268,.158),(.092,.062,.072)),'head').add(ell((.045,1.262,.190),(.046,.040,.042)),'head',.020).add(ell((0,1.246,.180),(.050,.032,.045)),'head',.02)
na=T('nase','#7a2f3a',.0040,300,True,.25,src='#8a3a2a'); na.add(ell((0,1.302,.226),(.021,.014,.014)),'head').add(tube([(0,1.230,.225),(.034,1.237,.227),(.062,1.262,.219),(.082,1.296,.196)],[.0075,.0075,.0065,.004],12),'head')
T('auge','#ffffff',.0030,900,True,.05).add(ell(tuple(E),ER),'head')
# ---------- Pelz ----------
f=T('pelz','#ffe2ae',.0056,6400,True,.62,src='#ffe6b0'); f2=T('pelz2','#f5b96a',.0056,3200,True,.62,src='#ffd58a')
for j,(y,rx,rz,n,L,w,t) in enumerate(((1.010,.135,.125,7,.215,.056,f2),(1.060,.125,.115,7,.200,.056,f),(1.105,.100,.092,6,.165,.050,f))):
    for i in range(n): a=(i+.5*(j%2))*np.pi/(n-1+(j%2)); o=V(np.sin(a),0,np.cos(a)); t.add(blatt((o[0]*rx,y,o[2]*rz),(o[0]*(.95+.15*j),-.85+.10*j,o[2]*(.95+.15*j)),(o[0]*.5,1,o[2]*.5),L*(1+.08*(i%2)),w,.50),'body',.006)
for x,y,z,o,L in ((0,1.535,.110,(0,1,.25),.120),(.045,1.545,.080,(.30,1,.05),.150),(.085,1.535,.040,(.55,1,-.10),.135),(0,1.560,.030,(0,1,-.15),.185),(.045,1.550,-.020,(.30,1,-.45),.170),(0,1.535,-.070,(0,1,-.85),.170),(.090,1.505,-.060,(.65,.8,-.70),.140)): f.add(blatt((x,y-.03,z),o,(.2,.1,1) if z>.05 else (1,0,.2),L,.044,.60),'head',.010)
for i in range(7): a=i*2*np.pi/7; o=N*np.cos(a)+V(0,0,np.sin(a)); f.add(blatt(tuple(V(.530,.694,0)+o*.028),tuple(-U*.55+o),tuple(U),.078,.030,.60),'fore*',.008) # Stulpen
# ---------- Fühler ----------
d=T('dunkel','#3a2034',.0044,3000,True,.5,src='#2a1a24',tau=.018)
FP=[(.070,1.535,.085),(.120,1.670,.110),(.215,1.790,.105),(.330,1.850,.060),(.420,1.825,.020)]; FC=curve(FP,31); d.add(tube(FP,[.017,.015,.013,.010,.006],17),'head',.01)
for i in range(7,29,2): t=nz(FC[i+1]-FC[i-1]); q=nz(np.cross(t,V(0,.1,1))); L=.075*np.sin(np.pi*min(1,(i-3)/28))+.018; [d.add(tube([tuple(FC[i]),tuple(FC[i]+(q*k+t*.55)*L*.6),tuple(FC[i]+(q*k*.85+t*1.0)*L)],[.0085,.0095,.003],6),'head',.003) for k in (1,-1)]
gk=T('glut','#ff6aa8',.0044,700,True,.2,0,1,src='#ff5a9a'); gk.add(ell((.432,1.818,.016),(.030,.030,.030)),'head',0)
# ---------- Flügel ----------
WB=V(.06,.91)
def qo(a,u): return .80+.40*np.exp(-((a-.82)/.42)**2)+.020*np.cos(u*40)*np.clip(6*u*(1-u),0,1)
def qu(a,u): return .50+.17*np.sin(np.clip(u,0,1)*3.1)+.34*np.exp(-((a+1.06)/.115)**2)+.014*np.cos(u*32)*np.clip(6*u*(1-u),0,1)
def rand(fn,a0,a1,n): return [(float(WB[0]-.03),float(WB[1]))]+[(float(WB[0]+np.cos(a0+(a1-a0)*u)*fn(a0+(a1-a0)*u,u)),float(WB[1]+np.sin(a0+(a1-a0)*u)*fn(a0+(a1-a0)*u,u))) for u in np.linspace(0,1,n)]
PO=rand(qo,-.10,1.38,44); PU=rand(qu,-1.38,-.16,40); ZO=lambda x,y:-.150-.16*np.hypot(x-.06,y-.91)**1.3+.030*np.cos(np.arctan2(y-.91,x-.06)*7); ZU=lambda x,y:-.185-.12*np.hypot(x-.06,y-.91)+.018*np.cos(np.arctan2(y-.91,x-.06)*8)
def haut_(P,Z,t): return lambda p: smax(poly2(p[...,0],p[...,1],P)-.004,np.abs(p[...,2]-Z(p[...,0],p[...,1]))-t,.010)*.85
w1=T('fluegel','#ff8f1f',.0066,2900,True,.66,src='#ff9a2a'); w1.add(custom(haut_(PO,ZO,.0115),(.50,1.33,-.25),.82),'wing*',0)
w2=T('fluegel2','#ff4f94',.0066,2200,True,.66,src='#ff5a9a'); w2.add(custom(haut_(PU,ZU,.0110),(.38,.52,-.26),.62),'wing*',0)
ad=T('ader','#3a2034',.0054,2600,True,.45,src='#2a1a24',tau=.02)
def strahl(a,r0,r1,Z,r,kr=.10): P=[(.06+np.cos(a+kr*(t-.5))*(r0+(r1-r0)*t),.91+np.sin(a+kr*(t-.5))*(r0+(r1-r0)*t)) for t in np.linspace(0,1,7)]; return tube([(x,y,float(Z(x,y))) for x,y in P],[r*1.25,r*1.2,r*1.1,r,r*.9,r*.7,r*.4],13)
for a,r1 in ((-.02,.72),(.28,.84),(.55,1.00),(.82,1.12),(1.08,.98),(1.30,.78)): ad.add(strahl(a,.02,r1,ZO,.0185),'wing*',.010)
for a,r1 in ((-.32,.52),(-.60,.60),(-.84,.62),(-1.06,.90),(-1.28,.55)): ad.add(strahl(a,.02,r1,ZU,.0165),'wing*',.010)
ad.add(tube([(x,y,float(ZO(x,y))) for x,y in PO[24:]+[(float(.06),.91)]][::1][:21],[.016]*21,40),'wing*',.01)
pu=T('punkte','#fff2c4',.0050,1900,True,.35,0,.35,src='#fff6d8')
for i in range(8): u=.07+i*.123; a=-.10+1.48*u; r=qo(a,u)*.925; x,y=.06+np.cos(a)*r,.91+np.sin(a)*r; pu.add(ell((x,y,float(ZO(x,y))),(.026,.026,.0185)),'wing*',0)
for i in range(6): u=.10+i*.155; a=-1.38+1.22*u; r=(.50+.17*np.sin(u*3.1))*.90; x,y=.06+np.cos(a)*r,.91+np.sin(a)*r; pu.add(ell((x,y,float(ZU(x,y))),(.022,.022,.018)),'wing*',0)
x,y=.06+np.cos(-1.06)*.86,.91+np.sin(-1.06)*.86; pu.add(ell((x,y,float(ZU(x,y))),(.026,.034,.019)),'wing*',0)
# ---------- Blattkleid, Stiefel, Hinterleib ----------
b1=T('blatt','#4cc437',.0056,5200,True,.46,src='#58d03a'); b2=T('blatt2','#23893a',.0056,3000,True,.50,src='#2f9a3a')
for t,y,r,n,L,w,h in ((b2,.610,.125,6,.330,.066,0),(b1,.640,.130,6,.260,.066,.5)):
    for i in range(n): a=(i+h)*np.pi/(n-1+2*h); o=V(np.sin(a),0,np.cos(a)); t.add(blatt((o[0]*r,y,o[2]*r*.95),(o[0]*.62,-1,o[2]*.62),tuple(o),L*(1-.10*(i%2)),w,.24,.74,-.10),'hip',.004)
b1.add(ring(.648,.142,.130,.040,.018,0),'body',0)
b1.add(ell((.188,.050,.045),(.064,.050,.105)),'shin*').add(tube([(.192,.045,.110),(.196,.055,.185),(.198,.105,.225),(.198,.145,.205)],[.046,.032,.019,.004],10),'shin*',.02).add(cap((.172,.150,0),(.184,.060,.0),.060,.058),'shin*',.03)
for i in range(6): a=i*np.pi/3; o=V(np.sin(a),0,np.cos(a)); b1.add(blatt((.170+o[0]*.045,.150,o[2]*.045),(o[0]*.55,1,o[2]*.55),tuple(o),.105,.040,.30,.7,-.15),'shin*',.006)
klaue(b1,None,(.599,.645,0),U,N,.50)
hl=T('leib','#4cc437',.0056,1500,True,.35,src='#58d03a'); hl2=T('leib2','#3a2034',.0056,900,True,.45,src='#2a1a24')
for i in range(5): y,z,r=.540-i*.095,-.110-i*.075,.118-i*.017; (hl2 if i%2 else hl).add(ell((0,y,z),(r,r*.72,r*.95),rot(.65)),'tl',.0)
# ---------- Blüten ----------
p1=T('bluete','#ff8cc4',.0048,2600,False,.45,src='#ffb0d8'); p2=T('bluete2','#ff3f8c',.0048,2200,False,.42,src='#ff5a9a'); mi=T('mitte','#ffe04a',.0046,900,False,.3,0,.8,src='#ffe04a')
for sd,bn in ((1,'off'),(-1,'wep')):
    O_=V(.599*sd,.645,4.07); ex,ey=V(.585*sd,.811,0),V(.811*sd,-.585,0)
    for t,n,L,w,h,k in ((p1,6,.190,.072,0,.42),(p2,6,.130,.056,.5,.95)):
        for i in range(n): a=(i+h)*2*np.pi/n; o=ex*np.cos(a)+ey*np.sin(a); t.add(blatt(tuple(O_+o*.02),tuple(o+V(0,0,k)),tuple(V(0,0,1)-o*k),L,w,.24,.86,-.10),bn,.004)
    mi.add(ell(tuple(O_+V(0,0,.050)),(.040,.040,.034)),bn,0)
    for i in range(6): a=i*np.pi/3; o=ex*np.cos(a)+ey*np.sin(a); mi.add(cap(tuple(O_+V(0,0,.05)),tuple(O_+o*.045+V(0,0,.110)),.007,.006),bn,.004).add(ell(tuple(O_+o*.047+V(0,0,.114)),(.013,.013,.013)),bn,.002)
KB=V(.150,1.545,.085); kx,kz=nz(V(.8,-.55,.1)),nz(V(.45,.55,.75)); ky=np.cross(kz,kx) # Blüte am Kopf
for i in range(5): a=i*2*np.pi/5; o=kx*np.cos(a)+ky*np.sin(a); p2.add(blatt(tuple(KB+o*.01),tuple(o+kz*.35),tuple(kz-o*.35),.098,.044,.30,.9,-.1),'head',.004)
mi.add(ell(tuple(KB+kz*.028),(.024,.024,.024)),'head',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; k=np.clip(up*.5+.5,0,1); x=np.abs(p[:,0:1]); q=np.hypot(x-.06,y-.91); a=np.arctan2(y-.91,x-.06)
    if n=='haut': c=lay(c,k*.35,(1.25,1.30,1.25)); c=lay(c,(1-k)*.45,(.62,.52,.66)); c=lay(c,blob(p,(.118,1.39,.17),(.14,.13,.09))*.45,(.62,.52,.60))
    elif n=='gesicht': c=lay(c,blob(p,(.092,1.272,.195),(.035,.028,.05))*.8,(1.02,.58,.66)); c=lay(c,np.clip(-up,0,1)*.35,(.86,.66,.62))
    elif n in('pelz','pelz2'): c=lay(c,(1-k)*.55,(.86,.62,.58)); c=lay(c,k*.3,(1.05,1.10,1.2))
    elif n=='fluegel':
        u=(a+.10)/1.48; r=q/qo(a,u); c=lay(c,np.clip((.62-r)/.35,0,1)*.9,(1.10,1.55,1.6)); c=lay(c,np.clip((r-.55)/.22,0,1)*.6,(1.0,.60,.50)); m=np.clip((r-.815-.035*np.cos(a*26))/.03,0,1); c=c*(1-m)+c*np.array([.22,.20,.55])*m
    elif n=='fluegel2':
        u=(a+1.38)/1.22; r=q/(.50+.17*np.sin(np.clip(u,0,1)*3.1)); c=lay(c,np.clip((.60-r)/.40,0,1)*.9,(1.10,2.1,1.35)); c=lay(c,np.clip((r-.5)/.25,0,1)*.5,(.80,.50,.95)); m=np.clip((r-.77-.03*np.cos(a*24))/.03,0,1); c=c*(1-m)+c*np.array([.20,.30,.28])*m
    elif n in('blatt','blatt2'): c=lay(c,k*.45,(1.55,1.18,1.0)); c=lay(c,(1-k)*.40,(.55,.68,.85))
    elif n in('bluete','bluete2'): r=np.minimum(ln(p-V(.599,.645,4.07).astype(p.dtype)),ln(p-V(-.599,.645,4.07).astype(p.dtype)))[:,None]; c=lay(c,np.clip((.09-r)/.07,0,1)*.6,(1.05,.55,.80)); c=lay(c,np.clip((r-.10)/.08,0,1)*.5*(r<1),(1.05,1.35,1.18))
    return c
auge=lambda p:augen(p,E,ER,'#5cf07a',(-.10,.02,1),.50,'#155c3c')
OFFEN={'blatt','blatt2','fluegel','fluegel2'}
STOFF=dict(haut='haar',gesicht='haut',pelz='haar',pelz2='haar',dunkel='haar',nase='glatt',ader='glatt')
DICHTE=dict(auge=1.6,nase=.5,mitte=.6,fluegel=.85,fluegel2=.85)
wichtig=lambda p:(p[:,1]>1.18)&(p[:,1]<1.52)&(np.abs(p[:,0])<.24)&(p[:,2]>.05)&(p[:,2]<1)
SCHATTEN=(.30,.14,.24)
