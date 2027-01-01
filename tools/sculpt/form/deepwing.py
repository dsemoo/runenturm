# Deepwing (Zwischenboss Coral Depths): uralter Riesenmanta, Wächter eines versunkenen Tempels. Nachtblaue Schwingen mit Sternzeichen aus Runenlicht, goldener Stirnpanzer, eingerissene Ränder, Stachelschwanz
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.455,1.800,.870); ER=.105
# Grundriss (x nach außen, z nach vorn) mit Rissen am Hinterrand
GR=[(0,1.020),(.300,1.020),(.520,.900),(.800,.770),(1.200,.640),(1.650,.440),(2.100,.140),(2.480,-.220),(2.800,-.720),(2.420,-.480),(2.160,-.440),(2.110,-.620),(1.960,-.440),(1.640,-.520),(1.560,-.760),(1.430,-.560),(1.100,-.740),(.700,-.930),(.360,-1.160),(0,-1.220)]
mitte=lambda x:1.700+.030*x+.028*x*x; dick=lambda x:.400*np.exp(-(x/.62)**2)+.100*np.clip(1-x/2.9,.12,1)
def dicke(x,z_,e): u=np.clip(1+e/(.16+.34*np.exp(-(x/.8)**2)),0,1); return dick(x)*np.sqrt(np.clip(1-u*u,0,1))*(.80+.20*np.clip(z_+1,0,1))
def leib(a,b): # Stück der Scheibe zwischen zwei Abständen von der Mitte
    def f(p):
        q=np.asarray(p).reshape(-1,3); x=np.abs(q[:,0]); z_=q[:,2]; out=np.full(len(q),.5,F); m=(x>a-.3)&(x<b+.3)&(np.abs(q[:,1]-mitte(x))<.60)&(z_>-1.35)&(z_<1.2)
        if m.any(): e=poly2(x[m],z_[m],GR); d=np.abs(q[m,1]-mitte(x[m]))-dicke(x[m],z_[m],e)-.006; out[m]=smax(np.maximum(smax(d*.62,e,.02),np.maximum(a-x[m],x[m]-b)),d*.62,.001)
        return out.reshape(p.shape[:-1])
    return f
oben=lambda x,z_:float(mitte(abs(x))+dicke(np.array([abs(x)],F),np.array([z_],F),poly2(np.array([abs(x)],F),np.array([z_],F),GR))[0])
s=T('haut','#27408f',.0150,11500,False,.36,src='#2f4a9a',tau=.10)
s.add(custom(leib(-1,.520),(0,1.72,-.1),1.35),'body',0)
for sd in (1,-1): n='wing'+'LR'[sd<0]; s.add(custom(lambda p,sd=sd:np.maximum(leib(.500,1.460)(p),-p[...,0]*sd),(sd*.98,1.74,-.05),1.15),n,0).add(custom(lambda p,sd=sd:np.maximum(leib(1.440,3.)(p),-p[...,0]*sd),(sd*2.1,1.86,-.15),1.10),n+'2',0)
for sd in (1,-1):
    m=lambda q,sd=sd:(sd*q[0],q[1],q[2])
    s.add(ell(m((.440,1.790,.800)),(.175,.140,.200)),'head',.08).cut(ell(m(E+V(.040,0,.030)),(.100,.092,.110)),.02)
    s.add(tube([m((.350,1.700,.860)),m((.430,1.690,1.130)),m((.395,1.625,1.370)),m((.280,1.540,1.500)),m((.190,1.520,1.460))],[.110,.120,.105,.080,.030],15,((1,.5,.15),.46)),'head',.05) # Kopfflossen, eingerollt
    s.add(tube([m((.300,1.905,1.000)),m((.440,1.930,.960)),m((.570,1.930,.820)),m((.610,1.880,.640))],[.030,.056,.054,.020],11),'head',.03)
Em=V(-E[0],E[1],E[2])
for e_,sg in ((E,1),(Em,-1)): s.add(lid(e_,ER,1,.022,(-.44*sg,1,-.10),.028),'head',.008).add(lid(e_,ER,0,.060,(.1*sg,-1,.1),.026),'head',.008)
SW=[(0,1.700,-1.080),(0,1.700,-1.700),(0,1.700,-2.400),(0,1.720,-3.150)]; SR=[.190,.135,.095,.060]
for i in range(3): s.add(cap(SW[i],SW[i+1],SR[i],SR[i+1]),('tail','tail2','tail3')[i],.06)
s.cut(ell((0,1.610,1.010),(.300,.088,.230)),.03); s.add(tube([(-.300,1.535,.960),(0,1.490,1.070),(.300,1.535,.960)],[.040,.062,.040],12),'jaw',.03)
for i in range(5):
    for sd in (1,-1): s.groove(tube([(sd*.16,1.35,.50-i*.15),(sd*.34,1.37,.46-i*.15),(sd*.46,1.42,.38-i*.15)],[.001]*3,7),.030,.016) # Kiemen
