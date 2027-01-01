# Hexer (Gegner "Dart"): Giftkröte mit Hexenhut. Breites Maul, Warzen, Kessel voll Gift auf dem Rücken, Trankflaschen am Gürtel, Blasrohr aus Bambus
from mob import *
S,T=neu(); EB=(.461,.518,0); H=(.624,.402,0); U,N=arm(EB,H); SH=(.270,.620,0)
E=V(.158,1.090,.150); ER=.088
s=T('haut','#8fae4a',.0070,7000,True,.38,src='#93a890',tau=.035)
s.add(ell((0,.930,.050),(.300,.190,.265)),'head').add(ell((0,.850,.140),(.265,.110,.220)),'head',.06).add(ell(tuple(E-V(0,.01,.03)),(.110,.110,.105)),'head',.04) # flacher Krötenkopf mit Augenhügeln
s.add(ell((0,.770,.130),(.190,.075,.140)),'head',.05) # Kehlsack
s.cut(tube([(0,.868,.380),(.130,.872,.335),(.240,.905,.215),(.290,.945,.090)],[.015,.017,.017,.008],14),.014) # breites Maul
s.cut(ell((.030,.985,.330),(.012,.010,.022)),.006)
auge(s,T,E,ER,.022,(-.45,1,.05),.060)
s.add(ell((0,.500,.030),(.240,.235,.215)),'body',.06).add(ell(SH,(.095,.088,.092)),'arm*',.05).add(cap(SH,EB,.080,.062),'arm*',.04).add(cap(EB,tuple(V(*H)-U*.06),.060,.068),'fore*',.03)
faust(s,None,H,U,N,.56)
s.add(ell((.170,.265,.040),(.115,.120,.155)),'leg*',.05).add(cap((.190,.160,.060),(.175,.070,.0),.062,.056),'shin*',.04).add(ell((.185,.040,.070),(.082,.036,.115)),'shin*',.03)
for x in (-.060,.005,.068): s.add(tube([(.187+x,.040,.130),(.192+x*1.5,.036,.205),(.195+x*1.75,.030,.262)],[.030,.026,.034],7,((0,1,0),.7)),'shin*',.016)
rn=np.random.default_rng(7)
for i in range(46): # Warzen oben und hinten
    a=rn.uniform(0,pi); v=rn.uniform(.05,1); d=V(np.sin(a)*np.sqrt(1-v*v),v,np.cos(a)*np.sqrt(1-v*v)*(1 if i%2 else -1)); q,g=s.auf((d[0]*.30,.95+d[1]*.16,.05+d[2]*.27)) if i<26 else s.auf((d[0]*.24,.50+d[1]*.20,.03-abs(d[2])*.21)) if i<36 else s.auf((.30+.16*rn.random(),.66-.10*rn.random(),.08*rn.normal()))
    if ln(q-E)<.125 or (q[1]<.93 and q[2]>.2): continue
    r_=rn.uniform(.012,.026); s.add(ell(tuple(q),(r_,r_,r_)),'head' if i<26 else 'body' if i<36 else 'arm*',.010)
