# Marrow, der Knochen-Minotaurus: Stierschädel, Seelenfeuer hinter den Rippen, zerfetzter Umhang, Runen-Zweihänder (4 m davor)
from form import *
S={}
def T(n,*a,**k): S[n]=Ton(n,*a,**k); return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); AR=rot(0,0,-.625); g=.90; HG=tuple(V(.967,.706,0)+U*.012)
nz=lambda a:a/ln(a)
# ---------- Knochen ----------
s=T('knochen','#ece2c6',.0066,8200,True,.48,tau=.024)
# Schädel: hohe Stirn, Jochbein, langer Nasenrücken
s.add(ell((0,1.505,.095),(.225,.195,.215)),'head').add(tube([(0,1.475,.24),(0,1.400,.400),(0,1.335,.545)],[.165,.122,.104],12,((1,0,0),1.)),'head',.06)
s.add(tube([(.020,1.585,.300),(.110,1.590,.330),(.205,1.615,.265),(.262,1.620,.150)],[.034,.056,.056,.040],10),'head',.03) # zorniger Brauenbogen
s.add(tube([(.085,1.385,.385),(.185,1.405,.300),(.240,1.470,.170)],[.040,.050,.044],9),'head',.03) # Jochbein
s.add(tube([(0,1.560,.300),(0,1.475,.430),(0,1.405,.560)],[.030,.030,.026],9),'head',.035).add(ell((.062,1.330,.560),(.062,.058,.060)),'head',.03)
s.cut(ell((.126,1.495,.345),(.090,.076,.110),rot(.1,.25,.28)),.016).cut(ell((.047,1.365,.630),(.031,.046,.050),rot(.3,.2,.35)),.012)
s.cut(ell((.200,1.395,.175),(.060,.042,.11)),.02)
for P in ([(.055,1.690,.145),(.085,1.640,.245),(.060,1.610,.285),(.085,1.585,.315)],[(.150,1.400,.440),(.120,1.430,.430),(.110,1.470,.420)]): s.groove(tube(P,[.001]*len(P),8),.008,.0065) # Risse
s.add(cap((0,1.20,-.01),(0,1.44,.05),.072,.085),'head',.03)
# Oberkiefer-Zähne im Schädel verankert, Unterkiefer
k2=T('kiefer','#ece2c6',.0058,1500,True,.48); k2.add(tube([(0,1.195,.545),(.072,1.200,.500),(.112,1.235,.360),(.150,1.330,.200)],[.052,.050,.044,.040],12),'head',0).add(ell((0,1.190,.47),(.085,.045,.10)),'head',.03)
z=T('zahn','#fff6dc',.0045,1000,True,.32)
for x,zz,a in ((.024,.622,0),(.070,.595,.5),(.100,.535,1.2),(.110,.465,1.45)): z.add(box((x,1.255,zz-.01),(.021,.034,.014),.009,rot(0,a,0)),'head',0)
for x,zz,a in ((.022,.580,0),(.064,.552,.55),(.092,.495,1.2)): z.add(box((x,1.232,zz-.01),(.019,.026,.013),.009,rot(0,a,0)),'head',0)
T('dunkel','#140c16',.008,500,True,.9).add(ell((0,1.485,.19),(.185,.120,.170)),'head').add(ell((0,1.300,.44),(.080,.075,.125)),'head',.03)
# Wirbelsäule, Rippen, Becken
for y in (.60,.68,.76,.84): s.add(ell((0,y,-.085),(.060,.034,.060)),'body',.012).add(ell((0,y-.005,-.160),(.020,.022,.040)),'body',.014)
for i,y in enumerate((.865,.765,.670)):
    w=1-.10*i; s.add(tube([(.02,y+.030,-.120),(.190*w,y+.030,-.115),(.290*w,y+.012,.010),(.215*w,y-.018,.160),(.060,y-.040,.222)],[.030,.036,.037,.036,.030],14,((0,1,0),1.15)),'body',.012)
