# Ramling (Gegner): Wolkenlamm mit Sturmhörnern. Fell aus geringelten Wolkenlocken, blaues Gesicht, trotziger Blick, goldene Glocke, Blitz am Schwanz
from mob import *
S,T=neu(); E=V(.108,.800,.740); ER=.062
s=T('haut','#4a5a9a',.0076,5200,True,.5,src='#5a6488',tau=.03)
s.add(ell((0,.780,.590),(.165,.160,.170)),'head').add(tube([(0,.740,.680),(0,.680,.800),(0,.650,.850)],[.130,.110,.098],8),'head',.05).add(ell((0,.700,.900),(.080,.058,.050)),'head',.03)
s.add(tube([(.016,.872,.755),(.100,.890,.760),(.170,.858,.680)],[.026,.036,.014],8),'head',.018); auge(s,T,E,ER,.010,(-.60,1,0),.042,'#f4f8ff')
for sd in (-1,1): s.cut(ell((sd*.034,.708,.948),(.014,.010,.016)),.006)
s.add(tube([(.150,.850,.560),(.260,.860,.540),(.350,.800,.560)],[.034,.050,.008],8,((0,.5,1),.42)),'head',.014)
k=T('kiefer','#4a5a9a',.0080,500,True,.5,src='#5a6488'); k.add(ell((0,.612,.820),(.078,.036,.095)),'jaw')
for b_,zz in (('f*',.270),('b*',-.290)): s.add(tube([(.165,.480,zz),(.168,.300,zz+.02),(.166,.200,zz),(.166,.110,zz+.01)],[.088,.060,.048,.054],9),b_,.0)
hu=T('huf','#ffc23a',.0066,1500,True,.25,1,src='#5a6488')
for b_,zz in (('f*',.280),('b*',-.280)): hu.add(zyl((.166,.055,zz+.015),(0,1,-.18),.082,.060,.055,.014),b_,0).cut(box((.166,.02,zz+.10),(.008,.06,.05),.004),.006)
# ---------- Wolkenfell ----------
w1=T('fell','#ffffff',.0100,7200,False,.7,src='#f4f6ff',tau=.05); w2=T('fell2','#cfdcff',.0095,3600,False,.7,src='#dce6fa',tau=.05)
w1.add(ell((0,.650,-.010),(.285,.255,.420)),'body')
def locke(q,g,r,w,T_,bo,k=.014):
    g=nz(g); u=nz(np.cross(g,V(.1,1,.05))); v=np.cross(g,u); q=V(*q); P=[];R_=[]
    for i in range(13): t=i/12; a=t*2*pi*1.35*w+q[0]*9+q[2]*7; kk=r*(1-.85*t); P.append(tuple(q+(u*np.sin(a)+v*np.cos(a))*kk+g*(.004+.055*t))); R_.append(r*(.46-.06*t))
    T_.add(tube(P,R_,20),bo,k)
B_=V(0,.650,-.010); R_=V(.290,.262,.420); N_=46
for i in range(N_):
    v=1-2*(i+.5)/N_; a=i*2.39996; kk=np.sqrt(1-v*v); d=V(np.cos(a)*kk,v,np.sin(a)*kk)
    if d[1]<-.62: continue
    q=B_+d*R_; locke(q,d/R_,.100+.018*np.sin(i*3.1),1 if i%2 else -1,w2 if i%4==1 else w1,'body')
for a in (-2.4,-1.5,-.75,0,.75,1.5,2.4): d=V(np.sin(a),np.cos(a),0); locke((d[0]*.155,.790+d[1]*.125,.560),(d[0],d[1],-.1),.075,1 if a>0 else -1,w1,'head')
for x,y_,zz in ((0,.955,.690),(-.075,.945,.660),(.080,.945,.655),(.0,.900,.745)): locke((x,y_,zz),(x*3,.8,.7),.062,1 if x>0 else -1,w1 if x else w2,'head')
for sd in (-1,1):
    for b_,zz in (('f',.270),('b',-.290)): 
        for a in (0,1.57,3.14,4.71): d=V(np.sin(a),0,np.cos(a)); locke((sd*.166+d[0]*.055,.345,zz+d[2]*.055),d+V(0,-.2,0),.058,1,w1,b_+'LR'[sd<0],.010)
