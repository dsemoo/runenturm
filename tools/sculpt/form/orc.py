# Orc (Gegner "Brute"): roter Oger. Riesiger Unterkiefer mit Hauern, ein Horn gekappt, Irokese mit Knochen, Wagenrad als Schulterplatte, Amboss am Gürtel, Doppelaxt aus Ofenblech
from mob import *
S,T=neu(); EB=(.848,.924,0); H=(1.173,.691,0); U,N=arm(EB,H); SH=(.480,1.190,0)
E=V(.108,1.610,.235); ER=.060
s=T('haut','#d8512e',.0098,8200,True,.44,src='#5f8238',tau=.045)
s.add(ell((0,1.590,.030),(.235,.215,.215)),'head').add(ell((0,1.440,.120),(.285,.150,.200)),'head',.07).add(tube([(-.0,1.380,.300),(.120,1.390,.275),(.225,1.430,.150)],[.070,.072,.050],9),'head',.04) # schmaler Kopf, gewaltiger Kiefer
s.add(ell((0,1.545,.290),(.066,.052,.060)),'head',.025).add(ell((.050,1.535,.270),(.040,.034,.040)),'head',.02).cut(ell((.030,1.522,.335),(.014,.013,.02)),.006)
s.add(tube([(.016,1.680,.235),(.110,1.690,.240),(.205,1.665,.150)],[.042,.054,.026],8),'head',.025)
auge(s,T,E,ER,.002,(-.55,1,0),.034,'#fff0b0')
s.cut(tube([(0,1.455,.335),(.130,1.460,.300),(.235,1.480,.170)],[.014,.018,.010],9),.014)
s.add(tube([(.215,1.590,.000),(.320,1.620,-.030),(.400,1.600,-.070)],[.060,.068,.008],8,((.1,-.2,1),.38)),'head',.025)
s.add(ell((0,1.120,-.010),(.430,.290,.275)),'body',.07).add(ell((0,.800,.060),(.385,.300,.325)),'body',.10).add(ell((.165,1.155,.190),(.185,.135,.115)),'body',.05)
s.add(ell(SH,(.215,.195,.205)),'arm*',.09).add(cap(SH,EB,.165,.130),'arm*',.07).add(ell(tuple((V(*SH)+V(*EB))/2+V(.02,.03,.02)),(.165,.140,.155)),'arm*',.05).add(cap(EB,tuple(V(*H)-U*.10),.140,.150),'fore*',.05)
faust(s,None,H,U,N,1.16)
s.add(cap((.218,.480,0),(.255,.270,.02),.190,.140),'leg*',.07).add(cap((.255,.270,.02),(.265,.110,.01),.130,.115),'shin*',.05).add(ell((.275,.070,.130),(.145,.078,.225)),'shin*',.05).add(ell((0,.500,.010),(.300,.140,.240)),'hip',.07)
for x in (-.085,0,.085): s.add(ell((.275+x,.058,.335-abs(x)*.4),(.052,.050,.060)),'shin*',.014)
ng=T('nagel','#3a2420',.0075,900,True,.35,src='#2c3a1a')
for x in (-.085,0,.085): ng.add(ell((.275+x,.072,.382-abs(x)*.4),(.034,.028,.024)),'shin*',0)
z=T('hauer','#ffe9bd',.0072,1500,True,.32,src='#eee2c4'); z.add(tube([(.135,1.435,.315),(.160,1.520,.355),(.150,1.630,.345)],[.042,.036,.004],9),'head',0).add(tube([(.055,1.440,.345),(.056,1.490,.362)],[.022,.006],4),'head',0).add(tube([(.205,1.460,.230),(.215,1.510,.245)],[.022,.006],4),'head',0)
hr=T('horn','#4a3230',.0085,1500,False,.45,src='#3f434c'); hr.add(tube([(.155,1.760,.040),(.290,1.840,.050),(.375,1.950,.085),(.370,2.060,.130)],[.066,.056,.038,.005],12,None,.08,6),'head',0).add(tube([(-.155,1.760,.040),(-.245,1.812,.045)],[.066,.060],5,None,.08,6),'head',0)
go=T('gold','#eda52a',.0074,2600,False,.24,1,src='#e0a83a'); go.add(reif((-.240,1.809,.045),nz((-1,.58,.05)),.056,.020),'head',0).add(custom(lambda p:(lambda q:np.sqrt((np.hypot(q[...,0],q[...,1])-.052)**2+(q[...,2]-.3*q[...,1])**2)-.014)(p-V(0,1.487,.348)),(0,1.487,.348),.08),'head',0)
for i in range(2): go.add(reif((.355-.05*i,1.560-.0*i,-.050+.012*i),nz((.9,.2,.4)),.032,.010),'head',0)
# ---------- Irokese ----------
ha=T('haar','#2a2238',.0092,3600,False,.7,src='#1c1620',tau=.05)
for i in range(9): u=i/8; q=V(.012*(-1)**i,1.785+.045*np.sin(u*pi)-.10*u*u,.160-.380*u); ha.add(zot(tuple(q),(.06*(-1)**i,1-.55*u,-.35-.75*u),(0,.3,-1),.300-.05*abs(u-.35),.080,.75),'head',.014)
kn=T('knochen','#f2e4c6',.0074,1200,False,.5,src='#eee2c4'); kn.add(tube([(-.115,1.855,-.035),(0,1.862,-.030),(.115,1.855,-.035)],[.024,.020,.024],5),'head',0)
for sd in (-1,1): kn.add(ell((sd*.128,1.877,-.035),(.032,.030,.030)),'head',.006).add(ell((sd*.128,1.836,-.035),(.032,.030,.030)),'head',.006)
# ---------- Wagenrad auf der Schulter, Fellkragen ----------
hz=T('holz','#8a5a32',.0092,4200,False,.66,src='#5a3a24'); st=T('stahl','#6d7894',.0090,5600,False,.36,1,src='#6a7080'); sp=nz((-.60,.72,.10)); C=V(-.560,1.320,.010)
def rad(p): q=p-C; y=q@sp+.16*(ln(q-(q@sp)[...,None]*sp)/.34)**2; u=nz(np.cross(sp,V(0,0,1))); v=np.cross(sp,u); a=np.arctan2(q@v,q@u); l=np.hypot(q@u,q@v); w=np.abs(((a*8/(2*pi))%1)-.5)*2*pi/8*l; return smax(np.minimum(np.minimum(np.abs(l-.285)-.040,l-.085),np.maximum(-(w-(pi/8*l-.030)),l-.28)),np.abs(y-.07)-.030,.012)*.85
hz.add(custom(rad,tuple(C),.37),'armR',0); st.add(custom(lambda p:(lambda q:(lambda l,y:np.hypot(l-.328,(y+.16*(l/.34)**2-.07)*.75)-.024)(ln(q-(q@sp)[...,None]*sp),q@sp))(p-C),tuple(C),.40),'armR',0).add(ell(tuple(C+sp*.095),(.072,.072,.072)),'armR',0).add(tube([tuple(C+sp*.13),tuple(C+sp*.27)],[.040,.004],4),'armR',.01)
for i in range(8): a=i*pi/4+.2; u=nz(np.cross(sp,V(0,0,1))); v=np.cross(sp,u); d=u*np.cos(a)+v*np.sin(a); st.add(ell(tuple(C+d*.285-sp*.010),(.022,.022,.022)),'armR',0)
fz=T('pelz','#6a4a3c',.0100,4200,False,.85,src='#5a3a24',tau=.05)
for i in range(20): a=i/20*2*pi; d=V(np.sin(a),0,np.cos(a)); fz.add(zot((d[0]*.330,1.375-.05*max(0,d[2]),d[2]*.220),(d[0]*.9,-.7,d[2]*.9),tuple(d+V(0,.5,0)),.250 if i%2 else .190,.082,.5),'body',.014)
# ---------- Gurte, Bauchriemen, Schürze ----------
le=T('leder','#5c3624',.0092,3200,False,.62,src='#4a2c1a'); le.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.370,(p[...,2]-.040)/.325)-1)*.34-.022,np.abs(p[...,1]-.615-.04*np.clip(-p[...,2],0,1))-.056,.014),(0,.615,.04),.43),'body',0)
le.add(tube([(-.330,1.340,.190),(-.080,1.090,.330),(.210,.800,.375),(.350,.640,.220)],[.045]*4,20,((.2,.1,1),.42)),'body',0)
go.add(custom(lambda p:smax(np.maximum(np.abs(p[...,0])-.120,np.abs(p[...,1]-.620)-.088)*1.0,np.abs(p[...,2]-.385)-.026,.014),(0,.620,.385),.16),'body',0); st.add(tube([(-.055,.660,.415),(0,.580,.420),(.055,.660,.415)],[.018,.022,.018],7),'body',0)
tu=T('schurz','#c98a2e',.0092,1700,False,.8,src='#6e2a22',tau=.05); tu.add(bahn(0,.190,.580,.170,.060,.100,.300,.290,.060,.018),'hip',0).add(bahn(pi,.200,.580,.200,.060,.100,.300,.260,.0,.018),'hip',0)
q=V(.265,.475,.285); kn.add(ell(tuple(q),(.072,.070,.066)),'hip',0).add(ell(tuple(q+V(.004,-.060,.030)),(.044,.036,.040)),'hip',.02); dk=T('dunkel','#1a1018',.0065,300,False,.8,src='#120c10')
for sd in (-1,1): dk.add(ell(tuple(q+V(sd*.027,.004,.056)),(.018,.020,.014)),'hip',0)
le.add(tube([tuple(q+V(0,.060,0)),tuple(q+V(-.01,.140,-.01))],[.014,.014],4),'hip',0)
ar=T('schiene','#5c3624',.0090,2200,True,.6,src='#5a3a24'); AM=V(*EB)+(V(*H)-V(*EB))*.40; ar.add(mansch(tuple(AM),U,N,.172,.196,.120,.020,9),'fore*',0)
for t_ in (-.105,.105):
    for sd in (1,-1): c=AM+U*t_; st.add(reif((sd*float(c[0]),float(c[1]),0),V(sd*U[0],U[1],0),.186+.10*t_,.0185),'foreL' if sd>0 else 'foreR',0)
