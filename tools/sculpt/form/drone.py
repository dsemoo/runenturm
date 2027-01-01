# Drone (Gegner): Messing-Wespendrohne. Ein großes Kameraauge mit Blende, Rotor mit vier Blättern, drei Greifarme, Warnstreifen
from mob import *
S,T=neu()
m=T('messing','#e09a3e',.0088,5600,True,.32,1,src='#e0b060',tau=.035); d=T('stahl','#4d5678',.0080,6800,False,.42,1,src='#4a4450',tau=.03); g=T('gold','#ffcf52',.0064,3200,False,.22,1,src='#c8d0dc'); k=T('schwarz','#191630',.0072,1200,False,.35,src='#1a1820'); gl=T('glut','#ff3d2e',.0062,1100,False,.1,0,1.,src='#ff4a3a')
m.add(ell((0,1.455,.0),(.325,.285,.325)),'body').add(ell((.290,1.440,-.03),(.120,.150,.180)),'body',.05)
m.cut(custom(lambda p:smax(np.hypot(p[...,0],p[...,1]-1.440)-.205,.17-p[...,2],.01),(0,1.44,.26),.26),.012)
C=V(0,1.440,.250); Z=V(0,0,1)
d.add(zyl(tuple(C-Z*.02),(0,0,1),.205,.185,.070,.014),'body',0); g.add(reif(tuple(C+Z*.050),Z,.182,.024),'body',0)
k.add(ell(tuple(C+Z*.020),(.160,.160,.070)),'body',0); gl.add(ell(tuple(C+Z*.060),(.078,.078,.045)),'body',0); g.add(reif(tuple(C+Z*.072),Z,.100,.0125),'body',0)
wh=T('glanz','#ffffff',.0050,200,False,.1,0,.8,src='#ffffff'); wh.add(ell(tuple(C+V(.045,.055,.098)),(.022,.018,.010)),'body',0)
for sd in (-1,1): d.add(tube([(sd*.030,1.575,.345),(sd*.120,1.610,.325),(sd*.215,1.660,.235)],[.034,.044,.026],9,(tuple(nz((0,.7,.7))),.6)),'body',0) # zornige Blenden als Brauen
for a in np.linspace(.6,2*pi-.6,9): g.add(ell((np.sin(a)*.196,1.440-np.cos(a)*.196,.300),(.014,.014,.014)),'body',0)
d.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0],p[...,2])-.340)-.020,np.maximum(np.abs(p[...,1]-1.430)-.050,p[...,2]-.215),.010),(0,1.43,0),.38),'body',0)
for a in np.linspace(.95,2*pi-.95,9): g.add(ell((np.sin(a)*.363,1.430,np.cos(a)*.363),(.019,.019,.019)),'body',0)
# Düsen an den Seiten, Auspuff hinten
for sd in (-1,1): d.add(zyl((sd*.430,1.420,-.03),(sd,.12,0),.078,.098,.062,.014),'body',0); k.add(zyl((sd*.478,1.426,-.03),(sd,.12,0),.074,.074,.020,.006),'body',0); g.add(reif((sd*.490,1.427,-.03),nz((sd,.12,0)),.094,.014),'body',0); d.add(tube([(sd*.10,1.480,-.290),(sd*.13,1.500,-.400),(sd*.14,1.600,-.450)],[.044,.040,.046],9),'body',0); k.add(ell((sd*.141,1.625,-.455),(.038,.018,.038)),'body',0)
# ---------- Rotor ----------
d.add(tube([(0,1.700,0),(0,1.800,0),(0,1.960,0)],[.085,.040,.034],8),'body',.01); g.add(reif((0,1.755,0),V(0,1,0),.062,.016),'body',0)
fl=T('rotor','#dfe8ff',.0072,2600,False,.35,1,src='#c8d0dc'); g.add(ell((0,1.985,0),(.066,.050,.066)),'ring',0)
for i in range(4): a=i*pi/2+.3; o=V(np.sin(a),0,np.cos(a)); b=nz(V(0,1,0)+np.cross(o,V(0,1,0))*.38); fl.add(tube([tuple(o*.05+V(0,1.970,0)),tuple(o*.20+V(0,1.975,0)),tuple(o*.45+V(0,1.975,0)),tuple(o*.625+V(0,1.975,0))],[.026,.062,.078,.040],8,(tuple(b),.17)),'ring',.006)
# ---------- Greifarme ----------
m2=T('greifer','#e09a3e',.0068,2200,False,.32,1,src='#8a909c')
for i,(a_,b_,c_) in enumerate((((.173,1.45,.10),(.208,1.318,.12),(.242,1.186,.14)),((0,1.45,-.20),(0,1.318,-.24),(0,1.186,-.28)),((-.173,1.45,.10),(-.208,1.318,.12),(-.242,1.186,.14)))):
    a_,b_,c_=V(*a_),V(*b_),V(*c_); e_=c_+(c_-b_)*.95; d.add(cap(tuple(a_-V(0,.16,0)),tuple(b_),.030),f't{i}',0).add(ell(tuple(a_-V(0,.17,0)),(.060,.050,.060)),'body',0).add(cap(tuple(b_),tuple(c_),.025),f't{i}b',0).add(cap(tuple(c_),tuple(c_*.5+e_*.5),.024,.030),f't{i}c',0)
    g.add(ell(tuple(b_),(.040,.040,.040)),f't{i}b',0).add(ell(tuple(c_),(.036,.036,.036)),f't{i}c',0); h_=c_*.5+e_*.5; r=nz(V(h_[0],0,h_[2])); t_=V(-r[2],0,r[0])
    for an in (0,2.1,4.2): o=r*np.cos(an)+t_*np.sin(an); m2.add(tube([tuple(h_),tuple(h_+o*.055+V(0,-.040,0)),tuple(h_+o*.050+V(0,-.100,0)),tuple(h_+o*.012+V(0,-.145,0))],[.022,.020,.016,.004],9),f't{i}c',.004)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]; k_=np.clip(np.sin(p[:,:1]*29+1)*np.sin(y*31)*np.sin(z_*27+2)*2-.35,0,1)
    if n=='messing': c=lay(c,(1-q)*.35,(.72,.55,.58)); a=np.arctan2(p[:,:1],z_); c=np.where((np.sin(a*22+y*40)>0)&(y<1.345)&(y>1.245)&(np.hypot(x,z_)<.345),np.array([.13,.10,.22]),c); c=c*(1-k_*.4)+np.array([.24,.62,.54])*k_*.4
    elif n=='stahl': c=lay(c,(1-q)*.3,(.66,.66,.82)); c=c*(1-k_*.4)+np.array([.62,.33,.20])*k_*.4
    elif n=='rotor': c=np.where(np.hypot(x,z_)>.50,np.array([1.,.32,.20]),c)
    elif n=='schwarz': r_=np.hypot(x,y-1.44); c=lay(c,np.clip((r_-.09)/.06,0,1)*.6,(2.6,1.0,1.4))
    return c
auge=lambda p:np.tile(hexc('#ff3d2e'),(len(p),1))
OFFEN=set()
STOFF=dict(messing='gold',greifer='gold',stahl='eisen',gold='gold',schwarz='glatt',glut='glut',glanz='glut',rotor='eisen')
DICHTE=dict(glut=.5,glanz=.4)
wichtig=lambda p:(p[:,2]>.20)&(np.hypot(p[:,0],p[:,1]-1.44)<.24)
SCHATTEN=(.16,.10,.20)
