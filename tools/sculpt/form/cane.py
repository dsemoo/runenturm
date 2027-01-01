# Cane (Gegner): Zuckerbäcker-Magier. Kopf ist ein Pfefferminzbonbon, Eistüte als Hut, Bart aus Zuckerwatte, Mantel aus Bonbonpapier, Stab aus Zuckerstange
from mob import *
S,T=neu(); EB=(.534,.805,0); H=(.754,.648,0); U,N=arm(EB,H); SH=(.275,.985,0)
E=V(.108,1.400,.205); ER=.058
s=T('bonbon','#ffe9ec',.0075,5600,True,.10,src='#ffe0c8',tau=.035)
s.add(ell((0,1.370,.0),(.275,.265,.225)),'head').add(ell((0,1.345,.235),(.052,.048,.050)),'head',.02).add(ell((.150,1.295,.150),(.075,.060,.070)),'head',.04)
s.add(tube([(.018,1.480,.190),(.108,1.500,.200),(.195,1.465,.155)],[.024,.036,.016],8),'head',.02); auge(s,T,E,ER,.008,(-.55,1,0),.040)
mu=T('mund','#7a1030',.0066,300,True,.4,src='#2a1016'); mu.add(ell((0,1.262,.190),(.060,.026,.040)),'head')
# ---------- Zuckerwattebart ----------
wa=T('watte','#ff9ad8',.0085,7200,True,.85,src='#ffffff',tau=.05)
for a,y_,L,r_ in ((0,1.235,.300,.085),(.35,1.235,.280,.080),(.72,1.250,.230,.074),(1.08,1.290,.180,.066),(1.40,1.345,.140,.056)): d=V(np.sin(a),0,np.cos(a)); wa.add(tube([(d[0]*.190,y_,d[2]*.170),(d[0]*.235,y_-L*.45,d[2]*.245+.01),(d[0]*.165,y_-L*.85,d[2]*.235+.02),(d[0]*.115+.02*(a>0),y_-L*1.05,d[2]*.285+.02)],[r_,r_*1.1,r_*.75,.010],11,None,.12,5,(1,0,0),5),'head',.02)
for a in (.16,.50): d=V(np.sin(a),0,np.cos(a)); wa.add(tube([(d[0]*.05,1.305,.235),(d[0]*.24,1.295,.245),(d[0]*.36+.06,1.335,.190)],[.034,.040,.008],8),'head',.016) # Schnurrbart
for i in range(2): wa.add(zot((.055+.060*i,1.492+.010*i,.240-.025*i),(.8,.45,.1),(0,.5,1),.110,.034),'head',.010)
# ---------- Eistüte als Hut ----------
wf=T('waffel','#e6a04a',.0078,4200,False,.6,src='#e02a4a'); C=V(0,1.560,-.030); AX=nz((.10,1,-.20)); u0=nz(np.cross(AX,V(0,0,1))); v0=np.cross(AX,u0)
def tuete(p): q=p-C; y=q@AX; l=np.hypot(q@u0,q@v0); a=np.arctan2(q@u0,q@v0); m=np.minimum(np.abs(((a*9/(2*pi)+y*9)%1)-.5),np.abs(((a*9/(2*pi)-y*9)%1)-.5)); return smax(l-(.235-.415*y)-.012*np.clip(1-m*7,0,1),np.maximum(-y-.02,y-.58),.012)*.80
wf.add(custom(tuete,tuple(C+AX*.26),.42),'head',0)
ei=T('eis','#8affd0',.0085,3400,False,.35,src='#3ad08a')
def rand(p): q=p-C; y=q@AX; l=np.hypot(q@u0,q@v0); a=np.arctan2(q@u0,q@v0); tr=.050*np.clip(np.cos(a*6+.5),-.2,1)+.03*np.cos(a*11); return smax(np.sqrt((l-.258)**2+(np.maximum(np.abs(y+tr*.5)-.012-np.maximum(tr,0)*.5,0))**2)-.046,-9+0*l,.01)*.85
ei.add(custom(rand,tuple(C),.36),'head',0)
su=T('streusel','#ff3a6a',.0052,500,False,.2,src='#e02a4a'); s2=T('streusel2','#ffe23a',.0052,500,False,.2,src='#ffe23a'); rn=np.random.default_rng(4)
for i in range(16): a=i*.393+.1; d=u0*np.sin(a)+v0*np.cos(a); t_=nz(rn.normal(0,1,3)); q=C+d*(.294)+AX*rn.uniform(-.015,.040); t_=nz(t_-d*(t_@d)); (su if i%2 else s2).add(cap(tuple(q-t_*.016),tuple(q+t_*.016),.0095),'head',0)
su.add(ell(tuple(C+AX*.580),(.060,.058,.060)),'head',0)
# ---------- Mantel aus Bonbonpapier ----------
ro=T('mantel','#ff3a5e',.0085,5600,True,.34,src='#e02a4a',tau=.045)
ro.add(ell((0,.880,.005),(.235,.235,.195)),'body').add(ell((0,.660,.010),(.205,.140,.175)),'body',.08)
ro.add(custom(lambda p:(lambda y,a,u:(lambda r:smax((np.hypot(p[...,0]/((.200+.165*u**1.1)*r),p[...,2]/((.172+.150*u**1.1)*r))-1)*.20*.85,np.maximum(.040+.026*np.cos(a*9)-y,y-.66),.014))(1+.075*u*np.cos(a*9)))(p[...,1],np.arctan2(p[...,0],p[...,2]),np.clip((.66-p[...,1])/.60,0,1.05)),(0,.34,0),.52),'hip',.03)
ro.add(ell(SH,(.120,.110,.120)),'arm*',.05).add(cap(SH,EB,.098,.090),'arm*',.05).add(tube([tuple(V(*EB)-U*.03),tuple(V(*EB)+U*.09),tuple(V(*H)-U*.085)],[.088,.108,.136],8),'fore*',.03).cut(tube([tuple(V(*EB)+U*.08),tuple(V(*H)-U*.03)],[.05,.128],5),.012)
kr=T('kragen','#ffffff',.0076,4200,True,.3,src='#ffffff',tau=.05) # Papierrüsche wie am Bonbon
for y0,l0,t0 in ((1.120,.220,.050),(1.075,.255,.050)): kr.add(custom(lambda p,y0=y0,l0=l0:(lambda a,l:smax(np.abs(p[...,1]-y0-.030*np.sin(a*13)*np.clip((l-.11)/.14,0,1)+.35*(l-.16))-.0115,np.maximum(l-l0,.085-l),.008)*.70)(np.arctan2(p[...,0],p[...,2]),np.hypot(p[...,0],p[...,2]*1.12)),(0,y0,0),l0+.04),'body',0)
kr.add(custom(lambda p:(lambda a,l:smax(np.abs(l-1)*.28-.020,np.abs(p[...,1]-.060-.026*np.cos(a*9))-.034,.014))(np.arctan2(p[...,0],p[...,2]),np.hypot(p[...,0]/(.368*(1+.075*np.cos(np.arctan2(p[...,0],p[...,2])*9))),p[...,2]/(.325*(1+.075*np.cos(np.arctan2(p[...,0],p[...,2])*9))))),(0,.07,0),.44),'hip',0)
for sd in (1,): c=V(*H)-U*.085; kr.add(reif(tuple(c),U,.130,.026),'fore*',0)
go=T('schoko','#6a3418',.0070,1400,False,.3,src='#4a2c1a'); go.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.222,(p[...,2]-.008)/.192)-1)*.2-.016,np.abs(p[...,1]-.650)-.032,.010),(0,.650,0),.26),'body',0)
bb=T('drops','#5ad0ff',.0062,800,False,.1,src='#9aa4b4'); bb.add(ell((0,.650,.205),(.058,.050,.030)),'body',0)
for y_ in (.76,.85,.94): bb.add(ell((0,y_,.200-.25*(y_-.86)**2),(.028,.028,.018)),'body',0)
ha=T('handschuh','#3ad0a0',.0068,2200,True,.5,src='#ffe0c8'); ha.add(cap(tuple(V(*EB)+U*.05),tuple(V(*H)-U*.06),.044,.050),'fore*',.02); faust(ha,None,H,U,N,.58)
sc=T('schuh','#6a3418',.0078,900,True,.3,src='#450d1a'); sc.add(ell((.170,.050,.150),(.090,.056,.165)),'shin*').add(tube([(.165,.060,.0),(.155,.160,.0)],[.070,.060],4),'shin*',.03).add(tube([(.172,.060,.280),(.176,.110,.345),(.172,.165,.320)],[.045,.030,.020],7),'shin*',.02)
# ---------- Stab ----------
w,u_,n_=waffe(H,U,N); cn=T('stange','#ffffff',.0072,3200,False,.12,src='#ffffff'); cn.add(tube([w(0,0,-.50),w(0,0,0),w(0,0,.62),w(0,-.050,.840),w(0,-.190,.960),w(0,-.340,.900),w(0,-.385,.760)],[.036,.037,.038,.040,.040,.038,.034],30),'wep',0)
kr.sym=True; sf=T('schleife','#3ad0a0',.0066,900,False,.3,src='#3ad08a')
for sd in (-1,1): sf.add(tube([w(.040,0,.565),w(.050,sd*.080,.610),w(.040,sd*.135,.570),w(.045,sd*.060,.540)],[.016,.036,.040,.016],9,(tuple(n_),.5)),'wep',.006).add(tube([w(.040,0,.560),w(.045,sd*.050,.480),w(.040,sd*.085,.420)],[.018,.028,.022],6,(tuple(n_),.4)),'wep',.006)
sf.add(ell(w(.045,0,.565),(.032,.032,.032)),'wep',.004); gl=T('glut','#ff7af0',.0062,600,False,.15,0,.95,src='#ff7ae0'); gl.add(ell(w(0,-.215,.775),(.072,.072,.072)),'wep',0)
def wirbel(x,y,k=6,tw=9): r_=np.hypot(x,y); a=np.arctan2(x,y); return np.sin(a*k+r_*tw)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='bonbon': r_=np.hypot(p[:,:1],y-1.370); m=(wirbel(p[:,:1],y-1.37,5,11)>.15)&(r_>.165); c=np.where(m,np.array([.95,.16,.30]),c); c=lay(c,(1-q)*.3,(.85,.68,.80)); c=lay(c,blob(p,(.160,1.300,.19),(.06,.05,.07))*.7,(1.02,.55,.66)); c=lay(c,blob(p,(0,1.345,.28),(.05,.05,.05))*.6,(1.0,.5,.6)); c=lay(c,blob(p,tuple(E),(.085,.075,.08))*.35,(.7,.45,.62))
    elif n=='watte': c=lay(c,(1-q)*.45,(.82,.62,.98)); c=lay(c,q*.25,(1.05,1.25,1.1))
    elif n=='mantel': a=np.arctan2(p[:,:1],z_); c=np.where((np.sin(a*9+1.57)>.35)&(y<.60)&(x<.44),np.array([1.,.92,.94]),c); c=lay(c,(1-q)*.35,(.72,.50,.68))
    elif n=='stange': Q=p-V(*WW(0,0,0)); k=z_*30+(p@UU_-float(V(*WW(0,0,0))@UU_))[:,None]*26*(z_>4.80); c=np.where(np.sin(k+np.arctan2(Q@NN_,Q@UU_)[:,None]*(z_<4.66))>.1,np.array([.94,.12,.26]),c)
    elif n=='waffel': c=lay(c,(1-q)*.35,(.72,.58,.5))
    elif n=='eis': c=lay(c,(1-q)*.35,(.62,.78,1.0))
    elif n=='kragen': c=lay(c,(1-q)*.3,(.82,.78,.95))
    return c
WW,UU_,NN_=waffe(H,U,N)
auge=lambda p:augen(p,E,ER,'#a03af0',(-.08,-.10,1),.24,'#ffffff')
OFFEN={'mantel','kragen'}
STOFF=dict(bonbon='glatt',mund='haut',watte='haar',waffel='haut',eis='glatt',streusel='glatt',streusel2='glatt',mantel='stoff',kragen='stoff',schoko='glatt',drops='glatt',handschuh='stoff',schuh='glatt',stange='glatt',schleife='stoff',glut='glut')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,1]>1.18)&(p[:,1]<1.54)&(np.abs(p[:,0])<.24)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.24,.10,.24)
