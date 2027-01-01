# Rootbeard (Endboss Lumberjack Lodge): uralte Eiche. Knorriges Großvatergesicht mit Wurzelbart und Laubbrauen, Krone von Sommergrün nach Herbstgold, in der Brusthöhle wohnt eine empörte Eule, eingeritztes Herz, Efeu und Baumpilze
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=V(.811,-.585,0); N=V(.585,.811,0); H=V(1.642,1.370,0); E=V(.165,2.600,.400); ER=.080
def strang(P,r,n=12,d=None): return tube([tuple(q) for q in P],r,n,d)
# ---------- Stamm ----------
s=T('rinde','#7d5433',.0145,11000,False,.80,src='#6a4626',tau=.05)
RX=[(.95,.60,.46),(1.20,.53,.41),(1.50,.51,.40),(1.80,.58,.42),(2.05,.60,.41),(2.25,.44,.36)]; ry=lambda y:(np.interp(y,[a for a,_,_ in RX],[b for _,b,_ in RX]),np.interp(y,[a for a,_,_ in RX],[c for _,_,c in RX]))
def stamm(p): a,b=ry(p[...,1]); return smax((np.hypot(p[...,0]/a,p[...,2]/b)-1)*np.minimum(a,b)*.9,np.maximum(.93-p[...,1],p[...,1]-2.30),.08)
s.add(custom(stamm,(0,1.6,0),1.0),'body',0)
AST=V(0,1.420,.34) # Brusthöhle
for i in range(19): # gewundene Rindenstränge
    a0=i*2*pi/19+.1; P=[]
    for y in np.linspace(.96,2.20,7):
        a=a0+.35*np.sin((y-1)*2.2+i*.3)+.10*np.sin(y*9+i*2.); rx,rz=ry(y); q=V(np.sin(a)*rx,y,np.cos(a)*rz)
        if q[2]>.2: dx,dy=q[0]/.235,(y-AST[1])/.300; r=np.hypot(dx,dy); q=q+(V(np.sign(dx)*.10,0,.02) if r<1 and abs(dx)>.0 else 0) # Stränge weichen dem Loch aus
        P.append(q)
    s.add(strang(P,[.085,.072,.064,.070,.066,.070,.050],15),'body',.022)
s.cut(ell((AST[0],AST[1],.480),(.205,.265,.270)),.03)
s.add(tube([tuple(AST+V(np.sin(a)*.235,np.cos(a)*.300,.110-.05*np.sin(a)**2)) for a in np.linspace(0,2*pi,11)],[.060,.070,.055,.066,.058,.070,.060,.072,.056,.066,.060],26),'body',.03) # Wulst um die Höhle
for sd in (1,-1): # Schultern und Arme, knorrig mit Nebenästen
    L='LR'[sd<0]; m=lambda q:(sd*q[0],q[1],q[2])
    s.add(ell(m((.680,2.060,0)),(.300,.280,.290)),'arm'+L,.10)
    for j in range(5): a=j*2*pi/5; d=lambda t:V(0,np.cos(a+t),np.sin(a+t))*.115; s.add(strang([m(V(.520,2.120,0)+d(0)*1.3),m(V(.800,1.990,0)+d(.5)*1.25),m(V(1.160,1.715,0)+d(1.1))],[.125,.100,.088],9),'arm'+L,.025)
    for j in range(5): a=j*2*pi/5+.5; d=lambda t:(N*np.cos(a+t)+V(0,0,1)*np.sin(a+t)); s.add(strang([m(V(1.130,1.740,0)+d(0)*.085),m(V(1.320,1.600,0)+d(.5)*.135),m(V(1.590,1.405,0)+d(1.1)*.095)],[.088,.110,.088],9),'fore'+L,.025)
    s.add(strang([m((1.160,1.800,-.02)),m((1.240,1.980,-.08)),m((1.200,2.130,-.16)),m((1.280,2.260,-.20))],[.085,.055,.036,.006],10),'fore'+L,.05).add(strang([m((1.240,2.010,-.09)),m((1.360,2.090,-.05)),m((1.400,2.200,-.06))],[.034,.026,.005],8),'fore'+L,.02)
    s.add(strang([m((.780,2.240,-.05)),m((.900,2.460,-.12)),m((.860,2.640,-.18)),m((.960,2.800,-.22))],[.110,.070,.046,.006],10),'arm'+L,.06)
