# Gnaw (Boss Gable Town): der Rattenkönig. Kugelrunder Schmarotzer mit riesigen Nagezähnen, Krone aus Gabeln und Kronkorken, geklauter Teppich als Mantel, zwei Leibwächter auf den Schultern, verknotete Schwänze, Käsezepter
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=V(.813,-.583,0); N=V(.583,.813,0); H=V(1.253,.941,0); SH=V(.570,1.430,0); EB=V(.928,1.174,0); E=V(.155,1.930,.330); ER=.078
def zot(q,o,b,L,w,d=.5):
    q=V(*q); o=nz(V(*o)); b=V(*b); b=nz(b-o*(b@o)+V(1e-4,0,0)); return tube([tuple(q-o*L*.1),tuple(q+o*L*.35+b*L*.12),tuple(q+o*L*.72+b*L*.08),tuple(q+o*L-b*L*.04)],[w*.7,w,w*.62,.006],8,(tuple(b),d))
# ---------- Leib ----------
s=T('fell','#6d6478',.0120,10000,True,.74,src='#5a5460',tau=.045)
s.add(ell((0,1.000,.040),(.600,.480,.500)),'body').add(ell((0,1.380,-.010),(.480,.290,.370)),'body',.14)
s.add(ell((0,1.930,.060),(.330,.310,.310)),'head',.05).add(tube([(0,1.880,.250),(0,1.820,.480),(0,1.800,.690),(0,1.805,.790)],[.235,.185,.125,.080],11),'head',.06).add(ell((.155,1.790,.330),(.160,.135,.170)),'head',.06)
s.add(tube([(.030,2.030,.385),(.140,2.085,.365),(.270,2.110,.230)],[.045,.064,.022],9),'head',.025).cut(ell(tuple(E+V(.006,0,.034)),(.092,.074,.078)),.014).add(lid(E,ER,1,.006,(-.50,1,-.02),.020),'head',.007).add(lid(E,ER,0,.044,None,.018),'head',.008)
s.add(ell((.400,2.180,-.040),(.215,.235,.050),rot(0,.30,-.25)),'head',.04)
s.add(cap(tuple(SH),tuple(EB),.190,.140),'arm*',.08).add(cap(tuple(EB),tuple(H-U*.09),.140,.120),'fore*',.05)
s.add(cap((.270,.600,.02),(.320,.330,.06),.215,.140),'leg*',.07).add(cap((.320,.330,.06),(.325,.150,.030),.125,.105),'shin*',.04)
for i in range(64):
    v=.75-(i+.5)/64*1.35; a=i*2.39996; k_=np.sqrt(max(0,1-v*v)); d=V(np.sin(a)*k_,v,np.cos(a)*k_)
    if d[2]>.45 and abs(d[0])<.62: continue
    q,g=s.auf((d[0]*.62,1.02+d[1]*.50,.04+d[2]*.52)); s.add(zot(tuple(q),(g[0]*.4,-1,g[2]*.4),tuple(g),.19,.062,.55),'body',.016)
for sd in (1,): # Backenbart
    for i in range(5): a=-.1+i*.36; s.add(zot((.285+.03*np.sin(a),1.930-.20*np.sin(a),.120-.03*i),(.8,-.2-.6*np.sin(a),-.15),(.3,.1,1),.19,.055),'head',.012)