# ---------- Hörner mit Goldringen ----------
ho=T('horn','#ffe2a0',.0074,3800,False,.38,src='#ffd86a'); go=T('gold','#ffc02e',.0060,1600,False,.2,1,src='#ffd86a'); gl=T('glut','#8af4ff',.0058,900,False,.1,0,.95,src='#5ac0ff')
for sd in (-1,1):
    P=[];r=[]
    for i in range(21): t=i/20; a=.2+t*2*pi*1.12; kk=.150*(1-.52*t); P.append((sd*(.130+.060*np.sin(min(t*2,1)*1.57)+.155*t),.845-.02*t+np.cos(a)*kk,.545-np.sin(a)*kk)); r.append(.064*(1-t)**.75+.004)
    ho.add(tube(P,r,42,None,.10,1),'head',0)
    for i in (3,7): go.add(reif(P[i],nz(V(*P[i+1])-V(*P[i-1])),r[i]*1.06,.013),'head',0)
    gl.add(ell(P[20],(.022,.022,.022)),'head',0)
# ---------- Halsband mit Glocke ----------
rb=T('band','#ff4a5e',.0068,1100,False,.5,src='#5a6488'); AX=nz((0,.35,1)); rb.add(reif((0,.700,.470),AX,.215,.030),'body',0)
go.add(custom(lambda p:(lambda q:smax(np.abs(np.hypot(np.hypot(q[...,0],q[...,2]),np.maximum(q[...,1],0))-.072-.022*np.clip(-q[...,1]/.06,0,1)**2)-.012,np.maximum(-.065-q[...,1],q[...,1]-.09),.008)*.8)(p-V(0,.455,.560)),(0,.455,.560),.12),'body',0).add(ell((0,.385,.560),(.024,.024,.024)),'body',0).add(reif((0,.540,.560),V(0,0,1),.020,.009),'body',0)
# ---------- Schwanz: Wölkchen mit Blitz ----------
s.sym=False; s.add(tube([(0,.650,-.380),(0,.680,-.540),(0,.700,-.680)],[.060,.046,.040],7),'tail',.0); s.sym=True
for i in range(6): a=i*1.047; d=V(np.sin(a),np.cos(a),0); locke((d[0]*.035,.690+d[1]*.035,-.720),d+V(0,0,-.35),.070,1 if i%2 else -1,w1 if i%2 else w2,'tail2')
ZZ=[(0,.720,-.760),(.050,.800,-.850),(-.030,.800,-.880),(.035,.930,-.990)]; [gl.add(cap(a_,b_,r_,r_*.6),'tail2',.004) for a_,b_,r_ in zip(ZZ,ZZ[1:],(.024,.022,.020))]
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='haut': c=lay(c,(1-q)*.35,(.62,.58,.82)); c=lay(c,blob(p,(0,.70,.90),(.13,.09,.10))*.7,(1.55,1.45,1.3)); c=lay(c,blob(p,tuple(E),(.09,.08,.085))*.45,(.5,.45,.65)); c=lay(c,((x>.20)&(y>.74)&(no[:,2:3]>.3))*.5,(1.9,1.2,1.25)); c=lay(c,np.clip((.20-y)/.08,0,1)*.5,(.6,.55,.8))
    elif n in('fell','fell2'): c=lay(c,(1-q)*.45,(.66,.74,1.0)); c=lay(c,q*.15,(1.04,1.03,1.0))
    elif n=='horn': c=lay(c,(1-q)*.35,(.78,.55,.5)); c=lay(c,np.clip((x-.28)/.10,0,1)*.45,(.62,.85,1.15))
    return c
auge=lambda p:augen(p,E,ER,'#ffc02a',(-.08,-.06,1),.24,'#f4f8ff')
OFFEN={'fell','fell2'}
STOFF=dict(haut='haut',kiefer='haut',huf='gold',fell='haar',fell2='haar',horn='horn',gold='gold',glut='glut',band='leder')
DICHTE=dict(auge=1.5,fell=.8)
wichtig=lambda p:(p[:,2]>.66)&(p[:,1]>.60)&(p[:,1]<.92)&(np.abs(p[:,0])<.19)
SCHATTEN=(.16,.18,.38)
