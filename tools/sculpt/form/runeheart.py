# Runeheart (letzter Boss): das Runenherz, aus dem alle Türme wachsen. Kristallherz mit Gesicht in einem Käfig aus Dornenrippen, goldene Krone aus Turmspitzen, schwebender Runenring, sechs Wurzelarme mit Saugnäpfen
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); HC=V(0,2.170,0)
# ---------- Herz ----------
hz=T('herz','#ff3d94',.0125,14000,False,.16,.05,.35,src='#ff3a9a',tau=.02)
def herzf(p,g=1.):
    q=(p-HC)/g; x=np.sqrt(q[...,0]**2+.0016); y=q[...,1]; z_=q[...,2]; t=np.clip((y+.95)/1.75,0,1)
    k=np.sqrt(((x-.37)/.515)**2+((y-.29)/.500)**2+(z_/.470)**2)-1; u=V(0,-.920,0); o=V(.640,.170,0); # zwei Kuppen, unten spitz
    ax=V(.37,.29,0); bx=V(0,-.93,.0); d=bx-ax; h=np.clip(((x-ax[0])*d[0]+(y-ax[1])*d[1])/(d@d),0,1); r=.490*(1-h)**.72+.030; m=np.sqrt((x-ax[0]-d[0]*h)**2+(y-ax[1]-d[1]*h)**2+(z_*1.08)**2)-r; return smin(k*.48,m*.85,.10)*g
def facette(p): # Kristallschliff: Herz minus viele flache Schnitte
    d=herzf(p); q=p-HC; a=np.arctan2(q[...,0],q[...,2]); y=q[...,1]; w=(np.abs(((a*2.2+y*.9)%1)-.5)+np.abs(((a*1.4-y*1.9)%1)-.5)); return d-.018*w
hz.add(custom(facette,tuple(HC-V(0,.02,0)),1.22),'core')
def front(x,y,dz=0): # z auf der Vorderseite des Herzens
    z_=np.linspace(0,.9,181); P=np.stack([np.full(181,x),np.full(181,y),z_],-1).astype(F); d=facette(P); i=np.argmax(d>0); return float(z_[i])+dz
# ---------- Gesicht ----------
E=V(.300,2.415,0); E[2]=front(.300,2.415)-.030; ER=.135
di=T('lider','#a81c74',.0080,4200,False,.3,src='#8a1a6a',tau=.02); au=T('augen','#fff2b0',.0062,1800,False,.05,0,.7,src='#5af0ff'); ir=T('iris','#3ee6ff',.0060,700,False,.06,0,.9,src='#5af0ff'); pu=T('pupille','#1c0a2c',.0055,500,False,.08,src='#1a0828')
for sd in (1,-1):
    e=E*V(sd,1,1); o=nz(V(sd*.30,.05,1)); hz.cut(ell(tuple(e+o*.05),(.165,.135,.150)),.02); au.add(ell(tuple(e),ER),'head'); ir.add(ell(tuple(e+V(-.022*sd,-.016,0)+nz(V(sd*.10,0,1))*(ER-.030)),(.070,.072,.036)),'head',0); pu.add(ell(tuple(e+V(-.022*sd,-.016,0)+nz(V(sd*.10,0,1))*(ER-.002)),(.022,.050,.014)),'head',0)
    di.add(lid(e,ER,1,.018,(-.60*sd,1,-.02),.030),'head',0).add(lid(e,ER,0,.060,None,.026),'head',.01)
go=T('gold','#f4b332',.0095,15000,False,.18,1,src='#ffd23a',tau=.015)
for sd in (1,-1): go.add(tube([(sd*x,y,front(x,y,.030)) for x,y in ((.060,2.400),(.190,2.540),(.360,2.640),(.540,2.760))],[.030,.066,.060,.008],14,((0,-.3,1),.75)),'head',0)
mu=T('mund','#3a0830',.0085,1300,False,.35,src='#2a0828'); MP=[(-.360,2.120),(-.200,2.010),(0,1.965),(.200,2.010),(.360,2.120)]; hz.cut(tube([(x,y,front(x,y,.02)) for x,y in MP],[.020,.105,.135,.105,.020],18),.02); mu.add(tube([(x,y,front(x,y,-.085)) for x,y in MP],[.020,.100,.130,.100,.020],18),'head',0)
di.add(tube([(x,y+.010+.115*(1-(x/.38)**2),front(x,y+.12,.006)) for x,y in ((-.390,2.125),(-.300,2.070),(-.15,1.990),(0,1.975),(.15,1.990),(.300,2.070),(.390,2.125))],[.020,.034,.036,.036,.036,.034,.020],20),'head',0)
z=T('zahn','#fff6de',.0078,2600,False,.16,src='#fff6e0')
for x,L in ((-.260,.10),(-.165,.16),(-.060,.11),(.060,.11),(.165,.16),(.260,.10)):
    y=1.965+.155*(x/.36)**2; yo=y+.110*(1-(abs(x)/.38)**2)+.012; zf=front(x,y,.000); z.add(tube([(x,yo,zf-.02),(x*.98,yo-L*.55,zf+.022),(x*.96,yo-L,zf+.010)],[.044,.034,.005],7),'head',0)
