# Thump, der Troll-Schmied. Modelliert in der Haltung des Skeletts (Arme schräg, Hammer 4 m davor, damit nichts verschmilzt)
from form import *
pi=np.pi; S={}
def T(n,*a,**k): S[n]=Ton(n,*a,**k); return S[n]
U=V(.814,-.581,0); N=V(.581,.814,0); Hd=V(1.056,.591,0) # Handrichtung, Handrücken, Griffmitte
hd=lambda n,u,z:tuple(Hd+N*n+U*u+V(0,0,z))
# ---------- Haut ----------
s=T('haut','#3a8ee6',.0068,9000,True,.5,tau=.028)
s.add(ell((0,.97,-.02),(.43,.30,.29)),'body').add(ell((0,.68,.07),(.385,.30,.335)),'body',.12).add(ell((0,.44,.0),(.33,.17,.27)),'hip',.1)
s.add(cap((0,1.13,-.04),(.40,1.09,-.03),.17,.15),'body',.1)
s.add(ell((.19,1.0,.205),(.215,.155,.115),rot(.12,.32,-.12)),'body',.035).add(ell((.20,.99,-.22),(.18,.19,.11),rot(-.1,-.2,.2)),'body',.05).add(ell((.33,.86,-.08),(.12,.22,.17),rot(0,0,.15)),'body',.06)
# Arm: Schulter, Oberarm, Bizeps, Unterarm
s.add(ell((.535,1.0,0),(.205,.185,.19),rot(0,0,-.6)),'arm*',.05).add(cap((.50,.985,0),(.76,.80,0),.155,.135),'arm*',.05).add(ell((.645,.925,.055),(.135,.108,.105),rot(0,0,-.62)),'arm*',.025).add(ell((.63,.87,-.05),(.13,.085,.09),rot(0,0,-.62)),'arm*',.035)
s.add(cap((.76,.80,0),(.975,.645,0),.150,.122),'fore*',.05).add(ell((.835,.765,.02),(.155,.142,.150),rot(0,0,-.62)),'fore*',.04)
# Faust um den Griff: Handrücken, drei dicke Finger, Daumen
s.add(box(hd(.062,-.03,0),(.092,.070,.140),.055,rot(0,0,-.62)),'fore*',.05).add(ell(hd(.02,-.075,0),(.10,.09,.125),rot(0,0,-.62)),'fore*',.05)
for i,z in enumerate((-.100,0,.100)):
    a=.004*(i==1); s.add(tube([hd(.075+a,.02,z),hd(.075+a,.085+a,z),hd(.0,.135+a,z*.98),hd(-.085,.105,z*.95),hd(-.108,.03,z*.9)],[.056,.063,.060,.057,.047],12),'fore*',.016); s.add(ell(hd(.092,.052,z),(.045,.045,.04)),'fore*',.022)
