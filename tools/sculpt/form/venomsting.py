# Venomsting (Boss Sonnengrab): Skorpion, der in der Schatzkammer lebt. Bernsteinpanzer mit Goldbeschlägen der Grabräuber, ungleiche Riesenscheren, gläserne Giftblase am Schwanz, Mumienbinde am Bein, Pfeil im Panzer
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.190,.985,1.010); ER=.092
# ---------- Panzer ----------
s=T('panzer','#c0662a',.0120,15000,False,.34,src='#c8803a',tau=.035); d=T('unten','#6e2f2c',.0120,6500,False,.5,src='#8a4a24',tau=.03); go=T('gold','#f0aa2c',.0085,7500,False,.2,1,src='#ffc84a')
ZY=lambda z_:np.interp(z_,[-.95,-.45,.0,.45,.80],[.985,1.090,1.130,1.110,1.040]); ZX=lambda z_:np.interp(z_,[-.95,-.45,.0,.45,.80],[.34,.52,.62,.64,.50])
for i in range(6): # überlappende Rückenplatten, jede mit hochgezogenem Hinterrand
    z_=.560-.270*i; w=ZX(z_); s.add(ell((0,.700,z_),(w,ZY(z_)-.700,.230),rot(.16,0,0)),'body',.015).add(tube([(w*np.sin(a)*1.02,.700+(ZY(z_)-.680)*np.cos(a),z_-.170-.03*np.cos(a)) for a in np.linspace(-1.5,1.5,13)],[.030]*13,26),'body',.03)
    d.add(ell((0,.640,z_),(w*.90,.200,.200)),'body',.06)
    for sd in (1,-1): s.add(tube([(sd*w*.92,.760,z_-.05),(sd*w*1.10,.740,z_-.14),(sd*w*1.20,.760,z_-.27)],[.075,.055,.006],7),'body',.03)
for i in range(1,5): z_=.560-.270*i; q=V(0,ZY(z_)+.008,z_+.02); go.add(box(tuple(q),(.110-.012*i,.016,.070),.014,rot(.12,0,0)),'body',0) if i%2 else go.add(ell(tuple(q),(.095,.030,.062)),'body',0)
# ---------- Kopf ----------
s.add(ell((0,.820,.800),(.440,.270,.300)),'head').add(ell((.175,.930,.930),(.165,.150,.150)),'head',.05).add(ell((-.175,.930,.930),(.165,.150,.150)),'head',.05)
for sd in (1,-1):
    s.add(tube([(sd*.030,1.040,1.090),(sd*.170,1.110,1.085),(sd*.350,1.165,.930),(sd*.440,1.235,.800)],[.046,.066,.046,.008],12),'head',.025); e=E*V(sd,1,1); s.cut(ell(tuple(e+V(0,0,.034)),(.106,.088,.090)),.014)
    s.add(lid(e,ER,1,.008,(-.48*sd,1,-.02),.022),'head',.007).add(lid(e,ER,0,.048,None,.020),'head',.009)
    d.add(tube([(sd*.100,.720,1.000),(sd*.160,.640,1.130),(sd*.130,.570,1.235)],[.110,.100,.070],8),'head',.02) # Kieferklauen
au=T('augen','#eaffb0',.0055,1500,False,.05,0,.6,src='#8aff4a'); pu=T('pupille','#123014',.0055,500,False,.1,src='#120c14'); ng=T('nebenaugen','#9aff50',.0055,600,False,.1,0,.8,src='#8aff4a')
for sd in (1,-1):
    e=E*V(sd,1,1); au.add(ell(tuple(e),ER),'head'); pu.add(ell(tuple(e+V(-.016*sd,-.014,.083)),(.019,.046,.016)),'head',0)
    for x,y,z_,r in ((.335,.985,.985,.036),(.400,.930,.920,.029),(.300,.880,1.045,.026)): ng.add(ell((sd*x,y,z_),(r,r,r)),'head',0); s.add(reif((sd*x,y,z_-.006),nz(V(sd*.6,.1,1)),r+.006,.012),'head',.006)
