# Scarab (Gegner): heiliger Skarabäus. Lackpanzer mit Goldnaht und gemaltem Horusauge, Sonnenscheibe zwischen den Hörnern, goldene Sichelbeine
from mob import *
S,T=neu(); E=V(.118,.372,.470); ER=.048
s=T('leib','#1c4a72',.0070,4200,True,.35,src='#1a3a4a'); s.add(ell((0,.265,.020),(.290,.150,.370)),'body').add(ell((0,.300,.370),(.190,.125,.150)),'head',.02).add(tube([(0,.300,.420),(0,.265,.520),(0,.250,.585)],[.135,.110,.080],8,((0,1,0),.50)),'head',.03)
s.add(tube([(.016,.418,.500),(.105,.436,.490),(.190,.405,.410)],[.024,.036,.012],8),'head',.015); auge(s,T,E,ER,.004,(-.60,1,0),.030,'#fff0a8',.015)
for i in range(5): a=(i-2)*.42; s.add(ell((np.sin(a)*.125,.245,.525+np.cos(a)*.075),(.030,.022,.046),rot(0,a,0)),'head',.010)
p_=T('panzer','#12b4c8',.0072,6200,True,.12,.35,src='#2a7a9a')
def fl(p): x=p[...,0]; y=p[...,1]-.300; z=p[...,2]+.140; l=np.sqrt((x/.335)**2+(y/.315)**2+(z/.405)**2); rip=.007*np.cos(np.arctan2(x,np.maximum(y,.01))*15); return smax(smax(np.abs((l-1)*.32-rip*.5)-.022,.014+.30*np.clip(-z-.16,0,1)-x,.012),-y-.11+.10*z,.015)*.85
p_.add(custom(fl,(.16,.36,-.14),.46),'abd',0)
hs=T('schild','#1a86b8',.0072,2200,True,.14,.35,src='#3a9aba'); hs.add(custom(lambda p:smax(np.abs((np.sqrt((p[...,0]/.315)**2+((p[...,1]-.290)/.245)**2+((p[...,2]-.150)/.235)**2)-1)*.24)-.020,smax(-(p[...,2]-.145),-(p[...,1]-.27),.02),.014)*.85,(0,.36,.25),.36),'abd',0)
g=T('gold','#ffc63a',.0062,5200,True,.2,1,src='#ffc84a')
P=[(0,.300+.335*np.sin(a),-.140+.425*np.cos(a)) for a in np.linspace(.62,2.75,14)]; g.add(tube(P,[.018]*14,22),'abd',0)
g.add(tube([(np.sin(a)*.322,.300+np.cos(a)*.262,.142) for a in np.linspace(0,1.55,10)],[.020]*10,18),'abd',0)
g.add(tube([(.345,.215,.06),(.352,.205,-.12),(.300,.200,-.34),(.170,.205,-.50),(0,.210,-.56)],[.018]*5,18),'abd',0)
# Hörner und Sonnenscheibe
ho=T('horn','#ffe2a0',.0060,1200,True,.3,src='#ffc84a'); ho.add(tube([(.060,.375,.470),(.135,.480,.560),(.150,.600,.590),(.085,.705,.570)],[.034,.030,.022,.004],12),'head',.0)
so=T('sonne','#ff6a2a',.0060,800,False,.1,0,.55,src='#ffc84a'); so.add(ell((0,.590,.575),(.082,.082,.040)),'head',0); g.add(reif((0,.590,.575),V(0,0,1),.088,.014),'head',0)
g.add(tube([(.050,.262,.590),(.085,.235,.665),(.040,.215,.700)],[.022,.018,.004],7),'head',0)
# Beine: Schenkel, goldene Schiene mit Zacken, Klaue
B=T('bein','#1c4a72',.0064,2600,True,.35,src='#1a3a4a')
for i,(z0,zk,zf) in enumerate(((.220,.350,.400),(.070,.075,.070),(-.080,-.170,-.235),(-.230,-.370,-.480))):
    A=V(.250,.260,z0); K=V(.440,.420,zk); F_=V(.560,.080,zf); B.add(tube([tuple(A),tuple((A+K)/2+V(0,.03,0)),tuple(K)],[.050,.054,.034],7),'l%d*'%i,0); g.add(tube([tuple(K),tuple(K*.45+F_*.55+V(.03,.03,0)),tuple(F_)],[.036,.040,.018],8,((0,0,1),1.25)),'l%d*'%i,0)
    for t in (.35,.60,.82): q=K*(1-t)+F_*t+V(.03,.02,0); g.add(cap(tuple(q),tuple(q+V(.040,-.006,.0)),.014,.003),'l%d*'%i,.004)
    B.add(tube([tuple(F_),tuple(F_+V(.022,-.035,0)),tuple(F_+V(.012,-.065,.010))],[.018,.014,.004],6),'l%d*'%i,0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='panzer':
        c=lay(c,np.clip(x/.33,0,1)**2*.75,(1.6,.45,1.25)); c=lay(c,(1-q)*.3,(.5,.5,.8)); G=np.array([1.,.80,.30]); u=x-.165; w=z_+.13
        a_=np.hypot(u/.100,w/.055); k=(np.abs(a_-1)*.06<.011)|(np.hypot(u,w)<.030)|((np.abs(w+.085+.35*(u+.04))<.010)&(u>-.09)&(u<.07))|((np.abs(u+.055)<.010)&(w<-.045)&(w>-.15)); c=np.where(k&(up>.1),G,c)
        for z1 in (-.30,-.36): c=np.where((np.abs(z_-z1+.25*(x-.1)**2)<.010)&(x>.04),G,c)
    elif n=='schild': c=lay(c,np.clip(x/.3,0,1)**2*.6,(1.4,.5,1.2)); c=np.where((np.abs(((x/.075)%1)-.5)<.16)&(z_>.20)&(z_<.24)&(up>0),np.array([1.,.80,.30]),c)
    elif n=='leib': c=lay(c,blob(p,tuple(E),(.085,.07,.08))*.5,(.4,.45,.6)); c=lay(c,(1-q)*.3,(.6,.55,.8))
    elif n=='horn': c=lay(c,np.clip((y-.58)/.1,0,1)*.5,(.9,.5,.3))
    return c
auge=lambda p:augen(p,E,ER,'#ff5a1e',(-.05,-.04,1),.12,'#ffe14a',True)
OFFEN={'panzer','schild'}
STOFF=dict(leib='glatt',panzer='glatt',schild='glatt',gold='gold',horn='horn',sonne='glut',bein='glatt')
DICHTE=dict(auge=1.5)
wichtig=lambda p:(p[:,2]>.36)&(p[:,1]>.20)&(p[:,1]<.48)&(np.abs(p[:,0])<.20)
SCHATTEN=(.05,.10,.24)
