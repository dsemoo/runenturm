# UI-Werkstatt: modelliert die Symbole als Abstandsfelder (form.py) und rendert sie mit demselben Licht, ohne Hintergrund.
# python ui3d.py <ausgabeordner> <name…>   Namen: siehe SYMBOLE
import sys,time,numpy as np,bpy; sys.path.insert(0,'.'); from mathutils import Vector
sys.path.insert(0,'../sculpt/form'); from form import *
t0=time.time(); A=pi/180
# ---------- Werkstoffe: Farbe, Rauheit, Metall, Lack, Leuchten, Relief ----------
M=dict(gold=('#ffb52a',.26,.92,0,0,.05),goldhell=('#ffd764',.2,.92,0,0,.03),eisen=('#66709a',.36,1,0,0,.25),stahl=('#bccaea',.28,1,0,0,.15),dunkel=('#2b2545',.42,.75,0,0,.5),holz=('#9a5526',.55,0,.25,0,1.),holzhell=('#c98243',.55,0,.2,0,1.),
 rot=('#e0342e',.34,0,.5,0,.1),creme=('#ffedc8',.42,0,.3,0,.1),papier=('#f2d69c',.62,0,0,0,.5),papierrand=('#cf9f58',.6,0,0,0,.5),tinte=('#7a4a24',.6,0,0,0,0),gruen=('#3cc453',.28,0,.6,0,0),blau=('#2f86f0',.3,0,.6,0,.1),violett=('#7b3ff0',.28,0,.6,0,.1),
 kristall=('#18c4ef',.08,0,1,.55,0),kristallhell=('#8ff2ff',.06,0,1,.9,0),runen=('#4ff0ff',.3,0,0,3.,0),glut=('#ff7a1a',.4,0,0,3.,0),knochen=('#f3e3c0',.42,0,.25,0,.4),hoehle=('#2a1226',.6,0,0,0,0),horn=('#8a5a3a',.4,0,.3,0,.6),hornspitze=('#f0d9a8',.35,0,.4,0,.3),haut=('#ffb98a',.45,0,.15,0,0),
 emgold=('#ffb21e',.27,.25,1,0,0),emviolett=('#4a3a86',.30,.15,1,0,0),emdunkel=('#2a2250',.34,.1,.8,0,0),emtuerkis=('#0f8fb0',.28,.15,1,0,0),stein=('#6c6490',.62,0,.1,0,1.2))
lin=lambda c:tuple(np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4))
T=lambda m,vox=.016,sym=False:Ton(m,M[m][0],vox,sym=sym)
def platte(P,h,r=.03,z=0,b=.05): # Vieleck mit Dicke h und gerundeten, abgeschrägten Kanten
    P=np.array(P,float); R=float(np.linalg.norm(P,axis=1).max())+h
    def f(p): d=poly2(p[...,0],p[...,1],P); q=np.abs(p[...,2]-z)-h; return smax(smax(d,q,r),(d+q+b)*.7071,r*.6)
    return custom(f,(0,0,z),R)
def zug(P,w,h,z=0,r=.02): # Linie mit Breite w und Höhe h
    P=np.array(P,float)
    def f(p):
        x,y=p[...,0],p[...,1]; d=np.full(x.shape,9.,F)
        for a,b in zip(P[:-1],P[1:]): e=b-a; t=np.clip(((x-a[0])*e[0]+(y-a[1])*e[1])/(e@e),0,1); d=np.minimum(d,np.hypot(x-a[0]-e[0]*t,y-a[1]-e[1]*t))
        return smax(d-w,np.abs(p[...,2]-z)-h,r)
    return custom(f,(0,0,z),float(np.abs(P).max())*1.5+w+h)
def dreh(prof,c=(0,0,0),k=.0): # Drehkörper um y aus einem Umriss (r,y)
    P=np.array([(-r,y) for r,y in prof[::-1]]+list(prof),float); cc=V(*c)
    def f(p): q=p-cc; return poly2(np.hypot(q[...,0],q[...,2]),q[...,1],P)-k
    return custom(f,c,float(np.abs(P).max())*1.5)
