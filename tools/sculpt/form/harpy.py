# Harpy (Gegner): Sturmharpyie. Spitze Haube, grimmiger Blick, diebischer Schmuck um den Hals, Schwingen in drei Federreihen, große Krallen
from mob import *
S,T=neu(); E=V(.118,1.555,.535); ER=.068
s=T('leib','#3f78e0',.0080,7000,True,.6,src='#5a8ad8',tau=.05)
s.add(ell((0,1.060,.020),(.265,.290,.330),rot(.3,0,0)),'body').add(ell((0,.970,-.240),(.200,.180,.230)),'body',.08)
s.add(tube([(0,1.180,.180),(0,1.300,.270),(0,1.430,.340)],[.190,.150,.145],9),'n1',.08).add(ell((0,1.545,.390),(.205,.195,.205)),'head',.05)
s.add(tube([(.020,1.620,.560),(.120,1.655,.560),(.225,1.690,.440)],[.030,.044,.010],9),'head',.02); auge(s,T,E,ER,.010,(-.60,1,0),.046,'#fff6d8')
sn=T('schnabel','#ffb02e',.0066,1500,False,.3,src='#ffb03a'); sn.add(tube([(0,1.560,.560),(0,1.560,.680),(0,1.515,.765),(0,1.435,.785)],[.075,.064,.042,.005],11),'head',0).add(tube([(0,1.485,.560),(0,1.455,.650),(0,1.440,.715)],[.055,.040,.008],8),'jaw',0)
for sd in (-1,1): sn.cut(ell((sd*.040,1.590,.655),(.012,.008,.018)),.004)
ge=T('gesicht','#fff0d8',.0080,2200,True,.6,src='#ffd8c0',tau=.05)
for a,y_,L in ((.45,1.50,.17),(.75,1.46,.20),(1.05,1.47,.19),(.55,1.41,.20),(.9,1.38,.19)): d=V(np.sin(a),0,np.cos(a)); ge.add(feder(tuple(V(0,y_,.380)+d*.150),tuple(d*.55+V(0,-.75,-.1)),tuple(d),L,.046,.34),'head',.010)
ge.add(ell((.118,1.515,.490),(.090,.090,.080)),'head',.02); ge.cut(ell(tuple(E+V(0,0,.05)),(.080,.072,.08)),.010)
# ---------- Federhaube ----------
h1=T('haube','#ffc93a',.0078,1700,False,.5,src='#ffd86a',tau=.04); h2=T('haube2','#2b55c0',.0078,1700,False,.55,src='#3a5aa8',tau=.04)
for i,(x,a,L) in enumerate(((0,.55,.40),(.060,.75,.36),(-.060,.75,.36),(.105,1.05,.29),(-.105,1.05,.29))): h2.add(feder((x,1.680,.370),(x*4,1.0-.0*i,-a),(x*2,.6,1),L,.058,.26,.10),'head',0); h1.add(feder((x*.9,1.690,.420),(x*4,1.0,-a*.9),(x*2,.6,1),L*.62,.040,.30,.10),'head',0)
# ---------- Brust: Federkragen und gestohlener Schmuck ----------
br=T('brust','#ffe6c0',.0085,3000,False,.6,src='#ffe0c8',tau=.05)
for r_,(y_,zc,R1,L) in enumerate(((1.290,.240,.155,.21),(1.190,.190,.185,.22),(1.080,.140,.210,.22),(.960,.090,.205,.20))):
    for i in range(6): a=(i-2.5+.5*(r_%2))*.34; d=V(np.sin(a),0,np.cos(a)); br.add(feder(tuple(V(0,y_,zc)+d*R1),tuple(V(0,-1,-.30)+d*.28),tuple(d),L,.060,.50),'n1' if r_==0 else 'body',.008)
ke=T('kette','#ffd24a',.0060,1300,False,.22,1,src='#ffd86a'); ro=T('stein','#ff3a5e',.0060,400,False,.08,0,.5,src='#ff5a3a')
C=V(0,1.285,.235); AX=nz((0,.72,.62)); ke.add(reif(tuple(C),AX,.212,.021),'n1',0)
u0=V(1,0,0); v0=np.cross(u0,AX)
for i in range(5): a=(i-2)*.42; q=C+(u0*np.sin(a)+v0*np.cos(a)*1)*.232; q=q if q[2]>C[2] else C+(u0*np.sin(a)-v0*np.cos(a))*.232; (ro if i==2 else ke).add(ell(tuple(q+V(0,-.025,.02)),(.040,.050,.026) if i==2 else (.030,.030,.014)),'n1',0)
# ---------- Schwingen ----------
f1=T('schwinge','#2447b8',.0095,4600,False,.55,src='#2e4886',tau=.05); f2=T('schwinge2','#4f8cf0',.0090,3600,False,.55,src='#3a5aa8',tau=.05); f3=T('schwinge3','#ffcf4a',.0085,2600,False,.5,src='#ffd86a',tau=.05)
fa=T('fluegelarm','#3f78e0',.0085,1500,False,.6,src='#5a8ad8',tau=.05)
ARM=[(.100,1.150,.080),(.190,1.170,.110),(.450,1.290,.140),(.867,1.335,.085),(1.150,1.350,.110),(1.450,1.345,.060)]; AC=curve(ARM,60)
for sd in (1,-1):
    a,b_='wing'+'LR'[sd<0],'wing'+'LR'[sd<0]+'2'; m=lambda q:(sd*q[0],q[1],q[2]); bo=lambda x:a if x<.85 else b_
    fa.add(tube([m(q) for q in ARM[:4]],[.085,.100,.066,.050],10),a,.05).add(tube([m(q) for q in ARM[3:]],[.050,.040,.018],9),b_,.03)
    for i in range(7): t=i/6; q=AC[int(40+19*t)]; an=1.40-1.20*t**1.15; o=V(np.cos(an),-.05,-np.sin(an)); f1.add(feder(m(q),m(o),(0,1,0),.56+.16*np.sin(t*2.4),.084-.010*t,.16,.05),b_,0)
    for i in range(7): t=i/6; q=AC[int(5+32*t)]; o=V(-.10+.16*t,-.20+.14*t,-1); f1.add(feder(m(q),m(o),(0,1,.1),.52+.08*t,.088,.16,.05),bo(q[0]),0)
    for i in range(9): t=i/8; q=V(*AC[int(4+52*t)])+V(0,.046,.010); o=V(-.06+.75*t**2.2,-.13+.08*t,-1); f2.add(feder(m(q),m(o),(0,1,.1),.35-.07*t**2,.070-.012*t,.20,.05),bo(q[0]),0)
    for i in range(10): t=i/9; q=V(*AC[int(4+52*t)])+V(0,.074,.040); o=V(-.02+.65*t**2,-.16,-1); f3.add(feder(m(q),m(o),(0,1,.15),.20-.04*t,.054-.010*t,.26,.06),bo(q[0]),0)
    for i in range(7): t=i/6; q=V(*AC[int(6+46*t)])+V(0,.01,.045-.02*t); f2.add(feder(m(q),m((1,-.10,-.10)),m((0,.25,1)),.22-.05*t,.050-.014*t,.30,.10),bo(q[0]),0)