b=T('bauch','#cdbba8',.0120,2000,True,.72,src='#b8a8a0',tau=.04); b.add(ell((0,.985,.150),(.450,.400,.420)),'body',0)
ro=T('haut','#e8a0a4',.0090,8000,True,.42,src='#e0a0a8',tau=.03)
ro.add(ell((.408,2.185,-.012),(.158,.178,.040),rot(0,.30,-.25)),'head',0).cut(ell((.560,2.330,-.01),(.060,.052,.08)),.014)
ro.add(ell((0,1.825,.835),(.082,.070,.062)),'head',0).add(ell((.045,1.800,.820),(.045,.040,.045)),'head',.02).cut(ell((.032,1.825,.895),(.014,.018,.02)),.006)
faust(ro,None,tuple(H),U,N,1.05)
ro.add(ell((.335,.075,.100),(.105,.070,.190)),'shin*',0)
for i,x in enumerate((-.085,0,.085)): ro.add(tube([(.335+x*.7,.085,.200),(.335+x*1.3,.085,.300),(.335+x*1.6,.045,.395-.02*abs(i-1))],[.050,.044,.034],7),'shin*',.016)
kr=T('krallen','#3a3040',.0070,700,True,.25,src='#2a2430')
for i,x in enumerate((-.085,0,.085)): kr.add(tube([(.335+x*1.6,.060,.400),(.335+x*1.7,.050,.450),(.335+x*1.75,.015,.490)],[.026,.020,.004],6),'shin*',0)
# ---------- Gesicht ----------
mu=T('mund','#5a1626',.0090,500,True,.4,src='#2a1016'); mu.add(ell((0,1.700,.560),(.105,.060,.150)),'head',0); s.add(tube([(0,1.655,.300),(0,1.640,.480),(0,1.650,.620)],[.130,.085,.050],9),'head',.03)
z=T('zahn','#f2d876',.0070,900,True,.24,src='#fff0c0')
z.add(tube([(.048,1.740,.765),(.050,1.640,.800),(.048,1.520,.785)],[.044,.046,.030],9,((0,.2,1),.42)),'head',0).add(tube([(.030,1.670,.620),(.031,1.725,.640)],[.022,.014],4,((0,0,1),.6)),'head',0)
T('auge','#ffe6c0',.0052,800,True,.05,0,.5,src='#ff3a3a').add(ell(tuple(E),ER),'head')
bt=T('barthaar','#f0e6e0',.0062,700,True,.5,src='#e8e0e4')
for i in range(3): bt.add(tube([(.105,1.800-.022*i,.730-.03*i),(.270,1.820-.050*i,.740-.02*i),(.420,1.790-.085*i,.680)],[.010,.009,.004],11),'head',0)
br=T('braue','#2c2432',.0075,400,True,.8,src='#2a2430')
for i in range(3): br.add(zot((.100+.075*i,2.095+.022*i,.390-.050*i),(.8,.55,-.1),(0,.3,1),.13,.034),'head',.008)
# ---------- Krone aus Gabeln, Kronkorken ----------
go=T('gold','#eda52a',.0075,5200,False,.22,1,src='#ffc83a'); si=T('silber','#b6bccc',.0070,5200,False,.22,1,src='#8a90a0'); KC=V(.020,2.215,.030); KN=nz(V(.10,1,-.16)); u0=nz(np.cross(KN,V(0,0,1))); v0=np.cross(u0,KN); v0=v0 if v0[2]>0 else -v0
go.add(custom(lambda p:(lambda y,l:smax(np.abs(l-.250-.10*y)-.016,np.abs(y)-.055,.012))((p-KC)@KN,ln((p-KC)-((p-KC)@KN)[...,None]*KN)),tuple(KC),.34),'head',0)
for y_,r_ in ((-.055,.244),(.055,.256)): go.add(reif(tuple(KC+KN*y_),KN,r_,.018),'head',.004)
for i in range(7): # Gabeln als Zacken, eine verbogen
    a=i*2*pi/7; d=v0*np.cos(a)+u0*np.sin(a); t_=nz(np.cross(KN,d)); q=KC+KN*.050+d*.262; o=nz(KN+d*(.22 if i!=5 else .95)); L=.30 if i%7 else .36
    si.add(tube([tuple(q-o*.04),tuple(q+o*L*.35)],[.022,.020],4,(tuple(d),.7)),'head',0).add(tube([tuple(q+o*L*.33-t_*.060),tuple(q+o*L*.31),tuple(q+o*L*.33+t_*.060)],[.022,.030,.022],8,(tuple(d),.6)),'head',.008)
    for x in (-.060,-.020,.020,.060): si.add(tube([tuple(q+o*L*.33+t_*x),tuple(q+o*L*.66+t_*x),tuple(q+o*L*1.0+t_*x*1.06)],[.0155,.0135,.004],7,(tuple(d),.8)),'head',.004)
