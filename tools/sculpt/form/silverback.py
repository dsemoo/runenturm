# Silverback (Zwischenboss Beast Enclosure): ausgebrochener Gorillakönig. Silberner Sattelrücken, gewaltige Arme mit gesprengten Handschellen, Federschmuck, Knochenkette, zerbeultes Vorhängeschloss als Trophäe, Banane hinterm Gürtel
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=V(.811,-.585,0); N=V(.585,.811,0); H=V(1.640,.750,0); SH=V(.690,1.430,0); EB=V(1.194,1.069,0); E=V(.118,1.900,.395); ER=.058
def zot(q,o,b,L,w,d=.5):
    q=V(*q); o=nz(V(*o)); b=V(*b); b=nz(b-o*(b@o)+V(1e-4,0,0)); return tube([tuple(q-o*L*.1),tuple(q+o*L*.35+b*L*.12),tuple(q+o*L*.72+b*L*.08),tuple(q+o*L-b*L*.04)],[w*.7,w,w*.62,.006],8,(tuple(b),d))
# ---------- Fell-Leib ----------
s=T('fell','#3d3850',.0130,8500,True,.78,src='#3a3444',tau=.05)
s.add(ell((0,1.020,-.040),(.560,.470,.430)),'body').add(ell((0,1.330,-.060),(.640,.380,.430)),'body',.12).add(ell((0,1.640,-.060),(.330,.200,.280)),'body',.08)
s.add(ell((0,1.930,-.030),(.330,.330,.340)),'head',.06).add(tube([(0,2.110,.110),(0,2.215,-.050),(0,2.190,-.230),(0,2.030,-.350)],[.130,.165,.180,.140],10),'head',.06) # Scheitelkamm
s.add(ell((.690,1.450,-.020),(.290,.290,.300)),'arm*',.10).add(cap(tuple(SH+U*.10),tuple(EB),.235,.200),'arm*',.08).add(cap(tuple(EB),tuple(EB+U*.32),.215,.235),'fore*',.06).add(cap(tuple(EB+U*.30),tuple(H-U*.06),.235,.170),'fore*',.05)
s.add(ell((0,.640,-.020),(.440,.200,.350)),'hip',.06).add(cap((.300,.640,0),(.390,.340,.040),.225,.175),'leg*',.06).add(cap((.390,.340,.040),(.395,.170,.020),.172,.150),'shin*',.04)
# ---------- Haut: Gesicht, Brust, Hände, Füße ----------
h=T('haut','#8d7186',.0105,8500,True,.46,src='#8a6a5a',tau=.035)
h.add(ell((0,1.900,.170),(.245,.235,.190)),'head').add(ell((0,1.765,.330),(.225,.150,.150)),'head',.05).add(ell((.085,1.745,.400),(.115,.110,.100)),'head',.04)
h.add(tube([(.0,1.985,.405),(.110,2.025,.415),(.235,1.995,.310)],[.050,.066,.040],9),'head',.035) # Augenwulst
h.add(tube([(0,1.950,.400),(0,1.860,.455)],[.045,.062],4),'head',.03).add(ell((.062,1.845,.455),(.060,.048,.046)),'head',.025).cut(ell((.060,1.838,.505),(.026,.022,.030)),.008)
h.cut(ell(tuple(E+V(.004,0,.030)),(.068,.054,.058)),.012).add(lid(E,ER,1,.008,(-.50,1,-.02),.016),'head',.006).add(lid(E,ER,0,.032,None,.015),'head',.006)
h.cut(tube([(0,1.700,.505),(.110,1.705,.480),(.195,1.745,.400)],[.018]*3,10),.012) # Maulspalte
h.add(ell((.325,1.900,-.010),(.055,.095,.075)),'head',.02).cut(ell((.358,1.900,.020),(.025,.055,.045)),.014)
for sg in (1,): h.add(ell((.215,1.310,.300),(.235,.170,.110),rot(0,.25,-.10)),'body',.03).add(ell((.120,1.060,.335),(.145,.090,.070)),'body',.06).add(ell((.115,.915,.325),(.135,.085,.070)),'body',.06)
h.add(ell((0,1.110,.270),(.330,.390,.135)),'body',.09)
faust(h,None,tuple(H),U,N,1.50)
h.add(ell((.395,.095,.100),(.165,.095,.250)),'shin*',0)
for i,x in enumerate((-.110,-.035,.040,.110)): h.add(ell((.395+x,.070,.325-.030*i*(i>1)),(.046,.052,.085)),'shin*',.018)
h.add(tube([(.260,.090,.140),(.200,.075,.230),(.205,.065,.310)],[.062,.055,.042],7),'shin*',.02)
# ---------- Zottelhaar ----------
f1=T('zotteln','#4b4562',.0110,9000,False,.80,src='#4a4458',tau=.05); f2=T('silber','#cfd6e6',.0110,8500,False,.72,src='#c8ccd8',tau=.05)
for i in range(110):
    v=1-(i+.5)/110*1.55; a=i*2.39996; k_=np.sqrt(max(0,1-v*v)); d=V(np.sin(a)*k_,v,np.cos(a)*k_); q=V(0,1.230,-.050)+d*V(.600,.470,.405)
    if d[2]>.35 and abs(d[0])<.80: continue
    if q[1]>1.62 and q[2]>-.1: continue
    q,d=s.auf(q,.012); hint=d[2]<.05 and q[1]>.90; (f2 if hint else f1).add(zot(tuple(q),(d[0]*.45,-1,-.18),tuple(d),.27+.05*np.sin(i*3.),.080),'body',.008)
