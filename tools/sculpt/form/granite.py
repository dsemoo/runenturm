# Granite (Zwischenboss Gable Town): Wasserspeier vom Dach der Kathedrale. Verwitterter Stein mit Moos und Glutrissen, Fensterrose in der Brust, steinerne Fledermausflügel, Regenrinnenmaul, ein Taubennest zwischen den Hörnern
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=V(.813,-.583,0); N=V(.583,.813,0); H=V(1.253,1.061,0); SH=V(.570,1.550,0); EB=V(.928,1.294,0); E=V(.140,2.055,.335); ER=.070
# ---------- Steinleib ----------
s=T('stein','#8f97a8',.0120,16000,True,.72,src='#7a8290',tau=.03)
s.add(ell((0,1.420,.000),(.560,.380,.390)),'body').add(ell((0,1.080,.020),(.400,.330,.330)),'body',.12)
s.add(ell((0,2.020,.060),(.285,.270,.275)),'head').add(tube([(0,1.960,.260),(0,1.930,.430),(0,1.910,.540)],[.195,.160,.125],8,((0,1,0),.85)),'head',.05).add(ell((.060,1.950,.560),(.070,.060,.055)),'head',.03).cut(ell((.062,1.955,.612),(.024,.026,.03)),.01)
s.add(tube([(0,2.100,.370),(.110,2.155,.390),(.240,2.220,.290),(.300,2.260,.180)],[.060,.078,.056,.010],12),'head',.025).cut(ell(tuple(E+V(.006,-.005,.034)),(.092,.066,.080)),.014)
s.add(tube([(.265,2.050,.040),(.400,2.140,-.030),(.520,2.160,-.120)],[.090,.070,.008],9,((.1,.3,1),.42)),'head',.03).cut(tube([(.300,2.060,.085),(.400,2.130,.030),(.470,2.150,-.040)],[.035,.040,.006],7,((.1,.3,1),.6)),.014) # Fledermausohr
s.add(ell((.185,1.930,.290),(.095,.080,.100)),'head',.04).add(cap((0,1.700,-.02),(0,1.900,.02),.190,.190),'head',.06)
# Muskeln, Arme, Beine
s.add(ell((.230,1.525,.255),(.225,.150,.120),rot(.1,.2,-.15)),'body',.04).add(ell((SH[0]+.02,1.575,0),(.235,.225,.230)),'arm*',.07).add(cap(tuple(SH),tuple(EB),.175,.140),'arm*',.05).add(cap(tuple(EB),tuple(H-U*.09),.150,.175),'fore*',.05)
faust(s,None,tuple(H),U,N,1.30)
s.add(ell((0,.800,.01),(.330,.190,.270)),'hip',.07).add(cap((.265,.740,.04),(.345,.450,.140),.220,.150),'leg*',.06).add(cap((.345,.440,.130),(.330,.190,-.040),.130,.105),'shin*',.04).add(ell((.335,.110,.060),(.140,.105,.190)),'shin*',.04)
for i,x in enumerate((-.105,0,.105)): s.add(tube([(.335+x*.7,.110,.170),(.335+x*1.2,.130,.280),(.335+x*1.4,.070,.370)],[.060,.060,.044],7),'shin*',.016)
s.add(tube([(0,.780,-.210),(0,.620,-.480),(0,.360,-.760),(0,.310,-1.020),(0,.480,-1.220)],[.140,.110,.080,.058,.045],15),'hip',.06).add(tube([(0,.440,-1.180),(.150,.520,-1.240),(.060,.640,-1.330),(0,.740,-1.420)],[.040,.045,.040,.008],11),'hip',.02)
# Meißelspuren und abgeplatzte Ecken
for P in ([(.480,1.720,.150),(.560,1.610,.190),(.540,1.500,.200)],[(.300,1.120,.300),(.345,1.000,.240),(.300,.900,.250)],[(.190,2.230,.170),(.230,2.170,.230)],[(.780,1.470,.130),(.830,1.390,.150)]): s.groove(tube([tuple(s.auf(q)[0]) for q in P],[.001]*len(P),8),.018,.014)
for c,r in (((.700,1.800,.10),.075),((1.420,1.120,.16),.05),((.43,.62,.24),.055)): s.cut(box(c,(r,r*.7,r),.012,rot(.5,.6,.4)),.006)
# Steinbart und Kamm
for i in range(4): a=i*.42; s.add(tube([(.175*np.sin(a)+.01,1.830,.420-.060*i),(.190*np.sin(a)+.01,1.740,.440-.070*i),(.170*np.sin(a)+.01,1.640-.02*(i%2)+.030*i,.420-.075*i)],[.050,.042,.006],7),'head',.016)
# ---------- Hörner, Krallen, Zähne ----------
d=T('dunkel','#565f73',.0100,5200,True,.55,src='#5a626e',tau=.03)
d.add(tube([(.150,2.220,.080),(.290,2.380,.010),(.440,2.470,.020),(.560,2.620,.080),(.560,2.790,.120)],[.088,.082,.068,.046,.006],18,None,.16,7,(0,1,0)),'head',0)
for i,y in enumerate((1.90,2.06,2.20,2.28)): pass
for i,x in enumerate((-.105,0,.105)): d.add(tube([(.335+x*1.38,.100,.370),(.335+x*1.5,.085,.440),(.335+x*1.55,.018,.500)],[.040,.032,.004],7),'shin*',0)
for i,z_ in enumerate((-.130,0,.130)): d.add(tube([tuple(H+N*.150+U*.080+V(0,0,z_)),tuple(H+N*.090+U*.245+V(0,0,z_)),tuple(H-N*.030+U*.270+V(0,0,z_))],[.050,.040,.005],8),'fore*',0) # Krallen über den Fingern
for i in range(6): y=1.700-.145*i; zz=(-.360,-.395,-.375,-.335,-.320,-.300)[i]; d.add(tube([(0,y-.02,zz+.05),(0,y+.020,zz-.060),(0,y+.010,zz-.170+.012*i)],[.062,.046,.006],7,((1,0,0),.6)),'body',0)
d.add(tube([(.100,.0+.935,.250),(.330,.960,.160),(.400,.960,-.020),(.330,.945,-.210),(.0,.930,-.300)],[.045]*5,18),'body',.0) # Steingürtel
mu=T('mund','#3a1410',.0085,500,True,.5,0,.15,src='#2a1016'); mu.add(ell((0,1.845,.470),(.145,.050,.110)),'head',0); s.add(tube([(0,1.800,.300),(0,1.775,.440),(0,1.785,.530)],[.150,.115,.085],8,((0,1,0),.55)),'head',.02)
z=T('zahn','#f6eed8',.0070,1300,True,.35,src='#fff6e0')
z.add(tube([(.105,1.810,.540),(.120,1.900,.590),(.115,1.975,.590)],[.036,.030,.005],8),'head',0).add(tube([(.050,1.890,.590),(.050,1.830,.605),(.050,1.785,.595)],[.024,.018,.004],6),'head',0).add(tube([(.150,1.890,.470),(.158,1.835,.490),(.155,1.795,.485)],[.022,.018,.004],6),'head',0)
# ---------- Glut: Augen, Fensterrose, Risse ----------
g=T('glut','#ffb02a',.0070,5200,True,.2,0,.95,src='#ffb02e'); g.add(ell(tuple(E),(ER,ER*.95,ER)),'head'); nn=T('pupille','#7a2408',.0055,200,True,.2,src='#3a1008'); nn.add(ell(tuple(E+V(-.012,-.010,.062)),(.014,.032,.014)),'head')
RC=V(0,1.300,.400)
def rose(p): # Maßwerk: acht Blätter um eine Mitte
    q=p-RC; l=np.hypot(q[...,0],q[...,1]); a=np.arctan2(q[...,0],q[...,1]); k_=2*pi/8; b=(a+k_/2)%k_-k_/2; x=l*np.sin(b); y=l*np.cos(b); blatt=np.hypot(x/.046,(y-.140)/.058)-1; return l,smin(blatt*.046,l-.052,.0001)
