# Thunderhorn (Boss Sky Temple): Gewitterwidder. Wolle aus Wolkenballen, unten schwarz vom Regen; riesige Schneckenhörner mit Blitzrissen, im Rücken steckt ein krummer Blitzableiter
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.168,1.665,1.375); ER=.074
# ---------- Gesicht und Beine ----------
s=T('haut','#55628f',.0105,8500,True,.60,src='#3a4468',tau=.035)
s.add(ell((0,1.640,1.180),(.265,.290,.290)),'head').add(tube([(0,1.720,1.300),(0,1.660,1.500),(0,1.540,1.660),(0,1.430,1.720)],[.205,.190,.165,.135],11),'head',.06).add(ell((.075,1.400,1.735),(.095,.080,.085)),'head',.035).add(ell((.190,1.520,1.300),(.110,.130,.140)),'head',.06)
s.add(tube([(.050,1.765,1.480),(.135,1.800,1.420),(.255,1.790,1.290)],[.040,.056,.026],9),'head',.03).cut(ell(tuple(E+V(.02,0,.04)),(.085,.068,.075)),.016).add(lid(E,ER,1,.014,(-.56,1,-.02),.019),'head',.007).add(lid(E,ER,0,.040,None,.018),'head',.008)
s.cut(ell((.088,1.440,1.810),(.030,.022,.040),rot(0,0,.5)),.010).groove(tube([(0,1.440,1.840),(0,1.385,1.830),(0,1.345,1.790)],[.001]*3,7),.014,.012).cut(tube([(0,1.335,1.790),(.085,1.330,1.750),(.150,1.365,1.640),(.165,1.420,1.540)],[.016]*4,10),.010)
s.add(tube([(0,1.290,1.300),(0,1.275,1.520),(0,1.290,1.670)],[.130,.115,.080],9,((0,1,0),.70)),'jaw',.03)
s.add(tube([(.240,1.600,1.060),(.400,1.560,1.060),(.540,1.470,1.090)],[.060,.088,.020],9,((0,.3,1),.45)),'head',.03)
for bn,zo,zk,zf in (('f*',.560,.620,.640),('b*',-.600,-.720,-.590)):
    s.add(cap((.391,1.000,zo),(.410,.620,zk),.225,.150),bn,.06).add(cap((.410,.620,zk),(.420,.240,zf),.140,.118),bn,.05).add(ell((.412,.600,zk+.03),(.150,.140,.155)),bn,.04)
hu=T('huf','#f0a92c',.0100,1900,True,.24,1,src='#ffd86a')
for bn,zf in (('f*',.640),('b*',-.590)):
    for q in (-1,1): hu.add(tube([(.420+q*.070,.215,zf+.010),(.420+q*.085,.110,zf+.060),(.420+q*.088,.045,zf+.120)],[.090,.105,.100],8),bn,.0)
    hu.add(reif((.420,.265,zf-.005),V(0,1,0),.120,.036),bn,.012)
# ---------- Wolkenwolle ----------
w=T('wolle','#eef4ff',.0155,11000,False,.80,src='#c8d8fa',tau=.06)
w.add(ell((0,1.270,.420),(.520,.470,.500)),'body').add(ell((0,1.230,-.400),(.520,.480,.600)),'body',.10).add(ell((0,1.560,.820),(.330,.330,.240)),'body',.08)
PU=[]
n_=54
for i in range(n_):
    v=1-(i+.5)/n_*1.86; a=i*2.39996; h_=np.sqrt(max(0,1-v*v)); d_=V(h_*np.sin(a),v,h_*np.cos(a)); c_=V(0,1.300,-.040)+d_*V(.555,.500,.930); r_=.215+.050*np.sin(i*7.3)+.03*(v>0)
    if c_[2]>.72 and abs(c_[0])<.32 and c_[1]>1.35: continue
    PU.append((c_,r_,d_)); w.add(ell(tuple(c_),(r_,r_*.94,r_)),'body',.030)
