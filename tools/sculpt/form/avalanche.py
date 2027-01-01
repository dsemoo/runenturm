# Avalanche (Boss Frost Spire): Schneemammut. Hoher Kopf, riesige eingerollte Stoßzähne mit Goldringen, Zottelfell mit gefrorenen Spitzen, Schnee und Eiskristalle auf dem Rücken
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.262,1.985,1.492); ER=.080; rng=np.random.default_rng(4)
# ---------- Fell ----------
f=T('fell','#a2532c',.0150,15000,False,.78,tau=.05)
f.add(ell((0,1.440,.300),(.640,.640,.700)),'body').add(ell((0,1.300,-.480),(.590,.580,.640)),'body',.14).add(ell((0,1.860,.420),(.430,.360,.460)),'body',.16).add(ell((0,1.700,.820),(.440,.460,.360)),'body',.10)
f.add(ell((0,1.940,1.190),(.395,.430,.385)),'head').add(ell((0,2.300,1.110),(.270,.250,.270)),'head',.10)
for sd in (1,-1):
    for bn,zo in (('f',.600),('b',-.640)): f.add(cap((sd*.440,1.150,zo),(sd*.470,.420,zo+.02),.245,.205),bn+'LR'[sd<0],.07)
def zotte(p0,o,L,r,bn,dr=.10,cu=0.): # eine Fellsträhne: hängt, läuft spitz zu, Spitze schwingt aus
    p0=V(*p0); o=nz(V(*o)); s_=np.cross(o,V(0,1,0)); P_=[tuple(p0),tuple(p0+o*dr*.9+V(0,-L*.32,0)),tuple(p0+o*dr+V(0,-L*.70,0)+s_*cu*.5),tuple(p0+o*dr*.55+V(0,-L,0)+s_*cu)]; f.add(tube(P_,[r*.75,r,r*.72,.006],10,(tuple(o),.55),.20,5,tuple(o)),bn,.022)
def kranz(n,y,rx,rzv,rzh,zc,L,r,ph=0,bn='body',lo=-pi,hi=pi,dr=.10):
    for i in range(n):
        a=lo+(hi-lo)*(i+ph)/n; rz=rzv if np.cos(a)>0 else rzh; zotte((np.sin(a)*rx,y+.03*np.sin(i*2.7),zc+np.cos(a)*rz),(np.sin(a)/rx,0,np.cos(a)/rz),L*(1+.16*np.sin(i*1.9+ph)),r*(1+.12*np.sin(i*3.1)),bn,dr,.05*np.sin(i*2.3))
kranz(26,1.130,.590,.820,.980,-.05,.62,.115); kranz(24,1.420,.650,.850,1.010,-.05,.56,.120,.5); kranz(20,1.700,.560,.760,.820,.00,.46,.115,.2)
kranz(13,1.990,.410,.480,.520,.34,.36,.105,.5,dr=.14)
kranz(11,1.780,.400,.400,.400,1.130,.52,.090,.5,'head',.62,2*pi-.62,.08)
for sd in (1,-1):
    for bn,zo in (('f',.610),('b',-.630)):
        for yo,L_,ro,nn in ((.790,.50,.215,10),(1.090,.46,.235,8)):
            for j in range(nn): a=j*2*pi/nn+.2+yo; zotte((sd*.455+np.sin(a)*ro,yo,zo+np.cos(a)*ro),(np.sin(a),0,np.cos(a)),L_+.06*np.sin(j*2.1),.098,bn+'LR'[sd<0],.07,.03*np.sin(j))
for j in range(9): # Schopf über der Stirn
    a=-1.15+j*.2875; f.add(tube([(np.sin(a)*.070,2.500,1.120),(np.sin(a)*.210,2.480,1.290+.04*np.cos(a)),(np.sin(a)*.330,2.300,1.400+.06*np.cos(a)),(np.sin(a)*.360,2.130-.03*(j%2),1.440+.08*np.cos(a))],[.070,.090,.070,.006],10,None,.2,5,(0,0,1)),'head',.020)
