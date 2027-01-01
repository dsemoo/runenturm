# Dawnfire (Zwischenboss Sky Temple): Sonnenvogel. Gefieder von Glutrot nach Gold, gesprungener Goldpanzer über einem Sonnenherz, Flammenkrone, Schweifaugen in Türkis
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.255,3.215,1.235); ER=.092
def feder(q,o,b,L,w,d=.20,bog=.06): # Feder: Ansatz q, Richtung o, Flächennormale b, Kiel leicht gebogen
    q=V(*q); o=nz(V(*o)); b=V(*b); b=nz(b-o*(b@o)); return tube([tuple(q-o*L*.06),tuple(q+o*L*.30+b*L*bog),tuple(q+o*L*.68+b*L*bog*.8),tuple(q+o*L*.90),tuple(q+o*L-b*L*bog*.6)],[w*.55,w*.95,w,w*.62,.008],10,(tuple(b),d),.16,2,tuple(b))
# ---------- Körper ----------
s=T('leib','#d8361c',.0160,6500,False,.62,src='#ff6a1c',tau=.05)
s.add(ell((0,1.930,.130),(.560,.600,.680),rot(.35,0,0)),'body').add(ell((0,1.800,-.520),(.420,.400,.520)),'body',.14)
s.add(cap((0,2.250,.500),(0,2.620,.760),.400,.290),'n1',.12).add(cap((0,2.620,.760),(0,2.980,.930),.285,.265),'n1',.08)
s.add(ell((0,3.200,1.010),(.350,.340,.380)),'head',.07).add(ell((.160,3.120,1.230),(.170,.160,.170)),'head',.06)
for sd in (1,-1): s.add(tube([(sd*.020,3.300,1.390),(sd*.170,3.370,1.360),(sd*.340,3.410,1.200),(sd*.420,3.400,1.020)],[.050,.070,.058,.016],11),'head',.03)
s.cut(ell((E[0],E[1],E[2]+.05),(.100,.088,.095)),.018).cut(ell((-E[0],E[1],E[2]+.05),(.100,.088,.095)),.018)
for sd in (1,-1): e_=(sd*E[0],E[1],E[2]); s.add(lid(e_,ER,1,.022,(-.52*sd,1,-.02),.024),'head',.008).add(lid(e_,ER,0,.050,(.1*sd,-1,.1),.022),'head',.010)
for sd in (1,-1): s.add(tube([(sd*.300,1.640,-.060),(sd*.345,1.400,-.080),(sd*.350,1.180,-.070)],[.240,.190,.095],9),'b'+'LR'[sd<0],.08)
# Federkleid: überlappende Reihen auf Brust, Rücken, Hals
g1=T('gefieder','#f0561c',.0125,9500,False,.58,src='#ff6a1c',tau=.05); g2=T('gefieder2','#ffa428',.0125,7500,False,.55,src='#ffa83a',tau=.05)
def reihe(c0,c1,r0,r1,n_,m_,bo,L,w,ax): # Ringe entlang einer Achse
    c0,c1=V(*c0),V(*c1); ax=nz(c1-c0)*ax; u1=V(1,0,0); u2=nz(np.cross(ax,u1))
    for j in range(n_):
        f_=j/max(1,n_-1); c_=c0*(1-f_)+c1*f_; R_=(np.array(r0)*(1-f_)+np.array(r1)*f_)
        for i in range(m_):
            a=(i+.5*(j%2))*2*pi/m_; o=u1*np.cos(a)+u2*np.sin(a); q=c_+u1*np.cos(a)*R_[0]+u2*np.sin(a)*R_[1]; (g2 if (i+j)%3==0 else g1).add(feder(tuple(q),tuple(-ax*1.0+o*.30),tuple(o),L*(1+.12*np.sin(i*5.)),w),bo,.006)
reihe((0,2.950,.920),(0,2.560,.720),(.255,.255),(.340,.340),3,10,'n1',.32,.100,-1)
for i in range(44): # Rumpf
    v=.80-i/43*1.45; a=i*2.39996; h_=np.sqrt(max(0,1-v*v)); d_=V(h_*np.sin(a),v,h_*np.cos(a))
    if d_[2]>.42 and v<.75: continue # Brust trägt den Panzer
    q=V(0,1.900,-.100)+d_*V(.545,.540,.720); (g2 if i%4==0 else g1).add(feder(tuple(q),tuple(V(0,-.35,-1)+d_*.25),tuple(d_),.36,.110),'body',.006)
for i in range(5):
    for sd in (1,-1): a=.35+i*.28; (g2 if i%2 else g1).add(feder((sd*.30*np.cos(a),1.460+.02*i,-.10-.12*i),(sd*.35,-1,-.35),(sd*1,0,.3),.34,.095),'body',.01) # Hosenfedern
