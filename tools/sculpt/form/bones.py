# Bones (Gegner): Skelettkrieger aus der Moosgruft. Großer Schädel mit Kieferlade, Moospolster und Pilz auf dem Kopf, verbeulter Kesselhut mit Pfeil, Sargdeckel als Schild, schartiges Schwert
from mob import *
S,T=neu(); EB=(.564,.805,0); H=(.784,.648,0); U,N=arm(EB,H); SH=(.300,.985,0)
s=T('knochen','#efe3c0',.0066,7600,True,.5,src='#d9ceb0',tau=.022)
s.add(ell((0,1.385,-.005),(.245,.225,.245)),'head').add(ell((0,1.265,.130),(.150,.110,.130)),'head',.06).add(tube([(.090,1.285,.205),(.185,1.300,.150),(.225,1.350,.020)],[.036,.042,.030],8),'head',.03) # Schädel, Jochbogen
s.add(tube([(.022,1.415,.235),(.110,1.440,.235),(.205,1.420,.150)],[.026,.042,.030],8),'head',.025)
s.cut(ell((.096,1.345,.235),(.074,.068,.110),rot(0,.15,.18)),.014).cut(ell((.024,1.262,.262),(.017,.034,.040),rot(0,0,.25)),.008)
s.groove(tube([(.060,1.600,.110),(.085,1.545,.170),(.055,1.500,.200),(.080,1.455,.225)],[.001]*4,9),.010,.007)
k2=T('kiefer','#e4d6ae',.0060,1500,True,.5,src='#d9ceb0'); k2.add(tube([(0,1.125,.205),(.080,1.130,.180),(.135,1.160,.090),(.170,1.260,-.010)],[.040,.040,.036,.030],12),'head',0)
z=T('zahn','#fff4d4',.0050,1000,False,.35,src='#f3ead0')
for i,x in enumerate((-.098,-.060,-.021,.021,.060,.098)):
    if i!=4: z.add(box((x,1.192,.256-2.6*x*x),(.0165,.026,.012),.007,rot(0,x*5,0)),'head',0)
    if i!=1: z.add(box((x*.9,1.158,.236-2.6*x*x),(.0150,.022,.011),.007,rot(0,x*5,0)),'head',0)
