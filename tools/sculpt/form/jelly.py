# Jelly (Gegner): Sturmqualle. Glühender Schirm mit Rüschenkragen und Leuchtkronen, strenge Augen, geringelte Fangarme mit Leuchtspitzen
from mob import *
S,T=neu(); E=V(.150,1.235,.395); ER=.078
s=T('schirm','#9a6af0',.0098,7200,True,.16,src='#b08aff',tau=.05)
def glocke(p): a=np.arctan2(p[...,0],p[...,2]); l=np.hypot(p[...,0],p[...,2])*(1+.022*np.cos(a*7)*np.clip((1.45-p[...,1])/.3,0,1)); y=p[...,1]-1.090; d=np.sqrt((l/.475)**2+(np.maximum(y,0)/.455)**2)-1; return smin(smax(d*.44,-y,.05),np.hypot(l-.455,y*1.1)-.050,.04)
s.add(custom(glocke,(0,1.30,0),.56),'body',0).cut(ell((0,1.030,0),(.385,.120,.385)),.03)
s.add(tube([(.022,1.335,.425),(.145,1.362,.425),(.265,1.315,.355)],[.030,.046,.020],8),'body',.02); auge(s,T,E,ER,.012,(-.55,1,0),.052,'#f4ecff',bone='body')
s.cut(tube([(0,1.130,.480),(.055,1.118,.478),(.110,1.135,.455)],[.012,.016,.008],7),.01)
rs=T('ruesche','#ff8ad8',.0085,6200,True,.30,src='#ffa8e0',tau=.05)
def saum(l0,y0,t,k_,A,ph): return custom(lambda p:(lambda a,l:smax(np.abs(p[...,1]-y0-A*np.sin(a*k_+ph)*np.clip((l-l0+.09)/.10,0,1)+.55*(l-l0))-t,np.abs(l-l0)-.075,.008)*.72)(np.arctan2(p[...,0],p[...,2]),np.hypot(p[...,0],p[...,2])),(0,y0,0),l0+.13)
rs.add(saum(.480,1.035,.0125,14,.050,0),'body',0).add(saum(.355,1.000,.0115,12,.045,1.),'body',0)
gl=T('glut','#8dfcff',.0070,4200,False,.1,0,.95,src='#fff0a0')
for a,v,r in ((0,.95,.060),(1.05,.80,.042),(2.1,.80,.046),(3.14,.80,.040),(-2.1,.80,.046),(-1.05,.80,.042),(1.9,.42,.050),(-1.9,.42,.050),(3.14,.40,.056),(2.55,.52,.030),(-2.55,.52,.030)): k=np.sqrt(1-v*v); q,g=s.auf((np.sin(a)*.47*k,1.09+.455*v,np.cos(a)*.47*k)); gl.add(ell(tuple(q),(r,r*.9,r)),'body',0)
rg=T('ring','#6a3ac8',.0072,2600,False,.25,src='#8a5ae0')
for a,v,r in ((0,.95,.060),(1.9,.42,.050),(-1.9,.42,.050),(3.14,.40,.056),(1.05,.80,.042),(-1.05,.80,.042)): k=np.sqrt(1-v*v); q,g=s.auf((np.sin(a)*.47*k,1.09+.455*v,np.cos(a)*.47*k)); rg.add(reif(tuple(q+g*.004),g,r*1.02,.0155),'body',0)
# ---------- Krone aus drei Stacheln mit Blitzen ----------
for a,L in ((-.55,.16),(0,.22),(.55,.16)): q,g=s.auf((np.sin(a)*.20,1.50,np.cos(a)*.10-.06)); o=nz(g+V(0,.8,0)); rs.sym=False; rs.add(tube([tuple(q-o*.02),tuple(q+o*L*.55),tuple(q+o*L)],[.034,.020,.012],7),'body',.01); gl.add(ell(tuple(q+o*(L+.018)),(.030,.034,.030)),'body',0)
# ---------- Fangarme ----------
te=T('arme','#c88aff',.0078,8200,False,.28,src='#e0a8ff',tau=.018)
TT=[((.104,1.05,.216),(.143,.753,.297),(.182,.456,.378)),((.234,1.05,.053),(.322,.753,.073),(.409,.456,.093)),((.188,1.05,-.15),(.258,.753,-.206),(.328,.456,-.262)),((0,1.05,-.24),(0,.753,-.33),(0,.456,-.42)),((-.188,1.05,-.15),(-.258,.753,-.206),(-.328,.456,-.262)),((-.234,1.05,.053),(-.322,.753,.073),(-.409,.456,.093)),((-.104,1.05,.216),(-.143,.753,.297),(-.182,.456,.378))]
for i,(a,b,c_) in enumerate(TT):
    a,b,c_=V(*a),V(*b),V(*c_); d=c_+(c_-b)*1.0; r0=.056 if i%2==0 else .044; side=nz(np.cross(b-a,V(0,1,0)))
    te.add(tube([tuple(a),tuple((a+b)/2+side*.030),tuple(b)],[r0,r0*.95,r0*.84],10),f't{i}',.02).add(tube([tuple(b),tuple((b+c_)/2-side*.035),tuple(c_)],[r0*.84,r0*.74,r0*.62],10),f't{i}b',.012).add(tube([tuple(c_),tuple((c_+d)/2+side*.045),tuple(d)],[r0*.62,r0*.46,r0*.30],10),f't{i}c',.010)
    for k_,(p0,p1,bn) in enumerate(((a,b,f't{i}'),(b,c_,f't{i}b'),(c_,d,f't{i}c'))):
        for t_ in (.30,.75): q=p0+(p1-p0)*t_+side*(.026 if k_%2==0 else -.030)*(1 if t_<.5 else .8); rg.add(reif(tuple(q),nz(p1-p0),r0*(.94-.24*k_-.1*t_),.0095),bn,0)
    gl.add(ell(tuple(d),(.030,.036,.030)),f't{i}c',0)
