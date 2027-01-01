# Cinderback (Boss Volcano Maw): uralte Lavaschildkröte. Auf dem Panzer wächst ein kleiner Vulkan, zwischen den Basaltplatten glüht es, Obsidiansplitter am Rand, grimmiger Schnabel
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.215,1.155,1.650); ER=.082
# ---------- Haut ----------
h=T('haut','#8a5a4a',.0120,11000,True,.66,tau=.04)
h.add(tube([(0,.760,.820),(0,.850,1.060),(0,.980,1.290)],[.330,.290,.270],9),'body',.05).add(ell((0,1.030,1.480),(.300,.265,.320)),'head').add(ell((0,.960,1.720),(.215,.170,.200)),'head',.07).add(ell((.190,.945,1.520),(.150,.130,.200)),'head',.06)
h.add(tube([(.045,1.190,1.800),(.140,1.290,1.745),(.290,1.310,1.580),(.350,1.290,1.400)],[.045,.078,.070,.020],11),'head',.025) # schwere Brauen
for z_,y_,r_ in ((1.36,1.310,.055),(1.22,1.270,.062),(1.08,1.190,.066)): h.add(tube([(.0,y_-.03,z_+.04),(.0,y_+.04,z_-.02),(.0,y_+.075,z_-.09)],[r_*1.3,r_,.008],7),'head' if z_>1.2 else 'body',.025)
h.cut(ell(tuple(E+V(.02,0,.03)),(.088,.070,.082)),.016).add(lid(E,ER,1,.030,(-.70,1,-.02),.020),'head',.008).add(lid(E,ER,0,.040,None,.018),'head',.008)
h.add(tube([(0,.800,1.220),(0,.765,1.480),(0,.790,1.700)],[.200,.180,.110],9,((0,1,0),.62)),'jaw',.03)
for k in range(5): h.groove(reif((0,.760+.045*k,.930+.085*k),nz(V(0,.55,1)),.300-.008*k,.001),.018,.018)
for bn,zo,zf,zk in (('f*',.640,.800,.700),('b*',-.720,-.820,-.760)):
    h.add(cap((.560,.700,zo),(.790,.430,zk),.270,.215),bn,.05).add(cap((.790,.430,zk),(.830,.130,zf),.200,.185),bn,.06).add(ell((.835,.085,zf+.040),(.215,.110,.240)),bn,.05)
    for a in (-.65,-.1,.45): h.add(ell((.835+np.sin(a+.25)*.180,.075,zf+.04+np.cos(a+.25)*.200),(.085,.080,.090)),bn,.03)
h.add(tube([(0,.640,-1.120),(0,.580,-1.360),(0,.470,-1.560),(0,.450,-1.760)],[.190,.140,.085,.012],11),'tail',.04)
kr=T('kralle','#2e2430',.0090,1900,True,.24)
for bn,zf in (('f*',.800),('b*',-.820)):
    for a in (-.65,-.1,.45): o=V(np.sin(a+.25),0,np.cos(a+.25)); c=V(.835,.075,zf+.04)+o*.235; kr.add(tube([tuple(c),tuple(c+o*.085+V(0,.015,0)),tuple(c+o*.165+V(0,-.045,0))],[.056,.046,.004],7),bn,0)
# Steinschuppen an den Beinen
ba=T('basalt','#4a3b46',.0125,5200,True,.72,tau=.03)
for bn,zo,zk in (('f*',.640,.700),('b*',-.720,-.760)):
    for i,(t,a) in enumerate(((.15,.2),(.15,1.1),(.5,.0),(.5,.85),(.5,-.8),(.9,.35),(.9,-.5),(.9,1.15))): c=V(.560,.700,zo)*(1-t)+V(.820,.330,zk)*t; r=.265*(1-t)+.205*t; o=nz(V(.95*np.cos(a),.35*(1-t)+.05,np.sin(a)*(1 if zo>0 else -1))); ba.add(box(tuple(c+o*r*.95),(.045,.088-.012*(i%2),.095),.022,np.stack([o,nz(np.cross(o,V(1,0,.01) if abs(o[1])>.9 else np.cross(o,V(0,1,0)))),nz(np.cross(V(0,1,0),o))],1)@rot(.5*np.sin(i*2.3),0,0),.045),bn,.006)
