# Reflector (Boss Rune Heart): der Ritter im Spiegel. Statt eines Kopfes ein barocker Goldrahmen, in dessen dunklem Glas ein Gesicht leuchtet; Rüstung aus Nachtstahl, aus der Spiegelscherben wachsen, gesprungener Spiegelschild, Scherbenschwert
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=V(.811,-.585,0); N=V(.585,.811,0); H=V(1.193,1.061,0); SH=V(.510,1.550,0); EB=V(.868,1.294,0)
def scherbe(c,o,L,w,t=.030,dreh=0.): # Glassplitter: schiefes Sechseck mit Schliff
    c=V(*c); o=nz(V(*o)); h=V(0,0,1) if abs(o[2])<.8 else V(1,0,0); a=nz(np.cross(o,h)); b=np.cross(a,o); a,b=a*np.cos(dreh)+b*np.sin(dreh),b*np.cos(dreh)-a*np.sin(dreh)
    def f(p):
        q=p-c; u=q@o; x=q@a; z_=q@b; d=poly2(x,u,[(-w*.55,-L*.25),(w*.50,-L*.30),(w*1.0,L*.25),(w*.25,L),(-w*.20,L*.78),(-w*.85,L*.30)]); return np.maximum(d,np.abs(z_)-np.clip(t*.35+np.clip(-d,0,1)*.45,0,t))*.8
    return custom(f,tuple(c+o*L*.4),L*.8+w)
# ---------- Nachtstahl-Rüstung ----------
s=T('stahl','#43397e',.0110,13500,True,.30,1,src='#3a2860',tau=.03); d=T('dunkel','#241a44',.0115,6000,True,.62,src='#24163e',tau=.035); go=T('gold','#f0b040',.0080,9000,False,.2,1,src='#ff5ad8',tau=.02)
d.add(ell((0,1.400,0),(.420,.330,.290)),'body').add(ell((0,1.060,0),(.300,.270,.235)),'body',.10).add(ell((0,.760,0),(.300,.170,.230)),'hip',.07).add(cap((0,1.55,0),(0,1.760,.01),.120,.100),'body',.06)
d.add(cap(tuple(SH),tuple(EB),.130,.105),'arm*',.05).add(cap(tuple(EB),tuple(H-U*.08),.110,.095),'fore*',.05).add(cap((.229,.720,.01),(.284,.400,.03),.165,.115),'leg*',.06).add(cap((.284,.400,.03),(.315,.170,0),.115,.095),'shin*',.05)
faust(s,None,tuple(H),U,N,1.10)
s.add(custom(lambda p:smax((ln((p-V(0,1.400,.015))/V(.470,.360,.335))-1)*.36,.02-p[...,1]+1.13,.03),(0,1.40,.02),.52),'body',0).groove(tube([(.0,1.740,.240),(0,1.500,.365),(0,1.200,.300)],[.001]*3,11),.020,.016).add(tube([(.050,1.300,.325),(.200,1.390,.310),(.330,1.560,.210)],[.022,.032,.012],9),'body',.02)
for i in range(3): y=1.110-.095*i; s.add(custom(lambda p,y=y:smax(np.abs(np.hypot(p[...,0]/.315,p[...,2]/.262)-1)*.28-.022,np.abs(p[...,1]-y-.16*np.abs(p[...,0]))-.052,.014),(0,y,0),.40),'body',0)
An=V(np.sin(.55),np.cos(.55),0); PS=V(.560,1.590,0)
for k,(u,r) in enumerate(((.0,.290),(-.105,.300),(-.205,.290))): s.add(schale(PS-An*(-.02)+U*(.11*k)-An*.03*k,(r*.95,r*.86,r),.020,An,.02),'arm*',0)
s.add(mansch(tuple(H-U*.225),U,N,.120,.175,.130,.020,6),'fore*',0).add(tube([tuple(H-U*.28+N*.155),tuple(H-U*.33+N*.24),tuple(H-U*.42+N*.33)],[.060,.040,.005],7,((0,0,1),.5)),'fore*',.01)
s.add(mansch((.300,.290,.010),nz(V(.09,-1,0)),V(1,.09,0),.155,.125,.130,.020,6),'shin*',0).add(ell((.284,.430,.085),(.105,.115,.085)),'leg*',0).add(tube([(.284,.450,.150),(.286,.530,.200),(.290,.630,.200)],[.045,.034,.005],7),'leg*',.014)
s.add(ell((.320,.085,.060),(.125,.085,.180)),'shin*',0).add(tube([(.325,.080,.170),(.335,.065,.320),(.340,.110,.470)],[.090,.062,.006],9),'shin*',.02)
def tasse(a0,lo,w0): # Schurzplatte: Kegelstück mit spitzem Ende
    def f(p): y=p[...,1]; u=np.clip((.870-y)/.40,0,1.1); a=np.abs((np.arctan2(p[...,0],p[...,2])-a0+pi)%(2*pi)-pi); r=np.hypot(p[...,0]/(.330+.130*u),p[...,2]/(.275+.120*u)); return smax(np.abs(r-1+.06*a*a)*.33-.020,smax(np.maximum(y-.880,lo+.55*a**1.6-y),(a-w0)*.38,.02),.014)*.8
    return custom(f,(.38*np.sin(a0),.68,.34*np.cos(a0)),.36)
