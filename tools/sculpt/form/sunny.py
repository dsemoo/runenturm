# Sunny, der Löwenritter: flammende Mähne, Sonnenkrone, Sonnenpanzer, Umhang mit Goldsaum; Sonnenkolben 4 m davor
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); nz=lambda a:a/ln(a); H=V(.860,.627,0); hd=lambda u,n=0,z=0:tuple(H+U*u+N*n+V(0,0,z))
HC=V(0,1.400,.105); E=V(.100,1.450,.258); ER=.075
def zott(q,o,b,L,w,d=.55,sw=0):
    q=V(*q); o=nz(V(*o)); b=nz(V(*b)); t=nz(np.cross(o,b)); return tube([tuple(q-o*L*.12),tuple(q+o*L*.32+b*L*.07),tuple(q+o*L*.68+b*L*.05+t*sw*L*.5),tuple(q+o*L-b*L*.08+t*sw*L)],[w*.72,w,w*.70,.004],11,(tuple(b),d),.20,4,tuple(b))
# ---------- Fell ----------
f=T('fell','#ffb23e',.0060,7600,True,.58,src='#ffb84a',tau=.026)
f.add(ell((0,.840,0),(.290,.260,.205)),'body').add(ell((0,.560,0),(.235,.150,.195)),'hip',.07).add(ell((.380,.965,0),(.150,.140,.145),rot(0,0,-.6)),'arm*',.05)
f.add(cap((.380,.965,0),(.624,.795,0),.118,.096),'arm*',.05).add(ell((.505,.895,.040),(.100,.078,.080),rot(0,0,-.6)),'arm*',.03).add(cap((.624,.795,0),(.790,.680,0),.100,.088),'fore*',.04); faust(f,None,tuple(H),U,N,.90)
f.add(cap((.195,.450,0),(.232,.250,.010),.140,.102),'leg*',.06).add(cap((.232,.250,.010),(.246,.130,-.005),.100,.090),'shin*',.04).add(ell((.258,.066,.060),(.112,.068,.150),rot(.06,.10)),'shin*',.04)
for x,z in ((.172,.190),(.258,.214),(.340,.184)): f.add(ell((x,.056,z),(.050,.050,.062)),'shin*',.018)
f.add(ell(tuple(HC),(.210,.200,.190)),'head',.04).add(ell((.120,1.365,.200),(.085,.080,.090)),'head',.04).add(tube([(0,1.530,.235),(0,1.465,.305),(0,1.405,.365)],[.052,.056,.062],9),'head',.035)
f.cut(ell(tuple(E+V(.006,0,.048)),(.084,.074,.062)),.016).add(lid(E,ER,1,.026,(-.20,1,-.02)),'head',.009).add(lid(E,ER,0,.050),'head',.010)
f.add(ell((.235,1.580,.060),(.082,.082,.044),rot(0,.25,-.5)),'head',.025).cut(ell((.242,1.588,.110),(.050,.052,.034),rot(0,.25,-.5)),.012)
oh=T('ohr','#ff9a8a',.0052,250,True,.6,src='#ff9a8a'); oh.add(ell((.240,1.585,.072),(.056,.056,.022),rot(0,.25,-.5)),'head')
fs=T('schweif','#ffb23e',.0060,900,False,.58,src='#ffb84a'); fs.add(tube([(0,.460,-.190),(0,.395,-.330),(0,.345,-.450)],[.056,.050,.046],9),'tl').add(tube([(0,.345,-.450),(.010,.345,-.570),(.040,.395,-.705)],[.046,.043,.040],9),'tl2',.03).add(tube([(.040,.395,-.705),(.060,.510,-.785),(.085,.640,-.860)],[.040,.037,.034],9),'tl3',.03)
# ---------- Schnauze ----------
h=T('hell','#ffe9c2',.0052,1700,True,.60,src='#ffe8bc',tau=.02)
h.add(ell((.060,1.322,.310),(.082,.066,.082)),'head').add(ell((0,1.255,.275),(.078,.055,.080)),'head',.025).add(ell((.088,1.535,.262),(.050,.022,.026),rot(.2,.3,.16)),'head',0)
h.groove(tube([(0,1.375,.395),(0,1.315,.400),(0,1.290,.392)],[.001]*3,8),.014,.012).cut(tube([(0,1.276,.400),(.045,1.272,.385),(.090,1.285,.340),(.130,1.318,.280)],[.020,.021,.017,.005],12),.008)
for x,y in ((.072,1.338),(.100,1.318),(.070,1.308)): h.cut(ell((x,y,.386),(.006,.006,.010)),.004)
na=T('nase','#a8403a',.0042,500,True,.24,src='#8a3a34'); na.add(ell((0,1.392,.398),(.054,.034,.034)),'head').add(ell((0,1.366,.404),(.026,.024,.024)),'head',.014)
T('mund','#4a1420',.0055,300,True,.5,src='#4a1420').add(ell((0,1.283,.315),(.098,.032,.066)),'head')
z=T('zahn','#fff6e0',.0038,500,True,.22,src='#fff4dc'); z.add(tube([(.068,1.300,.378),(.070,1.262,.392),(.068,1.222,.384)],[.019,.015,.002],8),'head').add(tube([(.034,1.262,.368),(.034,1.285,.374),(.034,1.304,.372)],[.012,.010,.002],7),'head')
T('auge','#ffffff',.0026,700,True,.05).add(ell(tuple(E),ER),'head')
kr=T('kralle','#fff8e6',.0042,800,True,.25,src='#fff6e0')
for x,zz in ((.172,.190),(.258,.214),(.340,.184)): kr.add(tube([(x,.064,zz+.042),(x*1.01,.052,zz+.082),(x*1.02,.014,zz+.110)],[.024,.019,.003],7),'shin*',0)
for zz in (-.090,0,.090): kr.add(tube([hd(.030,-.125,zz),hd(.006,-.150,zz),hd(-.030,-.155,zz)],[.022,.018,.003],7),'fore*',0)
# ---------- Mähne: drei Ränge Flammensträhnen ----------
m1=T('maehne','#ff7a22',.0064,4600,True,.58,src='#ff9a8a',tau=.024); m2=T('maehnedunkel','#dc4c14',.0064,5200,True,.60,src='#c04a12',tau=.026)
m2.add(ell((0,1.395,-.030),(.270,.265,.160)),'head').add(ell((0,1.140,-.015),(.230,.140,.190)),'body',.04)
for t,r,n,hh,L,w,z_,bk in ((m2,.235,8,.5,.270,.086,-.060,-.55),(m2,.215,8,0,.255,.084,.010,-.28),(m1,.185,7,.5,.200,.072,.085,-.02)):
    for i in range(n+(hh==0)):
        a=(i+hh)*np.pi/n; o=V(np.sin(a),np.cos(a),0); t.add(zott((o[0]*r*1.06,1.405+o[1]*r,z_),(o[0]+.22*np.cos(a)*(a>.05),o[1]-.10,bk),tuple(o*.35+V(0,0,1)),L*(1.10-.20*(i%2)),w,sw=.26*(1 if i%2 else -.4)),'head',.012)