ba=T('bauch','#e9dd9a',.0075,1800,True,.45,src='#a8b49a',tau=.04); ba.add(ell((0,.490,.075),(.195,.205,.188)),'body',0).add(ell((0,.768,.150),(.160,.060,.132)),'head',0)
zu=T('zunge','#e8508a',.0055,700,False,.25,src='#8a3a5a'); zu.add(tube([(-.120,.872,.325),(-.140,.850,.375),(-.150,.800,.392),(-.146,.765,.382)],[.034,.034,.032,.022],9,((0,.4,1),.45)),'head',0)
# ---------- Hexenhut ----------
hu=T('hut','#5b3a8e',.0072,4200,False,.82,src='#37304e',tau=.05); C=V(0,1.195,-.055); AX=nz((.08,1,-.22)); u0=nz(np.cross(AX,V(0,0,1))); v0=np.cross(AX,u0); v0=v0 if v0[2]>0 else -v0
def krempe(p): q=p-C; y=q@AX; a=np.arctan2(q@u0,q@v0); l=np.hypot(q@u0,q@v0); r_=.355+.022*np.cos(a*3+.6); return smax(np.abs(y-.045*np.cos(a*2)*(l/.35)**2+.10*np.clip(l-.16,0,1)-.008*np.cos(a*7)*(l/.3)**2)-.0165,l-r_,.016)*.85
hu.add(custom(krempe,tuple(C),.40),'head',0).add(tube([tuple(C-AX*.01),tuple(C+AX*.170+V(.010,0,0)),tuple(C+AX*.330+V(.035,0,-.01)),tuple(C+AX*.450+V(.100,0,-.03)),tuple(C+AX*.480+V(.215,-.01,-.02)),tuple(C+AX*.420+V(.290,-.02,.0))],[.215,.165,.112,.070,.040,.006],18,None,.05,5),'head',.05)
hu.cut(ell(tuple(C-AX*.05),(.19,.07,.19)),.02)
for sd in (-1,1): hu.cut(ell(tuple(V(sd*E[0],E[1]+.02,E[2])),(.104,.098,.104)),.010)
bd=T('band','#e0922e',.0062,1400,False,.5,src='#6a4a2c'); bd.add(custom(lambda p:(lambda q:smax(np.abs(ln(q-(q@AX)[...,None]*AX)-.196+.30*(q@AX-.05))-.020,np.abs(q@AX-.060)-.030,.008))(p-C),tuple(C),.27),'head',0)
q=C+AX*.060+v0*.190; bd.add(custom(lambda p:(lambda q_:smax(np.maximum(np.abs(q_@u0)-.055,np.abs(q_@AX)-.046),-np.maximum(np.abs(q_@u0)-.033,np.abs(q_@AX)-.025),.005))(p-q)+np.maximum(0,np.abs((p-q)@v0)-.018),tuple(q),.08),'head',0)
flg=T('pilz','#ff6a4a',.0058,900,False,.4,src='#d8423a'); ps=T('pilzstiel','#f4e6cc',.0058,500,False,.7,src='#e8dcc0')
for (x,z_,g) in ((-.215,.120,1.),(-.265,.050,.66)): c=C+u0*0+V(x,.0,z_)+AX*.0; ps.add(tube([tuple(c-AX*.02),tuple(c+AX*.070*g)],[.021*g,.016*g],4),'head',0); flg.add(schale(c+AX*.052*g,(.058*g,.058*g,.058*g),.012*g,nz(AX+V(-.3,0,.1)),.004),'head',0)
# ---------- Umhang, Gürtel, Flaschen ----------
um=T('umhang','#4a2f78',.0075,2400,True,.85,src='#37304e',tau=.045)
um.add(custom(lambda p:(lambda y,a,u:smax(np.abs((np.hypot(p[...,0]/(.215+.085*u),(p[...,2]-.015)/(.190+.085*u))-1)*.24)-.0155,np.maximum(.395+.040*np.abs(((a*5/pi)%1)-.5)*2-y,np.maximum(y-.715,.55-a+.25*(1-u))),.014)*.8)(p[...,1],np.abs(np.arctan2(p[...,0],p[...,2])),np.clip((.72-p[...,1])/.34,0,1)),(0,.55,0),.36),'body',0)
um.add(tube([(np.sin(a)*.185,.722-.025*np.cos(a),.020+np.cos(a)*.165) for a in np.linspace(0,2*pi,21)],[.040]*21,30),'body',.012)
le=T('leder','#6b4026',.0066,1700,False,.62,src='#4a2c1a'); le.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.246,(p[...,2]-.030)/.222)-1)*.23-.015,np.abs(p[...,1]-.400)-.028,.010),(0,.40,.03),.29),'body',0)
gi=T('gift','#7dff3a',.0058,2600,False,.15,0,.8,src='#8aff4a'); gr=T('glas','#3f8f86',.0058,1500,False,.12,src='#5aff7a'); ko=T('kork','#c8955a',.0058,500,False,.8,src='#c8a86a')
for a,g in ((.62,1.),(-.75,.85),(-1.25,.72)): q=V(np.sin(a)*.262,.335,.030+np.cos(a)*.240); gi.add(ell(tuple(q),(.046*g,.044*g,.046*g)),'hip',0).add(cap(tuple(q),tuple(q+V(0,.055*g,0)),.018*g),'hip',.012); gr.add(reif(tuple(q+V(0,.048*g,0)),V(0,1,0),.021*g,.009),'hip',0); ko.add(zyl(tuple(q+V(0,.070*g,0)),(0,1,0),.014*g,.018*g,.018,.005),'hip',0); le.add(tube([tuple(q+V(0,.048*g,0)),tuple(V(np.sin(a)*.245,.400,.03+np.cos(a)*.222))],[.008,.008],4),'hip',0)
# ---------- Kessel ----------
ei=T('eisen','#4c4a66',.0070,2400,False,.42,.9,src='#2a2438'); K=V(0,.585,-.330); ei.add(ell(tuple(K),(.195,.165,.170)),'body',0).cut(ell(tuple(K+V(0,.185,0)),(.170,.110,.148)),.010).add(custom(lambda p:np.sqrt(((np.hypot((p-K)[...,0]/.172,(p-K)[...,2]/.150)-1)*.160)**2+((p-K)[...,1]-.095)**2)-.022,tuple(K+V(0,.095,0)),.22),'body',.010)
for sd in (-1,1): ei.add(reif(tuple(K+V(sd*.205,.030,0)),V(0,0,1),.038,.0125),'body',.004)
gi.add(custom(lambda p:smax((np.hypot((p-K)[...,0]/.158,(p-K)[...,2]/.136)-1)*.14,np.abs((p-K)[...,1]-.078-.008*np.sin(p[...,0]*40)*np.cos(p[...,2]*44))-.025,.010),tuple(K+V(0,.078,0)),.18),'body',0)
for x,zz,r_ in ((-.070,.020,.046),(.050,-.045,.034),(.080,.040,.024),(-.010,-.070,.022)): gi.add(ell(tuple(K+V(x,.112,zz)),(r_,r_,r_)),'body',.006)
gi.add(tube([tuple(K+V(.110,.110,-.085)),tuple(K+V(.140,.085,-.120)),tuple(K+V(.142,-.010,-.130)),tuple(K+V(.136,-.060,-.126))],[.026,.022,.020,.026],9),'body',.01).add(tube([tuple(K+V(-.060,.110,-.125)),tuple(K+V(-.070,.070,-.155)),tuple(K+V(-.070,-.005,-.172))],[.022,.019,.022],7),'body',.01)
le.add(tube([(.095,.700,.150),(.155,.700,.0),(.130,.640,-.170)],[.022]*3,10),'body',0).add(tube([(-.095,.700,.150),(-.155,.700,.0),(-.130,.640,-.170)],[.022]*3,10),'body',0)
# ---------- Blasrohr ----------
w,u_,n_=waffe(H,U,N); bb=T('bambus','#d8b24a',.0062,2200,False,.45,src='#8a6a3a')
bb.add(custom(lambda p:(lambda q:smax(np.hypot(q@u_,q@n_)-.036-.006*np.exp(-((((q[...,2]+.20)/.215)%1-.5)/.05)**2)-.004*(q[...,2]>.5),np.abs(q[...,2]-.24)-.46,.008))(p-V(*w(0,0,0))),w(0,0,.24),.50),'wep',0).cut(cap(w(0,0,.60),w(0,0,.80),.026),.005)
le.add(tube([w(0,0,-.075),w(0,0,.085)],[.040,.040],5,None,.12,8,(1,0,0),26),'wep',0); gi.add(ell(w(.0,0,.655),(.026,.026,.030)),'wep',0).add(tube([w(-.020,.014,.690),w(-.050,.032,.700),w(-.085,.048,.698)],[.016,.012,.017],6),'wep',.006)
fe=T('feder','#e0483a',.0058,900,False,.7,src='#d8423a')
for i,a in enumerate((-.7,0,.7)): fe.add(zot(w(-.036,.03*a,.440+.035*i),tuple(-n_*.9+u_*a*.7+V(0,0,-.35)),(0,0,1),.150,.030,.3),'wep',0)
le.add(reif(w(0,0,.455),V(0,0,1),.039,.0115),'wep',0).add(reif(w(0,0,.490),V(0,0,1),.039,.0115),'wep',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='haut':
        c=lay(c,(1-q)*.45,(.62,.72,.60)); c=lay(c,q*.25,(1.2,1.15,.8)); k=np.clip(np.sin(p[:,:1]*29+2)*np.sin(y*31)*np.sin(z_*27+1)*3-.6,0,1); c=c*(1-k*.5)+np.array([.36,.44,.20])*k*.5; c=lay(c,blob(p,(0,.80,.30),(.3,.05,.2))*.5,(1.35,1.25,1.05)); c=lay(c,blob(p,tuple(E),(.12,.11,.12))*.35,(.62,.50,.70)); c=lay(c,blob(p,(.235,.870,.240),(.06,.05,.07))*.5,(1.3,.72,.75))
    elif n=='bauch': c=lay(c,(1-q)*.35,(.85,.75,.60)); c=lay(c,(np.sin(y*95)>.7)*.22,(.8,.72,.6))
    elif n in('hut','umhang'): c=lay(c,(1-q)*.45,(.55,.52,.72)); c=lay(c,q*.22,(1.3,1.15,1.1))
    elif n=='pilz': c=np.where((np.sin(p[:,:1]*130)*np.sin(y*120)*np.sin(z_*125)>.42),np.array([1.,.93,.82]),c)
    elif n=='bambus': c=lay(c,np.exp(-((((z_-4.02+.20)/.215)%1-.5)/.07)**2)*.5,(.55,.48,.35)); c=lay(c,(1-q)*.3,(.72,.80,.6))
    elif n=='eisen': c=lay(c,q*.25,(1.35,1.3,1.5))
    return c
auge_=auge; auge=lambda p:augen(p,E,ER,'#ffc81e',(.02,-.10,1),.30,'#fff2c0',3.4)
OFFEN={'bauch','umhang','hut'}
STOFF=dict(haut='haut',bauch='haut',zunge='haut',hut='stoff',band='leder',pilz='glatt',pilzstiel='glatt',umhang='stoff',leder='leder',gift='glut',glas='glatt',kork='holz',eisen='eisen',bambus='holz',feder='stoff')
DICHTE=dict(auge=1.6,gift=.7)
wichtig=lambda p:(p[:,1]>.80)&(p[:,1]<1.20)&(np.abs(p[:,0])<.32)&(p[:,2]>.05)&(p[:,2]<1)
SCHATTEN=(.14,.13,.22)