for x,L in ((-.115,.095),(0,.080),(.115,.095),(.215,.075),(-.215,.075)): y=1.965+.155*(x/.36)**2; yu=y-.112*(1-(abs(x)/.38)**2)-.010; zf=front(x,y,-.015); z.add(tube([(x,yu,zf-.02),(x,yu+L*.6,zf+.014),(x,yu+L,zf+.004)],[.036,.028,.005],6),'head',0)
# Runenlicht im Herzen: Stirnrune und Adern
ru=T('rune','#9df8ff',.0080,5200,False,.1,0,1,src='#5af0ff')
for P in ([(0,2.440),(0,2.290)],[(0,2.440),(.075,2.385),(0,2.345)]): ru.add(tube([(x,y+.02,front(x,y+.02,.004)) for x,y in P],[.019]*len(P),len(P)*6),'core',0)
ad=T('adern','#ffb0ec',.0085,3200,False,.1,0,.9,src='#ffb0f0')
for P in ([(.560,2.280),(.660,2.180),(.620,2.060),(.690,1.960)],[(.380,1.830),(.300,1.730),(.330,1.640),(.220,1.540)],[(-.580,2.320),(-.700,2.220),(-.640,2.120)],[(-.420,1.830),(-.300,1.760),(-.310,1.640),(-.160,1.560),(-.140,1.450)],[(.060,1.700),(.030,1.580),(.070,1.470)]): ad.add(tube([(x,y,front(x,y,.002)) for x,y in P],[.016]+[.020]*(len(P)-2)+[.005],len(P)*5),'core',0)
# ---------- Wurzelgeweih oben ----------
ro=T('wurzel','#5a2f92',.0130,15000,False,.55,src='#4a1a78',tau=.04)
for P,r in (([(.240,2.700,-.10),(.400,3.020,-.14),(.720,3.220,-.12),(.980,3.520,-.02)],.150),([(-.240,2.700,-.10),(-.340,3.060,-.16),(-.640,3.300,-.14),(-.780,3.640,-.02)],.160),([(.020,2.640,-.22),(.050,3.020,-.34),(-.040,3.300,-.40),(.060,3.560,-.36)],.120),
    ([(.420,3.040,-.14),(.420,3.260,-.12),(.540,3.480,-.06)],.075),([(.740,3.235,-.12),(.940,3.240,-.08),(1.120,3.320,-.02)],.065),([(-.370,3.100,-.16),(-.310,3.300,-.12),(-.380,3.500,-.06)],.080),([(-.660,3.320,-.14),(-.880,3.360,-.10),(-1.040,3.480,-.04)],.065)):
    ro.add(tube(P,[r,r*.80]+([r*.50] if len(P)>3 else [])+[.007],15,None,.12,5,(0,0,1),2),'body',.045)
# ---------- Dornenkäfig ----------
for i in range(7):
    a=(-1.95,-1.30,-.70,pi,.70,1.30,1.95)[i]; d=V(np.sin(a),0,np.cos(a)); d=V(np.sin(a)*1.,0,-abs(np.cos(a)) if i!=3 else -1.)
    vorn=V(d[0]*.55,0,.62) if i in(1,5) else V(d[0]*.9,0,.28 if i in (0,6) else -.3)
    P=[(d[0]*.20,1.080,d[2]*.10),(d[0]*.780+.0,1.420,d[2]*.52),(d[0]*1.130,2.020,d[2]*.66),(d[0]*1.120,2.620,d[2]*.60),(d[0]*.860,3.020,d[2]*.44)]
    ro.add(tube(P,[.110,.135,.120,.085,.008],20,None,.10,6),'body',.05)
    for j,t in enumerate((.30,.50,.70)):
        C=curve(P,21); q=C[int(t*20)]; o=nz(V(q[0],.25*(j-1),q[2])); ro.add(tube([tuple(q),tuple(q+o*.17),tuple(q+o*.34+V(0,.07,0))],[.075,.050,.005],7),'body',.03)
