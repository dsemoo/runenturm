# Button (Gegner): wandelnder Knopf. Glasierter Knopfleib mit Fadenkreuz-Nase, Zahnlücke, Fingerhut als Helm, Garnarme mit Wollhandschuhen, Schleifenschuhe
from mob import *
S,T=neu(); E=V(.118,.690,.135); ER=.068
s=T('knopf','#22c2ae',.0080,7000,True,.16,src='#3fb0a0'); C=V(0,.500,0); AX=V(0,0,1)
s.add(zyl(tuple(C),tuple(AX),.480,.480,.052,.030),'body').add(reif(tuple(C+V(0,0,.030)),tuple(AX),.490,.072),'body',.03).cut(zyl(tuple(C+V(0,0,.125)),tuple(AX),.390,.365,.040,.02),.02).add(reif(tuple(C-V(0,0,.030)),tuple(AX),.480,.050),'body',.02)
s.add(tube([(.018,.790,.140),(.115,.818,.150),(.215,.785,.115)],[.030,.046,.018],8),'body',.02); auge(s,T,E,ER,.010,(-.50,1,0),.046,'#fff8dc',bone='body')
lo=T('loch','#0d4a58',.0070,900,True,.5,src='#1a3a38'); 
for y_ in (.560,.430): s.cut(ell((.072,y_,.07),(.040,.040,.10)),.010); lo.add(ell((.072,y_,.030),(.045,.045,.028)),'body',0)
s.cut(tube([(0,.305,.10),(.09,.315,.10),(.175,.365,.10)],[.040,.040,.018],10,((0,0,1),1.8)),.012); T('mund','#5a1030',.0066,400,True,.5,src='#1a3a38').add(tube([(0,.308,.050),(.09,.318,.050),(.170,.366,.045)],[.046,.046,.022],8,((0,0,1),.5)),'body',0)
z=T('zahn','#fff8e6',.0054,700,True,.2,src='#ffffff'); z.add(box((.035,.330,.090),(.026,.026,.014),.008,rot(0,0,-.05)),'body',0).add(box((.140,.358,.086),(.022,.022,.013),.007,rot(0,0,.35)),'body',0)
g=T('garn','#ffcf4a',.0062,4200,True,.75,src='#ffe0a0')
for a,b in (((.072,.560),(-.072,.430)),((-.072,.560),(.072,.430))):
    for o in (-.014,.014): g.add(tube([(a[0]+o,a[1],.060),(a[0]*.6+o,a[1]*.8+b[1]*.2,.125),((a[0]+b[0])/2+o,(a[1]+b[1])/2,.150),(b[0]*.6+o,b[1]*.8+a[1]*.2,.125),(b[0]+o,b[1],.060)],[.019]*5,12,None,.16,2,(0,0,1),5),'body',.004)
    g.add(tube([(a[0],a[1],-.040),((a[0]+b[0])/2,(a[1]+b[1])/2,-.098),(b[0],b[1],-.040)],[.024]*3,10,None,.16,2,(0,0,1),5),'body',.004)