for x,y,zz,r_ in ((.34,1.62,.80,.18),(-.34,1.62,.80,.18),(.30,1.32,.98,.17),(-.30,1.32,.98,.17),(0,1.16,1.02,.20),(.16,1.02,.90,.17),(-.16,1.02,.90,.17),(0,1.84,.78,.20),(.20,1.86,.62,.19),(-.20,1.86,.62,.19)): w.add(ell((x,y,zz),r_),'body',.030)
for x,y,zz,r_ in ((0,1.985,1.190,.140),(.085,1.930,1.290,.100),(-.085,1.935,1.290,.100),(.03,1.870,1.390,.075),(-.05,1.985,1.060,.120),(.06,2.040,1.100,.100)): w.add(ell((x,y,zz),r_),'head',.022)
for zz,bo,r_ in ((-1.050,'tail',.190),(-1.240,'tail',.170),(-1.400,'tail2',.130)): w.add(ell((0,1.290-.02*(zz<-1.2),zz),r_),bo,.03)
w.add(ell((.10,1.360,-1.260),.105),'tail',.02).add(ell((-.09,1.20,-1.330),.100),'tail2',.02)
for sd in (1,-1): # Wollstulpen an den Beinen
    for bn,zk in (('f',.620),('b',-.715)):
        for k in range(6): a=k*pi/3+.3; w.add(ell((sd*(.410+.110*np.sin(a)),.500+.020*(-1)**k,zk+.110*np.cos(a)),(.092,.086,.092)),bn+'LR'[sd<0],.02)
for c_,r_,d_ in PU[::2]: # eingedrehte Wirbel
    u1=nz(np.cross(d_,V(0,1,.01))); u2=np.cross(d_,u1); P_=[tuple(c_+d_*r_*(.97-.10*(k/9))+ (u1*np.cos(k*.95)+u2*np.sin(k*.95))*r_*.075*k*.9) for k in range(8)]; w.groove(tube(P_,[.001]*8,18),.032,.018)
# ---------- Schneckenhörner ----------
ho=T('horn','#e9b04a',.0120,5200,True,.34,src='#e0a83a',tau=.02); tt=np.linspace(0,1,12); HP=[(.120,1.760,1.120)]+[(.185+.645*t**.66,1.660+(.370-.200*t)*np.cos(5.9*t**.92-.55),1.010-(.400-.215*t)*np.sin(5.9*t**.92-.42)) for t in tt]; HR=[.120]+[.138*(1-t)**.66+.010 for t in tt]; tt=np.linspace(0,1,13)
ho.add(tube(HP,HR,44),'head',0); C=curve(HP,60); _R=np.interp(np.linspace(0,1,60),tt,HR)
for i in range(3,56,3): ho.groove(reif(tuple(C[i]),nz(C[i+1]-C[i-1]),float(_R[i]),.001),.026*min(1,_R[i]/.1),.018*min(1,_R[i]/.08+.3))
bz=T('blitz','#8cf2ff',.0085,2800,False,.15,0,1.0,src='#7ae8ff')
for sd in (1,-1): # Blitzrisse außen auf dem Horn
    P_=[]
    for j,i in enumerate(range(6,46,4)): o=nz(V(.95,.25*np.sin(j*2.1),.3*np.cos(j*1.7))); ta=nz(C[i+1]-C[i-1]); o=nz(o-ta*(o@ta)); b_=np.cross(ta,o); q=C[i]+o*_R[i]*.97+b_*_R[i]*.42*(-1)**j; P_.append((sd*q[0],q[1],q[2]))
    for a_,b_,r0 in zip(P_,P_[1:],np.linspace(.026,.010,len(P_))): bz.add(cap(a_,b_,r0,r0*.8),'head',.004)
