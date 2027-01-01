# Moneybags (Endboss Gable Town): der Bürgermeister der Rattenstadt ist ein fetter Kater. Weißer Perserkater im Frack, hoher Zylinder mit Goldmünzen, Monokel, Amtskette, praller Geldsack als Schlagwaffe, Gehstock mit Giftjuwel
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=V(.811,-.585,0); N=V(.585,.811,0); H=V(1.173,1.231,0); SH=V(.490,1.720,0); EB=V(.848,1.464,0); E=V(.150,2.160,.300); ER=.082
def zot(q,o,b,L,w,d=.5):
    q=V(*q); o=nz(V(*o)); b=V(*b); b=nz(b-o*(b@o)+V(1e-4,0,0)); return tube([tuple(q-o*L*.1),tuple(q+o*L*.35+b*L*.12),tuple(q+o*L*.72+b*L*.08),tuple(q+o*L-b*L*.04)],[w*.7,w,w*.62,.006],8,(tuple(b),d))
# ---------- Katerkopf ----------
s=T('fell','#efe3dc',.0105,11000,True,.72,src='#d8c0a8',tau=.035)
s.add(ell((0,2.130,.020),(.370,.310,.320)),'head').add(ell((.095,1.995,.305),(.125,.100,.105)),'head',.04).add(ell((.215,2.010,.190),(.185,.140,.160)),'head',.05).add(ell((0,1.905,.235),(.120,.075,.105)),'head',.04)
s.add(tube([(.020,2.170,.345),(0,2.080,.375)],[.050,.045],4),'head',.03)
s.add(tube([(.215,2.290,.03),(.365,2.400,.03),(.500,2.470,.02)],[.135,.105,.008],9,((.1,0,1),.42)),'head',.03).cut(tube([(.250,2.320,.090),(.370,2.400,.085),(.465,2.445,.065)],[.075,.060,.005],9,((.1,0,1),.5)),.014)
s.add(tube([(.035,2.245,.345),(.150,2.300,.335),(.285,2.345,.215)],[.040,.056,.018],9),'head',.025).cut(ell(tuple(E+V(.004,0,.036)),(.098,.080,.082)),.014).add(lid(E,ER,1,.010,(-.50,1,-.02),.020),'head',.007).add(lid(E,ER,0,.046,None,.018),'head',.008)
for i in range(8): # Plüschbacken
    a=-.35+i*.30; s.add(zot((.300+.055*np.sin(a),2.080-.200*np.sin(a),.120-.028*i),(.9*np.cos(a*.7)+.1,-.10-.65*np.sin(a),-.18),(.3,.1,1),.25,.070),'head',.012)
