# Ooze, der Schleimkönig (Boss Ebene 5): zerlaufender Schleimberg, aufgerissenes Maul, verschluckte Knochen, eingesunkene Krone
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.435,1.400,.715); ER=.225
# ---------- Schleim ----------
s=T('schleim','#5fd63c',.0165,9000,False,.16,src='#6fd84a',tau=.16)
s.add(ell((0,1.060,-.04),(.960,.820,.900)),'head').add(ell((0,.560,0),(1.180,.560,1.120)),'body',.22).add(ell((0,.160,0),(1.390,.210,1.330)),'body',.16)
s.add(ell((0,1.230,.380),(.800,.440,.560)),'head',.16)
for i,(a,r,h_,d) in enumerate(((.0,.25,.13,1.22),(.62,.30,.17,1.13),(1.22,.24,.13,1.20),(1.80,.31,.18,1.10),(2.45,.26,.14,1.14),(3.10,.31,.17,1.06),(3.72,.25,.14,1.14),(4.35,.32,.18,1.08),(4.98,.25,.13,1.20),(5.62,.30,.17,1.12))): s.add(ell((np.sin(a)*d,h_*.70,np.cos(a)*d),(r,h_,r)),'body',.10) # Pfützenrand
def lauf(a,y0,y1,w): # Tropfenbahn den Körper hinunter
    P=[]
    for t in (0,.35,.7,1.): y=y0+(y1-y0)*t; u=np.sqrt(max(0,1-((y-.95)/1.0)**2)) if y>.95 else 1.; r=(.955*u if y>.95 else .955+(.95-y)*.40); P.append((np.sin(a)*r,y,np.cos(a)*r*.95))
    s.add(tube(P,[w*.45,w*.70,w*.85,w*1.25],12),'body',.05)
for a,y0,y1,w in ((1.05,1.55,.62,.115),(1.62,1.35,.45,.100),(2.20,1.60,.75,.120),(2.85,1.45,.50,.110),(3.50,1.62,.70,.120),(4.15,1.40,.48,.105),(4.72,1.55,.66,.115),(5.28,1.35,.42,.100)): lauf(a,y0,y1,w)
# Arme: zwei Schleimpranken, die sich aufstützen
for sd in (1,-1):
    s.add(tube([(sd*.80,.900,.250),(sd*1.060,.760,.520),(sd*1.020,.420,.860),(sd*.960,.180,.980)],[.240,.215,.190,.215],14),'body',.10)
    for k,(dx,dz) in enumerate(((-.150,.150),(.010,.215),(.170,.150))): s.add(cap((sd*.960,.150,1.000),(sd*(.960+dx),.095,1.060+dz),.110,.085),'body',.05)