def stern(n,a,b,o=90): return [((a if i%2==0 else b)*np.cos((o+i*180/n)*A),(a if i%2==0 else b)*np.sin((o+i*180/n)*A)) for i in range(2*n)]
def flaechen(c,N): # Schnittkörper aus Ebenen (Normale, Abstand): geschliffene Kristalle
    c=V(*c); N=[(V(*n)/np.linalg.norm(n),d) for n,d in N]; f=lambda p:np.max([(p-c)@n-d for n,d in N],0)-.012
    return custom(f,tuple(c),2.)
def gem_f(c,s,h1,h2): # Brillant: Tafel oben, Spitze unten
    return flaechen(c,[((0,1,0),h1*.72*s)]+[((np.cos(a),0,np.sin(a)),.60*s) for a in np.arange(8)*pi/4+.39]+[((np.cos(a),.95,np.sin(a)),.70*s) for a in np.arange(8)*pi/4]+[((np.cos(a),-.62,np.sin(a)),.53*s*h2) for a in np.arange(8)*pi/4+.39])
# ---------- Symbole: Liste aus Ton-Teilen, Blick, Drehung ----------
SYMBOLE={}
def sym(f): SYMBOLE[f.__name__[2:]]=f; return f
@sym
def s_gem():
    k=T('kristall',.016); k.add(flaechen((0,0,0),[((np.cos(a),0,np.sin(a)),.50) for a in np.arange(6)*pi/3+.2]+[((np.cos(a),.62,np.sin(a)),.72) for a in np.arange(6)*pi/3+.2]+[((np.cos(a),-.50,np.sin(a)),.70) for a in np.arange(6)*pi/3+.2]),'x'); return [k],(8,-4,-9)
@sym
def s_shop():
    h=T('holz'); d=T('holzhell'); r=T('rot'); c=T('creme'); g=T('gold'); k=T('kristall'); x=T('hoehle')
    h.add(box((0,-.52,0),(.74,.30,.36),.04),'x'); d.add(box((0,-.20,.06),(.86,.07,.46),.03),'x',0); [d.add(box((s*.70,.14,-.02),(.07,.42,.07),.02),'x',0) for s in(-1,1)]; x.add(box((0,.12,-.28),(.66,.34,.04),.02),'x')
    [h.cut(box((s*.25,-.5,.36),(.012,.30,.03),0),.01) for s in(-1,1)]
    for i in range(5):
        u=(i-2)*.40; t=r if i%2==0 else c
        def f(p,u=u): # gewölbte Markisenbahn mit rundem Lappen
            y=p[...,1]; z=p[...,2]; a=np.hypot(z+.42,(y-.10)*1.0); d=np.abs(a-.98)-.055; xs=np.abs(p[...,0]-u*(1+.0*y))-.192; lo=.44-np.sqrt(np.maximum(0,.0361-np.clip(p[...,0]-u,-.19,.19)**2))*.95; return smax(smax(smax(d,xs,.03),lo-y,.03),-.42-z,.02)*.9
        t.add(custom(f,(u,.75,.1),.95),'x',0)
    g.add(box((0,1.06,-.40),(.98,.06,.07),.03),'x'); k.add(gem_f((-.30,.06,.12),.33,1,1),'x',0); g.add(dreh([(0,-.13),(.16,-.13),(.20,0),(.13,.12),(.15,.17),(0,.17)],(.30,.02,.12),.01),'x',0)
    return [h,d,x,r,c,g,k],(10,-20,0)
