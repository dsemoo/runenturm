# Stuffing (Endboss Pillow Fort): vergessener Teddykönig. Geflickter Plüsch, ein Arm aus einem Jeansbein, Knopfauge und heiles Glasauge, aufgerissener Bauchreißverschluss mit Zauberglühen und neugierigen Augen, Pappkrone, Kuscheldecke als Umhang
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=V(.811,-.585,0); N=V(.585,.811,0); H=V(1.451,.992,0); SH=V(.670,1.550,0); E=V(-.190,2.235,.395); ER=.075
def zot(q,o,b,L,w,d=.55):
    q=V(*q); o=nz(V(*o)); b=V(*b); b=nz(b-o*(b@o)+V(1e-4,0,0)); return tube([tuple(q-o*L*.1),tuple(q+o*L*.4+b*L*.14),tuple(q+o*L*.75+b*L*.10),tuple(q+o*L-b*L*.03)],[w*.8,w,w*.62,.006],8,(tuple(b),d))
def naht(t,P,n,bo,L=.055,r=.014,auf=None): # Stiche quer über eine Naht
    C=curve([tuple(q) for q in P],60)
    for i in range(n):
        j=int(2+55*i/max(1,n-1)); ta=nz(C[j+1]-C[j-1]); o=nz(auf(C[j])) if auf else V(0,0,1); w=nz(np.cross(ta,o)); q=C[j]; w=nz(w+ta*.25*(-1)**i); t.add(tube([tuple(q-w*L-o*.012),tuple(q+o*.020),tuple(q+w*L-o*.012)],[r]*3,6),bo,0)
# ---------- Plüschleib ----------
s=T('plüsch','#c28a52',.0125,10000,False,.84,src='#b07a48',tau=.045)
KO=V(0,1.160,.020); KR=V(.640,.590,.500)
s.add(ell(tuple(KO),tuple(KR)),'body').add(ell((0,1.500,-.010),(.470,.300,.360)),'body',.12)
s.add(ell((0,2.180,.020),(.480,.430,.410)),'head',.05).add(ell((0,2.060,.340),(.250,.205,.190)),'head',.05)
for sd in (1,-1): s.add(ell((sd*.400,2.535,-.010),(.185,.185,.085),rot(0,sd*.25,0)),'head',.03).cut(ell((sd*.415,2.540,.075),(.120,.122,.060),rot(0,sd*.25,0)),.025)
s.cut(ell((.560,2.640,.0),(.075,.085,.20),rot(0,0,.6)),.02) # eingerissenes Ohr
s.add(tube([(-.050,2.330,.420),(-.190,2.370,.410),(-.350,2.330,.290)],[.030,.052,.020],9),'head',.03).cut(ell(tuple(E+V(0,0,.04)),(.090,.076,.080)),.014)
L_=lambda e,up,o,a,d:lid(e,ER,up,o,a,d); s.add(L_(E,1,.012,(.55,1,-.02),.019),'head',.007).add(L_(E,0,.044,None,.018),'head',.008)
s.add(cap(tuple(SH*V(-1,1,1)+V(.06,.02,0)),(-1.077,1.259,0),.230,.190),'armR',.06).add(cap((-1.077,1.259,0),(-1.400,1.030,0),.190,.215),'foreR',.05).add(ell((-1.470,.980,.010),(.245,.215,.235),rot(0,0,.62)),'foreR',.05)
for sd in (1,-1):
    L='LR'[sd<0]; s.add(cap((sd*.300,.760,0),(sd*.365,.420,.02),.255,.225),'leg'+L,.06).add(cap((sd*.365,.420,.02),(sd*.385,.200,.04),.222,.215),'shin'+L,.05).add(tube([(sd*.385,.170,-.02),(sd*.395,.190,.200),(sd*.405,.270,.400)],[.190,.205,.215],8),'shin'+L,.05)
