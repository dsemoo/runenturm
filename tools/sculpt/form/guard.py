# Guard (Gegner): bestechlicher Stadtwächter. Kesselhut mit Federbusch, gewaltiger Schnurrbart, Brustplatte mit Schlüsselloch, Schlüsselbund, Hellebarde
from mob import *
S,T=neu(); EB=(.650,.934,0); H=(.862,.782,0); U,N=arm(EB,H); SH=(.385,1.115,0); E=V(.090,1.488,.200); ER=.048
s=T('haut','#ffb48a',.0070,4200,True,.5,src='#e0a880',tau=.03)
s.add(ell((0,1.465,-.010),(.215,.215,.205)),'head').add(ell((0,1.370,.070),(.190,.130,.160)),'head',.05).add(cap((0,1.18,0),(0,1.33,0),.140),'body',.03)
s.add(ell((0,1.440,.250),(.058,.050,.062)),'head',.02).add(ell((.110,1.415,.160),(.070,.060,.060)),'head',.03).add(ell((.220,1.450,-.01),(.034,.056,.036)),'head',.01)
auge(s,T,E,ER,.004,(-.40,1,0),.030,'#fff4d6',.014); faust(s,None,H,U,N,.62)
br=T('bart','#8a4a24',.0070,3400,True,.75,src='#6a4a2a',tau=.04)
for i,(x,y_,L,ox,oy) in enumerate(((.020,1.395,.20,.55,-.75),(.045,1.400,.23,.85,-.45),(.075,1.400,.25,1.0,-.08),(.060,1.382,.20,.7,-.70),(.030,1.375,.17,.35,-1))): br.add(zot((x,y_,.285-.55*x),(ox,oy,.10-.4*ox),(0,.5,1),L,.052,.65),'head',.014)
br.add(tube([(.030,1.545,.215),(.090,1.562,.215),(.160,1.535,.150)],[.020,.030,.010],8),'head',0)
for a in (1.15,1.45): br.add(zot((np.sin(a)*.205,1.440,np.cos(a)*.20),(.1,-1,.25),(np.sin(a),0,np.cos(a)),.15,.042,.5),'head',.012)
for a in (1.9,2.2,2.5,2.8,3.1): br.add(zot((np.sin(a)*.200,1.480,np.cos(a)*.195),(np.sin(a)*.25,-1,np.cos(a)*.25),(np.sin(a),0,np.cos(a)),.20,.052,.5),'head',.012)
# ---------- Rock ----------
r=T('rock','#2c5bd8',.0088,6400,True,.7,src='#2f4a8a',tau=.045)
r.add(ell((0,.960,-.010),(.330,.290,.250)),'body').add(ell((0,.760,.030),(.330,.250,.285)),'body',.10).add(ell(SH,(.150,.140,.145)),'arm*',.05).add(cap(SH,EB,.120,.098),'arm*',.05)
r.add(custom(lambda p:smax(np.abs(np.sqrt((p[...,0]/(.345+.20*np.clip(.66-p[...,1],0,1)))**2+((p[...,2]-.01)/(.300+.20*np.clip(.66-p[...,1],0,1)))**2)-1)*.28-.018-.010*np.cos(np.arctan2(p[...,0],p[...,2])*14)*np.clip((.66-p[...,1])*6,0,1),np.abs(p[...,1]-.560)-.120,.010)*.8,(0,.56,0),.45),'hip',0)
r.cut(box((0,.480,.34),(.045,.16,.12),.02),.01)
ae=T('stulpe','#fff2d8',.0072,2200,True,.7,src='#ffffff'); ae.add(cap(EB,tuple(V(*H)-U*.07),.092,.086),'fore*',0).add(tube([(.166,.560,0),(.195,.420,.010),(.209,.300,0)],[.150,.128,.110],7),'leg*',0).add(cap((.209,.31,0),(.215,.24,.0),.108,.100),'shin*',.02)
g=T('gold','#ffc23a',.0066,4200,False,.24,1,src='#e0b040')
for sd in (-1,1):
    a='armL' if sd>0 else 'armR'; g.add(ell((sd*.400,1.225,0),(.130,.040,.130),rot(0,0,-sd*.25)),a,0)
    for i in range(11): t=i/10*2*pi; g.add(cap((sd*.405+np.cos(t)*.118,1.205-sd*np.cos(t)*.03,np.sin(t)*.118),(sd*.415+np.cos(t)*.128,1.125-sd*np.cos(t)*.03,np.sin(t)*.126),.022,.018),a,.004)
    f_='foreL' if sd>0 else 'foreR'; U_=V(sd*U[0],U[1],0); q=V(sd*EB[0],EB[1],0); g.add(reif(tuple(q+U_*.02),tuple(U_),.100,.022),f_,0)
    st_='shinL' if sd>0 else 'shinR'; g.add(reif((sd*.212,.262,0),V(0,1,0),.118,.022),st_,0)