for a in (-.5,.5,2.2,3.9): # innere Rüschenarme
    d=V(np.sin(a),0,np.cos(a)); rs.add(tube([(d[0]*.10,1.06,d[2]*.10),(d[0]*.15,.900,d[2]*.15),(d[0]*.11,.740,d[2]*.11),(d[0]*.16,.590,d[2]*.16)],[.070,.062,.048,.006],14,None,.32,4,(1,0,0),9),'body',.02)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]; a=np.arctan2(p[:,:1],z_)
    if n=='schirm': c=lay(c,np.clip((1.30-y)/.25,0,1)*.6,(1.25,.72,1.02)); c=lay(c,np.clip((y-1.36)/.2,0,1)*.45,(.72,.92,1.10)); c=lay(c,np.clip(np.cos(a*14)-.72,0,1)*1.6*(y<1.46)*(y>1.10),(1.25,1.22,1.05)); c=lay(c,blob(p,tuple(E),(.11,.10,.11))*.45,(.55,.45,.72))
    elif n=='ruesche': c=lay(c,(1-q)*.4,(.80,.55,.95)); c=lay(c,q*.2,(1.1,1.15,1.05))
    elif n=='arme': c=lay(c,np.clip((.95-y)/.7,0,1)*.6,(.72,.82,1.1)); c=lay(c,(1-q)*.2,(.7,.6,.85))
    return c
auge=lambda p:augen(p,E,ER,'#3ae0ff',(-.08,-.10,1),.26,'#f4ecff')
OFFEN={'schirm','ruesche'}
STOFF=dict(schirm='haut',ruesche='haut',glut='glut',ring='haut',arme='haut')
DICHTE=dict(auge=1.5,glut=.6)
wichtig=lambda p:(p[:,2]>.28)&(p[:,1]>1.08)&(p[:,1]<1.42)&(np.abs(p[:,0])<.27)
SCHATTEN=(.18,.12,.34)
