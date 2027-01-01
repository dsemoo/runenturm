# Bot (Gegner): dampfbetriebener Blechwächter. Taucherhelm mit glühendem Augenschlitz, Kesselbauch mit Manometer, Auspuffrohre, Zahnradhammer
from mob import *
S,T=neu(); EB=(.541,.729,0); H=(.753,.578,0); U,N=arm(EB,H); SH=(.320,.870,0); E=V(.092,1.235,.215); ER=.050
m=T('messing','#d9903e',.0080,7200,True,.34,1,src='#c08a4a',tau=.035); d=T('stahl','#5b6484',.0078,7600,True,.42,1,src='#8a909c',tau=.03); g=T('gold','#ffc247',.0062,3600,False,.24,1,src='#e0b060'); gl=T('glut','#55f4ff',.0058,1500,False,.1,0,1.,src='#5af0ff'); k=T('schwarz','#1b1830',.0070,1500,True,.5,src='#1a1820')
def niete(q,r=.016,bo='head'): g.add(ell(q,(r,r,r)),bo,0)
# ---------- Helm ----------
m.add(ell((0,1.230,-.005),(.260,.245,.235)),'head').add(custom(lambda p:smax(np.hypot(p[...,0],p[...,2])-.262,np.abs(p[...,1]-1.065)-.050,.022),(0,1.065,0),.30),'head',.02)
m.cut(box((0,1.232,.215),(.190,.066,.120),.045),.012); k.add(box((0,1.232,.120),(.180,.070,.070),.04),'head')
g.add(custom(lambda p:np.hypot(smax(np.abs(p[...,0])-.190,np.abs(p[...,1]-1.232)-.066,.06),p[...,2]-.242+1.9*p[...,0]**2)*.85-.019,(0,1.232,.20),.26),'head',0)
gl.add(ell(tuple(E),(.056,.038,.020)),'head',0); gl.add(ell((-E[0],E[1],E[2]),(.056,.038,.020)),'head',0)
d.add(tube([(0,1.305,.275),(.110,1.325,.258),(.215,1.345,.170)],[.030,.034,.020],8),'head',0) # Visier als Braue
d.add(tube([(0,1.110,.262),(.060,1.108,.256),(.120,1.122,.226)],[.020,.020,.014],7),'head',0)
for x in (.025,.075): k.add(box((x,1.072,.262),(.011,.026,.012),.006),'head',0)
for a in np.linspace(-2.6,2.6,9): niete((np.sin(a)*.268,1.065,np.cos(a)*.268-.0),.0155)
g.add(tube([(0,1.455,.10),(0,1.486,-.02),(0,1.420,-.170),(0,1.300,-.240)],[.022,.030,.028,.020],12),'head',0)
for sd in (-1,1): d.add(zyl((sd*.262,1.215,-.01),(1,0,0),.082,.070,.034,.010),'head',0); g.add(zahnrad((sd*.300,1.215,-.01),(1,0,0),.060,.014,8,.26,.018),'head',0)
# Antenne mit Warnlicht
d2=T('stahl2','#5b6484',.0078,2200,False,.42,1,src='#8a909c'); d2.add(tube([(.085,1.420,-.02),(.100,1.540,-.03),(.085,1.600,-.025)],[.030,.016,.015],8),'head',0); gr=T('rot','#ff3a3a',.0062,500,False,.15,0,.9,src='#ff5a3a'); gr.add(ell((.085,1.640,-.025),(.050,.054,.050)),'head',0); g.add(reif((.085,1.597,-.025),V(0,1,0),.038,.011),'head',0)
# ---------- Kesselrumpf ----------
m.add(custom(lambda p:(lambda y:smax((np.hypot(p[...,0]/(.285+.03*np.sin(np.clip((y-.5)/.45,0,1)*pi)),p[...,2]/(.235+.03*np.sin(np.clip((y-.5)/.45,0,1)*pi)))-1)*.22,np.abs(y-.735)-.235,.060))(p[...,1]),(0,.735,0),.40),'body',0)
d.add(cap((0,.94,0),(0,1.05,0),.130),'body',0)
for yy in (.560,.905): d.add(custom(lambda p,yy=yy:smax(np.abs(np.hypot(p[...,0]/.305,p[...,2]/.258)-1)*.25-.018,np.abs(p[...,1]-yy)-.026,.010),(0,yy,0),.34),'body',0); [niete((np.sin(a)*.322,yy,np.cos(a)*.274),.0135,'body') for a in np.linspace(0,2*pi,13)[:-1]]
C=V(0,.735,.262); g.add(reif(tuple(C),V(0,0,1),.112,.024),'body',0); k.add(zyl(tuple(C-V(0,0,.01)),(0,0,1),.108,.108,.018,.006),'body',0); gl.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0],p[...,1]-C[1])-.070)-.014,np.maximum(np.abs(p[...,2]-C[2]-.010)-.010,-.55*np.abs(p[...,0])-(p[...,1]-C[1])-.012),.004),tuple(C),.10),'body',0)
gr.add(cap(tuple(C+V(0,0,.022)),tuple(C+V(.050,.045,.022)),.010),'body',0); niete(tuple(C+V(0,0,.024)),.020,'body')
# Auspuffrohre am Rücken
m.add(tube([(.120,.640,-.235),(.130,.760,-.310),(.130,.960,-.310),(.150,1.100,-.335)],[.052,.050,.048,.050],12),'body',.01); g.add(reif((.130,.900,-.312),V(0,1,0),.053,.014),'body',0).add(reif((-.130,.900,-.312),V(0,1,0),.053,.014),'body',0); d.add(reif((.152,1.105,-.336),nz((.15,1,-.15)),.050,.020),'body',0); k.add(ell((.150,1.095,-.334),(.044,.016,.044)),'body',0)
# ---------- Arme, Beine ----------
d.add(ell(SH,(.085,.085,.085)),'arm*',0).add(cap(SH,EB,.058,.052),'arm*',.01)
m.add(custom(lambda p:(lambda q:smax(np.abs(ln(q/V(1,1,1.05))-.140)-.016,-.010-(q@nz((.45,.9,0))),.010))(p-V(.345,.880,0)),(.345,.880,0),.17),'arm*',0); [niete((sd*.405,.990-.05*abs(z_)*8,z_),.015,'arm'+'LR'[sd<0]) for sd in (-1,1) for z_ in (-.085,.085)]
d.add(ell(EB,(.072,.072,.072)),'fore*',0); m.add(mansch(tuple((V(*EB)+V(*H))/2-U*.0),U,N,.082,.104,.082,.020,8),'fore*',0); d.add(cap(EB,tuple(V(*H)-U*.06),.050,.060),'fore*',.01)
g.add(reif(tuple((V(*EB)+V(*H))/2+U*.078),U,.110,.015),'foreL',0); q_=(V(*EB)+V(*H))/2+U*.078; g.add(reif((-q_[0],q_[1],0),nz((-U[0],U[1],0)),.110,.015),'foreR',0)
faust(d,None,H,U,N,.60)
d.add(ell((0,.470,0),(.210,.105,.180)),'hip',0).add(cap((.135,.440,0),(.169,.231,0),.060,.054),'leg*',0).add(ell((.169,.245,.01),(.076,.076,.076)),'shin*',0)
m.add(custom(lambda p:(lambda l,y:smax(l-(.088+.045*np.clip((.22-y)/.15,0,1)),np.abs(y-.145)-.075,.018))(np.hypot(p[...,0]-.172,p[...,2]-.01),p[...,1]),(.172,.145,.01),.20),'shin*',0).add(tube([(.174,.055,-.070),(.176,.062,.080),(.178,.050,.205)],[.070,.084,.064],8,((0,1,0),.66)),'shin*',.015); d.add(box((.178,.018,.060),(.088,.020,.175),.016),'shin*',0); g.add(reif((.172,.215,.01),V(0,1,0),.092,.014),'shinL',0).add(reif((-.172,.215,.01),V(0,1,0),.092,.014),'shinR',0)
# ---------- Zahnradhammer ----------
w,u_,n_=waffe(H,U,N); hz=T('griff','#6a3d22',.0068,900,False,.6,src='#5a5464'); hz.add(tube([w(0,0,-.30),w(0,0,.10),w(0,0,.52)],[.030,.028,.028],8),'wep',0); g.add(ell(w(0,0,-.31),(.042,.042,.046)),'wep',0).add(reif(w(0,0,.12),V(0,0,1),.034,.014),'wep',0).add(reif(w(0,0,.42),V(0,0,1),.036,.016),'wep',0)
d2.add(zyl(w(0,0,.620),tuple(u_),.118,.118,.150,.020),'wep',0); g.add(zahnrad(w(0,.172,.620),tuple(u_),.160,.030,10,.22,.050),'wep',0).add(zahnrad(w(0,-.172,.620),tuple(u_),.160,.030,10,.22,.050),'wep',0); gl.add(zyl(w(0,0,.620),tuple(u_),.046,.046,.208,.008),'wep',0); gl.add(custom(lambda p:(lambda q:np.sqrt((ln(q-(q@u_)[...,None]*u_)-.118)**2+(q@u_)**2)-.014)(p-V(*w(0,0,.62))),w(0,0,.62),.14),'wep',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]; k_=np.clip(np.sin(p[:,:1]*29+1)*np.sin(y*31)*np.sin(z_*27+2)*2-.35,0,1)
    if n=='messing': c=lay(c,(1-q)*.3,(.72,.58,.60)); c=c*(1-k_*.5)+np.array([.24,.62,.54])*k_*.5
    elif n in('stahl','stahl2'): c=lay(c,(1-q)*.3,(.66,.66,.82)); c=c*(1-k_*.45)+np.array([.62,.33,.20])*k_*.45
    return c
auge=lambda p:np.tile(hexc('#55f4ff'),(len(p),1))
OFFEN={'messing'}
STOFF=dict(messing='gold',stahl='eisen',stahl2='eisen',gold='gold',glut='glut',schwarz='eisen',rot='glut',griff='holz')
DICHTE=dict(glut=.5)
wichtig=lambda p:(p[:,1]>1.05)&(p[:,1]<1.38)&(np.abs(p[:,0])<.22)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.16,.10,.20)
