# Pharaoh (Endboss Sonnengrab): der vergessene Gottkönig. Hohe, ausgezehrte Mumie, goldene Totenmaske mit Sprung, aus dem ein Geisterauge glüht, gestreiftes Kopftuch, Skarabäus mit Flügeln auf der Brust, Sonnenstab und Krummstab
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=V(.811,-.585,0); N=V(.585,.811,0); H=V(1.190,1.470,0); SH=V(.490,1.970,0); EB=V(.848,1.714,0); ES=V(-.135,2.415,.330); HQ=V(0,2.400,.060)
# ---------- Mumie ----------
bi=T('binde','#d9c49a',.0105,15000,False,.84,src='#f0e6cc',tau=.03)
bi.add(ell((0,1.760,.000),(.440,.290,.300)),'body').add(ell((0,1.460,.000),(.270,.280,.215)),'body',.12).add(cap((0,1.95,-.01),(0,2.150,.01),.120,.120),'body',.07)
bi.add(ell((0,2.400,.040),(.270,.300,.260)),'head').add(ell((0,2.200,.130),(.190,.130,.170)),'head',.06)
bi.add(ell((0,1.180,0),(.300,.190,.230)),'hip',.07).add(ell((0,1.235,0),(.340,.085,.262)),'hip',.03)
for sd in (1,-1):
    A,Fo,Le,Sh=(x+'LR'[sd<0] for x in ('arm','fore','leg','shin')); m=lambda q:tuple(V(*q)*V(sd,1,1))
    bi.add(ell(m((.480,1.960,0)),(.185,.175,.180)),A,.07).add(cap(m(SH),m(EB),.120,.095),A,.05).add(cap(m(EB),m(H-U*.08),.110,.085),Fo,.05).add(cap(m((.218,1.120,.01)),m((.306,.610,.03)),.160,.105),Le,.06).add(cap(m((.306,.610,.03)),m((.330,.160,0)),.110,.085),Sh,.05).add(ell(m((.335,.085,.110)),(.110,.085,.210)),Sh,.05)
