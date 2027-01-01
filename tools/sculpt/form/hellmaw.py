# Hellmaw (Endboss Beast Enclosure): dreiköpfiger Höllenhund mit drei Gemütern. Mitte rasend, links sabbernder Spinner mit hängender Zunge, rechts alter Veteran mit Augenklappe; Glutrisse im Fell, Feuermähne, Stachelhalsbänder mit Marken, gesprengte Kette
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a)
def zot(q,o,b,L,w,d=.5):
    q=V(*q); o=nz(V(*o)); b=V(*b); b=nz(b-o*(b@o)+V(1e-4,0,0)); return tube([tuple(q-o*L*.1),tuple(q+o*L*.35+b*L*.12),tuple(q+o*L*.72+b*L*.08),tuple(q+o*L-b*L*.04)],[w*.7,w,w*.62,.006],8,(tuple(b),d))
# ---------- Leib ----------
s=T('fell','#453a50',.0135,11000,False,.66,src='#2c2632',tau=.05)
s.add(ell((0,1.250,.380),(.510,.460,.480)),'body').add(ell((0,1.260,-.250),(.390,.370,.600)),'body',.16).add(ell((0,1.290,-.660),(.430,.410,.420)),'body',.14)
for sd in (1,-1):
    L='LR'[sd<0]
    for bn,zo,zk,zf,r0 in (('f',.600,.520,.640,.255),('b',-.640,-.860,-.660,.270)):
        b=bn+L; s.add(ell((sd*.400,1.230,zo),(r0*.85,.350,r0)),b,.10).add(cap((sd*.420,1.080,zo),(sd*.455,.620,zk),.205,.130),b,.08).add(cap((sd*.455,.620,zk),(sd*.465,.170,zf-.03),.125,.115),b,.05).add(ell((sd*.470,.110,zf+.06),(.175,.110,.215)),b,.05)
        for x in (-.11,0,.11): s.add(ell((sd*.470+x,.090,zf+.235-.04*abs(x)*6),(.064,.074,.095)),b,.022)
s.add(tube([(0,1.370,-.920),(0,1.430,-1.150),(0,1.330,-1.320)],[.120,.090,.070],9),'tail',.06).add(tube([(0,1.350,-1.290),(0,1.240,-1.480),(0,1.290,-1.680)],[.072,.062,.052],8),'tail2',.03)
kr=T('krallen','#ffdba0',.0085,2000,False,.2,0,.12,src='#f0e6cc')
for sd in (1,-1):
    for bn,zf in (('f',.640),('b',-.660)):
        for x in (-.11,0,.11): z_=zf+.300-.04*abs(x)*6; kr.add(tube([(sd*.470+x,.110,z_-.02),(sd*.470+x*1.08,.105,z_+.060),(sd*.470+x*1.12,.026,z_+.125)],[.044,.034,.004],7),bn+'LR'[sd<0],0)
