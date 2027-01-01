# Cult (Gegner): Runenjünger. Spitze Kapuze ohne Gesicht, davor ein einziges Runenauge in Goldfassung, Kerzen auf den Schultern, bodenlange Robe, Schlüsselstab
from mob import *
S,T=neu(); EB=(.554,.925,0); H=(.774,.768,0); U,N=arm(EB,H); SH=(.290,1.100,0)
ro=T('robe','#5b2a86',.0078,6400,True,.82,src='#4b1f5c',tau=.045)
ro.add(ell((0,.980,.005),(.235,.240,.185)),'body').add(ell((0,.750,.010),(.200,.160,.170)),'body',.08).add(cap((0,1.10,0),(0,1.24,.01),.120,.100),'body',.05)
def rock(lo,hi): # Robe mit tiefen Falten, unten ausgestellt
    def f(p): y=p[...,1]; a=np.arctan2(p[...,0],p[...,2]); u=np.clip((.760-y)/.72,0,1.05); r=1+.055*u*np.cos(a*9)+.02*np.cos(a*4+1); rx,rz=(.185+.155*u**1.2)*r,(.160+.140*u**1.2)*r; l=np.hypot(p[...,0]/rx,p[...,2]/rz); return smax((l-1)*np.minimum(rx,rz)*.8,np.maximum(.022+.030*np.abs(((a*7/(2*pi))%1)-.5)-y,y-.78),.016)
    return custom(lambda p:np.maximum(f(p),np.maximum(lo-p[...,1],p[...,1]-hi)),(0,.40,0),.55)
ro.add(rock(.30,2),'hip',.02).add(custom(lambda p:np.maximum(rock(-1,.31)[0](p),0-9.),(0,.17,0),.45),'shin*',.01)
ro.add(ell(SH,(.125,.115,.125)),'arm*',.05).add(cap(SH,EB,.105,.100),'arm*',.05).add(tube([tuple(V(*EB)-U*.03),tuple(V(*EB)+U*.10),tuple(V(*H)-U*.07)],[.098,.128,.158],8),'fore*',.03).cut(tube([tuple(V(*EB)+U*.08),tuple(V(*H)-U*.02)],[.07,.150],5),.012) # weite Trichterärmel
ro.add(tube([tuple(V(*EB)+U*.14-V(0,.10,0)),tuple(V(*EB)+U*.17-V(.02,.235,0)),tuple(V(*EB)+U*.16-V(.04,.330,0))],[.070,.050,.008],8,((0,0,1),.5)),'fore*',.05) # Ärmelzipfel
# ---------- Kapuze ----------
ka=T('kapuze','#6e35a0',.0072,4800,True,.8,src='#4b1f5c',tau=.05); HC=V(0,1.465,0)
def haube(p):
    q=p-HC; r_=V(.275,.300,.285); a=ln(q/r_); d=np.abs(a*(a-1)/(ln(q/(r_*r_))+1e-9))-.017; x=q[...,0]; y=q[...,1]; g=np.sqrt((x/.190)**2+((y+.045)/.230)**2)-1; return smax(smax(d,np.minimum(q[...,2]-.100-.04*y/.2,-g*.19),.018),-.215-y,.018)