s.add(ell((0,.740,0),(.500,.200,.400)),'hip',.05)
# Jeans-Arm links: aufgekrempeltes Hosenbein
je=T('jeans','#466fae',.0120,3200,False,.78,src='#4a6ab0',tau=.04)
je.add(cap(tuple(SH-V(.06,-.02,0)),(1.077,1.259,0),.240,.200),'armL').add(cap((1.077,1.259,0),(1.235,1.145,0),.205,.215),'foreL',.05).cut(custom(lambda p:-((p-V(1.255,1.131,0))@U),(1.5,.95,0),.6),.01)
s.add(cap((1.077,1.259,0),(1.400,1.030,0),.170,.205),'foreL',0).add(ell((1.470,.980,.010),(.245,.215,.235),rot(0,0,-.62)),'foreL',.05)
for k_ in range(16): a=k_*pi/8; d=N*np.cos(a)+V(0,0,1)*np.sin(a); q=V(1.235,1.145,0)+d*.205; je.add(zot(tuple(q),tuple(U+d*.18),tuple(d),.10+.05*(k_%3),.040,.4),'foreL',.01)
je.add(box(tuple(SH+U*.24+V(0,0,.215)+N*.01),(.095,.085,.022),.016,rot(0,0,-.62)),'armL',.006); je.groove(tube([tuple(SH-V(.06,-.02,0)+N*.235),tuple(V(1.077,1.259,0)+N*.20),tuple(V(1.235,1.145,0)+N*.215)],[.001]*3,9),.018,.014)
# heller Plüsch: Bauch, Schnauze, Ohren, Pfotenballen
h=T('hell','#f3dcae',.0115,4200,False,.84,src='#f0d8a8',tau=.04)
h.add(ell((0,2.035,.420),(.215,.168,.150)),'head').add(ell((.085,2.005,.455),(.120,.105,.115)),'head',.04).add(ell((-.085,2.005,.455),(.120,.105,.115)),'head',.04)
for sd in (1,-1): h.add(ell((sd*.408,2.538,.030),(.118,.120,.036),rot(0,sd*.25,0)),'head',0).add(ell((sd*.410,.275,.585),(.160,.168,.045),rot(-.30,0,0)),'shin'+'LR'[sd<0],0); [h.add(ell((sd*(.410)+x,.440-.9*abs(x)*.35,.590),(.046,.046,.030)),'shin'+'LR'[sd<0],0) for x in (-.11,0,.11)]
BZ=V(0,1.140,.400); BR_=V(.440,.450,.170) # Bauchstoff mit Riss
def bauch(p): q=(p-KO)/(KR+.022); l=(ln(q)-1)*.50; f=np.sqrt((p[...,0]/.450)**2+((p[...,1]-1.170)/.440)**2)-1; return smax(np.abs(l)-.024,np.maximum(f*.4,-p[...,2]),.014)
h.add(custom(bauch,(0,1.16,.30),.62),'body',0)
RISS=lambda y:.115*np.sqrt(np.clip(1-((y-1.190)/.290)**2,0,1))*(1+.25*np.sin(y*16))
riss=lambda ex:custom(lambda p:np.maximum((np.abs(p[...,0]-.03*np.sin(p[...,1]*6))-RISS(p[...,1])-ex)*.8,np.maximum(.20-p[...,2],np.abs(p[...,1]-1.190)-.300-ex)),(0,1.19,.50),.60)
h.cut(riss(0),.02); s.cut(riss(-.01),.02)
# ---------- Reißverschluss, Glühen, Augen im Bauch ----------
gl=T('glut','#d95aff',.0120,900,False,.3,0,.95,src='#ff5ad8'); gl.add(ell((0,1.190,.345),(.125,.285,.060)),'body',0)
ia=T('inaugen','#fff6c8',.0065,500,False,.1,0,1.0,src='#fff0a0'); ip=T('inpup','#26103a',.0060,250,False,.2,src='#1a121e')
for x,y,r in ((-.040,1.270,.034),(.040,1.280,.040),(.010,1.105,.028),(-.048,1.110,.024)): ia.add(ell((x,y,.415),(r,r,.018)),'body',0); ip.add(ell((x+.006,y-.004,.432),(r*.45,r*.50,.010)),'body',0)
me=T('zipper','#e9edf6',.0080,3000,False,.18,1,src='#ffffff'); zb=T('zband','#7a3aa8',.0100,1200,False,.8,src='#6a3ab0')
zo=lambda x,y:.020+np.sqrt(max(.04,1-(x/(KR[0]+.022))**2-((y-KO[1])/(KR[1]+.022))**2))*(KR[2]+.022)
for sd in (1,-1):
    P=[]
    for y in np.linspace(1.500,.885,17): x=sd*float(RISS(np.array(y)))+.03*np.sin(y*6)+sd*.020; P.append(V(x,y,zo(x,y)))
    zb.add(tube([tuple(q) for q in P],[.030]*17,26,((0,0,1),.5)),'body',0)
    for i,q in enumerate(curve([tuple(a) for a in P],20)): me.add(box(tuple(q+V(-sd*.022,0,.014)),(.026,.011,.015),.005,rot(0,0,.1*sd)),'body',0)
