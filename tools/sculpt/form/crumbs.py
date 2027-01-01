# Crumbs (Zwischenboss Zuckerturm): grimmiger Lebkuchenritter. Dicker gebissener Keks, Marmeladenherz hinter Rissen, Zuckerguss-Nähte, Gummidrops als Schulterpanzer, geschmolzene Gusskapuze, Zuckerstangenkeule
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); nz=lambda a:a/ln(a); H=V(1.313,1.061,0); E=V(.185,2.045,.335); ER=.088; hd=lambda u,n=0,z=0:tuple(H+U*u+N*n+V(0,0,z)); rk=lambda a,b,r0,r1:tube([a,tuple((V(*a)+V(*b))/2),b],[r0,(r0+r1)/2,r1],7,((0,0,1),.86))
# ---------- Keks: weiche, dicke Platten ----------
s=T('haut','#b5692f',.0105,9500,True,.68,src='#b8682c',tau=.035)
s.add(box((0,1.330,0),(.500,.400,.270),.20,None,.10),'body').add(ell((0,1.160,.140),(.400,.330,.240)),'body',.10).add(box((0,.760,0),(.400,.170,.250),.13),'hip',.10)
s.add(rk((.480,1.560,0),(.990,1.294,0),.240,.205),'arm*',.08).add(rk((.990,1.294,0),(1.200,1.142,0),.200,.190),'fore*',.05); faust(s,None,tuple(H),U,N,1.30)
s.add(rk((.290,.700,0),(.346,.400,0),.235,.215),'leg*',.07).add(rk((.346,.390,0),(.352,.190,.02),.205,.200),'shin*',.05).add(ell((.356,.120,.120),(.215,.125,.290)),'shin*',.06)
s.add(cap((0,1.62,0),(0,1.84,.02),.230,.240),'body',.06)
s.add(box((0,2.060,.030),(.420,.330,.270),.24,None,.10),'head',.05).add(ell((.235,1.930,.190),(.170,.150,.130)),'head',.06).add(ell((0,2.000,.310),(.085,.065,.080)),'head',.035)
s.add(tube([(.040,2.135,.330),(.150,2.160,.350),(.300,2.215,.290)],[.040,.060,.030],9),'head',.03).cut(ell(tuple(E+V(0,0,.050)),(.095,.088,.080)),.018).add(lid(E,ER,1,.018,(-.48,1,-.02),.022),'head',.007).add(lid(E,ER,0,.050,None,.020),'head',.007)
s.cut(tube([(0,1.835,.300),(.110,1.845,.310),(.215,1.890,.270),(.265,1.950,.235)],[.052,.050,.040,.018],11),.014)
mu=T('mund','#4a1622',.0080,300,True,.5,src='#40240f'); mu.add(ell((0,1.855,.225),(.235,.055,.040)),'head',0)
T('auge','#fff3da',.0050,800,True,.05,0,.30,src='#ff3a5a').add(ell(tuple(E),ER),'head')
# ---------- Bissstellen und Risse (einseitig) ----------
def biss(c_,r,ax,L): # Reihe runder Zahnabdrücke
    c_=V(*c_); ax=nz(V(*ax)); n_=nz(np.cross(ax,V(0,0,1)))
    def f(p): q=p-c_; u=q@ax; v=q@n_; k=np.round(u/(r*1.15)); k=np.clip(k,-L,L); return np.hypot(u-k*r*1.15,v-abs(0)+.35*r*(k/max(L,1))**2)-r
    return custom(f,tuple(c_),r*(1.2*L+2))
KR=T('krume','#e6a860',.0110,2600,False,.8,src='#9c5825') # helle Krume an den Bruchkanten: schlanker Kern
KR.add(box((.300,2.050,.030),(.100,.250,.215),.09),'head').add(box((-.400,1.590,0),(.110,.150,.195),.07),'body')
K0=s; s2=custom(lambda p:-np.minimum(biss((.480,2.270,.03),.085,(.62,-.78,0),2)[0](p),biss((-.560,1.830,0),.090,(.80,.60,0),1)[0](p)),(0,1.9,0),.9)
_f=s.field
def feld(p,lo=None,vox=None): return smax(_f(p,lo,vox),s2[0](p),.010)
s.field=feld; s.sym=False
_o=[]
for o_ in s.o: # einseitige Bisse brauchen ein nicht gespiegeltes Gitter: jede Form faltet selbst
    op,pr,k,b_=o_
    if op=='g': _o.append((op,(lambda p,f=pr[0]:f(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1)),V(0,pr[1][1],pr[1][2]),pr[2]+abs(float(pr[1][0]))),k,b_))
    else: _o.append((op,(lambda p,f=pr[0]:f(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1)),V(0,pr[1][1],pr[1][2]),pr[2]+abs(float(pr[1][0]))),k,b_))