z=T('zahn','#fff0cf',.0075,2200,False,.22,src='#fff6e0')
mu=T('mund','#4a1020',.0090,500,False,.4,src='#2a1016'); mu.add(ell((0,.760,1.060),(.190,.075,.075)),'head',0)
for sd in (1,-1):
    z.add(tube([(sd*.130,.590,1.200),(sd*.100,.520,1.300),(sd*.040,.480,1.345)],[.055,.040,.005],8),'head',0)
    for x,L in ((.040,.090),(.105,.115),(.170,.080)): z.add(tube([(sd*x,.815,1.075),(sd*x,.815-L*.6,1.115),(sd*x*.95,.815-L,1.110)],[.030,.022,.004],6),'head',0)
# Goldene Skarabäus-Stirnplatte
go.add(ell((0,1.110,.985),(.072,.050,.085),rot(.45,0,0)),'head',0); bl=T('lapis','#2c6fe0',.0075,1500,False,.18,.1,.15,src='#2a5ac0'); bl.add(ell((0,1.140,1.020),(.042,.034,.052),rot(.45,0,0)),'head',0)
for sd in (1,-1): go.add(tube([(sd*.050,1.120,.990),(sd*.150,1.165,.950),(sd*.260,1.235,.860)],[.040,.052,.010],9,((sd*.1,.6,.6),.35),.14,4,(0,.7,.6)),'head',0)
# ---------- Scheren (l0), rechts eine Riesenschere ----------
def schere(sd,g,bo):
    c=V(sd*(1.100+.06*g),.860,1.420); d.add(tube([(sd*.460,.700,.480),(sd*.800,.900,.620),(sd*1.110,.880,.900)],[.120,.100,.110],10),bo).add(ell((sd*1.120,.880,.920),(.130,.120,.130)),bo,.03)
    s.add(tube([(sd*.560,.760,.520),(sd*.820,.960,.640),(sd*1.060,.930,.830)],[.095,.130,.090],8),bo,.0).add(ell(tuple(c),(.235*g,.185*g,.330*g),rot(0,-sd*.12,0)),bo,.02).add(ell(tuple(c+V(sd*.10*g,.03*g,-.08*g)),(.190*g,.170*g,.240*g)),bo,.05)
    w=lambda x,y,z_:tuple(c+V(sd*x,y,z_)*g); s.add(tube([w(.120,.010,.200),w(.190,.030,.460),w(.110,.030,.760),w(-.060,.010,.960)],[.150,.125,.085,.010],15,((0,1,0),.85)),bo,.04).add(tube([w(-.120,.000,.200),w(-.215,-.010,.400),w(-.210,-.005,.640),w(-.085,.0,.860)],[.115,.090,.062,.008],14,((0,1,0),.85)),bo,.03)
    for i in range(5): t=i/4; z.add(tube([w(.110-.10*t**2,.015,.360+.42*t),w(.030-.13*t**2,.010,.400+.42*t),w(-.005-.13*t**2,.008,.420+.41*t)],[.046*(1-.4*t),.030*(1-.4*t),.004],5),bo,0)
    for i in range(3): z.add(tube([w(-.150,.0,.380+.15*i),w(-.090,.0,.405+.15*i),w(-.060,.0,.420+.15*i)],[.034,.022,.004],5),bo,0)
    for i in range(4): a=.2+i*.5; s.add(tube([w(.190+.05*np.sin(a*2),.10-.02*i,-.18+.17*i),w(.260,.190-.03*i,-.22+.17*i),w(.310,.270-.05*i,-.28+.17*i)],[.050,.034,.005],6),bo,.02)
    return c,w
c1,w1=schere(-1,1.18,'l0R'); c2,w2=schere(1,.90,'l0L')
for w_,bo,sd in ((w1,'l0R',-1),(w2,'l0L',1)): 
    P=[w_(.005+.245*np.cos(a),.235*np.sin(a)*.86,.070) for a in np.linspace(0,2*pi,25)]; go.add(tube(P,[.036]*25,40),bo,0)
    for a in (.6,1.57,2.5): bl.add(ell(w_(.005+.262*np.cos(a),.235*np.sin(a),.085),(.038,.036,.038)),bo,0)
