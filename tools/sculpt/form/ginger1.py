# Ginger1 (Gegner): Lebkuchensoldat. Angebissener Kopf, Helm aus Walnussschale, Zuckergussgesicht, Keksschild, Schwert aus Zuckerstange
from mob import *
S,T=neu(); EB=(.541,.689,0); H=(.737,.549,0); U,N=arm(EB,H); SH=(.310,.830,0)
E=V(.118,1.215,.185); ER=.060
s=T('teig','#c8742e',.0080,7600,True,.72,src='#c87a3a',tau=.035)
def keks(c,r,d,k=.05): # flacher Lebkuchen mit runden Kanten
    c=V(*c)
    def f(p): q=p-c; e=(lambda a:a*(a-1)/(np.sqrt((q[...,0]/r[0]**2)**2+(q[...,1]/r[1]**2)**2)+1e-9))(np.sqrt((q[...,0]/r[0])**2+(q[...,1]/r[1])**2)); w=V(0,0,0); a=np.maximum(e+k,0); b=np.maximum(np.abs(q[...,2])-d+k,0); return np.hypot(a,b)+np.minimum(np.maximum(e+k,np.abs(q[...,2])-d+k),0)-k
    return custom(f,tuple(c),float(max(r))+d)
s.add(keks((0,1.190,.010),(.290,.245),.165,.085),'head').add(keks((0,.690,.010),(.265,.270),.150,.080),'body',.05).add(cap((0,.90,0),(0,1.0,0),.120),'body',.05)
s.add(tube([(.020,1.310,.172),(.118,1.325,.180),(.205,1.290,.160)],[.026,.036,.018],8),'head',.016); auge(s,T,E,ER,.006,(-.60,1,0),.042)
s.cut(tube([(0,1.090,.182),(.075,1.078,.182),(.140,1.110,.172)],[.026,.028,.010],9),.010)
s.add(ell(SH,(.120,.110,.115)),'arm*',.05).add(cap(SH,EB,.098,.088),'arm*',.04).add(cap(EB,tuple(V(*H)-U*.06),.088,.090),'fore*',.03); faust(s,None,H,U,N,.68)
s.add(cap((.135,.440,0),(.167,.221,.01),.115,.102),'leg*',.05).add(cap((.167,.221,.01),(.172,.100,.02),.102,.098),'shin*',.03).add(ell((.180,.075,.070),(.112,.078,.165)),'shin*',.04)
mu=T('mund','#4a1a10',.0070,400,True,.5,src='#2a1016'); mu.add(ell((0,1.092,.140),(.135,.042,.040)),'head')
z=T('guss','#ffffff',.0062,9000,True,.35,src='#ffffff')
for x in (.025,.072): z.add(box((x,1.112-.1*x,.176),(.019,.017,.010),.007),'head',0)
# Zuckergusslinien
for c_,r_,b_,yy in (((0,1.190),(.255,.212),'head',0),): z.add(tube([(np.sin(a)*r_[0],c_[1]+np.cos(a)*r_[1]*(1+.0),.160+.006*np.cos(a*18)) for a in np.linspace(pi*.30,pi,26)],[.0155]*26,40),b_,0)
z.add(tube([(.150+.022*(-1)**i,.480+.050*i,.158) for i in range(8)],[.0150]*8,30),'body',0)
for EP,bo in (((V(*EB)+(V(*H)-V(*EB))*.30),'fore*'),((V(*SH)+(V(*EB)-V(*SH))*.62),'arm*')): z.add(tube([tuple(EP+(N*np.cos(a)+V(0,0,1)*np.sin(a))*.096+U*.018*np.sin(a*6)) for a in np.linspace(0,2*pi,37)],[.0140]*37,54),bo,0)
for yy,bo,rr,cx in ((.300,'leg*',.112,.155),(.165,'shin*',.108,.171)): z.add(tube([(cx+np.sin(a)*rr,yy+.018*np.sin(a*6),.012+np.cos(a)*rr) for a in np.linspace(0,2*pi,37)],[.0140]*37,54),bo,0)
kn=T('smarties','#3ac0ff',.0062,500,False,.15,src='#4ac0ff'); k2=T('smarties2','#5ae06a',.0062,500,False,.15,src='#5ae08a'); k3=T('smarties3','#ffd02a',.0062,500,False,.15,src='#ffc542')
kn.add(ell((0,.805,.165),(.044,.044,.026)),'body'); k2.add(ell((0,.690,.170),(.044,.044,.026)),'body'); k3.add(ell((0,.575,.165),(.044,.044,.026)),'body')
fl=T('fliege','#ff2f5e',.0066,1100,False,.2,src='#ff4a6a')
for sd in (-1,1): fl.add(tube([(0,.945,.165),(sd*.070,.965,.175),(sd*.140,.950,.160)],[.016,.046,.060],7,((0,0,1),.5)),'body',.01)
fl.add(ell((0,.945,.178),(.034,.036,.030)),'body',.006)
# ---------- Walnusshelm, Biss ----------
he=T('nuss','#a86a34',.0076,3600,False,.62,src='#ffffff'); C=V(0,1.300,-.005); AX=nz((.07,1,-.14)); u0=nz(np.cross(AX,V(0,0,1))); v0=np.cross(AX,u0)
def nuss(p): q=p-C; y=q@AX; a=np.arctan2(q@u0,q@v0); l=np.hypot(q@u0,q@v0); d=np.sqrt((l/.310)**2+(y/.245)**2)-1; w=.048*np.sin(a*5+np.sin(y*24)*1.3)*np.sin(y*21+a*2)+.060*np.exp(-((q@u0)/.030)**2); return smax(np.abs((d-w)*.245)-.016,.012-y,.012)*.80
he.add(custom(nuss,tuple(C),.37),'head',0)
bd=T('riemen','#ff2f5e',.0066,1200,False,.5,src='#4a2c1a'); bd.add(tube([(np.sin(a)*.302,1.300-.02*np.cos(a)+.14*0,-.005+np.cos(a)*.205+.10*np.cos(a)) for a in np.linspace(0,2*pi,29)],[.024]*29,40),'head',0)
fe=T('feder','#8affd0',.0066,1100,False,.5,src='#5ae08a'); q=V(0,1.545,-.045)
for i in range(6): fe.add(zot(tuple(q+V(0,-.005*i,-.040*i+.05)),(.10*(-1)**i,1,-.35-.12*i),(0,.2,-1),.200-.012*i,.050,.6),'head',.012) # Helmbusch aus Zuckerwatte
# ---------- Zuckerstangenschwert ----------
w,u_,n_=waffe(H,U,N); cn=T('stange','#ffffff',.0066,2600,False,.14,src='#ffffff'); cn.add(tube([w(0,0,-.12),w(0,0,.30),w(0,0,.62),w(0,-.055,.755),w(0,-.160,.775),w(0,-.215,.690)],[.034,.036,.036,.036,.035,.032],26),'wep',0)
ck=T('parier','#8a4a24',.0070,1000,False,.5,src='#4a2c1a'); ck.add(custom(lambda p:(lambda q:smax(np.hypot(q@u_,q@n_)-.108-.007*np.cos(np.arctan2(q@u_,q@n_)*12),np.abs(q[...,2])-.026,.010))(p-V(*w(0,0,.13))),w(0,0,.13),.13),'wep',0)
z_=T('sahne','#fff0e0',.0066,500,False,.5,src='#ffffff'); z_.add(custom(lambda p:(lambda q:smax(np.hypot(q@u_,q@n_)-.100,np.abs(q[...,2])-.014,.010))(p-V(*w(0,0,.166))),w(0,0,.166),.12),'wep',0)
# ---------- Keksschild ----------
wl,ul,nl=waffe(H,U,N,True); G=V(*wl(.095,.03,.02)); ck.add(custom(lambda p:(lambda q:(lambda a,l:smax(l-.265-.011*np.cos(a*18),np.abs(q@nl)-.026,.012))(np.arctan2(q@ul,q[...,2]),np.hypot(q@ul,q[...,2])))(p-G),tuple(G),.30),'off',0)
z_.add(custom(lambda p:(lambda q:np.sqrt((np.hypot(q@ul,q[...,2])-.195)**2+(q@nl-.026)**2)-.019)(p-G),tuple(G),.23),'off',0)
for i in range(5): a=i*2*pi/5; d=ul*np.sin(a)+V(0,0,1)*np.cos(a); z_.add(tube([tuple(G+d*.060+nl*.028),tuple(G+d*.140+nl*.028)],[.030,.012],4,(tuple(nl),.6)),'off',0)
k3.add(ell(tuple(G+nl*.034),(.046,.046,.046)),'off',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='teig': k=np.clip(np.sin(p[:,:1]*37+2)*np.sin(y*33)*np.sin(z_*35+1)*2-.3,0,1); c=lay(c,(1-q)*.40,(.66,.55,.58)); c=lay(c,k*.35,(.72,.62,.55)); c=lay(c,np.clip(np.abs(no[:,2:3]),0,1)*.30,(1.18,1.22,1.25)); c=lay(c,blob(p,tuple(E),(.09,.08,.08))*.35,(.55,.45,.5)); c=lay(c,blob(p,(.20,1.13,.16),(.05,.045,.06))*.6,(1.2,.72,.72))
    elif n=='nuss': c=lay(c,(1-q)*.35,(.6,.52,.5)); c=lay(c,np.clip(np.sin(y*40+p[:,:1]*30)*np.sin(z_*36),0,1)*.3,(.65,.6,.55))
    elif n=='stange': c=np.where(np.sin(z_*36+np.arctan2((p-V(*w_(0,0,0)))@UU,(p-V(*w_(0,0,0)))@NN)[:,None]+(z_>4.66)*p[:,:1]*26)>.15,np.array([.94,.12,.24]),c)
    elif n=='parier': c=lay(c,(1-q)*.3,(.6,.5,.5))
    elif n in('guss','sahne'): c=lay(c,(1-q)*.25,(.85,.80,.92))
    return c
w_,UU,NN=waffe(H,U,N)
auge=lambda p:augen(p,E,ER,'#ff5a1e',(-.08,-.08,1),.24,'#fff8ec')
OFFEN={'mund'}
STOFF=dict(teig='haut',mund='haut',guss='glatt',smarties='glatt',smarties2='glatt',smarties3='glatt',fliege='glatt',nuss='holz',riemen='leder',feder='stoff',stange='glatt',parier='haut',sahne='glatt')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,1]>1.02)&(p[:,1]<1.34)&(np.abs(p[:,0])<.22)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.22,.10,.14)