# ---------- Brustpanzer mit Sonnenherz ----------
go=T('gold','#f0a428',.0110,5200,False,.20,1,src='#ffd86a'); gl=T('glut','#ffdf6a',.0110,3000,False,.2,0,1.0,src='#fff0a0'); SC=V(0,1.900,.890)
def panz(p): q=(p-V(0,1.930,.130))@rot(.35,0,0); d=ln(q/V(.600,.640,.725))-1; return smax(np.abs(d*.60-.0)-.034,.20-q[...,2]/.725+.28*np.abs(q[...,0])/.6-.10*(q[...,1]/.64),.02)
gp=T('goldfedern','#f0a428',.0110,7000,False,.24,1,src='#ffd86a')
for j in range(7): # Brustpanzer aus goldenen Federn, die sich um das Sonnenherz legen
    y=2.330-j*.135; f_=(y-1.930)/.640; r_=np.sqrt(max(.05,1-f_*f_)); m_=(7,8,9,9,8,7,5)[j]
    for i in range(m_):
        a=(i-(m_-1)/2)*.265*(1+.10*(j>4)); o=nz(V(np.sin(a)*.95,f_*.55+.10,np.cos(a))); q=V(np.sin(a)*.610*r_,y-.02,.130+np.cos(a)*.735*r_-.12*f_)
        if ln((q-SC)[:2])<.22: continue
        gp.add(feder(tuple(q),tuple(V(np.sin(a)*.25,-1,-f_*.9+.05)),tuple(o),.30,.105,.34,.07),'body',.004)
gl.add(ell(tuple(SC),(.150,.150,.090),rot(.1,0,0)),'body',0); go.add(reif(tuple(SC+V(0,0,.030)),nz(V(0,.15,1)),.185,.030),'body',.01)
for i in range(8): a=i*pi/4+pi/8; d_=V(np.sin(a),np.cos(a),-.12); go.add(tube([tuple(SC+V(0,0,.02)+d_*.20),tuple(SC+V(0,0,.01)+d_*.28),tuple(SC+V(0,0,-.03)+d_*(.38 if i%2 else .46))],[.044,.032,.004],7,((0,0,1),.5)),'body',.01)
for P_ in () and ([(.17,2.06,.80),(.26,2.18,.73),(.24,2.30,.68),(.34,2.40,.56)],[(.26,2.18,.73),(.38,2.18,.62)],[(-.14,1.84,.84),(-.25,1.73,.76),(-.22,1.60,.72),(-.32,1.50,.58)],[(-.25,1.73,.76),(-.38,1.76,.64)]): go.groove(tube(P_,[.001]*len(P_),9),.050,.020); gl.add(tube([tuple(V(*q)-V(0,0,.030)) for q in P_],[.026]*len(P_),9),'body',0)
go.add(reif((0,2.390,.600),nz(V(0,1,.62)),.400,.046),'n1',0)
for i in (0,1,2,6,7,8): a=-1.5+i*3/8; u_=V(np.sin(a),0,0)+nz(V(0,-.62,1))*np.cos(a); q=V(0,2.390,.600)+u_*.420; go.add(tube([tuple(q),tuple(q+u_*.03-V(0,.07,0)),tuple(q+u_*.01-V(0,.17,0))],[.030,.040,.006],6,(tuple(u_),.5)),'n1',.008)
# ---------- Schnabel, Augen ----------
bk=T('schnabel','#ffc23a',.0095,2200,False,.26,src='#ffd86a')
bk.add(tube([(0,3.120,1.300),(0,3.130,1.500),(0,3.060,1.680),(0,2.900,1.770),(0,2.800,1.740)],[.150,.140,.105,.056,.010],13,((1,0,0),.86)),'head').cut(ell((.060,3.140,1.560),(.030,.020,.032)),.008).cut(ell((-.060,3.140,1.560),(.030,.020,.032)),.008)
bk.add(tube([(0,2.960,1.270),(0,2.930,1.450),(0,2.920,1.590)],[.110,.085,.014],9,((0,1,0),.60)),'jaw',0); mu=T('mund','#6a1014',.0110,250,False,.5,src='#a01a10'); mu.add(ell((0,3.000,1.420),(.090,.036,.170)),'head',0)
T('auge','#fff4d0',.0062,800,True,.05,0,.45,src='#2ad0ff').add(ell(tuple(E),ER),'head')
# ---------- Flammenkrone ----------
fl=T('flamme','#ff7a1c',.0115,3600,False,.35,0,.55,src='#ff5a1c')
for i,(x,y,zz,ox,L,w) in enumerate(((0,3.480,1.180,0,.62,.115),(.13,3.460,1.100,.30,.54,.100),(-.13,3.460,1.100,-.30,.54,.100),(.24,3.400,.980,.62,.48,.095),(-.24,3.400,.980,-.62,.48,.095),(.10,3.500,.960,.16,.60,.105),(-.10,3.500,.960,-.16,.60,.105),(.31,3.280,.860,.95,.40,.085),(-.31,3.280,.860,-.95,.40,.085))):
    o=nz(V(ox,1,-.42)); q=V(x,y,zz); t_=V(.10*(-1)**i,0,0); fl.add(tube([tuple(q-o*.06),tuple(q+o*L*.34+t_),tuple(q+o*L*.66-t_*.8+V(0,0,-.05)),tuple(q+o*L+t_*.9+V(0,.02,-.02))],[w*.8,w,w*.55,.006],11,((0,.3,1),.45)),'head',.02)