# Garnglieder
g.add(tube([(.500,.600,.010),(.590,.600,.030),(.660,.650,.040),(.690,.705,.035)],[.032,.030,.030,.032],10,None,.18,3,(0,0,1),7),'arm*',0); g.add(tube([(.135,.280,0),(.150,.200,.010),(.145,.110,.005)],[.036,.030,.030],8,None,.18,3,(0,0,1),4),'leg*',0)
h=T('handschuh','#ff5a4a',.0064,2400,True,.8,src='#ffffff',tau=.02); h.add(ell((.715,.775,.035),(.078,.082,.072)),'arm*').add(ell((.660,.825,.065),(.030,.050,.030),rot(0,0,.6)),'arm*',.016).add(reif((.694,.712,.035),nz((.3,1,0)),.042,.024),'arm*',.005)
for i in range(3): h.groove(cap((.745,.812-.032*i,.088),(.795,.806-.032*i,.055),.006),.009,.006)
sc=T('schuh','#ff5a4a',.0068,2400,True,.35,src='#e8574a'); sc.add(tube([(.155,.060,-.050),(.160,.064,.060),(.168,.058,.140)],[.070,.080,.076],8,((0,1,0),.72)),'leg*'); so=T('sohle','#fff2da',.0064,700,True,.6,src='#e8574a'); so.add(tube([(.155,.020,-.055),(.160,.020,.060),(.168,.020,.155)],[.076,.084,.080],7,((0,1,0),.24)),'leg*',0)
sl=T('schleife','#ffcf4a',.0058,900,True,.6,src='#ffe0a0')
for o in (-1,1): sl.add(ell((.164+o*.040,.128,.085),(.040,.022,.020),rot(0,0,o*.35)),'leg*',.004)
sl.add(ell((.164,.124,.095),(.016,.016,.016)),'leg*',0)
# Fingerhut-Helm
f=T('hut','#b8c6e6',.0068,3000,False,.22,1,src='#3fb0a0'); HC=V(-.055,.985,.0); HX=nz((-.20,1,-.05)); u0=nz(np.cross(HX,V(0,0,1))); v0=np.cross(HX,u0)
def hf(p):
    q=p-HC; y=q@HX; a=q@u0; b=q@v0; l=np.hypot(a,b); r=.150-.16*y; w=np.arctan2(a,b); d=smax(smax(l-r,y-.235,.045),-y-.045,.008); nn=.014-np.hypot(((w*8/pi+(np.floor((y+.0)/.040)%2)*.5)%1-.5)*pi/8*.13,((y/.040)%1-.5)*.040); return smax(d,nn*(y>.03)*(y<.19)-9*((y<=.03)|(y>=.19)),.004)*.8
f.add(custom(hf,tuple(HC+HX*.09),.26),'body',0).add(reif(tuple(HC-HX*.030),tuple(HX),.160,.022),'body',.004)
fe=T('feder','#ff4a8a',.0064,800,False,.7,src='#ff7a3a',tau=.03); fe.add(feder(tuple(HC+HX*.02-u0*.155),(.55*-np.sign(u0[0]),1,-.25),(0,.1,1),.27,.048,.28,.12),'body',0)
# Sicherheitsnadel am Rand
na=T('nadel','#ffc63a',.0054,1100,False,.2,1,src='#ffe0a0'); na.add(tube([(.395,.300,.110),(.450,.240,.095),(.430,.180,.090),(.370,.200,.100),(.300,.270,.125)],[.011,.011,.013,.011,.010],16),'body',0).add(ell((.392,.305,.112),(.030,.022,.018),rot(0,0,-.8)),'body',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]; r=np.hypot(p[:,:1],y-.5)
    if n=='knopf': c=lay(c,(1-q)*.35,(.45,.62,.85)); c=lay(c,np.clip((r-.43)/.04,0,1)*.35,(1.5,1.18,1.12)); c=np.where((np.abs(r-.392)<.012)&(z_>0),c*np.array([.35,.55,.62]),c); c=lay(c,blob(p,(.225,.560,.09),(.055,.040,.06))*.8,(2.6,.75,.85)); c=lay(c,blob(p,tuple(E),(.10,.09,.10))*.35,(.5,.6,.75))
    elif n=='garn': c=lay(c,(1-q)*.3,(.85,.6,.5))
    elif n=='handschuh': m_=np.abs(np.sin(y*120)); c=lay(c,(m_<.3)*.3,(.7,.6,.7))
    return c
auge=lambda p:augen(p,E,ER,'#ff7a2a',(-.08,-.06,1),.24,'#fff8dc')
OFFEN={'hut'}
STOFF=dict(knopf='glatt',loch='glatt',mund='haut',zahn='horn',garn='stoff',handschuh='stoff',schuh='leder',sohle='leder',schleife='stoff',hut='eisen',feder='haar',nadel='gold')
DICHTE=dict(auge=1.5,mund=.5)
wichtig=lambda p:(p[:,1]>.28)&(p[:,1]<.86)&(np.abs(p[:,0])<.25)&(p[:,2]>.03)
SCHATTEN=(.06,.14,.26)