s.add(tube([hd(.045,-.085,.085),hd(.030,-.045,.165),hd(-.030,.015,.182),hd(-.080,.055,.160)],[.058,.060,.056,.044],10),'fore*',.014)
# Beine und Füße mit drei Zehen
s.add(cap((.235,.42,0),(.275,.22,0),.165,.125),'leg*',.06).add(ell((.25,.34,.05),(.135,.15,.12)),'leg*',.04).add(cap((.275,.21,0),(.305,.09,-.01),.125,.10),'shin*',.05).add(ell((.285,.17,-.05),(.105,.10,.09)),'shin*',.04)
s.add(ell((.315,.065,.075),(.125,.078,.185),rot(.10,.14,0)),'shin*',.05).add(ell((.30,.055,-.075),(.09,.062,.08)),'shin*',.04)
for i,(x,z,r) in enumerate(((.262,.262,.064),(.355,.268,.056),(.432,.222,.048))): s.add(ell((x,r*.92,z),(r,r*.95,r*1.25)),'shin*',.02)
# Kopf: Nacken, Schädel, Wangen, mächtiger Unterkiefer
s.add(cap((0,1.08,-.02),(0,1.24,.10),.235,.205),'body',.09)
s.add(ell((0,1.315,.13),(.245,.235,.235)),'head',.06).add(ell((0,1.135,.245),(.275,.135,.225)),'head',.07).add(ell((0,1.075,.36),(.165,.085,.125)),'head',.05).add(ell((.185,1.215,.27),(.115,.09,.11),rot(0,.4,.2)),'head',.04)
# Brauenwulst, Augenhöhle, Lider
s.add(tube([(-.03,1.352,.372),(.06,1.348,.385),(.15,1.382,.345),(.225,1.40,.25)],[.05,.056,.054,.034],10),'head',.03)
E=V(.121,1.285,.308)
s.cut(ell(tuple(E+V(.004,-.004,.055)),(.098,.084,.07)),.03)
s.cut(custom(lambda p:np.maximum(ln(p-V(.0,1.146,.42))-.0,0)+9,(0,1.1,.4),.1),0)
def lid(up):
    a=V(-.20,1,-.05) if up else V(.12,-1,.10); a=a/ln(a); o=.036 if up else .042
    return custom(lambda p:smax(smax(ln(p-E)-.1005,-(ln(p-E)-.082),.006),o-(p-E)@a,.012),tuple(E),.1)