for i in range(3): a=(i-1)*.8; d=N*np.cos(a)+V(0,0,1)*np.sin(a); st.add(tube([tuple(AM+d*.185),tuple(AM+d*.300)],[.036,.004],4),'foreL',0)
# ---------- Doppelaxt ----------
w,u_,n_=waffe(H,U,N); hz.add(tube([w(0,0,-.32),w(.012,.010,0),w(-.008,-.008,.35),w(0,0,.78)],[.048,.043,.044,.050],16,None,.10,5,(1,0,0),6),'wep',0); le.add(tube([w(0,0,-.16),w(0,0,.16)],[.053,.053],7,None,.14,9,(1,0,0),40),'wep',0)
P=[(-.070,.20),(-.230,.090),(-.400,.110),(-.520,.260),(-.545,.400),(-.520,.540),(-.400,.690),(-.230,.710),(-.070,.60),(.070,.60),(.230,.710),(.400,.690),(.460,.560),(.420,.470),(.475,.400),(.440,.250),(.400,.110),(.230,.090),(.070,.20)]
st.add(klinge(w,P,.036,u_,n_,.4),'wep',0).add(cap(w(0,0,.17),w(0,0,.63),.078),'wep',.03); [st.add(ell(w(sg*.034,x,zz),(.026,.026,.026)),'wep',0) for sg in (-1,1) for x in (-.20,.20) for zz in (.27,.53)]
gl=T('glut','#ffb02a',.0070,500,False,.3,0,1.,src='#ff5a2a'); gl.add(ell(w(.0,0,.40),(.098,.078,.078)),'wep',0); go.add(reif(w(.072,0,.40),n_,.072,.020),'wep',0).add(reif(w(-.072,0,.40),n_,.072,.020),'wep',0).add(ell(w(0,0,-.35),(.068,.068,.065)),'wep',0).add(tube([w(0,0,.76),w(0,0,.86),w(0,0,.98)],[.055,.040,.004],6),'wep',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='haut':
        c=lay(c,(1-q)*.45,(.62,.48,.60)); c=lay(c,q*.25,(1.18,1.25,1.15)); c=lay(c,blob(p,(0,.80,.36),(.26,.24,.2))*.5,(1.18,1.55,1.5)); c=lay(c,blob(p,(0,1.40,.30),(.24,.07,.15))*.4,(1.12,1.35,1.3)); c=lay(c,blob(p,tuple(E),(.095,.08,.09))*.5,(.50,.38,.50))
        m=((np.abs(y-1.570-.35*(x-.15))<.016)|(np.abs(y-1.535-.35*(x-.15))<.012))&(x>.125)&(x<.245)&(z_>.05)|((np.abs(np.hypot(p[:,:1]-.02,y-.83)-.120)<.014)&(z_>.2)); c=np.where(m,np.array([.96,.90,.78]),c)
    elif n=='haar': c=lay(c,np.clip((y-1.90)/.12,0,1)*.9,(3.6,1.5,.9))
    elif n=='pelz': c=lay(c,(1-q)*.5,(.55,.48,.5))
    elif n=='holz': c=lay(c,np.clip(np.sin(p[:,:1]*60+y*45+z_*20)*.5+.1,0,1)*.3,(.62,.55,.5))
    elif n=='stahl': c=lay(c,q*.25,(1.3,1.3,1.4)); c=lay(c,(1-q)*.2,(.7,.65,.75))
    elif n=='schurz': c=np.where((np.abs(y-.245)<.016),np.array([.55,.16,.12]),c); c=lay(c,(1-q)*.25,(.65,.55,.55))
    return c
auge=lambda p:augen(p,E,ER,'#ffcf2a',(-.08,-.10,1),.20,'#fff0b0')
OFFEN={'schurz'}
STOFF=dict(haut='haut',nagel='horn',hauer='horn',horn='horn',gold='gold',haar='haar',knochen='horn',holz='holz',stahl='eisen',pelz='haar',leder='leder',schurz='stoff',dunkel='glatt',schiene='leder',glut='glut')
DICHTE=dict(auge=1.5,dunkel=.4)
wichtig=lambda p:(p[:,1]>1.36)&(p[:,1]<1.74)&(np.abs(p[:,0])<.26)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.20,.11,.20)
