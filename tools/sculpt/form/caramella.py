# Caramella (Endboss Zuckerturm): bittere Zuckerkönigin. Dreistöckige Torte als Rock, aus der ein Stück fehlt, Zuckerwatte-Turmfrisur, Macaron-Schnecken, Karamellkrone, zersprungener Riesenlolli als Zepter
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=nz(V(.309,-.221,0)); N=V(-U[1],U[0],0); H=V(1.004,1.416,0); E=V(.140,2.285,.268); ER=.082
# ---------- Kopf und Arme aus Marzipan ----------
s=T('haut','#ffd2c2',.0078,7200,True,.42,src='#ffd8c0',tau=.03)
s.add(ell((0,2.330,.010),(.325,.320,.305)),'head').add(ell((0,2.150,.085),(.215,.165,.200)),'head',.08).add(ell((0,2.045,.185),(.072,.062,.070)),'head',.05).add(ell((.170,2.170,.170),(.105,.085,.090)),'head',.05)
s.add(tube([(0,2.300,.300),(0,2.235,.335),(0,2.205,.362)],[.020,.026,.030],7),'head',.03)
s.add(tube([(.050,2.365,.300),(.140,2.400,.300),(.245,2.450,.240)],[.024,.036,.020],9),'head',.025).cut(ell(tuple(E+V(0,0,.04)),(.090,.080,.070)),.016)
s.add(lid(E,ER,1,.022,(-.42,1,-.02),.020),'head',.006).add(lid(E,ER,0,.052,None,.018),'head',.006)
s.add(cap((0,1.800,-.010),(0,2.060,.010),.085,.080),'head',.04).add(ell((0,1.760,0),(.255,.110,.145)),'body',.05)
s.add(rk_:=tube([(.300,1.835,0),(.500,1.760,0),(.695,1.637,0)],[.100,.080,.072],9),'arm*',.03).add(tube([(.695,1.637,0),(.860,1.520,0),(.960,1.447,0)],[.072,.070,.060],7),'fore*',.02)
s.cut(tube([(0,2.108,.262),(.070,2.112,.262),(.140,2.145,.235),(.175,2.185,.205)],[.030,.030,.024,.008],10),.008)
kr=T('kralle','#ff5a9c',.0060,900,True,.10,.1,.15,src='#ff5aa8'); hs=T('handschuh','#5a2038',.0070,2600,True,.30,src='#7f2d54',tau=.02); faust(hs,kr,tuple(H),U,N,.82)
hs.add(tube([tuple(H-U*.300),tuple(H-U*.180),tuple(H-U*.060)],[.088,.078,.066],8),'fore*',.03)
mu=T('mund','#3a0a20',.0060,260,True,.4,src='#2a1016'); mu.add(ell((0,2.120,.205),(.150,.040,.030)),'head',0)
z=T('zahn','#fffaf0',.0050,900,True,.12,src='#ffffff')
for i,(x,L) in enumerate(((.024,.034),(.068,.052),(.108,.030))): z.add(tube([(x,2.136+x*x*1.6,.262-x*x*1.5),(x,2.136-L+x*x*1.6,.272-x*x*1.5)],[.022,.005],5),'head',0)
lp=T('lippe','#c8164e',.0055,1100,True,.14,src='#e01a5a'); lp.add(tube([(0,2.140,.288),(.035,2.150,.290),(.100,2.160,.266),(.185,2.215,.205)],[.014,.020,.016,.004],12),'head',.01).add(tube([(0,2.082,.272),(.060,2.086,.268),(.130,2.125,.240),(.185,2.212,.205)],[.022,.020,.014,.004],12),'head',.01)
T('auge','#fff4e8',.0048,900,True,.05,0,.30,src='#c82ae0').add(ell(tuple(E),ER),'head')
sc=T('schoko','#4a2216',.0070,3200,True,.20,src='#3a2416',tau=.02)
sc.add(tube([(.060,2.415,.322),(.150,2.465,.318),(.270,2.540,.232)],[.010,.022,.006],10),'head',.01) # Brauen
for i,a in enumerate((.10,.45,.80)): q=E+V(np.cos(a)*.088,np.sin(a)*.070+.012,.028-.02*i*0); sc.add(tube([tuple(q),tuple(q+V(.050*np.cos(a)+.02,.050*np.sin(a)+.012,.012)),tuple(q+V(.075*np.cos(a)+.03,.075*np.sin(a)+.045,.005))],[.012,.009,.003],6),'head',.004) # Wimpern
# ---------- Korsett aus Schokotafel ----------
sc.add(custom(lambda p:smax((np.hypot(p[...,0]/1.15,p[...,2]/.92)-np.interp(p[...,1],[1.10,1.22,1.38,1.58,1.74],[.245,.190,.185,.232,.200]).astype(F))*.85,np.maximum(1.10-p[...,1],p[...,1]-1.735+.07*np.clip(1-np.abs(p[...,0])/.10,0,1)*(p[...,2]>0)),.018),(0,1.42,0),.45),'body',0)
for x in (.0,.105): sc.groove(tube([(x,1.720,.235-x*.35),(x*.86,1.560,.222-x*.35),(x*.72,1.380,.178-x*.3),(x*.82,1.200,.188-x*.3)],[.001]*4,12),.020,.014)
for y in (1.265,1.395,1.530,1.655): sc.groove(custom(lambda p,y=y:np.sqrt((p[...,1]-y)**2+(np.hypot(p[...,0]/1.15,p[...,2]/.92)-np.interp(y,[1.10,1.22,1.38,1.58,1.74],[.245,.190,.185,.232,.200]))**2),(0,y,0),.30),.018,.012)
# ---------- Torte als Rock, ein Stück herausgeschnitten ----------
A0=.62; WG=.30 # Schnitt: Richtung und halbe Öffnung (rechts vorn)
def keil(p): a=np.arctan2(p[...,0],p[...,2])-A0; r=np.hypot(p[...,0],p[...,2]); return np.maximum((np.abs(a)-WG)*r,.300-r)
to=T('torte','#ff8fc0',.0120,6500,False,.50,src='#ff5aa8',tau=.05); TI=((.120,.500,.780),(.480,.840,.590),(.820,1.150,.400))
for i,(y0,y1,r) in enumerate(TI):
    f=lambda p,y0=y0,y1=y1,r=r:smax(np.hypot(p[...,0],p[...,2])-r,np.abs(p[...,1]-(y0+y1)/2)-(y1-y0)/2,.040)
    to.add(custom((lambda p,f=f:smax(f(p),-keil(p),.006)) if i<1 else f,(0,(y0+y1)/2,0),r*1.2),'hip',0)