s.add(lid(1),'head',.010).add(lid(0),'head',.014)
s.add(tube([(.055,1.205,.425),(.12,1.19,.405),(.19,1.215,.345)],[.018,.024,.014],8),'head',.03) # Tränensack
# Mundspalt mit Lippen
def M(y,z,r): return tube([(0,1.120+y,.492+z),(.075,1.116+y,.476+z),(.150,1.128+y,.425+z),(.215,1.172+y,.335+z)],r,14)
s.add(M(.036,-.022,[.030,.030,.028,.018]),'head',.03).add(M(-.040,.004,[.036,.038,.036,.022]),'head',.03).cut(M(-.001,.012,[.026,.027,.025,.010]),.010).cut(M(-.001,-.03,[.026,.026,.024,.010]),.010)
s.add(ell((.243,1.192,.315),(.032,.045,.036)),'head',.02)
# Nase: langer Haken mit Flügeln
s.add(tube([(0,1.345,.36),(0,1.305,.43),(0,1.245,.485),(0,1.188,.515)],[.038,.050,.066,.076],10),'head',.028).add(ell((.058,1.185,.462),(.044,.040,.052)),'head',.018).cut(ell((.036,1.150,.492),(.021,.024,.026)),.012)
s.cut(tube([(.095,1.225,.45),(.135,1.17,.43),(.20,1.14,.37)],[.008,.012,.006],8),.03) # Nasenfalte
# Ohren: breit, spitz, mit Muschel
s.add(tube([(.21,1.27,.09),(.36,1.325,.055),(.52,1.40,.02),(.665,1.475,-.03)],[.085,.105,.070,.010],12,((.12,-.10,1),.42)),'head',.035)
s.cut(tube([(.285,1.295,.125),(.38,1.335,.105),(.50,1.395,.065),(.60,1.445,.03)],[.040,.062,.038,.008],10,((.12,-.10,1),.5)),.018)
# Schnitte: Brustmitte, Unterkante Brust, Rückgrat, Nabel, Fingerfugen
s.groove(tube([(0,1.10,.27),(0,.98,.30),(0,.88,.30)],[.001]*3,8),.016,.022).groove(tube([(.0,.895,.32),(.14,.865,.32),(.30,.90,.24),(.38,.98,.14)],[.001]*4,10),.026,.018)
s.groove(tube([(0,1.12,-.24),(0,.92,-.32),(0,.70,-.27)],[.001]*3,8),.022,.03).cut(ell((0,.640,.408),(.026,.032,.03)),.02)
s.groove(tube([(.0,1.445,.335),(.0,1.40,.385),(0,1.36,.405)],[.001]*3,6),.012,.014)
for x in (0,): s.groove(tube([(-.0,1.425,.345),(.09,1.425,.335),(.17,1.45,.27)],[.001]*3,8),.008,.013).groove(tube([(-.0,1.462,.31),(.08,1.465,.305),(.15,1.485,.25)],[.001]*3,8),.006,.012)
for (y,z) in ((.62,-.27),): s.groove(tube([(.0,.79,.395),(.17,.775,.37),(.30,.80,.25)],[.001]*3,8),.004,.03)
# Warzen, wenige und gezielt
for c,r in (((.175,1.262,.375),.015),((.10,1.05,.455),.017),((.24,1.10,-.27),.026),((.33,1.04,-.24),.018)): s.add(ell(c,r),'head' if c[2]>.3 and c[1]>1 else 'arm*' if c[0]>.45 else 'body',.012)
# ---------- Augen, Mund, Zähne, Krallen ----------
T('auge','#fff6e8',.0026,700,True,.08).add(ell(tuple(E),.0865),'head')
T('mund','#3a1626',.008,300,True,.5).add(ell((0,1.125,.345),(.215,.05,.115)),'head')
z=T('zahn','#f2e2bc',.0045,1300,True,.32)
z.add(tube([(.150,1.095,.425),(.170,1.135,.462),(.188,1.190,.478),(.196,1.250,.455)],[.036,.037,.027,.004],12),'head',.004)
for x,y1,zz,w in ((.030,1.137,.482,.026),(.085,1.137,.470,.024)): z.add(box((x,y1-.022,zz),(w,.030,.018),.012,rot(0,x*2.2,0)),'head',.002)
for x,zz,w in ((.045,.462,.021),(.105,.440,.019)): z.add(box((x,1.158,zz-.008),(w,.020,.014),.010,rot(0,x*3,0)),'head',.002)
kr=T('kralle','#f2e2bc',.0045,900,True,.35)
for i,(x,zz,r) in enumerate(((.262,.262,.064),(.355,.268,.056),(.432,.222,.048))): kr.add(ell((x*1.01,r*1.18,zz+r*.98),(r*.62,r*.46,r*.62),rot(.5,0,0)),'shin*',.0)
for zz in (-.100,0,.100): kr.add(ell(hd(-.146,.022,zz*.9),(.024,.040,.036),rot(0,0,-.62)),'fore*',0)
# ---------- Haare ----------
h=T('haar','#ff7a1f',.0062,3200,False,.62,tau=.03)
for i in range(9):
    t=i/8; a=t*2.35-.72; c=V(0,1.315+.225*np.cos(a),.13-.225*np.sin(a)); th=a*.62-.22; o=V(0,np.cos(th),-np.sin(th)); b=V(0,-np.sin(th),-np.cos(th)); L=.275-.13*abs(t-.38); sw=.030*(-1)**i
    h.add(tube([c-o*.06,c+o*L*.38+V(sw,0,0)-b*.02,c+o*L*.75+V(sw*1.5,0,0)+b*.012,c+o*L*1.05+V(sw*1.2,0,0)+b*.085],[.080,.098,.070,.006],12,((1,0,0),.72),.22,5,(1,0,0),.6),'head',.010)
for sd in (1,-1): # Brauen und Koteletten
    k=1 if sd>0 else .0
    h.add(tube([(sd*.035,1.372+.004*k,.425),(sd*.11,1.392+.016*k,.415),(sd*.19,1.432+.022*k,.345),(sd*.262,1.468+.02*k,.265)],[.024,.038,.031,.005],10,((0,.35,1),.75),.18,5,(0,1,0)),'head',.008)
    h.add(tube([(sd*.245,1.275,.20),(sd*.285,1.18,.235),(sd*.275,1.08,.265),(sd*.235,1.005,.30)],[.030,.055,.045,.006],10,((1,0,.25),.6),.18,5,(0,0,1)),'head',.01).add(tube([(sd*.250,1.24,.15),(sd*.300,1.15,.17),(sd*.300,1.06,.185)],[.028,.046,.006],9,((1,0,.1),.6),.18,5,(0,0,1)),'head',.01)