# ---------- drei Köpfe ----------
k=T('kopf','#54465f',.0105,12000,False,.60,src='#2c2632',tau=.035); sch=T('schnauze','#77606f',.0105,4200,False,.58,src='#4a3a44',tau=.03)
mu=T('mund','#c8321c',.0110,900,False,.4,0,.25,src='#8a1a1a'); na=T('nase','#1f161e',.0080,1100,False,.16,src='#120c10'); z=T('zahn','#fff2d2',.0075,4200,False,.18,src='#fff6e0')
au=T('augen','#ffb020',.0062,1700,False,.06,0,.75,src='#ff6a1c'); li=T('band','#a8281f',.0100,3600,False,.55,src='#8a2a1c'); go=T('gold','#eda52a',.0085,3600,False,.2,1,src='#ffd86a'); zu=T('zunge','#ff6f7e',.0105,900,False,.3,src='#ff5a7a')
KO={}
def kopf(bo,jb,piv,s_,yaw,pit,roll,off,art):
    piv=V(*piv); R=rot(0,yaw,0)@rot(pit,0,0)@rot(0,0,roll); w=lambda x,y,z_:tuple(piv+R@(V(x,y,z_)*s_)); el=lambda c,r,Q=None:ell(w(*c),tuple(np.array(r)*s_),R if Q is None else R@Q); tb=lambda P,r,n=10,fl=None,**kw:tube([w(*q) for q in P],[x*s_ for x in r],n,None if fl is None else (tuple(R@V(*fl[0])),fl[1]),**kw); KO[bo]=(piv,R,s_)
    k.add(tube([(piv[0]*.45,1.420,.560),tuple((piv+V(piv[0]*.45,1.42,.56))/2+V(0,.02,.02)),w(0,-.06,-.06)],[.300*s_,.265*s_,.235*s_],10),bo,.05) # Hals
    k.add(el((0,.130,.120),(.290,.270,.270)),bo,.06).add(el((0,.120,.330),(.200,.180,.190)),bo,.06)
    sch.add(tb([(0,.110,.360),(0,.085,.560),(0,.090,.740)],[.170,.150,.128],9),bo,.0).add(el((.085,.045,.700),(.095,.085,.115)),bo,.035).add(el((-.085,.045,.700),(.095,.085,.115)),bo,.035)
    for j in range(3): sch.groove(tb([(-.10,.215-.012*j,.470+.075*j),(0,.245-.012*j,.480+.075*j),(.10,.215-.012*j,.470+.075*j)],[.001]*3,7),.018*s_,.014)
    na.add(el((0,.155,.835),(.082,.060,.058)),bo).add(el((0,.115,.845),(.030,.045,.035)),bo,.02)
    for sd in (1,-1): # Stirnwulst, Augen, Ohren, Backen
        e=(sd*.135,.215,.385); h_=art['brau']; k.add(tb([(sd*.025,.235+.0*h_,.455),(sd*.130,.305-h_*.02,.430),(sd*.250,.330+h_*.03,.290)],[.046,.064,.026],9),bo,.025)
        if art.get('klappe')==sd: continue
        k.cut(el((e[0],e[1],e[2]+.035),(.088,.066,.075)),.014); au.add(el(e,(.072,.072,.072)),bo,0); lidr=.072*s_; E_=V(*w(*e)); k.add(lid(E_,lidr,1,art['lid']*s_,tuple(R@V(-.50*sd*h_,1,-.02)),.018),bo,.006).add(lid(E_,lidr,0,.040*s_,tuple(R@V(0,-1,.1)),.017),bo,.008)
        na.add(el((e[0]*.95-.004*sd+art['blick'],e[1]-.008,e[2]+.062),(.017,.036 if h_>0 else .026,.016)),bo,0)
    for sd in (1,-1):
        o=art['ohr'][sd<0]; k.add(tb([(sd*.170,.300,.060),(sd*(.250+.05*o[0]),.430+.02*o[1],.010),(sd*(.300+.16*o[0]),.560*o[1]+.02,-.030)],[.105,.085,.008],10,((0,.15,1),.45)),bo,.03)
        for q_ in range(4): a=.1+q_*.38; k.add(zot(w(sd*(.250+.015*np.sin(a)),.130-.19*np.sin(a),.120-.02*q_),tuple(R@V(sd*.75,-.2-.6*np.sin(a),-.30)),tuple(R@V(sd*.4,.1,1)),.20*s_,.062*s_),bo,.010)
    # Unterkiefer
    j0=art['auf']; jw=lambda y,z_:(0,-.045-j0*(z_-.20)+y,z_); sch.add(tb([jw(-.03,.250),jw(-.045,.480),jw(-.035,.690)],[.145,.118,.088],9,((0,1,0),.60)),jb,0)
    mu.add(tb([(0,-.005-j0*.05,.300),(0,-.005-j0*.18,.500),(0,.005-j0*.25,.660)],[.120,.105,.070],8,((0,1,0),.45)),bo if jb!='jaw' else 'head',0)
    for sd in (1,-1):
        for z_,x,L in ((.735,.062,.150),(.640,.118,.080),(.560,.125,.095),(.480,.125,.075)): z.add(tb([(sd*x,.020,z_),(sd*x*1.05,.020-L*.55,z_+.010),(sd*x*1.02,.020-L,z_)],[.030,.022,.004],6),bo,0)
        for z_,x,L in ((.660,.064,.115),(.575,.090,.070),(.490,.098,.075)): b_=jw(.018,z_); z.add(tb([(sd*x,b_[1],z_),(sd*x*1.10,b_[1]+L*.55,z_+.008),(sd*x*1.08,b_[1]+L,z_)],[.026,.020,.004],6),jb,0)
    # Halsband mit Stacheln und Marke
    c=(piv*V(.62,1,1)+V(0,1.36,.50)*V(0,.62,.62)+V(0,piv[1],piv[2])*0)
    A=V(piv[0]*.45,1.420,.560); B=V(*w(0,-.06,-.06)); ax=nz(B-A); m=A+(B-A)*(.74 if piv[0]==0 else .66); r=.276*s_; u=nz(np.cross(ax,V(1,0,0))); v=np.cross(ax,u); li.add(custom(lambda p:(lambda y,l:smax(np.abs(l-r-.02)-.024,np.abs(y)-.052,.012))((p-m)@ax,ln((p-m)-((p-m)@ax)[...,None]*ax)),tuple(m),r+.08),bo,0)
    for i in range(10): a=i*2*pi/10+.3; d=u*np.cos(a)+v*np.sin(a); go.add(tube([tuple(m+d*(r+.025)),tuple(m+d*(r+.070)),tuple(m+d*(r+.135))],[.038,.028,.004],6),bo,0)
    d=nz(V(piv[0]*.25,-.55,1)); d=nz(d-ax*(d@ax)); q=m+d*(r+.060)-V(0,.075,0); go.add(reif(tuple(q+V(0,.045,0)),V(1,0,0),.030,.010),bo,0).add(zyl(tuple(q-V(0,.035,0)),tuple(nz(d+V(0,.2,0))),.064,.064,.014),bo,0)
    return w,tb,el,R