h=T('hand','#8f6239',.0125,5200,True,.75,src='#7a5430',tau=.04)
def finger(q0,q1,q2,q3,r): h.add(strang([q0,q1,q2,q3],[r,r*.92,r*.78,.012],12),'fore*',.03).add(ell(tuple(q1),(r*1.16,r*1.16,r*1.16)),'fore*',.02)
h.add(ell(tuple(H+U*.02),(.200,.190,.215),rot(0,0,-.62)),'fore*')
for j,(zz,L) in enumerate(((.145,.44),(.040,.50),(-.075,.49),(-.180,.40))): w=lambda u,n,z_:H+U*u+N*n+V(0,0,z_); finger(w(.06,.06,zz),w(.20,.11,zz*1.25),w(.20+L*.52,.02,zz*1.40),w(.10+L*.95,-.16,zz*1.45),.078)
w=lambda u,n,z_:H+U*u+N*n+V(0,0,z_); finger(w(-.02,-.02,.14),w(.03,-.06,.28),w(.14,-.10,.36),w(.27,-.17,.36),.072)
# ---------- Kopf mit Großvatergesicht ----------
k=T('gesicht','#a67446',.0110,6500,False,.72,src='#8a6036',tau=.04)
k.add(ell((0,2.500,.030),(.400,.400,.360)),'head').add(tube([(0,2.640,.330),(.01,2.520,.460),(.0,2.430,.560),(-.02,2.370,.580)],[.060,.088,.115,.070],12),'head',.04).add(ell((.055,2.400,.540),(.062,.052,.060)),'head',.02).add(ell((-.070,2.395,.535),(.062,.052,.060)),'head',.02).add(ell((.040,2.500,.555),(.030,.034,.026)),'head',.01)
for sd in (1,-1):
    k.add(ell((sd*.215,2.430,.300),(.150,.125,.130)),'head',.05).add(tube([(sd*.020,2.700,.430),(sd*.150,2.740,.440),(sd*.300,2.740,.330),(sd*.420,2.800,.160)],[.050,.075,.062,.018],12),'head',.03)
    e_=(sd*E[0],E[1],E[2]); k.cut(ell(tuple(V(*e_)+V(0,0,.035)),(.100,.082,.085)),.016).add(lid(e_,ER,1,.010,(-.50*sd,1,-.02),.022),'head',.007).add(lid(e_,ER,0,.046,(.12*sd,-1,.1),.020),'head',.009)
    for j in range(3): k.groove(tube([(sd*.255,2.585-.030*j,.380-.02*j),(sd*.330,2.575-.045*j,.300-.02*j),(sd*.380,2.530-.05*j,.200)],[.001]*3,8),.024,.014) # Lachfalten als Holzrisse
    for i in range(4): a=.55+i*.55; k.add(strang([(sd*np.sin(a)*.360,2.220,np.cos(a)*.30),(sd*np.sin(a)*.405,2.480,np.cos(a)*.345),(sd*np.sin(a)*.360,2.800,np.cos(a)*.30)],[.060,.048,.062],9),'head',.025)
