# Hiss, die Kobra-Totenbeschwörerin: aufgerollter Schlangenleib, gespreizte Haube mit Augenflecken, Goldkrone, Seelenfeuer in den Händen (4 m davor)
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); nz=lambda a:a/ln(a); H=V(.679,.696,0); hd=lambda u,n=0,z=0:tuple(H+U*u+N*n+V(0,0,z))
HC=V(0,1.515,.080); E=V(.128,1.560,.222); ER=.068
# ---------- Schlangenleib ----------
c=T('leib','#46438a',.0066,6200,False,.40,src='#3c3a6a',tau=.030)
TH=np.linspace(-.95,-.95+2*np.pi*1.82,40); Q=(TH-TH[0])/(TH[-1]-TH[0]); RR=.375-.215*Q**1.25; YY=.150+.265*Q**1.6
PV=(.42,.14,-.20); WI=[PV,(.395,.147,-.10)]+[(float(RR[i]*np.sin(1.6-TH[i]+TH[0])),float(YY[i]),float(RR[i]*np.cos(1.6-TH[i]+TH[0]))) for i in range(40)] # beginnt am Schwanzgelenk
c.add(tube(WI[::3]+[WI[-1],(.02,.47,-.06),(0,.58,-.03)],list(np.interp(np.linspace(0,1,len(WI[::3])+3),[0,.08,.25,.6,1],[.112,.138,.152,.142,.136])),60),'coil',.02)
sw=T('schwanz','#46438a',.0062,1100,False,.40,src='#3c3a6a',tau=.030); sw.add(tube([(.405,.143,-.150),PV,(.480,.143,-.280),(.560,.150,-.330)],[.104,.108,.102,.088],12),'tl')
sw.add(tube([(.560,.150,-.330),(.650,.215,-.370),(.700,.330,-.370),(.735,.450,-.350)],[.088,.080,.062,.044],12),'tl2',.03)
s=T('haut','#46438a',.0056,6800,True,.40,src='#3c3a6a',tau=.024)
s.add(cap((0,.500,-.040),(0,.620,-.030),.150,.150),'hip').add(tube([(0,.560,-.035),(0,.760,-.020),(0,.960,-.020),(0,1.150,-.020),(0,1.300,.0),(0,1.440,.030)],[.148,.142,.160,.125,.112,.112],16),'body',.05)
s.add(ell((.170,1.000,-.015),(.120,.092,.100),rot(0,0,-.3)),'body',.06).add(cap((.24,1.010,0),(.460,.853,0),.074,.056),'arm*',.04).add(cap((.460,.853,0),(.630,.731,0),.060,.050),'fore*',.03)
kl=T('kralle','#8dff4e',.0040,900,True,.22,0,.3,src='#8aff4a'); klaue(s,kl,tuple(H),U,N,.60)
# Kopf: breit und flach, kräftige Backen
s.add(ell(tuple(HC),(.215,.155,.190)),'head',.04).add(ell((.098,1.475,.175),(.108,.082,.150)),'head',.05).add(tube([(0,1.535,.200),(0,1.502,.330),(0,1.482,.415)],[.120,.108,.074],10,((0,1,0),.72)),'head',.05)
s.add(tube([(.035,1.585,.300),(.105,1.625,.275),(.185,1.655,.205),(.235,1.670,.110)],[.026,.042,.036,.006],11),'head',.02) # Brauenschild
s.cut(ell(tuple(E+V(.008,-.002,.046)),(.076,.066,.060)),.016).add(lid(E,ER,1,.018,(-.34,1,-.02)),'head',.008).add(lid(E,ER,0,.040),'head',.010)
s.cut(ell((.046,1.505,.452),(.016,.012,.022),rot(0,.3,.4)),.008)
s.cut(tube([(0,1.418,.480),(.070,1.416,.400),(.130,1.420,.280),(.185,1.450,.150)],[.022,.024,.022,.006],14),.010).cut(tube([(0,1.416,.400),(.060,1.416,.340),(.110,1.420,.240)],[.024,.024,.020],12),.010)
k_=T('kiefer','#c4ee92',.0054,800,True,.42,src='#b8e68a'); k_.add(tube([(0,1.382,.395),(.062,1.380,.345),(.118,1.392,.230),(.160,1.420,.110)],[.040,.042,.042,.030],12),'head').add(ell((0,1.378,.290),(.105,.034,.120)),'head',.03)
T('mund','#4a0e2a',.0055,300,True,.45,src='#3a0a20').add(ell((0,1.420,.270),(.125,.034,.165)),'head')
z=T('zahn','#fff6e0',.0038,700,True,.20,src='#fff4dc'); z.add(tube([(.078,1.442,.412),(.083,1.372,.446),(.078,1.300,.440),(.070,1.245,.412)],[.024,.022,.015,.002],12),'head').add(tube([(.108,1.438,.345),(.111,1.400,.358),(.108,1.372,.350)],[.014,.012,.002],7),'head')
zu=T('zunge','#ff3a72',.0036,500,True,.28,src='#ff3a6a'); zu.add(tube([(0,1.408,.380),(0,1.392,.480),(0,1.362,.560)],[.019,.016,.014],10,((0,1,0),.6)),'head').add(tube([(.002,1.364,.555),(.022,1.338,.605),(.044,1.336,.655),(.056,1.352,.690)],[.012,.010,.008,.002],9),'head',.006)
T('auge','#ffffff',.0026,700,True,.05).add(ell(tuple(E),ER),'head')
# ---------- Haube ----------
h=T('haube','#46438a',.0066,3200,True,.42,src='#3c3a6a',tau=.030); hi=T('haubeinnen','#2b2652',.0062,1500,True,.5,src='#2a2648',tau=.03)
ZH=lambda x,y:-.175+.55*np.maximum(0,np.abs(x)-.10)**2+.10*(y-1.25)
def blattform(p,g): x=np.abs(p[...,0]); y=p[...,1]; t=(y-1.265)/(.455*g); R=.455*g*np.sqrt(np.clip(1-t*t,0,1))*(1.+.13*t); return np.maximum((x-R)*.75,(np.abs(y-1.265)-.455*g))
h.add(custom(lambda p:smax(blattform(p,1.),np.abs(p[...,2]-ZH(p[...,0],p[...,1]))-.026,.030)*.85,(0,1.265,-.08),.56),'body',0)
for a in (.35,.75,1.15,1.55,1.95): x0,y0=.10*np.sin(a),1.24+.08*np.cos(a); x1,y1=.40*np.sin(a),1.265+.40*np.cos(a); P=[(x0+(x1-x0)*t,y0+(y1-y0)*t) for t in np.linspace(0,1,6)]; h.add(tube([(x,y,float(ZH(x,y))-.018) for x,y in P],[.036,.034,.030,.026,.020,.010],12),'body',.02)
hi.add(custom(lambda p:smax(blattform(p,.84),np.abs(p[...,2]-ZH(p[...,0],p[...,1])-.020)-.014,.010)*.85,(0,1.265,-.06),.50),'body',0)
m=T('fleck','#8dff4e',.0052,1300,True,.25,0,1,src='#8aff4a'); mp=T('fleckkern','#171430',.0052,500,True,.3,src='#14122a')
def auf(x,y,rx,ry,r0,t,dz): return custom(lambda p:smax(np.hypot((p[...,0]-x)/rx,(p[...,1]-y)/ry)*min(rx,ry)-min(rx,ry),smax(min(rx,ry)*r0-np.hypot((p[...,0]-x)/rx,(p[...,1]-y)/ry)*min(rx,ry),np.abs(p[...,2]-ZH(p[...,0],p[...,1])-dz)-t,.004),.004)*.8,(x,y,float(ZH(x,y))+dz),max(rx,ry)+.03)
m.add(auf(.268,1.290,.080,.128,.56,.010,.034),'body',0).add(auf(.190,1.085,.030,.048,0,.010,.034),'body',0).add(auf(.275,1.500,.026,.040,0,.010,.034),'body',0); mp.add(auf(.268,1.290,.030,.056,0,.011,.034),'body',0)
# ---------- Bauchschilde ----------
b=T('bauch','#c4ee92',.0056,2800,True,.42,src='#b8e68a',tau=.022)
for i in range(14): y=.535+i*.062; r=.118+.022*np.sin(min(1,i/9)*np.pi)-.030*min(1,max(0,(i-6)/3)); b.add(ell((0,y,.058-.0015*i),(r,.040,.112)),'hip' if y<.58 else 'body',.010)
# ---------- Gold ----------
g=T('gold','#ecc04e',.0054,5200,True,.24,1,src='#d9b04a',tau=.018)
g.add(reif((0,1.075,.022),nz(V(0,1,.24)),.186,.050,.62),'body',0)
for a in np.linspace(0,1.9,6): o=V(np.sin(a),0,np.cos(a)); g.add(tube([tuple(V(o[0]*.215,1.045-.05*np.cos(a)*.0-.045*o[2],o[2]*.215)),tuple(V(o[0]*.262,.985-.045*o[2],o[2]*.262)),tuple(V(o[0]*.258,.915-.045*o[2],o[2]*.262))],[.030,.032,.004],8,(tuple(o),.42)),'body',.006)
SA=nz(V(0,1,-.16)); g.add(reif((0,1.632,.070),SA,.176,.026,.75),'head',0)
for a,L in ((0,.235),(.52,.175),(1.04,.145),(1.60,.120),(2.2,.100)): o=V(np.sin(a),0,np.cos(a)); q=V(0,1.645,.060)+o*.184; q[1]+=.16*o[2]*.18*1.0; g.add(tube([tuple(q-V(0,.01,0)),tuple(q+V(0,L*.45,0)+o*L*.10),tuple(q+V(0,L,0)-o*L*.08)],[.032,.026,.003],9,(tuple(o),.5)),'head',.008)
for u,r in ((-.155,.066),(-.120,.070),(-.085,.067)): g.add(reif(hd(u),U,r,.017),'fore*',0)
gr=T('schwanzgold','#ecc04e',.0054,1000,False,.24,1,src='#d9b04a')
for q,o,r in (((.622,.190,-.358),(.62,.75,-.25),.082),((.672,.262,-.372),(.42,.95,-.02),.076),((.700,.335,-.370),(.28,1,.10),.064),((.728,.430,-.354),(.28,1,.15),.050)): gr.add(reif(q,nz(V(*o)),r,.019),'tl2',0)
gl=T('glut','#8dff4e',.0048,1500,False,.18,0,1,src='#8aff4a'); gl.add(tube([(.735,.445,-.350),(.762,.520,-.335),(.755,.590,-.330),(.790,.680,-.320)],[.030,.050,.036,.002],12),'tl2',0).add(ell((0,1.660,.246),(.030,.038,.020)),'head',0).add(ell((0,1.030,.210),(.040,.040,.026)),'body',0)
g.add(reif((0,1.030,.208),V(0,0,1),.046,.014),'body',.004)
# ---------- Totenkopf-Schultern ----------
k=T('knochen','#f1e7cb',.0052,2600,True,.55,src='#efe6cc',tau=.018); SC=V(.262,1.075,.030)
k.add(ell(tuple(SC),(.118,.100,.112)),'arm*',0).add(box(tuple(SC+V(.020,-.072,.070)),(.056,.032,.042),.022),'arm*',.03).cut(ell(tuple(SC+V(-.026,-.008,.102)),(.030,.032,.034)),.008).cut(ell(tuple(SC+V(.060,-.008,.092)),(.030,.032,.034),rot(0,.5)),.008).cut(ell(tuple(SC+V(.020,-.044,.116)),(.011,.015,.022)),.005)
for x in (-.010,.014,.038,.060): k.cut(box(tuple(SC+V(x,-.096,.108)),(.0035,.020,.020),.002),.003)
k.add(tube([tuple(SC+V(-.02,.080,-.01)),tuple(SC+V(-.03,.160,.0)),tuple(SC+V(.01,.235,-.01))],[.036,.027,.002],10),'arm*',.012).add(tube([tuple(SC+V(.070,.060,-.01)),tuple(SC+V(.130,.120,.0)),tuple(SC+V(.190,.150,-.01))],[.034,.025,.002],10),'arm*',.012)
ke=T('kernaugen','#8dff4e',.0040,400,True,.2,0,1,src='#8aff4a'); ke.add(ell(tuple(SC+V(-.026,-.008,.088)),(.017,.019,.014)),'arm*',0).add(ell(tuple(SC+V(.058,-.008,.080)),(.017,.019,.014)),'arm*',0)
# ---------- Seelenfeuer ----------
sf=T('seele','#9dff62',.0050,2600,False,.15,0,1,src='#8aff4a'); sd_=T('seeleschale','#ecc04e',.0050,900,False,.3,1,src='#d9b04a')
for sd,bn in ((1,'off'),(-1,'wep')):
    O_=V(.775*sd,.625,4.140); sf.add(ell(tuple(O_),(.076,.076,.076)),bn)
    for i in range(5): a=i*1.2566; o=V(np.cos(a),np.sin(a),0); sf.add(tube([tuple(O_+o*.040),tuple(O_+o*.088+V(0,0,.070)),tuple(O_+V(np.cos(a+.5),np.sin(a+.5),0)*.062+V(0,0,.150)),tuple(O_+V(np.cos(a+1),np.sin(a+1),0)*.030+V(0,0,.215+.05*(i%2)))],[.030,.030,.019,.002],11),bn,.014)
    for i in range(4): a=i*1.5708+.4; o=V(np.cos(a),np.sin(a),0); sd_.add(tube([tuple(O_+o*.028-V(0,0,.092)),tuple(O_+o*.086-V(0,0,.050)),tuple(O_+o*.090+V(0,0,.020))],[.014,.014,.003],8),bn,.006)
    sd_.add(reif(tuple(O_-V(0,0,.088)),V(0,0,1),.034,.014),bn,.006)