q=V(.03*np.sin(9.0),1.535,zo(0,1.535)+.02); go=T('gold','#f0a92c',.0085,3600,False,.20,1,src='#ffd86a'); go.add(box(tuple(q),(.040,.052,.026),.014),'body',0).add(reif(tuple(q+V(0,-.05,.030)),V(1,0,0),.030,.011),'body',0).add(box(tuple(q+V(.03,-.155,.040)),(.024,.075,.011),.010,rot(0,0,.25)),'body',0)
# Füllwatte quillt heraus
wa=T('watte','#fffaf2',.0120,3600,False,.9,src='#ffffff',tau=.04)
for i,(x,y,r) in enumerate(((.100,1.010,.062),(.050,.945,.070),(-.050,.950,.064),(-.110,1.020,.050),(.000,.905,.062),(.120,1.110,.040),(.060,.870,.048))): wa.add(ell((x,y,zo(x,y)+.018),(r,r*.9,r*.85)),'body',.02)
for d in ((0,0,0),(.07,.05,.02),(-.05,.07,.03),(.03,.10,-.03),(.09,-.02,-.03),(-.02,-.04,.05)): wa.add(ell(tuple(V(.540,2.615,.0)+V(*d)*.8),.056),'head',.02); wa.add(ell(tuple(V(-.625,1.790,.070)+V(*d)),.062),'armR',.02)
# ---------- Gesicht ----------
na=T('nase','#3a1f24',.0085,600,False,.22,src='#2a1a18'); na.add(ell((0,2.125,.575),(.100,.068,.055)),'head').add(ell((0,2.090,.580),(.050,.050,.045)),'head',.02)
nh=T('naht','#4a2434',.0080,3600,False,.65,src='#3a2430')
nh.add(tube([(0,2.060,.598),(0,1.985,.600)],[.014]*2,4),'head',0).add(tube([(0,1.985,.598),(.090,1.925,.585),(.190,1.945,.530),(.245,2.010,.460)],[.015]*4,11),'head',0).add(tube([(0,1.985,.598),(-.090,1.925,.585),(-.190,1.945,.530),(-.245,2.010,.460)],[.015]*4,11),'head',0)
z=T('zahn','#fff6e0',.0070,500,False,.2,src='#fff6e0')
for x,y,zz in ((.075,1.930,.592),(-.075,1.930,.592),(.170,1.938,.548),(-.170,1.938,.548)): z.add(tube([(x,y,zz),(x*1.02,y-.045,zz+.008),(x*1.02,y-.085,zz-.006)],[.026,.019,.004],6),'head',0)
T('auge','#fff3da',.0055,500,False,.05,0,.40,src='#ff4a3a').add(ell(tuple(E),ER),'head')
def knopf(t,c,n,r,bo_):
    c=V(*c); n=nz(V(*n)); u=nz(np.cross(V(0,1,0),n)); v=np.cross(n,u); R=np.stack([u,v,n],1); t.add(zyl(tuple(c),tuple(n),r,r*.94,.034,.012),bo_,0).add(reif(tuple(c+n*.032),n,r*.86,.024),bo_,.008)
    for a in range(4): b=a*pi/2+pi/4; h_=c+R@V(np.cos(b)*r*.34,np.sin(b)*r*.34,0); t.cut(cap(tuple(h_-n*.03),tuple(h_+n*.2),r*.135),.006)
    for a in (0,1): b=a*pi/2+pi/4; d=R@V(np.cos(b),np.sin(b),0)*r*.34; fa.add(tube([tuple(c-d),tuple(c-d*.6+n*.050),tuple(c+d*.6+n*.050),tuple(c+d)],[r*.085]*4,9),bo_,0)
