# Plush (Gegner): verbissener Plüschhase. Ein Knopfauge, ein echtes, geplatzte Bauchnaht mit Watte, geknicktes Ohr mit Flicken, Karotten-Morgenstern
from mob import *
S,T=neu(); EB=(.558,.637,0); H=(.738,.508,0); U,N=arm(EB,H); SH=(.315,.800,0); E=V(.118,1.200,.235); ER=.062
s=T('fell','#ff8fb8',.0084,10500,True,.85,src='#f0a8c0',tau=.045)
s.add(ell((0,1.140,-.005),(.300,.255,.255)),'head').add(ell((.160,1.050,.110),(.135,.105,.125)),'head',.05).add(ell((0,.650,0),(.290,.260,.240)),'body').add(ell((0,.500,.010),(.300,.190,.235)),'body',.08)
s.add(ell(SH,(.135,.130,.130)),'arm*',.05).add(cap(SH,EB,.118,.118),'arm*',.05).add(cap(EB,tuple(V(*H)-U*.05),.122,.122),'fore*',.04); faust(s,None,H,U,N,.74)
s.add(ell((.140,.330,.010),(.150,.140,.165)),'leg*',.05).add(cap((.164,.24,0),(.168,.10,.0),.130,.120),'shin*',.03).add(tube([(.168,.085,-.080),(.175,.080,.110),(.185,.080,.270)],[.100,.112,.118],8,((0,1,0),.70)),'shin*',.03)
s.add(tube([(.020,1.290,.245),(.120,1.315,.240),(.225,1.275,.165)],[.030,.048,.018],8),'head',.02); auge(s,T,E,ER,.006,(-.60,1,0),.040,'#fff2f6',.018)
ot=Ton('fell2','#ff8fb8',.0084,3200,False,.85); S['fell2']=ot; ot.src='#f0a8c0'
ot.add(tube([(.120,1.330,-.030),(.170,1.520,-.050),(.190,1.720,-.040),(.185,1.960,-.010)],[.075,.105,.105,.020],10,((.15,0,1),.40)),'head',0).add(tube([(-.120,1.330,-.030),(-.175,1.520,-.050),(-.200,1.700,-.030)],[.075,.100,.085],8,((-.15,0,1),.42)),'head',0).add(tube([(-.200,1.690,-.030),(-.270,1.720,.040),(-.330,1.600,.110),(-.350,1.440,.130)],[.082,.090,.098,.022],9,((-.55,.1,1),.40)),'head',.02)
i_=T('innen','#ffd9e6',.0074,1500,False,.85,src='#ffd8e4',tau=.02); i_.add(tube([(.135,1.420,-.000),(.178,1.580,.000),(.192,1.740,.008),(.187,1.890,.020)],[.036,.062,.062,.010],9,((.15,0,1),.30)),'head',0).add(tube([(-.135,1.420,.000),(-.182,1.560,.002),(-.200,1.660,.010)],[.036,.058,.048],7,((-.15,0,1),.30)),'head',0)
w=T('weiss','#fff6ec',.0078,3600,True,.85,src='#fff0e4',tau=.045); w.add(ell((.062,1.060,.245),(.092,.072,.080)),'head',.02).add(ell((0,1.000,.225),(.075,.055,.065)),'head',.03).add(ell((0,.640,.080),(.215,.235,.190)),'body')
w.cut(tube([(.035,.800,.30),(.020,.690,.30),(.045,.580,.30),(.030,.490,.30)],[.010,.030,.034,.008],9,((0,0,1),2.)),.010)
wa=T('watte','#ffffff',.0074,2200,False,.9,src='#fff0e4',tau=.02)
for x,y_,z_,r in ((.030,.690,.262,.046),(.045,.610,.278,.056),(.020,.560,.276,.046),(.060,.650,.290,.040),(.065,.570,.300,.042),(.085,.520,.300,.030)): wa.add(ell((x,y_,z_),(r,r,r)),'body',.012)
for i in range(7): a=i*.9; wa.add(ell((np.sin(a)*.060,.420+np.cos(a)*.060,-.275-.02*(i%2)),(.060,.060,.055)),'hip',.014)
wa.add(ell((0,.420,-.300),(.070,.070,.060)),'hip',.01)
n_=T('nase','#ff3a6e',.0058,500,True,.4,src='#e8476a'); n_.add(ell((.014,1.118,.318),(.036,.026,.026)),'head',.01)
z=T('zahn','#fffbe6',.0056,500,True,.25,src='#ffffff'); z.add(box((.021,.985,.298),(.020,.044,.011),.008,rot(.1,0,0)),'head',0); T('mund','#5a1030',.0066,300,True,.6,src='#2a1016').add(tube([(0,1.014,.270),(.06,1.016,.255),(.115,1.040,.215)],[.022,.018,.008],7),'head')
# Knopfauge links, Nähte
k=T('knopf','#ffc62e',.0058,1100,False,.25,src='#2a2438'); fa=T('faden','#3a1c58',.0054,2600,False,.7,src='#5a3a4a')
EK=V(.122,1.205,.248); nn=nz((.35,.08,1)); k.add(zyl(tuple(EK+nn*.040),tuple(nn),.088,.088,.016,.010),'head',0).add(reif(tuple(EK+nn*.055),tuple(nn),.070,.012),'head',.004); u=nz(np.cross(nn,V(0,1,0))); v=np.cross(u,nn)
for a in (.785,2.356): d=u*np.cos(a)+v*np.sin(a); fa.add(cap(tuple(EK-d*.030+nn*.066),tuple(EK+d*.030+nn*.066),.011),'head',0)
def naht(P,bo,n,L=.030,nrm=(0,0,1)):
    Cc=curve(P,40); nr=nz(V(*nrm))
    for i in range(n): j=int((i+.5)/n*39); q=V(*Cc[j]); t=nz(V(*Cc[min(40-1,j+1)])-V(*Cc[max(0,j-1)])); d=nz(np.cross(t,nr)); fa.add(cap(tuple(q-d*L),tuple(q+d*L),.0075),bo,0)