for a0,lo,w0 in ((.56,.440,.40),(1.48,.480,.42),(2.40,.420,.42)): s.add(tasse(a0,lo,w0),'hip',0)
gd=T('griff','#241a44',.0110,1200,False,.62,src='#24163e')
# Goldkanten
go.add(tube([(np.sin(a)*.315,.855,np.cos(a)*.262) for a in np.linspace(0,2*pi,25)],[.030]*25,40),'hip',0)
for sd in (1,-1):
    m=lambda q:tuple(V(*q)*V(sd,1,1)); L='LR'[sd<0]
    go.add(reif(m(PS+An*.012),m(An),.272,.026),'arm'+L,0).add(reif(m(H-U*.345),m(U),.160,.022),'fore'+L,0).add(reif(m((.290,.410,.010)),m((.09,-1,0)),.158,.020),'shin'+L,0)
    go.add(tube([m((.050,1.700,.270)),m((.190,1.640,.290)),m((.330,1.590,.230))],[.020,.024,.012],9),'body',0)
# ---------- Spiegelkopf ----------
HC=V(0,2.160,.080); gl=T('glas','#141036',.0085,1500,False,.06,.6,src='#9ae8ff'); gl.add(custom(lambda p:(lambda q:np.maximum((np.hypot(q[...,0]/.300,q[...,1]/.390)-1)*.30,np.abs(q[...,2]-.020+.10*(q[...,0]**2+q[...,1]**2))-.050))(p-HC),tuple(HC),.44),'head',0)
d.add(ell((0,1.830,.0),(.140,.110,.120)),'head',0).add(custom(lambda p:(lambda q:(ln(q/V(.315,.405,.090))-1)*.085)(p-HC+V(0,0,.045)),tuple(HC),.46),'head',.02)
def oval(r,t,zz=0,n=49): return [tuple(HC+V(np.sin(a)*(.300+r),np.cos(a)*(.390+r),.045+zz)) for a in np.linspace(0,2*pi,n)]
def ovring(c,a,b,z0,A,B,R_,krumm=0.): # ovaler Wulst mit Halbachsen a,b in der Ebene A,B
    Z=np.cross(A,B)
    def f(p): q=p-V(*c); x,y=q@A,q@B; h=np.hypot(x/a,y/b)+1e-6; g=np.hypot(x/a**2,y/b**2)+1e-6; return np.hypot((h-1)*h/g,q@Z-z0+krumm*(x*x+y*y))-R_
    return custom(f,tuple(V(*c)+Z*z0),max(a,b)+R_+.02+abs(krumm)*.4)