for i in range(6): a=.25+i*.36; s.add(zot((.215-.030*i,1.990-.018*i,.215+.02*i),(.35-.10*i,-1,.15),(.2,.1,1),.20,.055),'head',.012)
# Pfoten an den Füßen, Hände im Handschuh
ns=T('nase','#ff8f9c',.0070,500,True,.3,src='#ff9ab0'); ns.add(ell((0,2.060,.400),(.050,.034,.030)),'head').add(ell((0,2.035,.400),(.018,.026,.022)),'head',.012)
mu=T('mund','#5a1c30',.0080,500,True,.4,src='#2a1016'); mu.add(tube([(0,2.010,.405),(.030,1.965,.408),(.110,1.945,.385),(.210,1.975,.300),(.260,2.030,.230)],[.010,.011,.012,.012,.005],16),'head',0)
z=T('zahn','#fff8e6',.0062,500,False,.18,src='#fff6e0'); go=T('gold','#eda52a',.0078,10500,False,.2,1,src='#ffd86a')
z.add(tube([(.075,1.965,.400),(.080,1.910,.412),(.078,1.865,.402)],[.026,.019,.004],6),'head',0); go.add(tube([(-.075,1.965,.400),(-.080,1.910,.412),(-.078,1.865,.402)],[.026,.019,.004],6),'head',0)
T('auge','#e8ffb8',.0050,900,True,.05,0,.5,src='#8aff4a').add(ell(tuple(E),ER),'head')
bt=T('barthaar','#4a3a50',.0060,700,True,.5,src='#3a3040')
for i in range(3): bt.add(tube([(.150,2.010-.024*i,.385),(.330,2.050-.055*i,.400),(.500,2.045-.095*i,.330)],[.009,.008,.004],11),'head',0)
# ---------- Frack ----------
f=T('frack','#3a2b5c',.0120,9500,True,.55,src='#2a2438',tau=.045)
f.add(ell((0,1.220,.050),(.560,.440,.470)),'body').add(ell((0,1.600,-.010),(.465,.280,.340)),'body',.14)
f.add(ell((.490,1.720,0),(.205,.195,.205)),'arm*',.08).add(cap(tuple(SH),tuple(EB),.180,.145),'arm*',.05).add(cap(tuple(EB),tuple(EB+U*.235),.145,.160),'fore*',.05).add(reif(tuple(EB+U*.235),U,.145,.035),'fore*',.015)
f.add(ell((0,.930,.01),(.440,.200,.380)),'hip',.06)
ws=T('weste','#b8283e',.0100,3000,True,.5,src='#b02a3a',tau=.035); ws.add(custom(lambda p:smax((ln((p-V(0,1.220,.065))/V(.560,.450,.490))-1)*.48,np.abs(p[...,0])-.095-.190*np.clip((1.62-p[...,1])/.85,0,1.05),.03),(0,1.22,.07),.62),'body',0)
f.add(tube([(.110,1.690,.300),(.225,1.540,.430),(.300,1.330,.500),(.290,1.120,.505)],[.055,.090,.075,.020],12,((.35,.1,1),.35)),'body',.008).groove(tube([(.170,1.600,.44),(.300,1.560,.43)],[.001]*2,5),.014,.012)
for sg in (.12,.40): f.add(tube([(sg,.980,-.380+.3*sg*sg),(sg*1.25,.740,-.530+.3*sg*sg),(sg*1.30,.480,-.600+.3*sg*sg),(sg*1.15,.300,-.580+.3*sg*sg)],[.150,.165,.140,.030],13,((sg*.6,0,1),.24)),'hip',.03) # Frackschöße
ho=T('hose','#5d5878',.0110,2600,True,.7,src='#4a4458',tau=.045); ho.add(cap((.215,.900,.02),(.280,.500,.03),.215,.155),'leg*').add(cap((.280,.500,.03),(.295,.225,.010),.150,.140),'shin*',.05)
sc=T('schuh','#2a2036',.0090,1700,True,.14,src='#14101a'); sc.add(ell((.300,.120,.030),(.125,.110,.135)),'shin*').add(ell((.305,.095,.200),(.120,.080,.190)),'shin*',.05).add(ell((.305,.130,.330),(.070,.060,.070)),'shin*',.03)
ga=T('gamasche','#f6efe2',.0085,1300,True,.7,src='#ffffff'); ga.add(mansch((.298,.205,.015),nz(V(.02,-1,.05)),V(1,0,0),.140,.165,.075,.018,20),'shin*',0)
go.add(ell((.455,.215,.050),(.022,.022,.022)),'shinL',0).add(ell((-.455,.215,.050),(.022,.022,.022)),'shinR',0)
# Sanduhrstreifen der Hose, Lackkappe
for sd in (1,-1):
    L='LR'[sd<0]; go.add(box((sd*.305,.145,.395),(.056,.030,.014),.010),'shin'+L,0)