gu=T('guss','#fff6ea',.0100,8500,False,.28,src='#fff4fa',tau=.04) # Zuckerguss läuft über jede Stufe
def decke(y1,r,w,h0,sd):
    def f(p): a=np.arctan2(p[...,0],p[...,2]); rr=np.hypot(p[...,0],p[...,2]); L=h0*(.50+.34*np.sin(a*w+sd)+.22*np.sin(a*(w*2+1)+sd*2)); return smax(np.sqrt(np.maximum(rr-(r-.03),0)**2+np.maximum(p[...,1]-y1+.02,0)**2)-.055,y1-L-p[...,1],.030)
    return f
for i,(y0,y1,r) in enumerate(TI):
    f=decke(y1,r,7-i,.23-.03*i,i*2.); gu.add(custom((lambda p,f=f:smax(f(p),-keil(p),.010)) if i<1 else f,(0,y1,0),r*1.3),'hip',0)
    n=int(r*36)
    for k in range(n):
        a=k*2*pi/n
        if i<1 and abs(((a-A0+pi)%(2*pi))-pi)<WG+.04: continue
        gu.add(ell((np.sin(a)*(r+.018),y0+.030,np.cos(a)*(r+.018)),(.050,.044,.050)),'hip',.012) # Sahnetupfen am Fuß der Stufe