EX,EY=V(1,0,0),V(0,1,0)
for o_,z0,R_ in ((.045,.045,.062),(-.006,.085,.020),(.095,.035,.026)): go.add(ovring(HC,.300+o_,.390+o_,z0,EX,EY,R_),'head',.008)
for i in range(16): a=(i+.5)*pi/8; go.add(ell(tuple(HC+V(np.sin(a)*.348,np.cos(a)*.438,.098)),(.026,.026,.022)),'head',.006)
# Barockschnörkel oben, seitlich, unten
def ranke(c,sx,sy,g,dr=0.):
    P=[(0,0),(.10,.10),(.24,.12),(.33,.03),(.28,-.07),(.18,-.06),(.17,.02)]; R=lambda x,y:(x*np.cos(dr)-y*np.sin(dr),x*np.sin(dr)+y*np.cos(dr)); return tube([tuple(V(*c)+V(sx*R(x,y)[0]*g,sy*R(x,y)[1]*g,.02*np.sin(i))) for i,(x,y) in enumerate(P)],[.050*g,.054*g,.050*g,.042*g,.036*g,.030*g,.034*g],26)
for sd in (1,-1): 
    go.add(ranke((sd*.020,2.620,.110),sd,1,1.05,.10),'head',.01).add(ranke((sd*.350,2.230,.105),sd,1,.72,.85),'head',.01).add(ranke((sd*.300,1.950,.105),sd,-1,.70,.55),'head',.01).add(ranke((sd*.030,1.720,.120),sd,-1,.60,-.05),'head',.01)
go.add(tube([(0,2.600,.110),(0,2.760,.110),(0,2.930,.090)],[.060,.088,.006],8,((0,0,1),.6)),'head',.01)
pk=T('rosa','#ff4fd0',.0070,3400,False,.1,0,.7,src='#ff5ad8'); pk.add(ell((0,2.740,.155),(.052,.072,.036)),'head',0)
# Gesicht im Glas
cy=T('geist','#5ff4ff',.0062,5200,False,.1,0,1,src='#5af0ff'); FZ=lambda x,y:HC[2]+.072-.10*(x*x+(y-HC[1])**2)
for sd in (1,-1): cy.add(tube([(sd*.050,2.185,FZ(.05,2.185)),(sd*.120,2.235,FZ(.12,2.235)),(sd*.215,2.310,FZ(.215,2.31))],[.030,.050,.005],9,((0,0,1),.45)),'head',0); pk.add(ell((sd*.110,2.222,FZ(.11,2.22)+.018),(.020,.028,.012)),'head',0)
MZ=[(-.195,2.085),(-.140,1.990),(-.095,2.040),(-.050,1.960),(0,2.015),(.050,1.955),(.095,2.040),(.140,1.985),(.195,2.090)]; cy.add(tube([(x,y,FZ(x,y)) for x,y in MZ],[.006,.016,.017,.019,.019,.019,.017,.016,.006],40),'head',0)
sp=T('sprung','#c8f6ff',.0060,1000,False,.1,0,.5,src='#c8f6ff')
for P in ([(.290,2.360),(.170,2.390),(.110,2.480),(.030,2.440),(-.040,2.540)],[(.170,2.390),(.150,2.330),(.190,2.270)],[(-.290,2.090),(-.230,2.060),(-.215,1.960)]): sp.add(tube([(x,y,FZ(x,y)+.002) for x,y in P],[.009]*(len(P)-1)+[.004],len(P)*5),'head',0)
# ---------- Spiegelscherben ----------
sc=T('scherben','#a4e4ff',.0095,9500,False,.05,.55,.25,src='#8ad8ff',tau=.008); sm=T('scherbenrosa','#ff86e0',.0095,2600,False,.06,.4,.4,src='#ff5ad8',tau=.008)
for sd in (1,-1):
    for i,(x,y,z_,o,L,w) in enumerate(((.560,1.790,.030,(.25,1,.05),.46,.115),(.700,1.720,.060,(.75,1,.1),.36,.095),(.440,1.800,-.070,(-.10,1,-.25),.34,.090),(.740,1.600,-.050,(1,.45,-.2),.27,.080))): (sm if i==2 else sc).add(scherbe((sd*x,y,z_),(sd*o[0],o[1],o[2]),L,w,.036,.5*i*sd),'arm'+'LR'[sd<0],0)
    sc.add(scherbe(tuple(V(sd,1,1)*(H-U*.24)+V(0,.120,.03)),(-sd*.35,1,0),.24,.070,.028,.4),'fore'+'LR'[sd<0],0)