ro.add(ell((0,1.130,-.02),(.270,.200,.250)),'body',.08).add(tube([(0,1.10,0),(.03,.920,.02),(-.02,.700,.05)],[.20,.12,.010],8,None,.10,5),'body',.05)
# zwei Klammern greifen vorn ins Herz
for sd in (1,-1):
    P=[(sd*.250,1.200,-.10),(sd*.720,1.400,.120),(sd*.800,1.760,.330),(sd*.560,1.850,front(.560,1.850,.050))]; ro.add(tube(P,[.100,.105,.085,.010],16,None,.10,6),'body',.04)
# ---------- Krone aus Turmspitzen ----------
KP=[hz.auf((np.sin(a)*.64,2.730,np.cos(a)*.44),.020) for a in np.linspace(0,2*pi,41)]
go.add(tube([tuple(q) for q,_ in KP],[.062]*41,70),'body',0)
for i,a in enumerate((-1.30,-.68,0,.68,1.30)):
    c,g=hz.auf((np.sin(a)*.64,2.730,np.cos(a)*.44),.030); o=nz(V(np.sin(a)*.30,1,.16)); L=(.34,.44,.60,.44,.34)[i]; f_=nz(g-o*(g@o)); go.add(cap(tuple(c),tuple(c+o*L*.55),.088,.080),'body',.015).add(zyl(tuple(c+o*L*.58),tuple(o),.108,.108,.030),'body',.006).add(tube([tuple(c+o*L*.62),tuple(c+o*L*.80),tuple(c+o*L*1.12)],[.100,.062,.004],7),'body',.004); ru.add(ell(tuple(c+o*L*.34+f_*.076),(.026,.046,.022)),'body',0)
# ---------- Runenring ----------
RC=V(0,1.560,0); RN=nz(V(.10,1,-.06)); u=nz(np.cross(RN,V(0,0,1))); v=np.cross(u,RN); v=v if v[2]>0 else -v; rp=lambda a,r,h=0:RC+u*np.sin(a)*r+v*np.cos(a)*r+RN*h
def band(p): q=p-RC; h=q@RN; l=ln(q-h[...,None]*RN); return smax(np.abs(l-1.800)-.030,np.abs(h)-.095,.014)
go.add(custom(band,tuple(RC),1.95),'ring',0)
for h in (-.095,.095): go.add(reif(tuple(RC+RN*h),tuple(RN),1.800,.036),'ring',.006)
KX=T('kristall','#54e6ff',.0100,3600,False,.06,.1,.65,src='#5af0ff')
def kristall(q,o,L,w):
    q=V(*q); o=nz(V(*o)); a=nz(np.cross(o,V(.3,.2,1))); b_=np.cross(o,a)
    def f(p):
        d=p-q; h=np.abs(d@o); r=np.full(h.shape,-9.,F)
        for i in range(6): t=i*pi/3; r=np.maximum(r,d@(a*np.cos(t)+b_*np.sin(t)))
        return np.maximum(r-w,(r-(L-h)*w/(L*.55))*.8)
    return custom(f,tuple(q),L+w)
for i in range(10):
    a=i*pi/5; q=rp(a,1.845); KX.add(kristall(tuple(q),tuple(RN),.300 if i%2 else .215,.085),'ring',0); d=nz(q-RC)
    a2=a+pi/10; c=rp(a2,1.842); t_=nz(np.cross(RN,nz(c-RC))) # Runen auf dem Band
    for A_,B_ in ([((-.04,-.05),(0,.05)),((0,.05),(.04,-.05))],[((0,-.055),(0,.055)),((0,.055),(.045,.015))],[((-.04,.05),(.04,-.05)),((-.04,-.05),(.04,.05))])[i%3]: ru.add(cap(tuple(c+t_*A_[0]+RN*A_[1]),tuple(c+t_*B_[0]+RN*B_[1]),.0135),'ring',0)
