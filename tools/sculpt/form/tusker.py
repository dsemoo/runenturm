# Tusker (Boss Lumberjack Lodge): zotteliger Urkeiler. Borstenkamm mit glühenden Spitzen, ein ganzer und ein abgebrochener, vergoldeter Hauer, Nasenring mit Kettenrest, Pilze und Moos auf dem Rücken, eine alte Axt steckt in der Flanke
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.205,1.285,1.290); ER=.070
def zot(q,o,b,L,w,d=.5): # Fellzotte: spitz, leicht abgehoben
    q=V(*q); o=nz(V(*o)); b=V(*b); b=nz(b-o*(b@o)); return tube([tuple(q-o*L*.1),tuple(q+o*L*.35+b*L*.10),tuple(q+o*L*.72+b*L*.07),tuple(q+o*L-b*L*.04)],[w*.7,w,w*.62,.006],8,(tuple(b),d))
# ---------- Leib ----------
s=T('fell','#8a5430',.0125,9000,True,.72,src='#6a4630',tau=.045)
s.add(ell((0,1.030,.480),(.520,.540,.580)),'body').add(ell((0,1.300,.330),(.400,.400,.500)),'body',.12).add(ell((0,1.000,-.420),(.430,.440,.560)),'body',.14)
s.add(ell((0,1.150,1.040),(.350,.350,.340)),'head',.06).add(tube([(0,1.170,1.180),(0,1.090,1.480),(0,1.030,1.740)],[.270,.205,.172],9),'head',.08).add(ell((.200,1.060,1.240),(.150,.170,.180)),'head',.06)
s.add(tube([(.020,1.330,1.440),(.140,1.395,1.390),(.290,1.390,1.230),(.370,1.420,1.080)],[.050,.070,.058,.020],11),'head',.03).cut(ell(tuple(E+V(.01,0,.04)),(.082,.066,.074)),.016).add(lid(E,ER,1,.012,(-.60,1,-.02),.019),'head',.007).add(lid(E,ER,0,.040,None,.018),'head',.008)
for i in range(4): s.groove(tube([(0,1.345-.035*i,1.450+.075*i),(.085,1.330-.035*i,1.430+.075*i),(.150,1.270-.04*i,1.400+.075*i)],[.001]*3,7),.018,.014) # Falten auf dem Rüssel
s.add(tube([(0,.880,1.220),(0,.845,1.500),(0,.865,1.680)],[.175,.140,.075],9,((0,1,0),.66)),'jaw',0)
s.add(tube([(.220,1.400,1.000),(.360,1.500,.960),(.490,1.580,.980),(.600,1.560,1.060)],[.080,.135,.100,.008],13,((-.35,.25,1),.34)),'head',.03).cut(tube([(.290,1.450,1.040),(.400,1.520,1.030),(.520,1.555,1.055)],[.040,.075,.020],9,((-.35,.25,1),.5)),.02)
for bn,zo,zk,zf in (('f*',.544,.480,.580),('b*',-.540,-.700,-.560)):
    s.add(cap((.380,1.000,zo),(.415,.560,zk),.245,.150),bn,.07).add(cap((.415,.560,zk),(.430,.200,zf),.130,.105),bn,.04)
s.add(tube([(0,1.120,-.880),(0,1.180,-1.060),(0,1.080,-1.200)],[.070,.045,.036],9),'tail',.03).add(tube([(0,1.090,-1.180),(.04,.960,-1.260),(-.02,.860,-1.210)],[.036,.032,.028],8),'tail2',.02)
hu=T('huf','#33211c',.0100,1500,True,.34,src='#2a1c14')
for bn,zf in (('f*',.580),('b*',-.560)):
    for q in (-1,1): hu.add(tube([(.430+q*.058,.215,zf+.01),(.430+q*.072,.110,zf+.070),(.430+q*.078,.035,zf+.140)],[.072,.088,.078],8,((1,0,0),.85)),bn,0)
    for q in (-1,1): hu.add(tube([(.430+q*.085,.200,zf-.07),(.430+q*.105,.125,zf-.110)],[.036,.020],4),bn,0)
