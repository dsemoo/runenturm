# Draugr (Gegner): tiefgefrorener Wikinger. Schultern voller Eiszapfen, Bart aus Eis, abgebrochenes Horn, halb freier Schädel, Axt im Eisblock
from mob import *
S,T=neu(); EB=(.779,1.099,0); H=(1.056,.901,0); U,N=arm(EB,H); SH=(.450,1.330,0)
E=V(.108,1.690,.225); ER=.062
s=T('haut','#5fa6b8',.0092,7000,True,.5,src='#5f8a93',tau=.04)
s.add(ell((0,1.670,.030),(.250,.255,.235)),'head').add(ell((0,1.560,.110),(.205,.130,.170)),'head',.06).add(ell((.120,1.610,.170),(.080,.055,.070)),'head',.04).add(ell((0,1.640,.285),(.050,.046,.055)),'head',.025).add(tube([(0,1.740,.235),(0,1.680,.270)],[.030,.034],5),'head',.02)
s.add(tube([(.015,1.755,.235),(.105,1.775,.235),(.205,1.755,.150)],[.034,.046,.024],8),'head',.025)
auge(s,T,E,ER,.008,(-.50,1,0),.040,'#d8fbff')
s.add(ell((0,1.190,.010),(.400,.290,.270)),'body').add(ell((0,.900,.050),(.335,.270,.275)),'body',.09).add(ell(SH,(.180,.165,.175)),'arm*',.08).add(cap(SH,EB,.140,.108),'arm*',.06).add(cap(EB,tuple(V(*H)-U*.09),.110,.122),'fore*',.04)
faust(s,None,H,U,N,.98)
ho=T('hose','#4a4a66',.0095,2400,True,.8,src='#41352c',tau=.04); ho.add(ell((0,.655,.005),(.300,.130,.225)),'hip',0).add(cap((.208,.620,0),(.250,.340,.02),.165,.130),'leg*',.05)
fz=T('fell','#c8b496',.0098,7600,False,.85,src='#6a5a48',tau=.05)
for i in range(26): a=i/26*2*pi; d=V(np.sin(a),0,np.cos(a)); fr=max(0,d[2]); q=V(d[0]*.400,1.475-.05*fr,d[2]*.235); fz.add(zot(tuple(q),(d[0]*.9,-.75,d[2]*.9),tuple(d+V(0,.5,0)),.300 if i%2 else .240,.085,.5),'body',.014)
fz.add(tube([(np.sin(a)*.320,1.505-.03*np.cos(a),np.cos(a)*.190) for a in np.linspace(0,2*pi,25)],[.085]*25,36),'body',.03)
for sd in (-1,1):
    for i in range(9): a=i/9*2*pi; fz.add(zot((sd*(.262+np.sin(a)*.130),.330,.020+np.cos(a)*.130),(sd*np.sin(a)*.35,-1,np.cos(a)*.35),(sd*np.sin(a),0,np.cos(a)),.130,.056,.5),'shinR' if sd<0 else 'shinL',.012)