for j in range(5): a=-.9+j*.45; f.add(tube([(0,2.470,1.080),(np.sin(a)*.13,2.620,1.040+.02*(-1)**j),(np.sin(a)*.26,2.690,.960),(np.sin(a)*.36,2.650,.860)],[.085,.075,.050,.005],9,None,.2,5),'head',.02)
for sd in (1,-1): f.add(tube([(sd*.085,2.075,1.560),(sd*.215,2.135,1.560),(sd*.345,2.150,1.450),(sd*.440,2.100,1.300)],[.040,.066,.056,.008],10,None,.2,5),'head',.014) # Brauen
f.add(tube([(0,1.400,-1.000),(0,1.340,-1.180),(0,1.200,-1.290)],[.090,.070,.060],8),'tail',.04); [f.add(tube([(0,1.240,-1.270),(.05*np.sin(b),1.060,-1.330+.05*np.cos(b)),(.03*np.sin(b),.860,-1.300)],[.050,.064,.006],8),'tail2',.02) for b in (0,2.1,4.2)]
# ---------- Haut: Gesicht, Rüssel, Ohren, Füße ----------
h=T('haut','#8b6a62',.0120,8500,True,.62,tau=.045)
h.add(ell((0,1.880,1.330),(.340,.300,.260)),'head').add(ell((.190,1.800,1.420),(.150,.150,.150)),'head',.06).add(tube([(0,1.960,1.480),(0,1.830,1.600),(0,1.680,1.700)],[.190,.205,.200],8),'head',.06)
RP=[(0,1.760,1.640),(0,1.560,1.760),(0,1.320,1.830),(0,1.120,1.850),(0,.880,1.860),(0,.680,1.850),(0,.520,1.890),(0,.410,2.000),(0,.430,2.130)]; RR=[.205,.190,.168,.152,.138,.126,.116,.106,.098]
for a,b,bn in ((0,4,'tr'),(3,6,'tr2'),(5,9,'tr3')): h.add(tube(RP[a:b],RR[a:b],12),bn,.01)
C=curve(RP,60); R_=np.interp(np.linspace(0,1,60),np.linspace(0,1,9),RR)
for i in range(4,56,3): h.groove(reif(tuple(C[i]),nz(C[i+1]-C[i-1]),float(R_[i]),.001),.017,.016)
h.cut(ell((.040,.440,2.225),(.026,.034,.045)),.012).add(ell((0,.535,2.160),(.040,.050,.050)),'tr3',.03)
h.add(tube([(0,1.540,1.300),(0,1.480,1.500),(0,1.500,1.640)],[.140,.120,.070],8,((0,1,0),.75)),'jaw',.03)
h.cut(ell(tuple(E+V(.01,0,.04)),(.090,.066,.080)),.016).add(lid(E,ER,1,.040,(-.72,1,-.02),.020),'head',.008).add(lid(E,ER,0,.040,None,.018),'head',.008)
EC=V(.540,1.930,1.040); EN=nz(V(.55,.10,.84)); EX=nz(np.cross(V(0,1,0),EN)); EY=np.cross(EN,EX)
def ohr(p): q=p-EC; x=q@EX; y=q@EY; d=poly2(x,y,[(-.16,.10),(-.04,.21),(.11,.20),(.205,.08),(.19,-.07),(.10,-.20),(.02,-.30),(-.05,-.20),(-.12,-.08)])-.030; n=q@EN+.9*x*x+.5*y*y-.05; return smax(d,np.abs(n-.030*np.clip(1+d/.07,0,1))-.026,.022)*.8
h.add(custom(ohr,tuple(EC),.40),'head',.02)
for bn,zf in (('f*',.640),('b*',-.600)): h.add(cap((.475,.420,zf-.01),(.478,.120,zf),.205,.235),bn,.03).add(ell((.478,.080,zf+.030),(.255,.110,.270)),bn,.05)
n_=T('nagel','#f2e2c0',.0095,1300,True,.28)
for bn,zf in (('f*',.640),('b*',-.600)): [n_.add(ell((.478+np.sin(a)*.232,.072,zf+.030+np.cos(a)*.245),(.062,.066,.050),rot(0,a,0)),bn,0) for a in (-.62,0,.62)]
# ---------- Stoßzähne ----------
el=T('elfenbein','#fbeccb',.0120,4200,True,.26); TP=[(.235,1.720,1.440),(.345,1.440,1.640),(.520,1.110,1.860),(.660,.900,2.200),(.620,.900,2.560),(.430,1.120,2.800),(.250,1.400,2.790)]; TR=[.120,.135,.128,.112,.092,.064,.008]; el.add(tube(TP,TR,30),'head',0)
TC=curve(TP,50); TQ=np.interp(np.linspace(0,1,50),np.linspace(0,1,7),TR)
for i in range(6,46,5): el.groove(reif(tuple(TC[i]),nz(TC[i+1]-TC[i-1]),float(TQ[i]),.001),.007,.012)
[f.add(tube([(sd*(.34+.03*k),2.190-.02*k,1.120-.05*k),(sd*(.50+.04*k),2.150-.03*k,1.110-.05*k),(sd*(.585+.035*k),1.980-.03*k,1.120-.06*k),(sd*(.575+.03*k),1.830-.05*k,1.130-.06*k)],[.050,.062,.046,.005],9,None,.2,5),'head',.014) for sd in (1,-1) for k in range(3)]
g=T('gold','#f0ac32',.0100,2600,True,.22,1)
for i,r_ in ((11,.030),(13,.026),(31,.026)): g.add(reif(tuple(TC[i]),nz(TC[i+1]-TC[i-1]),float(TQ[i])+.008,r_,.62),'head',0)
# ---------- Stirnschild mit Frostrune ----------
SC=V(0,2.190,1.535); SN=nz(V(0,.30,1)); SU=nz(np.cross(SN,V(1,0,0))); g.add(custom(lambda p:(lambda q:smax(poly2(np.abs(q@V(1,0,0)),q@SU,[(0,-.175),(.105,-.075),(.130,.060),(.070,.130),(0,.160),(-.1,.1),(-.1,-.1)])*.9,np.abs(q@SN+1.6*(q[...,0])**2)-.030,.016))(p-SC),tuple(SC),.24),'head',0)
ei=T('eis','#8feaff',.0095,3600,False,.10,0,.55); ei.add(box(tuple(SC+SN*.030),(.052,.085,.022),.004,np.stack([V(1,0,0),SU,SN],1)@rot(0,0,.0),.045),'head',0)
le=T('leder','#4a2c2a',.0100,1200,False,.6)
for sd in (1,-1): le.add(tube([(sd*.100,2.200,1.510),(sd*.300,2.190,1.370),(sd*.395,2.140,1.180),(sd*.300,2.080,.960)],[.034,.036,.036,.034],10,((0,1,0),1.5)),'head',0)
# ---------- Eiskristalle und Schnee auf dem Rücken ----------
def kristall(c,d,L,r): # sechseckig mit schräger Spitze
    c=V(*c); d=nz(V(*d)); u=nz(np.cross(d,V(.2,.1,1))); v=np.cross(d,u)
    def fn(p): q=p-c; y=q@d; x=q@u; z=q@v; k=np.maximum.reduce([np.abs(x*np.cos(a)+z*np.sin(a)) for a in (0,pi/3,2*pi/3)]); return np.maximum(np.maximum(k-r*(.82+.25*np.clip(y/L,0,1)),k*.9+(y-L)*.52),-y-.1)*.85
    ei.add(custom(fn,tuple(c+d*L*.5),L*.62+r),'body',0)