s.o=_o
for P_ in ([(.130,1.560,.300),(.060,1.470,.330),(.110,1.390,.345),(.040,1.300,.360)],[(-.130,1.500,.300),(-.050,1.420,.335),(-.120,1.330,.345)],[(.330,1.120,.230),(.270,1.030,.260),(.320,.950,.240)],[(-.300,2.330,.200),(-.240,2.250,.270),(-.290,2.190,.280)]): s.groove(tube(P_,[.001]*len(P_),9),.045,.018)
# ---------- Marmeladenherz ----------
gl=T('marmelade','#ff2340',.0085,2200,False,.10,0,.75,src='#ff4a7a')
def herz(c_,g,dz): c_=V(*c_); return custom(lambda p:(lambda x,y,z_:smin(cap((-.30,.18,0),(0,-.60,0),.42,.07)[0](np.stack([x,y,z_],-1)),cap((.30,.18,0),(0,-.60,0),.42,.07)[0](np.stack([x,y,z_],-1)),.07))((p[...,0]-c_[0])/g,(p[...,1]-c_[1])/g,(p[...,2]-c_[2])/dz)*min(g,dz)*.9,tuple(c_),g*1.1)
gl.add(herz((0,1.420,.325),.215,.20),'body',0).add(tube([(.030,1.310,.395),(.050,1.220,.405),(.045,1.140,.405)],[.040,.030,.040],8),'body',.02).add(tube([(-.075,1.350,.385),(-.085,1.270,.400)],[.034,.036],6),'body',.02)
g=T('guss','#fff6ea',.0090,8500,True,.32,src='#fff8f0',tau=.03)
HZ=[(0,1.478,.395),(.060,1.535,.390),(.135,1.530,.370),(.165,1.455,.365),(.110,1.355,.385),(0,1.255,.400)]; g.add(tube(HZ,[.024]*6,20),'body',0)
# Nähte aus Zuckerguss: Zickzack um Arme, Beine, Bauch
def zick(c_,ax,r0,r1,n_,h_,bo,w=.024,sq=.86):
    c_=V(*c_); ax=nz(V(*ax)); e2=V(0,0,1); e1=nz(np.cross(ax,e2)); P=[]
    for i in range(n_*2+1): a=i/(n_*2)*2*pi; P.append(tuple(c_+e1*np.cos(a)*r0+e2*np.sin(a)*r0*sq+ax*h_*(-1)**i))
    for a_,b_ in zip(P,P[1:]): g.add(cap(a_,b_,w),bo,.012)