# ---------- Schwanz ----------
for i in range(7): x=(i-3)/3; f1.add(feder((x*.09,1.020,-.370),(x*.45,-.03-.04*abs(x),-1),(0,1,0),.66-.10*abs(x),.078,.18,.04),'tail',.0)
for i in range(5): x=(i-2)/2; f3.add(feder((x*.07,1.060,-.350),(x*.45,0,-1),(0,1,0),.34-.05*abs(x),.058,.24,.05),'tail',0)
# ---------- Beine ----------
ho=T('hose','#3f78e0',.0085,1500,False,.6,src='#5a8ad8',tau=.04)
fu=T('fuss','#f0a22e',.0070,2200,True,.5,src='#e8a030'); kr=T('krallen','#3a2c40',.0060,900,True,.3,src='#3a2c40')
for sd in (-1,1):
    for i in range(6): a=i*1.047; d=V(np.sin(a),0,np.cos(a)); ho.add(feder((sd*.140+d[0]*.060,.880,-.030+d[2]*.060),tuple(V(0,-1,0)+d*.22),tuple(d),.20,.062,.45),'b'+'LR'[sd<0],.01)
fu.add(tube([(.136,.800,-.030),(.140,.680,-.050),(.140,.580,.0)],[.044,.034,.038],7),'b*',0)
for an,L in ((-.55,.16),(0,.18),(.55,.16),(3.14,.11)):
    d=V(np.sin(an),0,np.cos(an)); p0=V(.140,.580,.0); fu.add(tube([tuple(p0),tuple(p0+d*L*.55+V(0,.005,0)),tuple(p0+d*L-V(0,.045,0))],[.034,.032,.026],7),'b*',.012); kr.add(tube([tuple(p0+d*L-V(0,.040,0)),tuple(p0+d*(L+.042)-V(0,.070,0)),tuple(p0+d*(L+.030)-V(0,.125,0))],[.024,.017,.002],6),'b*',0)
ke.add(reif((.140,.655,-.040),nz((0,1,.3)),.046,.016),'bL',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('leib','fluegelarm'): c=lay(c,(1-q)*.35,(.62,.62,.85)); c=lay(c,np.clip((y-1.58)/.12,0,1)*.4,(.7,.72,.9)); c=lay(c,blob(p,tuple(E),(.10,.085,.10))*.55,(.45,.4,.6))
    elif n=='gesicht': c=lay(c,blob(p,tuple(E),(.095,.085,.10))*.7,(.55,.35,.42)); c=lay(c,(1-q)*.2,(.9,.75,.75))
    elif n in('schwinge','schwinge2'): c=lay(c,np.clip((-z_-.25)/.35,0,1)*.4*(x>.3),(.62,.62,.85)); c=lay(c,np.clip((x-1.45)/.5,0,1)*.6,(1.5,1.9,1.15))
    elif n=='schwinge3': c=lay(c,(1-q)*.3,(.9,.62,.5))
    elif n=='brust': c=lay(c,(np.sin((y-.02)*62)>.1)*.45,(1.02,.80,.62)); c=lay(c,np.clip((1.05-y)/.25,0,1)*.4,(.80,.85,1.1))
    elif n=='schnabel': c=lay(c,np.clip((z_-.70)/.08,0,1)*.55,(.55,.35,.35))
    return c
auge=lambda p:augen(p,E,ER,'#ff6a1e',(-.10,-.06,1),.24,'#fff6d8')
OFFEN={'schwinge','schwinge2','schwinge3','brust','haube','haube2','hose'}
STOFF=dict(leib='haar',fluegelarm='haar',schnabel='horn',gesicht='haar',haube='haar',haube2='haar',brust='haar',kette='gold',stein='glut',schwinge='haar',schwinge2='haar',schwinge3='haar',hose='haar',fuss='schuppen',krallen='horn')
DICHTE=dict(auge=1.5)
wichtig=lambda p:(p[:,2]>.44)&(p[:,1]>1.40)&(p[:,1]<1.74)&(np.abs(p[:,0])<.24)
SCHATTEN=(.10,.12,.34)