T('hoehle','#170f1c',.0080,400,True,.9,src='#120c10').add(ell((0,1.345,.120),(.180,.095,.105)),'head').add(ell((0,1.190,.130),(.085,.050,.090)),'head',.02)
gl=T('glut','#5cffb0',.0050,500,False,.3,0,1.,src='#62ffb0'); gl.add(ell((.092,1.342,.212),(.036,.034,.024)),'head',0).add(ell((-.092,1.338,.212),(.027,.025,.020)),'head',0)
# ---------- Wirbel, Rippen, Becken ----------
for i,y in enumerate((.600,.668,.736,.804,.872,.940)): s.add(ell((0,y,-.050-.012*i*(5-i)/3),(.046,.029,.046)),'body',.010).add(ell((0,y-.004,-.110-.012*i*(5-i)/3),(.014,.018,.030)),'body',.010)
s.add(cap((0,.95,-.05),(0,1.20,-.01),.042,.050),'body',.02)
for i,(y,wd) in enumerate(((.945,.205),(.868,.228),(.792,.205),(.722,.160))): s.add(tube([(.01,y+.022,-.085),(wd*.75,y+.024,-.100),(wd,y+.004,.010),(wd*.74,y-.020,.120),(.040+.02*(i>2),y-.022-.010*(i>2),.158-.02*i*(i>2))],[.022,.026,.027,.026,.021],13),'body',.010)
s.add(tube([(0,.965,.150),(0,.870,.166),(0,.765,.150)],[.034,.030,.018],7),'body',.014).add(tube([(.020,.985,.130),(.150,1.020,.075),(.290,1.000,.010)],[.022,.022,.030],8),'body',.014).add(tube([(.110,.980,-.100),(.200,.900,-.125),(.160,.820,-.120)],[.040,.046,.012],7,((0,0,1),.5)),'body',.014)
s.add(ell((.095,.545,-.005),(.095,.062,.085)),'hip',.02).add(ell((0,.520,.0),(.07,.05,.06)),'hip',.02).cut(ell((.090,.520,.070),(.034,.028,.06)),.01)
# ---------- Glieder ----------
s.add(ell(SH,(.072,.072,.072)),'arm*',.01); knochen(s,SH,EB,.040,'arm*')
for d in (-.024,.024): knochen(s,(EB[0]+.012,EB[1]-.010,d*.7),(H[0]-.085,H[1]+.060,d),.0235,'fore*',.010)
faust(s,None,H,U,N,.55)
knochen(s,(.130,.500,0),(.168,.290,0),.046,'leg*'); knochen(s,(.170,.262,0),(.180,.070,-.005),.038,'shin*'); s.add(ell((.170,.276,.045),(.032,.034,.024)),'shin*',.010)
s.add(ell((.182,.040,-.020),(.044,.040,.056)),'shin*',.02)
for x in (-.042,0,.040): s.add(tube([(.184+x*.4,.060,.020),(.186+x,.055,.100),(.188+x*1.3,.030,.165),(.190+x*1.45,.018,.215)],[.022,.022,.020,.015],9),'shin*',.008)
# ---------- Moos und Pilz ----------
mo=T('moos','#6fae3c',.0068,2600,False,.95,src='#6b5a44',tau=.04); rn=np.random.default_rng(4)
for cx,cy,cz,R_,nn in ((.155,1.535,.110,.115,16),(-.205,1.420,-.090,.085,9),(.300,1.050,.010,.075,9)):
    for i in range(nn): d=rn.normal(0,.55,3)*R_; q,g=s.auf((cx+d[0],cy+d[1],cz+d[2]),.004); q[0]=abs(q[0])*np.sign(cx); mo.add(ell(tuple(q),(.040,.026+.012*rn.random(),.040)),'head' if cy>1.1 else 'body' if cx<.2 else 'armL',.012)