# ---------- Brustplatte ----------
e_=T('platte','#aab8d8',.0078,4600,True,.28,1,src='#9aa4b4')
def pf(p): x=p[...,0]; y=p[...,1]; z=p[...,2]; l=np.sqrt((x/.352)**2+((y-.890)/.345)**2+((z-.020)/.320)**2); d=(l-1)*.33; k_=.010*np.exp(-(x/.016)**2); e=poly2(np.abs(x),y,[(0,1.205),(.110,1.175),(.170,1.215),(.245,1.190),(.235,1.060),(.300,.960),(.300,.790),(.200,.690),(0,.640),(-.02,.9)]); return smax(smax(np.abs(d-.006)-.018-k_,e,.014),.02-z,.01)*.8
e_.add(custom(pf,(0,.92,.18),.42),'body',0)
g.add(tube([(x,y,.030+.335*np.sqrt(max(0,1-(x/.356)**2-((y-.890)/.352)**2))+.006) for x,y in ((-.185,.700),(-.1,.672),(0,.660),(.1,.672),(.185,.700))],[.018]*5,14),'body',0)
q=V(0,.955,.352); g.add(ell(tuple(q),(.086,.096,.022)),'body',0); dk=T('dunkel','#1c1a34',.0060,500,False,.4,src='#151218'); dk.add(ell(tuple(q+V(0,.022,.018)),(.026,.026,.012)),'body',0).add(box(tuple(q+V(0,-.022,.018)),(.013,.036,.010),.006),'body',0)
# ---------- Gürtel, Schlüsselbund ----------
le=T('leder','#5a3222',.0072,2400,False,.55,src='#4a2c1a'); le.add(custom(lambda p:smax(np.abs(np.sqrt((p[...,0]/.362)**2+((p[...,2]-.018)/.322)**2)-1)*.34-.018,np.abs(p[...,1]-.672)-.040,.010),(0,.672,0),.42),'body',0)
g.add(box((0,.672,.350),(.066,.054,.016),.012),'body',0).cut(box((0,.672,.37),(.038,.028,.02),.006),.004)
K=V(.300,.590,.300); g.add(reif(tuple(K),nz((.75,0,.65)),.060,.011),'body',0)
for i,a in enumerate((-.5,0,.5)): o=nz((.35*a,-1,-.55*a)); p0=K+V(0,-.055,0)+V(.03*a,0,-.05*a); t=e_ if i==1 else g; w_=nz(np.cross(o,V(.75,0,.65))); g.add(reif(tuple(p0+o*.030),nz((.75,0,.65)),.022,.008),'body',0).add(cap(tuple(p0+o*.050),tuple(p0+o*.140),.009),'body',0).add(box(tuple(p0+o*.125+w_*.018),(.018,.014,.008),.004,rot(0,.85,0)),'body',.004)
bo=T('stiefel','#3a2a48',.0076,2600,True,.4,src='#2a2430'); bo.add(cap((.209,.25,0),(.215,.10,-.005),.104,.098),'shin*',0).add(tube([(.215,.085,-.060),(.222,.078,.090),(.230,.070,.220)],[.104,.108,.104],8,((0,1,0),.66)),'shin*',.03); so=T('sohle','#1e1626',.0076,800,True,.6,src='#151218'); so.add(tube([(.215,.022,-.070),(.222,.022,.080),(.230,.022,.235)],[.110,.114,.108],8,((0,1,0),.24)),'shin*',0)
# ---------- Kesselhut ----------
h=T('helm','#aab8d8',.0074,3600,False,.28,1,src='#9aa4b4'); C0=V(0,1.560,-.005); AX=nz((.07,1,-.09)); u0=nz(np.cross(AX,V(0,0,1))); v0=np.cross(AX,u0)
def hf(p): q=p-C0; y=q@AX; a=q@u0; b_=q@v0; l=np.hypot(a,b_); d=(np.sqrt((l/.232)**2+(np.maximum(y,0)/.205)**2)-1)*.21; gr=.014*np.exp(-(a/.018)**2); d=smax(np.abs(d-gr*.5)-.014-gr*.5,-y-.01,.008); kr=smax(np.abs(y+.42*np.clip(l-.22,0,.3)-.004)-.013,smax(l-.345,.20-l,.006),.008); return smin(d,kr,.016)*.85
h.add(custom(hf,tuple(C0+AX*.06),.40),'head',0); g.add(reif(tuple(C0+AX*.022),tuple(AX),.252,.018),'head',0)
for i in range(8): a=i*pi/4+.39; g.add(ell(tuple(C0+AX*.022+(u0*np.sin(a)+v0*np.cos(a))*.268),(.020,.020,.020)),'head',0)
g.add(zyl(tuple(C0+AX*.215),tuple(AX),.040,.030,.030,.008),'head',0)
fe=T('busch','#ff3a36',.0080,2600,False,.7,src='#d8423a',tau=.04); P0=C0+AX*.235
for i in range(9): a=(i-4)*.10; t=i%3; fe.add(feder(tuple(P0),tuple(V(a*1.6,1.0-.28*t,-.25-.55*t)),(0,.5,1),.30+.03*((i*5)%3),.056,.35,.16),'head',.006)
# ---------- Hellebarde ----------
w,u_,n_=waffe(H,U,N); hz=T('holz','#a8683a',.0072,1700,False,.6,src='#7a4a24'); hz.add(tube([w(0,0,-.46),w(.004,0,.4),w(0,0,1.16)],[.030,.027,.030],16,None,.08,3),'wep',0)
ei=T('stahl','#c4d2ee',.0072,2400,False,.22,1,src='#d0d8e4')
ei.add(klinge(w,[(.030,1.10),(.110,1.06),(.205,.96),(.250,1.12),(.235,1.30),(.150,1.38),(.100,1.24),(.030,1.24)],.020,u_,n_,0),'wep',0).add(klinge(w,[(-.030,1.12),(-.120,1.13),(-.230,1.05),(-.140,1.22),(-.030,1.22)],.018,u_,n_,0),'wep',0).add(klinge(w,[(-.036,1.24),(0,1.80),(.036,1.24)],.022,u_,n_,0),'wep',0)
g.add(reif(w(0,0,1.06),V(0,0,1),.036,.015),'wep',0).add(reif(w(0,0,1.27),V(0,0,1),.036,.015),'wep',0).add(ell(w(0,0,-.48),(.042,.042,.046)),'wep',0); fe.add(tube([w(0,0,1.02),w(-.03,-.05,.94),w(-.02,-.11,.86)],[.030,.040,.014],8),'wep',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='haut': c=lay(c,(1-q)*.3,(.85,.58,.55)); c=lay(c,blob(p,(0,1.435,.30),(.06,.05,.05))*.8,(1.05,.52,.50)); c=lay(c,blob(p,(.12,1.425,.20),(.06,.045,.06))*.5,(1.08,.62,.60)); c=lay(c,blob(p,tuple(E),(.075,.065,.07))*.4,(.72,.45,.50))
    elif n=='rock': c=lay(c,(1-q)*.35,(.62,.58,.80)); c=np.where((y<.475)&(y>.452)&(x<.5),np.array([1.,.76,.24]),c)
    elif n=='bart': c=lay(c,(1-q)*.4,(.7,.55,.55)); c=lay(c,q*.2,(1.3,1.2,1.0))
    elif n in('platte','helm'): k=np.clip(np.sin(p[:,:1]*37+1)*np.sin(z_*43)*np.sin(y*35+2)*2-.7,0,1); c=lay(c,k*.3,(.72,.66,.72))
    elif n=='busch': c=lay(c,(1-q)*.35,(.66,.4,.5))
    return c
auge=lambda p:augen(p,E,ER,'#4a7ad8',(.22,-.06,1),.28)
OFFEN={'rock','platte','helm','busch'}
STOFF=dict(haut='haut',bart='haar',rock='stoff',stulpe='stoff',gold='gold',platte='eisen',dunkel='glatt',leder='leder',stiefel='leder',sohle='leder',helm='eisen',busch='haar',holz='holz',stahl='eisen')
DICHTE=dict(auge=1.5)
wichtig=lambda p:(p[:,1]>1.30)&(p[:,1]<1.58)&(np.abs(p[:,0])<.20)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.14,.10,.26)