# Gesicht: Augenhöhlen, Brauenwulst, riesiges Maul mit Lippe
s.cut(ell(tuple(E+V(0,0,.10)),(.245,.215,.200)),.05).cut(ell(tuple(E*V(-1,1,1)+V(0,0,.10)),(.245,.215,.200)),.05)
mx=lambda y,z,r:tube([(-.660,1.060+y,.640+z),(-.400,.930+y,.890+z),(0,.870+y,.980+z),(.400,.930+y,.890+z),(.660,1.060+y,.640+z)],r,22)
s.add(mx(.170,.02,[.060,.110,.125,.110,.060]),'head',.06).add(mx(-.215,.06,[.060,.130,.150,.130,.060]),'head',.06).cut(mx(-.020,.10,[.060,.165,.190,.165,.060]),.05)
for sd in (1,-1): s.add(tube([(sd*.130,1.545,.945),(sd*.380,1.680,.905),(sd*.640,1.800,.690),(sd*.760,1.800,.520)],[.075,.120,.110,.040],14),'head',.05).add(tube([(sd*.200,1.225,.900),(sd*.440,1.185,.870),(sd*.660,1.270,.700)],[.035,.060,.040],11),'head',.05)
# Blasen, platzende Poren
for x,y,z_,r in ((-.62,1.700,.18,.110),(.70,1.560,-.30,.130),(.30,.620,1.060,.085),(-.95,.980,.20,.095),(.98,.820,-.45,.105),(-.30,1.560,-.62,.120),(-.72,.640,-.80,.110),(.16,1.720,.420,.060)): s.add(ell((x,y,z_),(r,r,r)),'head' if y>1.3 else 'body',.03)
for x,y,z_,r in ((-.66,.720,.800,.070),(.80,1.160,.38,.060),(.15,.420,1.170,.065),(-.52,1.250,-.80,.075)): s.groove(ell((x,y,z_),(r,r,r)),.030,.030)
T('mund','#173a12',.0180,500,False,.25,src='#14280e').add(mx(-.030,-.085,[.060,.175,.200,.175,.060]),'head')
zu=T('zunge','#ff5f86',.0125,800,False,.22,src='#ff6a8a'); zu.add(tube([(0,.760,.700),(0,.790,.930),(.02,.770,1.100),(.04,.660,1.215)],[.140,.170,.150,.060],14,((0,1,.25),.48)),'head').groove(tube([(0,.860,.80),(.01,.860,.98),(.03,.790,1.16)],[.001]*3,10),.030,.030)
# ---------- Zähne ----------
z=T('zahn','#fff4d6',.0095,1900,False,.24,src='#fff6e0'); OB=curve([(-.620,1.120,.745),(-.400,1.020,.965),(0,.970,1.055),(.400,1.020,.965),(.620,1.120,.745)],41); UN=curve([(-.560,.870,.860),(-.380,.770,1.040),(0,.720,1.125),(.380,.770,1.040),(.560,.870,.860)],41)
for k,L,w in ((4,.170,.052),(10,.245,.066),(16,.160,.054),(21,.130,.048),(26,.175,.056),(31,.255,.068),(37,.160,.050)): q=OB[k]; z.add(tube([tuple(q+V(0,.045,-.010)),tuple(q+V(0,-L*.45,.020)),tuple(q+V(0,-L,-.005))],[w,w*.86,.006],9),'head',.004)
for k,L,w in ((6,.150,.050),(13,.120,.046),(29,.135,.048),(35,.165,.052)): q=UN[k]; z.add(tube([tuple(q+V(0,-.050,-.010)),tuple(q+V(0,L*.5,.010)),tuple(q+V(0,L,-.015))],[w,w*.84,.006],9),'head',.004)
T('auge','#fff9df',.0095,1100,True,.05,src='#ffffff').add(ell(tuple(E),ER),'head')
# ---------- Verschluckte Knochen ----------
b=T('knochen','#eadfbe',.0120,2400,False,.5,src='#e8dcc0')
SQ=V(-.330,.440,1.130); SR=rot(.1,-.25,.30); b.add(ell(tuple(SQ),(.165,.150,.160),SR),'body').add(ell(tuple(SQ+V(.03,-.120,.045)),(.100,.070,.095)),'body',.05)
fw=nz(V(-.20,.12,1)); rt=nz(np.cross(V(0,1,0),fw))
for q in (1,-1): b.cut(ell(tuple(SQ+fw*.150+rt*.062*q+V(0,.005,0)),(.045,.050,.050)),.012)
b.cut(ell(tuple(SQ+fw*.165+V(0,-.070,0)),(.018,.026,.04)),.008)
def bein(a,c,r): a,c=V(*a),V(*c); d=nz(c-a); t=nz(np.cross(d,V(.3,1,.2))); b.add(cap(tuple(a),tuple(c),r),'body',0); [b.add(ell(tuple(p_+t*r*.95*q),(r*1.35,)*3),'body',.03) for p_ in (a,c) for q in (1,-1)]
bein((.700,1.020,-.640),(1.100,1.480,-.800),.050); bein((-.420,1.280,-.700),(-.700,1.700,-.960),.046)
# ---------- Krone, schief eingesunken ----------
g=T('gold','#f2ae34',.0115,3600,False,.22,1,src='#e0a83a',tau=.03); KC=V(.05,1.965,-.02); KN=nz(V(.10,1,-.06)); K1=nz(np.cross(KN,V(0,0,1))); K2=np.cross(K1,KN)
g.add(custom(lambda p:(lambda q,y:smax(np.abs(ln(q-y[...,None]*KN)-.400-.14*y)-.034,np.abs(y)-.095,.018))(p-KC,(p-KC)@KN),tuple(KC),.56),'head',0).add(reif(tuple(KC-KN*.085),KN,.392,.042),'head',.01).add(reif(tuple(KC+KN*.085),KN,.414,.034),'head',.01)
r_=T('rubin','#ff3c62',.0095,1300,False,.08,.1,.35,src='#ff4a6a')
for k in range(6):
    a=k*pi/3+.0; o=-K1*np.sin(a)+K2*np.cos(a); q=KC+o*.408+KN*.07; L=.36 if k%2==0 else .27; g.add(tube([tuple(q),tuple(q+o*.03+KN*L*.5),tuple(q+o*.06+KN*L)],[.125,.070,.020],12,(tuple(o),.42)),'head',.02); r_.add(ell(tuple(q+o*.06+KN*(L+.03)),(.055,.055,.055)),'head',0)
    a+=pi/6; o=-K1*np.sin(a)+K2*np.cos(a); r_.add(ell(tuple(KC+o*.440),(.050,.058,.050)),'head',0)
