# Midnight (Endboss Clockwork): verfluchte Standuhr. Geschnitztes Nussholz mit grimmigem Giebelgesicht, Zifferblatt kurz vor zwölf, Pendelfenster mit gefangener Seele, Glockenhammer rechts, hölzerne Pranke links, Zahnradkranz im Rücken
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=V(.811,-.585,0); N=V(.585,.811,0); EB=V(1.683,2.130,0); E=V(.205,3.395,.415); CO=V(0,2.200,.620)
h=T('holz','#8a4f26',.0165,10500,False,.55,src='#8a5a2a',tau=.03); hd=T('dunkelholz','#55301c',.0160,8000,False,.58,src='#603e1d',tau=.03); m=T('messing','#e6ad3e',.0125,10500,False,.22,1,src='#f0c050',tau=.02)
d=T('eisen','#45425a',.0130,3600,False,.42,1,src='#5a5464',tau=.02); gl=T('geist','#58ecff',.0110,2800,False,.15,0,1.0,src='#5af0ff')
fase=lambda p,c,x,y,z,r=.03:smax(smax(np.abs(p[...,0]-c[0])-x,np.abs(p[...,1]-c[1])-y,r),np.abs(p[...,2]-c[2])-z,r)
# ---------- Gehäuse ----------
def kasten(p): y=p[...,1]; w=np.interp(y,[.92,1.05,1.40,1.62,2.80,2.96],[.74,.66,.60,.78,.84,.76]).astype(F); x=np.abs(p[...,0]); z_=np.abs(p[...,2]); return smax(smax(smax(x-w,z_-w*.60-.02,.03),(x+z_-w*1.50)*.7071,.03),np.maximum(.920-y,y-2.980),.04)*.88
h.add(custom(kasten,(0,1.95,0),1.35),'body',0)
for y,w,t in ((.945,.840,.070),(1.075,.740,.040),(2.975,.920,.060),(3.070,.835,.045)): hd.add(custom(lambda p,y=y,w=w,t=t:smax(fase(p,(0,y,0),w,t,w*.62,.03),(np.abs(p[...,0])+np.abs(p[...,2])-w*1.50)*.7071,.03),(0,y,0),w*1.25),'body',0)
for sd in (1,-1): # gedrechselte Säulen an den Kanten
    for a,b_,r in ((1.14,1.40,.070),(1.70,2.86,.078)): hd.add(tube([(sd*(.66+.11*(a>1.5)),y,.400+.05*(a>1.5)) for y in np.linspace(a,b_,5)],[r*1.25,r*.85,r*1.05,r*.85,r*1.25],15,None,.20,5,tw=5),'body',0); m.add(reif((sd*(.66+.11*(a>1.5)),a+.02,.400+.05*(a>1.5)),V(0,1,0),r*1.2,.024),'body',0).add(reif((sd*(.66+.11*(a>1.5)),b_-.02,.400+.05*(a>1.5)),V(0,1,0),r*1.2,.024),'body',0)
# ---------- Zifferblatt ----------
zi=T('zifferblatt','#fff0d0',.0125,1500,False,.35,0,.20,src='#fff4dc'); zi.add(zyl((0,2.200,.545),(0,0,1),.620,.620,.030),'body',0); h.cut(zyl((0,2.200,.56),(0,0,1),.660,.660,.07),.01)
m.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0],p[...,1]-2.2)-.680)-.062,np.abs(p[...,2]-.560)-.080,.03),(0,2.2,.56),.78),'body',0)
for i in range(12):
    a=i*pi/6; o=V(np.sin(a),np.cos(a),0); q=V(0,2.200,.645)+o*.680; m.add(ell(tuple(q),(.036,.036,.026)),'body',.008)
    for k_ in range((1,1,2,3,2,1,2,3,4,2,1,2)[i]): t_=V(o[1],-o[0],0); c_=V(0,2.200,.582)+t_*(k_-((1,1,2,3,2,1,2,3,4,2,1,2)[i]-1)/2)*.040; hd.add(cap(tuple(c_+o*.460),tuple(c_+o*.575),.013),'body',0)
