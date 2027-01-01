# Boiler (Boss Clockwork): cholerischer Dampfkessel. Ofenmaul mit Eisenzähnen im Bauch, Schnauzbart aus Messingrohren, Ventilaugen unter Nietenbrauen, glühende Stampferfäuste, krumme Schlote
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=V(.811,-.585,0); N=V(.585,.811,0); EB=V(1.476,1.471,0); hd=lambda u,n=0,z=0:tuple(EB+U*u+N*n+V(0,0,z)); RA=rot(0,0,float(np.arctan2(U[1],U[0]))); E=V(.185,2.345,.480); ER=.100
BR=lambda y:np.interp(y,[.78,.95,1.25,1.55,1.85,2.06,2.16],[.52,.655,.735,.755,.700,.585,.47])
# ---------- Kupferkessel ----------
k=T('kupfer','#c0642e',.0140,9000,False,.34,1,src='#a8623a',tau=.03)
k.add(custom(lambda p:smax((np.hypot(p[...,0],p[...,2])-BR(p[...,1]).astype(F))*.86,np.maximum(.780-p[...,1],p[...,1]-2.150),.05),(0,1.47,0),1.05),'body',0)
for a in (.9,2.25,-1.15,-2.4,3.14): k.groove(tube([(np.sin(a)*.74,y,np.cos(a)*.74) for y in (.9,1.25,1.6,2.0)],[.001]*4,10),.030,.016)
k.cut(ell((-.42,1.86,.50),(.10,.085,.10)),.06).cut(ell((.58,1.28,.38),(.085,.10,.085)),.06) # Beulen
MC=V(0,1.440,.700); MX,MY=.400,.315
def maulform(p,g=0): x=p[...,0]/(MX+g); y=(p[...,1]-MC[1]-.10*(p[...,0]/MX)**2)/(MY+g); return (np.sqrt(np.sqrt(x**4+y**4))-1)*(MY+g)
k.cut(custom(lambda p:np.maximum(maulform(p),.30-p[...,2]),(0,1.46,.72),.66),.03)
m=T('messing','#e2a63a',.0110,7500,False,.24,1,src='#e0b040',tau=.02)
for y,t in ((.930,.050),(1.975,.046)): m.add(custom(lambda p,y=y,t=t:smax(np.abs(np.hypot(p[...,0],p[...,2])-BR(y)-.012)-.030,np.abs(p[...,1]-y)-t,.012),(0,y,0),.80),'body',0)
m.add(custom(lambda p:smax(np.abs(maulform(p,.045))-.045,np.abs(p[...,2]-.5*(np.sqrt(np.maximum(.01,.77**2-p[...,0]**2))+.68)+.02)-.070,.02),(0,1.46,.72),.66),'body',0)
ni=T('nieten','#f4c765',.0100,2400,False,.22,1,src='#e0b040')
for y in (.930,1.975):
    for i in range(20): a=i*pi/10+.08; r=BR(y)+.045; ni.add(ell((np.sin(a)*r,y,np.cos(a)*r),.028),'body',0)
for i in range(14): a=i*pi/7; x=np.cos(a); s_=np.sin(a); f_=(x**4+s_**4)**-.25; x_=x*f_*(MX+.045); y_=MC[1]+s_*f_*(MY+.045)+.10*(x_/MX)**2; z_=.5*(np.sqrt(max(.01,.77**2-x_**2))+.68)+.050; ni.add(ell((x_,y_,z_),.026),'body',0)
# Ofenmaul
e=T('eisen','#4b4858',.0115,8500,False,.42,1,src='#5a5464',tau=.03)
mu=T('ofen','#2a0f10',.0150,500,False,.8,src='#1a1218'); mu.add(ell((0,1.45,.36),(.42,.34,.10)),'body',0)
gl=T('glut','#ff7a1c',.0130,1800,False,.3,0,1.0,src='#ff8a2a')
for x,y,r in ((-.22,1.30,.12),(.05,1.26,.13),(.25,1.32,.11),(-.05,1.42,.12),(.16,1.48,.10),(-.20,1.50,.09),(.02,1.58,.08)): gl.add(ell((x,y,.505),(r,r*.95,.075)),'core',.02)
ko=T('kohle','#2b2430',.0120,700,False,.8,src='#3a3440')
for x,y,r in ((-.30,1.215,.07),(-.13,1.205,.08),(.06,1.195,.075),(.20,1.215,.08),(.32,1.245,.06)): ko.add(box((x,y,.600),(r,r*.7,r*.7),.02,rot(x*9,x*5,x*7),.02),'body',0)
for i,x in enumerate((-.30,-.18,-.06,.06,.18,.30)): # Eisenzähne oben und unten versetzt
    zz=np.sqrt(.77**2-x*x)-.045; yo=MC[1]+.10*(x/MX)**2; e.add(tube([(x,yo+MY*.98,zz),(x*.98,yo+MY*.62,zz+.018),(x*.97,yo+MY*(.18+.10*(i%2)),zz+.012)],[.062,.050,.008],7,((0,0,1),.62)),'body',0)
