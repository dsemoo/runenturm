# Stormclaw (Endboss Sky Temple): Sturmgreif. Adlerkopf mit Federkragen, Narbe über dem Schnabel, Rossharnisch eines gefallenen Königs, sturmblaue Schwingenspitzen mit Blitzkielen, Blitzquaste am Schwanz
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.205,2.040,1.370); ER=.083
def feder(q,o,b,L,w,d=.22,bog=.07):
    q=V(*q); o=nz(V(*o)); b=V(*b); b=nz(b-o*(b@o)); return tube([tuple(q-o*L*.06),tuple(q+o*L*.30+b*L*bog),tuple(q+o*L*.68+b*L*bog*.8),tuple(q+o*L*.90),tuple(q+o*L-b*L*bog*.6)],[w*.55,w*.95,w,w*.62,.007],10,(tuple(b),d),.16,2,tuple(b))
# ---------- Löwenleib ----------
s=T('fell','#d39a45',.0110,7500,True,.60,src='#d8a04a',tau=.04)
s.add(ell((0,1.240,.400),(.470,.470,.520)),'body').add(ell((0,1.170,-.180),(.365,.345,.560)),'body',.12).add(ell((0,1.200,-.660),(.400,.390,.380)),'body',.12)
s.add(ell((.320,1.030,-.640),(.240,.360,.320)),'b*',.10).add(cap((.380,.800,-.520),(.405,.440,-.820),.195,.125),'b*',.06).add(cap((.405,.440,-.820),(.410,.160,-.700),.125,.118),'b*',.04).add(ell((.410,.105,-.600),(.185,.110,.225)),'b*',.05)
for x in (-.11,0,.11): s.add(ell((.410+x,.085,-.420-.03*abs(x)*9),(.062,.072,.090)),'b*',.022)
s.add(ell((.300,1.140,.560),(.200,.300,.250)),'f*',.10).add(cap((.368,1.000,.590),(.400,.660,.640),.190,.130),'f*',.06)
s.add(tube([(0,1.290,-.920),(0,1.330,-1.200),(0,1.250,-1.480)],[.105,.080,.066],9),'tail',.06).add(tube([(0,1.290,-1.400),(0,1.230,-1.620),(0,1.290,-1.820)],[.068,.058,.050],9),'tail2',.03)
# ---------- Adlerbeine ----------
ad=T('adlerbein','#f0aa30',.0095,2600,True,.42,src='#ffc83a',tau=.03); kl=T('krallen','#2c2434',.0080,1700,True,.20,src='#f0e6cc')
ad.add(cap((.400,.690,.640),(.415,.230,.620),.098,.084),'f*').add(ell((.415,.150,.660),(.130,.090,.140)),'f*',.05)
for i in range(4): ad.add(reif((.402+.004*i,.600-i*.100,.640-.005*i),V(0,1,0),.088-.004*i,.022,.6),'f*',.012)
for dx,dz in ((-.15,.26),(.01,.33),(.17,.26),(.03,-.20)):
    q=V(.415,.130,.680 if dz>0 else .600); e_=q+V(dx,-.050,dz); ad.add(tube([tuple(q),tuple(q+V(dx*.55,.045,dz*.55)),tuple(e_)],[.080,.070,.060],8),'f*',.025); kl.add(tube([tuple(e_+V(0,.02,0)),tuple(e_+V(dx*.28,.020,dz*.28)),tuple(e_+V(dx*.42,-.075,dz*.42))],[.052,.040,.004],8),'f*',0)
for x in (-.11,0,.11): kl.add(tube([(.410+x,.090,-.350-.03*abs(x)*9),(.410+x*1.08,.085,-.280-.03*abs(x)*9),(.410+x*1.1,.022,-.240-.03*abs(x)*9)],[.036,.028,.004],8),'b*',0)
# ---------- Adlerkopf ----------
k=T('kopf','#fff2dc',.0105,6000,False,.62,src='#fff4e0',tau=.04)
k.add(ell((0,2.020,1.090),(.310,.310,.345)),'head').add(cap((0,1.620,.780),(0,1.900,.980),.330,.290),'head',.10).add(ell((.160,1.950,1.290),(.140,.140,.160)),'head',.06).add(ell((-.160,1.950,1.290),(.140,.140,.160)),'head',.06)
for sd in (1,-1):
    k.add(tube([(sd*.015,2.130,1.440),(sd*.130,2.190,1.440),(sd*.290,2.230,1.300),(sd*.400,2.270,1.080),(sd*.440,2.330,.900)],[.040,.064,.060,.040,.006],13),'head',.025).cut(ell((sd*E[0],E[1],E[2]+.045),(.096,.078,.085)),.016)
    e_=(sd*E[0],E[1],E[2]); k.add(lid(e_,ER,1,.016,(-.58*sd,1,-.02),.021),'head',.007).add(lid(e_,ER,0,.046,(.1*sd,-1,.1),.019),'head',.009)