ho=T('zeiger','#33202e',.0095,1500,False,.35,1,src='#2a1c18') # Zeiger laufen mit core um z
def zeiger(a,L,w):
    o=V(np.sin(a),np.cos(a),0); t_=V(o[1],-o[0],0); c_=CO+V(0,0,.035); ho.add(tube([tuple(c_-o*.14),tuple(c_),tuple(c_+o*L*.55)],[w*.9,w*.7,w*.55],8,((0,0,1),.5)),'core',0).add(custom(lambda p,q=c_+o*L*.60:smax(np.abs(np.hypot((p-q)@o*.85,(p-q)@t_)-w*1.35)-w*.42,np.abs(p[...,2]-q[2])-.016,.008),tuple(c_+o*L*.60),w*2.2),'core',.008).add(tube([tuple(c_+o*L*.66),tuple(c_+o*L*.80),tuple(c_+o*L)],[w*.5,w*1.0,.005],8,((0,0,1),.45)),'core',.008)
zeiger(-.12,.520,.042); zeiger(-.56,.370,.048); m.add(ell(tuple(CO+V(0,0,.05)),(.080,.080,.050)),'core',0); gl.add(ell(tuple(CO+V(0,0,.085)),(.045,.045,.035)),'core',0)
for P_ in ([(.14,2.72,.58),(.20,2.58,.58),(.13,2.46,.58),(.24,2.34,.58),(.20,2.26,.58)],[(.13,2.46,.58),(.02,2.42,.58)],[(.24,2.34,.58),(.36,2.36,.58),(.45,2.28,.58)]): zi.groove(tube(P_,[.001]*len(P_),12),.040,.014)
# ---------- Pendelfenster mit gefangener Seele ----------
h.cut(custom(lambda p:np.maximum(smax(np.abs(p[...,0])-.300,np.abs(p[...,1]-1.300)-.150,.10),.20-p[...,2]),(0,1.30,.40),.45),.02); m.add(custom(lambda p:smax(np.abs(smax(np.abs(p[...,0])-.325,np.abs(p[...,1]-1.300)-.175,.10))-.026,np.abs(p[...,2]-.410)-.050,.012),(0,1.30,.41),.50),'body',0)
gl.add(ell((0,1.290,.285),(.150,.120,.070)),'body',0).add(tube([(0,1.36,.285),(.05,1.43,.285),(.02,1.48,.285)],[.06,.035,.006],6),'body',.03); hd.add(ell((.055,1.305,.345),(.026,.036,.02)),'body',0).add(ell((-.055,1.305,.345),(.026,.036,.02)),'body',0).add(ell((0,1.235,.345),(.030,.036,.02)),'body',0)
for x in (-.19,0,.19): d.add(cap((x,1.145,.425),(x,1.455,.425),.020),'body',0)
# ---------- Kopf: Giebel mit Gesicht ----------
def kopf(p): y=p[...,1]; x=np.abs(p[...,0]); z_=np.abs(p[...,2]); w=np.interp(y,[3.05,3.20,3.58],[.455,.530,.560]).astype(F); return smax(smax(smax(x-w,z_-.430,.05),(x+z_-w*1.52)*.7071,.03),np.maximum(3.060-y,y-3.620),.04)*.9
h.add(custom(kopf,(0,3.34,0),.85),'head',0)
for sd in (1,-1):
    e_=(sd*E[0],E[1],E[2]); h.cut(ell(e_,(.158,.098,.13),rot(0,0,sd*.34)),.025)
    h.add(tube([(sd*.030,3.400,.480),(sd*.140,3.480,.500),(sd*.290,3.560,.470),(sd*.440,3.590,.380)],[.064,.080,.070,.028],12),'head',.02); m.add(tube([(sd*.060,3.455,.545),(sd*.150,3.520,.560),(sd*.280,3.600,.525)],[.008,.022,.008],9),'head',0)
    h.add(ell((sd*.255,3.235,.420),(.130,.085,.085)),'head',.04)
    hd.add(tube([(sd*.020,3.190,.500),(sd*.150,3.150,.530),(sd*.310,3.190,.470),(sd*.400,3.290,.400),(sd*.370,3.350,.390)],[.060,.082,.066,.044,.012],15,None,.18,4,tw=1.5),'head',.02) # geschnitzter Schnauzbart