ka.add(custom(haube,tuple(HC),.33),'head',0).add(tube([(0,1.690,.075),(0,1.780,-.050),(0,1.855,-.190),(0,1.850,-.330),(0,1.765,-.420)],[.110,.125,.090,.052,.008],14,None,.05,6),'head',.09).cut(ell((0,1.460,.0),(.252,.272,.268)),.010)
ka.add(tube([(0,1.690,.235),(.110,1.640,.235),(.190,1.520,.215),(.205,1.390,.190),(.150,1.265,.180),(0,1.215,.190)],[.030]*6,20),'head',.012) # Wulst am Rand
for i in range(7): a=i/6*pi; d=V(np.sin(a),0,np.cos(a)); ka.add(zot((d[0]*.180,1.245,d[2]*.155),(d[0]*.9,-.62,d[2]*.85),(d[0],1,d[2]),.250,.100,.34),'body',.014) # Schulterkragen in Zacken
T('dunkel','#140a22',.0085,500,True,.95,src='#1a121e').add(ell((0,1.450,-.010),(.235,.255,.225)),'head')
# ---------- Runenauge ----------
go=T('gold','#efab32',.0060,5200,False,.24,1,src='#c99b3f'); gl=T('glut','#ff5ae0',.0056,1400,False,.3,0,1.,src='#ff4fd0'); wh=T('auge_','#ffe9ff',.0052,700,False,.08,0,.45,src='#ffffff'); C=V(0,1.455,.215)
wh.add(ell(tuple(C),(.108,.074,.050)),'head')
def mandel(p,t,w_): q=p-C; x=np.abs(q[...,0]); y=np.abs(q[...,1]); R_=.150; d=np.hypot(x,y+.068)-R_; return np.sqrt(np.where(x<.134,d,np.hypot(x-.134,y))**2+(q[...,2]-.022-.0*x+x*x*1.4)**2*.9)-t
go.add(custom(lambda p:mandel(p,.0190,0),tuple(C),.18),'head',0)
for sd in (-1,1): go.add(tube([tuple(C+V(sd*.120,.000,.010)),tuple(C+V(sd*.168,.012,-.010)),tuple(C+V(sd*.190,.052,-.035))],[.016,.012,.003],6),'head',.004)
for x,L in ((-.060,.055),(0,.085),(.060,.055)): go.add(tube([tuple(C+V(x,.078-abs(x)*.35,.022)),tuple(C+V(x*1.35,.078+L,.006))],[.017,.003],4),'head',.005); go.add(tube([tuple(C+V(x,-.078+abs(x)*.35,.022)),tuple(C+V(x*1.25,-.078-L*.8,.010))],[.015,.003],4),'head',.005)
# ---------- Gürtel, Stola, Kette ----------
go.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.212,(p[...,2]-.008)/.184)-1)*.19-.015,np.abs(p[...,1]-.735)-.030,.010),(0,.735,0),.25),'body',0).add(reif((0,.735,.200),V(0,0,1),.046,.0155),'body',.004); gl.add(ell((0,.735,.200),(.034,.034,.018)),'body',0)
st=T('stola','#e0c27a',.0072,2200,True,.8,src='#c99b3f',tau=.05)
def stola(lo,hi): return custom(lambda p:(lambda x,y,u:np.maximum(smax(smax(np.abs(p[...,2]-.196-.145*u**1.2+.6*(x-.07)**2*3)-.0125,np.abs(x-.085-.030*u)-.040,.010),np.maximum(.120+.9*np.abs(x-.115)*.8-y,y-.715),.012)*.8,np.maximum(lo-y,y-hi)))(np.abs(p[...,0]),p[...,1],np.clip((.72-p[...,1])/.72,0,1)),(.1,.42,.27),.35)
st.add(stola(.30,2),'hip',0).add(stola(-1,.31),'shin*',.004)
go.add(tube([(np.sin(a)*(.170+.03*np.cos(a)),1.075-.100*np.cos(a),.030+np.cos(a)*.190) for a in np.linspace(-1.35,1.35,13)],[.0145]*13,24),'body',0); gl.add(custom(lambda p:(lambda q:(np.abs(q[...,0])*.8+np.abs(q[...,1])*.58+np.abs(q[...,2])*.9-.046)*.75)(p-V(0,.925,.222)),(0,.925,.222),.09),'body',0); go.add(reif((0,.925,.215),V(0,0,1),.060,.011),'body',0)
# ---------- Kerzen auf den Schultern ----------
ke=T('kerze','#f0e4cc',.0058,1700,False,.5,src='#e8dcc0'); fl=T('flamme','#ff9af0',.0052,700,False,.4,0,1.,src='#ff4fd0')
for sd in (-1,1):
    for dx,dz,h in ((.285,-.020,.110),(.345,.040,.070),(.335,-.080,.060)):
        y0=1.215-(dx-.285)*.65; c=V(sd*dx,y0,dz); ke.add(zyl(tuple(c+V(0,h/2,0)),(0,1,0),.030,.026,h/2+.02),'body',0).add(ell(tuple(c+V(0,-.005,0)),(.052,.022,.050)),'body',.014).add(tube([tuple(c+V(.022*sd,h*.9,.012)),tuple(c+V(.030*sd,h*.3,.016)),tuple(c+V(.040*sd,-.020,.020))],[.008,.010,.013],5),'body',.006); fl.add(tube([tuple(c+V(0,h+.012,0)),tuple(c+V(.002,h+.044,0)),tuple(c+V(-.008,h+.088,0))],[.012,.021,.003],6),'body',0)