g.add(custom(lambda p:smax(ln((p-RC)*V(1,1,.0))-.215,np.abs(p[...,2]-RC[2]+.020)-.028,.008),tuple(RC),.24),'body',0)
mw=T('masswerk','#a9b0be',.0068,4200,True,.6,src='#9aa2b0',tau=.02)
mw.add(custom(lambda p:(lambda R:smax(smax(R[0]-.235,np.abs(p[...,2]-RC[2]-.012)-.030,.010),-(R[1]-.006),.010))(rose(p)),tuple(RC),.26),'body',0).add(reif(tuple(RC+V(0,0,.014)),V(0,0,1),.240,.034),'body',.01)
for i in range(8): a=(i+.5)*pi/4; mw.add(ell((np.sin(a)*.240,RC[1]+np.cos(a)*.240,RC[2]+.035),(.026,.026,.020)),'body',.006)
RI=[[(.300,1.620,.40),(.390,1.500,.36),(.360,1.390,.36),(.440,1.300,.30)],[(.560,1.740,.16),(.680,1.680,.20),(.720,1.560,.20)],[(.160,1.010,.35),(.230,.930,.30),(.210,.830,.28)],[(1.020,1.300,.15),(1.090,1.200,.17),(1.170,1.190,.20)],[(.300,.600,.20),(.370,.520,.24),(.350,.420,.24)],[(.120,2.255,.170),(.060,2.200,.260),(.100,2.150,.330)],[(.200,1.500,-.38),(.300,1.380,-.36),(.240,1.240,-.34),(.300,1.120,-.28)]]
RB=('body','arm*','body','fore*','leg*','head','body')
for P,bo in zip(RI,RB): Q=[tuple(s.auf(q,-.004)[0]) for q in P]; g.add(tube(Q,[.018]+[.022]*(len(Q)-2)+[.004],len(Q)*4),bo,0)
# ---------- Flügel ----------
fl=T('fluegel','#6b7488',.0120,11000,False,.66,src='#5a626e',tau=.03); fh=T('flughaut','#8b6f86',.0120,7000,False,.6,src='#7a8290',tau=.03)
for sd,bo in ((1,'wingL'),(-1,'wingR')):
    W=V(sd*.240,1.470,-.280); w=lambda x,y,z_=0:tuple(W+V(sd*x,y,z_)); GE=(.780,1.060,-.060); SP=((1.330,.920,-.05),(1.300,.300,-.07),(1.050,-.200,-.09),(.620,-.480,-.10)); FK=V(.0,-.420,-.06)
    fl.add(tube([w(0,0),w(.30,.420,-.03),w(.580,.820,-.05),w(*GE)],[.100,.085,.075,.085],12),bo,0).add(tube([w(*GE),w(.840,1.220,-.02),w(.820,1.370,.05)],[.060,.046,.005],8),bo,.02)
    for i,(x,y,z_) in enumerate(SP): mx,my=(GE[0]+x)/2+.10-.02*i,(GE[1]+y)/2+.10*(i<2)+.03; fl.add(tube([w(*GE),w(mx,my,-.06),w(x,y,z_)],[.070,.052,.012],13),bo,.02)
    P2=[(0,.10),(.30,.440),(.580,.840),(GE[0],GE[1])]
    K=[(GE[0],GE[1])]; 
    for i,(x,y,_) in enumerate(SP):
        K.append((x,y)); nx,ny=SP[i+1][:2] if i<3 else (0,-.420)
        for t in (.25,.5,.75): cx,cy=x*(1-t)+nx*t,y*(1-t)+ny*t; k_=.17*np.sin(t*pi); K.append((cx-k_*.55*(cx/.9),cy+k_*.9))
    K+=[(0,-.420)]+P2[:-1]; 
    def haut(p,W=W,sd=sd,K=K):
        x=(p[...,0]-W[0])*sd; y=p[...,1]-W[1]; d=poly2(x,y,K); loch=np.minimum(np.hypot(x-.84,(y-.22)*.8)-.055,np.hypot((x-.46)*.8,y+.13)-.045); return smax(smax(d,np.abs(p[...,2]-W[2]+.060+.05*np.sin(x*5+y*2)*np.clip(x,0,1))-.020,.012),-loch,.012)
    fh.add(custom(haut,w(.62,.42,-.06),1.18),bo,0)
    for i in range(3): x=(.26,.44,.62)[i]; y=(.36,.62,.87)[i]; fl.add(tube([w(x,y,-.03),w(x-.07,y+.10,.02),w(x-.10,y+.19,.03)],[.045,.034,.005],7),bo,.015)