for i,x in enumerate((-.24,-.12,0,.12,.24)): zz=np.sqrt(.77**2-x*x)-.045; yo=MC[1]+.10*(x/MX)**2; e.add(tube([(x,yo-MY*.98,zz),(x,yo-MY*.66,zz+.018),(x,yo-MY*(.28+.10*(i%2)),zz+.012)],[.060,.048,.008],7,((0,0,1),.62)),'body',0)
# ---------- Helmkopf ----------
def helm(p): q=(p-V(0,2.180,.060))/V(.500,.500,.480); return smax((ln(q)-1)*.48,2.130-p[...,1],.04)
e.add(custom(helm,(0,2.38,.06),.58),'head',0).cut(box((0,2.345,.50),(.330,.088,.20),.05),.03)
m.add(custom(lambda p:np.maximum(smax(np.abs(ln((p-V(0,2.180,.060))/V(.500,.500,.480))*.49-.50)-.026,np.abs(p[...,0])-.046,.012),2.44*(p[...,2]>.2)-p[...,1]),(0,2.5,.0),.60),'head',0)
m.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.52,(p[...,2]-.06)/.50)-1)*.5-.032,np.abs(p[...,1]-2.145)-.042,.012),(0,2.145,.06),.62),'head',0)
for i in range(16): a=i*pi/8+.19; ni.add(ell((np.sin(a)*.552,2.145,.06+np.cos(a)*.530),.024),'head',0)
for sd in (1,-1): # Brauenplatten, schräg und wütend
    e.add(box((sd*.190,2.465,.500),(.185,.045,.075),.022,rot(.15,sd*.28,sd*.30),.015),'head',.01); ni.add(ell((sd*.285,2.500,.545),.020),'head',0).add(ell((sd*.110,2.445,.585),.020),'head',0)
    m.add(reif((sd*E[0],E[1],E[2]+.020),nz(V(sd*.30,0,1)),.108,.024),'head',0)
T('auge','#ffe7a0',.0068,700,True,.05,0,.9,src='#ff8a2a').add(ell(tuple(E),(ER,ER,.085)),'head')
# Schnauzbart aus Rohren, Nase als Ventil
for sd in (1,-1):
    for j,(y0,dx,dy) in enumerate(((2.170,.52,.10),(2.105,.47,.00),(2.045,.38,-.06))): P_=[(sd*.030,y0,.600-.02*j),(sd*.18,y0-.035,.650-.02*j),(sd*(.18+dx*.55),y0-.075+dy*.2,.560-.02*j),(sd*(.14+dx),y0-.02+dy,.420),(sd*(.15+dx),y0+.075+dy,.400)]; m.add(tube(P_,[.050,.056,.052,.046,.050],15),'head',.006); gl.add(ell((sd*(.15+dx),y0+.085+dy,.400),(.030,.016,.030)),'head',0)
m.add(zyl((0,2.235,.610),(0,0,1),.075,.062,.075,.02),'head',0); rr=T('rot','#d8342a',.0090,900,False,.30,src='#ff3a4a'); rr.add(reif((0,2.235,.695),V(0,0,1),.082,.022),'head',0); [rr.add(cap((0,2.235,.695),(np.cos(a)*.08,2.235+np.sin(a)*.08,.695),.012),'head',.006) for a in (.5,2.6,4.7)]
# ---------- Schlote und Zahnkranz ----------
for sd,h_,nx in ((1,.62,.16),(-1,.44,-.10)):
    q=V(sd*.400,2.020,-.330); P_=[tuple(q),tuple(q+V(nx*.2,h_*.45,-.03)),tuple(q+V(nx*.3,h_*.75,-.02)),tuple(q+V(nx,h_,-.02))]; e.add(tube(P_,[.150,.120,.115,.128],13),'body',.02); d_=nz(V(*P_[3])-V(*P_[2])); m.add(reif(tuple(V(*P_[3])),d_,.128,.034),'body',0).add(reif(P_[1],V(0,1,0),.124,.022),'body',0); gl.add(ell(tuple(V(*P_[3])-d_*.02),(.108,.030,.108)),'body',0)
