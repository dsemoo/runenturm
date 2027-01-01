# Lumber (Gegner): Holzfäller-Hüne. Gewaltiger Rauschebart mit Tannenzapfen, Karohemd, Fellmütze mit Ohrenklappen, Baumstamm auf dem Rücken, riesige Fälleraxt
from mob import *
S,T=neu(); EB=(.727,.962,0); H=(.971,.788,0); U,N=arm(EB,H); SH=(.410,1.135,0); E=V(.108,1.525,.200); ER=.052
s=T('haut','#eda274',.0076,4400,True,.5,src='#e0a078',tau=.035)
s.add(ell((0,1.500,0),(.250,.225,.225)),'head').add(tube([(0,1.530,.205),(0,1.480,.285),(0,1.450,.262)],[.040,.066,.044],8),'head',.018).add(ell((.150,1.440,.120),(.085,.065,.085)),'head',.04)
s.add(tube([(.018,1.598,.208),(.105,1.620,.212),(.185,1.590,.155)],[.024,.036,.014],8),'head',.018); auge(s,T,E,ER,.008,(-.60,1,0),.034)
s.add(ell((.250,1.480,-.01),(.034,.060,.045)),'head',.012).add(cap((0,1.25,0),(0,1.38,0),.130),'body',0)
s.add(cap(tuple(V(*EB)+U*.02),tuple(V(*H)-U*.06),.100,.092),'fore*',0); faust(s,None,H,U,N,.86)
# ---------- Bart ----------
b=T('bart','#a8501c',.0090,8200,True,.85,src='#8a4a1c',tau=.06)
for r_,(R1,y0,L,n_) in enumerate(((.190,1.395,.33,4),(.215,1.420,.40,4),(.195,1.360,.46,3))):
    for i in range(n_): a=(i+.25+.3*(r_%2))*(.44); d=V(np.sin(a),0,np.cos(a)); b.add(zot((d[0]*R1,y0+.045*a,d[2]*R1*.92+.030*r_),(d[0]*.34+.03,-1,.22-.10*a),tuple(d+V(0,0,.3)),L*(1-.22*a),.078-.006*r_,.62),'head',.020)
for i in range(2): b.add(tube([(.020+.01*i,1.425-.012*i,.285),(.105,1.400-.02*i,.285),(.190+.02*i,1.395+.03*i,.235),(.235+.02*i,1.440+.03*i,.185)],[.036,.046,.032,.006],11),'head',.014)
for i in range(3): b.add(zot((.050+.055*i,1.598+.008*i,.236-.020*i),(.85,.38,0),(0,.5,1),.100,.032),'head',.010)
mu=T('mund','#5a1826',.0066,250,True,.5,src='#2a1016'); mu.add(ell((0,1.368,.255),(.060,.026,.035)),'head')
za=T('zapfen','#8a5a34',.0062,700,False,.7,src='#6a3a1c'); Q=V(.085,1.10,.375)
for i in range(5):
    for j in range(5): a=j*1.257+i*.6; r=.030*np.sin((i+1)/5.5*pi)+.010; za.add(ell((Q[0]+np.sin(a)*r,Q[1]-.022*i,Q[2]+np.cos(a)*r),(.016,.011,.016)),'head',.004)