hs=T('handschuh','#fbf6ee',.0092,3600,True,.55,src='#ffffff'); faust(hs,None,tuple(H),U,N,1.10); hs.add(reif(tuple(H-U*.125),U,.105,.034),'fore*',.02)
for k in (-.05,0,.05): hs.groove(tube([tuple(H+N*.158+U*(-.05)+V(0,0,k)),tuple(H+N*.165+U*.04+V(0,0,k))],[.001]*2,4),.010,.009)
# ---------- Knöpfe, Kragen, Fliege, Amtskette ----------
for y_ in (1.430,1.270,1.110,.965): q,g=ws.auf((0,y_,.60)); go.add(zyl(tuple(q+g*.008),tuple(g),.040,.034,.016),'body',0)
hk=T('kragen','#fdf8f0',.0085,1700,False,.6,src='#ffffff'); hk.add(custom(lambda p:smax(smax(np.abs(np.hypot(p[...,0]/.255,(p[...,2]-.030)/.235)-1)*.24-.016,np.abs(p[...,1]-1.790-.04*np.clip(p[...,2],-.3,.3))-.085,.012),.035-np.hypot(p[...,0],np.minimum(p[...,2]-.05,0)),.01),(0,1.79,.03),.36),'body',0)
for sd in (1,-1): hk.add(tube([(sd*.035,1.780,.285),(sd*.130,1.710,.345),(sd*.170,1.650,.355)],[.055,.060,.010],6,((sd*.2,.3,1),.3)),'body',.006)
fl=T('fliege','#7b2fc4',.0085,1700,False,.45,src='#8a2ac8')
for sd in (1,-1): fl.add(tube([(sd*.020,1.735,.385),(sd*.110,1.755,.405),(sd*.205,1.765,.370)],[.036,.088,.096],8,((sd*.25,.1,1),.48)),'body',.008).groove(tube([(sd*.05,1.737,.440),(sd*.150,1.760,.450)],[.001]*2,5),.020,.014)
fl.add(ell((0,1.735,.405),(.045,.052,.040)),'body',.006)
KP=[V(np.sin(a)*(.400+.02*np.cos(a)),1.690-.230*max(0,np.cos(a))**1.5,.01+np.cos(a)*.515*(1 if np.cos(a)>0 else .68)) for a in np.linspace(-2.1,2.1,19)]
KP=[V(0,0,0)+min((h for h in (f.auf(q,.018)[0],ws.auf(q,.018)[0])),key=lambda h:-ln(h*V(1,0,1))) if q[2]>.0 else q for q in KP]
for i,q in enumerate(KP):
    if i<18: go.add(tube([tuple(q),tuple(KP[i+1])],[.018,.018],4),'body',0)
    d=nz(q*V(1,0,1)); go.add(zyl(tuple(q+d*.012),tuple(nz(d+V(0,.35,0))),.052,.048,.014),'body',0) if i%2 else go.add(ell(tuple(q),(.032,.032,.032)),'body',0)
q,g=ws.auf((0,1.345,.62)); q=q+g*.030; go.add(zahnrad(tuple(q),tuple(g),.118,.026,12,.22,0,.6),'body',0).add(reif(tuple(q+g*.022),tuple(g),.072,.014),'body',0); gn=T('gift','#86ff4c',.0080,2600,False,.08,0,.75,src='#8aff4a'); gn.add(ell(tuple(q+g*.024),(.058,.064,.032)),'body',0)
# Taschenuhrkette, Geldscheine in der Brusttasche
go.add(tube([(.030,1.110,.560),(.130,1.040,.545),(.240,1.090,.500),(.300,1.150,.480)],[.013]*4,14),'body',0)
gs=T('schein','#7fc27a',.0080,900,False,.7,src='#8ac88a')
for i in range(3): q,g=f.auf((.330+.045*i,1.600-.01*i,.36)); gs.add(box(tuple(q+V(0,.050+.012*i,.010)),(.050,.075,.007),.005,rot(-.25,.55,-.25+.18*i)),'body',0)
# ---------- Zylinder ----------
zy=T('zylinder','#2c2148',.0095,4200,False,.28,src='#1c1826'); HR=rot(-.10,0,-.13); HB=V(-.020,2.400,-.010); hw=lambda x,y,z_:tuple(HB+HR@V(x,y,z_)); HA=HR@V(0,1,0)
def zyf(p):
    q=(p-HB)@HR; l=np.hypot(q[...,0],q[...,2]); y=q[...,1]; r=.255+.055*np.clip(y/.62,0,1)**2; a=np.arctan2(q[...,0],q[...,2]); k_=smax(l-r,np.abs(y-.310)-.320,.03); kr_=smax(l-.440,np.abs(y-.030-.085*np.abs(np.sin(a))*np.clip(l/.44,0,1)**2)-.020,.014); return smin(k_,kr_,.03)