@sym
def s_quest():
    p=T('papier'); q=T('papierrand'); h=T('holz'); g=T('gold'); u=T('gruen'); i=T('tinte'); r=T('rot')
    def f(P): y=P[...,1]; z=P[...,2]-.05*np.sin(y*3); return smax(smax(np.abs(z)-.035,np.abs(P[...,0]+.02*np.sin(y*9))-.56,.03),np.abs(y)-.74,.02)*.9
    p.add(custom(f,(0,0,0),1.),'x')
    for s in(-1,1): q.add(cap((-.57,s*.76,.02),(.57,s*.76,.02),.15),'x',0); h.add(cap((-.66,s*.76,.02),(.66,s*.76,.02),.095),'x',0); [g.add(ell((v*.74,s*.76,.02),(.085,.13,.13)),'x',0) for v in(-1,1)]
    for y in(.36,.02): z=.10+.05*np.sin(y*3); u.add(zug([(-.40,y),(-.28,y-.12),(-.08,y+.14)],.055,.045,z),'x',0); i.add(zug([(.08,y),(.40,y)],.035,.02,z-.03),'x',0)
    i.add(zug([(-.38,-.32),(.02,-.32)],.035,.02,.02),'x',0); r.add(dreh([(0,-.06),(.19,-.06),(.21,0),(.17,.05),(.13,.05),(.12,.03),(0,.03)]),'x',0); R=rot(90*A,0,0).T
    o=r.o.pop(); r.add(custom(lambda P,g=o[1][0]:g((P-V(.28,-.42,.06))@R.T),(.28,-.42,.06),.3),'x',0); return [p,q,h,g,u,i,r],(6,-16,-7)
def truhe(ko,ba,sc,rune=None):
    k=T(ko); b=T(ba); g=T(sc); x=T('hoehle'); L=.56
    def deckel(P,t=0): y=P[...,1]-.08; z=P[...,2]; return smax(smax(np.hypot(y*.92,z)-L-t,-y+.0,.03),np.abs(P[...,0])-.80-t,.04)
    k.add(box((0,-.34,0),(.80,.36,L),.05),'x').add(custom(deckel,(0,.3,0),1.1),'x',0); k.cut(box((0,.05,0),(.95,.022,.7),.01),.02)
    for u in(-.27,.27): k.cut(box((0,-.34+u*.45,L),(.7,.010,.02),0),.02)
    def band(P): d=np.minimum.reduce([np.abs(np.abs(P[...,0])-.50)-.085,np.abs(np.abs(P[...,0])-.80)-.06]); a=smin(deckel(P,.05),box((0,-.34,0),(.85,.40,L+.05),.05)[0](P),0); return smax(a,d,.02)
    b.add(custom(band,(0,0,0),1.25),'x'); b.add(box((0,-.005,L+.01),(.84,.055,.05),.02),'x',.01); b.add(box((0,.115,L+.01),(.84,.055,.05),.02),'x',.01)
    for s in(-1,1): [g.add(ell((s*.50,y,L+.055+z),.045),'x',0) for y,z in((-.58,0),(-.24,0))]
    g.add(platte([(-.19,.24),(.19,.24),(.19,-.10),(0,-.26),(-.19,-.10)],.06,.02,L+.10,.05),'x',0); x.add(ell((0,.06,L+.155),(.05,.05,.03)),'x').add(box((0,-.03,L+.155),(.024,.07,.02),.01),'x',.01); T_=[k,b,g,x]
    if rune: r=T(rune); r.add(ell((0,.62,.18),(.01,.01,.01)),'x'); r.o=[]; [r.add(flaechen((s*.50,.52,.34),[((a,c,d),.10) for a in(-1,1) for c in(-1,1) for d in(-1,1)]),'x',0) for s in(-1,1)]; T_.append(r)
    return T_,(14,-24,0)
SYMBOLE.update(chest0=lambda:truhe('holz','eisen','stahl'),chest1=lambda:truhe('eisen','stahl','blau'),chest2=lambda:truhe('holzhell','goldhell','rot'),chest3=lambda:truhe('violett','gold','runen','runen'),chest=lambda:truhe('holz','gold','goldhell'))
@sym
def s_road():
    g=T('gold',.016); r=T('kristall'); h=T('violett'); g.add(dreh([(0,-.50),(.30,-.50),(.30,-.44),(.11,-.34),(.08,-.16),(.15,-.10),(.34,.04),(.50,.30),(.56,.70),(.60,.74),(.52,.76),(.44,.66),(.36,.34),(.20,.16),(0,.10)],k=.012),'x')
    for s in(-1,1): g.add(tube([(s*.50,.60,0),(s*.80,.66,0),(s*.86,.38,0),(s*.62,.14,0),(s*.36,.10,0)],[.055,.07,.07,.06,.05],20),'x',.03)
    h.add(box((0,-.68,0),(.40,.16,.40),.04),'x',0); g.add(box((0,-.84,0),(.50,.06,.50),.03),'x',0); g.add(platte(stern(5,.24,.11),.05,.02,.53,.04),'x',.01); r.add(ell((0,.0,.53),.001),'x'); r.o=[]
    return [g,h],(10,-14,0)