zick((1.120,1.200,0),(.811,-.585,0),.208,.2,7,.040,'fore*'); zick((.352,.300,.005),(.05,-1,0),.216,.2,7,.036,'shin*')
for u in (-.205,-.055): g.add(custom(lambda p,u=u:(lambda q:np.sqrt((np.hypot(q@N,q[...,2]/.86)-.196)**2+(q@U-u)**2)-.024)(p-H),hd(u),.24),'fore*',0)
for i in range(3): x=.050+i*.090; y=1.120-.075*(i%2)
for i in range(5): x0,x1=i*.085,(i+1)*.085; y=lambda k:.985+.050*(-1)**k; zf=lambda x:.375-.9*x*x; g.add(cap((x0,y(i),zf(x0)),(x1,y(i+1),zf(x1)),.022),'body',.012)
g.add(tube([(.050,2.170,.395),(.160,2.205,.400),(.310,2.290,.330)],[.022,.042,.020],9),'head',.01) # Brauen
for i,(x,L) in enumerate(((.045,.062),(.125,.080),(.200,.052))): g.add(tube([(x,1.885+.10*x*x*6,.305-.25*x*x*3),(x,1.885-L+.1*x*x*6,.318-.25*x*x*3)],[.034,.006],5),'head',0) # Zähne aus Guss
for i,(x,L) in enumerate(((.085,.060),(.165,.056))): g.add(tube([(x,1.800+.6*x*x,.312-.75*x*x),(x,1.800+L+.6*x*x,.322-.75*x*x)],[.032,.005],5),'head',0)
# ---------- geschmolzene Gusskapuze ----------
kp=T('kapuze','#ff4f86',.0105,4800,False,.24,src='#ff4a7a',tau=.03)
kp.add(custom(lambda p:smax(smax(ln((p-V(0,2.210,-.02))/V(.470,.330,.345))*.33-.33,2.240+.05*np.sin(p[...,0]*13+1)+.03*np.sin(p[...,0]*29)-.16*np.clip(-p[...,2]*4,-.2,1)-p[...,1],.03),-.9-p[...,1],0),(0,2.24,-.02),.52),'head',0)
for x,zz,L,r in ((-.330,.190,.20,.052),(-.170,.300,.11,.046),(.045,.315,.08,.040),(.355,.140,.24,.054),(-.445,-.03,.30,.056),(.445,-.06,.20,.054),(.25,-.30,.34,.060),(-.10,-.335,.42,.064),(-.30,-.28,.26,.056)): kp.add(tube([(x*.93,2.330,zz*.93),(x*1.0,2.240,zz*1.04),(x*1.02,2.230-L*.7,zz*1.08),(x*1.01,2.220-L,zz*1.07)],[r*.9,r,r*.86,r*1.15],9),'head',.035)
kp.add(tube([(0,2.480,-.02),(.03,2.600,-.05),(.11,2.700,-.11),(.22,2.720,-.19)],[.150,.095,.056,.040],9),'head',.06)
GD=[T(f'drops{i}',c,.0105,t_,True,.12,src=s_) for i,(c,s_,t_) in enumerate((('#2fb6ff','#5ad0ff',2300),('#ffc52e','#ffd23a',1200),('#49d86a','#5ae08a',1200)))]
def drop(t_,c_,ax,r,h_,bo): # Gummidrop: Kuppel mit flachem Boden
    c_=V(*c_); ax=nz(V(*ax)); t_.add(custom(lambda p:(lambda q:(lambda y,l:smax(np.sqrt((l/r)**2+(np.maximum(y,0)/h_)**2)*r*.9-r*.9,-y-.02,.02))(q@ax,np.sqrt(np.maximum((q*q).sum(-1)-(q@ax)**2,0))))(p-c_),tuple(c_+ax*h_*.4),max(r,h_)*1.15),bo,0)