m.add(zahnrad((0,2.330,-.300),(0,1,0),.330,.040,12,.20,.10,4),'ring',0); e.add(zyl((0,2.16,-.300),(0,1,0),.075,.062,.22),'body',0); e.add(zyl((0,2.400,-.300),(0,1,0),.085,.050,.040),'ring',0)
# ---------- Stampferarme ----------
SH=V(1.000,1.750,0)
k.add(ell(tuple(SH+V(-.02,.02,0)),(.300,.300,.300)),'armL',0).add(ell(tuple(V(-1,1,1)*(SH+V(-.02,.02,0))),(.300,.300,.300)),'armR',0)
for sd,L in ((1,'L'),(-1,'R')):
    f=lambda q:(sd*q[0],q[1],q[2]); u_=V(sd*U[0],U[1],0); n_=V(sd*N[0],N[1],0)
    m.add(reif(f(SH+U*.10),u_,.285,.040),'arm'+L,0).add(zyl(f(SH+N*.290-U*.05),n_,.085,.060,.040),'arm'+L,0); e.add(zyl(f(SH+U*.40),u_,.120,.120,.22),'arm'+L,0)
    for j in range(3): e.add(reif(f(SH+U*(.33+.075*j)),u_,.125,.026),'arm'+L,.01)
    for i in range(8): a=i*pi/4; q=V(*f(SH+U*.10)); ni.add(ell(tuple(q+n_*np.cos(a)*.318+V(0,0,1)*np.sin(a)*.318),.024),'arm'+L,0)
    k.add(zyl(f(EB+U*.20),u_,.215,.275,.215,.04),'fore'+L,0); m.add(custom(lambda p,c=V(*f(EB+U*.03)),u_=u_:(lambda y,l:smax(np.abs(l-.225)-.030,np.abs(y)-.040,.01))((p-c)@u_,ln((p-c)-((p-c)@u_)[...,None]*u_)),f(EB+U*.03),.28),'fore'+L,0)
    m.add(custom(lambda p,c=V(*f(EB+U*.40)),u_=u_:(lambda y,l:smax(np.abs(l-.285)-.034,np.abs(y)-.046,.01))((p-c)@u_,ln((p-c)-((p-c)@u_)[...,None]*u_)),f(EB+U*.40),.34),'fore'+L,0)
    e.add(box(f(EB+U*.70),(.250,.350,.390),.03,rot(0,0,sd*float(np.arctan2(U[1],U[0]))),.10),'fore'+L,0)
    for a_,b_ in ((.17,.20),(-.17,.20),(.17,-.20),(-.17,-.20)): e.add(tube([f(EB+U*.93+N*a_+V(0,0,b_)),f(EB+U*1.02+N*a_+V(0,0,b_)),f(EB+U*1.09+N*a_+V(0,0,b_))],[.120,.095,.030],6),'fore'+L,.01)
    gl.add(box(f(EB+U*.955),(.014,.300,.335),.01,rot(0,0,sd*float(np.arctan2(U[1],U[0])))),'fore'+L,0)
    for s2 in (1,-1): m.add(tube([f(EB+U*.02+N*.16+V(0,0,s2*.20)),f(EB+U*.25+N*.27+V(0,0,s2*.20)),f(EB+U*.50+N*.27+V(0,0,s2*.20))],[.036]*3,9),'fore'+L,.0)
    for s2 in (1,-1):
        for a_ in (-.24,0,.24): ni.add(ell(f(EB+U*.70+N*a_+V(0,0,s2*.385)),.036),'fore'+L,0)
# ---------- Beine: kurze Kolben, schwere Stiefel ----------
for sd in (1,-1):
    e.add(zyl((sd*.350,.640,0),(0,1,0),.130,.150,.260),'hip',0); k.add(zyl((sd*.390,.330,.02),(0,1,0),.235,.190,.150,.03),'hip',0); m.add(reif((sd*.385,.460,.01),V(0,1,0),.196,.036),'hip',0)
    for j in range(3): e.add(reif((sd*.350,.560+.080*j,0),V(0,1,0),.146,.026),'hip',.01)
    e.add(box((sd*.410,.120,.110),(.270,.120,.400),.05,None,.05),'hip',0); k.add(custom(lambda p,sd=sd:smax(ln((p-V(sd*.410,.110,.330))/V(.285,.215,.250))*.24-.24,np.maximum(.01-p[...,1],.300-p[...,2]),.02),(sd*.41,.11,.40),.34),'hip',0); m.add(box((sd*.410,.120,.300),(.285,.100,.028),.012),'hip',0)