mu=T('mund','#1a1440',.0130,500,True,.5,src='#101a44'); mu.add(ell((0,1.610,.900),(.290,.082,.130)),'head',0)
z=T('zahn','#f2f0e0',.0080,1300,True,.24,src='#e8f4ff')
for i in range(5): x=.030+i*.058; z.add(tube([(x,1.675-.004*i,1.045-.020*i),(x,1.640,1.058-.020*i),(x,1.598+.006*i,1.050-.020*i)],[.021,.016,.003],6),'head',0)
for i in range(4): x=.060+i*.058; z.add(tube([(x,1.545+.006*i,1.062-.020*i),(x,1.580,1.068-.020*i),(x,1.612,1.058-.020*i)],[.018,.014,.003],6),'jaw',0)
T('auge','#ffe79a',.0070,700,True,.05,0,.5,src='#ffd23a').add(ell(tuple(E),ER),'head')
# ---------- Sternzeichen aus Runenlicht ----------
gl=T('glut','#35e6ff',.0105,4200,False,.25,0,1.0,src='#5af0ff'); hof=lambda x,z_,d=.0:(x,oben(x,z_)+d,z_)
BL=[[(.62,.52),(.92,.36),(1.20,.40),(1.40,.12)],[(.92,.36),(.86,.02),(1.14,-.20)],[(.86,.02),(.58,-.24),(.70,-.56)],[(1.50,.20),(1.84,.02),(2.14,-.10),(2.42,-.34)],[(1.84,.02),(1.72,-.28)]]
for sd in (1,-1):
    for j,L in enumerate(BL):
        bo='wing'+'LR'[sd<0]+('2' if j>2 else '')
        for (x,z_),(x2,z2) in zip(L,L[1:]): C=[(x+(x2-x)*t,z_+(z2-z_)*t) for t in (0,.33,.66,1)]; gl.add(tube([(sd*a,oben(a,b)+.004,b) for a,b in C],[.013]*4,8),bo,0)
        for i,(x,z_) in enumerate(L): r=(.052,.036,.044,.030)[i%4]; gl.add(ell((sd*x,oben(x,z_)+.004,z_),(r,r*.55,r)),bo,0)
    for i in range(6): a=i/5; x=.62+a*1.9; z_=float(np.interp(x,[.62,1.2,1.65,2.1,2.55],[.80,.60,.41,.12,-.30]))-.075; gl.add(ell((sd*x,oben(x,z_)+.002,z_),(.034-.014*a,.018,.034-.014*a)),'wing'+'LR'[sd<0]+('' if x<1.45 else '2'),0)
for i in range(4): z_=-1.25-i*.36; gl.add(ell((0,1.700+float(np.interp(-z_,[1.08,1.7,2.4,3.15],SR)),z_),(.030,.018,.070)),'tail' if z_>-1.7 else 'tail2' if z_>-2.4 else 'tail3',0)
# ---------- goldener Stirn- und Rückenpanzer ----------
g=T('gold','#e0a43c',.0110,5200,True,.27,1,src='#ffd23a'); P1=[(0,1.000),(.120,.960),(.250,.800),(.270,.560),(.180,.360),(.085,.250),(0,.160)]; P2=[(0,.120),(.160,.240),(.290,.120),(.250,-.120),(.130,-.300),(0,-.380)]; P3=[(0,-.420),(.110,-.340),(.205,-.440),(.165,-.640),(.080,-.800),(0,-.880)]
def platte(P,c,R,h_): # liegt als Schale auf dem Rücken
    def f(p):
        x=np.abs(p[...,0]); z_=p[...,2]; e=poly2(x,z_,GR); d=p[...,1]-mitte(x)-dicke(x,z_,e); u=poly2(x,z_,P); return smax(smax(np.abs(d*.7-h_)-.020-.016*np.exp(-(u/.030)**2),u,.014),1.66-p[...,1],.01)*.85
    return custom(f,c,R)