# ---------- Schädelseite, Mund ----------
kn=T('knochen','#eadfc4',.0072,900,False,.5,src='#cfd8d8'); kn.add(ell((-.165,1.555,.160),(.085,.075,.090)),'head',0).add(tube([(-.110,1.505,.255),(-.185,1.520,.180),(-.215,1.600,.080)],[.030,.036,.026],7),'head',.02)
z=T('zahn','#fff0cc',.0060,700,False,.35,src='#fff0cc')
for i in range(6): x=-.150+.046*i; zz=.300-1.15*x*x-.02*(i<2); z.add(box((x,1.540,zz),(.019,.030,.014),.008,rot(0,x*3,0)),'head',0)
T('mund','#1a1a30',.0080,300,True,.5,src='#2a1016').add(ell((0,1.535,.230),(.155,.045,.060)),'head')
# ---------- Eisbart ----------
ei=T('eis','#a8f0ff',.0078,6200,False,.10,0,.28,src='#b8c4c4',tau=.04)
def zapfen(q,o,L,r,bone,k=.012): q=V(*q); o=nz(o); ei.add(tube([tuple(q-o*L*.08),tuple(q+o*L*.40),tuple(q+o*L)],[r,r*.72,.004],6),bone,k)
for i in range(13): a=(i-6)*.235; d=V(np.sin(a),0,np.cos(a)); zapfen((d[0]*.185,1.510+.035*abs(a),.060+d[2]*.190),(d[0]*.20,-1,.16*d[2]),(.42-.045*abs(i-6))*(1 if i%2==0 else .72),.050,'head')
for sd in (-1,1): ei.add(tube([(.012*sd,1.600,.322),(sd*.085,1.590,.315),(sd*.160,1.525,.265),(sd*.185,1.420,.240)],[.036,.040,.032,.005],9),'head',.012)
br=T('braue','#e6f7ff',.0068,700,True,.7,src='#e8f4f8')
for i in range(3): br.add(zot((.050+.065*i,1.785+.014*i,.262-.040*i),(.8,.35-.1*i,.1),(0,.5,1),.100,.032),'head',.008)
# ---------- Helm ----------
st=T('stahl','#59668a',.0085,4200,True,.36,1,src='#4a4e56'); HC=V(0,1.740,-.010); AX=nz((0,1,-.10)); st.add(schale(tuple(HC),(.285,.275,.282),.017,AX,.030),'head',0)
go=T('gold','#d79a38',.0075,4800,False,.30,1,src='#7a5a30'); go.add(custom(lambda p:(lambda q:smax(np.abs(np.hypot(q[...,0]/.300,(q[...,2])/.298)-1)*.29-.016,np.abs(q@AX-.035)-.036,.010))(p-HC),tuple(HC),.34),'head',0)
go.add(custom(lambda p:(lambda q:smax(smax(np.abs(np.sqrt((q[...,1]/.290)**2+(q[...,2]/.298)**2)-1)*.28-.020,np.abs(q[...,0])-.030,.008),.03-q@AX,.008))(p-HC),tuple(HC),.34),'head',0)
go.add(tube([(0,1.800,.305),(0,1.710,.330),(0,1.650,.340)],[.032,.032,.020],6,((0,0,1),.6)),'head',.006)
for i in range(10): a=i*.628+.31; go.add(ell((np.sin(a)*.312,1.778-.028*np.cos(a),np.cos(a)*.308-.01),(.019,.019,.019)),'head',0)
hr=T('horn','#e6d4ae',.0080,2000,False,.45,src='#d8ccb0'); hr.add(tube([(.270,1.820,-.01),(.430,1.850,0),(.545,1.960,.030),(.560,2.110,.070)],[.082,.072,.050,.005],14,None,.06,6),'head',0).add(tube([(-.270,1.820,-.01),(-.400,1.845,0),(-.455,1.880,.010)],[.082,.074,.066],8,None,.06,6),'head',0).cut(ell((-.515,1.935,.03),(.062,.085,.09),rot(.4,0,.6)),.006)
for sd in (-1,1): go.add(reif((sd*.300,1.824,-.008),nz((1,.12*sd,0)),.082,.017),'head',0)
ei.add(ell((-.420,1.905,.015),(.060,.050,.062)),'head',0); [zapfen((-.400-.045*i,1.840,.02*i),(0,-1,.05),.130-.03*i,.024,'head') for i in range(2)]
# ---------- Rüstung ----------
le=T('leder','#6b4630',.0090,2600,True,.62,src='#4a2c1a'); le.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.345,(p[...,2]-.030)/.275)-1)*.29-.020,np.abs(p[...,1]-.735)-.048,.014),(0,.735,.03),.40),'body',0)
for a0 in (0,.85,1.65): le.add(bahn(a0,.130,.720,.440,.060,.0,.315,.235,.015,.018),'hip',0)
go.add(custom(lambda p:smax(np.abs(ln((p-V(0,.735,.318))*V(1,1,0))-.075)-.018,np.abs(p[...,2]-.318)-.020,.010),(0,.735,.318),.11),'body',0); ei.add(ell((0,.735,.318),(.056,.056,.030)),'body',0)
for sd in (-1,1): le.add(tube([(.330,1.390,.160),(.120,1.180,.300),(.0,1.030,.330)],[.034]*3,12,((.2,.1,1),.5)),'body',0)
st.add(mansch(tuple(V(*EB)+(V(*H)-V(*EB))*.38),U,N,.142,.160,.105,.019,9),'fore*',0).groove(reif(tuple(V(*EB)+(V(*H)-V(*EB))*.38),U,.17,.001),.008,.012)
for k_ in (.05,.70): go.add(reif(tuple(V(*EB)+(V(*H)-V(*EB))*k_),U,.145+.022*k_,.0165),'foreL',0); q=V(*EB)+(V(*H)-V(*EB))*k_; go.add(reif((-float(q[0]),float(q[1]),0),V(-U[0],U[1],0),.145+.022*k_,.0165),'foreR',0)
sc=T('stiefel','#5c4230',.0092,2000,True,.66,src='#5a4a3a'); sc.add(cap((.262,.300,.02),(.280,.120,.01),.118,.112),'shin*',0).add(ell((.290,.070,.100),(.125,.080,.215)),'shin*',.05)
st.add(ell((.292,.075,.255),(.115,.070,.080)),'shin*',0)
# ---------- Eisblock auf der Schulter ----------
for q,o,L,r in (((-.430,1.440,-.050),(-.45,1,-.15),.40,.105),((-.560,1.400,.040),(-1,.75,.2),.33,.085),((-.300,1.480,-.130),(-.05,1,-.5),.34,.085),((-.520,1.390,-.160),(-.8,.5,-.8),.25,.070)):
    q=V(*q); o=nz(o); ei.add(custom(lambda p,q=q,o=o,L=L,r=r:(lambda w,a,b:smax(np.maximum(np.maximum(np.abs(a),np.abs(a*.5+b*.866)),np.abs(a*.5-b*.866))-r*(1-.25*np.clip(w/L,0,1)),np.maximum(w*.62+np.maximum(np.maximum(np.abs(a),np.abs(a*.5+b*.866)),np.abs(a*.5-b*.866))*.78-L*.62,-w-.10),.006))((p-q)@o,(p-q)@nz(np.cross(o,V(.1,0,1))),(p-q)@np.cross(o,nz(np.cross(o,V(.1,0,1))))),tuple(q+o*L*.4),L*.75),'body',0)