# ---------- Leder ----------
R1=lambda a,rx,rz,y,zc:(rx*np.sin(a),y,zc+rz*np.cos(a))
g=T('guertel','#6a3a1c',.0065,1500,True,.62)
def ring(y,rx,rz,h_,t,zc=.03,ty=0): # umlaufendes Band mit runden Kanten
    def f(p):
        q=p-V(0,y,zc); l=np.sqrt((q[...,0]/rx)**2+(q[...,2]/rz)**2); d=(l-1)*min(rx,rz); a=np.abs(d)-t+.008; b=np.abs(q[...,1]-ty*q[...,2])-h_+.008; return np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2)+np.minimum(np.maximum(a,b),0)-.008
    return custom(f,(0,y,zc),max(rx,rz)+.04)
g.add(ring(.485,.392,.352,.058,.020),'hip',0).groove(ring(.527,.412,.372,.001,.001),-.0,.006)
def bahn(a,w,y0,y1,out,rag): # Schürzenstreifen: dicke Lederbahn, unten ausgefranst
    c=V(np.sin(a)*.395,0,.03+np.cos(a)*.355); nx=V(np.sin(a)*.9,0,np.cos(a)); nx/=ln(nx); tx=V(nx[2],0,-nx[0])
    def f(p):
        q=p-c; x=q@tx; n=q@nx; y=p[...,1]; u=np.clip((y0-y)/(y0-y1),0,1.3); n=n-out*u**1.4+.012*np.cos(x*pi/w)*u-.012*u; e=y1+rag*(np.abs(((x/w*1.5+.2)%1)-.5)*2-.5)
        b=np.abs(x)-w*(1+.12*u); a_=np.abs(n)-.013; cc=np.maximum(e-y,y-y0); return smax(smax(a_,b,.018),cc,.018)*.8
    return custom(f,(float(c[0]),(y0+y1)/2,float(c[2])),max(w,(y0-y1)/2)+out+.06)
l=T('schurz','#8a4f22',.0065,2600,True,.68)
for a,w,y1,o in ((0,.125,.155,.055),(.62,.105,.215,.07),(1.22,.10,.19,.075),(1.85,.10,.21,.075),(2.5,.105,.185,.06),(3.14159,.10,.20,.055)): l.add(bahn(a,w,.47,y1,o,.045),'hip' if a in(0,3.14159) else 'hip',.0)
b=T('riemen','#6a3a1c',.0065,1500,False,.6)
def riemen():
    A=V(-.42,1.10,0); ax=V(.655,.755,0); ax/=ln(ax) # Normale der Schnittebene durch den Rumpf
    def f(p):
        w=(p-V(.0,.845,0))@ax
        q=p-V(0,.83,.0); d=np.minimum(RUMPF.field(p),9); a=np.abs(d-.010)-.014; c=np.abs(w)-.052; return smax(a,c,.016)
    return custom(f,(0,.85,0),.62)
s.src='#4f86c6'; r=Ton('_rumpf','#000'); r.sym=True
for o in s.o[:7]: r.o.append(o)
r.o=[o for o in r.o if o[3] in('body','hip')]; RUMPF=r
b.add(riemen(),'body',0)
# ---------- Eisen ----------
i=T('eisen','#7b89a6',.0062,2800,True,.34,1)
Ps=V(.545,1.035,0); An=V(np.sin(.55),np.cos(.55),0)
def schale(c,r,t,ax,lo,hi=9): # Kugelschale mit Dicke, an der Achse abgeschnitten
    c=V(*c); r=V(*r)
    def f(p): q=p-c; a=ln(q/r); d=a*(a-1)/(ln(q/(r*r))+1e-9); y=q@ax; return smax(smax(np.abs(d)-t,lo-y,.010),y-hi,.010)
    return custom(f,tuple(c),float(r.max())+t)