zy.add(custom(zyf,hw(0,.30,0),.60),'head',0)
fl.add(custom(lambda p:(lambda q:smax(np.abs(np.hypot(q[...,0],q[...,2])-.268)-.014,np.abs(q[...,1]-.115)-.060,.010))((p-HB)@HR),hw(0,.115,0),.36),'head',0)
go.add(reif(hw(0,.180,0),HA,.276,.014),'head',0).add(reif(hw(0,.050,0),HA,.274,.014),'head',0)
for i,(a,r) in enumerate(((.55,.085),(.95,.070),(.75,.062))): d=V(np.sin(a),0,np.cos(a)); go.add(zyl(tuple(HB+HR@(d*(.300+.02*i)+V(0,.130+.055*i,0))),tuple(HR@nz(d+V(0,.15,0))),r,r*.95,.014),'head',0)
[gs.add(box(hw(.225+.022*i,.245+.015*i,.205+.022*i),(.062,.135,.007),.005,HR@rot(0,.78,-.30+.20*i)),'head',0) for i in range(3)]
# Monokel
q=E+V(0,0,.052); go.add(reif(tuple(q),nz(V(.22,.02,1)),.104,.018),'head',0).add(tube([tuple(q+V(.100,-.030,-.02)),(.300,2.000,.270),(.330,1.820,.270),(.270,1.680,.340)],[.008]*4,16),'head',0)
# ---------- Mantelkragen und Umhang ----------
um=T('umhang','#5a1f8a',.0110,3000,False,.72,src='#4a1a6a',tau=.07)
def tuch(lo,hi,sa=0):
    def g(p):
        y=p[...,1]; x=p[...,0]; u=np.clip((1.85-y)/1.65,0,1.05); z0=-.385-.27*u**1.2+(.025+.045*u)*np.cos(x*12+1.1*np.sin(y*2.4))*(.3+u)+.10*(np.abs(x)/.7)**2; w=.400+.38*u; e=np.abs(p[...,2]-z0)-.019-sa*.007
        d=smax(smax(e,np.abs(x)-w,.014),np.maximum(.170-y,y-1.86),.014); return (smax(d,-np.minimum(w-.060-np.abs(x),y-.235),.006) if sa else d)*.7
    return custom(lambda p:np.maximum(g(p),np.maximum(lo-p[...,1],p[...,1]-hi)),(0,1.0,-.48),1.3)
um.add(tuch(.975,3),'cape',0).add(tuch(-1,.980),'cape2',.004); go.add(tuch(.975,3,1),'cape',0).add(tuch(-1,.980,1),'cape2',.004)
pz=T('pelz','#8b7fa0',.0115,3600,False,.82,src='#7a7488',tau=.05)
for i in range(17):
    a=.95+i*(2*pi-1.9)/16; d=V(np.sin(a),0,np.cos(a)); pz.add(zot((d[0]*.400,1.830-.05*max(0,d[2]),d[2]*.290-.02),tuple(d*.85+V(0,-.75,0)),tuple(d+V(0,.5,0)),.30,.098,.55),'body',.014)
# ---------- Geldsack in der linken Hand ----------
sk=T('sack','#c79a5c',.0110,3600,False,.85,src='#c8a060',tau=.05); C=H+V(.020,-.330,.0)
sk.add(ell(tuple(C),(.245,.235,.230)),'foreL').add(ell(tuple(C-V(0,.07,0)),(.270,.190,.250)),'foreL',.05).add(tube([tuple(C+V(0,.18,0)),tuple(C+V(0,.285,0)),tuple(C+V(0,.420,0)),tuple(C+V(0,.50,0))],[.130,.070,.085,.125],9),'foreL',.04)
for i in range(6): a=i*pi/3; sk.groove(tube([tuple(C+V(np.sin(a)*.06,.30,np.cos(a)*.06)),tuple(C+V(np.sin(a)*.16,.17,np.cos(a)*.16))],[.001]*2,5),.018,.016)
go.add(reif(tuple(C+V(0,.275,0)),V(0,1,0),.075,.022),'foreL',0)
mz=T('muenzzeichen','#4a2c1a',.0070,900,False,.8,src='#4a2c1a'); mz.add(tube([tuple(C+V(.075,.085,.232)),tuple(C+V(-.01,.110,.240)),tuple(C+V(-.065,.050,.248)),tuple(C+V(.0,.0,.256)),tuple(C+V(.065,-.055,.256)),tuple(C+V(.0,-.110,.250)),tuple(C+V(-.080,-.085,.244))],[.018]*7,20),'foreL',0).add(tube([tuple(C+V(0,.150,.222)),tuple(C+V(0,-.155,.236))],[.014,.014],7),'foreL',0)
for a,y_ in ((.3,.50),(1.9,.515),(3.3,.50),(4.6,.51),(5.5,.535)): go.add(zyl(tuple(C+V(np.sin(a)*.070,y_,np.cos(a)*.070)),tuple(nz(V(np.sin(a*3),.9,np.cos(a*2)))),.062,.058,.014),'foreL',0)
# ---------- Gehstock mit Giftjuwel ----------
W0=V(-1.173,1.231,4.02); UW=V(-.811,-.585,0); NW=V(-.585,.811,0); w3=lambda n,u,z_:tuple(W0+NW*n+UW*u+V(0,0,z_))
st=T('stock','#2e2344',.0078,1300,False,.22,src='#1c1826'); st.add(tube([w3(0,0,-.72),w3(0,0,.20),w3(0,0,1.34)],[.030,.038,.046],18),'wep',0)
for z_,r in ((-.70,.040),(-.20,.046),(.20,.046),(.90,.050),(1.30,.056)): go.add(reif(w3(0,0,z_),V(0,0,1),r,.020),'wep',0)
go.add(ell(w3(0,0,-.77),(.050,.050,.060)),'wep',0).add(ell(w3(0,0,1.370),(.105,.105,.070)),'wep',0)
for i in range(4): a=i*pi/2+pi/4; c_,s_=np.cos(a),np.sin(a); go.add(tube([w3(c_*.070,s_*.070,1.370),w3(c_*.205,s_*.205,1.500),w3(c_*.195,s_*.195,1.700),w3(c_*.085,s_*.085,1.840)],[.046,.040,.032,.006],13),'wep',.01)
def juwel(p):
    q=p-V(*w3(0,0,1.640)); d=np.full(q.shape[:-1],-9.,F)
    for i in range(8): a=i*pi/4; o=NW*np.cos(a)+UW*np.sin(a); d=np.maximum(d,np.maximum(q@(o*.80+V(0,0,.60))-.150,q@(o*.86-V(0,0,.51))-.135))
    return np.maximum(d,np.abs(q[...,2])-.215)