# ---------- Bemalung ----------
ry=np.array([[q[0],q[1],q[2]] for q in curve(WI[::3],200)])
def mal(n,p,no,c_,skin=''):
    c=c_; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); y=p[:,1:2]
    if n in('leib','haut','haube','schwanz'): c=lay(c,q*.45,(1.50,1.42,1.30)); c=lay(c,(1-q)*.35,(.58,.50,.74))
    if n=='leib':
        d=p[:,None,:]-ry[None]; i=(d*d).sum(-1).argmin(1); o=p-ry[i]; o=o/(ln(o)[:,None]+1e-9); u=ry[i]*np.array([1,0,1]); u=u/(ln(u)[:,None]+1e-9); m=np.clip(((o*u).sum(-1)*.55-o[:,1]*.85-.52)/.10,0,1)[:,None]*(p[:,0:1]<.47); rip=.5+.5*np.sign(np.sin(i*.90))[:,None]
        c=c*(1-m)+np.array([.77,.93,.57])*(1-.20*rip)*m; t=np.clip((np.sin(i*.29)[:,None]-.55)/.2,0,1)*np.clip((o[:,1:2]-.35)/.2,0,1); c=lay(c,t*.75,(.45,.42,.55))
    if n=='haut': c=lay(c,blob(p,(.128,1.57,.235),(.10,.06,.07))*.55,(.45,.42,.55)); c=lay(c,np.clip((.55-np.abs(no[:,0:1]))/.3,0,1)*np.clip((y-1.56)/.05,0,1)*np.clip((.02-np.abs(np.abs(p[:,0:1])-.045))/.012,0,1)*.0,(1,1,1))
    elif n=='bauch': c=lay(c,(1-q)*.5,(.62,.78,.62))
    elif n=='knochen': c=lay(c,(1-q)*.45,(.72,.62,.62))
    elif n in('gold','schwanzgold'): c=lay(c,np.clip(-up,0,1)*.5,(.75,.50,.42)); c=lay(c,np.clip(up,0,1)*.35,(1.05,1.15,1.6))
    elif n=='seele': c=lay(c,np.clip((p[:,2:3]-4.20)/.15,0,1)*.7,(.55,.95,.9)); c=lay(c,np.clip((4.17-p[:,2:3])/.10,0,1)*.4,(1.5,1.0,1.6))
    return c
auge=lambda p:augen(p,E,ER,'#7dff3c',(-.06,-.02,1),.30,'#e6ff8a',1)
OFFEN={'haut','bauch','leib','schwanz'}
STOFF=dict(leib='schuppen',schwanz='schuppen',haut='schuppen',haube='schuppen',haubeinnen='haut',bauch='horn',kiefer='haut',gold='gold',schwanzgold='gold',seeleschale='gold',knochen='horn',zahn='horn',kralle='glatt',zunge='haut')
DICHTE=dict(auge=1.7,mund=.4,leib=.8,haube=.8,haubeinnen=.7,seele=.7)
wichtig=lambda p:(p[:,1]>1.36)&(p[:,1]<1.68)&(np.abs(p[:,0])<.24)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.16,.08,.36)