be=T('beere','#e0153c',.0090,2200,False,.12,0,.10,src='#e01a5a'); bt=T('blattgruen','#4f9a33',.0080,500,False,.5,src='#4a8a2a')
for i,(y0,y1,r) in enumerate(TI[:2]):
    for k in range(7-i*2):
        a=k*2*pi/(7-i*2)+.35*i+.05+(.62 if i==0 else 0)+pi/7*(i==0); rr=(TI[i+1][2]+r)/2+.015; c_=V(np.sin(a)*rr,y1+.080,np.cos(a)*rr)
        if i==0 and abs(((a-A0+pi)%(2*pi))-pi)<WG+.06: continue
        gu.add(ell(tuple(c_-V(0,.045,0)),(.082,.040,.082)),'hip',.015)
        if k%2==0: be.add(ell(tuple(c_+V(0,.020,0)),(.064,.060,.064)),'hip',0); bt.add(tube([tuple(c_+V(0,.070,0)),tuple(c_+V(.025,.125,0)),tuple(c_+V(.070,.150,.02))],[.008,.009,.005],5),'hip',0)
        else: be.add(tube([tuple(c_+V(0,-.02,0)),tuple(c_+V(0,.050,0)),tuple(c_+V(0,.105,0))],[.058,.046,.010],6),'hip',0)
sh=T('schuh','#e8447e',.0085,900,True,.14,src='#ff5aa8'); sh.add(tube([(.244,.120,-.080),(.250,.085,.100),(.258,.062,.290)],[.090,.085,.050],8),'shin*').add(cap((.244,.30,-.02),(.244,.10,-.05),.075,.085),'shin*',.04)
# ---------- Sahnerosetten als Schultern und Kragen ----------
for sg,b in ((1,'armL'),(-1,'armR')):
    for k in range(2): gu.add(reif((sg*(.330+.030*k),1.865+.066*k,0),nz(V(sg*.45,.9,0)),.125-.038*k,.058-.008*k),b,.012)
    gu.add(ell((sg*.385,1.985,0),(.055,.065,.055)),b,.02)
# ---------- Zuckerwatte-Frisur ----------
ha=T('watte','#ff74be',.0135,8500,False,.85,0,.06,src='#ffa8d8',tau=.05)
def watte(c_,r,sd):
    c_=V(*c_); r=V(*r)
    def f(p): q=(p-c_)/r; w=.050*np.sin(p[...,0]*23+sd+2*np.sin(p[...,1]*17))*np.sin(p[...,1]*21+sd*2)*np.sin(p[...,2]*22+sd)+.022*np.sin(p[...,0]*47+p[...,1]*31)*np.sin(p[...,2]*43+p[...,1]*19+sd); return (ln(q)-1)*r.min()*.8-w*.55
    return custom(f,tuple(c_),float(r.max())*1.2)