i.add(schale(Ps,(.262,.250,.262),.016,An,.045),'arm*',0).add(schale(Ps-An*.055,(.285,.270,.285),.014,An,-.045,.085),'arm*',0)
fx=V(.835,.748,0)
def mansch(c,r0,r1,h_,t): # Armschiene, kantig (acht Flächen)
    c=V(*c)
    def f(p):
        q=p-c; y=q@U; a=np.arctan2(q[...,2],q@N); l=np.sqrt((q@N)**2+q[...,2]**2); k=pi/5; a=(a+k/2)%k-k/2; l=l*np.cos(a); rr=r0+(r1-r0)*(y/h_+1)/2; return smax(np.abs(l-rr)-t,np.abs(y)-h_,.012)
    return custom(f,tuple(c),max(r0,r1)*1.1+h_)
i.add(mansch((.868,.725,0),.182,.164,.074,.017),'fore*',0)
gd=T('gold','#ffb627',.0055,4200,True,.26,1)
def reif(c,ax,r,t,sq=1.): # Zierreif um eine Achse, abgeflacht
    c=V(*c)
    def f(p): q=p-c; y=q@ax; l=ln(q-y[...,None]*ax); return np.sqrt((l-r)**2+(y*sq)**2)-t
    return custom(f,tuple(c),r+t)
gd.add(reif(Ps-An*.100,An,.281,.0235,.8),'arm*',0).add(reif(Ps+An*.045,An,.262,.017),'arm*',0)
for k in range(5):
    a=k*pi*2/5+.3; t1=np.cross(An,V(0,0,1)); gd.add(ell(tuple(Ps-An*.028+(t1*np.cos(a)+V(0,0,1)*np.sin(a))*.300),.024),'arm*',.004)
gd.add(reif((.868-U[0]*.072,.725-U[1]*.072,0),U,.183,.023),'fore*',0).add(reif((.868+U[0]*.072,.725+U[1]*.072,0),U,.165,.022),'fore*',0)
gd.add(reif((.552,1.352,.02),V(.55,.35,.75)/ln(V(.55,.35,.75)),.050,.012),'head',0)
# Schnalle: dicker Rahmen mit Glutstein
B0=V(0,.478,.428); gd.add(box(tuple(B0),(.118,.098,.026),.012,rot(-.05),.05),'hip',0).cut(box(tuple(B0+V(0,0,.02)),(.074,.056,.03),.01,rot(-.05),.028),.006)
sp=T('dorn','#f2e2bc',.0055,700,True,.35)
for a,z_,L in ((.62,0,.165),(.70,.62,.135),(.70,-.62,.135)):
    d_=V(np.sin(.55+a*.6)*np.cos(z_),np.cos(.55+a*.6)*np.cos(z_),np.sin(z_)); c=Ps+d_*.243; sp.add(tube([tuple(c),tuple(c+d_*L*.55+V(0,.006,0)),tuple(c+d_*L+V(-.012,.032,0))],[.052,.036,.005],8),'arm*',0)
T('glut','#ff5a1f',.0055,260,True,.3,0,1).add(box(tuple(B0+V(0,0,.006)),(.060,.045,.026),.006,rot(-.05),.05),'hip',0)
ni=T('niete','#ffb627',.0055,700,False,.26,1)
for k in range(5):
    w=-.36+k*.17; tdir=V(.755,-.655,0); p0=V(.0,.845,0)+tdir*w
    z0=.0
    zz=np.linspace(0,.6,241); pts=np.stack([np.full(241,p0[0]),np.full(241,p0[1]),zz],-1).astype(F); d=r.field(pts); hit=zz[np.argmin(np.abs(d-.026))]; ni.add(ell((float(p0[0]),float(p0[1]),float(hit)),(.030,.030,.018)),'body',0)