k.groove(tube([(-.10,2.240,1.440),(-.150,2.130,1.500),(-.190,1.990,1.480),(-.230,1.850,1.420)],[.001]*4,10),.022,.013) # Narbe
fw=T('feder_hell','#fff0d4',.0105,7500,False,.58,src='#fff4e0',tau=.04); fb=T('feder_blau','#3a63c8',.0105,5200,False,.55,src='#3f6ad0',tau=.04)
M0=V(0,1.700,0)
for z_,r,n_,hh,L,w,vor,t_,bo in ((.980,.290,13,.5,.28,.078,-.15,fw,'head'),(.860,.350,15,0,.34,.090,-.40,fw,'head'),(.730,.400,16,.5,.38,.100,-.70,fb,'head'),(.600,.420,15,0,.36,.105,-1.05,fw,'body'),(.450,.400,13,.5,.34,.105,-1.5,fb,'body')):
    for i in range(n_):
        a=(i+hh)*2*pi/n_; o=V(np.sin(a),np.cos(a),0); tief=np.clip(-o[1],0,1)
        if z_<.9 and o[1]<-.72: continue # Brustjuwel frei lassen
        q=M0+V(o[0]*r,o[1]*r*1.05-.05*tief,z_+.10*tief); t_.add(feder(tuple(q),tuple(o+V(0,-.45,vor+.35*tief)),tuple(nz(o*.6+V(0,0,.8))),L*(1+.22*((i*5)%3)/2)*(1+.35*tief),w),bo,.006)
for i,(x,y,zz,ox,L) in enumerate(((0,2.300,1.120,0,.50),(.09,2.290,1.060,.28,.46),(-.09,2.290,1.060,-.28,.46),(.17,2.240,.980,.55,.42),(-.17,2.240,.980,-.55,.42),(0,2.290,.960,.06,.44))): (fb if i%2 else fw).add(feder((x,y,zz),(ox,.75,-1),(0,1,.6),L,.080,.28,.12),'head',.008)
bk=T('schnabel','#ffb52e',.0085,2200,False,.26,src='#ffb52e')
bk.add(tube([(0,1.985,1.400),(0,2.000,1.580),(0,1.940,1.760),(0,1.790,1.850),(0,1.680,1.825)],[.140,.132,.098,.052,.009],13,((1,0,0),.88)),'head')
for sd in (1,-1): bk.cut(ell((sd*.060,2.030,1.620),(.028,.018,.032)),.008)
bu=T('schnabel_u','#dc8a1e',.0085,700,False,.30,src='#d88a1c'); bu.add(tube([(0,1.800,1.330),(0,1.775,1.530),(0,1.760,1.680)],[.105,.082,.012],9,((0,1,0),.60)),'jaw',0); mu=T('mund','#701a24',.0100,250,False,.5,src='#c88a2a'); mu.add(ell((0,1.850,1.500),(.090,.040,.180)),'head',0); zu=T('zunge','#e8607a',.0080,250,False,.35,src='#d8506a'); zu.add(tube([(0,1.800,1.420),(0,1.830,1.580),(0,1.825,1.690)],[.046,.042,.008],8,((0,1,0),.5)),'jaw',0)
T('auge','#fff6d8',.0055,800,True,.05,0,.35,src='#ffc21c').add(ell(tuple(E),ER),'head')
# ---------- Rossharnisch ----------
go=T('gold','#f0a830',.0095,5200,False,.20,1,src='#ffd86a'); st=T('stahl','#4a5f9a',.0105,4200,False,.30,1,src='#3f6ad0'); ju=T('sturmstein','#58e8ff',.0080,1400,False,.10,0,.85,src='#7ae8ff')
go.add(tube([(0,2.120,1.500),(0,2.250,1.430),(0,2.345,1.280),(0,2.370,1.120)],[.030,.060,.066,.040],11,((0,.5,1),.5)),'head',.0); ju.add(ell((0,2.275,1.435),(.040,.052,.034)),'head',0) # Stirnschild
for sd in (1,-1): go.add(tube([(sd*.02,2.345,1.330),(sd*.15,2.400,1.250),(sd*.290,2.440,1.080),(sd*.330,2.580,.960)],[.032,.036,.030,.005],11),'head',.01)
def brust(p): q=p-V(0,1.240,.400); d=ln(q/V(.525,.525,.585))-1; return smax(np.abs(d*.50)-.028,np.maximum(.16-q[...,2]/.585-.25*np.clip(q[...,1]/.5,-1,1),q[...,1]-.30),.02)
st.add(custom(brust,(0,1.22,.66),.70),'body',0)
for sd in (1,-1): go.add(tube([(0,.800,.700),(sd*.200,.900,.840),(sd*.380,1.100,.800),(sd*.480,1.330,.620)],[.030]*4,12),'body',.01)
SC=V(0,1.240,1.010); go.add(reif(tuple(SC),nz(V(0,-.05,1)),.130,.030),'body',.01); ju.add(ell(tuple(SC-V(0,0,.01)),(.108,.108,.055)),'body',0)
for i in range(6): a=i*pi/3; d_=V(np.sin(a),np.cos(a),-.18); go.add(tube([tuple(SC+d_*.14),tuple(SC+d_*.20),tuple(SC+d_*(.30 if i%3 else .36))],[.040,.028,.004],7,((0,0,1),.5)),'body',.01)
for sd in (1,-1): # Schulterplatten, lappig übereinander
    for j,(y,zz,r) in enumerate(((1.290,.560,.235),(1.130,.600,.215),(.980,.630,.190))):
        q=V(sd*(.440+.03*j),y,zz); n_=nz(V(sd,.55-.25*j,.12)); R=np.stack([nz(np.cross(V(0,1,0),n_)),nz(np.cross(n_,np.cross(V(0,1,0),n_))),n_],1); st.add(ell(tuple(q),(r,.125,.060),R),'f'+'LR'[sd<0],.0); go.add(tube([tuple(q+R@V(-r*.92,-.030,.022)),tuple(q+R@V(-r*.5,-.100,.045)),tuple(q+R@V(0,-.118,.052)),tuple(q+R@V(r*.5,-.100,.045)),tuple(q+R@V(r*.92,-.030,.022))],[.016,.020,.022,.020,.016],11),'f'+'LR'[sd<0],.004)