# ---------- Laufbeine ----------
for i,(z0,kn,ft) in enumerate(((.19,(1.080,1.210,.270),(1.640,.030,.400)),(-.07,(1.100,1.240,-.160),(1.660,.030,-.290)),(-.33,(1.060,1.210,-.580),(1.620,.030,-.860)))):
    for sd in (1,-1):
        b='l%d'%(i+1)+'LR'[sd<0]; K=V(sd*kn[0],kn[1],kn[2]); FT=V(sd*ft[0],ft[1],ft[2]); m=V(sd*1.420,.720,kn[2]*.45+ft[2]*.55)
        d.add(cap((sd*.440,.720,z0),tuple(K),.100,.070),b).add(ell(tuple(K),(.088,.088,.088)),b,.02); s.add(tube([(sd*.560,.870,z0+.05*(kn[2]-z0)),tuple(K*.45+V(sd*.52,.80,z0)*.55+V(0,.085,0)),tuple(K+V(-.04*sd,.045,0))],[.060,.095,.060],9,((0,1,0),.75)),b,0)
        s.add(tube([tuple(K),tuple(m+V(sd*.03,.03,0)),tuple(FT+V(-.05*sd,.16,0)),tuple(FT)],[.070,.075,.045,.006],14),b,.02).add(tube([tuple(K+V(0,.05,0)),tuple(K+V(sd*.02,.15,0)),tuple(K+V(sd*.05,.25,-.02))],[.050,.034,.005],6),b,.02); d.add(ell(tuple(m),(.075,.060,.070)),b,.01)
bi=T('binde','#efe0bd',.0090,2200,False,.85,src='#f0e6cc')
for k in range(6): q=V(1.450,.740,-.230)+V(.155,-.560,-.060)*(k/7+.06); bi.add(reif(tuple(q),nz(V(.27,-.96,-.10+.22*(-1)**k)),.080-.005*k,.024,1.7),'l2L',.006)
bi.add(tube([(1.500,.560,-.170),(1.530,.430,-.110),(1.500,.300,-.120),(1.550,.190,-.090)],[.030,.042,.036,.012],10,((.2,.1,1),.28)),'l2L',0)
# ---------- Schwanz und Giftblase ----------
TP=[V(0,.860,-.760),V(0,1.050,-1.120),V(0,1.420,-1.370),V(0,1.860,-1.380),V(0,2.260,-1.180),V(0,2.520,-.800)]; TR=(.235,.225,.215,.205,.190,.165)
for i in range(6):
    a=TP[i]; n=nz((TP[i+1] if i<5 else V(0,2.56,-.44))-a); s.add(ell(tuple(a+n*.10),(TR[i],TR[i]*.95,.255),rot(-float(np.arctan2(n[1],n[2])),0,0)),'abd',0).add(reif(tuple(a+n*.235),n,TR[i]*.86,.034),'abd',.02); d.add(ell(tuple(a-n*.11),(TR[i]*.78,)*3),'abd',.02)
    o=nz(np.cross(n,V(1,0,0))); o=o if (o@(a-V(0,1.6,-.6)))>0 else -o
    for sd in (1,-1): s.add(tube([tuple(a+n*.16+o*TR[i]*.75+V(sd*.09,0,0)),tuple(a+n*.10+o*(TR[i]+.09)+V(sd*.11,0,0)),tuple(a+n*.0+o*(TR[i]+.17)+V(sd*.125,0,0))],[.052,.036,.005],6),'abd',.02)