@sym
def s_skull():
    b=T('knochen',.016,True); x=T('hoehle',.016,True); h=T('horn',.016,True); e=T('hornspitze',.016,True); u=T('glut',.016,True)
    b.add(ell((0,.16,0),(.60,.54,.52)),'x').add(ell((.33,-.10,.22),(.24,.17,.24)),'x',.10).add(box((0,-.36,.16),(.27,.22,.24),.10),'x',.14).add(ell((.24,.20,.44),(.25,.085,.10),rot(0,0,.35)),'x',.07)
    b.cut(ell((.25,.02,.52),(.185,.17,.22),rot(0,0,.3)),.04).cut(custom(lambda p:smax(poly2(np.abs(p[...,0]),p[...,1],[(0,-.06),(.10,-.24),(0,-.20),(-.1,-.24)]),.3-p[...,2],.02),(0,-.15,.5),.3),.03)
    x.add(ell((0,.05,.06),(.48,.40,.42)),'x').add(box((0,-.36,.14),(.20,.16,.20),.05),'x')
    for i in range(3): b.cut(box((.095*i,-.52,.40),(.014,.12,.16),0),.02)
    b.add(tube([(.20,-.44,.34),(.23,-.60,.42),(.20,-.74,.40)],[.065,.05,.008],10),'x',.02); u.add(ell((.25,.02,.42),(.06,.06,.06)),'x')
    h.add(tube([(.46,.34,0),(.80,.40,0),(1.0,.66,.05)],[.17,.145,.10],22,groove=.0),'x'); e.add(tube([(.97,.60,.045),(1.03,.80,.08),(.92,1.02,.12)],[.105,.07,.01],16),'x')
    return [b,x,h,e,u],(6,-14,0)
@sym
def s_forge():
    e=T('eisen'); s=T('stahl'); h=T('holz'); g=T('gold'); u=T('glut')
    e.add(platte([(-.62,.10),(.50,.10),(.50,-.12),(.26,-.22),(.20,-.44),(.46,-.58),(.46,-.76),(-.46,-.76),(-.46,-.58),(-.20,-.44),(-.26,-.22),(-.44,-.12)],.27,.03,0,.05),'x').add(tube([(-.42,.0,0),(-.78,.02,0),(-1.04,.07,0)],[.17,.12,.03],14),'x',.05)
    s.add(box((-.05,.13,0),(.58,.055,.30),.03),'x'); R=rot(0,0,-38*A); q=V(.24,.60,.10); s.add(box(tuple(q),(.34,.19,.19),.04,R,.07),'x',0); [g.add(box(tuple(q+R@V(v*.20,0,0)),(.045,.205,.205),.02,R,.07),'x',0) for v in(-1,1)]
    a=q+R@V(0,-.12,0); b=q+R@V(0,.72,0); h.add(cap(tuple(a),tuple(b),.07,.085),'x'); g.add(cap(tuple(q+R@V(0,.68,0)),tuple(q+R@V(0,.80,0)),.10),'x',0); u.add(box((-.10,.205,0),(.25,.035,.09),.03),'x'); return [e,s,h,g,u],(12,-22,0)