# Schabracke, hinten eingerissen
tu=T('schabracke','#3458c4',.0115,4200,False,.72,src='#3f6ad0',tau=.04)
def decke(p):
    x=p[...,0]; y=p[...,1]; z_=p[...,2]; zc=np.interp(z_,[-.9,-.6,-.2,.2],[1.20,1.20,1.17,1.20]); rx=np.interp(z_,[-.9,-.6,-.2,.2],[.43,.455,.415,.455]); ry=np.interp(z_,[-.9,-.6,-.2,.2],[.40,.425,.385,.43]); sch=np.clip((1.0-y)/.35,0,1); d=(np.hypot(x/(rx+.07*sch),np.where(y>zc,(y-zc)/ry,0))-1)*.38
    saum=.700+.045*np.abs(((z_*6)%1)-.5)*2+.10*np.clip((np.abs(z_+.30)<.05)*1.,0,1); return smax(np.abs(d)-.015,np.maximum(np.maximum(saum-y,z_-.140),-.900-z_),.012)
tu.add(custom(decke,(0,1.15,-.38),.85),'body',0)
for sd in (1,-1): go.add(tube([(sd*.445,.760,-.860),(sd*.480,.755,-.620),(sd*.465,.755,-.380),(sd*.470,.755,-.100),(sd*.500,.765,.120)],[.020]*5,12),'body',.004); go.add(ell((sd*.475,.690,-.620),(.030,.045,.030)),'body',0).add(ell((sd*.465,.690,-.120),(.030,.045,.030)),'body',0)
go.add(tube([(0,1.640,.140),(.330,1.540,.140),(.480,1.250,.140),(.510,.900,.140),(.495,.765,.130)],[.022]*5,14),'body',0).add(tube([(0,1.640,.140),(-.330,1.540,.140),(-.480,1.250,.140),(-.510,.900,.140),(-.495,.765,.130)],[.022]*5,14),'body',0)
# ---------- Schwingen ----------
ARM=[(.380,1.660,.150),(.800,2.020,.140),(1.250,2.340,.060),(1.700,2.620,-.060),(2.050,2.840,-.180)]; AC=curve(ARM,50); w1=T('schwinge','#e8c48a',.0130,8500,False,.55,src='#d8a04a',tau=.05)
for sd in (1,-1):
    b_='wing'+'LR'[sd<0]; m=lambda q:(sd*q[0],q[1],q[2]); nb=nz(V(-.55,.80,.25)); k.add(tube([m(q) for q in ARM],[.170,.115,.090,.070,.035],14),b_,.03)
    for i in range(8): t=i/7; q=AC[int(28+21*t)]; an=.95-.62*t; o=V(np.sin(pi/2-an)*.92,.60+.20*t,-np.sin(an)*1.05); w1.add(feder(m(q),m(o),m(nb),1.10+.16*np.sin(t*2.6),.135-.02*t,.18,.05),b_,0); ju.add(tube([m(V(*q)+nz(o)*.22+nb*.040),m(V(*q)+nz(o)*.55+nb*.050),m(V(*q)+nz(o)*.86+nb*.030)],[.014,.013,.004],7),b_,0) if i%2==0 else None
    for i in range(9): t=i/8; q=AC[int(3+27*t)]; o=V(-.02+.42*t,-.42+.62*t,-1); w1.add(feder(m(q),m(o),m(nb),.96+.10*t,.145,.18,.06),b_,0)
    for i in range(12): t=i/11; q=V(*AC[int(3+42*t)])+nb*.095; o=V(.04+.55*t,-.34+.75*t,-1); (fb if i%3==1 else fw).add(feder(m(q),m(o),m(nb),.62-.10*t,.112-.02*t,.20,.06),b_,0)
    for i in range(11): t=i/10; q=V(*AC[int(3+43*t)])+nb*.150+V(0,0,.07); o=V(.10+.5*t,-.25+.7*t,-1); (fw if i%3 else fb).add(feder(m(q),m(o),m(nb),.36-.06*t,.090-.018*t,.24,.07),b_,0)
    for i in range(13): t=i/12; q=V(*AC[int(3+43*t)])-nb*.01+V(.02,-.01,.085-.035*t); (fw if i%3 else fb).add(feder(m(q),m((.75,.55,-.12)),m((.1,-.05,1)),.36-.10*t,.092-.03*t,.26,.10),b_,0) # Federsaum an der Vorderkante
    go.add(reif(m(AC[18]),nz(V(sd*.8,.6,-.1)),.155,.030),b_,0)