go.add(tube([(-.30,3.420,1.180),(-.16,3.500,1.300),(0,3.545,1.340),(.16,3.500,1.300),(.30,3.420,1.180)],[.020,.030,.036,.030,.020],15),'head',0); tk=T('tuerkis','#1fc8d8',.0085,1700,False,.10,0,.55,src='#4af0ff'); tk.add(ell((0,3.545,1.368),(.048,.060,.032)),'head',0)
# ---------- Greife ----------
fu=T('fuss','#e8a030',.0105,2600,True,.40,src='#ffd86a'); kl=T('krallen','#33202a',.0090,1300,True,.22,src='#120c14')
fu.add(cap((.336,1.420,-.100),(.360,1.000,-.060),.125,.078),'b*',.05).add(cap((.360,1.000,-.060),(.360,.760,.000),.072,.070),'b*',.03)
for dx,dz,L in ((-.13,.26,.26),(.02,.32,.30),(.17,.24,.26),(.02,-.24,.20)):
    q=V(.360,.740,.000); m_=q+V(dx*.62,-.040,dz*.62); e_=q+V(dx,-.130,dz); fu.add(tube([tuple(q),tuple(m_),tuple(e_)],[.066,.058,.050],8),'b*',.02); kl.add(tube([tuple(e_+V(0,.01,0)),tuple(e_+V(dx*.25,-.040,dz*.25)),tuple(e_+V(dx*.28,-.150,dz*.20))],[.046,.036,.004],8),'b*',0)
for y in (1.10,.98,.87): go.add(reif((.358,y,-.050),nz(V(0,1,.25)),.088,.018),'b*'.replace('*','L'),0).add(reif((-.358,y,-.050),nz(V(0,1,.25)),.088,.018),'bR',0)
# ---------- Schwingen ----------
f1=T('schwinge','#b81f1c',.0150,9000,False,.55,src='#b32114',tau=.05); f2=T('schwinge2','#f0601c',.0140,7500,False,.52,src='#e02a1a',tau=.05); f3=T('schwinge3','#ffb52e',.0130,5200,False,.48,src='#ffc83a',tau=.05)
ARM=[(.420,2.180,.240),(1.000,2.440,.300),(1.600,2.620,.260),(2.142,2.580,.200),(2.800,2.620,.260),(3.500,2.640,.120)]; AC=curve(ARM,60)
for sd in (1,-1):
    a,b_='wing'+'LR'[sd<0],'wing'+'LR'[sd<0]+'2'; m=lambda q:(sd*q[0],q[1],q[2]); bo=lambda x:a if x<2.10 else b_
    s.add(tube([m(q) for q in ARM[:4]],[.200,.130,.095,.085],14),a,.06).add(tube([m(q) for q in ARM[3:]],[.085,.070,.030],10),b_,.04)
    # große Schwungfedern: Fächer, außen lang und gespreizt
    for i in range(9):
        t=i/8; q=AC[int(38+21*t)]; an=1.45-1.28*t**1.15; o=V(np.cos(an)*1.,-.05-.04*t,-np.sin(an)); L=1.28+.46*np.sin(t*2.4); f1.add(feder(m(q),m(o),(0,1,0),L,.165-.02*t,.16,.05),b_,.0)
    for i in range(9): t=i/8; q=AC[int(4+33*t)]; o=V(-.10+.16*t,-.20+.14*t,-1); f1.add(feder(m(q),m(o),(0,1,.1),1.18+.16*t,.170,.16,.05),bo(q[0]),.0)
    for i in range(13): t=i/12; q=V(*AC[int(3+54*t)])+V(0,.105,.02); o=V(-.06+.75*t**2.2,-.13+.08*t,-1); f2.add(feder(m(q),m(o),(0,1,.1),.78-.16*t**2,.128-.02*t,.18,.05),bo(q[0]),.0)
    for i in range(14): t=i/13; q=V(*AC[int(3+55*t)])+V(0,.165,.085); o=V(-.02+.65*t**2,-.16,-1); f3.add(feder(m(q),m(o),(0,1,.15),.46-.10*t,.100-.015*t,.22,.06),bo(q[0]),.0)
    for i in range(15): t=i/14; q=V(*AC[int(5+52*t)])+V(0,.02,.085-.03*t); (f3 if i%2 else f2).add(feder(m(q),m((1,-.10,-.10)),m((0,.25,1)),.42-.10*t,.105-.03*t,.26,.10),bo(q[0]),.0) # Federsaum an der Vorderkante
    for i in range(6): q=V(*AC[6+i*9]); tk.add(ell(m(tuple(q+V(0,.13-.014*i,.15-.01*i))),(.040,.026,.040)),bo(q[0]),0)
    go.add(reif(m(AC[14]),nz(V(sd*1,.35,0)),.185,.034),a,0).add(reif(m(AC[36]),nz(V(sd*1,0,-.1)),.130,.030),a,0)
    fl.add(tube([m(AC[59]),m(V(*AC[59])+V(.22,.06,.02)),m(V(*AC[59])+V(.40,.01,-.10))],[.050,.045,.006],8),b_,.01)