# ---------- Augen, Brauen, Maul ----------
T('auge','#eaffff',.0052,800,True,.05,0,.45,src='#7ae8ff').add(ell(tuple(E),ER),'head')
br=T('braue','#d8e6ff',.0080,700,True,.7,src='#ffffff'); br.add(tube([(.050,1.790,1.520),(.150,1.835,1.460),(.265,1.825,1.330),(.310,1.790,1.230)],[.030,.050,.044,.008],11),'head',.01)
mu=T('mund','#2a1836',.0100,250,True,.5,src='#1c2440'); mu.add(ell((0,1.335,1.600),(.110,.030,.140)),'head',0)
z=T('zahn','#f6ecd2',.0070,500,True,.22,src='#f4f8ff'); z.add(box((.034,1.268+.065,1.765),(.030,.050,.018),.012),'jaw',0).add(box((.094,1.325,1.735),(.026,.040,.018),.012,rot(0,.4,0)),'jaw',0)
ba=T('bart','#dfe9ff',.0100,900,False,.7,src='#c8d8fa'); ba.add(tube([(0,1.225,1.560),(0,1.080,1.600),(.03,.930,1.560),(-.02,.840,1.500)],[.080,.085,.055,.006],11),'jaw',0).add(tube([(.055,1.235,1.500),(.10,1.100,1.520),(.085,1.000,1.480)],[.060,.055,.005],8),'jaw',.02).add(tube([(-.055,1.235,1.500),(-.10,1.110,1.525),(-.11,1.010,1.480)],[.060,.055,.005],8),'jaw',.02)
# ---------- Halskette mit Sturmglocke ----------
go=T('gold','#f0a92c',.0090,3000,False,.20,1,src='#ffd86a')
for k in range(15):
    a=-1.35+k*2.7/14; q=V(np.sin(a)*.470,1.290-.300*np.cos(a)**2+.10*(1-np.cos(a)),.640+.560*np.cos(a)); ta=nz(V(np.cos(a)*.47,.5*np.sin(a)*np.cos(a),-np.sin(a)*.56)); o=V(0,1,0) if k%2 else nz(np.cross(ta,V(0,1,0)))
    go.add(custom(lambda p,q=q,ta=ta,o=o:(lambda u,v,w_:np.sqrt((np.hypot(np.maximum(np.abs(u)-.022,0),v)-.040)**2+w_**2)-.0165)((p-q)@ta,(p-q)@o,(p-q)@np.cross(ta,o)),tuple(q),.085),'body',0)
BE=V(0,.855,1.210); go.add(custom(lambda p:(lambda r,y:np.maximum(np.abs(r-np.interp(y,[-.13,-.09,.0,.08,.125],[.165,.140,.118,.095,.02]))-.016,np.abs(y)-.13))(np.hypot(p[...,0]-BE[0],p[...,2]-BE[2]),p[...,1]-BE[1]),tuple(BE),.22),'body',0).add(reif(tuple(BE+V(0,-.118,0)),V(0,1,0),.160,.024),'body',.01).add(reif(tuple(BE+V(0,.150,0)),V(0,0,1),.036,.014),'body',.006)
bz.add(ell(tuple(BE+V(0,-.145,0)),(.055,.060,.055)),'body',0)
# ---------- Blitzableiter, schief im Rücken ----------
ei=T('eisen','#6f7690',.0085,1600,False,.34,1,src='#5a6690'); q0=V(-.140,1.700,-.300); dr=nz(V(-.34,1,-.28)); ei.add(tube([tuple(q0),tuple(q0+dr*.30+V(.02,0,0)),tuple(q0+dr*.62+V(-.02,.0,.02)),tuple(q0+dr*.86)],[.030,.028,.026,.030],10),'body',0)
K_=q0+dr*.50; u1=nz(np.cross(dr,V(0,0,1))); u2=np.cross(dr,u1)
for a in (0,pi/2): d_=u1*np.cos(a)+u2*np.sin(a); ei.add(cap(tuple(K_-d_*.15),tuple(K_+d_*.15),.018),'body',.006)
go.add(ell(tuple(q0+dr*.90),.052),'body',0).add(tube([tuple(q0+dr*.92),tuple(q0+dr*1.02),tuple(q0+dr*1.14)],[.034,.022,.004],7),'body',.006); [go.add(tube([tuple(K_+u1*.15*sg),tuple(K_+u1*.20*sg+u2*.02),tuple(K_+u1*.25*sg)],[.016,.034,.004],6,(tuple(u2),.4)),'body',.004) for sg in (1,-1)]
def zacken(Q,r,bo):
    for a_,b_,k in zip(Q,Q[1:],np.linspace(1,.45,len(Q)-1)): bz.add(cap(a_,b_,r*k,r*k*.72),bo,.005)