# Wickelrillen schräg um Glieder und Leib
def wickel(a,b,r,bo,n,kipp):
    a,b=V(*a),V(*b); ax=nz(b-a)
    for i in range(n): t=(i+.5)/n; bi.groove(reif(tuple(a+(b-a)*t),nz(ax+V(0,0,kipp*(-1)**(i//2))+V(kipp*.4,0,0)),r(t),.001),.016,.014)
for sd in (1,-1):
    m=lambda q:V(*q)*V(sd,1,1); wickel(m(SH),m(EB),lambda t:.135-.030*t,'',4,.35); wickel(m(EB),m(H),lambda t:.118-.020*t,'',4,.35); wickel(m((.235,1.02,.01)),m((.306,.610,.03)),lambda t:.160-.04*t,'',5,.35); wickel(m((.306,.580,.03)),m((.330,.180,0)),lambda t:.118-.02*t,'',5,.35)
for i in range(4): bi.groove(custom(lambda p,y=1.340+.085*i,k=.18*(-1)**i:np.abs(p[...,1]-y-k*p[...,0])-.002,(0,1.45,0),.55),.016,.014)
faust(bi,None,tuple(H),U,N,1.02)
# lose Bindenenden
for P,bo in (([(.560,2.010,-.150),(.680,1.900,-.250),(.700,1.720,-.260),(.790,1.560,-.300)],'armL'),([(1.060,1.480,.080),(1.080,1.330,.120),(1.030,1.200,.090),(1.080,1.060,.110)],'foreL'),([(-1.050,1.490,-.070),(-1.090,1.340,-.110),(-1.040,1.190,-.100)],'foreR'),([(-.350,.520,.110),(-.430,.400,.150),(-.400,.270,.190),(-.460,.170,.180)],'shinR')): bi.add(tube(P,[.030,.050,.044,.010][:len(P)] if len(P)>3 else [.030,.046,.010],11,((.15,.1,1),.24)),bo,.01)
# ---------- Totenmaske ----------
go=T('gold','#f2ae30',.0080,17000,False,.18,1,src='#ffc84a',tau=.02); la=T('lapis','#2348b4',.0080,5200,False,.3,.15,src='#2a5ac0'); du=T('dunkel','#140c16',.0075,900,False,.5,src='#14202a'); gs=T('geist','#54ffe4',.0070,2200,False,.15,0,1,src='#4af0e0')
M=Ton('maske','#ffffff',.01,10,False)
M.add(ell((0,2.390,.110),(.290,.310,.265)),'head').add(ell((0,2.215,.190),(.185,.130,.175)),'head',.06).add(ell((.120,2.300,.235),(.110,.085,.110)),'head',.04).add(ell((-.120,2.300,.235),(.110,.085,.110)),'head',.04)
M.add(tube([(0,2.470,.360),(0,2.370,.425),(0,2.325,.435)],[.038,.044,.040],7),'head',.025).add(ell((.040,2.322,.405),(.034,.026,.030)),'head',.014).add(ell((-.040,2.322,.405),(.034,.026,.030)),'head',.014)
M.add(tube([(-.095,2.232,.365),(0,2.243,.392),(.095,2.232,.365)],[.016,.027,.016],7),'head',.016).add(tube([(-.070,2.198,.362),(0,2.190,.385),(.070,2.198,.362)],[.016,.027,.016],7),'head',.016)
for sd in (1,-1): M.add(tube([(sd*.040,2.475,.375),(sd*.140,2.520,.352),(sd*.240,2.490,.255)],[.026,.036,.018],9),'head',.02); M.cut(ell((sd*.140,2.415,.390),(.092,.052,.070),rot(0,sd*.3,sd*.10)),.012)
BR=[(-.330,2.660),(-.190,2.560),(-.215,2.475),(-.060,2.440),(-.050,2.390),(-.120,2.350),(-.060,2.290),(-.150,2.250),(-.130,2.170),(-.420,2.200),(-.420,2.660)] # ausgebrochenes Stück rechts
def mask(p): # dünne Schale, hinter dem Gesicht offen, rechte Gesichtshälfte herausgebrochen
    d=M.field(p); return smax(smax(smax(d,-(d+.034),.006),.105-p[...,2],.012),-smax(poly2(p[...,0],p[...,1],BR),.02-p[...,2],.01),.008)
def maskf(p): sh=p.shape; q=p.reshape(-1,1,1,3); return mask(q).reshape(sh[:-1])
go.add(custom(maskf,(0,2.370,.24),.42),'head',0)
# Gesicht dahinter: schwarze Höhle und Geisterauge
du.add(ell((-.140,2.410,.235),(.098,.080,.080)),'head').add(ell((.140,2.415,.265),(.090,.050,.070)),'head',0)
gs.add(ell(tuple(ES+V(0,0,-.055)),(.052,.056,.048)),'head').add(ell((.145,2.415,.318),(.050,.022,.024)),'head',0)
bi.add(tube([(-.040,2.500,.290),(-.150,2.500,.300),(-.260,2.440,.200)],[.030,.036,.024],9),'head',.02)
for P in ([(-.060,2.440,.395),(.010,2.480,.402),(.020,2.550,.375),(.070,2.600,.340)],[(-.060,2.290,.400),(.020,2.270,.420),(.050,2.215,.390)]): du.add(tube([tuple(V(x,y,z_+.004)) for x,y,z_ in P],[.010,.009,.007,.003][:len(P)] if len(P)>3 else [.010,.008,.003],11),'head',0)
# Lidstriche aus Lapis
la.add(tube([(.055,2.410,.385),(.140,2.462,.372),(.235,2.420,.290),(.305,2.400,.190)],[.010,.014,.015,.010],13),'head',0).add(tube([(.055,2.405,.385),(.140,2.368,.378),(.225,2.395,.310)],[.010,.013,.010],10),'head',0)
# Königsbart
go.add(tube([(0,2.125,.330),(0,2.000,.400),(0,1.870,.440),(0,1.800,.500)],[.044,.050,.058,.040],13,None,.14,7,(0,0,1),6),'head',.006); la.add(reif((0,2.100,.345),nz(V(0,-1,.5)),.046,.014),'head',0)
# ---------- Kopftuch (Nemes) ----------
ne=T('nemes','#f2ae30',.0105,9000,False,.3,.7,src='#ffc84a',tau=.02)
def kappe(p):
    q=(p-V(0,2.440,-.010))/V(.400,.385,.350); l=ln(q); return smax(smax(np.abs(l-1)*.34-.026,p[...,2]-.215+.35*(p[...,1]-2.40),.02),2.260-p[...,1],.02)
ne.add(custom(kappe,(0,2.480,-.03),.50),'head')
for sd in (1,-1): # seitliche Bahnen: oben breit, vorn über die Schultern
    ne.add(tube([(sd*.340,2.520,.060),(sd*.440,2.330,.060),(sd*.445,2.140,.110)],[.085,.140,.120],9,((sd*.55,.0,1),.36)),'head',.03).add(tube([(sd*.400,2.190,.110),(sd*.330,2.030,.235),(sd*.280,1.860,.310),(sd*.270,1.700,.320)],[.110,.100,.098,.100],11,((sd*.25,.1,1),.32)),'head',.03)
    go.add(box((sd*.270,1.655,.330),(.100,.026,.040),.016,rot(0,sd*.2,0)),'head',0)
ne.add(tube([(0,2.380,-.330),(0,2.150,-.400),(0,1.960,-.420)],[.150,.100,.070],9,((0,0,1),.7)),'head',.04)
go.add(tube([(-.345,2.480,.175),(-.240,2.620,.250),(0,2.690,.290),(.240,2.620,.250),(.345,2.480,.175)],[.040]*5,22),'head',0)
# Kobra und Geier, Kronenaufsatz mit Sonnenscheibe
go.add(tube([(.040,2.680,.310),(.045,2.800,.400),(.040,2.920,.350),(.040,2.990,.400),(.040,2.985,.460)],[.040,.052,.040,.040,.020],15),'head',.01).add(ell((.040,2.830,.395),(.082,.090,.028)),'head',.012); la.add(ell((.040,2.830,.424),(.034,.046,.014)),'head',0); gs.add(ell((.018,3.000,.430),(.012,.012,.012)),'head',0).add(ell((.062,3.000,.430),(.012,.012,.012)),'head',0)
go.add(reif((0,2.770,-.020),V(0,1,0),.240,.040),'head',0)
for i in range(7): a=(i-3)*.50; d=V(np.sin(a),0,np.cos(a)); q=V(0,2.780,-.020)+d*.235; 
for i in range(9):
    a=.65+i*(2*pi-1.3)/8; d=V(np.sin(a),0,np.cos(a)); q=V(0,2.770,-.020)+d*.235; (go if i%2==0 else la).add(tube([tuple(q),tuple(q+d*.030+V(0,.130,0)),tuple(q+d*.075+V(0,.270+.05*(i%2==0),0))],[.050,.060,.008],8,(tuple(d),.35)),'head',.006)
# ---------- Brustkragen, Skarabäus mit Flügeln ----------
for k,(r,y) in enumerate(((.300,1.965),(.370,1.930),(.440,1.880),(.500,1.815))):
    t=(go,la,go,T('karneol','#d4452e',.0080,2200,False,.35,.1,src='#c83a3a'))[k]; l0=(.130,.235,.315,.395)[k]; l1=l0+(.100,.075,.075,.090)[k]; t.add(custom(lambda p,l0=l0,l1=l1:(lambda l:smax(np.abs(p[...,1]-2.085+.62*np.maximum(l-.13,0)+.55*np.maximum(l-.36,0)-.010*np.sin((l-l0)/(l1-l0)*pi))-.024,np.maximum(l0-l,l-l1),.010)*.8)(np.hypot(p[...,0],p[...,2]/.74)),(0,1.95,0),.54),'body',0)
SC=V(0,1.630,.330)
la.add(ell(tuple(SC),(.085,.110,.060)),'body',0).add(ell(tuple(SC+V(0,.105,.005)),(.055,.040,.045)),'body',.01); gs.add(ell(tuple(SC+V(0,.175,.010)),(.050,.050,.034)),'body',0); go.add(reif(tuple(SC+V(0,.175,.006)),V(0,0,1),.056,.014),'body',0).add(tube([tuple(SC+V(0,.07,.058)),tuple(SC+V(0,-.10,.050))],[.009,.009],6),'body',0).add(tube([tuple(SC+V(-.080,.065,.030)),tuple(SC+V(0,.070,.058)),tuple(SC+V(.080,.065,.030))],[.010]*3,8),'body',0)
for sd in (1,-1):
    for j,(t,n,L0,y0) in enumerate(((go,6,.300,.06),(la,5,.190,.045))):
        for i in range(n): a=.18+i*.19; o=nz(V(sd*np.cos(a*.9),-.15+.0*i-np.sin(a-.2)*.75,0)); q=SC+V(sd*(.060+.02*i),y0-.026*i,.030+.016*j-.008*i); L=L0*(1-.07*i); t.add(tube([tuple(q),tuple(q+o*L*.55+V(0,.0,-.015)),tuple(q+o*L+V(0,0,-.070))],[.016,.032,.010],8,((0,0,1),.45)),'body',.003)
# ---------- Armreifen, Schurz ----------
for sd in (1,-1):
    A,Fo,Sh=(x+'LR'[sd<0] for x in ('arm','fore','shin')); m=lambda q:tuple(V(*q)*V(sd,1,1)); u=tuple(U*V(sd,1,1))
    for q,r,bo in ((SH+U*.24,.128,A),(EB+U*.14,.112,Fo),(EB+U*.27,.104,Fo)): go.add(reif(m(q),u,r+.008,.030),bo,0)
    la.add(custom(lambda p,c=V(*m(EB+U*.205)),u=V(*u):smax(np.abs(ln((p-c)-((p-c)@u)[...,None]*u)-.110)-.016,np.abs((p-c)@u)-.055,.008),m(EB+U*.205),.18),Fo,0)
    for y,r in ((.235,.100),(.330,.108)): go.add(reif(m((.325,y,.006)),V(sd*-.05,1,0),r+.010,.026),Sh,0)
    go.add(tube([m((.335,.030,-.08)),m((.335,.030,.14)),m((.335,.060,.330))],[.095,.105,.050],8,((0,1,0),.30)),Sh,0)
st=T('schurz','#f5ecd6',.0105,6500,False,.8,src='#f4ecd8',tau=.05)
def rock(p): y=p[...,1]; a=np.arctan2(p[...,0],p[...,2]); u=np.clip((1.270-y)/.62,0,1); r=np.hypot(p[...,0]/(.335+.115*u),p[...,2]/(.255+.100*u)); return smax(np.abs(r-1)*.30-.018+.012*np.cos(a*26)*u,np.maximum(y-1.270,.690+.05*np.cos(a)-y),.014)*.85
st.add(custom(rock,(0,.97,0),.62),'hip'); go.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.345,p[...,2]/.265)-1)*.30-.028,np.abs(p[...,1]-1.265)-.058,.014),(0,1.265,0),.42),'hip',0)
for x,t in ((0,la),(-.085,go),(.085,go)): t.add(tube([(x,1.240,.290),(x*1.1,.980,.365),(x*1.25,.560,.400)],[.052,.056,.064],12,((0,.1,1),.30)),'hip',0)
la.add(ell((0,1.265,.295),(.066,.050,.030)),'hip',0); gs.add(ell((0,.600,.425),(.040,.050,.018)),'hip',0)
for y in (.900,.760): go.add(reif((0,y,.392),V(0,0,1),.030,.011),'hip',0)
# ---------- Umhang ----------
um=T('umhang','#274a9e',.0110,3400,False,.72,src='#2a5ac0',tau=.07)
def tuch(lo,hi,sa=0):
    def g(p):
        y=p[...,1]; x=p[...,0]; u=np.clip((2.02-y)/1.85,0,1.05); z0=-.345-.27*u**1.2+(.022+.045*u)*np.cos(x*13+1.1*np.sin(y*2.2))*(.3+u)+.10*(np.abs(x)/.7)**2; w=.400+.35*u; e=np.abs(p[...,2]-z0)-.018-sa*.008; rag=.150+.10*(np.abs(((x*3.1+.2)%1)-.5)*2)*(1-sa)
        d=smax(smax(e,np.abs(x)-w,.014),np.maximum(rag-y,y-2.03),.014); return (smax(d,-np.minimum(w-.060-np.abs(x),9),.006) if sa else d)*.7
    return custom(lambda p:np.maximum(g(p),np.maximum(lo-p[...,1],p[...,1]-hi)),(0,1.1,-.48),1.4)