@sym
def s_coop():
    L=[]
    for c,o in(('blau',(.36,.10,-.35)),('rot',(-.26,-.12,.10))):
        k=T(c,.013); g=T('goldhell',.016); s=T('stahl',.016); x=T('hoehle',.016); z=T('runen',.016); O=V(*o)
        mv=lambda pr:custom(lambda p,f=pr[0],O=O:f(p-O),tuple(pr[1]+O),pr[2])
        def helm(p): q=p-V(0,.22,0); return smax(np.abs(ell((0,0,0),(.44,.50,.46))[0](q))-.04,-.46-q[...,1],.03)
        s.add(mv(custom(helm,(0,.2,0),.6)),'x'); s.cut(mv(custom(lambda p:smax(poly2(np.abs(p[...,0]),p[...,1],[(-.3,.26),(.32,.30),(.32,.14),(.08,.08),(.08,-.3),(-.3,-.3)]),.1-p[...,2],.02),(0,.05,.4),.5)),.02); x.add(mv(ell((0,.18,0),(.38,.42,.38))),'x')
        for v in(-1,1): z.add(mv(ell((v*.18,.19,.35),(.115,.060,.05),rot(0,0,v*.30))),'x',0)
        g.add(mv(reif((0,-.17,0),V(0,1,0),.43,.055,.7)),'x',0).add(mv(custom(lambda p:smax(np.abs(ell((0,.22,0),(.49,.55,.51))[0](p))-.03,smax(np.abs(p[...,0])-.055,-.05-p[...,1]*.0-(p[...,2]+.6),.01),.02),(0,.3,0),.7)),'x',.01)
        k.add(mv(tube([(0,.70,.30),(0,1.02,.06),(0,.90,-.38),(0,.50,-.62)],[.05,.16,.17,.03],22,flat=((1,0,0),.55),groove=.16,gn=8)),'x'); k.add(mv(custom(lambda p:smax(ell((0,-.62,0),(.72,.44,.42))[0](p),-.72-p[...,1],.03),(0,-.5,0),.8)),'x',0); g.add(mv(ell((0,-.40,.36),.07)),'x',0); L+=[k,g,s,x,z]
    return L,(6,-16,0)
@sym
def s_gear():
    e=T('stahl',.016); g=T('gold',.016); k=T('kristall',.016); P=[]
    for i in range(8):
        for d,r in((-15,.60),(-10,.88),(10,.88),(15,.60)): a=(i*45+d)*A; P.append((r*np.cos(a),r*np.sin(a)))
    e.add(platte(P,.17,.03,0,.07),'x'); e.cut(custom(lambda p:smax(np.hypot(p[...,0],p[...,1])-.48,.09-p[...,2],.02),(0,0,.2),.6),.02); e.cut(custom(lambda p:np.hypot(p[...,0],p[...,1])-.24,(0,0,0),.5),.02)
    g.add(reif((0,0,.10),V(0,0,1),.30,.085,.8),'x'); k.add(gem_f((0,0,0),.34,1,1),'x'); o=k.o.pop(); R=rot(90*A,0,0); k.add(custom(lambda p,f=o[1][0]:f((p-V(0,0,.06))@R),(0,0,.06),.4),'x'); return [e,g,k],(10,-22,8)
@sym
def s_news():
    p=T('papier'); q=T('papierrand'); r=T('rot'); g=T('gold'); p.add(box((0,0,0),(.84,.56,.075),.03),'x')
    q.add(custom(lambda P:smax(smax(poly2(P[...,0],P[...,1],[(-.84,.57),(.84,.57),(0,-.16)]),np.abs(P[...,2]-.10+.03*P[...,1])-.035,.02),-9+0*P[...,0],.01),(0,.2,.1),1.1),'x'); [p.cut(zug([(s*.80,-.52),(s*.20,.02)],.012,.03,.08),.02) for s in(-1,1)]
    R=rot(90*A,0,0); d=dreh([(0,-.07),(.26,-.07),(.285,0),(.24,.065),(.19,.065),(.175,.035),(0,.035)],k=.01); r.add(custom(lambda P,f=d[0]:f((P-V(0,-.10,.19))@R),(0,-.10,.19),.4),'x').add(custom(lambda P:smax(poly2(P[...,0],P[...,1]+.10,stern(4,.15,.05)),np.abs(P[...,2]-.23)-.035,.02),(0,-.1,.23),.25),'x',.01)
    [g.add(ell((s*.80,v*.52,.02),(.09,.09,.10)),'x',0) for s in(-1,1) for v in(-1,1)]; return [p,q,r,g],(8,-18,-7)