for j in range(3): k.groove(tube([(-.20,2.800+.030*j,.345-.03*j),(0,2.820+.034*j,.370-.035*j),(.20,2.805+.030*j,.345-.03*j)],[.001]*3,9),.022,.014)
k.groove(tube([(.10,2.84,.36),(.07,2.74,.44),(.115,2.66,.44)],[.001]*3,8),.02,.012)
mu=T('mund','#3a1a14',.0110,250,False,.6,src='#2a1016'); mu.add(ell((0,2.270,.340),(.150,.055,.090)),'head',0); za=T('zahn','#d9b070',.0085,350,False,.5,src='#e0c080'); [za.add(box((x,2.292-.02*(x>.05),.405),(.030,.030,.016),.010,rot(0,0,x)),'head',0) for x in (-.085,.0,.090)]
T('auge','#fff2c0',.0060,800,False,.05,0,.55,src='#ffc83a').add(ell(tuple(E),ER),'head').add(ell((-E[0],E[1],E[2]),ER),'head')
# ---------- Wurzelbart ----------
b1=T('bart','#c19a62',.0105,8500,False,.78,src='#7a9a4a',tau=.05); b2=T('moosbart','#8fae4c',.0115,4200,False,.85,src='#5a7a34',tau=.05)
for sd in (1,-1): b1.add(strang([(sd*.030,2.330,.500),(sd*.170,2.330,.480),(sd*.330,2.270,.390),(sd*.470,2.330,.270),(sd*.500,2.430,.250)],[.050,.074,.060,.036,.006],15),'head',.02).add(strang([(sd*.030,2.315,.490),(sd*.180,2.270,.470),(sd*.330,2.170,.400),(sd*.440,2.160,.320)],[.040,.060,.046,.006],12),'head',.02)
for i in range(13): # Strähnen, seitlich lang und über der Höhle geteilt
    x=(i-6)/6; L=.34+.34*abs(x)**.8+.05*(i%2); y0=2.215-.01*abs(i-6); z0=.420-.160*x*x; (b2 if i%4==1 else b1).add(strang([(x*.300,y0+.03,z0-.03),(x*.380+.03*np.sin(i*2.),y0-L*.35,z0+.045),(x*.455-.03*np.sin(i*2.),y0-L*.72,z0+.055-.05*abs(x)),(x*.500+.035*np.sin(i*3.),y0-L,z0+.060-.04*abs(x))],[.058,.062,.042,.006],13),'head',.014)