h.add(tube([(0,3.420,.455),(0,3.300,.530),(0,3.235,.565)],[.050,.070,.078],9),'head',.03); mu=T('schlund','#1d0f18',.0130,500,False,.8,src='#140c10'); mu.add(ell((.205,3.395,.360),(.130,.080,.050)),'head',0).add(ell((-.205,3.395,.360),(.130,.080,.050)),'head',0)
au=T('augenglut','#8ff6ff',.0080,900,False,.1,0,1.0,src='#5af0ff'); [au.add(ell((sd*E[0],E[1]-.004,E[2]-.012),(.060,.058,.050)),'head',0) for sd in (1,-1)]
h.cut(ell((0,3.095,.44),(.17,.045,.10)),.02)
# Dach mit Schwanenhals-Giebel
def dach(p): x=np.abs(p[...,0]); y=p[...,1]; return smax(smax((y-3.66)*.80+(x-.70)*.62,3.600-y,.03),np.abs(p[...,2])-.520,.03)
hd.add(custom(dach,(0,3.86,0),1.05),'head',0)
for sd in (1,-1):
    m.add(tube([(sd*.720,3.640,.500),(sd*.560,3.740,.520),(sd*.420,3.900,.520),(sd*.300,4.080,.520),(sd*.170,4.150,.520),(sd*.090,4.080,.520),(sd*.130,3.990,.520),(sd*.200,4.020,.520)],[.046,.056,.060,.058,.050,.042,.032,.014],24),'head',0)
    hd.add(tube([(sd*.580,3.700,-.30),(sd*.610,3.900,-.30),(sd*.600,4.060,-.30)],[.080,.055,.006],9),'head',0).add(tube([(sd*.600,3.700,.26),(sd*.640,3.860,.26),(sd*.630,4.000,.26)],[.075,.050,.006],9),'head',0)
m.add(tube([(0,4.060,.20),(0,4.200,.20),(0,4.300,.20)],[.080,.050,.070],7),'head',0).add(ell((0,4.400,.20),(.120,.120,.120)),'head',.02).add(tube([(0,4.480,.20),(0,4.640,.20),(0,4.820,.20)],[.050,.030,.004],7),'head',.01); m.add(reif((0,4.400,.20),V(0,1,0),.125,.022),'head',.006)
# Kuckuck im Giebel: dunkle Tür, glühender Blick
mu.add(ell((0,3.800,.505),(.120,.130,.040)),'head',0); m.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.92,p[...,1]-3.800)-.140)-.024,np.abs(p[...,2]-.525)-.034,.01),(0,3.8,.525),.18),'head',0); au.add(ell((.042,3.825,.540),(.020,.026,.016)),'head',0).add(ell((-.042,3.825,.540),(.020,.026,.016)),'head',0); m.add(tube([(0,3.785,.540),(0,3.770,.630),(0,3.745,.690)],[.036,.026,.004],6),'head',0)
# ---------- Arme ----------
SH=V(1.150,2.450,0)
for sd,L in ((1,'L'),(-1,'R')):
    f=lambda q:(sd*q[0],q[1],q[2]); u_=V(sd*U[0],U[1],0); n_=V(sd*N[0],N[1],0); wi=sd*float(np.arctan2(U[1],U[0]))
    h.add(ell(f(SH+V(-.03,.03,0)),(.340,.330,.340)),'arm'+L,0); m.add(reif(f(SH+U*.12),u_,.322,.044),'arm'+L,0); m.add(zahnrad(f(SH+N*.330-U*.06),n_,.200,.040,12,.18),'arm'+L,0).add(ell(f(SH+N*.380-U*.06),(.075,.075,.075)),'arm'+L,0)
    for i in range(5): a=-1.0+i*.5; q=V(*f(SH+V(-.03,.03,0)))+(n_*np.cos(a)+V(0,0,1)*np.sin(a))*.335-u_*.02; hd.add(tube([tuple(q),tuple(q+u_*.16+(n_*np.cos(a)+V(0,0,1)*np.sin(a))*.03),tuple(q+u_*.34-(n_*np.cos(a)+V(0,0,1)*np.sin(a))*.05)],[.090,.105,.010],8,(tuple(n_*np.cos(a)+V(0,0,1)*np.sin(a)),.40)),'arm'+L,0) # geschnitzte Blätter
    d.add(zyl(f(SH+U*.42),u_,.110,.110,.24),'arm'+L,0); hd.add(box(f(SH+U*.36),(.130,.155,.155),.04,rot(0,0,wi),.04),'arm'+L,0)
    d.add(zyl(f(EB),V(0,0,1),.150,.150,.200),'arm'+L,0); m.add(zyl(f(EB),V(0,0,1),.090,.090,.235),'arm'+L,0)
    def ua(p,c=V(*f(EB)),u_=u_,n_=n_): q=p-c; y=q@u_; r=np.interp(y,[.02,.14,.34,.66,.76],[.17,.225,.215,.285,.290]).astype(F); a=np.abs(q@n_); z_=np.abs(q[...,2]); return smax(smax(smax(a-r,z_-r,.04),(a+z_-r*1.50)*.7071,.03),np.maximum(.040-y,y-.740),.03)*.88
    h.add(custom(ua,f(EB+U*.4),.62),'fore'+L,0)
    for y,r in ((.15,.255),(.70,.318)): m.add(custom(lambda p,c=V(*f(EB+U*y)),u_=u_,n_=n_,r=r:(lambda q:smax(np.abs(smax(smax(np.abs(q@n_)-r,np.abs(q[...,2])-r,.04),(np.abs(q@n_)+np.abs(q[...,2])-r*1.50)*.7071,.03)+.02)-.024,np.abs(q@u_)-.040,.01))(p-c),f(EB+U*y),r*1.5),'fore'+L,0)