# Schnabel aus Obsidian
sb=T('schnabel','#3a2c38',.0095,2600,True,.24)
sb.add(custom(lambda p:smax(smax((ln((p-V(0,.985,1.745))/V(.222,.190,.235))-1)*.185,.930-.10*np.clip((p[...,2]-1.72)/.22,0,1)**2-p[...,1]+.35*np.clip(.0,0,1),.016),1.690-p[...,2]+.30*np.maximum(0,p[...,1]-1.02),.02),(0,.97,1.80),.27),'head',0).add(tube([(0,1.000,1.960),(0,.900,1.995),(0,.800,1.965)],[.070,.052,.005],8),'head',.03)
sb.add(custom(lambda p:smax(smax((ln((p-V(0,.800,1.660))/V(.190,.095,.235))-1)*.09,p[...,1]-.835,.012),1.600-p[...,2],.02),(0,.80,1.72),.26),'jaw',0)
T('auge','#ffe7a8',.0056,800,True,.05,0,.55).add(ell(tuple(E),ER),'head')
mu=T('mund','#3a1016',.0110,250,True,.5); mu.add(ell((0,.880,1.560),(.165,.045,.190)),'head',0)
# ---------- Panzer ----------
PC=V(0,.800,-.130); PR=V(.980,.800,1.170)
kup=lambda p:(ln((p-PC)/PR)-1)*.80
g=T('glut','#ff7a1e',.0150,4200,False,.4,0,1.0); g.add(custom(lambda p:smax(kup(p)+.050,.790-p[...,1],.03),tuple(PC+V(0,.3,0)),1.20),'body',0)
SP=[(0,1.62,.42),(0,1.62,-.68)]
for n_,y,r in ((7,1.34,.80),(11,1.02,.97)):
    for i in range(n_): a=(i+.5*(n_==11))*2*pi/n_; SP.append((np.sin(a)*r*.98,y,-.13+np.cos(a)*r*1.19))
pl=T('panzer','#54424e',.0155,9500,False,.74)
def hoecker(p): # Platten wölben sich zur Mitte hin auf, Ringrillen wie Jahresringe
    d=np.stack([ln(p-V(*c)) for c in SP+[(0,1.66,-.13)]],-1); m=d.min(-1); return kup(p)-.050*np.clip(1-m/.30,0,1)**1.2+.010*np.cos(np.clip(m,0,.34)*58)*(m>.10)
pl.add(custom(lambda p:np.maximum(platten(SP+[(0,1.66,-.13)],hoecker,.030,.022,.040)(p),.800-p[...,1])*.8,tuple(PC+V(0,.35,0)),1.25),'body',0)
ra=T('rand','#6b5560',.0140,4200,False,.66)
for i in range(22): # wulstiger Rand aus Steinblöcken
    a=i*2*pi/22; o=V(np.sin(a)*1.020,0,np.cos(a)*1.215); ra.add(box((o[0],.770+.018*(-1)**i,-.13+o[2]),(.120,.085,.155),.045,rot(0,float(np.arctan2(o[0]/1.02**2,o[2]/1.215**2)),0),.03),'body',0)
ba.add(custom(lambda p:smax((ln((p-V(0,.640,-.10))/V(.850,.230,1.060))-1)*.23,p[...,1]-.740,.03),(0,.62,-.1),1.10),'body',.02)
# Vulkan
v_=T('vulkan','#3f3039',.0145,6500,False,.82); VC=V(0,1.560,-.150)
def kegel(p):
    q=p-VC; a=np.arctan2(q[...,0],q[...,2]); l=np.hypot(q[...,0],q[...,2]); y=q[...,1]; u=np.clip(y/.72,0,1); R=.560-.330*u**.62; R=R*(1+.055*np.cos(a*7+np.sin(y*7))+.030*np.cos(a*13+1)); return smax(smax((l-R)*.72,y-.700-.050*np.cos(a*5+.6),.03),-(ln((q-V(0,.80,0))/V(.190,.300,.190))-1)*.18,.02)
