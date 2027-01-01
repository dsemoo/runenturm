# Coil (Gegner): lebender Teslaturm. Zyklopenauge in der Kupferkugel, dicke Spule um einen Keramikkern, Blitzhörner, Sockel mit Klauenfüßen
from mob import *
S,T=neu()
k=T('kupfer','#e07a3a',.0078,7600,False,.28,1,src='#d8803a',tau=.035); d=T('stahl','#566090',.0084,5200,False,.42,1,src='#5a5464',tau=.035); g=T('gold','#ffc94a',.0064,2800,False,.24,1,src='#b8c0cc'); gl=T('glut','#4df0ff',.0062,3600,False,.1,0,1.,src='#5af0ff'); i_=T('kern','#f2ece4',.0080,1800,False,.3,src='#3a3440',tau=.03); w_=T('weiss','#f4fbff',.0062,900,False,.08,0,.35,src='#ffffff')
# ---------- Sockel ----------
d.add(custom(lambda p:(lambda y,a,l:smax(l-(.345-.35*np.clip(y-.05,0,.3)),np.abs(y-.145)-.100,.024))(p[...,1],0,np.hypot(p[...,0],p[...,2])),(0,.145,0),.40),'body',0)
for i in range(6): a=(i+.5)*pi/3; o=V(np.sin(a),0,np.cos(a)); d.add(tube([tuple(o*.225+V(0,.200,0)),tuple(o*.335+V(0,.135,0)),tuple(o*.375+V(0,.030,0))],[.050,.054,.040],7),'body',.012); g.add(tube([tuple(o*.360+V(0,.050,0)),tuple(o*.415+V(0,.030,0)),tuple(o*.445+V(0,.002,0))],[.034,.026,.004],6),'body',0).add(ell(tuple(o*.330+V(0,.190,0)),(.022,.022,.022)),'body',0)
g.add(reif((0,.255,0),V(0,1,0),.262,.024),'body',0)
for i in range(6): a=i*pi/3; o=V(np.sin(a),0,np.cos(a)); gl.add(box(tuple(o*.316+V(0,.140,0)),(.034,.034,.016),.008,rot(0,a,0)),'body',0)
# ---------- Kern und Spule ----------
for j in range(6): yy=.300+.112*j; i_.add(custom(lambda p,yy=yy:smax(np.hypot(p[...,0],p[...,2])-.150+1.4*(np.abs(p[...,1]-yy)-.02),np.abs(p[...,1]-yy)-.060,.018),(0,yy,0),.20),'body',.010)
P=[]
for i in range(63): t=i/62; a=t*2*pi*5.5; r_=.268-.060*t; P.append((np.sin(a)*r_,.315+.560*t,np.cos(a)*r_))
k.add(tube(P,[.041]*63,124),'body',0)
for a in (.5,2.6,4.7): o=V(np.sin(a),0,np.cos(a)); d.add(cap(tuple(o*.245+V(0,.26,0)),tuple(o*.185+V(0,.92,0)),.022),'body',0)
# ---------- Kopf ----------
k.add(ell((0,1.190,0),(.318,.270,.318)),'head'); C=V(0,1.190,.215); Z=V(0,0,1)
k.cut(custom(lambda p:smax(np.hypot(p[...,0],p[...,1]-1.190)-.185,.14-p[...,2],.01),(0,1.19,.25),.25),.014)
g.add(reif((0,.945,0),V(0,1,0),.205,.034),'head',0).add(reif(tuple(C+Z*.055),Z,.184,.026),'head',0); d.add(zyl((0,.930,0),(0,1,0),.215,.190,.030,.010),'head',0)
w_.add(ell(tuple(C-Z*.010),(.172,.172,.100)),'head',0)
d.add(tube([(-.235,1.345,.190),(-.110,1.300,.315),(0,1.268,.345),(.110,1.300,.315),(.235,1.345,.190)],[.030,.046,.040,.046,.030],12,(tuple(nz((0,.8,.6))),.62)),'head',0) # schweres Lid, V-förmig
for a in np.linspace(.5,2*pi-.5,8): g.add(ell((np.sin(a)*.312,1.190-.0+.012*np.cos(a),np.cos(a)*-.312),(.024,.024,.024)),'head',0) if abs(a-pi)>.9 else None
d.add(custom(lambda p:smax(np.abs(np.sqrt((np.hypot(p[...,0],p[...,2])/.318)**2+((p[...,1]-1.19)/.27)**2)-1)*.28-.016,np.maximum(np.abs(p[...,1]-1.190)-.032,p[...,2]-.17),.008),(0,1.19,0),.35),'head',0)
# ---------- Blitzhörner und Krone ----------
for sd in (-1,1): 
    k.add(tube([(sd*.180,1.370,-.02),(sd*.300,1.480,-.02),(sd*.300,1.600,-.01),(sd*.215,1.680,0)],[.052,.042,.036,.030],11),'head',.02); gl.add(ell((sd*.205,1.695,0),(.050,.050,.050)),'head',0); g.add(reif((sd*.302,1.550,-.013),nz((sd*.1,1,0)),.038,.013),'head',0)