t0=q0+dr*1.10; zacken([tuple(t0),tuple(t0+V(.10,-.10,.10)),tuple(t0+V(.04,-.22,.13)),tuple(t0+V(.16,-.36,.22))],.022,'body'); zacken([tuple(t0),tuple(t0+V(-.10,-.05,-.08)),tuple(t0+V(-.08,-.20,-.16)),tuple(t0+V(-.20,-.32,-.18))],.020,'body')
for x,zz,L in ((.24,.18,.30),(-.20,-.10,.34),(.16,-.46,.28),(-.24,-.62,.24)): zacken([(x,.780,zz),(x+.06,.780-L*.33,zz+.03),(x-.03,.780-L*.45,zz),(x+.03,.780-L,zz+.02)],.030,'body') # Blitze aus dem Bauch
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1)
    if n=='haut': c=lay(c,(1-q)*.35,(.62,.58,.82)); c=lay(c,np.clip((.55-y)/.4,0,1)*.50,(.55,.55,.75)); c=lay(c,blob(p,tuple(E),(.13,.11,.12))*.6,(.42,.42,.75)); c=lay(c,blob(p,(0,1.72,1.52),(.07,.16,.18))*.55,(1.5,1.5,1.35)); c=lay(c,blob(p,(0,1.44,1.72),(.24,.17,.20))*.75,(1.75,1.55,1.35)); c=lay(c,blob(p,(.55,1.48,1.10),(.16,.10,.05))*.6,(1.6,1.1,1.2))
    elif n=='wolle': f_=np.clip((1.42-y+.18*np.sin(p[:,:1]*7)*np.sin(p[:,2:3]*6))/.62,0,1)*(p[:,1:2]>.72); f_=f_*f_*(3-2*f_); c=lay(c,f_,(.36,.42,.66)); c=lay(c,(1-q)*.35,(.66,.70,.94)); c=lay(c,blob(p,(.40,1.72,.62),(.5,.35,.5))*.0,(1,1,1)); c=lay(c,np.clip((.72-y)/.1,0,1)*.45,(.62,.68,.90))
    elif n=='horn': d_=np.abs(p[:,0:1]); c=lay(c,np.clip((d_-.35)/.4,0,1)*.65,(.62,.42,.40)); c=lay(c,(1-q)*.35,(.72,.55,.62))
    elif n=='bart': c=lay(c,np.clip((1.1-y)/.25,0,1)*.6,(.62,.70,.95))
    return c
auge=lambda p:augen(p,E,ER,'#22c8ff',(.25,-.08,1),.20,'#eefcff')
OFFEN={'haut','wolle'}
STOFF=dict(haut='haut',huf='gold',wolle='stoff',horn='horn',blitz='glut',braue='haar',mund='haut',zahn='horn',bart='haar',gold='gold',eisen='eisen')
DICHTE=dict(auge=1.6,mund=.4)
wichtig=lambda p:(p[:,1]>1.28)&(p[:,1]<1.95)&(np.abs(p[:,0])<.34)&(p[:,2]>1.18)
SCHATTEN=(.14,.14,.32)