for sd in (1,-1):
    L='LR'[sd<0]; u=V(sd*U[0],U[1],0); n_=V(sd*N[0],N[1],0)
    for k in range(3): # Oberarm und Unterarm, in Reihen nach unten fallend
        for j in range(8): a=j*pi/4+k*.4; d=n_*np.cos(a)+V(0,0,1)*np.sin(a); q=V(sd*SH[0],SH[1],0)+u*(.02+.18*k)+d*(.265-.025*k); (f2 if k==0 and d[1]>.3 else f1).add(zot(tuple(q),tuple(u+d*.22+V(0,-.2,0)),tuple(d),.27,.085),'arm'+L,.008)
    for j in range(9): a=j*2*pi/9; d=n_*np.cos(a)+V(0,0,1)*np.sin(a); f1.add(zot(tuple(V(sd*EB[0],EB[1],0)+u*.06+d*.205),tuple(u+d*.30),tuple(d),.28,.082),'fore'+L,.008)
    for i in range(6): a=-.2+i*.36; (f1 if i%2 else f2).add(zot((sd*(.285+.02*np.sin(a)),1.930-.20*np.sin(a),.190-.05*i*.5),(sd*.7,-.25-.6*np.sin(a),.05),(sd*.4,.1,1),.17,.052),'head',.008)
    for j in range(7): a=j*2*pi/7; d=V(np.sin(a),0,np.cos(a)); f1.add(zot(tuple(V(sd*.390,.330,.035)+d*.155),tuple(V(0,-1,0)+d*.28),tuple(d),.19,.062),'shin'+L,.008)