# ---------- Blitzquaste ----------
for i in range(7): a=i*2*pi/7; o=V(.45*np.cos(a),.35*np.sin(a)+.18,-1); (fb if i%2 else fw).add(feder((0,1.285,-1.790),tuple(o),(np.cos(a),np.sin(a),.2),.40,.085,.34,.10),'tail2',.01)
Q=[(0,1.300,-1.900),(.06,1.420,-2.060),(-.03,1.440,-2.110),(.05,1.580,-2.300)]; [ju.add(cap(a_,b_,r,r*.7),'tail2',.005) for a_,b_,r in zip(Q,Q[1:],(.034,.028,.022))]; go.add(reif((0,1.262,-1.700),nz(V(0,.25,-1)),.064,.022),'tail2',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); ax=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='fell': c=lay(c,(1-q)*.35,(.78,.60,.58)); c=lay(c,np.clip((.45-y)/.4,0,1)*.40,(.80,.62,.58)); c=lay(c,q*.25,(1.12,1.12,1.0))
    elif n=='kopf': c=lay(c,blob(p,tuple(E),(.17,.13,.15))*.75,(.26,.42,.86)); c=lay(c,blob(p,(.34,1.93,1.18),(.07,.20,.14))*.75,(.28,.45,.90)); c=lay(c,(1-q)*.25,(.82,.80,.92)); k_=np.exp(-((np.abs(p[:,0:1]+.17)-.0)/.035)**2)*(z_>1.38)*(y>1.84)*(y<2.26); c=lay(c,k_*.5,(.95,.55,.55))
    elif n=='feder_hell': c=lay(c,(1-q)*.35,(.78,.80,.98)); c=lay(c,np.clip((ax-1.2)/1.,0,1)*.35,(.80,.88,1.05))
    elif n=='schwinge': t=np.clip((ax*.55-z_*.75-1.12)/.45,0,1); c=c*(1-t)+np.array([.16,.30,.74])*t; c=lay(c,(1-q)*.25,(.72,.68,.85))
    elif n=='feder_blau': c=lay(c,q*.3,(1.3,1.3,1.15))
    elif n=='schabracke': b_=np.clip(np.cos(z_*26)*6-4.6,0,1)*(y>.86)*(y<1.5); c=lay(c,b_,(2.,1.9,1.2)); c=lay(c,np.clip((.95-y)/.25,0,1)*.45,(.55,.50,.72))
    elif n=='schnabel': c=lay(c,(1-q)*.35,(.85,.62,.5)); c=lay(c,np.clip((z_-1.70)/.12,0,1)*.45,(.62,.42,.42))
    return c
auge=lambda p:augen(p,E,ER,'#ffb81c',(.24,-.08,1),.20,'#fffbe8')
OFFEN={'fell','kopf','feder_hell','feder_blau','schwinge','stahl'}
STOFF=dict(fell='haar',adlerbein='schuppen',krallen='horn',kopf='haar',feder_hell='haar',feder_blau='haar',schwinge='haar',schnabel='horn',schnabel_u='horn',mund='haut',zunge='haut',gold='gold',stahl='eisen',sturmstein='glut',schabracke='stoff')
DICHTE=dict(auge=1.7,mund=.4,zunge=.5)
wichtig=lambda p:(p[:,1]>1.66)&(p[:,1]<2.32)&(np.abs(p[:,0])<.36)&(p[:,2]>1.14)
SCHATTEN=(.18,.14,.34)