ha.add(watte((0,2.450,-.100),(.390,.300,.330),0),'head').add(watte((.03,2.700,-.110),(.340,.235,.300),1.3),'head',.05).add(watte((-.02,2.920,-.120),(.265,.195,.240),2.7),'head',.05).add(watte((.04,3.090,-.120),(.185,.145,.170),4.1),'head',.05).add(watte((.0,2.190,-.240),(.300,.290,.170),5.),'head',.06)
ha.add(tube([(.04,3.160,-.12),(.10,3.270,-.10),(.04,3.350,-.08),(-.04,3.320,-.07)],[.085,.060,.036,.012],11),'head',.04)
ha.add(tube([(-.06,2.620,.215),(.10,2.640,.250),(.25,2.560,.235),(.345,2.400,.170),(.350,2.240,.160)],[.060,.088,.080,.056,.012],14),'head',.04).add(tube([(.02,2.620,.225),(-.16,2.630,.235),(-.290,2.520,.190),(-.335,2.400,.130)],[.060,.078,.064,.020],12),'head',.04)
for sg in (1,-1): ha.cut(ell((sg*.375,2.330,-.040),(.07,.15,.15)),.03)
mc=T('macaron','#8fe0d0',.0090,2400,True,.55,src='#5879e2') # Macaron-Schnecken an den Ohren
for d_ in (.0,.120): mc.add(custom(lambda p,d_=d_:smax(ln((p-V(.385+d_,2.330,-.040))/V(.085,.150,.150))*.085-.085,(1 if d_ else -1)*(.385+d_-p[...,0])-(.0),.012),(.385+d_,2.33,-.04),.17),'head',0)
mc.add(reif((.370,2.330,-.040),V(1,0,0),.130,.024),'head',.006).add(reif((.520,2.330,-.040),V(1,0,0),.130,.024),'head',.006); mf=T('fuellung','#fff0c8',.0085,500,True,.4,src='#fff4fa'); mf.add(custom(lambda p:smax(np.hypot(p[...,1]-2.330,p[...,2]+.040)-.128,np.abs(p[...,0]-.445)-.048,.02),(.445,2.33,-.04),.15),'head',0)
# ---------- Karamellkrone ----------
go=T('krone','#f0a020',.0080,4200,True,.14,1,src='#ffc84a',tau=.02); CK=V(0,2.700,-.100); th=.0; RK=.335
go.add(custom(lambda p:np.sqrt((np.hypot(p[...,0],(p[...,2]-CK[2])/.90)-RK)**2+((p[...,1]-CK[1]-.18*(p[...,2]-CK[2]))*.55)**2)-.028,tuple(CK),.42),'head',0)
jw=T('juwel','#ff2a6a',.0070,1100,True,.06,0,.55,src='#ff3a8a')
for k,a in enumerate((0,.62,1.25,1.9,2.55)): d_=V(np.sin(a),0,np.cos(a)*.90); b_=CK+d_*RK+V(0,.18*d_[2]*RK,0); L=(.300,.215,.250,.200,.180)[k]; go.add(tube([tuple(b_),tuple(b_+d_*.045+V(0,L*.55,0)),tuple(b_+d_*.030+V(0,L,0))],[.062,.040,.012],8,(tuple(nz(d_)),.50)),'head',.02).add(ell(tuple(b_+d_*.030+V(0,L+.012,0)),(.028,.028,.028)),'head',.008); jw.add(ell(tuple(b_+d_*.040+V(0,.035,0)),(.036,.048,.026) if k==0 else (.030,.038,.030)),'head',0)
go.add(reif((0,1.300,.0),V(0,1,0),.215,.022),'body',0); jw.add(ell((0,1.665,.232),(.046,.056,.030)),'body',0); go.add(reif((0,1.665,.222),V(0,0,1),.056,.014),'body',.004)
go.add(tube([(0,1.560,.215),(.110,1.640,.222),(.215,1.790,.150),(.230,1.850,.04)],[.014]*4,12),'body',.006)
# ---------- Schleppe aus sauren Streifen ----------
sl=T('schleppe','#e8447e',.0105,5200,True,.62,src='#ff5aa8',tau=.03)
for i in range(4):
    x=.070+i*.135; fl=.30*i/3; P=[(x*.72,1.780-.02*i,-.170+.05*(i==3)),(x*.95,1.420,-.300),(x*1.15,1.020,-.560+.05*i),(x*1.35,.600,-.800+.07*i),(x*1.5,.220+.06*(i%2),-.980+.09*i)]
    sl.add(tube(P[:3],[.075,.092,.100],12,((fl*.6,.25,-1),.24)),'cape',.0 if i==0 else .02).add(tube(P[2:],[.100,.108,.100],12,((fl*.8,.35,-1),.24)),'cape2',.03)
    gu.add(ell((P[-1][0],P[-1][1]-.02,P[-1][2]),(.090,.055,.050)),'cape2',.02); gu.add(ell((-P[-1][0],P[-1][1]-.02,P[-1][2]),(.090,.055,.050)),'cape2',.02)