@sym
def s_gift():
    v=T('violett'); g=T('gold'); v.add(box((0,-.30,0),(.62,.46,.62),.05),'x').add(box((0,.24,0),(.70,.13,.70),.05),'x',0); v.cut(box((0,.10,0),(.9,.012,.9),0),.02)
    g.add(custom(lambda p:smax(np.minimum(box((0,-.30,0),(.65,.49,.65),.05)[0](p),box((0,.24,0),(.73,.16,.73),.05)[0](p)),np.minimum(np.abs(p[...,0]),np.abs(p[...,2]))-.13,.02),(0,0,0),1.2),'x')
    for s in(-1,1): g.add(tube([(0,.42,0),(s*.28,.80,0),(s*.58,.72,.02),(s*.40,.46,.04),(0,.44,0)],[.08,.10,.11,.09,.07],24,flat=((0,0,1),1.)),'x',.02)
    g.add(ell((0,.47,.02),(.15,.13,.15)),'x',.02); return [v,g],(16,-28,0)
@sym
def s_xp():
    k=T('blau'); g=T('goldhell'); k.add(custom(lambda p:smax(ell((0,0,0),(.74,.74,.30))[0](p),-9+0*p[...,0],.01),(0,0,0),.8),'x'); g.add(reif((0,0,0),V(0,0,1),.74,.10,.8),'x'); g.add(zug([(-.36,-.14),(0,.20),(.36,-.14)],.075,.07,.29),'x',0).add(zug([(-.36,-.44),(0,-.10),(.36,-.44)],.075,.07,.27),'x',0).add(platte([(x*.9,y*.9+.38) for x,y in stern(4,.20,.07)],.06,.015,.25,.03),'x',0); return [k,g],(8,-18,0)
@sym
def s_star():
    g=T('gold',.016); P=np.array(stern(5,.95,.46))
    def f(p): a=np.arctan2(p[...,0],p[...,1]); k=2*pi/5; a=np.abs((a+k/2)%k-k/2); r=np.hypot(p[...,0],p[...,1]); x,y=r*np.sin(a),r*np.cos(a); n=V(.95*np.cos(36*A)-.46,.95*np.sin(36*A)*0+0,0); d=poly2(p[...,0],p[...,1],P); return smax(d,np.abs(p[...,2])-.10+d*.55,.04)*.85-.02
    g.add(custom(f,(0,0,0),1.1),'x'); return [g],(6,-16,-6)
@sym
def s_lock():
    s=T('stahl'); g=T('gold'); x=T('hoehle'); s.add(tube([(-.36,.0,0),(-.38,.44,0),(-.20,.76,0),(.20,.76,0),(.38,.44,0),(.36,.0,0)],[.115]*6,26),'x'); g.add(platte([(-.60,.12),(.60,.12),(.60,-.46),(.36,-.78),(-.36,-.78),(-.60,-.46)],.25,.05,0,.08),'x'); g.cut(custom(lambda p:smax(poly2(p[...,0],p[...,1],[(-.46,.0),(.46,.0),(.46,-.42),(.28,-.66),(-.28,-.66),(-.46,-.42)]),.19-p[...,2],.02),(0,-.3,.2),.7),.02)
    x.add(custom(lambda p:smax(np.minimum(np.hypot(p[...,0],p[...,1]+.24)-.115,box((0,-.42,.2),(.055,.17,.2),.02)[0](p)),np.abs(p[...,2]-.19)-.03,.01),(0,-.3,.19),.35),'x'); return [s,g,x],(8,-20,0)
@sym
def s_check():
    u=T('gruen',.016); u.add(zug([(-.66,.02),(-.20,-.46),(.70,.56)],.20,.16,0,.07),'x'); return [u],(6,-14,0)
@sym
def s_crown():
    g=T('gold',.016); r=T('rot'); k=T('kristall'); v=T('violett')
    def f(p): a=np.arctan2(p[...,0],p[...,2]); l=np.hypot(p[...,0],p[...,2]); y=p[...,1]; t=np.abs(((a*5/(2*pi))%1)-.5)*2; top=-.02+.62*t**1.6; return smax(smax(np.abs(l-.62-.16*(y+.4))-.045,y-top,.03),-.46-y,.02)*.75
    g.add(custom(f,(0,.0,0),1.1),'x').add(reif((0,-.42,0),V(0,1,0),.64,.085,.7),'x',.02)
    for i in range(5): a=(i+.0)*2*pi/5; g.add(ell((np.sin(a)*.80,.66,np.cos(a)*.80),.085),'x',.02); (r if i%2==0 else k).add(ell((np.sin(a)*.68,-.18,np.cos(a)*.68),(.10,.13,.10)),'x',0)
    v.add(ell((0,-.05,0),(.54,.46,.54)),'x'); return [g,r,k,v],(14,0,0)