# ---------- Zottelfell ----------
z1=T('zotteln','#6b3d24',.0115,11000,False,.80,src='#5a3a24',tau=.05); z2=T('zotteln2','#a5683a',.0115,6500,False,.78,src='#7a5436',tau=.05)
for i in range(120): # Rumpf
    v=1-(i+.5)/120*1.72; a=i*2.39996; h_=np.sqrt(max(0,1-v*v)); d_=V(h_*np.sin(a),v,h_*np.cos(a)); hint=d_[2]<0; q=V(0,1.060,.030)+d_*V(.470 if hint else .540,.50,.960)
    if q[2]>.86 and q[1]>.72: continue
    if abs(q[0])<.11 and q[1]>1.35: continue
    q,d_=s.auf(q,.012); (z2 if i%3==0 else z1).add(zot(tuple(q),tuple(V(d_[0]*.35,-.95,-.75)),tuple(d_),.30+.07*np.sin(i*5.),.075),'body',.008)
for sd in (1,-1): # Backenbart, Bauch- und Beinzotten
    for i in range(9): a=-.5+i*.31; q=V(sd*(.300+.05*np.sin(a)),1.120-.270*np.sin(a)*1.0,1.060-.05*abs(i-4)*.3); (z2 if i%2 else z1).add(zot(tuple(q),(sd*.75,-.15-.55*np.sin(a),-.55),(sd*.5,.1,1),.32,.078),'head',.01)
    for i in range(7): z1.add(zot((sd*.25,.660+.02*(i%2),.62-i*.20),(sd*.12,-1,-.25),(sd,0,0),.27,.070),'body',.01)
    for bn,zk in (('f',.490),('b',-.685)):
        for k in range(7): a=k*2*pi/7+.2; d_=V(np.sin(a),0,np.cos(a)); z1.add(zot(tuple(V(sd*.418,.520,zk)+d_*.120),tuple(V(0,-1,0)+d_*.28),tuple(d_),.26,.070),bn+'LR'[sd<0],.01)
for i in range(7): x=(i-3)*.075; z2.add(zot((x,.860-.01*abs(i-3),1.290+.045*(3-abs(i-3))),(x*1.2,-1,-.05),(0,0,1),.27-.03*abs(i-3),.055),'jaw',.01) # Kinnbart
for i in range(5): a=i*2*pi/5; z1.add(zot((-.02+.015*np.sin(a),.880,-1.215+.015*np.cos(a)),(.35*np.sin(a),-1,.30*np.cos(a)),(np.sin(a),0,np.cos(a)),.26,.052),'tail2',.01)
# ---------- Borstenkamm ----------
bo=T('borsten','#2c1712',.0110,7000,False,.5,src='#2a1812',tau=.03); SP=curve([(0,1.440,1.180),(0,1.560,.900),(0,1.690,.550),(0,1.660,.150),(0,1.480,-.300),(0,1.400,-.650),(0,1.290,-.920)],60)
for i in range(22):
    t=i/21; q=V(*SP[int(1+57*t)]); L=.20+.30*np.sin(min(1,t*1.5+.15)*pi)**.8*(1-.45*t)
    for x in ((0,) if i%2 else (.060,-.060)): bo.add(tube([(x,q[1]-.06,q[2]),(x*1.6,q[1]+L*.45,q[2]-L*.22),(x*2.1+.02*np.sin(i*3.),q[1]+L,q[2]-L*.62)],[.052,.050,.005],8,((1,0,0),.55)),'head' if q[2]>.98 else 'body',.012)
