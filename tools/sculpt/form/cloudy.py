# Cloudy (Gegner): kleine Gewitterwolke mit großer Wut. Wolkenwirbel, buschige Sturmbrauen, Blitzzähne, geladene Blitze statt Beinen, Kupferkrone
from mob import *
S,T=neu(); E=V(.168,1.325,.395); ER=.086
s=T('wolke','#7f92cc',.0100,8200,True,.72,src='#8a9ac0',tau=.06)
for c,r,k in (((0,1.245,.02),(.44,.31,.36),0),((.400,1.200,-.02),(.235,.215,.235),.06),((.235,1.475,-.02),(.235,.215,.235),.06),((0,1.560,-.06),(.240,.215,.230),.06),((.255,1.110,.150),(.190,.160,.175),.06),((0,1.110,.190),(.200,.165,.190),.06),((.270,1.270,-.270),(.245,.225,.215),.06),((0,1.330,-.330),(.240,.230,.215),.06),((.220,1.020,-.120),(.190,.140,.190),.05)): s.add(ell(c,r),'body',k)
ws=T('wirbel','#c3d2ff',.0092,5200,False,.72,src='#b0bfe0',tau=.05)
def wirbel(q,r,w,T_=ws): # Wolkenschnecke auf der Fläche
    q,g=s.auf(q,0); u=nz(np.cross(g,V(.1,1,.05))); v=np.cross(g,u); P=[];R_=[]
    for i in range(19): t=i/18; a=(t*2*pi*1.35+.6)*w; k=r*(1-.88*t); P.append(tuple(s.auf(tuple(q+(u*np.sin(a)+v*np.cos(a))*k),.010+.030*t)[0])); R_.append(r*(.12+.26*min(1,t*4)) if t<.25 else r*(.38-.08*t))
    T_.add(tube(P,R_,26),'body',.010)
for q,r,w in (((.520,1.260,.14),.125,1),((-.520,1.240,.14),.125,-1),((.300,1.600,.08),.115,1),((-.300,1.600,.08),.115,-1),((.02,1.72,.06),.110,1),((.40,1.03,.20),.085,-1),((-.40,1.03,.20),.085,1),((.36,1.36,-.42),.125,-1),((-.36,1.36,-.42),.125,1),((0,1.50,-.48),.130,1),((0,1.16,-.44),.100,-1)): wirbel(q,r,w)
auge(s,T,E,ER,.006,(-.75,1,0),.054,'#fffbe0',.020,.010,'body')
br=T('braue','#35407e',.0085,2600,False,.7,src='#3a4670',tau=.03)
for sd in (-1,1):
    for i in range(6): t=i/5; br.add(zot((sd*(.045+.235*t),1.412+.075*t,.470-.085*t),(sd*(.55+.7*t),.10+.75*t,.25),(0,.5,1),.145-.03*abs(t-.4),.046,.6),'body',.014)
s.cut(tube([(0,1.135,.420),(.090,1.140,.405),(.175,1.185,.345)],[.056,.050,.014],9),.016); mu=T('mund','#1c1c48',.0078,500,True,.5,src='#24304e'); mu.add(ell((0,1.140,.310),(.180,.075,.070)),'body')
z=T('blitz','#ffe02a',.0068,4600,False,.2,0,.95,src='#ffe23a')
for x,o in ((.035,-1),(.110,-1),(-.035,-1),(-.110,-1),(.072,1),(-.072,1),(0,1)): zz=.412-.9*x*x; z.add(tube([(x,1.140-o*.052+.5*x*x*4,zz),(x,1.140+o*.010+x*x*2,zz+.006)],[.026,.003],4,((0,0,1),.7)),'body',0)
# ---------- Blitze als Beine ----------
def blitz(P,w,bo,t=.026): # gezackter flacher Blitz in der x/y-Ebene
    C_=V(*P[0]); z.add(custom(lambda p:smax(poly2(p[...,0],p[...,1],[(a,b) for a,b in P[1]]),np.abs(p[...,2]-C_[2])-t,.010),(float(np.mean([a for a,_ in P[1]])),float(np.mean([b for _,b in P[1]])),C_[2]),w),bo,0)
Z=[(-.075,.30),(.085,.30),(.035,.07),(.110,.085),(-.045,-.36),(-.005,-.06),(-.085,-.075)]
for bo,x,y_,g in (('t0',-.240,.800,.80),('t1',0,.755,1.02),('t2',.240,.800,.80)): blitz(((x,y_,0),[(x+a*g*(-1 if x<0 else 1),y_+b*g) for a,b in (Z if x>=0 else Z)][::(-1 if x<0 else 1)]),.42*g,bo,.030*g)
# ---------- Kupferkrone als Blitzfänger ----------
ku=T('kupfer','#e08a42',.0070,2400,False,.28,1,src='#6a7aa8'); C=V(.030,1.765,-.050); AX=nz((.14,1,.05)); u0=nz(np.cross(AX,V(0,0,1))); v0=np.cross(AX,u0)
ku.add(custom(lambda p:(lambda q:(lambda y,a,l:smax(np.abs(l-.135-.10*np.clip(y,0,.2))-.0135,np.maximum(-.035-y,y-.045-.070*np.abs(((a*5/(2*pi))%1)-.5)*2),.007)*.85)(q@AX,np.arctan2(q@u0,q@v0),np.hypot(q@u0,q@v0)))(p-C),tuple(C),.22),'body',0).add(reif(tuple(C-AX*.030),AX,.137,.018),'body',0)
for i in range(5): a=(i+0)*2*pi/5; d=u0*np.sin(a)+v0*np.cos(a); z.add(ell(tuple(C+d*.152+AX*.128),(.024,.024,.024)),'body',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='wolke': c=lay(c,np.clip((1.20-y)/.30,0,1)*.65,(.52,.50,.78)); c=lay(c,np.clip((y-1.38)/.35,0,1)*.5,(1.30,1.25,1.15)); c=lay(c,(1-q)*.25,(.7,.68,.9)); c=lay(c,blob(p,tuple(E),(.13,.11,.12))*.4,(.5,.45,.7)); c=lay(c,np.clip((1.02-y)/.08,0,1)*.45,(1.6,1.5,.8))
    elif n=='wirbel': c=lay(c,np.clip((1.20-y)/.30,0,1)*.5,(.62,.62,.88)); c=lay(c,(1-q)*.3,(.72,.74,.95))
    elif n=='blitz': c=lay(c,np.clip((.80-y)/.4,0,1)*.5,(1.02,.72,.5))
    return c
auge=lambda p:augen(p,E,ER,'#ffd21e',(-.10,-.10,1),.20,'#fffbe0')
OFFEN={'mund'}
STOFF=dict(wolke='haar',wirbel='haar',braue='haar',mund='haut',blitz='glut',kupfer='gold')
DICHTE=dict(auge=1.5,mund=.4,wolke=.8)
wichtig=lambda p:(p[:,2]>.27)&(p[:,1]>1.06)&(p[:,1]<1.50)&(np.abs(p[:,0])<.30)
SCHATTEN=(.12,.12,.34)