go.add(reif(tuple(TP[2]+V(0,.02,0)),nz(TP[3]-TP[1]),.215,.040),'abd',0).add(reif(tuple(TP[4]),nz(TP[5]-TP[3]),.185,.036),'abd',0)
GB=V(0,2.480,-.330); gf=T('gift','#8dff48',.0095,2400,False,.06,0,.9,src='#8aff4a'); gf.add(ell(tuple(GB),(.235,.215,.265)),'abd'); go.add(reif(tuple(GB+V(0,.03,-.170)),nz(V(0,-.05,1)),.190,.046),'abd',0)
for a in (0,pi/2,pi,-pi/2): go.add(tube([tuple(GB+V(np.cos(a)*.190,np.sin(a)*.180,-.160)),tuple(GB+V(np.cos(a)*.262,np.sin(a)*.240,.0)),tuple(GB+V(np.cos(a)*.180,np.sin(a)*.165,.190)),tuple(GB+V(np.cos(a)*.07,np.sin(a)*.07-.01,.265))],[.026]*4,14),'abd',0)
d.add(tube([tuple(GB+V(0,-.01,.220)),tuple(GB+V(0,-.010,.400)),tuple(GB+V(0,-.120,.560)),tuple(GB+V(0,-.290,.610))],[.115,.085,.052,.005],14),'abd',0); gf.add(ell(tuple(GB+V(0,-.350,.615)),(.034,.050,.034)),'abd',0)
gk=T('blase','#e8ffb8',.0070,500,False,.05,0,.8,src='#d8ff9a')
for x,y,z_,r in ((.10,.08,.15,.040),(-.12,.0,.14,.050),(.05,-.12,.15,.034),(-.06,.14,.10,.030),(.17,-.03,.05,.034)): gk.add(ell(tuple(GB+V(x,y,z_)*1.14),(r,r,r)),'abd',0)
# Pfeil der Grabräuber
ho=T('holz','#8a5a30',.0075,500,False,.7,src='#6a4426'); ho.add(cap((-.300,1.020,-.100),(-.520,1.500,-.240),.018,.018),'body'); rf=T('feder','#e0402e',.0080,500,False,.6,src='#ff3a3a')
for a in (0,2.1,4.2): rf.add(tube([(-.480,1.415,-.215),(-.500+.05*np.cos(a),1.480,-.235+.05*np.sin(a)),(-.540+.05*np.cos(a),1.560,-.260+.05*np.sin(a))],[.012,.040,.012],6,((np.sin(a),0,-np.cos(a)),.2)),'body',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='panzer': c=lay(c,(1-q)*.45,(.62,.42,.50)); c=lay(c,np.clip((q-.55)*2,0,1)*.45,(1.28,1.42,1.35)); c=lay(c,np.clip(np.sin(p[:,0:1]*23+z_*9)*np.sin(z_*19-y*11)*3-1.9,0,1)*.4,(.62,.50,.55)); c=lay(c,np.clip((z_-1.9)/.5,0,1)*.5,(.60,.42,.50)); c=lay(c,np.exp(-((ln(p-np.array(GB,float))[:,None]-.24)/.25)**2)*.25,(.85,1.45,.7))
    elif n=='unten': c=lay(c,q*.25,(1.35,1.3,1.2))
    elif n=='gift': c=lay(c,(1-q)*.5,(.45,.85,.6))
    elif n=='augen': c=lay(c,np.clip(1-blob(p*np.array([1,1,1]),tuple(E),(.06,.06,.12))-blob(p,tuple(E*V(-1,1,1)),(.06,.06,.12)),0,1)*.6,(.55,.9,.35))
    elif n=='binde': c=lay(c,(1-q)*.4,(.75,.64,.52))
    return c
OFFEN={'panzer','unten'}
STOFF=dict(panzer='schuppen',unten='schuppen',gold='gold',augen='glut',pupille='glatt',nebenaugen='glut',zahn='horn',mund='haut',lapis='glatt',binde='stoff',gift='glut',blase='glut',holz='holz',feder='haar')
DICHTE=dict(mund=.5)
wichtig=lambda p:(p[:,1]>.55)&(p[:,1]<1.22)&(np.abs(p[:,0])<.46)&(p[:,2]>.85)&(p[:,2]<1.3)
SCHATTEN=(.20,.10,.14)