kopf('head','jaw',(0,1.800,1.060),1.12,0,.06,0,0,dict(brau=1,lid=.008,blick=0,ohr=((.1,1.),(.1,1.)),auf=.30))
wl,tl,eL,RL=kopf('headL','headL',(.540,1.700,.860),.92,.42,-.05,-.22,0,dict(brau=-.5,lid=.034,blick=.012,ohr=((1.1,.72),(.5,1.)),auf=.42))
wr,tr,eR,RR=kopf('headR','headR',(-.540,1.680,.860),.94,-.40,.10,.10,0,dict(brau=.7,lid=.002,blick=0,ohr=((.1,.66),(.3,1.)),auf=.10,klappe=-1))
# links: Zunge hängt heraus, Sabber
zu.add(tl([(.020,-.045,.420),(.055,-.060,.640),(.110,-.170,.720),(.130,-.330,.700),(.125,-.430,.680)],[.075,.080,.080,.072,.020],14,((0,.5,1),.30)),'headL',0); sa=T('sabber','#ffc86a',.0080,500,False,.1,0,.5,src='#ffe07a'); sa.add(tl([(.128,-.430,.685),(.130,-.520,.680),(.130,-.590,.680)],[.012,.010,.028],8),'headL',0).add(tl([(-.110,-.040,.700),(-.112,-.140,.705),(-.112,-.200,.705)],[.014,.010,.024],8),'headL',0)
# rechts: Augenklappe, Narben
le=T('leder','#2a1c22',.0085,900,False,.5,src='#241820'); le.add(eR((-.140,.215,.440),(.090,.082,.034),rot(0,-.35,.1)),'headR',0)
PK=[V(np.cos(a)*.302,.240+.085*np.cos(a)*-1,.130+np.sin(a)*.290) for a in np.linspace(0,2*pi,25)]; le.add(tr([tuple(q) for q in PK],[.016]*25,40),'headR',0)
for x in (.05,.10): k.groove(tr([(x+.02,.330,.400),(x,.250,.470),(x+.03,.170,.500)],[.001]*3,8),.018,.012)
# ---------- Glutrisse, Mähne aus Feuer ----------
gl=T('glut','#ff7a1c',.0100,3600,False,.25,0,1.0,src='#ff6a1c')
RI=[[(.50,1.52,.28),(.545,1.38,.16),(.47,1.30,.02),(.42,1.34,-.14),(.395,1.22,-.28)],[(.545,1.38,.16),(.50,1.20,.18),(.47,1.08,.24)],[(.43,1.36,-.62),(.455,1.24,-.74),(.42,1.12,-.84)],[(.20,.98,.72),(.12,.92,.50),(.17,.90,.24)]]
RI.append([(.02,1.42,.80),(.10,1.28,.86),(.02,1.16,.84),(.12,1.02,.78)])
def hautpunkt(q,b): # Punkt auf die Felloberfläche ziehen
    return tuple(s.auf(q)[0])
for P in RI:
    for sd in (1,-1): Q=[hautpunkt((sd*a,b,c),0) for a,b,c in P]; gl.add(tube(Q,[.024]+[.020]*(len(Q)-2)+[.004],len(Q)*4),'body',.004)
m1=T('maehne','#8f2f22',.0120,6500,False,.7,src='#8a2a1c',tau=.05); fl=[T('flamme','#ff6a18',.0115,3800,False,.3,0,.7,src='#ff6a1c'),T('flamme2','#ffc02e',.0115,3000,False,.3,0,.8,src='#ffc83a')]
for i in range(26): # Kragen hinter den Hälsen
    a=-2.1+i*4.2/25; d=V(np.sin(a),np.cos(a),0); q=V(0,1.430,.420)+d*V(.560,.440,1); m1.add(zot(tuple(q),tuple(d*.8+V(0,-.15,-.75)),tuple(d+V(0,0,.3)),.36+.06*np.sin(i*4.),.088),'body',.01)
