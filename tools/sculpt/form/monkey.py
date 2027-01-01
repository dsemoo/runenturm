# Monkey (Gegner): Mandrill. Rot-blaues Gesicht, goldene Backenmähne, lange Arme, Bananenkette; rechts Kokosnuss, links Bananen
from mob import *
S,T=neu(); EB=(.587,.562,0); H=(.820,.395,0); U,N=arm(EB,H); SH=(.300,.755,0); E=V(.088,1.205,.185); ER=.050
s=T('fell','#9a6a2c',.0078,8600,True,.8,src='#7a4a2a',tau=.045)
s.add(ell((0,1.170,-.030),(.225,.215,.205)),'head').add(ell((0,.700,0),(.270,.210,.215)),'body').add(ell((0,.480,.010),(.215,.190,.195)),'body',.08).add(cap((0,.80,0),(0,1.0,-.02),.150),'body',.06)
s.add(tube([(.010,1.262,.165),(.090,1.285,.165),(.170,1.250,.100)],[.026,.040,.014],8),'head',.02); auge(s,T,E,ER,.007,(-.60,1,0),.034,'#ffe9a0')
s.add(ell(SH,(.120,.120,.120)),'arm*',.05).add(cap(SH,EB,.098,.078),'arm*',.05).add(cap(EB,tuple(V(*H)-U*.06),.086,.072),'fore*',.03)
for i in range(5): a=i*1.2; q=V(*EB)+U*(.03+.03*i); s.add(zot(tuple(q+V(0,-.02,0)+N*np.sin(a)*.05+V(0,0,np.cos(a)*.06)),tuple(U*.8+V(0,-.6,np.cos(a)*.3)),(0,-.4,np.cos(a)),.13,.036),'fore*',.012)
s.add(tube([(.125,.370,0),(.165,.270,.035),(.152,.180,.010)],[.118,.098,.078],8),'leg*',.05).add(cap((.152,.19,.0),(.150,.08,-.02),.080,.062),'shin*',.03)
s.add(tube([(0,.400,-.160),(0,.400,-.330),(.04,.560,-.480),(.05,.800,-.500),(0,.950,-.400),(-.02,.930,-.290)],[.050,.042,.038,.036,.036,.030],16),'hip',.03)
hd=T('haut','#5a3a4a',.0068,3600,True,.6,src='#f0c898',tau=.03); faust(hd,None,H,U,N,.60); hd.add(ell((.232,1.165,-.020),(.050,.068,.034)),'head',0).cut(ell((.240,1.166,.016),(.028,.042,.020)),.008)
hd.add(tube([(.150,.050,-.070),(.155,.045,.060),(.165,.038,.170)],[.062,.066,.070],8,((0,1,0),.60)),'shin*',0)
for x in (-.050,0,.050): hd.add(ell((.168+x,.034,.225-abs(x)*.4),(.026,.026,.052)),'shin*',.010)
hd.add(ell((.085,.036,.100),(.030,.026,.050),rot(0,-.7,0)),'shin*',.012)
# ---------- Gesicht ----------
b=T('backe','#3f8cff',.0062,2600,True,.45,src='#ceac82'); b.add(tube([(.030,1.135,.150),(.040,1.085,.255),(.036,1.045,.325)],[.088,.082,.066],9),'head',.03).add(ell((0,1.000,.255),(.085,.050,.085)),'head',.03)
for i in range(3): b.groove(tube([(.052+.022*i,1.175-.018*i,.235-.03*i),(.072+.014*i,1.110-.014*i,.300-.02*i),(.072+.012*i,1.055-.008*i,.345-.02*i)],[.009]*3,7),.012,.008)
b.cut(tube([(0,1.028,.395),(.060,1.022,.350),(.108,1.036,.270)],[.016,.018,.010],8,((0,1,0),.9)),.008)
n_=T('nase','#ff3b2e',.0060,1200,True,.3,src='#3a2414'); n_.add(tube([(0,1.235,.195),(0,1.170,.285),(0,1.105,.365)],[.024,.036,.044],8),'head',0).add(ell((.030,1.095,.372),(.034,.030,.028)),'head',.015).cut(ell((.028,1.090,.402),(.012,.012,.014)),.004)
T('mund','#3a1020',.0066,300,True,.5,src='#2a1016').add(tube([(0,1.026,.355),(.060,1.024,.312),(.095,1.036,.250)],[.020,.018,.010],7),'head')
z=T('zahn','#fff6dc',.0052,500,True,.25,src='#ffffff'); z.add(tube([(.050,1.040,.368),(.054,1.000,.378),(.052,.955,.366)],[.017,.013,.002],6),'head',0)
for x in (.014,): z.add(box((x,1.026,.388),(.013,.014,.008),.004),'head',0)
# ---------- Mähne, Schopf, Bart ----------
m=T('maehne','#ffc94a',.0082,6400,True,.8,src='#f0c898',tau=.045)
for r_,(R_,L,zz,nn) in enumerate(((.205,.200,.070,8),(.215,.230,-.030,8))):
    for i in range(nn): a=.72+i*.27+.10*r_; d=V(np.sin(a),np.cos(a),0); m.add(zot((d[0]*R_,1.150+d[1]*R_*.95,zz),(d[0]*1.0,d[1]*.7-.18,-.35+.35*(1-r_)),(d[0],d[1],.5),L*(1+.14*np.sin(i*2.1+r_)),.050,.45),'head',.012)