g.add(platte(P1,(0,2.05,.58),.62,.016),'head',0).add(platte(P2,(0,2.10,-.10),.50,.018),'body',0).add(platte(P3,(0,2.0,-.62),.45,.016),'body',0)
for (x0,z0),(x1,z1),L in (((0,.700),(0,.480),.20),((0,.020),(0,-.20),.26),((0,-.500),(0,-.70),.18)): g.add(tube([(0,oben(0,z0),z0),(0,oben(0,z0)+L*.55,z0-.06),(0,oben(0,z0)+L,z0-.20)],[.072,.050,.005],9,((1,0,0),.45)),'head' if z0>.3 else 'body',.02)
for i in range(3): zz=(-1.160,-1.560,-2.120)[i]; r=float(np.interp(-zz,[1.08,1.7,2.4,3.15],SR)); g.add(reif((0,1.700,zz),V(0,0,1),r+.012,.030,.55),('tail','tail','tail2')[i],0).add(tube([(0,1.70+r,zz),(0,1.70+r+.11,zz-.05),(0,1.70+r+.17,zz-.15)],[.040,.026,.004],7),('tail','tail','tail2')[i],.01)
g.add(reif((.425,1.690,1.130),nz(V(-.1,-.1,1)),.105,.026,.6),'head',0)
ju=T('juwel','#2fe0ff',.0100,900,True,.08,0,.75,src='#5af0ff'); ju.add(ell((0,oben(0,.840)+.030,.840),(.066,.045,.085)),'head',0).add(ell((0,oben(0,.10)+.035,.130),(.055,.040,.070)),'body',0)
for (x,z_),bo in (((.150,.640),'head'),((.165,.060),'body'),((.110,-.520),'body')): gl.add(ell((x,oben(x,z_)+.030,z_),(.026,.018,.050),rot(0,.4,0)),bo,0).add(ell((-x,oben(x,z_)+.030,z_),(.026,.018,.050),rot(0,-.4,0)),bo,0)
# ---------- Schwanzstachel, Schiffshalter-Narben ----------
ho=T('stachel','#e9dcc8',.0100,1800,False,.34,src='#ff5a9a'); gi=T('gift','#ff4f9c',.0100,700,False,.2,0,.8,src='#ff5a9a')
ho.add(tube([(0,1.720,-3.060),(0,1.750,-3.240),(0,1.740,-3.420)],[.070,.056,.016],8,((0,1,0),.6)),'tail3',0); gi.add(tube([(0,1.740,-3.370),(0,1.750,-3.470),(0,1.735,-3.580)],[.034,.030,.003],7),'tail3',0)
for i in range(4):
    for sd in (1,-1): zz=-3.02-i*.095; ho.add(tube([(sd*.030,1.735,zz),(sd*.120,1.745,zz+.030),(sd*.170,1.745,zz+.110)],[.030,.020,.003],6),'tail3',.005)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; x=np.abs(p[:,:1]); q=np.clip(up*.5+.5,0,1)
    if n=='haut':
        w_=np.clip((-.18-up+.10*np.sin(p[:,2:3]*9)*np.sin(x*7))/.16,0,1)*np.clip((p[:,2:3]+1.15)*6,0,1); e=poly2(x[:,0].astype(F),p[:,2].astype(F),GR)[:,None]
        c=lay(c,np.clip(up,0,1)*.60*np.clip(1-x/1.3,0,1),(.45,.45,.70)); c=lay(c,np.clip((x-.9)/1.7,0,1)*.55*np.clip(up+.3,0,1),(1.05,1.75,1.25)); c=lay(c,np.exp(-(e/.055)**2)*.55*(p[:,2:3]>-1.1),(1.9,2.3,1.6)); c=lay(c,np.clip((-p[:,2:3]-1.1)/1.2,0,1)*.45,(.55,.5,.75))
        fl=np.clip(np.sin(x*11+2*np.sin(p[:,2:3]*5))*np.sin(p[:,2:3]*12+1.6*np.sin(x*7))*3-1.9,0,1); c=lay(c,fl*.5*np.clip(up,0,1),(1.7,1.9,1.5)); c=c*(1-w_*.92)+np.array([.88,.95,1.])*w_*.92
    elif n=='gold': c=lay(c,np.clip(up,0,1)*.30,(1.08,1.2,1.5)); c=lay(c,np.clip(-up,0,1)*.5,(.76,.50,.45)); c=lay(c,np.clip(np.sin(x*23)*np.sin(p[:,2:3]*19)*2-1.1,0,1)*.45,(.45,1.0,1.9))
    elif n=='stachel': c=lay(c,np.clip((-p[:,2:3]-3.15)/.2,0,1)*.6,(1.05,.50,.75))
    return c
auge=lambda p:augen(p,E,ER,'#ffae1a',(.10,-.16,1),.20,'#fff0b8',1)
OFFEN={'haut'}
STOFF=dict(haut='haut',zahn='horn',gold='gold',glut='glut',juwel='auge',gift='glut',stachel='horn')
DICHTE=dict(auge=1.8,mund=.5,gift=.6,juwel=.8)
wichtig=lambda p:(p[:,2]>.55)&(np.abs(p[:,0])<.68)&(p[:,1]>1.45)
SCHATTEN=(.10,.10,.36)