for c,d,L,r in (((0,2.100,.150),(.05,1,-.30),.62,.125),((.190,2.020,.060),(.55,1,-.25),.44,.095),((-.200,2.030,.120),(-.55,1,-.15),.48,.100),((.05,1.930,-.220),(.12,1,-.65),.46,.100),((-.170,1.860,-.300),(-.45,1,-.60),.34,.080),((.210,1.800,-.400),(.50,1,-.70),.30,.075),((0,1.740,-.620),(.0,1,-.85),.32,.080)): kristall(c,d,L,r)
sn=T('schnee','#f3faff',.0140,3600,False,.70); SB=[(0,2.170,.420,.300,.110,.300),(.18,2.060,.240,.220,.110,.260),(-.20,2.060,.300,.230,.110,.260),(0,1.985,-.080,.300,.120,.300),(.13,1.850,-.380,.250,.110,.250),(-.14,1.870,-.300,.240,.110,.260),(0,1.740,-.680,.260,.110,.240),(.02,2.515,1.040,.170,.070,.150),(.36,1.900,.10,.13,.10,.18),(-.38,1.880,.00,.13,.10,.18),(.34,1.76,-.36,.12,.09,.15)]
for x,y,zz,a,b,c_ in SB: sn.add(ell((x,y,zz),(a,b,c_)),'head' if zz>.9 else 'body',.05)
# ---------- Augen, Maul ----------
T('auge','#fff4dc',.0056,800,True,.05,0,.1).add(ell(tuple(E),ER),'head')
mu=T('mund','#3a1a24',.0110,250,True,.5); mu.add(ell((0,1.575,1.480),(.130,.040,.150)),'head',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); z_=p[:,2:3]
    if n=='fell':
        c=lay(c,(1-q)*.40,(.52,.42,.52)); c=lay(c,np.clip((y-1.55)/.7,0,1)*.35,(1.35,1.25,1.05)); st=np.sin(p[:,:1]*31+z_*27+y*6)*.5+.5; c=lay(c,st*.25,(.72,.66,.70))
        fr=np.clip((.66-y)/.30,0,1)*(z_<9)*np.clip(st*.5+.55,0,1)*.85; c=c*(1-fr)+np.array([.78,.90,1.])*fr # gefrorene Spitzen
        o=blob(p,(0,2.68,.90),(.5,.10,.25))*.5; c=c*(1-o)+np.array([.86,.95,1.])*o
    elif n=='haut': c=lay(c,(1-q)*.38,(.58,.50,.66)); c=lay(c,blob(p,tuple(E),(.14,.12,.12))*.65,(.42,.34,.50)); c=lay(c,blob(p,(0,1.95,1.62),(.12,.24,.16))*.45,(1.35,1.25,1.2)); c=lay(c,blob(p,(0,.43,2.14),(.14,.14,.14))*.7,(1.45,1.0,1.0)); c=lay(c,blob(p,(.56,1.96,1.10),(.12,.16,.06))*.6,(1.45,.95,.95)); c=lay(c,np.clip((.30-y)/.3,0,1)*.4,(.62,.58,.72))
    elif n=='elfenbein': d_=ln(p*[1,1,1]-np.array([0,1.72,1.44]))[:,None]; c=lay(c,np.clip((.55-d_)/.5,0,1)*.75,(.66,.48,.40)); c=lay(c,(1-q)*.30,(.80,.70,.72)); t_=blob(p,(.30,1.34,2.80),(.25,.30,.12))*.55; c=c*(1-t_)+np.array([.66,.92,1.])*t_
    elif n=='eis': c=lay(c,np.clip((y-2.1)/.5,0,1)*.6,(1.5,1.12,1.0)); c=lay(c,(1-q)*.5,(.45,.66,.95))
    elif n=='schnee': c=lay(c,(1-q)*.75,(.66,.80,1.0))
    elif n=='gold': c=lay(c,(1-q)*.35,(.72,.52,.56))
    return c
auge=lambda p:augen(p,E,ER,'#2fb4f0',(.10,-.12,1),.24,'#fff6e6')
OFFEN={'fell','haut'}
STOFF=dict(fell='haar',haut='haut',nagel='horn',elfenbein='horn',gold='gold',eis='glut',leder='leder',schnee='stoff',mund='haut')
DICHTE=dict(auge=1.6,mund=.4)
wichtig=lambda p:(p[:,1]>1.60)&(p[:,1]<2.40)&(np.abs(p[:,0])<.50)&(p[:,2]>1.25)
SCHATTEN=(.16,.13,.30)