# ---------- Rüsselscheibe, Maul, Hauer ----------
na=T('nase','#d9877a',.0090,1100,True,.34,src='#d89a8a'); na.add(ell((0,1.025,1.865),(.215,.185,.080),rot(-.10,0,0)),'head').cut(ell((.080,1.035,1.950),(.044,.058,.065)),.014).groove(reif((0,1.025,1.925),nz(V(0,.1,1)),.150,.001),.010,.014)
mu=T('mund','#4a1420',.0110,250,True,.45,src='#3a1a1a'); mu.add(ell((0,.930,1.480),(.130,.045,.230)),'head',0)
z=T('hauer','#f6e4bc',.0090,2800,False,.24,src='#fff0d0')
z.add(tube([(.130,.880,1.560),(.290,.870,1.690),(.400,1.020,1.800),(.450,1.210,1.800),(.480,1.370,1.720)],[.070,.088,.078,.052,.006],15),'jaw',0).add(tube([(-.130,.880,1.560),(-.290,.870,1.690),(-.390,1.000,1.790),(-.405,1.110,1.805)],[.070,.088,.080,.070],12),'jaw',0)
for sd in (1,-1): z.add(tube([(sd*.150,1.010,1.480),(sd*.255,1.050,1.560),(sd*.300,1.190,1.580)],[.050,.050,.006],9),'head',0); [z.add(tube([(sd*x,.900,zz),(sd*x*1.03,.970,zz+.01)],[.030,.006],4),'jaw',0) for x,zz in ((.045,1.690),(.100,1.640))]
go=T('gold','#f0a92c',.0080,2600,False,.20,1,src='#ffd86a'); HA=V(-.404,1.100,1.804)
go.add(tube([tuple(HA-V(0,.045,.008)),tuple(HA+V(.002,.050,.006)),tuple(HA+V(.008,.110,.002)),tuple(HA+V(.012,.135,0))],[.086,.082,.066,.030],8),'jaw',0).add(reif(tuple(HA-V(0,.050,.010)),nz(V(-.05,1,.1)),.082,.020),'jaw',.006); z.add(ell((.410,1.100,1.806),.001),'jaw',0); go.add(reif((.404,1.060,1.805),nz(V(.05,1,.15)),.078,.022),'jaw',0)
go.add(reif((0,.900,1.930),nz(V(1,0,.0)),.088,.021),'head',0) # Nasenring
ei=T('eisen','#63606f',.0085,2600,False,.36,1,src='#5a5464')
for k in range(4):
    q=V(.004*k,.800-.070*k,1.940-.012*k*k); o=V(1,0,0) if k%2 else V(0,0,1); ei.add(custom(lambda p,q=q,o=o:np.sqrt((np.hypot((p-q)@o,np.maximum(np.abs((p-q)[...,1])-.022,0))-.030)**2+((p-q)@np.cross(o,V(0,1,0)))**2)-.012,tuple(q),.068),'head',0)