gn.add(custom(juwel,w3(0,0,1.640),.30),'wep',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='fell':
        c=lay(c,(1-q)*.35,(.80,.70,.80)); gr=np.clip(blob(p,(.42,2.43,.0),(.19,.16,.16),1)*1.6,0,1)*.85; c=c*(1-gr)+np.array([.36,.30,.44])*gr; c=lay(c,blob(p,(.36,2.39,.09),(.11,.07,.05))*.7,(2.2,1.5,1.5)); c=lay(c,blob(p,tuple(E),(.13,.11,.11))*.45,(.55,.46,.60)); c=lay(c,blob(p,(.26,2.02,.33),(.09,.07,.09))*.4,(1.1,.80,.82))
        st_=np.clip(np.sin(x*0+p[:,0:1]*52)*3-1.2,0,1)*np.clip((y-2.28)/.04,0,1)*(x<.11)*(y<2.40)*.6; c=c*(1-st_)+np.array([.36,.30,.44])*st_
    elif n in('frack','hose','zylinder'): c=lay(c,(1-q)*.3,(.62,.58,.82)); c=lay(c,(np.abs(((p[:,0:1]/.075)%1)-.5)<.06)*(n=='hose')*.5,(1.6,1.55,1.5)); c=lay(c,q*.15*(n=='zylinder'),(1.5,1.4,1.7))
    elif n=='weste': c=lay(c,((np.abs(((p[:,0:1]/.10)%1)-.5)+np.abs(((y/.10)%1)-.5))<.12)*.7,(1.25,2.2,1.0))
    elif n=='umhang': c=lay(c,np.clip((.9-y)/.8,0,1)*.45,(.62,.58,.82))
    elif n=='sack': c=lay(c,(1-q)*.4,(.70,.60,.58))
    elif n in('pelz',): c=lay(c,(1-q)*.4,(.6,.56,.72))
    return c
auge=lambda p:augen(p,E,ER,'#5fe03a',(-.05,-.12,1),.16,'#f2ffd0',2.4)
OFFEN={'fell','frack','weste','umhang'}
STOFF=dict(fell='haar',nase='haut',mund='haut',zahn='horn',gold='gold',barthaar='haar',frack='stoff',weste='stoff',hose='stoff',schuh='glatt',gamasche='stoff',handschuh='stoff',kragen='stoff',fliege='stoff',gift='glut',schein='stoff',zylinder='stoff',umhang='stoff',pelz='haar',sack='stoff',muenzzeichen='stoff',stock='glatt')
DICHTE=dict(auge=1.5,mund=.5)
wichtig=lambda p:(p[:,1]>1.84)&(p[:,1]<2.36)&(np.abs(p[:,0])<.38)&(p[:,2]>.12)&(p[:,2]<1)
SCHATTEN=(.17,.12,.28)