d.add(tube([(0,1.430,0),(0,1.560,0)],[.062,.046],4),'head',0); gl.add(ell((0,1.620,0),(.072,.076,.072)),'head',0); g.add(reif((0,1.555,0),V(0,1,0),.050,.015),'head',0)
for sd in (-1,1): Q=[(sd*.060,1.640,0),(sd*.095,1.700,.02),(sd*.125,1.655,-.01),(sd*.175,1.700,0)]; [gl.add(cap(a_,b_,.013,.011),'head',.003) for a_,b_ in zip(Q,Q[1:])]
Q=[(0,1.690,0),(.035,1.745,.01),(-.025,1.765,0),(.010,1.840,0)]; [gl.add(cap(a_,b_,.017,.010),'head',.003) for a_,b_ in zip(Q,Q[1:])]
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]; k_=np.clip(np.sin(p[:,:1]*27+1)*np.sin(y*29)*np.sin(z_*25+2)*2-.3,0,1)
    if n=='kupfer': c=lay(c,(1-q)*.35,(.70,.50,.58)); c=c*(1-k_*.55)+np.array([.22,.66,.58])*k_*.55
    elif n=='stahl': c=lay(c,(1-q)*.3,(.66,.66,.85)); c=c*(1-k_*.35)+np.array([.62,.33,.20])*k_*.35
    elif n=='kern': c=lay(c,(1-q)*.4,(.62,.62,.80))
    elif n=='weiss':
        r_=np.hypot(p[:,:1],y-1.180); a=np.arctan2(p[:,:1],y-1.180); c=np.where(r_<.100,np.array([.10,.62,.95])*(.75+.5*np.clip((1.20-y)/.10,0,1))+.10*np.sin(a*14)*(r_>.05),c); c=np.where((r_<.108)&(r_>.092),np.array([.04,.12,.30]),c); c=np.where(r_<.046,np.array([.03,.04,.12]),c); c=np.where(np.hypot(p[:,:1]-.040,y-1.225)<.022,np.array([1.,1.,1.]),c); c=lay(c,np.clip((y-1.24)/.08,0,1)*.45,(.45,.5,.7))
    return np.clip(c,0,3)
auge=lambda p:np.tile(hexc('#4df0ff'),(len(p),1))
OFFEN=set()
STOFF=dict(kupfer='gold',stahl='eisen',gold='gold',glut='glut',kern='glatt',weiss='auge')
DICHTE=dict(weiss=1.5,glut=.6)
wichtig=lambda p:(p[:,2]>.18)&(np.hypot(p[:,0],p[:,1]-1.19)<.21)
SCHATTEN=(.16,.10,.22)