# ---------- Zepter: zersprungener Riesenlolli ----------
W=V(-1.004,1.416,0); DN=V(-N[0],N[1],0); DX=V(U[0],-U[1],0); w=lambda a,b_,z_:tuple(W+DX*a+DN*b_+V(0,0,z_)); LZ=5.34; LR=.430
st=T('stab','#fff6ee',.0085,1500,False,.18,src='#fff4fa'); st.add(tube([w(0,0,3.44),w(.008,0,4.2),w(-.006,0,5.05)],[.040,.042,.044],14),'wep',0)
lo=T('lolli','#ff4f9a',.0100,4600,False,.08,0,.14,src='#ff5aa8')
def loll(p):
    q=p-V(*w(0,0,LZ)); x=q@DN; y=q[...,2]; t=q@DX; r=np.hypot(x,y); a=np.arctan2(x,y); rr=LR+.014*np.sin(a*5+1); d=smax((r-rr),np.abs(t)-(.078-.018*(r/LR)**2)+.010*np.cos(a*1-r*34),.035)
    for cx,cy,cr in ((.30,.34,.110),(.18,.44,.095),(.42,.20,.085)): d=smax(d,cr-np.hypot(x-cx,y-cy),.008) # Bissspur
    return d
lo.add(custom(loll,w(0,0,LZ),.56),'wep',0)
for P_ in ([(.215,.245),(.120,.150),(.140,.040),(.020,-.060)],[(.120,.150),(.000,.190),(-.080,.140)]): 
    for sd in (1,-1): lo.groove(tube([w(sd*.072,a_,LZ+b_) for a_,b_ in P_],[.001]*len(P_),9),.022,.014)