for x,y,zz in ((.205,1.490,.135),(-.262,1.365,-.030),(.090,.935,.150)): mo.add(zot((x,y,zz),(.15*np.sign(x),-1,.1),(np.sign(x),.2,.5),.110,.026,.6),'head' if y>1.1 else 'body',.01)
pi_=T('pilz','#e2533c',.0055,900,False,.4,src='#8a3aa8'); ps=T('pilzstiel','#f4e6cc',.0055,600,False,.7,src='#e8dcc0')
for c,a,g in (((-.205,1.545,.070),(-.55,1,.3),1.),((-.258,1.480,.020),(-1,.7,.1),.62)): c=V(*c); a=nz(a); ps.add(tube([tuple(c-a*.03),tuple(c+a*.075*g)],[.022*g,.016*g],4),'head',0); pi_.add(schale(c+a*.060*g,(.062*g,.062*g,.062*g),.012*g,a,.004),'head',0)
# ---------- Kesselhut ----------
ei=T('eisen','#8a7f86',.0062,3400,False,.45,.9,src='#8a5a30'); C=V(.010,1.520,-.045); AX=nz((.10,1,-.24))
ei.add(custom(lambda p:(lambda y,l:smin(smax(np.abs(np.hypot(l,y*1.18)-.222)-.0125,-y,.010),smax(np.abs(y+.012+.40*(l-.22))-.0115,np.abs(l-.262)-.058,.010),.014))((p-C)@AX,ln((p-C)-((p-C)@AX)[...,None]*AX))*.85,tuple(C),.34),'head',0).cut(ell(tuple(C+V(-.17,.155,.085)),(.060,.050,.055)),.012)
ro=T('niete','#c98a4a',.0055,1000,False,.35,.9,src='#8a5a30')
u0=nz(np.cross(AX,V(0,0,1))); v0=np.cross(AX,u0)
for i in range(10): d=u0*np.sin(i*.628)+v0*np.cos(i*.628); ro.add(ell(tuple(C+d*.226+AX*.036),(.017,.017,.017)),'head',0)
ro.add(custom(lambda p:smax(smax(np.abs(np.hypot((p-C)@v0,((p-C)@AX)*1.18)-.226)-.016,np.abs((p-C)@u0)-.021,.006),-(p-C)@AX,.006),tuple(C),.25),'head',0)
ho=T('holz','#7a4f2c',.0062,1700,False,.7,src='#5a3c24'); fe=T('feder','#e0483a',.0055,500,False,.7,src='#8a3a2a'); A=V(.300,1.680,.040); B=V(-.190,1.580,-.090); ho.add(cap(tuple(A),tuple(B),.0120),'head',0)
o=nz(A-B)
for e in (V(0,1,0),V(0,-.5,.87),V(0,-.5,-.87)): e=nz(e-o*(e@o)); fe.add(zot(tuple(A-o*.110),tuple(o*1.0+e*.42),tuple(np.cross(o,e)),.120,.024,.28),'head',0)
# ---------- Gürtel, Lendentuch, Schulter ----------
le=T('leder','#6b4026',.0066,1900,False,.62,src='#4a2c1a'); le.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.172,(p[...,2]+.005)/.125)-1)*.14-.014,np.abs(p[...,1]-.580-.08*p[...,0])-.027,.009),(0,.58,0),.21),'hip',0)
le.add(tube([(.195,1.080,.085),(.050,.930,.190),(-.110,.760,.165),(-.170,.620,.090)],[.021]*4,18,((.3,.2,1),.6)),'body',0).add(tube([(.195,1.080,.085),(.215,1.060,-.060),(.040,.890,-.170),(-.140,.700,-.120),(-.170,.620,.090)],[.021]*5,22),'body',0)
ro.add(custom(lambda p:smax(np.abs(ln((p-V(0,.580,.135))*V(1,1,0))-.034)-.011,np.abs(p[...,2]-.135)-.012,.006),(0,.58,.135),.05),'hip',0)
tu=T('tuch','#a8324a',.0068,1900,False,.85,src='#6e342c',tau=.05); tu.add(bahn(0,.105,.565,.230,.060,.075,.110,.125,-.005,.0125),'hip',0).add(bahn(pi,.120,.565,.250,.050,.075,.110,.120,-.005,.0125),'hip',0)
sp=nz((-.60,.80,0)); ei.add(schale((-.315,.990,0),(.118,.112,.124),.0125,sp,.018),'armR',0).add(schale((-.345,.965,0),(.118,.110,.122),.0115,sp,-.030,.030),'armR',0); ro.add(tube([tuple(V(-.315,.990,0)+sp*.105),tuple(V(-.315,.990,0)+sp*.175)],[.026,.003],4),'armR',0)
# ---------- schartiges Schwert ----------
w,u_,n_=waffe(H,U,N); st=T('stahl','#a9b2c0',.0056,2000,False,.35,1,src='#9a9488'); le.add(tube([w(0,0,-.095),w(0,0,.100)],[.022,.022],5,None,.14,8,(1,0,0),30),'wep',0); ro.add(ell(w(0,0,-.115),(.036,.036,.034)),'wep',0).add(tube([w(0,-.125,.150),w(0,-.060,.122),w(0,.060,.122),w(0,.125,.150)],[.026,.021,.021,.026],9),'wep',0)
P=[(-.050,.13),(-.054,.30),(-.028,.325),(-.054,.350),(-.056,.560),(-.036,.580),(-.054,.605),(-.046,.700),(.010,.800),(.050,.690),(.054,.480),(.030,.455),(.055,.430),(.050,.13)]; st.add(klinge(w,P,.013,u_,n_,.1),'wep',0).groove(cap(w(.014,0,.15),w(.014,0,.62),.001),.005,.010).groove(cap(w(-.014,0,.15),w(-.014,0,.62),.001),.005,.010)
# ---------- Sargdeckel als Schild ----------
w,u_,n_=waffe(H,U,N,True); G=V(*w(.060,.070,.02)); SP=[(-.300,-.115),(-.300,.115),(-.120,.195),(.400,.120),(.400,-.120),(-.120,-.195)]
ho.add(custom(lambda p:(lambda q:smax(poly2(q@u_,q[...,2],SP),np.abs(q@n_)-.016,.006))(p-G),tuple(G),.46),'off',0)
for zz in (-.066,.060): ho.groove(cap(tuple(G+n_*.016+u_*-.30+V(0,0,zz)),tuple(G+n_*.016+u_*.40+V(0,0,zz*.9)),.001),.008,.006)
ei.add(custom(lambda p:(lambda q:smax(np.abs(poly2(q@u_,q[...,2],SP)+.004)-.016,np.abs(q@n_)-.024,.008))(p-G),tuple(G),.47),'off',0)
ro.add(custom(lambda p:(lambda q:smax(np.minimum(smax(np.abs(q[...,2])-.024,np.abs(q@u_+.01)-.175,.006),smax(np.abs(q@u_+.085)-.024,np.abs(q[...,2])-.095,.006)),np.abs(q@n_-.016)-.014,.006))(p-G),tuple(G),.20),'off',0)
for a,b in SP: q=G+u_*a*.96+V(0,0,b*.95)+n_*.026; ro.add(ell(tuple(q),(.015,.015,.015)),'off',0)
for i in range(7): a,b=(-.27,.07) if i<4 else (.33,-.06); d=rn.normal(0,.5,2)*.09; mo.add(ell(tuple(G+u_*(a+d[0]*.5)+V(0,0,b+d[1])+n_*.022),(.032,.026,.036)),'off',.012)
le.add(tube([tuple(G-n_*.012+u_*.06+V(0,0,-.09)),tuple(G-n_*.075),tuple(G-n_*.012+u_*-.06+V(0,0,.09))],[.018]*3,8),'off',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('knochen','kiefer'): c=lay(c,(1-q)*.5,(.72,.62,.62)); c=lay(c,q*.2,(1.1,1.08,1.0)); c=lay(c,blob(p,(.096,1.345,.215),(.10,.09,.09))*.55,(.42,.34,.40)); c=lay(c,np.clip((.22-y)/.2,0,1)*.45,(.75,.80,.55))
    elif n=='zahn': c=lay(c,(1-q)*.3,(.85,.72,.55))
    elif n=='moos': c=lay(c,(1-q)*.5,(.50,.66,.55)); c=lay(c,q*.35,(1.35,1.2,.8))
    elif n=='eisen': k=np.clip(np.sin(p[:,:1]*31+1)*np.sin(y*27)*np.sin(z_*29+2)*2-.3,0,1); c=c*(1-k*.55)+np.array([.58,.33,.20])*k*.55
    elif n=='pilz': c=np.where((np.sin(p[:,:1]*130)*np.sin(y*120)*np.sin(z_*125)>.42),np.array([1.,.93,.82]),c)
    elif n=='tuch': c=lay(c,(1-q)*.3,(.6,.5,.6)); c=np.where((np.abs(y-.285)<.011),np.array([.93,.70,.30]),c)
    elif n=='holz': c=lay(c,np.clip(np.sin((z_*3+p[:,:1]*9-y*9)*12)*.5+.2,0,1)*.35,(.62,.55,.5))
    elif n=='stahl': c=lay(c,(1-q)*.2,(.7,.7,.8))
    return c
OFFEN={'hoehle','tuch'}
STOFF=dict(knochen='horn',kiefer='horn',zahn='horn',hoehle='glatt',glut='glut',moos='stoff',pilz='glatt',pilzstiel='glatt',eisen='eisen',niete='gold',holz='holz',feder='stoff',leder='leder',tuch='stoff',stahl='eisen')
DICHTE=dict(glut=.5,hoehle=.4)
wichtig=lambda p:(p[:,1]>1.10)&(p[:,1]<1.50)&(np.abs(p[:,0])<.25)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.14,.12,.20)