ro2=T('korken','#d8304a',.0070,1200,False,.35,.4,src='#ff3a4a'); gn=T('stein','#3ee08a',.0070,600,False,.1,0,.5,src='#4ae08a')
for i in range(5): a=(i-2)*.78; d=v0*np.cos(a)+u0*np.sin(a); q=KC+d*.272; (ro2 if i%2 else gn).add(ell(tuple(q),(.046,.050,.046)),'head',0) if i%2==0 else ro2.add(zahnrad(tuple(q),tuple(d),.050,.016,12,.35,.0,.5),'head',0)
# ---------- Teppichmantel ----------
um=T('umhang','#8a2440',.0110,4200,False,.82,src='#8a2a4a',tau=.07)
def tuch(lo,hi,sa=0):
    def f(p):
        y=p[...,1]; x=p[...,0]; u=np.clip((1.55-y)/1.45,0,1.05); z0=-.395-.26*u**1.1+(.020+.050*u)*np.cos(x*12+np.sin(y*3))*(.3+u)+.10*(np.abs(x)/.7)**2; w=.420+.36*u; e=np.abs(p[...,2]-z0)-.020-sa*.007; r_=.090+.05*np.abs(((x*5)%1)-.5)*(1 if not sa else 0)
        d=smax(smax(e,np.abs(x)-w,.014),np.maximum(r_-y,y-1.60),.014)
        if sa: d=smax(d,-np.minimum(w-.060-np.abs(x),y-.155),.006)
        else: d=smax(d,-(ln((p-V(-.38,.62,0))*V(1,.8,0))-.070),.01)
        return d*.7
    return custom(lambda p:np.maximum(f(p),np.maximum(lo-p[...,1],p[...,1]-hi)),(0,.85,-.45),1.2)
um.add(tuch(.700,2),'cape',0).add(tuch(-1,.705),'cape2',.004); ug=T('borte','#e8b04a',.0105,2600,False,.6,src='#ffc85a',tau=.05); ug.add(tuch(.700,2,1),'cape',0).add(tuch(-1,.705,1),'cape2',.004)
for i in range(15): x=(i-7)*.103; ug.add(tube([(x,.100,-.640+.10*(x/.7)**2),(x*1.02,.035,-.660+.10*(x/.7)**2),(x*1.03,-.005,-.650+.10*(x/.7)**2)],[.018,.026,.014],6),'cape2',0)
pz=T('pelz','#f4ead8',.0110,5200,False,.82,src='#f4ecdc',tau=.05)
for i in range(20): # Hermelinkragen
    a=i*2*pi/20; d=V(np.sin(a),0,np.cos(a)); fr=max(0,d[2]); q=V(d[0]*.420,1.600-.10*fr,d[2]*.350-.01); pz.add(zot(tuple(q),tuple(d*.75+V(0,-.9,0)),tuple(d+V(0,.5,0)),.26,.085,.55),'body',.012)
pz.add(tube([(np.sin(a)*.370,1.640-.06*max(0,np.cos(a)),np.cos(a)*.300-.01) for a in np.linspace(0,2*pi,25)],[.085]*25,40),'body',.02)
sw=T('tupfen','#221a2a',.0080,500,False,.8,src='#1a1420')
for i in range(7): a=(i-3)*.62; d=V(np.sin(a),0,np.cos(a)); sw.add(zot((d[0]*.505,1.530-.07*max(0,d[2]),d[2]*.440),tuple(d*.35+V(0,-1,0)),tuple(d),.085,.022,.7),'body',0)
# Kette mit Käse-Orden
q=V(0,1.240,.520); go.add(tube([(.330,1.480,.330),(.200,1.360,.450),(0,1.315,.510),(-.200,1.360,.450),(-.330,1.480,.330)],[.020]*5,24),'body',0)
ka=T('kaese','#ffc62e',.0085,3000,False,.42,src='#ffd23a')
def kaese(c,g,ax,u,LO): # Käsestück: Keil mit Löchern
    v=np.cross(ax,u)
    def f(p):
        q=(p-V(*c))/g; X,Y,Z=q@u,q@ax,q@v; d=smax(smax(np.abs(Y)-.100,poly2(X,Z,[(-.15,-.14),(.19,0),(-.15,.14)]),.018),-9+0*X,.01)
        for lx,ly,lz,r in LO: d=smax(d,-(np.sqrt((X-lx)**2+(Y-ly)**2+(Z-lz)**2)-r),.010)
        return d*g
    return custom(f,c,.34*g)