for i in range(9): x=(i-4)*.055; f1.add(zot((x,2.170+.10*np.cos(x*4)-.04,.170-.9*x*x),(x*1.6,1.,-.85),(0,.3,1),.20,.050),'head',.01)
# ---------- Gebiss, Augen ----------
mu=T('mund','#4a1424',.0095,250,True,.45,src='#2a1016'); mu.add(ell((0,1.700,.420),(.170,.032,.075)),'head',0); z=T('zahn','#fff4da',.0070,1100,False,.2,src='#fff6e0')
for sd in (1,-1): z.add(tube([(sd*.115,1.690,.480),(sd*.122,1.760,.505),(sd*.116,1.815,.498)],[.034,.027,.005],7),'head',0).add(tube([(sd*.165,1.735,.435),(sd*.172,1.680,.455),(sd*.168,1.640,.448)],[.022,.018,.004],6),'head',0); z.add(box((sd*.028,1.708,.492),(.020,.024,.012),.007),'head',0).add(box((sd*.072,1.706,.488),(.018,.022,.012),.007),'head',0)
T('auge','#ffe6b0',.0046,700,True,.05,0,.45,src='#ffa01c').add(ell(tuple(E),ER),'head')
# ---------- Federschmuck, Halskette, Schloss ----------
le=T('leder','#7c4a26',.0095,2600,False,.58,src='#8a4a24'); go=T('gold','#eda52a',.0085,2000,False,.22,1,src='#ffd86a'); fe=[T('feder','#ff5a2e',.0100,1400,False,.6,src='#ff6a1c'),T('feder2','#22b8c8',.0100,1100,False,.6,src='#4ad0ff'),T('feder3','#ffc830',.0100,900,False,.6,src='#ffc83a')]
def reifen(p): q=p-V(0,2.090,-.020); R=rot(.20,0,0); q=q@R; l=np.hypot(q[...,0]/.325,q[...,2]/.345); return smax(np.abs(l-1)*.33-.022,np.abs(q[...,1])-.036,.012)
le.add(custom(reifen,(0,2.09,-.02),.42),'head',0); z.add(ell((0,2.045,.330),(.062,.070,.040)),'head',0).add(ell((0,1.985,.338),(.036,.030,.026)),'head',.01); mu.add(ell((.024,2.050,.366),(.014,.018,.012)),'head',0)
for i,(x,L,k_) in enumerate(((-.16,.34,1),(-.08,.44,0),(.0,.50,2),(.08,.44,0),(.16,.34,1))): q=V(x*1.35,2.110,.300-1.3*x*x); o=nz(V(x*3.0,1,-.28)); fe[k_].add(tube([tuple(q-o*.03),tuple(q+o*L*.35),tuple(q+o*L*.72-V(0,0,.03)),tuple(q+o*L-V(0,.01,.08))],[.022,.050,.052,.006],10,((0,.45,1),.26),.16,2,(0,.45,1)),'head',0)
KP=[(np.sin(a)*.470,1.600-.215*np.cos(a)**2+.02,-.02+np.cos(a)*(.445+.030*abs(np.sin(2*a)))) for a in np.linspace(-1.9,1.9,21)]; le.add(tube(KP,[.020]*21,40),'body',0)
for i in (3,5,7,9,11,13,15,17): q=V(*KP[i]); o=nz(q*V(1,0,1)); z.add(tube([tuple(q+V(0,.01,0)),tuple(q+V(0,-.075,0)+o*.035),tuple(q+V(0,-.155,0)+o*.015)],[.036,.028,.005],7),'body',0); go.add(ell(tuple(V(*KP[i+1])),.027),'body',0)
q=V(0,1.165,.455); ei=T('eisen','#6d7186',.0095,5200,False,.36,1,src='#5a5464'); ei.add(box(tuple(q),(.088,.078,.036),.022),'body',0).add(tube([tuple(q+V(-.055,.060,0)),tuple(q+V(-.060,.150,0)),tuple(q+V(0,.200,0)),tuple(q+V(.060,.150,0)),tuple(q+V(.060,.115,0))],[.019]*5,15),'body',0); go.add(ell(tuple(q+V(0,.012,.036)),(.030,.030,.014)),'body',0).add(box(tuple(q+V(0,-.022,.038)),(.010,.026,.008),.004),'body',0)
# gesprengte Handschellen mit Kette
for sd in (1,-1):
    L='fore'+'LR'[sd<0]; u=V(sd*U[0],U[1],0); n_=V(sd*N[0],N[1],0); c=V(sd*EB[0],EB[1],0)+u*.375
    ei.add(custom(lambda p,c=c,u=u:(lambda y,l:smax(np.abs(l-.262)-.028,np.abs(y)-.085,.014))((p-c)@u,ln((p-c)-((p-c)@u)[...,None]*u)),tuple(c),.33),L,0)
    for g in (-.075,.075): go.add(reif(tuple(c+u*g),u,.280,.018),L,0)
    for j in range(6): a=j*pi/3+.3; d=n_*np.cos(a)+V(0,0,1)*np.sin(a); ei.add(tube([tuple(c+d*.280),tuple(c+d*.330),tuple(c+d*.395)],[.048,.034,.004],6),L,0)
    k0=c-n_*.300
    for k in range(4): o=V(0,0,1) if k%2 else u; q=k0+V(0,-.055-.088*k,.0); ei.add(custom(lambda p,q=q,o=o:np.sqrt((np.hypot((p-q)@nz(np.cross(o,V(0,1,0))),np.maximum(np.abs((p-q)[...,1])-.024,0))-.036)**2+((p-q)@o)**2)-.015,tuple(q),.085),L,0)