s.add(ell((.125,.560,-.01),(.130,.085,.125)),'hip',.02).add(ell((0,.545,-.02),(.12,.07,.12)),'hip',.03)
# Arme und Beine: richtige Röhrenknochen mit Gelenkköpfen
def roehre(a,b,r,bone,k=.022): a,b=V(*a),V(*b); m=(a+b)/2; s.add(tube([tuple(a),tuple(a*.75+b*.25),tuple(m),tuple(a*.25+b*.75),tuple(b)],[r*1.35,r*.92,r*.80,r*.92,r*1.30],12),bone,k)
roehre((.43,1.09,0),(.700,.897,0),.068,'arm*'); s.add(ell((.43,1.09,0),(.10,.10,.10)),'arm*',.02).add(ell((.700,.893,.032),(.056,.056,.050)),'arm*',.016).add(ell((.700,.893,-.032),(.056,.056,.050)),'arm*',.016)
for dz in (-.038,.038): s.add(tube([(.715,.886,dz*.8),(.830,.800,dz*1.25),(.945,.720,dz*.9)],[.048,.040,.050],9),'fore*',.014)
faust(s,None,HG,U,N,g)
roehre((.215,.50,0),(.258,.285,0),.072,'leg*'); s.add(ell((.258,.283,.022),(.082,.066,.076)),'leg*',.018).add(ell((.262,.262,.085),(.050,.050,.034)),'shin*',.014); roehre((.262,.255,0),(.282,.105,0),.062,'shin*')
# ---------- Hufe mit Fesselhaar ----------
hf=T('huf','#3a3440',.0062,1000,True,.36); 
for x,a in ((.232,-.10),(.340,.18)): hf.add(ell((x,.050,.125),(.060,.062,.140),rot(-.16,a,0)),'shin*',0)
hf.add(ell((.285,.060,-.01),(.110,.066,.100)),'shin*',.03).both(custom(lambda p:-(p[...,1]-.0),(.28,.1,.05),.4),.008)
# ---------- Hörner ----------
ho=T('horn','#4a3c3a',.0070,1700,True,.40); HP=[(.165,1.590,.075),(.380,1.600,.060),(.590,1.640,.095),(.705,1.775,.190),(.700,1.930,.260)]; ho.add(tube(HP,[.098,.092,.072,.044,.004],18),'head',0)
Hc=curve(HP,41)
for i in range(6,30,3): d=nz(Hc[i+1]-Hc[i-1]); rr=.098-.0030*i+.004*np.sin(i*2.); ho.groove(reif(tuple(Hc[i]),d,max(.03,rr),.001),.006,.010)
# ---------- Dunkler Stahl ----------
st=T('stahl','#4d5c7c',.0062,4600,True,.32,1); st.src='#5d6b84'
def brust(p): # Brustplatte: geschmiedete Flächen mit Mittelgrat, unten spitz zulaufend
    q=p.copy(); x=np.abs(q[...,0]); d=ell((0,1.040,.000),(.425,.250,.290))[0](q); d=smin(d,ell((.170,1.065,.150),(.215,.165,.145),rot(.1,.35,-.1))[0](np.stack([x,q[...,1],q[...,2]],-1)),.035); un=(.845+.42*x-.25*np.maximum(-.05-q[...,2],0))-q[...,1]; d=d-.016*np.exp(-(x/.030)**2)*(q[...,2]>0); return smax(smax(d,un,.014),q[...,1]-1.235,.03)