v_.add(custom(kegel,tuple(VC+V(0,.35,0)),.72),'body',0)
for a,y,r in ((.4,.13,.13),(1.5,.10,.15),(2.5,.14,.12),(3.6,.10,.15),(4.7,.12,.13),(5.6,.10,.14)): v_.add(box((np.sin(a)*.50,1.560+y,-.15+np.cos(a)*.50),(r,r*.8,r*.9),.03,rot(a,a*2,a*3),.05),'body',.02)
g.add(ell((0,2.170,-.150),(.185,.070,.185)),'body',0)
for a0,L in ((.35,.66),(2.2,.58),(4.3,.62),(5.35,.40)): # Lavaströme
    P_=[]
    for k in range(6): u=1-k/5*L; R=.560-.330*u**.62; a=a0+.16*np.sin(k*1.9+a0); P_.append((np.sin(a)*R*1.01,1.560+.72*u-.03*(k==0),-.150+np.cos(a)*R*1.01))
    g.add(tube(P_,[.080,.088,.072,.084,.074,.092],14),'body',.02)
# kleiner Ausguck aus Obsidiansplittern
ob=T('obsidian','#2b2236',.0100,2200,False,.14)
def splitter(c,d,L,r,bn='body'): c=V(*c); d=nz(V(*d)); ob.add(tube([tuple(c-d*.06),tuple(c+d*L*.55),tuple(c+d*L)],[r,r*.72,.004],7,(tuple(nz(np.cross(d,V(.3,.2,1)))),.55)),bn,0)
for i in range(9): a=i*2*pi/9+.35; splitter((np.sin(a)*.86,1.17,-.13+np.cos(a)*1.03),(np.sin(a),.95,np.cos(a)),.26+.07*np.sin(i*2.3),.085)
for zz,L in ((-1.20,.17),(-1.36,.14),(-1.52,.11)): splitter((0,.74-.17*(-1.15-zz),zz),(0,1,-.5),L,.050,'tail')
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=p[:,:1]; z_=p[:,2:3]
    if n=='haut': c=lay(c,(1-q)*.45,(.55,.42,.55)); c=lay(c,blob(p,tuple(E),(.14,.12,.12))*.7,(.40,.28,.40)); c=lay(c,np.clip((.30-y)/.3,0,1)*.5,(.55,.45,.60)); c=lay(c,blob(p,(0,1.22,1.6),(.14,.14,.25))*.5,(1.4,1.25,1.05)); c=lay(c,blob(p,(0,.78,1.25),(.25,.16,.4))*.5,(1.45,1.15,.85))
    elif n in('panzer','rand','basalt'): c=lay(c,q*.35,(1.35,1.22,1.18)); c=lay(c,(1-q)*.45,(.60,.45,.60)); g_=blob(p,(0,1.72,-.13),(.60,.35,.66),0)*.45; c=c*(1-g_)+np.array([.62,.26,.14])*g_
    elif n=='vulkan': f=np.clip((y-1.95)/.35,0,1); c=c*(1-f*.75)+np.array([.72,.25,.10])*f*.75; c=lay(c,(1-q)*.4,(.6,.5,.65))
    elif n=='glut': d_=noise3(p*9); c=c*(1-d_*.55)+np.array([1.,.72,.16])*d_*.55; f=(y<1.25)*(np.hypot(x,z_+.13)<1.2)*.25; c=lay(c,f,(.8,.45,.35))
    elif n in('schnabel','kralle','obsidian'): c=lay(c,q*.45,(1.7,1.35,1.5)); c=lay(c,(1-q)*.4,(.6,.5,.7))
    return c
def noise3(p): return np.clip(.5+.5*np.sin(p[:,:1]+1.7*np.sin(p[:,1:2]*.7))*np.sin(p[:,2:3]*.9+1.3*np.sin(p[:,:1]*.6)),0,1)
auge=lambda p:augen(p,E,ER,'#ff6a12',(.05,-.10,1),.20,'#ffe08a')
OFFEN={'haut','panzer'}
STOFF=dict(haut='haut',kralle='horn',basalt='stein',schnabel='horn',mund='haut',glut='glut',panzer='stein',rand='stein',vulkan='stein',obsidian='horn')
DICHTE=dict(auge=1.6,mund=.4,glut=.6)
wichtig=lambda p:(p[:,1]>.76)&(p[:,1]<1.40)&(np.abs(p[:,0])<.42)&(p[:,2]>1.28)
SCHATTEN=(.20,.08,.16)