# ---------- Hammer (4 m davor) ----------
W0=V(-1.056,.591,4.02); w3=lambda x,y,z_:tuple(W0+V(x,y,z_))
hz=T('holz','#6a4022',.0062,900,False,.7)
hz.add(tube([w3(0,0,-.40),w3(.006,.004,.0),w3(-.004,0,.5),w3(0,0,1.0)],[.052,.054,.060,.068],12),'wep',0)
hl=T('wickel','#8a4f22',.0055,1100,False,.65)
for k in range(9): zc=-.24+k*.056; hl.add(reif(w3(0,0,zc),V(.0,.16,1)/ln(V(.0,.16,1)),.054,.026,.85),'wep',.006)
hk=T('kopf','#7b89a6',.0075,1300,False,.36,1)
hk.add(box(w3(0,0,1.12),(.245,.36,.245),.012,None,.075),'wep',0)
for y in (-.40,.40): hk.add(box(w3(0,y,1.12),(.305,.105,.305),.014,None,.085),'wep',0)
for y in (-.505,.505): hk.cut(ell(w3(0,y*1.62,1.12),(.62,.34,.62)),.01)
hg=T('kgold','#ffb627',.0065,2000,False,.26,1)
for y in (-.255,.255): hg.add(box(w3(0,y,1.12),(.272,.045,.272),.010,None,.055),'wep',0)
for y in (-.255,.255):
    for a in range(4):
        for t_ in (-.13,.13): q=[(t_,.272),(.272,t_),(t_,-.272),(-.272,t_)][a]; hg.add(ell(w3(q[0],y,1.12+q[1]),.028),'wep',.004)
hg.add(ell(w3(0,0,-.42),(.085,.085,.075)),'wep',0).add(reif(w3(0,0,-.355),V(0,0,1),.060,.020),'wep',0).add(reif(w3(0,0,.86),V(0,0,1),.078,.026),'wep',0)
ru=T('rune','#ff8a1f',.0055,700,False,.4,0,1)
def rune(face): # Ambossrune: zwei Winkel und ein Strich, eingelassen
    def P(a,b): return w3(face*.244,b,1.12+a) if face else w3(a,b,1.12+.244)
    for A_,B_ in (((-.0,-.15),(0,.15)),((-.09,.05),(0,.15)),((.09,.05),(0,.15)),((-.09,-.03),(.09,-.03))): ru.add(cap(P(*A_),P(*B_),.017),'wep',.0)
rune(0); rune(1); rune(-1)

# ---------- Bemalung: weiche Verläufe wie mit dem Pinsel, Farbe in Spielkoordinaten ----------
hexc=lambda c:np.array([int(c[i:i+2],16)/255 for i in (1,3,5)])
def blob(p,c,r,sym=True):
    q=p.copy(); q[:,0]=np.abs(q[:,0]) if sym else q[:,0]; return np.exp(-((((q-np.array(c))/np.array(r))**2).sum(1)))[:,None]