fa=T('faden','#ffd98a',.0070,700,False,.6,src='#ffe0a0'); kn=T('knopf','#3b3350',.0080,1500,False,.20,src='#24202e'); knopf(kn,(.195,2.235,.420),(.38,.12,1),.145,'head')
fa.add(tube([(.195,2.235,.47),(.290,2.130,.470),(.300,2.030,.440),(.340,1.960,.420)],[.011]*4,11),'head',0)
nh.add(tube([(.040,2.375,.430),(.190,2.440,.375),(.360,2.425,.270)],[.030,.046,.020],9),'head',.0)
naht(nh,[tuple(V(.690,1.540,0)+(N*np.cos(a)+V(0,0,1)*np.sin(a))*.245) for a in np.linspace(-.5,2.9,9)],11,'armL',.050,.014,lambda p:p-V(.69,1.54,0)); naht(nh,[(-.330,2.100,.330),(-.400,2.240,.225),(-.390,2.390,.170)],6,'head',.045,.013,lambda p:p-V(0,2.18,.02)); naht(nh,[(0,2.600,.020),(.02,2.560,.190),(-.01,2.450,.330)],6,'head',.040,.012,lambda p:p-V(0,2.18,.02))
# ---------- Plüschbüschel, Flicken ----------
pb=T('büschel','#a86f3c',.0110,4600,False,.84,src='#97683d',tau=.04)
for sd in (1,-1):
    for i in range(7): a=-.4+i*.32; pb.add(zot((sd*(.445+.01*np.sin(a)),2.150-.24*np.sin(a),.060-.02*i),(sd*.8,-.3-.5*np.sin(a),.1),(sd*.3,.1,1),.17,.060),'head',.01)
    for i in range(5): pb.add(zot((sd*(.38+.07*np.cos(i)),.700-.01*i,-.15+.10*i),(sd*.3,-1,.1),(sd,.1,.1),.15,.055),'leg'+'LR'[sd<0],.01)