for t,y,rx,rz,n,hh,L,w in ((m2,1.060,.225,.175,7,.5,.215,.080),(m1,1.130,.180,.150,6,0,.225,.080)):
    for i in range(n+(hh==0)): a=(i+hh)*np.pi/n; o=V(np.sin(a),0,np.cos(a)); t.add(zott((o[0]*rx,y,o[2]*rz+.01),(o[0]*.80,-.85,o[2]*.80),tuple(o+V(0,.35,0)),L*(1.05-.14*(i%2))*(1-.38*max(0,o[2])**2),w,sw=.18*(-1)**i),'body',.012)
for r,n,hh,L,z_ in ((.190,7,.5,.235,-.130),(.110,5,0,.230,-.175),(.030,2,.5,.215,-.190)): # Hinterkopf
    for i in range(n+(hh==0)): a=(i+hh)*np.pi/n; o=V(np.sin(a),np.cos(a),0); m2.add(zott((o[0]*r,1.415+o[1]*r,z_),(o[0]*.8,o[1]*.8-.62,-.50),(o[0]*.3,.45,-1),L,.082,sw=.12),'head',.014)
qu=T('quaste','#dc4c14',.0060,900,False,.6,src='#c04a12')
for i in range(5): a=i*1.2566; o=V(np.cos(a),.0,np.sin(a)); qu.add(zott(tuple(V(.085,.635,-.860)+o*.030),(o[0]*.55+.15,1,o[2]*.55-.25),tuple(o),.300-.05*(i%2),.052,.7,.2),'tl3',.014)
# ---------- Rüstung ----------
g=T('gold','#ffcb34',.0058,8200,True,.24,1,src='#ffd23a',tau=.020)
g.add(custom(lambda p:smax(np.abs(ell((0,.855,.0),(.312,.250,.232))[0](p))-.015,np.maximum(p[...,1]-1.010,.690-p[...,1]),.014),(0,.86,0),.42),'body',0).groove(tube([(0,1.01,.24),(0,.86,.25),(0,.69,.22)],[.001]*3,10),.010,.010).groove(tube([(.010,.765,.240),(.120,.740,.215),(.230,.790,.130)],[.001]*3,10),.009,.010)
SO=V(0,.865,.252)
for i in range(12): a=i*np.pi/6; o=V(np.sin(a),np.cos(a),0); g.add(tube([tuple(SO+o*.055),tuple(SO+o*(.120 if i%2 else .150)+V(0,0,-.010-.03*abs(o[0])))],[.022,.003],7,((0,0,1),.7)),'body',0) if o[0]>-.01 else None
g.add(reif(tuple(SO+V(0,0,.012)),V(0,0,1),.062,.014),'body',.003)
PC=V(.395,1.010,0); PA=nz(V(.52,.855,0))
for k,(off,r0) in enumerate(((.0,.200),(-.055,.214))): g.add(custom(lambda p,k=k,c=PC+PA*off,r0=r0:smax(np.abs(ell(tuple(c),(r0,r0*.84,r0),rot(0,0,-.55))[0](p))-.013,np.maximum(.030+.045*k-(p-c)@PA,(.02-(p[...,0]-.215))),.010),tuple(PC+PA*off),.26),'arm*',0)
g.add(tube([tuple(PC+PA*.150),tuple(PC+PA*.235+V(.01,0,0)),tuple(PC+PA*.330+V(-.02,0,0))],[.042,.032,.003],10,((0,0,1),.8)),'arm*',.02)
for u,r in ((-.215,.112),(-.075,.106)): g.add(reif(hd(u),U,r,.022),'fore*',0)
g.add(ell((.238,.285,.090),(.074,.080,.040)),'shin*',0).add(reif((.246,.160,-.002),nz(V(.08,1,0)),.102,.022),'shin*',0)
g.add(ell((0,.500,.235),(.062,.058,.026)),'hip',0)
wl=T('weiss','#fbf5ea',.0060,4200,True,.55,src='#fff6e4'); wl.add(mansch(hd(-.145),U,N,.104,.096,.070,.014,12),'fore*',0)
def lappen(t,a,L,w,hh): o=V(np.sin(a),0,np.cos(a)); q=V(o[0]*.238,.500,o[2]*.200); t.add(tube([tuple(q),tuple(q+V(o[0]*.045,-L*.45,o[2]*.045)),tuple(q+V(o[0]*.070,-L*.78,o[2]*.070)),tuple(q+V(o[0]*.072,-L,o[2]*.072))],[w*.9,w,w*.78,.004],11,(tuple(o),.24)),'hip',.0)
for i in range(4): lappen(wl,i*np.pi/3.0,.300,.078,0)
for i in range(3): lappen(g,(i+.5)*np.pi/3.0,.265,.064,0)
le=T('leder','#8a4a1e',.0058,1000,True,.5,src='#8a4a1c'); le.add(ring(.500,.246,.212,.046,.020,0),'hip',0)
# Krone
CA=nz(V(0,1,-.14)); g.add(reif((0,1.560,.085),CA,.200,.026,.72),'head',0)
for a,L in ((0,.215),(.42,.150),(.84,.180),(1.30,.130),(1.75,.120)): o=V(np.sin(a),0,np.cos(a)); q=V(0,1.570,.085)+o*.202; q[1]+=.14*o[2]*.20; g.add(tube([tuple(q-V(0,.012,0)),tuple(q+V(0,L*.5,0)+o*L*.16),tuple(q+V(0,L,0)+o*L*.14)],[.034,.026,.003],9,(tuple(o),.5)),'head',.008)
gl=T('glut','#ff9a24',.0048,900,True,.18,0,1,src='#ff9a1a'); gl.add(ell(tuple(SO+V(0,0,.010)),(.054,.054,.026)),'body').add(ell((0,1.598,.294),(.026,.034,.018)),'head',0).add(ell((0,.500,.256),(.034,.032,.018)),'hip',0)
# ---------- Umhang ----------
def tuch(p,d): y=p[...,1]; t=np.clip((1.06-y)/.90,0,1); zz=-.235-.155*t-.030*t*np.cos(p[...,0]*21)+.35*np.clip(np.abs(p[...,0])-.10,0,1)**2; return np.abs(p[...,2]-zz)-d
def form_(p): y=p[...,1]; t=np.clip((1.06-y)/.90,0,1); return np.maximum(np.abs(p[...,0])-(.215+.215*t),np.maximum(y-1.060,.175+.045*np.abs(np.sin(p[...,0]*11))-y))
um=T('umhang','#fbf5ea',.0070,2600,True,.66,src='#ffffff',tau=.03)
um.add(custom(lambda p:smax(smax(form_(p),tuch(p,.013),.010),.600-p[...,1],0)*.85,(0,.84,-.30),.62),'cape',0).add(custom(lambda p:smax(smax(form_(p),tuch(p,.013),.010),p[...,1]-.615,0)*.85,(0,.40,-.34),.62),'cape2',.0)
us=T('saum','#ffcb34',.0060,2000,True,.35,.8,src='#ffd23a')
us.add(custom(lambda p:np.maximum(np.sqrt(np.maximum(np.abs(form_(p)+.022)-.010,0)**2+np.maximum(tuch(p,.0),0)**2)-.0175,.600-p[...,1])*.8,(0,.84,-.30),.62),'cape',0).add(custom(lambda p:np.maximum(np.sqrt(np.maximum(np.abs(form_(p)+.022)-.010,0)**2+np.maximum(tuch(p,.0),0)**2)-.0175,p[...,1]-.615)*.8,(0,.40,-.34),.62),'cape2',0)
# ---------- Sonnenkolben ----------
X,Y=-.860,.627; KZ=5.060
w1=T('schaft','#8a4a1e',.0058,900,False,.5,src='#8a4a1c'); w1.add(cap((X,Y,3.68),(X,Y,4.86),.040),'wep')
for k in range(9): w1.groove(reif((X,Y,3.84+k*.045),nz(V(.25,.1,1)),.041,.001),.008,.009)
w2=T('kolbengold','#ffcb34',.0062,4000,False,.22,1,src='#ffd23a'); w2.add(ell((X,Y,3.64),(.066,.066,.076)),'wep')
for zz,r,t in ((3.73,.044,.020),(4.28,.044,.020),(4.74,.050,.028),(4.81,.066,.026)): w2.add(reif((X,Y,zz),V(0,0,1),r,t),'wep',.006)
w2.add(ell((X,Y,KZ),(.205,.205,.205)),'wep',.02)
for ax in (V(0,0,1),V(1,0,0),V(0,1,0)): w2.add(reif((X,Y,KZ),ax,.212,.026,.6),'wep',.008)
w3=T('strahl','#ffa02a',.0060,2600,False,.18,0,.8,src='#ff9a1a')
RI=[V(0,0,1)]+[V(np.cos(a),np.sin(a),0) for a in np.arange(6)*np.pi/3+np.pi/6]+[nz(V(np.cos(a),np.sin(a),.95)) for a in np.arange(4)*np.pi/2+np.pi/4]
for i,o in enumerate(RI): L=.400 if i==0 else .240 if i<7 else .215; q=V(X,Y,KZ); w3.add(tube([tuple(q+o*.17),tuple(q+o*.235),tuple(q+o*(.20+L*.55)),tuple(q+o*(.19+L))],[.050,.064,.036,.003],11),'wep',0); w2.add(reif(tuple(q+o*.208),o,.062,.017),'wep',.006)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1)
    if n in('fell','schweif'): c=lay(c,q*.35,(1.05,1.18,1.45)); c=lay(c,(1-q)*.45,(.80,.55,.45)); c=lay(c,blob(p,(.100,1.46,.28),(.10,.08,.07))*.45,(.80,.58,.45)) if n=='fell' else c
    elif n in('maehne','maehnedunkel'): r=ln(p-V(0,1.395,0).astype(p.dtype))[:,None]; c=lay(c,np.clip((r-.27)/.20,0,1)*.65,(1.05,1.65,1.5)); c=lay(c,np.clip((.30-r)/.12,0,1)*.5,(.72,.50,.50))
    elif n=='quaste': c=lay(c,np.clip((y-.72)/.2,0,1)*.6,(1.1,1.7,1.5))
    elif n=='hell': c=lay(c,(1-q)*.35,(.90,.70,.62)); c=lay(c,blob(p,(.130,1.335,.300),(.045,.035,.05))*.4,(1.0,.68,.60))
    elif n in('gold','kolbengold','saum'): c=lay(c,np.clip(-up,0,1)*.55,(.80,.50,.38)); c=lay(c,np.clip(up,0,1)*.35,(1.0,1.14,1.8))
    elif n in('weiss','umhang'): c=lay(c,(1-q)*.35,(.80,.76,.92)); c=lay(c,np.clip((.50-y)/.35,0,1)*.30,(.98,.80,.62)) if n=='umhang' else c
    elif n=='strahl': c=lay(c,np.clip((ln(p-V(X,Y,KZ).astype(p.dtype))[:,None]-.28)/.2,0,1)*.7,(1.0,1.55,2.2))
    return c
auge=lambda p:augen(p,E,ER,'#f09418',(-.08,-.02,1),.36)
OFFEN={'fell','maehnedunkel','umhang'}
STOFF=dict(fell='haar',schweif='haar',hell='haar',maehne='haar',maehnedunkel='haar',quaste='haar',gold='gold',kolbengold='gold',saum='gold',weiss='stoff',umhang='stoff',leder='leder',schaft='holz',nase='glatt',zahn='horn',kralle='horn')
DICHTE=dict(auge=1.7,mund=.4,ohr=.5,umhang=.8,saum=.6,strahl=.7,kolbengold=.8)
wichtig=lambda p:(p[:,1]>1.20)&(p[:,1]<1.60)&(np.abs(p[:,0])<.22)&(p[:,2]>.15)&(p[:,2]<1)
SCHATTEN=(.34,.12,.14)