for i,(x,y,z_,o,L) in enumerate(((.150,1.560,-.240,(.35,1,-.7),.44),(-.190,1.500,-.230,(-.5,1,-.8),.38),(0,1.350,-.250,(.05,.7,-1),.34),(.210,1.200,-.190,(.6,.4,-1),.26),(-.170,1.160,-.200,(-.5,.3,-1),.28))): (sm if i==2 else sc).add(scherbe((x,y,z_),o,L,.095,.034,.3*i),'body',0)
# Herzscherbe in der Brust
sm.add(scherbe((.010,1.330,.330),(.18,1,.06),.25,.105,.045,0),'body',0); go.add(reif((.022,1.420,.338),nz(V(0,.10,1)),.175,.022),'body',0)
# ---------- Umhang ----------
um=T('umhang','#3c1f78',.0110,3000,False,.72,src='#2a1450',tau=.07)
def tuch(lo,hi):
    def g(p):
        y=p[...,1]; x=p[...,0]; u=np.clip((1.62-y)/1.50,0,1.05); z0=-.300-.26*u**1.2+(.025+.05*u)*np.cos(x*13+1.1*np.sin(y*2.4))*(.3+u)+.10*(np.abs(x)/.7)**2; w=.360+.38*u; rag=.060+.30*(np.abs(((x*3.3+.2)%1)-.5)*2)**1.2
        return smax(smax(np.abs(p[...,2]-z0)-.019,np.abs(x)-w,.014),np.maximum(rag-y,y-1.64),.014)*.65
    return custom(lambda p:np.maximum(g(p),np.maximum(lo-p[...,1],p[...,1]-hi)),(0,.85,-.42),1.25)
um.add(tuch(.820,3),'cape',0).add(tuch(-1,.825),'cape2',.004)
# ---------- Spiegelschild (links) ----------
C=V(1.193,1.061,4.02); w=lambda n,u,z_:tuple(C+N*n+U*u+V(0,0,z_)); NV=N # Scheibe steht quer zur Faust: Normale N, Ebene aus U und z
def schild(n,rr,t): return custom(lambda p:(lambda q:smax(np.hypot((q@U)/.50,(q[...,2]-.10)/.64)-rr,(np.abs(q@N-n+.16*((q@U)**2+(q[...,2]-.1)**2))-t)/.5,.02)*.5)(p-C),w(n,0,.10),.80)
gd.add(custom(lambda p:smax((np.hypot(((p-C)@U)/.50,((p-C)[...,2]-.10)/.64)-1.0)*.5,np.abs((p-C)@N-.150+.16*(((p-C)@U)**2+((p-C)[...,2]-.1)**2))-.030,.02),w(.15,0,.10),.80),'off',0)
gl.add(schild(.196,.90,.014),'off',0)
RO=lambda r,n0,n=49:[w(n0-.16*((np.sin(a)*.50*r)**2+(np.cos(a)*.64*r)**2),np.sin(a)*.50*r,.10+np.cos(a)*.64*r) for a in np.linspace(0,2*pi,n)]
SG=1. if np.cross(U,V(0,0,1))@N>0 else -1.
for k_,n0,R_ in ((1.,.185,.062),(.90,.215,.018)): go.add(ovring(w(0,0,.10),.50*k_,.64*k_,n0*SG,U,V(0,0,1),R_,.16*SG),'off',.004)
for i in range(8): a=i*pi/4; r=1.0; c=V(*w(.185-.16*((np.sin(a)*.5)**2+(np.cos(a)*.64)**2),np.sin(a)*.50,.10+np.cos(a)*.64)); o=nz(U*np.sin(a)*.8+V(0,0,np.cos(a))); go.add(tube([tuple(c+o*.02),tuple(c+o*.110),tuple(c+o*(.20 if i%2==0 else .15))],[.060,.055,.006],7),'off',.01)
for P in ([(0,.10),(.14,.30),(.10,.46),(.20,.60)],[(0,.10),(-.17,.20),(-.22,.36),(-.38,.42)],[(0,.10),(-.10,-.08),(-.24,-.16),(-.24,-.34)],[(0,.10),(.16,-.02),(.20,-.20),(.34,-.26)],[(.14,.30),(.28,.28),(.38,.34)],[(-.10,-.08),(.02,-.22),(-.02,-.40)]): sp.add(tube([w(.215-.16*(x*x+(y-.1)**2),x,y) for x,y in P],[.012]*(len(P)-1)+[.005],len(P)*6),'off',0)
pk.add(ell(w(.220,0,.10),(.055,.055,.055)),'off',0)
# ---------- Scherbenschwert ----------
W0=V(-1.193,1.061,4.02); UW=V(-.811,-.585,0); NW=V(-.585,.811,0); w3=lambda n,u,z_:tuple(W0+NW*n+UW*u+V(0,0,z_))
gd.add(tube([w3(0,0,-.30),w3(0,0,.12)],[.044,.044],6),'wep',0); go.add(ell(w3(0,0,-.34),(.070,.070,.060)),'wep',0).add(tube([w3(0,-.300,.26),w3(0,-.200,.13),w3(0,0,.12),w3(0,.200,.13),w3(0,.300,.26)],[.010,.050,.066,.050,.010],16),'wep',.01); pk.add(ell(w3(0,0,.14),(.066,.066,.060)),'wep',0)
def klinge(p): # aus Splittern zusammengesetzte Klinge mit leuchtenden Fugen
    q=p-W0; u=q@UW; z_=q[...,2]; n=q@NW; d_=poly2(u,z_,[(-.10,.16),(.10,.16),(.19,.55),(.13,.62),(.20,1.05),(.12,1.15),(.155,1.45),(.02,1.92),(-.10,1.60),(-.17,1.32),(-.11,1.22),(-.20,.78),(-.13,.70),(-.17,.38)]); t=np.clip(.010+np.clip(-d_,0,1)*.42,0,.045); return np.maximum(d_,np.abs(n)-t)*.8