or_=T('bart','#ff8a2a',.0074,1500,True,.75,src='#a46338',tau=.03)
for x,L in ((0,.19),(.045,.16),(.085,.12)): or_.add(zot((x,.985,.235-.3*x),(x*2.5,-1,.25),(0,.1,1),L,.040,.5),'head',.012)
br=T('brust','#ffe2a6',.0080,1800,True,.8,src='#9aa4b4',tau=.04)
for y_,nn in ((.800,2),(.710,3),(.610,3)):
    for i in range(nn): a=i*.38+(.19 if nn==2 else 0); d=V(np.sin(a),0,np.cos(a)); br.add(zot((d[0]*.235,y_,d[2]*.190),(d[0]*.3,-1,.18),tuple(d),.15,.050,.45),'body',.012)
sc=T('schopf','#5c2f1e',.0078,1700,False,.8,src='#3a2014',tau=.04)
for i,(x,zz,tx,L) in enumerate(((0,.13,.1,.17),(.05,.07,.35,.20),(-.05,.07,-.3,.19),(0,.0,.05,.25),(.04,-.08,.3,.21),(-.05,-.08,-.35,.22),(0,-.15,0,.19))): sc.add(zot((x,1.360-.9*zz*zz*3,zz),(tx,1,-.45-.5*i/7),(0,.4,1),L,.046,.6),'head',.014)
# ---------- Bananenkette und Hände ----------
r=T('ranke','#4f9a34',.0066,1500,False,.6,src='#4a2c1a'); ba=T('banane','#ffdc2e',.0064,2600,False,.35,src='#ffd23a'); ab=T('stiel','#6a4a1e',.0058,500,False,.6,src='#5a3418')
r.add(tube([(np.sin(a)*.265,.845-.090*(np.cos(a)*.5+.5),np.cos(a)*.215) for a in np.linspace(0,2*pi,25)],[.020]*25,40),'body',0)
def banane(q,o,b,L,bo): q=V(*q); o=nz(V(*o)); b=nz(V(*b)); P=[tuple(q+o*L*t+b*L*(.30*(4*t*(1-t)))) for t in (0,.18,.5,.82,1)]; ba.add(tube(P,[.016,.034,.040,.032,.012],12),bo,0); ab.add(ell(P[-1],(.014,.014,.014)),bo,0); ab.add(ell(P[0],(.018,.018,.018)),bo,0)
for i in range(5): a=(i-2)*.40; banane((np.sin(a)*.275,.845-.090*(np.cos(a)*.5+.5),np.cos(a)*.228),(np.sin(a)*.5,-1,.10),(np.sin(a),0,np.cos(a)),.150,'body')
wl,ul,nl=waffe(H,U,N,True)
for i in range(4): t=(i-1.5)*.42; banane(wl(0,0,.04),tuple(nl*np.sin(t)+V(0,0,np.cos(t))+ul*.1*(i%2)),tuple(ul*.8+nl*np.sin(t)*.3),.260,'off')
ab.add(cap(wl(0,0,-.05),wl(0,0,.06),.026),'off',0)
w,u_,n2_=waffe(H,U,N); co=T('kokos','#7c4a22',.0068,2200,False,.85,src='#7a5030',tau=.03); co.add(ell(w(0,0,.150),(.150,.150,.165)),'wep',0)
for i in range(16): a=i*2.4; t=(i+.5)/16*2-1; l=np.sqrt(1-t*t); d=n2_*np.cos(a)*l+u_*np.sin(a)*l+V(0,0,t*.95); co.add(zot(tuple(V(*w(0,0,.150))+d*.140),tuple(np.cross(d,V(.2,.3,1))+d*.25),tuple(d),.10,.024,.5),'wep',.008)
ko=T('loch','#2a1410',.0060,300,False,.6,src='#3a2014')
for x,y_ in ((-.045,.03),(.045,.03),(0,-.045)): co.cut(ell(w(x,y_,.308),(.024,.024,.030)),.008); ko.add(ell(w(x,y_,.292),(.026,.026,.016)),'wep',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='fell': c=lay(c,(1-q)*.4,(.62,.50,.55)); c=lay(c,q*.25,(1.25,1.12,.85)); c=lay(c,blob(p,tuple(E),(.085,.075,.08))*.6,(.40,.30,.38))
    elif n=='backe': c=lay(c,(1-q)*.35,(.62,.62,.95)); c=np.where(np.sin((x*.9+(y-1.1)*.25-z_*.25)*190)>.55,c*np.array([1.5,1.25,1.0]),c)
    elif n in('maehne','bart','brust'): c=lay(c,(1-q)*.45,(.80,.58,.50)); c=lay(c,q*.15,(1.1,1.08,.95))
    elif n=='haut': c=lay(c,(1-q)*.35,(.7,.6,.7))
    elif n=='banane': k=np.clip(np.sin(p[:,:1]*70)*np.sin(y*63+1)*np.sin(z_*58)*2.2-1.1,0,1); c=c*(1-k*.6)+np.array([.42,.24,.10])*k*.6
    elif n=='kokos': c=lay(c,(1-q)*.35,(.65,.55,.55)); c=lay(c,q*.25,(1.4,1.25,1.0))
    return c
auge=lambda p:augen(p,E,ER,'#ff9a1e',(-.10,-.10,1),.22,'#ffeeb0')
OFFEN={'maehne','brust','schopf','bart'}
STOFF=dict(fell='haar',haut='leder',backe='haut',nase='glatt',mund='haut',zahn='horn',maehne='haar',bart='haar',brust='haar',schopf='haar',ranke='schuppen',banane='glatt',stiel='holz',kokos='haar',loch='glatt')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,1]>.95)&(p[:,1]<1.32)&(np.abs(p[:,0])<.20)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.20,.10,.14)