st.add(custom(brust,(0,1.03,0),.50),'body',0)
st.groove(tube([(.04,.985,.34),(.16,.965,.315),(.30,1.01,.215),(.40,1.09,.08)],[.001]*4,10),.014,.014)
An=V(np.sin(.55),np.cos(.55),0); PS=V(.455,1.130,0)
st.add(schale(PS,(.262,.248,.272),.017,An,.050),'arm*',0).add(schale(PS-An*.055,(.290,.272,.300),.015,An,-.050,.085),'arm*',0).add(schale(PS-An*.115,(.300,.280,.312),.014,An,-.055,.040),'arm*',0)
st.add(mansch(tuple(V(.838,.797,0)),U,N,.142,.168,.092,.017,8),'fore*',0) # Stulpe
SU=nz(V(.13,-.99,0)); SN=V(.99,.13,0); st.add(mansch((.272,.185,.0),SU,SN,.128,.150,.085,.016,8),'shin*',0).add(tube([(.266,.300,.105),(.268,.235,.140),(.276,.120,.140)],[.030,.036,.018],8),'shin*',.02)
for a,w in ((1.05,.125),(1.75,.115)): st.add(bahn(a,w,.575,.330,.055,.0,.300,.235,.0,.016),'hip',0)
# Stirnhelm
HC=(0,1.505,.085); HX=nz(V(0,.94,-.34)); st.add(schale(HC,(.250,.222,.245),.016,HX,.070),'head',0).add(tube([(0,1.655,.285),(0,1.610,.345),(0,1.555,.368)],[.040,.034,.008],8,((0,.3,1),.5)),'head',.014)
# ---------- Gold ----------
gd=T('gold','#c9963a',.0056,6400,True,.28,1)
def saum(p): x=np.abs(p[...,0]); un=(.845+.42*x-.25*np.maximum(-.05-p[...,2],0))-p[...,1]; return np.sqrt(np.minimum(np.abs(brustd(p)),9)**2+(un*.92)**2)-.021
def brustd(p): x=np.abs(p[...,0]); d=ell((0,1.040,.000),(.425,.250,.290))[0](p); return smin(d,ell((.170,1.065,.150),(.215,.165,.145),rot(.1,.35,-.1))[0](np.stack([x,p[...,1],p[...,2]],-1)),.035)-.006
gd.add(custom(saum,(0,.95,0),.50),'body',0).add(reif(PS+An*.050,An,.262,.021,.8),'arm*',0).add(reif(PS-An*.105,An,.293,.022,.8),'arm*',0).add(reif(PS-An*.170,An,.300,.020,.8),'arm*',0)
for u,r in ((-.092,.142),(.092,.168)): gd.add(reif(tuple(V(.838,.797,0)+U*u),U,r+.004,.021),'fore*',0)
gd.add(reif(tuple(V(.272,.185,0)-SU*.083),SU,.130,.018),'shin*',0)
for k in range(4): a=k*pi/2+.5; t1=V(An[1],-An[0],0); gd.add(ell(tuple(PS-An*.030+(t1*np.cos(a)+V(0,0,1)*np.sin(a))*.300),.024),'arm*',.003)
hr=V(*HC)+HX*.070; HY=nz(np.cross(V(1,0,0),HX)); gd.add(custom(lambda p:(lambda q:np.sqrt((np.sqrt(q[...,0]**2+(q@HY*1.02)**2)-.240)**2+(q@HX*.75)**2)-.024)(p-hr),tuple(hr),.30),'head',0)
for i,r in ((13,.084),(17,.078)): gd.add(reif(tuple(Hc[i]),nz(Hc[i+1]-Hc[i-1]),r,.021,.7),'head',0)
gd.add(reif((0,1.262,.645),nz(V(0,.45,.89)),.068,.0165),'head',0)
gd.add(box((0,1.065,.318),(.085,.105,.030),.010,rot(.02),.060),'body',0).cut(box((0,1.065,.345),(.052,.070,.03),.008,rot(.02),.040),.006)
gd.add(ell((0,.565,.235),(.085,.085,.035)),'hip',0).add(reif((0,.565,.240),V(0,0,1),.080,.018),'hip',.004)
# ---------- Seelenlicht ----------
gl=T('glut','#4fe0ff',.0055,2300,True,.2,0,1)
gl.add(ell((.128,1.488,.318),(.050,.046,.040)),'head',0).add(ell((0,.755,.02),(.135,.150,.105)),'body',0).add(ell((0,1.065,.333),(.042,.058,.022)),'body',0).add(ell((0,.565,.265),(.040,.040,.020)),'hip',0).add(ell((.272,.215,.166),(.026,.040,.014)),'shin*',0)
# ---------- Stacheln, Mähne ----------
sp=T('dorn','#ece2c6',.0056,800,True,.42)
for a,zz,L in ((.50,0,.215),(.62,.62,.160),(.62,-.62,.160)): d=V(np.sin(.45+a*.6)*np.cos(zz),np.cos(.45+a*.6)*np.cos(zz),np.sin(zz)); c=PS+d*.240; sp.add(tube([tuple(c),tuple(c+d*L*.55),tuple(c+d*L+V(-.02,.045,0))],[.056,.040,.004],9),'arm*',0)
m1=T('maehne','#1e3a5c',.0062,1900,False,.6,tau=.03); m2=T('maehne2','#2f7fae',.0062,1500,False,.6)
for i in range(9): # Helmbusch, nach hinten fallend bis in den Nacken
    a=-.55+i*.34; c=V(0,1.505+.222*np.cos(a),.085-.235*np.sin(a)); o=V(0,np.cos(a*.9-.1),-np.sin(a*.9-.1)); b=V(0,o[2],-o[1]); L=(.270,.300,.300,.285,.265,.245,.225,.205,.185)[i]; w=.032*(-1)**i
    (m2 if i%2 else m1).add(tube([tuple(c-o*.05),tuple(c+o*L*.42+V(w,0,0)),tuple(c+o*L*.76+V(w*1.6,0,0)+b*.045),tuple(c+o*L*.92+V(w*1.3,0,0)+b*.125)],[.074,.098,.072,.004],11,((1,0,0),.74),.20,5,(1,0,0),.4),'head',.010)