sc.add(custom(klinge,w3(0,0,1.02),1.05),'wep',0)
for sn in (1,-1):
    for P in ([(-.12,.42),(.05,.62),(.15,.60)],[(.05,.62),(-.03,.90),(-.15,.80)],[(-.03,.90),(.06,1.14),(.13,1.10)],[(.06,1.14),(-.02,1.38),(-.13,1.28)],[(-.02,1.38),(.04,1.62)]): cy.add(tube([w3(sn*.043,x,y) for x,y in P],[.012]*(len(P)),len(P)*5),'wep',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('stahl','dunkel'): c=lay(c,(1-q)*.35,(.60,.52,.95)); c=lay(c,q*.35,(1.25,1.25,1.45)); c=lay(c,blob(p,(.01,1.43,.36),(.26,.28,.15))*.4,(1.7,.85,1.5))
    elif n=='glas': c=lay(c,np.clip(blob(p,tuple(HC+V(0,-.05,.05)),(.30,.36,.2),1),0,1)*.6,(2.2,1.6,2.2)); c=lay(c,np.clip(np.sin((p@np.array([.5,1.,.6]))[:,None]*9)*4-2.9,0,1)*.45,(2.6,3.,2.4))
    elif n in('scherben','scherbenrosa'): f=(np.sin((p@np.array([3.1,2.3,1.7]))[:,None]*3.1)*.5+.5); c=lay(c,f*.4,(.72,.80,1.05)); c=lay(c,(1-f)*.35,(1.15,1.08,1.05))
    elif n=='umhang': c=lay(c,np.clip((.9-y)/.9,0,1)*.5,(1.5,.8,1.5))
    return c
OFFEN={'stahl','dunkel','umhang'}
STOFF=dict(stahl='eisen',griff='leder',dunkel='leder',gold='gold',glas='glatt',rosa='glut',geist='glut',sprung='glut',scherben='glatt',scherbenrosa='glatt',umhang='stoff')
DICHTE=dict()
wichtig=lambda p:(p[:,1]>1.84)&(p[:,1]<2.50)&(np.abs(p[:,0])<.34)&(p[:,2]>.08)&(p[:,2]<1)
SCHATTEN=(.10,.08,.26)
