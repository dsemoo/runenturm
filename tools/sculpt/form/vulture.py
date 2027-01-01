# Vulture (Gegner): Geier mit karierter Serviette um den Hals und Knochen in der Kralle. Kahler Kopf, Federboa, zerrupfte Schwingen
from mob import *
S,T=neu(); E=V(.095,1.875,.515); ER=.052
s=T('leib','#5a3f78',.0082,6000,True,.65,src='#3a2f38',tau=.05)
s.add(ell((0,1.350,.020),(.265,.270,.330),rot(.25,0,0)),'body').add(ell((0,1.300,-.260),(.180,.160,.200)),'body',.08)
k=T('kopf','#ff9a8a',.0068,4200,True,.45,src='#e08a7a',tau=.02)
k.add(tube([(0,1.520,.240),(0,1.610,.385),(0,1.740,.400)],[.110,.082,.078],9),'n1').add(ell((0,1.835,.415),(.140,.135,.155)),'head',.04).add(ell((0,1.800,.500),(.100,.085,.090)),'head',.03)
k.add(tube([(.014,1.930,.545),(.090,1.955,.545),(.165,1.930,.455)],[.024,.040,.014],8),'head',.016); auge(k,T,E,ER,.006,(-.60,1,0),.036,'#fff0a0',.016)
for i in range(4): k.groove(tube([(np.sin(a)*.100,1.590+.045*i,.375+.006*i+np.cos(a)*.100) for a in np.linspace(-1.6,1.6,9)],[.008]*9,12),.012,.010)
k.add(tube([(.012,1.690,.475),(.018,1.640,.500),(.020,1.600,.480)],[.030,.028,.016],6),'head',.015)
sn=T('schnabel','#ffc23a',.0062,1900,False,.3,src='#f0c050'); sn.add(tube([(0,1.830,.540),(0,1.835,.680),(0,1.790,.780),(0,1.690,.805)],[.072,.060,.046,.005],12),'head',0).add(tube([(0,1.765,.540),(0,1.735,.650),(0,1.725,.720)],[.050,.038,.008],8),'jaw',0)
for sd in (-1,1): sn.cut(ell((sd*.042,1.855,.655),(.012,.008,.020)),.004)
fl=T('flaum','#fff0dc',.0080,700,False,.8,src='#8a3a34',tau=.04)
for x,a,L in ((0,.5,.15),(.035,.9,.13),(-.035,.8,.14),(.01,1.3,.13)): fl.add(zot((x,1.955,.400),(x*9,1,-a),(0,.5,1),L,.020,.6),'head',.006)
# ---------- Federboa ----------
bo_=T('boa','#fff2dc',.0088,5200,False,.8,src='#f4ecdc',tau=.05); C=V(0,1.530,.245); AX=nz((0,.82,.57)); u0=V(1,0,0); v0=np.cross(u0,AX)
for r_,(R_,L,h_) in enumerate(((.150,.200,.02),(.165,.180,-.045))):
    for i in range(15): a=(i+.5*r_)/15*2*pi; d=u0*np.sin(a)+v0*np.cos(a); bo_.add(zot(tuple(C+d*R_*.80+AX*h_),tuple(d+AX*(.35-.75*r_)+V(0,.0,0)),tuple(AX*(1-r_)+d*.3),L,.056,.6),'n1',.012)