um.add(tuch(1.060,3),'cape',0).add(tuch(-1,1.065),'cape2',.004); go.add(tuch(1.060,3,1),'cape',0).add(tuch(-1,1.065,1),'cape2',.004)
# ---------- Sonnenstab ----------
W0=V(-1.190,1.470,4.02); UW=V(-.811,-.585,0); NW=V(-.585,.811,0); w3=lambda n,u,z_:tuple(W0+NW*n+UW*u+V(0,0,z_))
go.add(tube([w3(0,0,-.68),w3(0,0,.3),w3(0,0,1.30)],[.034,.036,.042],20),'wep',0)
for i in range(7): la.add(reif(w3(0,0,-.55+.27*i),V(0,0,1),.040,.024),'wep',0)
SZ=1.640; go.add(reif(w3(0,0,SZ),tuple(NW),.290,.050),'wep',0); so=T('sonne','#ffe06a',.0090,900,False,.15,0,.9,src='#ffe27a'); so.add(ell(w3(0,0,SZ),(.235,.235,.235)),'wep')
so.o[-1]; 
go.add(tube([w3(0,-.300,SZ+.36),w3(0,-.400,SZ+.05),w3(0,-.240,SZ-.27),w3(0,0,SZ-.33),w3(0,.240,SZ-.27),w3(0,.400,SZ+.05),w3(0,.300,SZ+.36)],[.006,.044,.066,.076,.066,.044,.006],28),'wep',0)
for i in range(7): a=(i-3)*.42; o=UW*np.sin(a)+V(0,0,np.cos(a)); c=V(*w3(0,0,SZ)); go.add(tube([tuple(c+o*.300),tuple(c+o*.390),tuple(c+o*(.560 if i%2 else .480))],[.050,.040,.005],7),'wep',.004)
for sd in (1,-1): go.add(tube([w3(sd*.04,0,1.28),w3(sd*.17,0,1.36),w3(sd*.24,0,1.50)],[.036,.046,.006],8),'wep',.006)
# ---------- Krummstab links ----------
W1=V(1.190,1.470,4.02); UL=V(.811,-.585,0); v3=lambda u,z_:tuple(W1+UL*u+V(0,0,z_)); P=[v3(0,-.34),v3(0,.10),v3(0,.50),v3(-.015,.66),v3(-.110,.78),v3(-.240,.75),v3(-.280,.62),v3(-.210,.53)]
go.add(tube(P,[.036,.036,.038,.040,.042,.040,.032,.014],30),'off',0)
for z_ in (-.28,-.12,.18,.32,.46): la.add(reif(v3(0,z_),V(0,0,1),.040,.022),'off',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='binde': c=lay(c,(1-q)*.45,(.68,.56,.50)); c=lay(c,np.clip((.9-y)/.9,0,1)*.35,(.80,.70,.62)); c=lay(c,blob(p,(-.14,2.41,.28),(.15,.13,.15))*.55,(.50,.62,.62)); c=lay(c,np.clip(np.sin(p[:,0:1]*13+y*7)*np.sin(z_*11-y*9)*2-.9,0,1)*.35,(.78,.68,.58))
    elif n=='nemes':
        f=np.where(z_>.0,y*1.0+x*.35,y*1.0+x*.20); k_=((f/.078)%1<.48); c=np.where(k_,np.array([.11,.22,.62]),c); c=lay(c,(1-q)*.35,(.62,.55,.72))
    elif n=='gold': c=lay(c,(1-q)*.3,(.78,.58,.50)); c=lay(c,q*.2,(1.05,1.15,1.4))
    elif n=='schurz': c=lay(c,(1-q)*.35,(.80,.72,.70)); c=lay(c,np.clip((.745-y)/.01,0,1)*.9,(.20,.38,.86)) 
    elif n=='umhang': k_=(np.abs(((y/.26)%1)-.5)<.05); c=np.where(k_&(no[:,2:3]<0),np.array([.90,.62,.22]),c); c=lay(c,np.clip((.9-y)/.8,0,1)*.4,(.62,.58,.82))
    return c
OFFEN={'binde','gold','nemes','schurz','umhang'}
STOFF=dict(binde='stoff',gold='gold',lapis='glatt',dunkel='glatt',geist='glut',nemes='stoff',karneol='glatt',schurz='stoff',umhang='stoff',sonne='glut')
DICHTE=dict(dunkel=.5)
wichtig=lambda p:(p[:,1]>2.10)&(p[:,1]<2.66)&(np.abs(p[:,0])<.34)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.18,.14,.20)