for sd in (1,-1):
    for x,zz in ((.215,.060),(.345,.065),(.285,-.085)): m1.add(tube([(sd*x,.165,zz*.7),(sd*(x+(x-.28)*.35),.115,zz*1.15),(sd*(x+(x-.28)*.7),.045,zz*1.5)],[.040,.046,.005],8,None,.15,5,(0,0,1)),'shin'+'LR'[sd<0],.01)
# ---------- Umhang und Schurz ----------
um=T('umhang','#1e3a5c',.0085,2600,False,.75,tau=.07)
def tuch(lo,hi):
    def f(p):
        y=p[...,1]; x=p[...,0]; u=np.clip((1.16-y)/1.0,0,1.05); z0=-.275-.20*u**1.2+(.030+.030*u)*np.cos(x*17+1.2*np.sin(y*3))*(.25+u); w=.340+.20*u; rag=.175+.085*(np.abs(((x*5.3+.3)%1)-.5)*2)**.7+.05*np.sin(x*9+1); e=np.abs(p[...,2]-z0)-.0145; d=smax(smax(e,np.abs(x)-w,.012),np.maximum(rag-y,y-1.165),.012); loch=np.minimum(ln((p-V(.27,.42,0))*V(1,.55,0))-.030,ln((p-V(-.20,.33,0))*V(1,.5,0))-.024); return smax(smax(d,-loch,.01),np.maximum(lo-y,y-hi),.0)*.75
    return custom(f,(0,.68,-.38),.85)
um.add(tuch(.655,2),'cape',0).add(tuch(-1,.66),'cape2',.004)
for sd in (1,-1): um.add(tube([(sd*.33,1.235,.02),(sd*.34,1.245,-.13),(sd*.22,1.170,-.265)],[.050,.056,.050],9),'body',.02)
um.add(tube([(-.30,1.165,-.262),(0,1.185,-.300),(.30,1.165,-.262)],[.042,.048,.042],10),'body',.02)
tc=T('tuch','#1e3a5c',.0062,1000,True,.72); tc.add(bahn(0,.125,.560,.085,.040,.075,.27,.215,.0,.014),'hip',0)
gu=T('guertel','#2a1a12',.0062,1300,True,.6); gu.add(ring(.565,.262,.222,.045,.022,.0),'hip',0)
# ---------- Zweihänder ----------
W0=V(-.967,.706,4.02)+V(-.811,-.585,0)*.012; UW=V(-.811,-.585,0); NW=V(-.585,.811,0); w3=lambda n,u,z_:tuple(W0+NW*n+UW*u+V(0,0,z_)); RW=rot(0,0,float(np.arctan2(UW[1],UW[0])))
wi=T('griff','#2a1a12',.0056,900,False,.62)
for k in range(10): wi.add(reif(w3(0,0,-.235+k*.050),nz(V(0,.18,1)),.040,.023,.85),'wep',.006)
sw=T('klinge','#a9b6cf',.0070,2600,False,.24,1); sw.src='#b8c4d8'
def klinge(p):
    q=p-W0; u=q@UW; n=q@NW; zz=q[...,2]; w=.150+.045*np.clip((zz-.3)/1.3,0,1); d=np.maximum(np.abs(u)-w,.27-zz); d=smax(d,(zz-1.86)*.80+np.abs(u-.03)*.62*1.1-.0,.012)
    for uu,zk,r in ((.215,.78,.050),(-.205,1.12,.042),(.245,1.40,.058),(-.190,.58,.030)): d=smax(d,-(np.sqrt((u-uu)**2+((zz-zk)*.8)**2)-r),.006) # Scharten
    t=np.clip(.040-.30*np.clip(np.abs(u)-(w-.085),0,1),.005,.04)-.012*np.exp(-(u/.045)**4)*(zz<1.50)*(zz>.36); return smax(d,np.abs(n)-t,.005)*.8