ka.add(kaese(tuple(q),.62,V(0,0,1),V(0,-1,0),((-.07,.10,.05,.040),(.04,.10,-.01,.034),(-.09,.10,-.07,.028))),'body',0)
# ---------- zwei Leibwächter ----------
gf=T('wachfell','#8a8498',.0085,3600,False,.72,src='#7a7480',tau=.03); gh=T('wachhaut','#f0a8ac',.0070,1500,False,.4,src='#e0a0a8'); ga=T('wachauge','#1a101c',.0055,300,False,.08,src='#120c14'); he=T('helm','#d8d2c8',.0070,1300,False,.35,src='#e8e0d0')
for sd in (1,-1):
    c=V(sd*.560,1.720,.040); gf.add(ell(tuple(c),(.150,.160,.160)),'body').add(ell(tuple(c+V(0,.165,.090)),(.115,.105,.115)),'body',.03).add(tube([tuple(c+V(0,.155,.160)),tuple(c+V(0,.135,.270))],[.080,.036],5),'body',.02)
    gh.add(ell(tuple(c+V(0,.140,.295)),(.028,.025,.022)),'body',0)
    for s2 in (1,-1):
        gh.add(ell(tuple(c+V(s2*.115,.250,.060)),(.062,.066,.022),rot(0,s2*.3,0)),'body',0).add(ell(tuple(c+V(s2*.075,-.020,.155)),(.030,.026,.030)),'body',0); ga.add(ell(tuple(c+V(s2*.050,.195,.185)),(.020,.024,.014)),'body',0); gf.add(tube([tuple(c+V(s2*.020,.215,.195)),tuple(c+V(s2*.085,.245,.160))],[.014,.016],4),'body',.004)
    z.add(box(tuple(c+V(0,.095,.265)),(.014,.024,.007),.004),'body',0)
    if sd>0: he.add(schale(c+V(0,.235,.080),(.120,.115,.120),.012,nz(V(0,1,.05)),.0),'body',0); go.add(tube([tuple(c+V(.0,.345,.080)),tuple(c+V(0,.395,.075))],[.026,.016],3),'body',0) # Eierbecher als Helm
    else: si.add(reif(tuple(c+V(-.030,.060,.160)),V(0,0,1),.040,.012),'body',0); ro2.add(tube([tuple(c+V(np.sin(a)*.118,.275+.02*np.cos(a),.085+np.cos(a)*.118)) for a in np.linspace(0,2*pi,13)],[.022]*13,20),'body',0) # Stirnband
    gh.add(tube([tuple(c+V(0,-.08,-.140)),tuple(c+V(sd*.120,-.120,-.200)),tuple(c+V(sd*.200,-.230,-.160)),tuple(c+V(sd*.190,-.340,-.110))],[.026,.022,.018,.008],11),'body',0)
# ---------- verknotete Schwänze ----------
for i,(x0,x1,ph) in enumerate(((0,.42,0),(-.10,-.30,1.6),(.10,.10,3.1))):
    P=[(x0,.560-.02*i,-.420),(x0*.3+.05*np.cos(ph),.380,-.720),(.10*np.sin(ph),.270+.05*np.cos(ph),-.900),(-.08*np.cos(ph+1),.290-.07*np.sin(ph),-1.010),(x1*.5,.200,-1.140),(x1,.100+.05*i,-1.300-.04*i),(x1*1.25,.170+.04*i,-1.400)]; gh.add(tube(P,[.085-.016*i,.070-.012*i,.056-.006*i,.050,.044,.032,.010],26,None,.10,9),'hip',0)
