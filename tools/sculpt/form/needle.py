# Needle (Gegner): Nadelwichtel. Ganz aus Stoffresten genäht, Garnrolle als Hut, Scherenbrosche, Maßband-Schal, reitet den Stich mit Riesennadel
from mob import *
S,T=neu(); EB=(.494,.765,0); H=(.700,.618,0); U,N=arm(EB,H); SH=(.250,.935,0); E=V(.092,1.275,.195); ER=.054
s=T('sack','#f2cf8e',.0074,4600,True,.85,src='#f4dca8',tau=.03)
s.add(ell((0,1.255,-.005),(.225,.215,.205)),'head').add(ell((.105,1.180,.105),(.105,.080,.085)),'head',.04).add(cap((0,.95,0),(0,1.12,0),.095),'body',.03)
s.add(tube([(.014,1.345,.200),(.090,1.370,.195),(.165,1.335,.120)],[.024,.036,.012],8),'head',.016); auge(s,T,E,ER,.006,(-.60,1,0),.036,'#fffbe0',.015)
s.add(cap(EB,tuple(V(*H)-U*.06),.062,.056),'fore*',0); faust(s,None,H,U,N,.56)
n_=T('nase','#ff5a5e',.0060,500,True,.5,src='#d1bd90'); n_.add(tube([(0,1.235,.190),(0,1.225,.285),(0,1.245,.350)],[.036,.040,.034],7),'head',.0)
fa=T('faden','#5a2436',.0052,2600,False,.7,src='#8a6a3a'); M=curve([(-.125,1.150,.150),(-.06,1.105,.195),(0,1.100,.205),(.06,1.105,.195),(.125,1.150,.150)],40)
fa.add(tube([tuple(q+V(0,0,.008)) for q in M[::4]],[.0075]*len(M[::4]),18),'head',0)
for i in range(7): q=V(*M[int((i+.5)/7*39)]); fa.add(cap(tuple(q+V(0,-.024,.010)),tuple(q+V(0,.024,.012)),.0065),'head',0)
for sd in (-1,1): fa.add(tube([(sd*.010,1.315,.215),(0,1.40,.16)],[.004,.004],3),'head',0) if False else None
# ---------- Flickenwams ----------
j=T('wams','#6a4af0',.0080,5600,True,.75,src='#5a4ac8',tau=.03); j.add(ell((0,.770,0),(.215,.240,.180)),'body').add(ell((0,.610,.005),(.215,.160,.180)),'body',.06).add(ell(SH,(.100,.098,.100)),'arm*',.05).add(cap(SH,EB,.082,.088),'arm*',.05)
j.add(custom(lambda p:smax(np.abs(np.sqrt((p[...,0]/(.220+.24*np.clip(.60-p[...,1],0,1)))**2+((p[...,2]-.003)/(.190+.22*np.clip(.60-p[...,1],0,1)))**2)-1)*.2-.016,smax(p[...,1]-.60,.405+.055*np.abs(np.sin(np.arctan2(p[...,0],p[...,2])*4))-p[...,1],.01),.010)*.75,(0,.50,0),.36),'hip',0)
h=T('hose','#3a2aa0',.0076,2600,True,.75,src='#3a2f8a',tau=.02); h.add(cap((.094,.480,0),(.128,.290,.005),.094,.078),'leg*',0).add(cap((.130,.28,0),(.134,.13,0),.072,.062),'shin*',.02)
sc=T('schuh','#ff5a7a',.0070,2400,True,.55,src='#2a2060',tau=.02); sc.add(tube([(.135,.060,-.055),(.140,.060,.070),(.146,.062,.190),(.148,.130,.265),(.148,.170,.240)],[.066,.074,.062,.036,.022],12,((0,1,0),.75)),'shin*').add(reif((.135,.125,-.005),V(0,1,0),.066,.022),'shin*',.006)
b=T('glocke','#ffc63a',.0056,1900,True,.22,1,src='#ffd86a'); b.add(ell((.148,.175,.228),(.030,.030,.030)),'shin*',0)
for i in range(3): b.add(zyl((0,.860-.085*i,.180-.003*i),(0,.05,1),.026,.026,.008,.005),'body',0)
# ---------- Maßband ----------
mb=T('massband','#ffe04a',.0066,2400,False,.5,src='#ffd86a')
mb.add(tube([(np.sin(a)*.150,1.020+.014*np.sin(a*2),np.cos(a)*.140) for a in np.linspace(0,2*pi,21)],[.046]*21,26,((0,1,0),1.)),'body',0)
mb.cut(tube([(np.sin(a)*.200,1.020,np.cos(a)*.188) for a in np.linspace(0,2*pi,21)],[.022]*21,26),.006) if False else None
mb.add(tube([(.09,1.01,.125),(.13,.90,.200),(.125,.76,.225),(.140,.62,.235)],[.044]*4,10,((.3,.1,1),.18)),'body',0).add(tube([(-.06,1.01,.135),(-.10,.92,.195),(-.115,.83,.205)],[.044]*3,8,((-.3,.1,1),.18)),'body',0)
# ---------- Gürtel mit Schere und Nadelkissen ----------
le=T('leder','#5a2c3a',.0070,1500,False,.55,src='#4a2c1a'); le.add(band((0,.605,.005),.236,.204,.032,.016),'body',0)
st=T('stahl','#cfdcf6',.0058,3400,False,.2,1,src='#9aa4b4'); SQ=V(-.170,.560,.190)
for o in (-1,1): b_=V(SQ[0]+o*.030,SQ[1]+.075,SQ[2]-.005); st.add(reif(tuple(b_),nz((-.45,0,1)),.026,.010),'body',0).add(tube([tuple(b_+V(0,-.03,0)),tuple(SQ),tuple(SQ+V(-o*.018,-.085,.020)),tuple(SQ+V(-o*.010,-.150,.030))],[.010,.015,.014,.003],8,((-.45,0,1),.5)),'body',.002)
ki=T('kissen','#ff4a5e',.0066,900,False,.75,src='#e8476a'); K=V(.215,.600,.110); ki.add(ell(tuple(K),(.072,.062,.072)),'body',0)
for a,c_ in ((0,1),(1.3,1),(2.6,1),(3.9,1),(5.2,1)): d=nz((.5+np.sin(a)*.6,.9,np.cos(a)*.6+.2)); st.add(cap(tuple(K+d*.05),tuple(K+d*.115),.005),'body',0); b.add(ell(tuple(K+d*.120),(.015,.015,.015)),'bodyL' if False else 'body',0) if False else ki.add(ell(tuple(K+d*.120),(.016,.016,.016)),'body',0)
# ---------- Garnrollenhut ----------
ho=T('holz','#d8954a',.0070,2200,False,.55,src='#d8a86a'); HC=V(.02,1.440,-.015); HX=nz((.12,1,-.14)); ho.add(zyl(tuple(HC),tuple(HX),.268,.250,.026,.014),'head',0).add(zyl(tuple(HC+HX*.400),tuple(HX),.235,.262,.026,.014),'head',0).cut(zyl(tuple(HC+HX*.430),tuple(HX),.050,.050,.05,.006),.006)
ga=T('garn','#ff3a6e',.0072,3600,False,.65,src='#e8476a',tau=.02); u0=nz(np.cross(HX,V(0,0,1))); v0=np.cross(HX,u0)
ga.add(custom(lambda p:(lambda q,y:smax(np.hypot(q@u0,q@v0)-.205-.022*np.cos((y-.2)*9)-.008*np.abs(np.sin((y+.012*np.arctan2(q@u0,q@v0)/pi)*88)),np.abs(y-.200)-.178,.008)*.7)(p-HC,(p-HC)@HX),tuple(HC+HX*.2),.33),'head',0)
q0=HC+HX*.12+v0*-.0+u0*.0; ga.add(tube([tuple(HC+HX*.08+V(.215,0,.03)),tuple(HC+V(.285,-.03,.05)),tuple(HC+V(.300,-.20,.02)),tuple(HC+V(.330,-.32,-.03)),tuple(HC+V(.300,-.42,-.05))],[.012]*5,18),'head',0)
# ---------- Riesennadel ----------
W,ul,nl=waffe(H,U,N,True); st.add(tube([W(0,0,-.57),W(0,0,-.30),W(0,0,.5),W(0,0,1.27)],[.026,.030,.024,.002],16),'off',0).add(tube([W(0,.034*np.sin(a),-.50+.095*np.cos(a)) for a in np.linspace(0,2*pi,17)],[.014]*17,20),'off',.006).cut(ell(W(0,0,-.50),(.03,.022,.062)),.004)
ga.add(tube([W(.01,0,-.46),W(.09,.06,-.50),W(.13,.10,-.38),W(.05,.13,-.24),W(-.02,.10,-.10),W(.05,.16,.02)],[.011]*6,22),'off',0); le.add(tube([W(0,0,z_) for z_ in (-.11,-.05,0,.05,.11)],[.032]*5,12,None,.14,3,(1,0,0),14),'off',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='sack': k=(np.abs(np.sin(y*150))<.22)|(np.abs(np.sin(p[:,:1]*150))<.22); c=lay(c,k*.25,(.75,.62,.55)); c=lay(c,(1-q)*.35,(.80,.60,.58)); c=lay(c,blob(p,(.140,1.185,.13),(.055,.040,.06))*.8,(1.1,.62,.62)); c=lay(c,blob(p,tuple(E),(.085,.075,.08))*.4,(.62,.45,.55))
    elif n=='wams':
        ix=np.floor((p[:,:1]+.01)/.115); iy=np.floor((y+.02)/.120); h_=np.modf(np.abs(np.sin(ix*12.9+iy*78.2+np.sign(z_)*3.3))*437.5)[0]; P_=np.array([[.42,.29,.94],[.16,.62,.92],[.98,.42,.55],[.42,.29,.94],[.99,.74,.24]]); c=P_[np.clip((h_[:,0]*5).astype(int),0,4)]*(.72+.33*q); ex=np.abs(((p[:,:1]+.01)/.115)%1-.0); ey=((y+.02)/.120)%1; e=(np.minimum(ex,1-ex)<.06)|(np.minimum(ey,1-ey)<.06); c=np.where(e,np.array([1.,.93,.76])*(.7+.3*q),c)
    elif n=='hose': k=(np.sin(y*120)>.2); c=np.where(k,np.array([.52,.40,.98])*(.75+.25*q),c)
    elif n=='massband': t=(y*30+p[:,:1]*12)%1; c=np.where((t<.22),np.array([.18,.10,.24]),c); c=lay(c,(1-q)*.2,(.85,.65,.5))
    elif n=='garn': c=lay(c,(1-q)*.3,(.7,.45,.7))
    return c
auge=lambda p:augen(p,E,ER,'#3a8aff',(.10,-.05,1),.26,'#fffbe0')
OFFEN={'wams'}
STOFF=dict(sack='stoff',nase='stoff',faden='stoff',wams='stoff',hose='stoff',schuh='stoff',glocke='gold',massband='stoff',leder='leder',stahl='eisen',kissen='stoff',holz='holz',garn='stoff')
DICHTE=dict(auge=1.5)
wichtig=lambda p:(p[:,1]>1.06)&(p[:,1]<1.40)&(np.abs(p[:,0])<.19)&(p[:,2]>.08)&(p[:,2]<1)
SCHATTEN=(.18,.10,.24)