T('auge','#fff0c8',.0052,800,True,.05,0,.45,src='#ff6a1c').add(ell(tuple(E),ER),'head')
# ---------- Alte Axt in der Flanke, Pilze, Moos ----------
ho=T('holz','#8f5a30',.0090,1200,False,.65,src='#7a4a28'); q0=V(.470,1.270,-.330); d0=nz(V(.62,.72,-.30)); ho.add(tube([tuple(q0-d0*.05),tuple(q0+d0*.25+V(.01,0,.02)),tuple(q0+d0*.52),tuple(q0+d0*.64+V(.02,-.01,0))],[.036,.034,.038,.046],11),'body',0)
u_=nz(np.cross(d0,V(.3,0,1))); w_=np.cross(d0,u_); RX=np.stack([u_,w_,d0],1)
ei.add(custom(lambda p:(lambda q:smax(poly2(q[...,0],q[...,2],[(-.09,-.075),(-.10,.075),(.10,.070),(.235,.165),(.260,0),(.235,-.165),(.10,-.070)]),np.abs(q[...,1])-.045*np.clip((.27-q[...,0])/.30,.12,1),.008))((p-(q0+d0*.50))@RX),tuple(q0+d0*.50),.36),'body',0)
for a in (.38,.44): go.add(reif(tuple(q0+d0*a),d0,.040,.010),'body',0)
ho.cut(ell(tuple(q0+d0*.66+V(.03,.03,0)),(.03,.03,.03)),.01)
mo=T('moos','#6fae34',.0125,3800,False,.85,src='#5fae3a',tau=.04)
for i in range(30): a=i*2.39996; r=np.sqrt(i/30); x=-.300+.190*r*np.cos(a); zz=.180+.330*r*np.sin(a); y=1.6; mo.add(ell(tuple(s.auf((x,y,zz))[0]),(.072,.050,.072)),'body',.022)
for i in range(8): a=i*2.1; mo.add(ell((.230+.07*np.cos(a),1.440+.02*(i%2)-.02*abs(np.cos(a)),-.560+.10*np.sin(a)),(.062,.045,.062)),'body',.02)
pi_=T('pilz','#e2402c',.0085,1900,False,.28,src='#ff4a3a'); st=T('pilzstiel','#fff0d6',.0085,1300,False,.5,src='#fff0d0')
for x,y,zz,h_,r,nx in ((-.300,1.630,.250,.170,.130,-.30),(-.400,1.520,.050,.110,.090,-.45),(-.220,1.660,.020,.095,.075,-.10),(.240,1.470,-.560,.120,.095,.25)):
    a_=V(x,y-.03,zz); o=nz(V(nx,1,.05)); t_=a_+o*(h_+.03); R=np.stack([nz(np.cross(o,V(0,0,1))),o,nz(np.cross(nz(np.cross(o,V(0,0,1))),o))],1); st.add(tube([tuple(a_),tuple(a_+o*h_*.6),tuple(t_)],[r*.42,r*.30,r*.34],7),'body',0); pi_.add(custom(lambda p,t_=t_,R=R,r=r:(lambda q:smax((ln(q/V(r,r*.80,r))-1)*r*.8,-q[...,1]-r*.10,.015))((p-t_)@R),tuple(t_),r*1.1),'body',0)
    for k in range(6): b=k*2.4+1; e_=.35+.25*(k%3); st.add(ell(tuple(t_+R@(V(np.sin(b)*np.sin(e_*1.6),.80*np.cos(e_*1.6),np.cos(b)*np.sin(e_*1.6))*r)),r*.14),'body',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); z_=p[:,2:3]
    if n=='fell': c=lay(c,(1-q)*.35,(.66,.55,.60)); c=lay(c,np.clip((.55-y)/.4,0,1)*.55,(.55,.48,.52)); c=lay(c,blob(p,(0,1.08,1.66),(.22,.20,.24))*.6,(1.25,1.12,1.10)); c=lay(c,blob(p,tuple(E),(.13,.11,.12))*.6,(.45,.38,.45)); k_=np.exp(-((p[:,0:1]-.215+.25*(y-1.28))/.014)**2)*(y>1.10)*(y<1.46)*(z_>1.15); c=lay(c,k_*.7,(1.5,1.15,1.1))
    elif n in('zotteln','zotteln2'): c=lay(c,(1-q)*.35,(.60,.50,.58)); c=lay(c,np.clip((.75-y)/.4,0,1)*.45,(.60,.52,.56))
    elif n=='borsten': h_=y-np.interp(z_[:,0],SP[::-1,2],SP[::-1,1])[:,None]; t=np.clip((h_-.10)/.24,0,1); c=c*(1-t)+np.array([1.,.47,.10])*t
    elif n=='hauer': c=lay(c,blob(p,(.27,.87,1.66),(.13,.12,.14))*.7,(.72,.52,.38)); c=lay(c,(1-q)*.25,(.88,.78,.72))
    elif n=='huf': c=lay(c,np.clip((.10-y)/.08,0,1)*.5,(1.5,1.4,1.3))
    return c
auge=lambda p:augen(p,E,ER,'#ff7a12',(.20,-.10,1),.20,'#fff2cc')
OFFEN={'fell','zotteln','zotteln2','borsten'}
STOFF=dict(fell='haar',huf='horn',zotteln='haar',zotteln2='haar',borsten='haar',nase='haut',mund='haut',hauer='horn',gold='gold',eisen='eisen',holz='holz',moos='stoff',pilz='glatt',pilzstiel='haut')
DICHTE=dict(auge=1.6,mund=.4)
wichtig=lambda p:(p[:,1]>.95)&(p[:,1]<1.50)&(np.abs(p[:,0])<.42)&(p[:,2]>1.12)
SCHATTEN=(.22,.10,.14)