# ---------- Serviette ----------
sv=T('serviette','#ffffff',.0066,3200,False,.7,src='#c8c1b4'); BC=V(0,1.350,.040); BR_=V(.312,.335,.415)
def sf(p): q=p-BC; l=np.sqrt(((q/BR_)**2).sum(-1)); x=p[...,0]; y=p[...,1]; e=poly2(x,y+.012*np.sin(x*26),[(-.215,1.560),(.215,1.560),(.012,1.150)]); d=np.abs((l-1)*.33-.012*np.sin(x*24+1.0)*np.clip((1.62-y)*3,0,1))-.010; return smax(smax(d,e,.008),-(p[...,2]-.05),.01)*.75
sv.add(custom(sf,(0,1.38,.34),.36),'body',0); sv.add(tube([(np.sin(a)*.165,1.525-.05*np.cos(a),.245+np.cos(a)*.150) for a in np.linspace(0,2*pi,21)],[.024]*21,28),'n1',0)
for sd in (-1,1): sv.add(tube([(sd*.02,1.60,.075),(sd*.10,1.65,-.03),(sd*.15,1.62,-.10)],[.026,.044,.030],8,((0,.3,1),.45)),'n1',0)
# ---------- Schwingen ----------
f1=T('schwinge','#33234e',.0100,5200,False,.6,src='#2a2028',tau=.05); f2=T('schwinge2','#6c4c92',.0095,3600,False,.6,src='#483840',tau=.05); f3=T('schwinge3','#b58ac8',.0090,2400,False,.6,src='#5a4650',tau=.05); fa=T('fluegelarm','#5a3f78',.0088,1500,False,.65,src='#3a2f38',tau=.05)
ARM=[(.100,1.420,.050),(.255,1.480,.090),(.520,1.590,.130),(.867,1.640,.085),(1.130,1.655,.110),(1.420,1.650,.060)]; AC=curve(ARM,60)
for sd in (1,-1):
    a,b_='wing'+'LR'[sd<0],'wing'+'LR'[sd<0]+'2'; m=lambda q:(sd*q[0],q[1],q[2]); bo=lambda x:a if x<.85 else b_
    fa.add(tube([m(q) for q in ARM[:4]],[.090,.105,.068,.050],10),a,.05).add(tube([m(q) for q in ARM[3:]],[.050,.040,.018],9),b_,.03)
    for i in range(6): t=i/5; q=AC[int(38+21*t)]; an=1.35-1.20*t**1.1; o=V(np.cos(an),.05,-np.sin(an)); f1.add(feder(m(q),m(o),(0,1,0),.58+.14*np.sin(t*2.4)-.14*(i==2),.082-.012*t,.16,.07),b_,0)
    for i in range(7): t=i/6; q=AC[int(5+32*t)]; o=V(-.10+.16*t,-.18+.14*t,-1); f1.add(feder(m(q),m(o),(0,1,.1),.52+.08*t-.14*(i==3),.090,.16,.05),bo(q[0]),0)
    for i in range(9): t=i/8; q=V(*AC[int(4+52*t)])+V(0,.046,.010); o=V(-.06+.75*t**2.2,-.13+.08*t,-1); f2.add(feder(m(q),m(o),(0,1,.1),.36-.07*t**2,.072-.012*t,.20,.05),bo(q[0]),0)
    for i in range(10): t=i/9; q=V(*AC[int(4+52*t)])+V(0,.074,.040); o=V(-.02+.65*t**2,-.16,-1); f3.add(feder(m(q),m(o),(0,1,.15),.20-.04*t,.054-.010*t,.26,.06),bo(q[0]),0)
    for i in range(7): t=i/6; q=V(*AC[int(6+46*t)])+V(0,.01,.045-.02*t); f2.add(feder(m(q),m((1,-.10,-.10)),m((0,.25,1)),.22-.05*t,.050-.014*t,.30,.10),bo(q[0]),0)
for i in range(6): x=(i-2.5)/2.5; f1.add(feder((x*.08,1.320,-.340),(x*.40,-.05-.04*abs(x),-1),(0,1,0),.66-.10*abs(x)-.12*(i==1),.080,.18,.04),'tail',0)
for i in range(5): x=(i-2)/2; f3.add(feder((x*.07,1.360,-.320),(x*.45,0,-1),(0,1,0),.32-.05*abs(x),.058,.24,.05),'tail',0)
# ---------- Beine, Knochen ----------
ho=T('hose','#7a589e',.0085,1500,False,.65,src='#5a4650',tau=.04)
fu=T('fuss','#ffb43a',.0066,2200,True,.5,src='#d8b04a'); kr=T('krallen','#2c2038',.0058,900,True,.3,src='#d8b04a')
for sd in (-1,1):
    for i in range(6): a=i*1.047; d=V(np.sin(a),0,np.cos(a)); ho.add(feder((sd*.140+d[0]*.060,1.190,-.030+d[2]*.060),tuple(V(0,-1,0)+d*.22),tuple(d),.20,.062,.45),'b'+'LR'[sd<0],.01)