drop(GD[0],(.660,1.640,0),(.50,.86,0),.275,.300,'arm*'); g.add(reif((.655,1.632,0),nz(V(.50,.86,0)),.268,.040),'arm*',0)
for i in range(9): a=i*2*pi/9; ax=nz(V(.5,.86,0)); u1=nz(np.cross(ax,V(0,0,1))); d_=u1*np.cos(a)+V(0,0,1)*np.sin(a); q=V(.655,1.632,0)+d_*.272; g.add(tube([tuple(q),tuple(q-ax*(.07+.04*(i%3)))],[.042,.038],4),'arm*',.02)
for a,t_ in ((.0,1),(.62,2),(-.62,2)): drop(t_ and GD[t_],tuple(V(.660,1.640,0)+nz(V(.50+.5*np.cos(a)*.5,.86,np.sin(a)))*.270),tuple(nz(V(.50,.86,np.sin(a)))),.060,.085,'arm*')
for i,(x,y,zz) in enumerate(((0,2.520,.200),(-.19,2.455,.190),(.20,2.450,.170))): drop(GD[(1,2,0)[i]],(abs(x),y,zz),(abs(x)*1.2,1,.7),.070,.095,'head') if i!=1 else None
# ---------- Lakritzgürtel, Schurz aus Zuckerband ----------
lk=T('lakritz','#2c1a2a',.0090,3000,True,.22,src='#40240f',tau=.03)
for dy in (.045,-.045): lk.add(custom(lambda p,dy=dy:np.sqrt((smax(np.abs(p[...,0])-.425,np.abs(p[...,2])-.290,.24)+.0)**2+(p[...,1]-.790-dy)**2)-.052,(0,.79,0),.62),'hip',.01)
g.add(reif((0,.790,.345),V(0,0,1),.105,.036),'hip',0); gl.add(ell((0,.790,.345),(.085,.085,.060)),'hip',0)
bd=T('zuckerband','#ff6aa0',.0095,3200,False,.36,src='#ff4a7a')
for i in range(5): x=(i-2)*.150; L=.34-.05*abs(i-2); bd.add(tube([(x,.760,.315-.5*x*x),(x*1.06,.620,.375-.5*x*x),(x*1.10+.015*(-1)**i,.740-L,.350-.5*x*x)],[.066,.074,.066],10,((0,0,1),.24)),'hip',.0)
# ---------- Zuckerstangenkeule ----------
W=V(-1.313,1.061,0); DN=V(-.585,.811,0); DX=V(.811,.585,0); w=lambda a,b_,z_:tuple(W+DX*a+DN*b_+V(0,0,z_)); KP=[w(0,0,3.480),w(0,0,4.0),w(0,0,4.6),w(0,0,5.25),w(0,.06,5.62),w(0,.28,5.84),w(0,.52,5.74),w(0,.60,5.50)]; KR2=[.078,.080,.100,.125,.140,.150,.145,.110]
ke=T('keule','#fff6ee',.0115,4200,False,.15,src='#fff8f0'); ke.add(tube(KP,KR2,26),'wep',0).cut(ell(w(.02,.68,5.44),(.07,.07,.09)),.01).cut(ell(w(-.03,.58,5.37),(.06,.06,.08)),.01); _H=curve(KP,160)
sp=T('splitter','#ff3a5e',.0090,1900,False,.12,0,.10,src='#ff2a4a')
for i,(q,o,L) in enumerate(((w(0,.10,5.72),(0,0,1),.24),(w(0,.30,5.94),(.1,.35,.9),.27),(w(0,.50,5.87),(-.35,.55,.6),.25),(w(0,.64,5.68),(-.5,.75,.1),.22),(w(.10,.30,5.84),(.811,.585,.2),.20),(w(-.10,.36,5.82),(-.811,-.585,.2),.20),(w(0,-.06,5.48),(.50,-.72,.35),.20))): q=V(*q); o=nz(V(*o)); sp.add(tube([tuple(q-o*.05),tuple(q+o*L*.5),tuple(q+o*L)],[.064,.046,.004],7),'wep',0)
bw=S['lakritz']; hb=T('griffband','#2c1a2a',.0090,900,False,.3,src='#40240f'); [hb.add(reif(w(0,0,3.80+i*.060),nz(V(.14,.1,1)),.076,.026),'wep',.008) for i in range(8)]
bd.add(tube([w(.07,0,4.34),w(.20,-.04,4.30),w(.30,-.12,4.20),w(.42,-.14,4.16)],[.030,.064,.062,.050],9,((0,0,1),.3)),'wep',0).add(reif(w(0,0,4.35),V(0,0,1),.095,.032),'wep',.01)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1)
    if n=='haut':
        d_=s2[0](p.astype(F))[:,None]; b_=np.clip(1+d_/.018,0,1)*(d_<.02); c=lay(c,np.clip((np.abs(no[:,2:3])*-1+.55)/.5,0,1)*.45,(.66,.56,.52)); c=lay(c,q*.22,(1.2,1.2,1.12)); c=lay(c,(1-q)*.35,(.68,.52,.56)); c=lay(c,np.clip(np.abs(no[:,2:3])-.6,0,1)*.6,(1.25,1.28,1.2)); c=c*(1-b_)+np.array([.93,.70,.42])*b_; c=lay(c,blob(p,tuple(E),(.13,.12,.12))*.45,(.55,.42,.45))
    elif n=='guss': c=lay(c,(1-q)*.35,(.90,.76,.86))
    elif n=='kapuze': c=lay(c,q*.30,(1.05,1.5,1.25)); c=lay(c,(1-q)*.35,(.80,.50,.70))
    elif n=='keule': j=np.concatenate([np.argmin(((k[:,None]-_H[None])**2).sum(-1),1) for k in np.array_split(p,max(1,len(p)//20000+1))]); ta=np.gradient(_H,axis=0)[j]; ta/=np.linalg.norm(ta,axis=1,keepdims=True); d_=p-_H[j]; u1=np.tile(np.array(DX,float),(len(p),1)); an=np.arctan2((d_*np.cross(ta,u1)).sum(1),(d_*u1).sum(1)); s_=np.clip(np.sin(an*2+j*.34)*4,0,1)[:,None]; c=c*(1-s_)+np.array([.90,.08,.20])*s_
    elif n.startswith('drops'): c=lay(c,q*.35,(1.35,1.3,1.3)); c=lay(c,(1-q)*.35,(.55,.55,.75))
    return c
auge=lambda p:augen(p,E,ER,'#ff2f55',(-.16,-.08,1),.22,'#fff6e8')
OFFEN={'haut','kapuze'}
STOFF=dict(haut='stein',krume='stein',guss='haut',kapuze='haut',marmelade='glatt',drops0='glatt',drops1='glatt',drops2='glatt',lakritz='glatt',griffband='leder',zuckerband='stoff',keule='glatt',splitter='glatt')
DICHTE=dict(auge=1.6,mund=.4,krume=.6,griffband=.6)
wichtig=lambda p:(p[:,1]>1.74)&(p[:,1]<2.35)&(np.abs(p[:,0])<.40)&(p[:,2]>.14)&(p[:,2]<1)
SCHATTEN=(.28,.12,.16)