for i in range(13): # Flammenkamm
    t=i/12; z_=.420-1.330*t; y=np.interp(z_,[-.95,-.66,-.25,.45],[1.600,1.690,1.625,1.820]); L=.50-.18*t+.05*(-1)**i
    for x in ((0,) if i%2 else (.075,-.075)): fl[i%2].add(tube([(x,y-.07,z_),(x*1.5+.03*(-1)**i,y+L*.35,z_-L*.16),(x*1.9-.03*(-1)**i,y+L*.70,z_-L*.44),(x*2+.02*(-1)**i,y+L,z_-L*.66)],[.070,.078,.046,.005],10,((1,0,0),.62)),'body',.02)
for i in range(8): a=i*2*pi/8; fl[i%2].add(tube([(.03*np.sin(a),1.290+.03*np.cos(a),-1.620),(.095*np.sin(a),1.320+.09*np.cos(a),-1.760),(.055*np.sin(a+.6),1.370+.06*np.cos(a),-1.930),(.02*np.sin(a),1.460+.05*np.cos(a),-2.060)],[.045,.050,.032,.004],10),'tail2',.02)
for i in range(3):
    for sd in (1,-1): fl[i%2].add(tube([(sd*(.090-.04*i),2.110-.0*i,1.200-.10*i),(sd*(.110-.04*i),2.260+.03*i,1.120-.11*i),(sd*(.070-.03*i),2.400+.04*i,.990-.12*i)],[.045,.044,.004],8),'head',.02)
# ---------- Kette, Fesseln ----------
ei=T('eisen','#787d92',.0095,4200,False,.34,1,src='#8a90a0')
for sd in (1,-1):
    for bn,z_ in (('f',.600),('b',-.740)): c=V(sd*.462,.380,z_); ei.add(custom(lambda p,c=c:(lambda l:smax(np.abs(l-.155)-.024,np.abs(p[...,1]-c[1])-.065,.012))(np.hypot(p[...,0]-c[0],p[...,2]-c[2])),tuple(c),.20),bn+'LR'[sd<0],0); [go.add(ell(tuple(c+V(np.sin(a)*.180,0,np.cos(a)*.180)),.024),bn+'LR'[sd<0],0) for a in (0,pi/2,pi,-pi/2)]
for i in range(4): o=V(0,0,1) if i%2 else V(1,0,0); q=V(.462+.02*i,.290-.078*i,.790+.01*i); ei.add(custom(lambda p,q=q,o=o:np.sqrt((np.hypot((p-q)@nz(np.cross(o,V(0,1,0))),np.maximum(np.abs((p-q)[...,1])-.022,0))-.032)**2+((p-q)@o)**2)-.013,tuple(q),.075),'fL',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('fell','kopf'):
        c=lay(c,(1-q)*.35,(.66,.58,.72)); c=lay(c,np.clip((.55-y)/.45,0,1)*.55,(.55,.48,.58)); c=lay(c,q*.18,(1.25,1.2,1.3))
        if n=='fell':
            for P in RI:
                C=curve(P,16); d=np.min([ln(np.c_[x,y,z_]-a) for a in C],0)[:,None]; g=np.exp(-(d/.075)**2); c=c*(1-g*.65)+np.array([.95,.28,.08])*g*.65
        else:
            for bo,(pv,R,s_) in KO.items():
                l=((p-pv)@R)/s_; c=lay(c,np.exp(-(((np.abs(l[:,0])-.135)/.10)**2+((l[:,1]-.215)/.085)**2+((l[:,2]-.40)/.11)**2))[:,None]*.6,(.42,.34,.45)); 
    elif n=='schnauze': c=lay(c,(1-q)*.35,(.66,.58,.66)); l=(p-np.array([0,1.8,1.06])); 
    elif n=='maehne': c=lay(c,(1-q)*.35,(.55,.45,.55)); c=lay(c,np.clip((.25-z_)/.3,0,1)*.5,(1.6,1.5,1.0))
    elif n=='flamme': c=lay(c,np.clip((y-1.95)/.25,0,1)*.6,(1.,1.55,1.2))
    elif n=='augen': c=lay(c,q*.3,(1.,.8,.5))
    elif n=='mund': c=lay(c,(1-q)*.3,(1.2,1.6,1.2))
    return c
OFFEN={'fell','kopf','schnauze','maehne'}
STOFF=dict(fell='haar',krallen='horn',kopf='haar',schnauze='haar',mund='haut',nase='glatt',zahn='horn',augen='glut',band='leder',gold='gold',zunge='haut',sabber='glut',leder='leder',glut='glut',maehne='haar',flamme='glut',flamme2='glut',eisen='eisen')
DICHTE=dict(mund=.5)
wichtig=lambda p:(p[:,1]>1.50)&(p[:,1]<2.25)&(p[:,2]>1.05)
SCHATTEN=(.18,.08,.20)