fu.add(tube([(.136,1.110,-.030),(.138,1.000,-.050),(.138,.900,.0)],[.042,.032,.036],7),'b*',0)
for an,L in ((-.55,.13),(0,.15),(.55,.13),(3.14,.09)):
    d=V(np.sin(an),0,np.cos(an)); p0=V(.138,.900,.0); fu.add(tube([tuple(p0),tuple(p0+d*L*.55+V(0,.005,0)),tuple(p0+d*L-V(0,.045,0))],[.032,.030,.024],7),'b*',.012); kr.add(tube([tuple(p0+d*L-V(0,.040,0)),tuple(p0+d*(L+.036)-V(0,.066,0)),tuple(p0+d*(L+.020)-V(0,.115,0))],[.022,.015,.002],6),'b*',0)
kn=T('knochen','#fff4da',.0064,900,False,.5,src='#d8b04a'); kn.add(tube([(-.340,.800,.045),(-.140,.815,.060),(.060,.800,.045)],[.034,.026,.034],9),'bR',0)
for x in (-.350,.070):
    for o in (-.026,.026): kn.add(ell((x,.800+o,.045),(.036,.032,.034)),'bR',.012)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('leib','fluegelarm'): c=lay(c,(1-q)*.35,(.62,.58,.8)); c=lay(c,q*.15,(1.25,1.15,1.2))
    elif n=='kopf': c=lay(c,(1-q)*.35,(.82,.55,.62)); c=lay(c,blob(p,tuple(E),(.080,.07,.08))*.6,(.62,.28,.42)); c=lay(c,blob(p,(0,1.64,.49),(.05,.07,.05))*.5,(1.0,.45,.45))
    elif n=='serviette': a=(np.floor(p[:,:1]/.046)+np.floor(y/.046)*1); k=((np.floor(p[:,:1]/.046)%2)+(np.floor(y/.046)%2))/2; c=c*(1-k)+np.array([.86,.12,.14])*k; c=lay(c,(1-q)*.15,(.85,.75,.8))
    elif n in('schwinge','schwinge2'): c=lay(c,np.clip((x-1.45)/.5,0,1)*.6,(.55,.5,.7)); c=lay(c,np.clip((-z_-.30)/.35,0,1)*.4*(x>.3),(.6,.6,.8))
    elif n=='boa': c=lay(c,(1-q)*.35,(.80,.68,.75))
    elif n=='schnabel': c=lay(c,np.clip((z_-.72)/.08,0,1)*.6,(.45,.28,.30))
    elif n=='knochen': c=lay(c,(1-q)*.3,(.8,.65,.55))
    return c
auge=lambda p:augen(p,E,ER,'#a8d82a',(-.12,-.12,1),.18,'#fff0a0')
OFFEN={'schwinge','schwinge2','schwinge3','boa','hose','serviette','flaum'}
STOFF=dict(leib='haar',fluegelarm='haar',kopf='haut',schnabel='horn',flaum='haar',boa='haar',serviette='stoff',schwinge='haar',schwinge2='haar',schwinge3='haar',hose='haar',fuss='schuppen',krallen='horn',knochen='horn')
DICHTE=dict(auge=1.5)
wichtig=lambda p:(p[:,2]>.44)&(p[:,1]>1.70)&(p[:,1]<1.98)&(np.abs(p[:,0])<.18)
SCHATTEN=(.14,.08,.24)