@sym
def s_kampf(): # gekreuzte Waffen: Runenschwert vorn, Axt dahinter
    b=T('stahl'); g=T('goldhell'); h=T('holz'); u=T('runen'); v=T('violett'); e=T('eisen')
    def dr(pr,w,z): R=rot(0,0,w*A); O=V(0,0,z); return custom(lambda p,f=pr[0],R=R,O=O:f((p-O)@R),tuple(R@pr[1]+O),pr[2])
    def klinge(p): x=np.abs(p[...,0]); y=p[...,1]; d=poly2(x,y,[(-.3,-.20),(.165,-.20),(.185,.72),(0,1.10),(-.3,1.10)]); return smax(smax(d,np.abs(p[...,2])-.085+x*.38,.01),np.minimum(.035-x,9)*0+p[...,2]-.3,.01)
    b.add(dr(custom(klinge,(0,.45,0),.75),-45,.16),'x'); u.add(dr(zug([(0,.02),(0,.34),(.06,.42),(0,.50),(0,.66)],.026,.05,.07,.01),-45,.16),'x')
    g.add(dr(platte([(-.40,-.14),(-.34,-.26),(.34,-.26),(.40,-.14),(.20,-.19),(-.20,-.19)],.10,.03,0,.04),-45,.16),'x',0).add(dr(ell((0,-.80,0),.125),-45,.16),'x',0).add(dr(platte([(x*.8,y*.8-.20) for x,y in stern(2,.2,.14,0)],.14,.02,0,.04),-45,.16),'x',0); v.add(dr(cap((0,-.28,0),(0,-.72,0),.075),-45,.16),'x')
    h.add(dr(cap((0,-.86,0),(0,.86,0),.07),45,-.14),'x'); g.add(dr(cap((0,-.92,0),(0,-.80,0),.10),45,-.14),'x',0); 
    for s_ in(1,): e.add(dr(platte([(.05,.78),(.24,.84),(.52,1.0),(.60,.62),(.50,.24),(.24,.40),(.05,.44)],.09,.02,0,.08),45,-.14),'x')
    g.add(dr(box((0,.61,0),(.115,.22,.13),.03),45,-.14),'x',0); return [b,g,h,u,v,e],(8,-14,0)
# ---------- Werkbank ----------
def himmel(): # eigenes Studio: dunkel, warmes Hauptlicht links oben, violette und türkise Streifen für die Kanten
    H,W=128,256; y=np.linspace(-1,1,H)[:,None]; x=np.linspace(-1,1,W)[None]; g=lambda a,b,s,t:np.exp(-((x-a)/s)**2-((y-b)/t)**2)[...,None]
    im=np.array([.10,.085,.17])*(1+.9*np.clip(y,-1,1))[...,None]*np.ones((H,W,1))+np.array([.40,.37,.46])*np.clip(y,0,1)[...,None]**2*.7+np.array([.62,.46,.34])*g(.5,.12,.34,.55)+np.array([.62,.46,.34])*.0
    for c,k,a,b,s,t in(((1,.90,.72),9,.34,.50,.13,.16),((1,.95,.85),3.2,.5,.82,.5,.10),((.60,.42,1),5,.86,.15,.06,.5),((.60,.42,1),5,.02,.20,.05,.5),((.35,.85,1),2.2,.66,-.15,.05,.35),((1,.55,.25),1.0,.5,-.62,.35,.14)): im=im+np.array(c)*k*g(a,b,s,t)
    o=bpy.data.images.new('h',W,H,float_buffer=True); o.pixels.foreach_set(np.concatenate([im,np.ones((H,W,1))],-1).astype('f4').ravel()); return o
def szene():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; e=n.new('ShaderNodeTexEnvironment'); e.image=himmel(); w.node_tree.links.new(e.outputs[0],n['Background'].inputs[0]); n['Background'].inputs[1].default_value=1.25
    l=bpy.data.lights.new('s','SUN'); l.energy=3.6; l.angle=.25; l.color=(1,.92,.80); o=bpy.data.objects.new('s',l); o.rotation_euler=Vector((.55,-.9,1.15)).to_track_quat('Z','Y').to_euler(); o.rotation_euler=Vector((-.55,-.9,1.15)).to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(o)
    sc.render.engine='CYCLES'; sc.cycles.samples=40; sc.cycles.use_denoising=True; sc.render.film_transparent=True; sc.view_settings.view_transform='Khronos PBR Neutral'; sc.render.image_settings.color_mode='RGBA'; return sc