# ---------- Moos, Efeu ----------
mo=T('moos','#6fa83e',.0115,4200,False,.9,src='#5f8a4a',tau=.04)
for cx,cz,bo,n,R_ in ((.600,-.02,'armL',18,.17),(-.560,.03,'armR',9,.12),(.0,-.22,'body',8,.14)):
    for i in range(n): a=i*2.39996; r=np.sqrt(i/n)*R_; q,_=s.auf((cx+r*np.cos(a)*(1 if bo!='body' else 1),1.82 if bo!='body' else 1.75,cz+r*np.sin(a)),-.006); mo.add(ell(tuple(q),(.062,.040,.062)),bo,.03)
for i,x in enumerate((.48,.60,.70)): q,_=s.auf((x,1.60,.24),.006); mo.add(tube([tuple(q),tuple(q+V(0,-.11,.0)),tuple(q+V(.01,-.19-.05*(i%2),-.01))],[.034,.024,.005],7),'armL',.012)
ef=T('efeu','#4a9a52',.0085,1900,False,.5,src='#4a8a4a'); EP=[s.auf(q,.012)[0] for q in ((-.300,1.000,.30),(-.420,1.140,.26),(-.460,1.300,.28),(-.420,1.460,.34),(-.300,1.620,.33),(-.140,1.700,.28))]; ef.add(tube([tuple(q) for q in EP],[.014]*6,20),'body',0)
for i in range(11): t=i/10*4.99; k_=int(t); q=EP[k_]*(1-t+k_)+EP[k_+1]*(t-k_); a=i*2.1; o=nz(V(np.cos(a),np.sin(a)*.8,.25)); ef.add(tube([tuple(q),tuple(q+o*.045+V(0,0,.012)),tuple(q+o*.105+V(0,0,.008))],[.012,.046,.005],6,((0,0,1),.30)),'body',.004)
# ---------- Nest mit Taube ----------
ne=T('nest','#a87c46',.0085,2400,False,.85,src='#8a6a3a'); NB=V(-.020,2.300,.020)
for i in range(15): a0=i*1.35; h_=(i%4)*.022; ne.add(tube([tuple(NB+V(np.cos(a0+t)*(.150+.014*np.sin(i*3+t*4)),.010+h_+.022*np.sin(t*3+i),np.sin(a0+t)*(.145+.014*np.cos(i*2+t*3)))) for t in np.linspace(0,1.8,7)],[.006,.016,.018,.017,.018,.015,.005],13),'head',.004)
ne.add(ell(tuple(NB),(.145,.040,.140)),'head',.02)
ta=T('taube','#dfe6f2',.0078,1500,False,.6,src='#c8d0dc'); tf=T('taubengruen','#5aa88c',.0070,500,False,.4,src='#5a9a8a'); sb=T('schnabel','#ff9a3a',.0055,300,False,.35,src='#ff9a2a'); ta_=NB+V(0,.110,-.010)
ta.add(ell(tuple(ta_),(.090,.085,.125),rot(-.2,0,0)),'head').add(tube([tuple(ta_+V(0,.01,-.09)),tuple(ta_+V(0,.03,-.18)),tuple(ta_+V(0,.05,-.25))],[.050,.050,.020],6,((0,1,.2),.35)),'head',.02); tf.add(tube([tuple(ta_+V(0,.03,.065)),tuple(ta_+V(.010,.110,.095))],[.068,.054],5),'head',0); ta.add(ell(tuple(ta_+V(.014,.165,.110)),(.058,.056,.060)),'head',.0)
for sd in (1,-1): ta.add(ell(tuple(ta_+V(sd*.085,.010,-.030)),(.022,.058,.105),rot(-.25,0,0)),'head',.006); nn.add(ell((sd*.050+.014,ta_[1]+.175,ta_[2]+.140),(.012,.015,.010)),'head',0) if sd>0 else None
sb.add(tube([tuple(ta_+V(.014,.158,.155)),tuple(ta_+V(.014,.145,.215))],[.020,.004],4),'head',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); z_=p[:,2:3]; x=np.abs(p[:,:1])
    if n in('stein','masswerk','dunkel','fluegel'):
        c=lay(c,(1-q)*.45,(.56,.54,.72)); c=lay(c,q*.25,(1.22,1.20,1.10)); f=np.clip(np.sin(p[:,0:1]*17+y*9)*np.sin(z_*15-y*13+2)*2.4-.9,0,1)*.35; c=lay(c,f,(.70,.72,.80))
        gr=np.clip(np.sin(p[:,0:1]*7+z_*5+1)*np.sin(y*6+z_*8)*2-.5,0,1)*q*.55; c=c*(1-gr)+np.array([.42,.56,.34])*gr
        l=np.clip(np.sin(p[:,0:1]*31)*3-1.9,0,1)*np.clip(1-q*1.3,0,1)*.35; c=lay(c,l,(.5,.5,.62)) # Regenstreifen
        if n=='stein':
            d_=np.hypot(p[:,0],p[:,1]-1.30)[:,None]; gl=np.exp(-((d_-.26)/.07)**2)*(z_>.15)*.45; c=c*(1-gl)+np.array([1.,.58,.20])*gl
            for P,bo in zip(RI,RB):
                C=curve(P,14); dd=np.min([ln(np.c_[x,y,z_]-a) for a in C],0)[:,None]; gl=np.exp(-(dd/.06)**2)*.45; c=c*(1-gl)+np.array([.98,.50,.15])*gl
            c=lay(c,blob(p,tuple(E),(.12,.10,.10))*.6,(.45,.40,.50))
    elif n=='flughaut': c=lay(c,np.clip((1.5-y)/.8,0,1)*.45,(.66,.58,.78)); c=lay(c,np.clip(np.sin(x*16+y*9)*2-1,0,1)*.25,(1.25,1.15,1.2))
    elif n=='glut': c=lay(c,blob(p,(0,1.30,.40),(.10,.10,.1))*.5,(1.1,1.25,1.5))
    elif n=='moos': c=lay(c,(1-q)*.4,(.6,.72,.6))
    return c
OFFEN={'stein','masswerk'}
STOFF=dict(stein='stein',dunkel='stein',masswerk='stein',fluegel='stein',flughaut='stein',mund='glut',zahn='horn',glut='glut',pupille='glatt',moos='stoff',efeu='glatt',nest='holz',taube='haar',taubengruen='haar',schnabel='horn')
DICHTE=dict(mund=.5)
wichtig=lambda p:(p[:,1]>1.72)&(p[:,1]<2.24)&(np.abs(p[:,0])<.34)&(p[:,2]>.15)
SCHATTEN=(.14,.14,.24)