# rechts: Glocke als Hammer
BU=V(-U[0],U[1],0); BP=V(-EB[0],EB[1],0)+BU*.74
def glocke(p): q=p-BP; y=q@BU; l=ln(q-y[...,None]*BU); return smax(np.abs(l-np.interp(y,[.0,.06,.16,.38,.52,.58],[.10,.235,.275,.315,.395,.410]).astype(F))-.030,np.maximum(-y,y-.580),.02)*.85
m.add(custom(glocke,tuple(BP+BU*.30),.60),'foreR',0).add(zyl(tuple(BP+BU*.02),BU,.15,.19,.050,.02),'foreR',0).add(custom(lambda p:(lambda y,l:np.sqrt((l-.418)**2+(y-.545)**2)-.040)((p-BP)@BU,ln((p-BP)-((p-BP)@BU)[...,None]*BU)),tuple(BP+BU*.54),.47),'foreR',.01)
m.add(custom(lambda p:(lambda y,l:np.sqrt((l-.330)**2+(y-.36)**2)-.026)((p-BP)@BU,ln((p-BP)-((p-BP)@BU)[...,None]*BU)),tuple(BP+BU*.36),.37),'foreR',.01); d.add(cap(tuple(BP+BU*.20),tuple(BP+BU*.52),.040),'foreR',0).add(ell(tuple(BP+BU*.60),(.120,.120,.120)),'foreR',0); gl.add(custom(lambda p:(lambda y,l:smax(l-.335,np.abs(y-.44)-.016,.01))((p-BP)@BU,ln((p-BP)-((p-BP)@BU)[...,None]*BU)),tuple(BP+BU*.44),.36),'foreR',0)
# links: hölzerne Pranke
HA=EB+U*.90; h.add(box(tuple(HA),(.160,.120,.230),.06,rot(0,0,float(np.arctan2(U[1],U[0]))),.04),'foreL',.0)
for z_ in (-.165,0,.165):
    P_=[HA+U*.10+N*.03+V(0,0,z_),HA+U*.27+N*.07+V(0,0,z_*1.15),HA+U*.40-N*.01+V(0,0,z_*1.2),HA+U*.43-N*.15+V(0,0,z_*1.2)]
    for a_,b_,r in zip(P_,P_[1:],(.086,.082,.070)): h.add(cap(tuple(a_),tuple(b_),r,r*.92),'foreL',.0); d.add(zyl(tuple(b_),V(0,0,1),.050,.050,.090),'foreL',0) if b_ is not P_[3] else m.add(tube([tuple(b_+N*.02),tuple(b_-N*.06-U*.01),tuple(b_-N*.13-U*.05)],[.070,.050,.004],7),'foreL',0)