# Gürtel mit Banane
le.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.545,(p[...,2]+.03)/.440)-1)*.48-.026,np.abs(p[...,1]-.735)-.058,.014),(0,.735,-.03),.62),'body',0); z.add(ell((0,.740,.425),(.090,.078,.045)),'body',0); mu.add(ell((.032,.752,.462),(.020,.024,.014)),'body',0).add(ell((-.032,.752,.462),(.020,.024,.014)),'body',0)
bn=T('banane','#ffd52e',.0090,700,False,.4,src='#ffd23a'); bn.add(tube([(.330,.620,.330),(.420,.700,.330),(.450,.840,.270),(.420,.960,.210)],[.014,.052,.055,.014],12),'body',0); bn.add(tube([(.370,.640,.350),(.300,.730,.390),(.300,.850,.370),(.350,.950,.300)],[.014,.050,.052,.014],12),'body',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='fell': c=lay(c,(1-q)*.35,(.66,.60,.72)); k_=np.clip((-.02-z_)/.18,0,1)*np.clip((y-.95)/.15,0,1)*(y<1.75)*np.clip((.75-x)/.2,0,1); c=c*(1-k_*.8)+np.array([.66,.70,.80])*k_*.8
    elif n=='haut': c=lay(c,(1-q)*.35,(.64,.55,.64)); c=lay(c,blob(p,(.05,1.76,.44),(.17,.11,.12))*.55,(1.28,1.12,1.05)); c=lay(c,blob(p,tuple(E),(.10,.085,.09))*.6,(.45,.40,.50)); c=lay(c,blob(p,(.215,1.33,.40),(.20,.14,.10))*.35,(1.22,1.12,1.08)); c=lay(c,np.clip((np.abs(p[:,0:1])-1.60)/.15,0,1)*.45,(.62,.58,.66))
    elif n=='zotteln': c=lay(c,(1-q)*.40,(.60,.55,.70))
    elif n=='silber': c=lay(c,(1-q)*.40,(.62,.64,.82))
    elif n in('feder','feder2','feder3'): c=lay(c,np.clip((y-2.52)/.06,0,1)*.8,(.25,.20,.30))
    elif n=='eisen': r_=np.clip(np.sin(x*21+y*15)*np.sin(z_*19+y*11)*3-1.8,0,1); c=c*(1-r_*.6)+np.array([.50,.27,.16])*r_*.6
    elif n=='banane': c=lay(c,np.clip((.66-y)/.03,0,1)+np.clip((y-.945)/.02,0,1)*.9,(.35,.28,.30))
    return c
auge=lambda p:augen(p,E,ER,'#ff8c10',(-.06,-.10,1),.20,'#fff2d0')
OFFEN={'fell','haut','zotteln','silber'}
STOFF=dict(fell='haar',haut='haut',zotteln='haar',silber='haar',mund='haut',zahn='horn',leder='leder',gold='gold',feder='haar',feder2='haar',feder3='haar',eisen='eisen',banane='glatt')
DICHTE=dict(auge=1.7,mund=.4)
wichtig=lambda p:(p[:,1]>1.58)&(p[:,1]<2.10)&(np.abs(p[:,0])<.32)&(p[:,2]>.20)
SCHATTEN=(.14,.12,.24)