# ---------- Schweif mit Sonnenaugen ----------
for i,(ox,oy,L) in enumerate(((0,.02,3.05),(.20,-.04,2.75),(-.20,-.04,2.75),(.42,-.11,2.35),(-.42,-.11,2.35))):
    o=nz(V(ox,oy,-1)); q=V(ox*.35,1.860-.03*abs(i%2),-.820); (f1 if i%2 else f2).add(feder(tuple(q),tuple(o),(0,1,0),L,.150,.18,.03),'tail',.0); e_=q+o*(L-.26); f3.add(ell(tuple(e_),(.215,.034,.270),rot(0,float(np.arctan2(-o[0],-o[2])),0)),'tail',.0); tk.add(ell(tuple(e_+V(0,.018,0)),(.105,.040,.130)),'tail',0)
for i,(ox,L) in enumerate(((.10,1.35),(-.10,1.35),(.34,1.15),(-.34,1.15),(.58,.90),(-.58,.90))): f3.add(feder((ox*.3,1.960,-.780),(ox,.02,-1),(0,1,0),L,.130,.20,.05),'tail',.0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); ax=np.abs(p[:,:1]); z=p[:,2:3]
    if n=='leib': c=lay(c,(1-q)*.30,(.80,.62,.72)); c=lay(c,blob(p,tuple(E),(.17,.14,.16))*.6,(.42,.30,.50)); c=lay(c,np.clip((y-2.9)/.5,0,1)*.45,(1.25,1.7,1.2))
    elif n in('gefieder','gefieder2'): c=lay(c,(1-q)*.30,(.80,.55,.65)); c=lay(c,np.clip((1.75-y)/.5,0,1)*.45,(.72,.55,.75)); c=lay(c,np.clip((y-2.5)/.4,0,1)*.4,(1.1,1.5,1.2))
    elif n=='schwinge': t=np.clip((-z-.45)/.85,0,1)*(ax>.6); c=lay(c,t,(1.42,3.1,1.4)); c=lay(c,np.clip((ax-3.6)/1.4,0,1)*.8,(1.45,3.4,1.6)); c=lay(c,np.clip((-z-1.9)/1.6,0,1)*.6*(ax<1.9),(1.3,2.4,1.3))
    elif n=='schwinge2': c=lay(c,np.clip((-z-.25)/.5,0,1)*.55*(z>-1.2),(1.1,1.75,1.5)); c=lay(c,(1-q)*.3,(.75,.5,.6))
    elif n=='schwinge3': c=lay(c,(1-q)*.35,(.95,.66,.5))
    elif n=='flamme': c=lay(c,np.clip((y-3.55)/.5,0,1)*.9,(1.,1.95,2.4))
    elif n=='schnabel': c=lay(c,(1-q)*.4,(.88,.62,.5)); c=lay(c,np.clip((z-1.62)/.12,0,1)*.45,(.72,.45,.4))
    return c
auge=lambda p:augen(p,E,ER,'#18b8f0',(.16,-.08,1),.22,'#fff6da')
OFFEN={'goldfedern','leib','gefieder','gefieder2','schwinge','schwinge2','schwinge3','gold'}
STOFF=dict(leib='haar',gefieder='haar',gefieder2='haar',goldfedern='gold',schwinge='haar',schwinge2='haar',schwinge3='haar',gold='gold',glut='glut',schnabel='horn',mund='haut',flamme='glut',tuerkis='glatt',fuss='schuppen',krallen='horn')
DICHTE=dict(auge=1.7,mund=.4)
wichtig=lambda p:(p[:,1]>2.72)&(p[:,1]<3.52)&(np.abs(p[:,0])<.42)&(p[:,2]>1.02)
SCHATTEN=(.34,.06,.14)