for a,L in ((.5,.20),(2.4,.24),(4.3,.19)): o=-K1*np.sin(a)+K2*np.cos(a); s.add(tube([tuple(KC+o*.36-KN*.22),tuple(KC+o*.46-KN*.06),tuple(KC+o*.455+KN*(L-.14))],[.14,.090,.050],10),'head',.06) # Schleim kriecht an der Krone hoch
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]
    if n=='schleim':
        c=lay(c,np.clip((.75-y)/.75,0,1)*.60,(.42,.74,.62)); c=lay(c,np.clip((y-1.2)/.7,0,1)*.45,(1.45,1.12,1.05)); c=lay(c,np.clip(-up,0,1)*.45,(.50,.78,.70))
        c=lay(c,blob(p,(.435,1.40,.80),(.30,.27,.2))*.45,(.50,.70,.55)); c=lay(c,blob(p,(0,.86,1.05),(.62,.24,.22),0)*.45,(.50,.66,.50))
        f=np.zeros_like(y)
        for q,r in (((-.62,1.70,.18),.13),((.70,1.56,-.30),.15),((.30,.62,1.06),.10),((-.95,.98,.20),.11),((.98,.82,-.45),.12),((-.30,1.56,-.62),.14),((-.72,.64,-.80),.13),((.16,1.72,.42),.08)): f=np.maximum(f,blob(p,q,(r,r,r),0))
        c=lay(c,np.clip(f*1.3,0,1)*.60,(1.7,1.18,1.3))
        rr=np.hypot(p[:,0:1],p[:,2:3]); c=lay(c,np.clip((rr-1.15)/.25,0,1)*.45,(1.5,1.15,1.2)) # dünner Rand leuchtet durch
    elif n=='knochen': c=lay(c,np.clip(-up,0,1)*.5,(.66,.74,.45)); c=lay(c,np.full_like(y,.25),(.85,1.02,.72)); c=lay(c,blob(p,tuple(SQ+fw*.15),(.13,.09,.10),0)*.55,(.40,.45,.35))
    elif n=='gold': c=lay(c,np.clip(-up,0,1)*.5,(.78,.50,.42)); c=lay(c,np.clip(up,0,1)*.35,(1.05,1.18,1.6)); c=lay(c,np.clip((2.0-y)/.12,0,1)*.35,(.70,.95,.55))
    elif n=='zahn': c=lay(c,blob(p,(0,1.10,1.0),(.8,.10,.4),0)*.5,(.82,.84,.50))
    elif n=='zunge': c=lay(c,np.clip((.95-p[:,2:3])/.25,0,1)*.6,(.55,.40,.55))
    return c
auge=lambda p:augen(p,E,ER,'#ffb81f',(-.16,-.10,1),.20,'#fffbe6',.55)
OFFEN=set()
STOFF=dict(schleim='glatt',zahn='horn',knochen='horn',gold='gold',zunge='glatt',mund='glatt')
DICHTE=dict(auge=1.4,mund=.4,zunge=.7)
wichtig=lambda p:(p[:,1]>.65)&(np.abs(p[:,0])<.85)&(p[:,2]>.55)
SCHATTEN=(.08,.22,.12)