h.add(cap(tuple(HA-N*.04+V(0,0,.22)),tuple(HA+U*.12-N*.14+V(0,0,.30)),.080,.070),'foreL',0).add(cap(tuple(HA+U*.12-N*.14+V(0,0,.30)),tuple(HA+U*.25-N*.20+V(0,0,.22)),.068,.055),'foreL',0)
# ---------- Sockel mit Löwenfüßen ----------
hd.add(custom(lambda p:smax(fase(p,(0,.790,0),.560,.090,.380),(np.abs(p[...,0])+np.abs(p[...,2])-.86)*.7071,.03),(0,.79,0),.72),'hip',0)
for sd in (1,-1):
    h.add(tube([(sd*.380,.820,.02),(sd*.500,.600,.02),(sd*.420,.360,.02),(sd*.430,.180,.06)],[.190,.205,.130,.150],12),'hip',0); m.add(reif((sd*.425,.300,.03),V(0,1,0),.140,.034),'hip',0).add(ell((sd*.500,.600,.190),(.085,.110,.050)),'hip',0)
    hd.add(ell((sd*.440,.120,.180),(.240,.120,.290)),'hip',0); [hd.add(ell((sd*.440+x,.095,.440-.25*abs(x)),(.082,.085,.100)),'hip',.03) for x in (-.15,0,.15)]; [m.add(tube([(sd*.440+x,.105,.500-.25*abs(x)),(sd*.440+x*1.05,.095,.580-.25*abs(x)),(sd*.440+x*1.06,.020,.625-.25*abs(x))],[.046,.036,.004],7),'hip',0) for x in (-.15,0,.15)]
# ---------- Zahnradkranz ----------
RG=V(0,2.200,-.500); m.add(zahnrad(tuple(RG),(0,0,1),1.700,.055,24,.11,.16,6),'ring',0); d.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0],p[...,1]-2.2)-1.360)-.050,np.abs(p[...,2]+.5)-.080,.02),tuple(RG),1.45),'ring',0)
for i in range(12): a=i*pi/6; gl.add(ell((np.sin(a)*1.500,2.200+np.cos(a)*1.500,-.445),(.050,.050,.030)),'ring',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=p[:,:1]; z_=p[:,2:3]
    if n in('holz','dunkelholz'):
        w=np.sin((x*1.+z_*.8)*38+np.sin(y*3.1+x*2)*2.6+np.sin(y*.9)*3); f_=np.clip(w*.5+.1,0,1)**2; c=lay(c,f_*.30,(.60,.52,.55)); c=lay(c,(1-q)*.28,(.68,.55,.68)); c=lay(c,np.clip((.9-y)/.9,0,1)*.35,(.70,.60,.80)); c=lay(c,blob(p,(0,1.30,.42),(.48,.30,.25),0)*.35,(.75,1.15,1.35))
    elif n=='messing': c=lay(c,(1-q)*.3,(.72,.56,.56)); c=lay(c,(z_<-.42)*.35,(.72,.58,.70))
    elif n=='zifferblatt': r=np.hypot(p[:,0],p[:,1]-2.2)[:,None]; c=lay(c,np.clip((r-.36)/.26,0,1)*.45,(.80,.62,.42)); a=np.arctan2(p[:,0],p[:,1]-2.2)[:,None]; k_=np.clip(1-np.abs(r-.415)/.010,0,1); c=c*(1-k_*.8)+np.array([.30,.17,.14])*k_*.8; s_=((np.abs(((a*30/pi)%1)-.5)>.40)&(r>.583)&(r<.612))*1.; c=c*(1-s_)+np.array([.30,.17,.14])*s_; rt=((a<.0)&(a>-.52)&(r<.40))*.55; c=c*(1-rt)+np.array([.78,.10,.14])*rt
    return c
OFFEN={'holz','dunkelholz','messing'}
STOFF=dict(holz='holz',dunkelholz='holz',messing='gold',eisen='eisen',geist='glut',zifferblatt='glatt',zeiger='eisen',schlund='stein',augenglut='glut')
DICHTE=dict(augenglut=1.2,schlund=.5)
wichtig=lambda p:(p[:,1]>3.06)&(p[:,1]<3.66)&(np.abs(p[:,0])<.48)&(p[:,2]>.34)
SCHATTEN=(.16,.08,.22)