ro2.add(tube([(np.sin(a)*.125,.285+np.cos(a)*.125,-.955+.03*np.sin(a)) for a in np.linspace(0,2*pi,17)],[.030]*17,24),'hip',0).add(ell((.090,.430,-.955),(.090,.050,.030),rot(0,0,.5)),'hip',.01).add(ell((-.090,.430,-.955),(.090,.050,.030),rot(0,0,-.5)),'hip',.01)
le=T('leder','#5a3420',.0095,900,False,.6,src='#4a2c1a'); le.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.585,(p[...,2]-.045)/.495)-1)*.5-.024,np.abs(p[...,1]-.735)-.048,.014),(0,.735,.04),.66),'body',0); si.add(ell((0,.745,.545),(.100,.082,.030)),'body',0); gn.add(ell((0,.745,.570),(.040,.036,.018)),'body',0)
# ---------- Käsezepter ----------
W0=V(-1.253,.941,4.02); UW=V(-.813,-.583,0); NW=V(-.583,.813,0); w3=lambda n,u,z_:tuple(W0+NW*n+UW*u+V(0,0,z_))
ho=T('stiel','#7a4a28',.0085,1400,False,.6,src='#6a4426'); ho.add(tube([w3(0,0,-.50),w3(.012,.01,0),w3(-.012,-.01,.55),w3(0,0,1.28)],[.044,.040,.042,.048],20),'wep',0)
for z_ in (-.48,-.24,.24,1.16): go.add(reif(w3(0,0,z_),V(0,0,1),.046,.020),'wep',0)
go.add(ell(w3(0,0,-.56),(.070,.070,.070)),'wep',0); si.add(tube([w3(0,-.190,1.40),w3(0,-.10,1.27),w3(0,.10,1.27),w3(0,.190,1.40)],[.036,.046,.046,.036],13),'wep',0)
for x in (-.190,-.064,.064,.190): si.add(tube([w3(0,x,1.34),w3(0,x*1.05,1.62),w3(0,x*1.02,1.90)],[.036,.031,.006],12),'wep',.01)
ka.add(kaese(w3(0,0,1.640),1.55,NW,V(0,0,-1),((-.05,.10,.06,.042),(.07,.10,-.015,.036),(-.09,.10,-.07,.030),(-.03,-.10,-.05,.044),(.05,-.10,.03,.030),(-.15,.03,.02,.040))),'wep',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('fell','wachfell'): c=lay(c,(1-q)*.4,(.64,.58,.72)); c=lay(c,q*.2,(1.2,1.16,1.14)); c=lay(c,blob(p,tuple(E),(.13,.11,.12))*(n=='fell')*.55,(.50,.44,.55)); c=lay(c,np.clip((z_-.50)/.2,0,1)*(y>1.6)*.35,(1.25,1.15,1.15))
    elif n=='bauch': c=lay(c,(1-q)*.4,(.78,.66,.66))
    elif n in('haut','wachhaut'): c=lay(c,(1-q)*.3,(.80,.58,.66))
    elif n=='zahn': c=lay(c,np.clip((1.70-y)/.15,0,1)*.4,(1.1,1.12,1.3))
    elif n=='umhang': m_=((np.abs(((p[:,0:1]/.28)%1)-.5)+np.abs(((y/.34)%1)-.5))<.20)&(z_<-.2); c=np.where(m_,np.array([.24,.10,.34]),c); m_=((np.abs(((p[:,0:1]/.28)%1)-.5)+np.abs(((y/.34)%1)-.5))<.10)&(z_<-.2); c=np.where(m_,np.array([.93,.66,.24]),c)
    elif n=='silber': c=lay(c,np.clip(-up,0,1)*.35,(.6,.6,.85))
    return c
auge=lambda p:augen(p,E,ER,'#e8304a',(-.10,-.12,1),.16,'#fff0c8')
OFFEN={'fell','bauch','umhang'}
STOFF=dict(fell='haar',bauch='haar',haut='haut',krallen='horn',mund='haut',zahn='horn',barthaar='haar',braue='haar',gold='gold',silber='eisen',korken='eisen',stein='glut',umhang='stoff',borte='stoff',pelz='haar',tupfen='haar',kaese='glatt',wachfell='haar',wachhaut='haut',wachauge='glatt',helm='glatt',leder='leder',stiel='holz')
DICHTE=dict(auge=1.5,mund=.5)
wichtig=lambda p:(p[:,1]>1.62)&(p[:,1]<2.20)&(np.abs(p[:,0])<.36)&(p[:,2]>.15)&(p[:,2]<1)
SCHATTEN=(.16,.13,.24)