def mal(n,p,no,c,skin=''): # c: Grundfarbe je Punkt (n,3) in sRGB
    y=p[:,1:2]; up=no[:,1:2]
    lay=lambda c,f,k:c*(1-f)+c*np.array(k)*f
    if n=='haut':
        hell=1-(1-c)*np.array([.56,.42,.45]); f=np.clip(blob(p,(0,.66,.36),(.27,.25,.22))*1.0+blob(p,(0,1.07,.40),(.16,.07,.14))*.55+blob(p,(.17,.98,.33),(.15,.11,.10))*.28,0,.85); c=c*(1-f)+hell*f
        f=np.clip(blob(p,(0,1.185,.53),(.085,.075,.075))*.75+blob(p,(.19,1.20,.37),(.07,.05,.07))*.35+blob(p,(.42,1.35,.08),(.17,.07,.05))*.62,0,1); c=c*(1-f)+(c*.4+np.array([.92,.36,.62])*.6)*f # Nase, Wangen, Ohrmuscheln rosig
        f=blob(p,(1.10,.52,0),(.12,.12,.2))*.35+blob(p,(.33,.03,.28),(.15,.06,.12))*.35; c=lay(c,f,(.72,.62,1.05))
        c=lay(c,np.clip((.55-y)/.55,0,1)*.45,(.70,.66,1.0)); c=lay(c,np.clip(-no[:,2:3],0,1)*.25,(.72,.70,1.0)); c=lay(c,np.clip(up,0,1)*.35,(1.12,1.12,1.03))
        c=lay(c,blob(p,(.118,1.30,.37),(.10,.075,.08))*.5,(.62,.50,.80)) # Augenschatten
    elif n=='haar': f=np.clip((y-1.45)/.32,0,1); c=c*(1-f*.55)+np.array([1.,.80,.25])*f*.55; c=lay(c,np.clip((1.12-y)/.12,0,1)*.35,(1.1,1.35,1.3))
    elif n in('zahn','dorn','kralle'):
        t=np.clip((y-1.11)/.14,0,1) if n=='zahn' else np.clip((y-1.24)/.14,0,1) if n=='dorn' else np.full_like(y,.7); c=c*(1-(1-t)*.5)+c*np.array([.74,.50,.36])*(1-t)*.5
    elif n in('schurz',): c=lay(c,np.clip((.34-y)/.18,0,1)*.6,(.55,.46,.50))
    elif n in('eisen','kopf'): c=lay(c,np.clip(up,0,1)*.3,(1.25,1.25,1.2)); c=lay(c,np.clip(-up,0,1)*.45,(.62,.58,.85))
    elif n in('gold','kgold','niete'): c=lay(c,np.clip(up,0,1)*.4,(1.1,1.18,1.45)); c=lay(c,np.clip(-up,0,1)*.5,(.80,.52,.45))
    return c
E_R=.0865
def auge(p,iris='#ffa01a',blick=(-.06,-.10,1)): # Iris mit Verlauf, dunkler Ring, Pupille, Glanzpunkt
    sd=np.sign(p[:,:1]); g=(p-E*np.c_[sd,np.ones((len(p),2))])/E_R; b=np.array(blick,float); b/=np.linalg.norm(b); d=np.arccos(np.clip(g@b,-1,1))[:,None]; ir=hexc(iris); st=lambda a,e:np.clip((d-a)/e,0,1)
    c=np.tile(hexc('#fff8ee'),(len(p),1)); c=c*(1-.28*np.clip((g[:,1:2]-.15)*1.6,0,1)); i=ir*(.62+.75*np.clip(.42-(g-b)[:,1:2]*1.1,0,1)); i=i*(1-st(.50,.06))+ir*.22*st(.50,.06); c=i*(1-st(.60,.03))+c*st(.60,.03); c=.03*(1-st(.27,.03))+c*st(.27,.03)
    l=np.array([.30,.34,1.]); l/=np.linalg.norm(l); k=np.clip((.13-np.arccos(np.clip(g@l,-1,1))[:,None])/.03,0,1); return c*(1-k)+k
AUGE=dict(E=E,r=E_R)
for k_ in('eisen','kopf'): S[k_].src='#8996ac'
OFFEN={'riemen','guertel'} # wird bei Bewegung sichtbar: nichts wegschneiden
STOFF=dict(haut='haut',haar='haar',guertel='leder',schurz='leder',riemen='leder',wickel='leder',eisen='eisen',kopf='eisen',gold='gold',kgold='gold',niete='gold',holz='holz',zahn='horn',kralle='horn',dorn='horn')
DICHTE=dict(auge=1.7,kopf=.62,kgold=.6,holz=.7,mund=.5,rune=.7,schurz=.85)
wichtig=lambda p:(p[:,1]>1.05)&(np.abs(p[:,0])<.28)&(p[:,2]>.1)&(p[:,2]<1)
SCHATTEN=(.26,.14,.30)