for i in range(5): zapfen((.25+.10*i,1.285-.030*i,.14-.03*i),(0,-1,0),.130+.03*(i%2),.030,'armL' if i>1 else 'body')
for i in range(3): q=V(*EB)+(V(*H)-V(*EB))*(.1+.3*i); zapfen(tuple(V(-q[0],q[1]-.130,0)),(0,-1,0),.120+.03*(i%2),.028,'foreR')
# ---------- Axt im Eis ----------
w,u_,n_=waffe(H,U,N); hz=T('stiel','#6a4428',.0085,1500,False,.62,src='#4d3826'); hz.add(tube([w(0,0,-.42),w(.012,.010,0),w(-.008,-.008,.45),w(0,0,.96)],[.040,.036,.036,.040],16),'wep',0)
go.add(ell(w(0,0,-.44),(.058,.058,.055)),'wep',0).add(reif(w(0,0,.50),V(0,0,1),.040,.018),'wep',0)
st2=T('klinge','#7d8fb4',.0080,2800,False,.32,1,src='#5d6470')
P=[(-.050,.68),(-.160,.640),(-.300,.560),(-.370,.60),(-.400,.80),(-.370,1.00),(-.300,1.050),(-.160,.960),(-.050,.92),(.060,.92),(.180,.93),(.235,.97),(.215,.80),(.235,.63),(.180,.67),(.060,.68)]; st2.add(klinge(w,P,.030,u_,n_,.7),'wep',0).add(cap(w(0,0,.66),w(0,0,.94),.062),'wep',.02)
for zz in (.68,.92): go.add(reif(w(0,0,zz),V(0,0,1),.058,.018),'wep',0)
for a,b,c,g in ((-.02,.14,.80,1.),(.03,.24,.86,.72),(-.03,.06,.94,.8),(.04,.20,.72,.62)): q=V(*w(a,b,c)); ei.add(custom(lambda p,q=q,g=g:(lambda v:np.maximum(np.maximum(np.abs(v@V(.8,.5,.33)),np.abs(v@V(-.4,.85,.33))),np.abs(v@V(.45,-.15,.88)))-.105*g)(p-q),tuple(q),.19*g),'wep',.006)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='haut': c=lay(c,(1-q)*.45,(.55,.58,.78)); c=lay(c,q*.25,(1.2,1.2,1.15)); c=lay(c,blob(p,tuple(E),(.10,.09,.09))*.6,(.40,.42,.62)); c=lay(c,blob(p,(0,1.630,.33),(.06,.05,.05))*.5,(1.25,.75,.95)); m=np.abs(x-.16-.05*np.sin(y*14))<.018; c=np.where(m&(z_>.15)&(y>.75)&(y<1.22),np.array([.16,.34,.62]),c)
    elif n=='eis': c=lay(c,(1-q)*.45,(.48,.74,1.02)); c=lay(c,q*.35,(1.35,1.08,1.02))
    elif n=='fell': c=lay(c,(1-q)*.5,(.52,.45,.50)); c=lay(c,q*.25,(1.2,1.2,1.25))
    elif n in('stahl','klinge'): c=lay(c,q*.25,(1.3,1.35,1.5)); c=lay(c,(1-q)*.2,(.7,.7,.85))
    elif n=='hose': c=lay(c,(1-q)*.35,(.6,.6,.75))
    elif n=='horn': c=lay(c,np.clip((.42-x)/.12,0,1)*.4,(.62,.52,.45))
    return c
auge=lambda p:augen(p,E,ER,'#2fd8ff',(-.06,-.08,1),.18,'#d8fbff')
OFFEN={'hose'}
STOFF=dict(haut='haut',hose='stoff',fell='haar',knochen='horn',zahn='horn',mund='glatt',eis='glatt',braue='haar',stahl='eisen',gold='gold',horn='horn',leder='leder',stiefel='leder',stiel='holz',klinge='eisen')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,1]>1.48)&(p[:,1]<1.84)&(np.abs(p[:,0])<.26)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.12,.15,.28)