for i in range(5): pb.add(zot((-.06+.03*i,2.585,.10-.03*abs(i-2)),((i-2)*.35,1,.25),(0,.1,1),.17,.045),'head',.01)
for k_ in range(9): a=k_*2*pi/9; d=V(-N[0],N[1],0)*np.cos(a)+V(0,0,1)*np.sin(a); q=V(-1.380,1.045,0)+d*.205; pb.add(zot(tuple(q),tuple(V(-U[0],U[1],0)*.9+d*.4),tuple(d),.17,.060),'foreR',.01)
fl=[T('flicken','#e0455e',.0105,1500,False,.8,src='#e8476a',tau=.04),T('flicken2','#58b7a2',.0105,1500,False,.8,src='#4ab0a0',tau=.04)]
def flick(t,c,r3,pos,sz,bo_,dr): # Flicken auf einem Ellipsoid
    c=V(*c); r3=V(*r3); d=nz(V(*pos)); q0=c+d*r3; o=nz(d/r3); u=nz(np.cross(V(0,1,0),o)); v=np.cross(o,u); u,v=u*np.cos(dr)+v*np.sin(dr),v*np.cos(dr)-u*np.sin(dr); rm=float(r3.min())
    t.add(custom(lambda p:smax(np.abs((ln((p-c)/r3)-1)*rm-.012)-.014,np.maximum(np.maximum(np.abs((p-q0)@u),np.abs((p-q0)@v))-sz,-((p-q0)@o)-.16),.014),tuple(q0),sz*1.5+.05),bo_,0)
    for i in range(12):
        g=(i%3-1)*sz*.62; X,Y=((sz,g),(g,sz),(-sz,g),(g,-sz))[i//3]; e=((1,0),(0,1),(1,0),(0,1))[i//3]; w=q0+u*X+v*Y; m=c+(w-c)/ln((w-c)/r3); k_=u*e[0]+v*e[1]; nh.add(tube([tuple(m-k_*.042+o*.012),tuple(m+o*.034),tuple(m+k_*.042+o*.006)],[.012]*3,6),bo_,0)
flick(fl[0],KO,KR,(-.92,.10,.42),.120,'body',.2); flick(fl[1],(0,2.180,.020),(.480,.430,.410),(.45,.86,.20),.095,'head',.3); flick(fl[1],(-.385,.200,.04),(.215,.34,.222),(-.9,.55,.35),.090,'shinR',-.2); flick(fl[0],(.365,.60,.02),(.245,.40,.240),(.75,.05,.66),.090,'legL',.15)
# ---------- Krallen aus Stopfnadeln, Schleife ----------
for sd in (1,-1):
    for zz in (-.13,0,.13): b_=V(sd*1.590,.870,zz+.03); d=nz(V(sd*.62,-.75,.12+zz*.8)); me.add(tube([tuple(b_-d*.05),tuple(b_+d*.10),tuple(b_+d*.21+V(-sd*.02,0,.02)),tuple(b_+d*.32+V(-sd*.06,0,.03))],[.036,.034,.024,.003],9),'fore'+'LR'[sd<0],0)
sb=T('schleife','#e0395c',.0110,2600,False,.5,src='#e8476a',tau=.04); SB=V(0,1.720,.360)
for sd in (1,-1): sb.add(tube([tuple(SB),tuple(SB+V(sd*.150,.060,.020)),tuple(SB+V(sd*.290,.095,-.030)),tuple(SB+V(sd*.330,.010,-.040))],[.055,.100,.145,.100],10,((0,.1,1),.48)),'body',.02).add(tube([tuple(SB),tuple(SB+V(sd*.090,-.120,.050)),tuple(SB+V(sd*.170,-.270,.070))],[.050,.062,.070],8,((0,.1,1),.30)),'body',.02).groove(tube([tuple(SB+V(sd*.05,.02,.06)),tuple(SB+V(sd*.18,.07,.10)),tuple(SB+V(sd*.28,.09,.06))],[.001]*3,8),.018,.014)
sb.add(ell(tuple(SB+V(0,0,.030)),(.070,.075,.060)),'body',.01).add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.400,(p[...,2]-.01)/.360)-1)*.38-.026,np.abs(p[...,1]-1.735)-.040,.014),(0,1.735,.01),.46),'body',.02); go.add(ell(tuple(SB+V(0,-.115,.060)),(.062,.066,.062)),'body',0).cut(box(tuple(SB+V(0,-.150,.12)),(.040,.008,.05),.004),.004) # Glöckchen
# ---------- Pappkrone ----------
kr=T('krone','#ffc631',.0105,3600,False,.55,src='#ffc83a'); KC=V(.030,2.640,-.040); kx=nz(V(-.16,1,-.05)); u1=nz(np.cross(V(0,0,1),kx)); w1=np.cross(u1,kx); KM=np.stack([u1,kx,w1],1)
def krone(p): q=(p-KC)@KM; a=np.arctan2(q[...,0],q[...,2]); y=q[...,1]; l=np.hypot(q[...,0],q[...,2]); zk=np.abs(((a*7/(2*pi))%1)-.5)*2; top=.110+.150*(1-zk); return smax(np.abs(l-.305-.10*np.clip(y,0,.3))-.016,np.maximum(-.035-y,(y-top)*.72),.010)
kr.add(custom(krone,tuple(KC+kx*.1),.46),'head',0).cut(ell(tuple(KC+KM@V(-.26,.24,.20)),(.07,.06,.07)),.01) # eine Zacke abgebissen
ks=[T('klebestein','#35c6f4',.0085,600,False,.12,0,.2,src='#4ad0ff'),T('klebestein2','#ff5a8a',.0085,600,False,.12,0,.2,src='#ff8ac0')]
for i in range(7): a=(i+.5)*2*pi/7; ks[i%2].add(ell(tuple(KC+KM@V(np.sin(a)*.332,.075,np.cos(a)*.332)),(.044,.050,.036)),'head',0)
# ---------- Kuscheldecke ----------
de=T('decke','#7b46c4',.0140,5200,False,.86,src='#6a3ab0',tau=.07); YS=[1.690,1.480,1.180,.870,.560,.300,.120]
def decke(y0,y1):
    def f(p):
        y=p[...,1]; x=p[...,0]; t=np.clip((1.70-y)/1.55,0,1.1); w=.480+.420*t**.8; fa_=.040*np.sin(x*11+t*1.5)*t; zc=-.395-.05*t-.14*np.clip(t,0,1)**2+fa_+.55*np.clip(np.abs(x)-.34,0,1)**1.6; saum=.130+.035*np.sin(x*9)+.05*np.sin(x*23)*.4; return smax(np.maximum(np.abs(p[...,2]-zc)*.80-.022,np.abs(x)-w),np.maximum(np.maximum(y0-y,y-y1),saum-y),.016)
    return f