# ---------- Wurzelarme ----------
cu=T('napf','#ff74d4',.0095,5600,False,.3,0,.3,src='#ff5ad8')
AR=[(.35,.606),(.70,0),(.35,-.606),(-.35,-.606),(-.70,0),(-.35,.606)]
for i,(x,z_) in enumerate(AR):
    d=nz(V(x,0,z_)); t_=V(-d[2],0,d[0]); J0=V(x,1.700,z_); J1=V(x*1.271,1.073,z_*1.271); J2=V(x*1.543,.446,z_*1.543); J3=J2+d*.34+V(0,-.46,0); sw=.05*(-1)**i
    ro.add(tube([tuple(J0*V(.5,1,.5)+V(0,-.22,0)),tuple(J0+d*.03),tuple((J0+J1)/2+d*.05+t_*sw),tuple(J1)],[.130,.165,.140,.118],12,None,.09,7),'t%d'%i,.0).add(tube([tuple(J1+(J0-J1)*.12),tuple(J1),tuple((J1+J2)/2+d*.03-t_*sw),tuple(J2)],[.118,.122,.102,.082],12,None,.09,7),'t%db'%i,.03).add(tube([tuple(J2+(J1-J2)*.12),tuple(J2),tuple((J2+J3)/2-d*.03+V(0,-.06,0)),tuple(J3),tuple(J3+d*.13+V(0,.07,0))],[.084,.086,.066,.040,.006],15,None,.09,7),'t%dc'%i,.03)
    for bo,A_,B_,r in (('',J0,J1,.140),('b',J1,J2,.104),('c',J2,J3,.066)): # Näpfe innen, Dorn außen
        for k in range(3): q=A_+(B_-A_)*(.22+.30*k); ax=nz(B_-A_); n=-(d-ax*(d@ax)); n=nz(n); cu.add(reif(tuple(q+n*r*.90),tuple(n),r*.36,r*.15),'t%d%s'%(i,bo),0).add(ell(tuple(q+n*r*.86),(r*.24,)*3),'t%d%s'%(i,bo),0)
        q=A_+(B_-A_)*.42; ax=nz(B_-A_); n=nz(d-ax*(d@ax)); ro.add(tube([tuple(q+n*r*.6),tuple(q+n*r*1.6),tuple(q+n*r*2.4+V(0,.05,0))],[r*.48,r*.32,.005],6),'t%d%s'%(i,bo),.02)
    go.add(reif(tuple(J1+V(0,.06,0)-d*.02),tuple(nz(J1-J0)),.126,.034),'t%db'%i,0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]; r_=ln(p-np.array(HC,float))[:,None]
    if n=='herz':
        c=lay(c,(1-q)*.45,(.72,.45,1.15)); c=lay(c,np.clip((q-.6)*2.2,0,1)*.45,(1.05,1.9,1.25)); f=(np.sin((no@np.array([9.,7.,8.]))[:,None]*2)*.5+.5)*.28; c=lay(c,f,(1.05,1.7,1.25)); c=lay(c,np.clip((1.75-y)/.6,0,1)*.45,(.70,.50,1.35))
        c=lay(c,(blob(p,tuple(E),(.21,.18,.2))+blob(p,tuple(E*V(-1,1,1)),(.21,.18,.2)))*.5,(.62,.40,.85))
    elif n=='wurzel': c=lay(c,(1-q)*.35,(.60,.55,.85)); c=lay(c,q*.30,(1.3,1.25,1.3)); g=np.clip(1.55-r_/.85,0,1)*.40*(y>1.1); c=c*(1-g)+np.array([.95,.25,.70])*g; c=lay(c,np.clip((.8-y)/.8,0,1)*.5,(1.5,.8,1.5))
    elif n=='gold': c=lay(c,(1-q)*.3,(.80,.58,.62))
    elif n=='kristall': c=lay(c,(np.sin((no@np.array([5.,7.,3.]))[:,None]*2)*.5+.5)*.35,(1.5,1.1,1.0))
    return c
OFFEN={'herz','wurzel','gold','lider'}
STOFF=dict(herz='glatt',lider='haut',augen='glut',iris='glut',pupille='glatt',gold='gold',mund='haut',zahn='horn',rune='glut',adern='glut',wurzel='holz',kristall='glut',napf='haut')
DICHTE=dict()
wichtig=lambda p:(p[:,1]>1.75)&(p[:,1]<2.72)&(np.abs(p[:,0])<.55)&(p[:,2]>.25)&(p[:,2]<1.0)
SCHATTEN=(.20,.05,.26)