# ---------- Mütze ----------
m=T('muetze','#2f6a3c',.0082,2600,True,.8,src='#3a7a3a',tau=.035); f=T('pelz','#f2dcb8',.0088,5600,True,.9,src='#2a5a2a',tau=.05)
m.add(tube([(0,1.640,-.01),(0,1.780,-.02),(0,1.850,-.05)],[.255,.215,.080],8),'head',0).cut(box((0,1.44,.10),(.40,.20,.40),.01),.01)
for i in range(8): a=(i+.5)/8*pi; d=V(np.sin(a),0,np.cos(a)); f.add(ell((d[0]*.262,1.668+.015*np.cos(a),d[2]*.248-.005),(.072,.070,.072)),'head',.020)
for i in range(4): f.add(zot((.085*(i-.5)*.9+.02,1.690,.245-.02*i),(.25*(i-1),1,.1),(0,0,1),.110,.045),'head',.016)
m.add(tube([(.262,1.640,-.02),(.295,1.500,-.01),(.285,1.370,.01)],[.060,.078,.050],7,((1,0,0),.45)),'head',.015)
for yy,zz in ((1.56,.03),(1.48,-.05),(1.42,.05),(1.50,.06),(1.38,-.02)): f.add(ell((.272,yy,zz),(.045,.058,.050)),'head',.016)
# ---------- Karohemd, Hose, Träger ----------
h=T('hemd','#d83a30',.0086,6400,True,.75,src='#c83a34',tau=.05)
h.add(ell((0,.960,.010),(.435,.360,.285)),'body').add(ell((0,.740,.030),(.385,.230,.275)),'body',.08).add(ell(SH,(.185,.170,.180)),'arm*',.07).add(cap(SH,EB,.150,.125),'arm*',.05)
h.add(custom(lambda p:(lambda q,a:smax(np.abs(ln(q-(q@a)[...,None]*a)-.118)-.030,np.abs(q@a)-.050,.022))(p-(V(*EB)+U*.02),U),tuple(V(*EB)+U*.02),.16),'fore*',.01)
h.add(tube([(.030,1.290,.175),(.120,1.300,.150),(.165,1.290,.030)],[.030,.050,.045],8),'body',.015)
j=T('hose','#3a5cb0',.0086,4400,True,.75,src='#3a5a8a',tau=.045); j.add(ell((0,.580,.010),(.330,.130,.250)),'hip').add(cap((.190,.540,0),(.235,.310,.01),.165,.130),'leg*',.05); j.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]-.238,p[...,2]-.01)-.135)-.026,np.abs(p[...,1]-.290)-.034,.014),(.238,.290,.01),.18),'shin*',0)
l=T('leder','#5a3220',.0076,4200,False,.55,src='#5a3a20'); l.add(custom(lambda p:smax(np.abs(np.sqrt((p[...,0]/.378)**2+((p[...,2]-.018)/.290)**2)-1)*.3-.018,np.abs(p[...,1]-.660)-.048,.010),(0,.66,0),.42),'hip',0)
for sd in (-1,1): l.add(tube([(sd*.190,.690,.285),(sd*.210,.900,.305),(sd*.215,1.110,.245),(sd*.205,1.290,.090),(sd*.170,1.240,-.190),(sd*.110,.900,-.290),(sd*.120,.700,-.265)],[.040]*7,24,((0,.25,1),.42)),'body',0)
go=T('gold','#ffc23a',.0064,1200,False,.24,1,src='#ffc542'); go.add(box((0,.660,.315),(.080,.058,.018),.014),'hip',0).cut(box((0,.660,.335),(.046,.030,.02),.006),.004)
for sd in (-1,1): go.add(ell((sd*.196,.770,.322),(.030,.030,.016)),'body',0)
st_=T('stiefel','#6a3c24',.0084,2600,True,.5,src='#5a3a20',tau=.03); st_.add(cap((.240,.250,0),(.245,.110,.0),.125,.110),'shin*',0).add(tube([(.250,.075,-.06),(.256,.080,.120),(.262,.085,.290)],[.110,.118,.108],8,((0,1,0),.72)),'shin*',.03); so=T('sohle','#2a1a20',.0078,700,True,.6,src='#2d1d10'); so.add(box((.256,.024,.110),(.110,.026,.250),.024),'shin*',0)
# ---------- Stamm auf dem Rücken ----------
r=T('rinde','#7a4c30',.0095,2600,False,.9,src='#6a1a1e',tau=.03); A0,A1=V(-.420,1.420,-.400),V(.300,.640,-.380); AX=nz(A1-A0); r.add(zyl(tuple((A0+A1)/2),tuple(AX),.140,.150,float(ln(A1-A0))/2,.010),'body',0); u0=nz(np.cross(AX,V(0,0,1))); v0=np.cross(AX,u0)
for i in range(14): a=i*2*pi/14+.2*np.sin(i*5); o=u0*np.sin(a)+v0*np.cos(a); r.groove(cap(tuple(A0+o*.146),tuple(A1+o*.150),.001),.014,.020)
k_=T('kernholz','#f2c888',.0076,900,False,.7,src='#e4bc82'); k_.add(zyl(tuple(A0-AX*.004),tuple(AX),.122,.122,.016,.005),'body',0).add(zyl(tuple(A1+AX*.004),tuple(AX),.130,.130,.016,.005),'body',0); ast=(A0*.6+A1*.4)-V(0,0,.10)+V(-.05,0,0); r.add(tube([tuple(ast),tuple(ast+V(-.10,.05,-.10)),tuple(ast+V(-.14,.14,-.13))],[.052,.040,.034],6),'body',.02)
gr=T('gruen','#5cc04a',.0068,400,False,.5,src='#3a7a3a'); gr.add(zot(tuple(ast+V(-.14,.14,-.13)),(-.5,1,0),(0,0,-1),.11,.036,.3),'body',0).add(zot(tuple(ast+V(-.13,.13,-.13)),(.6,.8,0),(0,0,-1),.10,.032,.3),'body',0)
for t_ in (.22,.74): l.add(reif(tuple(A0*(1-t_)+A1*t_),AX,.156,.022,1.),'body',0)
# ---------- Axt ----------
w,u_,n_=waffe(H,U,N); hz=T('holz','#c07a3c',.0076,1700,False,.6,src='#7a4a24'); hz.add(tube([w(0,0,-.40),w(.012,.02,-.1),w(-.004,-.014,.35),w(0,0,.96)],[.046,.036,.034,.044],14,None,.08,3),'wep',0)
l.add(tube([w(0,0,z_) for z_ in (-.20,-.10,0,.10,.20)],[.045]*5,18,None,.14,3,(1,0,0),26),'wep',0)
ax=T('stahl','#8c98c8',.0080,2600,False,.32,1,src='#b8c0d0'); ax.add(box(w(0,0,.860),(.070,.100,.100),.020,np.stack([n_,u_,V(0,0,1)],1)),'wep',0)
ax.add(klinge(w,[(.04,.790),(.20,.740),(.330,.620),(.400,.740),(.420,.870),(.395,1.010),(.315,1.130),(.20,.990),(.04,.930)],.034,u_,n_,1.),'wep',.010).add(klinge(w,[(-.04,.800),(-.190,.815),(-.260,.860),(-.190,.905),(-.04,.920)],.040,u_,n_,1.),'wep',.010)
go.add(ell(w(.066,0,.860),(.030,.030,.030)),'wep',0).add(ell(w(-.066,0,.860),(.030,.030,.030)),'wep',0).add(reif(w(0,0,.735),V(0,0,1),.046,.016),'wep',0)
def karo(u,v,f): a=np.sin(u*f)>0; b_=np.sin(v*f)>0; return (a*1.+b_*1.)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='haut': c=lay(c,(1-q)*.35,(.82,.58,.62)); c=lay(c,blob(p,(0,1.475,.28),(.07,.06,.06))*.7,(1.05,.62,.55)); c=lay(c,blob(p,(.165,1.45,.17),(.07,.05,.07))*.6,(1.05,.66,.60)); c=lay(c,blob(p,tuple(E),(.08,.07,.08))*.4,(.6,.45,.5))
    elif n=='bart': c=lay(c,(1-q)*.35,(.66,.48,.55)); c=lay(c,np.clip((1.25-y)/.3,0,1)*.45,(1.35,1.45,1.2)); c=lay(c,np.clip(np.sin(x*90+y*22)*.5+.1,0,1)*.2,(.7,.6,.6))
    elif n=='hemd': t=np.where(x>.40,x*.82-y*.58,x); v_=np.where(x>.40,x*.58+y*.82,y); u_2=np.where(np.abs(no[:,:1])>.75,z_,t); k=karo(u_2,v_,31); c=np.where(k==2,c*np.array([.30,.28,.42]),np.where(k==1,c*np.array([.66,.55,.62]),c)); c=lay(c,(1-q)*.3,(.7,.55,.7))
    elif n=='hose': c=lay(c,(1-q)*.3,(.68,.66,.85)); c=lay(c,blob(p,(.225,.42,.16),(.07,.06,.06))*.5,(1.35,1.3,1.2)); c=np.where(y<.325,c*np.array([1.35,1.3,1.2]),c)
    elif n in('pelz',): c=lay(c,(1-q)*.45,(.74,.60,.62))
    elif n=='rinde': c=lay(c,(1-q)*.3,(.62,.55,.62)); c=lay(c,np.clip(up,0,1)*np.clip(np.sin(x*22+y*17),0,1)*.6,(.75,1.35,.6))
    elif n=='kernholz': e=p-np.where(np.linalg.norm(p-A0,axis=1)[:,None]<np.linalg.norm(p-A1,axis=1)[:,None],A0,A1); r_=np.linalg.norm(e-(e@AX)[:,None]*AX,axis=1)[:,None]; c=lay(c,(np.sin(r_*260)>.2)*.45,(.78,.62,.5))
    elif n=='stahl': s_=(p-V(*w(0,0,0)))@u_; c=lay(c,np.clip((s_[:,None]-.29)/.06,0,1)*.6,(1.5,1.45,1.25))
    return c
auge=lambda p:augen(p,E,ER,'#3a8a3a',(-.08,-.08,1),.26)
OFFEN={'hemd'}
STOFF=dict(haut='haut',bart='haar',mund='haut',zapfen='holz',muetze='stoff',pelz='haar',hemd='stoff',hose='stoff',leder='leder',gold='gold',stiefel='leder',sohle='leder',rinde='holz',kernholz='holz',gruen='haut',holz='holz',stahl='eisen')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,1]>1.34)&(p[:,1]<1.66)&(np.abs(p[:,0])<.23)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.18,.10,.18)