# ---------- Hände, Füße ----------
ha=T('hand','#2c1a3c',.0062,2200,True,.55,src='#2a1a2e'); ha.add(cap(tuple(V(*EB)+U*.05),tuple(V(*H)-U*.06),.046,.050),'fore*',.02); faust(ha,None,H,U,N,.60)
sc=T('schuh','#2c1a3c',.0072,700,True,.6,src='#0e0812'); sc.add(tube([(.155,.045,.060),(.170,.050,.220),(.185,.060,.340),(.190,.115,.385)],[.070,.072,.046,.006],9),'shin*')
# ---------- Schlüsselstab ----------
w,u_,n_=waffe(H,U,N); ho=T('stab','#5a3422',.0064,1600,False,.6,src='#2a1a12'); ho.add(tube([w(0,0,-.50),w(.010,.008,-.1),w(-.010,-.006,.35),w(0,0,.72)],[.028,.025,.026,.031],18,None,.10,5,(1,0,0),10),'wep',0)
go.add(ell(w(0,0,-.52),(.040,.040,.046)),'wep',0).add(reif(w(0,0,.70),V(0,0,1),.030,.015),'wep',0).add(reif(w(0,0,.56),V(0,0,1),.028,.011),'wep',0)
W=V(*w(0,0,.885)); nn=nz(n_)
go.add(custom(lambda p:(lambda q:np.sqrt((ln(q-(q@nn)[...,None]*nn)-.140)**2+(q@nn)**2)-.022)(p-W),tuple(W),.18),'wep',0)
for a in np.linspace(0,2*pi,9)[:-1]: d=V(0,0,1)*np.cos(a)+u_*np.sin(a); go.add(tube([tuple(W+d*.150),tuple(W+d*(.215 if abs(np.cos(a))>.9 or abs(np.sin(a))>.9 else .190))],[.019,.003],4),'wep',.005)
gl.add(custom(lambda p:(lambda q:(np.abs(q@u_)*.85+np.abs(q[...,2])*.55+np.abs(q@nn)*.95-.058)*.72)(p-W),tuple(W),.12),'wep',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('robe','kapuze'): c=lay(c,(1-q)*.45,(.55,.50,.75)); c=lay(c,q*.25,(1.3,1.15,1.15)); c=lay(c,np.clip((.20-y)/.2,0,1)*.45,(.6,.45,.6)); c=np.where((np.abs(y-.085)<.014)&(n=='robe'),np.array([.94,.68,.24]),c)
    elif n=='stola':
        for yy in (.56,.42,.28): d=np.abs(np.abs(x-.10)+np.abs(y-yy)*.7-.019); c=np.where(d<.0055,np.array([.55,.20,.62]),c)
        c=lay(c,(1-q)*.3,(.75,.6,.55))
    elif n=='auge_': r_=np.hypot(p[:,:1],(y-1.455)); c=np.where(r_<.056,np.array([1.,.32,.86]),c); c=np.where(r_<.050,np.array([.86,.16,.72])*(1+np.clip(-(y-1.455)/.05,0,1)*.5),c); c=np.where((np.abs(p[:,:1])<.0115)&(np.abs(y-1.455)<.040),np.array([.10,.02,.14]),c); c=np.where(np.hypot(p[:,:1]-.022,y-1.480)<.012,1.,c)
    elif n=='hand': c=lay(c,q*.3,(1.5,1.3,1.5))
    return c
OFFEN={'dunkel','robe','kapuze'}
STOFF=dict(robe='stoff',kapuze='stoff',dunkel='stoff',gold='gold',glut='glut',auge_='auge',stola='stoff',kerze='glatt',flamme='glut',hand='leder',schuh='leder',stab='holz')
DICHTE=dict(auge_=1.4,flamme=.5,dunkel=.3)
wichtig=lambda p:(p[:,1]>1.30)&(p[:,1]<1.62)&(np.abs(p[:,0])<.2)&(p[:,2]>.15)&(p[:,2]<1)
SCHATTEN=(.14,.10,.26)