sw.add(custom(klinge,w3(0,0,1.06),.88),'wep',0)
sg=T('schwertgold','#c9963a',.0060,1800,False,.28,1)
sg.add(tube([w3(0,-.335,.395),w3(0,-.240,.265),w3(0,0,.235),w3(0,.240,.265),w3(0,.335,.395)],[.006,.054,.062,.054,.006],18),'wep',0).add(box(w3(0,0,.262),(.105,.075,.062),.012,RW,.035),'wep',.012).add(ell(w3(0,0,-.300),(.078,.078,.072)),'wep',0).add(reif(w3(0,0,-.245),V(0,0,1),.048,.018),'wep',0)
ru=T('rune','#4fe0ff',.0055,1500,False,.25,0,1); 
for sn in (1,-1):
    ru.add(ell(w3(sn*.072,0,.262),(.034,.034,.040)),'wep',0); P=lambda a,b_:w3(sn*.0285,a,b_)
    for k,zz in enumerate((.50,.74,.98,1.22,1.44)):
        for A_,B_ in ([((0,-.075),(0,.075)),((0,.02),(.042,.065)),((0,-.03),(.042,.015))],[((-.036,-.07),(.036,0)),((.036,0),(-.036,.07))],[((0,-.075),(0,.075)),((0,.045),(-.042,0)),((0,.045),(.042,0))])[k%3]: ru.add(cap(P(A_[0],zz+A_[1]),P(B_[0],zz+B_[1]),.0135),'wep',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; z_=p[:,2:3]
    if n in('knochen','kiefer','dorn','zahn'):
        c=lay(c,np.clip(-up,0,1)*.50,(.80,.66,.62)); c=lay(c,np.clip(up,0,1)*.30,(1.04,1.05,1.14)); c=lay(c,np.clip((.95-y)/.9,0,1)*.40,(.86,.78,.80))
        if n=='knochen':
            f=blob(p,(.126,1.495,.335),(.115,.095,.10))*.75; c=lay(c,f,(.50,.36,.44)); f=blob(p,(.126,1.49,.37),(.085,.070,.07))*.45; c=c*(1-f)+np.array([.31,.88,1.])*f # Schein um die Augen
            f=np.clip(1.25-np.sqrt(((p-np.array([0,.755,.02]))**2).sum(1))[:,None]/.22,0,1)*.45*((y<.93)&(y>.56)); c=c*(1-f)+c*np.array([.42,1.0,1.12])*f; c=lay(c,blob(p,(0,1.34,.60),(.12,.06,.08))*.4,(.74,.58,.56))
        if n=='dorn': c=lay(c,np.clip((1.36-y)/.10,0,1)*.5,(.70,.55,.50))
    elif n=='horn': t=np.clip((np.abs(p[:,:1])-.18)/.50,0,1)**1.2; c=c*(1-t*.75)+np.array([.90,.80,.64])*t*.75; c=lay(c,np.clip(-up,0,1)*.4,(.60,.52,.62))
    elif n=='huf': c=lay(c,np.clip(up,0,1)*.4,(1.35,1.3,1.35))
    elif n in('stahl','klinge'): c=lay(c,np.clip(up,0,1)*.35,(1.25,1.24,1.18)); c=lay(c,np.clip(-up,0,1)*.45,(.58,.56,.86))
    elif n in('gold','schwertgold'): c=lay(c,np.clip(up,0,1)*.4,(1.14,1.24,1.5)); c=lay(c,np.clip(-up,0,1)*.5,(.78,.50,.48))
    elif n in('umhang','tuch'): c=lay(c,np.clip((.55-y)/.5,0,1)*.6,(.70,.62,.95)); c=lay(c,np.clip(up,0,1)*.4,(1.3,1.3,1.2)); c=lay(c,np.clip((y-.9)/.3,0,1)*.5,(1.25,1.30,1.28))
    elif n in('maehne','maehne2'): c=lay(c,np.clip((y-1.72)/.15,0,1)*.6,(1.35,1.45,1.35))
    elif n in('glut','rune'):
        if n=='glut': f=np.clip(blob(p,(.128,1.488,.358),(.030,.028,.03))+blob(p,(0,.80,.10),(.07,.08,.08))*.6,0,1)*.35; c=c*(1-f)+f
    if n=='klinge': q=p-W0.astype(float); u=np.abs(q@UW.astype(float))[:,None]; zz=q[:,2:3]; f=np.clip((u-(.065+.045*np.clip((zz-.3)/1.3,0,1)))/.02,0,1); c=c*(1-f*.55)+np.array([.92,.96,1.])*f*.55
    return c
OFFEN={'umhang','guertel'}
STOFF=dict(knochen='horn',kiefer='horn',dorn='horn',zahn='glatt',horn='horn',huf='horn',stahl='eisen',klinge='eisen',gold='gold',schwertgold='gold',maehne='haar',maehne2='haar',umhang='stoff',tuch='stoff',guertel='leder',griff='leder')
DICHTE=dict(dunkel=.4,klinge=.75,rune=.7,umhang=.6,griff=.7,glut=.7)
wichtig=lambda p:(p[:,1]>1.18)&(np.abs(p[:,0])<.26)&(p[:,2]>.1)&(p[:,2]<1)
SCHATTEN=(.22,.18,.30)