# ---------- Eule in der Höhle ----------
hl=T('hoehle','#3a1f12',.0140,400,False,.85,src='#2a1a10'); hl.add(ell((0,1.420,.225),(.215,.275,.060)),'body',0)
eu=T('eule','#b98a5a',.0085,1900,False,.72,src='#a07a50'); eu.add(ell((0,1.330,.370),(.130,.150,.105)),'body').add(ell((0,1.480,.390),(.135,.110,.105)),'body',.03); [eu.add(tube([(sd*.060,1.555,.400),(sd*.110,1.620,.395),(sd*.150,1.665,.380)],[.036,.026,.004],7),'body',.015) for sd in (1,-1)]; [eu.add(ell((sd*.115,1.330,.385),(.035,.110,.070),rot(0,0,sd*.18)),'body',.008) for sd in (1,-1)]
ew=T('eulenauge','#ffd23a',.0065,600,False,.08,0,.85,src='#ffc83a'); eg=T('eulengesicht','#f2dcb4',.0070,500,False,.7,src='#e0c8a0'); pu=T('pupille','#1a0e10',.0060,300,False,.1,src='#1a121e'); sn=T('schnabel','#f08a24',.0060,250,False,.3,src='#ff9a2a')
for sd in (1,-1): eg.add(ell((sd*.058,1.495,.470),(.064,.062,.028)),'body',.004); ew.add(ell((sd*.056,1.495,.486),(.044,.044,.024)),'body',0); pu.add(ell((sd*.053,1.492,.506),(.020,.022,.012)),'body',0); eu.add(cap((sd*.012,1.515,.505),(sd*.112,1.560,.485),.016,.010),'body',.004)
sn.add(tube([(0,1.475,.490),(0,1.455,.520),(0,1.425,.512)],[.022,.018,.003],7),'body',0)
gl=T('glimmer','#ffe27a',.0080,500,False,.2,0,1.0,src='#ffc83a')
for x,y,zz in ((.145,1.245,.420),(-.150,1.560,.430),(.160,1.600,.400),(-.120,1.220,.430),(-.40,1.16,.50),(.46,1.72,.46)): gl.add(ell((x,y,zz),.018),'body',0)
# ---------- Krone ----------
AE=[[(.10,2.800,.05),(.26,3.020,.10),(.52,3.160,.12),(.74,3.330,.10)],[(-.10,2.800,.05),(-.30,2.990,.06),(-.50,3.200,.10),(-.70,3.270,.12)],[(.02,2.820,-.04),(.06,3.120,-.06),(-.04,3.370,-.02),(.06,3.600,.0)],[(.08,2.780,-.14),(.24,3.000,-.36),(.38,3.230,-.48)],[(-.08,2.780,-.14),(-.26,3.020,-.34),(-.34,3.280,-.46)],[(.30,3.03,.11),(.34,3.22,.26),(.44,3.34,.34)],[(-.32,3.01,.07),(-.36,3.20,.24),(-.30,3.36,.34)]]
for i,P in enumerate(AE): k.add(strang(P,[.130,.090,.062,.030] if len(P)==4 else ([.115,.075,.030] if i<5 else [.055,.040,.015]),12),'head',.05)
LB=[T('laub','#4f9a34',.0155,12000,False,.62,src='#5fa03a',tau=.06),T('laub2','#8cc23c',.0155,11000,False,.60,src='#7ac04a',tau=.06),T('laub3','#f2a62a',.0150,5000,False,.58,src='#ffb52e',tau=.06)]
def blatt(q,o,b,L,w): q=V(*q); o=nz(V(*o)); b=V(*b); b=nz(b-o*(b@o)+V(1e-4,0,0)); return tube([tuple(q),tuple(q+o*L*.38+b*L*.12),tuple(q+o*L*.72+b*L*.08),tuple(q+o*L-b*L*.06)],[w*.42,w,w*.78,.008],7,(tuple(b),.26),.14,2,tuple(b))
def busch(c,r,n,bo_,seed):
    c=V(*c); LB[0].add(ell(tuple(c-V(0,r*.10,0)),(r*.80,r*.66,r*.80)),bo_,.06)
    for i in range(n):
        v=1-(i+.5)/n*1.72; a=i*2.39996+seed; h_=np.sqrt(max(0,1-v*v)); d=V(h_*np.sin(a),v,h_*np.cos(a)); q=c+d*V(r*.84,r*.70,r*.84); hoch=q[1]+.25*np.sin(seed*3+i*1.7); t=LB[2 if hoch>3.50 or (i*7+int(seed*5))%11==0 else 1 if (v>.15 and i%3) else 0]; o=V(0,-1,0)+d*(d[1]+.42)+V(np.cos(a),0,-np.sin(a))*.35*(-1)**i; t.add(blatt(tuple(q-o*r*.25),tuple(o),tuple(d+V(0,.2,0)),r*.82,r*.30),bo_,.004)
for j,(c,r,n) in enumerate((((0,3.560,.02),.34,20),((.74,3.360,.08),.31,18),((-.72,3.330,.10),.31,18),((.40,3.560,-.24),.31,16),((-.38,3.580,-.20),.31,16),((.42,3.390,.34),.26,15),((-.30,3.420,.36),.27,15),((.42,3.240,-.52),.29,14),((-.38,3.270,-.50),.29,14),((.02,3.240,-.46),.30,12))): busch(c,r,n*2-4,'head',j*1.3)
for sd in (1,-1): L='LR'[sd<0]; busch((sd*.94,2.800,-.22),.215,20,'arm'+L,sd*2.); busch((sd*1.27,2.270,-.19),.170,16,'fore'+L,sd*3.)
for sd in (1,-1): # Laubbrauen
    for i in range(4): LB[i%2].add(blatt((sd*(.085+.085*i),2.765+.012*i,.465-.045*i),(sd*.8,.34,.10),(0,.35,1),.215,.058),'head',.008)