def stoff(m):
    c,ro,me,coat,em,bu=M[m]; x=bpy.data.materials.new(m); x.use_nodes=True; n=x.node_tree.nodes; k=x.node_tree.links.new; B=n['Principled BSDF']; col=(*lin(hexc(c)),1); B.inputs['Roughness'].default_value=ro; B.inputs['Metallic'].default_value=me; B.inputs['Coat Weight'].default_value=coat; B.inputs['Coat Roughness'].default_value=.08
    a=n.new('ShaderNodeAmbientOcclusion'); a.inputs['Distance'].default_value=.22; mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(col[0]*.28,col[1]*.16,col[2]*.34,1); mx.inputs[7].default_value=col; k(a.outputs['AO'],mx.inputs[0]); k(mx.outputs[2],B.inputs['Base Color']) # warme, tiefe Fugen wie bei den Helden
    if em: B.inputs['Emission Color'].default_value=col; B.inputs['Emission Strength'].default_value=em
    if m in('haut','creme','knochen','papier'): B.inputs['Subsurface Weight'].default_value=.15; B.inputs['Subsurface Radius'].default_value=(.1,.05,.03)
    if bu:
        t=n.new('ShaderNodeTexNoise'); co=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.5,14,14) if m[:4]=='holz' else (6,6,6); k(co.outputs['Object'],mp.inputs[0]); k(mp.outputs[0],t.inputs['Vector']); t.inputs['Detail'].default_value=4; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.22*bu; b.inputs['Distance'].default_value=.05; k(t.outputs[0],b.inputs['Height']); k(b.outputs[0],B.inputs['Normal'])
    return x
def aufbau(sc,L,w):
    em=bpy.data.objects.new('e',None); sc.collection.objects.link(em); em.rotation_euler=(w[0]*A,w[2]*A,w[1]*A)
    for t in L:
        if not t.o: continue
        v,f=t.mesh(); me=bpy.data.meshes.new(t.n); me.from_pydata(np.c_[v[:,0],-v[:,2],v[:,1]].tolist(),[],f.tolist()); me.shade_smooth(); me.materials.append(stoff(t.n)); o=bpy.data.objects.new(t.n,me); sc.collection.objects.link(o); o.parent=em
        md=o.modifiers.new('g','SMOOTH'); md.factor=.5; md.iterations=3
def kamera(sc,bx,hy,W,H):
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=2*max(bx,hy); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=(0,-9,0); o.rotation_euler=(pi/2,0,0); sc.camera=o; sc.render.resolution_x=W; sc.render.resolution_y=H; return o
def haupt(out,namen):
    for n in namen:
        sc=szene(); L,w=SYMBOLE[n]()
        aufbau(sc,L,w); bpy.context.view_layer.update()
        # Symbol füllt das Quadrat
        P=np.array([list(o.matrix_world@Vector(c)) for o in sc.objects if o.type=='MESH' for c in np.array(o.bound_box)]); V_=[]
        for o in sc.objects:
            if o.type=='MESH': a=np.empty(len(o.data.vertices)*3,'f4'); o.data.vertices.foreach_get('co',a); mw=np.array(o.matrix_world); V_.append(a.reshape(-1,3)@mw[:3,:3].T+mw[:3,3])
        V_=np.concatenate(V_); lo,hi=V_.min(0),V_.max(0); s=max(hi[0]-lo[0],hi[2]-lo[2])/2*1.03; c=kamera(sc,s,s,256,256); c.location=((lo[0]+hi[0])/2,-9,(lo[2]+hi[2])/2)
        sc.render.filepath=f'{out}/{n}.png'; bpy.ops.render.render(write_still=True); print(n,round(time.time()-t0,1),'s',flush=True)
if __name__=='__main__': haupt(sys.argv[1],sys.argv[2:])