sp=T('splitter','#ff7ab8',.0085,1500,False,.10,0,.22,src='#ffb0d8')
for a,L in ((-.55,.20),(-1.05,.26),(-1.60,.30),(-2.15,.24),(2.35,.22),(1.75,.26)): d_=DN*np.sin(a)+V(0,0,np.cos(a)); q=V(*w(0,0,LZ))+d_*(LR-.045); sp.add(tube([tuple(q),tuple(q+d_*L*.5),tuple(q+d_*L)],[.052,.040,.004],7),'wep',0)
gz=T('zier','#f0a020',.0080,1500,False,.14,1,src='#ffc84a'); gz.add(tube([w(0,0,4.66),w(0,0,4.78),w(0,0,4.92)],[.050,.090,.060],9),'wep',0).add(reif(w(0,0,4.66),V(0,0,1),.056,.022),'wep',.006).add(tube([w(0,0,3.52),w(0,0,3.40),w(0,0,3.28)],[.060,.058,.006],8),'wep',0)
sb=T('schleife','#e8447e',.0080,1500,False,.40,src='#ff5aa8')
for q in (1,-1): sb.add(tube([w(.05,0,4.58),w(.10,q*.120,4.66),w(.10,q*.190,4.56),w(.07,q*.090,4.50),w(.05,0,4.56)],[.020,.046,.052,.040,.020],12,(tuple(DX),.45)),'wep',.01).add(tube([w(.06,0,4.56),w(.11,q*.070,4.40),w(.08,q*.150,4.26)],[.022,.038,.044],8,(tuple(DX),.35)),'wep',.01)
sb.add(ell(w(.060,0,4.56),(.042,.042,.042)),'wep',.01)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); a=np.arctan2(p[:,0],p[:,2])[:,None]; r=np.hypot(p[:,0],p[:,2])[:,None]
    if n=='haut':
        c=lay(c,(1-q)*.35,(.92,.62,.74)); c=lay(c,blob(p,(.205,2.190,.220),(.10,.075,.14))*.65,(1.,.46,.60)); c=lay(c,blob(p,tuple(E+V(0,.03,0)),(.15,.12,.14))*.70,(.72,.28,.55)); c=lay(c,blob(p,(0,2.205,.37),(.06,.05,.05))*.35,(1.,.55,.62))
    elif n=='torte':
        k_=(np.abs(keil(p.astype(float)))<.012)&(p[:,1]<.55); k_=k_[:,None]*1.; b_=(p[:,1:2]-.12)/.38; lg=np.clip(np.sin(b_*pi*6)*6+.5,0,1); inn=lg*np.array([.96,.74,.38])+(1-lg)*np.array([.98,.90,.86]); inn=np.where(np.abs(b_-.5)<.07,np.array([[.82,.08,.20]]),inn); tier=(p[:,1:2]>.49)*1.+(p[:,1:2]>.83)*1.
        s_=np.clip(np.sin(a*12)*5+.5,0,1); aus=c*(1-.0*s_); aus=np.where(tier==1,np.array([[.47,.22,.15]])*(.9+.25*q),aus); aus=np.where(tier==0,aus*(1-s_*.0)+np.array([.10,-.04,.02])*s_,aus); c=aus*(1-k_)+inn*k_; c=lay(c,np.clip((.30-y)/.2,0,1)*.25,(.72,.5,.7))
    elif n=='guss': c=lay(c,(1-q)*.40,(.98,.78,.88))
    elif n=='watte': c=lay(c,np.clip((y-2.45)/.8,0,1)*.85,(.72,.86,1.30)); c=lay(c,(1-q)*.45,(.82,.50,.86)); c=lay(c,np.clip(np.sin(p[:,:1]*23+2*np.sin(y*17))*np.sin(y*21),0,1)*.30,(1.1,1.2,1.1))
    elif n=='macaron': c=lay(c,(1-q)*.35,(.55,.70,.85))
    elif n=='handschuh': u=(np.abs(p[:,0])*U[0]+p[:,1]*U[1])[:,None]; s_=np.clip(np.sin(u*62)*4,0,1)*(np.abs(p[:,:1])<.93); c=c*(1-s_)+np.array([.98,.80,.86])*s_
    elif n=='schleppe': s_=np.clip(np.sin(y*26)*4+.5,0,1)*(p[:,2:3]<0); c=c*(1-s_*.55)+np.array([1.,.82,.50])*s_*.55; c=lay(c,np.clip((.9-y)/.8,0,1)*.45,(.72,.42,.80))
    elif n=='stab': t_=(p[:,2:3]*17+np.arctan2((p-W)@DN,(p-W)@DX)[:,None]); s_=np.clip(np.sin(t_)*4,0,1); c=c*(1-s_)+np.array([.92,.12,.38])*s_
    elif n=='lolli': d_=p-V(*w(0,0,LZ)); x=d_@DN; z_=d_[:,2]; s_=np.clip(np.cos(np.arctan2(x,z_)*2-np.hypot(x,z_)*26)*4+.5,0,1)[:,None]; c=c*(1-s_)+np.array([1.,.93,.90])*s_; g_=np.clip(np.cos(np.arctan2(x,z_)*2-np.hypot(x,z_)*26+1.9)*5-3.4,0,1)[:,None]; c=c*(1-g_)+np.array([.55,.25,.90])*g_
    return c
auge=lambda p:augen(p,E,ER,'#c02af0',(-.14,-.06,1),.22,'#fff6f4')
OFFEN={'haut','torte','guss','watte','schoko'}
STOFF=dict(haut='haut',kralle='glatt',handschuh='leder',mund='haut',zahn='glatt',lippe='glatt',schoko='glatt',torte='stein',guss='haut',beere='glatt',blattgruen='leder',schuh='glatt',watte='haar',macaron='stein',fuellung='haut',krone='gold',juwel='glatt',schleppe='stoff',stab='glatt',lolli='glatt',splitter='glatt',zier='gold',schleife='stoff')
DICHTE=dict(auge=1.6,mund=.4,blattgruen=.6,fuellung=.5,schuh=.6)
wichtig=lambda p:(p[:,1]>2.02)&(p[:,1]<2.56)&(np.abs(p[:,0])<.30)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.34,.10,.28)