ap=T('apfel','#e2392c',.0095,1300,False,.18,src='#ff4a3a')
for x,y,zz in ((.60,3.130,.300),(-.62,3.100,.290),(.10,3.300,.370),(-.14,3.140,.420),(.90,3.170,.060),(-.86,3.120,-.02),(.30,3.060,-.700)): ap.add(ell((x,y,zz),(.078,.074,.078)),'head',0).cut(ell((x,y+.085,zz),(.030,.030,.030)),.02)
# ---------- Baumpilze, Efeu, Herz, Moos ----------
bp=T('baumpilz','#f0a050',.0100,1500,False,.5,src='#d8823a')
for x,y,zz,r,bo_ in ((-.560,1.560,.200,.150,'body'),(-.520,1.340,.260,.115,'body'),(-.545,1.740,.170,.100,'body'),(.560,1.180,.170,.120,'body')): bp.add(custom(lambda p,c=V(x,y,zz),r=r:smax((ln((p-c)/V(r,r*.46,r))-1)*r*.46,c[1]-.02-p[...,1],.014),(x,y,zz),r),bo_,0)
s.groove(tube([(.375,1.930,.34),(.335,1.995,.37),(.290,1.975,.39),(.290,1.915,.40),(.375,1.810,.36)],[.001]*5,13),.030,.015).groove(tube([(.375,1.930,.34),(.430,1.985,.29),(.470,1.945,.25),(.455,1.890,.27),(.375,1.810,.36)],[.001]*5,13),.030,.015) # eingeritztes Herz
ef=T('efeu','#3f8a3e',.0105,3000,False,.55,src='#3f7a2a'); EP=[]
for t in np.linspace(0,1,24): a=-2.4+t*5.2; y=1.02+.20*t+.05*np.sin(a*3); rx,rz=ry(y); EP.append(V(np.sin(a)*(rx+.085),y,np.cos(a)*(rz+.085)))
ef.add(strang(EP,[.020]*24,46),'body',0)
for i in range(1,23,1): o=nz(EP[i]*V(1,0,1)); ef.add(blatt(tuple(EP[i]+o*.015),tuple(V(0,-1,0)+nz(EP[min(23,i+1)]-EP[i])*(.9 if i%2 else -.9)+o*.25),tuple(o),.150,.052),'body',.004)
mo=T('moos','#7fb83c',.0125,3200,True,.88,src='#5fa03a',tau=.04)
for i in range(26): a=i*2.39996; r=np.sqrt(i/26); mo.add(ell(tuple(s.auf((.690+.25*r*np.cos(a),2.36,.25*r*np.sin(a)),-.008)[0]),(.082,.056,.082)),'arm*',.035)
# ---------- Wurzelbeine ----------
be=T('beine','#6f4a2c',.0130,5200,True,.82,src='#6a4626',tau=.04)
be.add(ell((0,.980,0),(.480,.180,.370)),'hip',0).add(cap((.290,1.000,0),(.375,.560,.01),.240,.190),'leg*',.08).add(cap((.375,.560,.01),(.410,.200,.03),.185,.195),'shin*',.05)
for j in range(6): a=j*pi/3; d=lambda t:V(np.cos(a+t),0,np.sin(a+t)); be.add(strang([V(.290,1.020,0)+d(0)*.20,V(.370,.600,.01)+d(.7)*.155],[.070,.062],6),'leg*',.02).add(strang([V(.372,.600,.01)+d(.7)*.155,V(.395,.360,.02)+d(1.2)*.165,V(.410,.150,.03)+d(1.6)*.200],[.062,.060,.070],8),'shin*',.02)
for a,L in ((.0,.36),(.75,.33),(-.75,.33),(1.9,.28),(-1.9,.28),(3.1,.26)): d=V(np.sin(a),0,np.cos(a)); q=V(.415,0,.03); be.add(strang([q+d*.10+V(0,.16,0),q+d*(.14+L*.45)+V(.02*np.sin(a*5),.100,0),q+d*(.14+L*.85)+V(0,.050,0),q+d*(.16+L)+V(0,.020,0)],[.100,.082,.055,.014],11),'shin*',.03)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=p[:,:1]; z_=p[:,2:3]
    if n in('rinde','beine'): c=lay(c,(1-q)*.35,(.62,.55,.62)); m_=np.clip(np.sin(x*6+y*4)*np.sin(z_*7+y*3)*1.6-.35,0,1)*np.clip(up+.35,0,1); c=c*(1-m_*.75)+np.array([.42,.60,.22])*m_*.75; c=lay(c,blob(p,(0,1.42,.40),(.24,.30,.18))*.55,(1.5,1.05,.62))
    elif n=='gesicht': c=lay(c,(1-q)*.35,(.66,.56,.60)); c=lay(c,blob(p,(0,2.42,.56),(.14,.11,.12))*.6,(1.25,.95,.85)); c=lay(c,blob(p,tuple(E),(.13,.11,.12))*.55,(.50,.42,.48)); c=lay(c,np.clip((y-2.85)/.2,0,1)*.45,(.68,.64,.68))
    elif n=='hand': c=lay(c,(1-q)*.35,(.64,.55,.60)); c=lay(c,np.clip((np.abs(x)-1.75)/.3,0,1)*.45,(.55,.50,.52))
    elif n=='bart': c=lay(c,np.clip((2.15-y)/.45,0,1)*.45,(.72,.72,.62)); c=lay(c,(1-q)*.25,(.70,.62,.62))
    elif n in('laub','laub2'): c=lay(c,(1-q)*.45,(.50,.66,.66)); c=lay(c,q*.3,(1.25,1.15,.95))
    elif n=='laub3': c=lay(c,(1-q)*.40,(.85,.48,.40)); c=lay(c,np.clip((3.55-y)/.3,0,1)*.4,(1.0,.72,.6))
    elif n=='baumpilz': r_=np.clip(np.sin(ln(p)*70)*.5+.5,0,1)[:,None]; c=lay(c,r_*.25,(.70,.55,.50)); c=lay(c,np.clip(-up,0,1)*.6,(1.1,1.5,1.9))
    elif n=='eule': c=lay(c,blob(p,(0,1.31,.47),(.08,.10,.06))*.8,(1.35,1.45,1.6)); c=lay(c,(1-q)*.3,(.66,.58,.60))
    elif n=='apfel': c=lay(c,q*.35,(1.1,1.7,1.0))
    return c
auge=lambda p:augen(p,E,ER,'#f09a10',(-.04,-.10,1),.20,'#fff4cc')
OFFEN={'rinde','gesicht','hand','bart','moosbart','laub','laub2','laub3','beine'}
STOFF=dict(rinde='holz',hand='holz',gesicht='holz',mund='holz',zahn='holz',bart='holz',moosbart='stoff',hoehle='holz',eule='haar',eulenauge='glut',eulengesicht='haar',pupille='glatt',schnabel='horn',glimmer='glut',laub='stoff',laub2='stoff',laub3='stoff',apfel='glatt',baumpilz='haut',efeu='stoff',moos='stoff',beine='holz')
DICHTE=dict(auge=1.5,mund=.4,hoehle=.5)
wichtig=lambda p:(p[:,1]>2.15)&(p[:,1]<2.85)&(np.abs(p[:,0])<.40)&(p[:,2]>.22)
SCHATTEN=(.18,.12,.16)