naht([(.030,.865,.235),(.032,.820,.262),(.030,.775,.278)],'body',3); naht([(.030,.500,.266),(.020,.440,.262),(.020,.390,.245)],'body',3)
naht([(-.040,1.385,.085),(-.115,1.345,.145),(-.185,1.285,.165)],'head',5,.028,(-.3,.7,.6)); fa.add(tube([(-.03,1.392,.07),(-.115,1.350,.145),(-.195,1.278,.165)],[.006]*3,9),'head',0)
# Flicken am Ohr, Halsschleife
fl=T('flicken','#39c6ff',.0066,1100,False,.8,src='#c87a94'); fl.add(box((.185,1.640,.030),(.062,.066,.016),.012,rot(0,.15,.12)),'head',0)
for sd in (-1,1):
    for i in range(3): fa.add(cap((.185+sd*.050,1.640+(i-1)*.042+sd*.005,.046),(.185+sd*.082,1.640+(i-1)*.042+sd*.009,.036),.007),'head',0)
b=T('schleife','#4a5af0',.0074,2400,False,.5,src='#4a2c1a',tau=.02); b.add(tube([(np.sin(a)*.200,.905-.02*np.cos(a),np.cos(a)*.185+.010) for a in np.linspace(0,2*pi,21)],[.034]*21,26),'body',0)
for sd in (-1,1): b.add(tube([(sd*.02,.875,.225),(sd*.10,.915,.255),(sd*.175,.885,.245)],[.026,.066,.060],8,((sd*.3,0,1),.48)),'body',.008).add(tube([(sd*.015,.870,.235),(sd*.055,.800,.265),(sd*.085,.740,.275)],[.024,.036,.030],8,((0,0,1),.35)),'body',.005)
b.add(ell((0,.880,.245),(.036,.036,.030)),'body',.006)
# Karotten-Morgenstern
W,u_,nq=waffe(H,U,N); ka=T('karotte','#ff8a1e',.0072,2400,False,.5,src='#ffa03a'); ka.add(tube([W(0,0,.00),W(.004,0,.18),W(-.004,0,.36),W(0,0,.56)],[.034,.086,.112,.085],12,None,.06,0,(0,1,0),9),'wep',0).add(ell(W(0,0,.56),(.085,.085,.040)),'wep',.02).add(tube([W(0,0,.02),W(0,0,-.12)],[.034,.006],5),'wep',.01)
gr=T('laub','#3fc24a',.0068,1700,False,.6,src='#5fae3a',tau=.03)
for i in range(7): a=i*.9; gr.add(feder(W(0,0,.580),tuple(nq*np.cos(a)*.6+u_*np.sin(a)*.6+V(0,0,1)),tuple(nq*-np.sin(a)+u_*np.cos(a)),.20+.03*(i%3),.032,.35,.12),'wep',0)
st=T('stahl','#c4d2ee',.0062,1100,False,.25,1,src='#9aa4b4')
for i in range(9): a=i*2.1; zz=.24+.035*i; d=nq*np.cos(a)+u_*np.sin(a); r=.085+.06*(zz-.18); st.add(cap(W(float(nq@d)*r,float(u_@d)*r,zz),tuple(V(*W(float(nq@d)*r,float(u_@d)*r,zz))+d*.075),.019,.002),'wep',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('fell','fell2'): c=lay(c,(1-q)*.4,(.78,.55,.78)); c=lay(c,q*.15,(1.05,1.15,1.12)); c=lay(c,blob(p,tuple(E),(.10,.09,.10))*.45,(.72,.45,.62)); c=np.where((np.abs(p[:,:1])<.004)&(z_<-.05)&(y<1.38),c*.55,c); k=np.clip(np.sin(p[:,:1]*17+2)*np.sin(y*15)*np.sin(z_*19)*3-1.3,0,1); c=lay(c,k*.4,(.72,.60,.62))
    elif n in('weiss','watte'): c=lay(c,(1-q)*.35,(.86,.74,.84))
    elif n=='flicken': k=(np.abs(((y*26)%1)-.5)<.15); c=np.where(k,np.array([1.,1.,1.]),c)
    elif n=='schleife': k=(np.hypot(((p[:,:1]*18)%1)-.5,((y*18)%1)-.5)<.22); c=np.where(k,np.array([1.,.95,.8]),c)
    elif n=='karotte': c=lay(c,(1-q)*.3,(.85,.55,.5))
    return c
auge=lambda p:augen(p,E,ER,'#ff3a5e',(-.08,-.06,1),.24,'#fff2f6')
OFFEN=set()
STOFF=dict(fell='stoff',fell2='stoff',innen='stoff',weiss='stoff',watte='stoff',nase='glatt',zahn='horn',mund='haut',knopf='glatt',faden='stoff',flicken='stoff',schleife='stoff',karotte='glatt',laub='stoff',stahl='eisen')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,1]>.95)&(p[:,1]<1.34)&(np.abs(p[:,0])<.25)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.28,.12,.26)