k.add(ell((0,.840,0),(.420,.160,.380)),'hip',0)
# ---------- Manometer, Flicken, Rohre ----------
MA=V(.475,1.800,.560); mn=nz(V(.62,.16,.80)); m.add(reif(tuple(MA),mn,.120,.030),'body',0).add(tube([tuple(MA-mn*.16),tuple(MA)],[.050,.050],4),'body',0); zi=T('zifferblatt','#fff3d8',.0090,350,False,.35,0,.12,src='#fff4dc'); R3=np.stack([nz(np.cross(V(0,1,0),mn)),nz(np.cross(mn,np.cross(V(0,1,0),mn))),mn],1); zi.add(ell(tuple(MA),(.112,.112,.020),R3),'body',0); rr.add(cap(tuple(MA+mn*.026),tuple(MA+mn*.026+R3@V(.075,.045,0)),.012,.007),'body',0)
FL=V(-.560,1.130,.500); fn=nz(V(-.76,-.10,.64)); RF=np.stack([nz(np.cross(V(0,1,0),fn)),nz(np.cross(fn,np.cross(V(0,1,0),fn))),fn],1); e.add(box(tuple(FL),(.140,.115,.022),.015,RF@rot(0,0,.18)),'body',0); [ni.add(ell(tuple(FL+RF@rot(0,0,.18)@V(x*.11,y*.085,.022)),.018),'body',0) for x in (-1,1) for y in (-1,1)]
for sd in (1,-1): m.add(tube([(sd*.38,1.000,-.560),(sd*.56,1.350,-.580),(sd*.50,1.750,-.520),(sd*.40,2.030,-.360)],[.050]*4,14),'body',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=p[:,:1]; z_=p[:,2:3]
    if n=='kupfer': c=lay(c,(1-q)*.30,(.66,.52,.60)); c=lay(c,blob(p,(0,1.46,.72),(.62,.55,.45),0)*.60,(.42,.30,.34)); g_=np.clip(np.sin(x*9+y*5)*np.sin(y*11-z_*7)*np.sin(z_*8+x*4)*3-1.25,0,1)*(z_<.55); c=c*(1-g_*.75)+np.array([.22,.55,.48])*g_*.75
    elif n=='eisen': c=lay(c,(1-q)*.3,(.70,.66,.82)); c=lay(c,np.clip((np.abs(x)-2.05)/.35,0,1)*.55,(1.5,.95,.72)); r_=np.clip(np.sin(x*17+y*13)*np.sin(z_*15+y*9)*3-1.9,0,1); c=c*(1-r_*.6)+np.array([.48,.24,.14])*r_*.6
    elif n=='messing': c=lay(c,(1-q)*.30,(.74,.58,.55))
    elif n=='zifferblatt': d_=(p-MA)@R3; a=np.arctan2(d_[:,0],d_[:,1]); r=np.hypot(d_[:,0],d_[:,1]); t_=((np.abs(((a*6/pi)%1)-.5)>.36)&(r>.070))[:,None]*1.; c=c*(1-t_)+np.array([.20,.12,.16])*t_; rot_=((a>.5)&(a<1.7)&(r>.070))[:,None]*.75; c=c*(1-rot_)+np.array([.85,.15,.12])*rot_
    return c
auge=lambda p:augen(p,E,ER,'#ff5a14',(-.10,-.16,1),.20,'#ffdf8a')
OFFEN={'kupfer','eisen','messing'}
STOFF=dict(kupfer='gold',messing='gold',nieten='gold',eisen='eisen',ofen='stein',glut='glut',kohle='stein',rot='glatt',zifferblatt='glatt')
DICHTE=dict(auge=1.4,ofen=.4,kohle=.6)
wichtig=lambda p:(p[:,1]>1.10)&(p[:,1]<2.58)&(np.abs(p[:,0])<.46)&(p[:,2]>.44)
SCHATTEN=(.22,.10,.18)
