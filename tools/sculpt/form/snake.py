# Snake (Gegner): Greifschwanz-Viper. Stachelschuppen, Wimpernhörner, Rassel; hat einen Forscher verschluckt (Beule) und trägt seinen Tropenhelm
from mob import *
S,T=neu(); E=V(.128,.985,.345); ER=.052
s=T('haut','#22b05a',.0080,9000,True,.45,src='#6ab04a',tau=.03)
Z=[0,-.255,-.51,-.765,-1.02,-1.275,-1.53]; R0=[.185,.200,.255,.215,.140,.105,.078]
Y=[.190,.200,.245,.215,.150,.115,.095]
for i in range(6): s.add(tube([(0,Y[i],Z[i]),(0,(Y[i]+Y[i+1])/2,(Z[i]+Z[i+1])/2),(0,Y[i+1],Z[i+1])],[R0[i],(R0[i]+R0[i+1])/2,R0[i+1]],7),'b%d'%i,.05)
s.add(tube([(0,.095,-1.53),(0,.120,-1.66)],[.078,.052],5),'b6',.04)
s.add(tube([(0,.190,.02),(0,.260,.100),(0,.370,.130)],[.185,.180,.162],7),'hip',.06).add(tube([(0,.330,.120),(0,.460,.125),(0,.590,.130)],[.168,.158,.148],7),'n1',.05).add(tube([(0,.580,.130),(0,.720,.150),(0,.860,.180)],[.148,.138,.130],7),'n2',.05)
s.add(ell((0,.925,.190),(.165,.110,.190)),'head',.05).add(ell((.085,.915,.160),(.120,.088,.130)),'head',.06).add(tube([(0,.935,.300),(0,.915,.430),(0,.890,.530)],[.135,.110,.075],8,((0,1,0),.75)),'head',.05)
s.add(tube([(.050,1.035,.400),(.120,1.060,.380),(.190,1.035,.270)],[.020,.034,.012],8),'head',.015); auge(s,T,E,ER,.006,(-.75,1,0),.034,'#fff3a0',.016)
s.cut(ell((.040,.930,.535),(.012,.010,.016)),.004)
ho=T('horn','#ffe06a',.0060,1400,True,.35,src='#ff9a1c')
for x,zz,L in ((.095,.390,.10),(.140,.350,.14),(.175,.290,.11)): ho.add(tube([(x,1.060-.10*(x-.1),zz),(x+.025,1.060+L*.55,zz-.03),(x+.050,1.060+L,zz-.08)],[.020,.014,.002],6),'head',0)
k=T('kiefer','#f4e48e',.0072,1700,True,.5,src='#f0e08a'); k.add(tube([(0,.815,.220),(0,.785,.370),(0,.775,.510)],[.120,.095,.060],8,((0,1,0),.45)),'jaw').cut(ell((0,.825,.390),(.060,.030,.13)),.010)
T('rachen','#b02a5a',.0076,400,True,.4,src='#ff3a5a').add(tube([(0,.845,.240),(0,.840,.440)],[.100,.060],6,((0,1,0),.40)),'head')
tu=T('zunge','#ff3a6a',.0055,500,False,.3,src='#ff3a5a'); tu.add(tube([(0,.820,.400),(0,.822,.560),(0,.800,.660)],[.022,.020,.016],8,((0,1,0),.4)),'jaw',0)
for sd in (-1,1): tu.add(tube([(0,.800,.655),(sd*.022,.795,.715),(sd*.046,.815,.770)],[.014,.010,.002],7),'jaw',0)
z=T('zahn','#fffbe6',.0054,600,True,.2,src='#fff6e0'); z.add(tube([(.058,.895,.470),(.062,.830,.500),(.058,.750,.480)],[.020,.015,.002],8),'head',0).add(tube([(.078,.885,.390),(.080,.840,.395)],[.014,.002],4),'head',0).add(tube([(.040,.790,.480),(.040,.840,.488)],[.013,.002],4),'jaw',0)
# ---------- Bauchschilde ----------
b=T('bauch','#ffe98e',.0076,3000,True,.5,src='#f0e08a')
P=[(0,.230,.235),(0,.340,.262),(0,.470,.252),(0,.600,.245),(0,.720,.255),(0,.820,.285)]; C=curve(P,40)
for i in range(15): q=C[int(1+i*2.5)]; bo='hip' if q[1]<.33 else 'n1' if q[1]<.58 else 'n2'; b.add(ell(tuple(q+V(0,0,.026 if i<13 else .006)),(.116-.002*i,.030,.030),rot(-.35,0,0)),bo,.006)
# ---------- Stachelschuppen ----------
st=T('stachel','#b6f04a',.0076,6800,True,.5,src='#3f7a34',tau=.02)
def reihe(c,ax,r,bo,L,w_,ph,n=4,span=1.45):
    for i in range(n): a=(i+ph)*span/n; side=V(1,0,0); up=nz(np.cross(V(*ax),side)); up=up if (up[1]+(-up[2] if abs(ax[1])>.7 else 0))>0 else -up; d=side*np.sin(a)+up*np.cos(a); st.add(zot(tuple(V(*c)+d*r*.95),tuple(V(*ax)*.9+d*.55),tuple(d),L,w_,.42),bo,.006)