de.add(custom(decke(.84,1.72),(0,1.28,-.45),1.05),'cape',0).add(custom(decke(.05,.90),(0,.48,-.55),1.10),'cape2',.03)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=p[:,:1]; z_=p[:,2:3]
    if n=='plüsch': c=lay(c,(1-q)*.35,(.68,.56,.60)); k_=np.clip(np.sin(x*26+np.sin(y*19))*np.sin(y*24+z_*13)*.5+.5,0,1); c=lay(c,k_*.16,(.78,.70,.68)); c=lay(c,blob(p,(-.19,2.235,.42),(.12,.11,.11),0)*.5,(.52,.44,.50)); c=lay(c,np.clip((.22-y)/.2,0,1)*.4,(.66,.58,.60))
    elif n=='hell': c=lay(c,(1-q)*.35,(.82,.68,.66)); fl_=np.clip(np.sin(x*13+1)*np.sin(y*15)*3-2.1,0,1)*(y>.7)*(y<1.7); c=lay(c,fl_*.5,(.80,.62,.55)); c=lay(c,blob(p,(.41,2.54,.06),(.07,.07,.05))*.6,(1.05,.78,.78))
    elif n=='jeans': c=lay(c,(1-q)*.3,(.64,.66,.82)); r_=np.clip(np.sin((x+y*.7)*95)*.5+.5,0,1); c=lay(c,r_*.14,(.75,.78,.9)); c=lay(c,blob(p,(1.10,1.36,.14),(.12,.10,.12))*.6,(1.6,1.45,1.25))
    elif n in('flicken','flicken2'): k1=(np.abs(((x+z_)/.085%1)-.5)<.22)*1.; k2=(np.abs((y/.085%1)-.5)<.22)*1.; c=lay(c,(k1+k2)*.22,(1.25,1.9,1.8) if n=='flicken' else (1.8,1.25,1.3))
    elif n=='krone': b_=(p-KC)@KM; c=lay(c,(np.abs(b_[:,1:2]+.012)<.020)*.8,(.92,.42,.45)); k_=np.clip(np.sin(b_[:,1:2]*60+x*40)*2-1.3,0,1); c=lay(c,k_*.30,(1,.80,.6))
    elif n=='decke': # Sterne und Monde, heller Saum
        g=np.c_[(x/.235)%1-.5,(y/.235+.5*(np.floor(x/.235)%2))%1-.5]; a=np.arctan2(g[:,0],g[:,1]); r=np.hypot(g[:,0],g[:,1]); st=(r<.20*(1+.42*np.cos(a*5)))[:,None]*1.; c=c*(1-st)+np.array([1.,.84,.36])*st; c=lay(c,(1-q)*.35,(.62,.55,.80)); w=.480+.420*np.clip((1.70-y)/1.55,0,1.1)**.8; rd=((np.abs(x)>w-.065)|(y<.215+.035*np.sin(x*9)))*1.; c=c*(1-rd)+np.array([.99,.78,.90])*rd
    elif n=='schleife': c=lay(c,(1-q)*.35,(.62,.50,.62))
    elif n=='watte': c=lay(c,(1-q)*.30,(.84,.84,1.0))
    return c
auge=lambda p:augen(p*np.array([-1,1,1]),E*np.array([-1,1,1]),ER,'#ff3f2a',(.06,-.10,1),.24,'#fff6e2')
OFFEN={'plüsch','jeans','hell','krone','decke'}
STOFF={'plüsch':'haar','jeans':'stoff','hell':'haar','glut':'glut','inaugen':'glut','inpup':'glatt','zipper':'eisen','zband':'stoff','gold':'gold','watte':'stoff','nase':'glatt','naht':'stoff','zahn':'horn','faden':'stoff','knopf':'glatt','büschel':'haar','flicken':'stoff','flicken2':'stoff','schleife':'stoff','krone':'stoff','klebestein':'glatt','klebestein2':'glatt','decke':'stoff'}
DICHTE=dict(auge=1.5)
wichtig=lambda p:(p[:,1]>1.84)&(p[:,1]<2.48)&(np.abs(p[:,0])<.42)&(p[:,2]>.22)
SCHATTEN=(.22,.11,.20)