for i in range(13): t=i/12*5.6; j=int(t); f_=t-j; r=R0[j]*(1-f_)+R0[min(6,j+1)]*f_; y_=Y[j]*(1-f_)+Y[min(6,j+1)]*f_; reihe((0,y_,Z[j]*(1-f_)+Z[min(6,j+1)]*f_),(0,0,-1),r,'b%d'%min(6,round(t)),.085+.20*r,.030+.05*r,.5*(i%2))
for i in range(5): y_=.34+i*.115; reihe((0,y_,.125+.03*(i>2)),(0,-.97,-.2),.160-.008*i,'n1' if y_<.58 else 'n2',.11,.040,.5*(i%2),4,1.3)
for x,zz in ((.0,.03),(.07,.02),(.13,.05),(.17,.11),(.035,-.03),(.10,-.02)): st.add(zot((x,.985-.9*x*x*3,zz),(x*2.4,.45,-1),(x,1,0),.12,.040,.42),'head',.006)
# ---------- Rassel ----------
ra=T('rassel','#ffbe3a',.0064,1600,False,.4,src='#f0e08a')
for i in range(5): ra.add(ell((0,.128+.030*i,-1.690-.056*i),(.058-.006*i,.058-.006*i,.036),rot(.45,0,0)),'b6',.004)
# ---------- Tropenhelm des Forschers ----------
h=T('helm','#f0d49a',.0072,3000,False,.7,src='#ffffff'); C0=V(.012,1.060,.130); AX=nz((.14,1,-.22)); u0=nz(np.cross(AX,V(0,0,1))); v0=np.cross(AX,u0)
def hf(p): q=p-C0; y=q@AX; a=q@u0; b_=q@v0; l=np.hypot(a,b_/1.12); d=(np.sqrt((l/.152)**2+(np.maximum(y,0)/.170)**2)-1)*.14; d=smax(np.abs(d)-.014,-y-.01,.008); kr=smax(np.abs(y+.9*np.clip(l-.13,0,.2)**1.15-.006)-.011,smax(l-.235,.12-l,.006),.006); return smin(d,kr,.012)*.85
h.add(custom(hf,tuple(C0+AX*.06),.30),'head',0); h.add(ell(tuple(C0+AX*.176),(.026,.018,.026)),'head',.01)
bd=T('band','#c8402c',.0064,900,False,.6,src='#ffffff'); bd.add(custom(lambda p:(lambda q:(lambda y,l:smax(np.abs(l-.156)-.010,np.abs(y-.030)-.022,.006))(q@AX,np.hypot(q@u0,(q@v0)/1.12)))(p-C0),tuple(C0),.24),'head',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='haut': c=lay(c,(1-q)*.45,(.95,1.0,.55)); c=lay(c,np.clip((y-.9)/.1,0,1)*.2,(1.15,1.1,.9)); k=np.clip(np.sin(z_*26+np.sin(x*22))*1.8-.5,0,1)*(z_<.05); c=c*(1-k*.45)+np.array([.03,.30,.26])*k*.45; c=lay(c,blob(p,tuple(E),(.09,.075,.09))*.55,(.25,.45,.5))
    elif n=='stachel': k=np.clip(np.sin(z_*26+np.sin(x*22))*1.8-.5,0,1)*(z_<.05); c=c*(1-k*.65)+np.array([.05,.45,.36])*k*.65; c=lay(c,(1-q)*.3,(.6,.75,.6))
    elif n=='bauch': c=lay(c,(1-q)*.35,(.85,.72,.5))
    elif n=='helm': c=lay(c,(1-q)*.3,(.78,.66,.55)); k=np.clip(np.sin(p[:,:1]*41+1)*np.sin(z_*37)*2-.9,0,1)*q; c=lay(c,k*.4,(.75,.62,.45))
    elif n=='rassel': c=lay(c,(1-q)*.4,(.7,.45,.35))
    return c
auge=lambda p:augen(p,E,ER,'#ff7a1a',(.15,-.06,1),.10,'#ffe84a',True)
OFFEN={'helm'}
STOFF=dict(haut='schuppen',horn='horn',kiefer='schuppen',rachen='haut',zunge='haut',zahn='horn',bauch='schuppen',stachel='schuppen',rassel='horn',helm='stoff',band='stoff')
DICHTE=dict(auge=1.5,rachen=.3)
wichtig=lambda p:(p[:,1]>.74)&(p[:,1]<1.08)&(p[:,2]>.20)&(np.abs(p[:,0])<.22)
SCHATTEN=(.04,.16,.14)
