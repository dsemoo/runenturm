# Macaron (Gegner): beißendes Macaron. Zwei Keksschalen als Kiefer, Cremezähne und Schlabberzunge, Krönchen aus Sahne mit Goldperle
from mob import *
S,T=neu(); E=V(.165,.812,.318); ER=.072
s=T('schale','#a06af2',.0085,7200,True,.55,src='#b48af0',tau=.05); HI=rot(-.20,0,0); OC=V(0,.440,-.20) # Oberschale klappt nach hinten auf
def scheibe(p,y0,h,r,o): # Kekshälfte: gewölbt, mit krausem Füßchen
    l=np.hypot(p[...,0],p[...,2]); a=np.arctan2(p[...,0],p[...,2]); y=(p[...,1]-y0)*o; d=np.sqrt((l/r)**2+(np.maximum(y,0)/h)**2)-1; return smax(d*.30,-y,.045)
oben=lambda p:(p-OC)@HI+OC
s.add(custom(lambda p:scheibe(oben(p),.545,.275,.460,1),(0,.66,-.02),.52),'body',0).add(custom(lambda p:scheibe(p,.250,.235,.465,-1),(0,.14,0),.52),'body',0)
s.add(tube([(.030,.895,.300),(.165,.925,.305),(.290,.870,.235)],[.032,.052,.022],8),'body',.03); auge(s,T,E,ER,.004,(-.65,1,0),.046,'#fff6ff',bone='body')
fu=T('fuesschen','#8a4ae0',.0085,5200,True,.75,src='#9975cc',tau=.05); rn=np.random.default_rng(2)
for i in range(30):
    a=i/29*pi; r_=.034+.010*rn.random(); d=V(np.sin(a),0,np.cos(a)); q=OC+HI@(V(d[0]*.445,.545,d[2]*.445)-OC); fu.add(ell(tuple(q),(r_*1.15,r_,r_*1.15)),'body',.018); fu.add(ell((d[0]*.450,.255,d[2]*.450),(r_*1.15,r_,r_*1.15)),'body',.018)
cr=T('creme','#fff0d6',.0085,4200,True,.4,src='#fff4e0',tau=.05)
cr.add(custom(lambda p:(lambda q:smax(np.hypot(q[...,0],q[...,2])-.405-.012*np.cos(np.arctan2(q[...,0],q[...,2])*13),np.abs(q[...,1]-.510)-.040,.03))(oben(p)),(0,.50,0),.48),'body',0).add(custom(lambda p:smax(np.hypot(p[...,0],p[...,2])-.410-.012*np.cos(np.arctan2(p[...,0],p[...,2])*13+1),np.abs(p[...,1]-.300)-.036,.03),(0,.30,0),.46),'body',0)
for a,L,o in ((.14,.105,-1),(.46,.075,-1),(.78,.090,-1),(1.10,.060,-1),(.30,.085,1),(.62,.070,1),(.95,.065,1)): # Zähne wachsen aus der Creme
    d=V(np.sin(a),0,np.cos(a)); q=OC+HI@(V(d[0]*.395,.495,d[2]*.395)-OC) if o<0 else V(d[0]*.400,.318,d[2]*.400); cr.add(tube([tuple(q),tuple(q+V(0,o*L*.5,0)+d*.008),tuple(q+V(0,o*L,0))],[.044,.030,.005],6),'body',.012)
ma=T('marmelade','#e0285a',.0085,1500,True,.10,src='#ff4a9a'); ma.add(ell((0,.400,-.05),(.370,.115,.330)),'body')
zu=T('zunge','#ff5a8a',.0078,1100,False,.22,src='#ff5a8a'); zu.add(tube([(-.03,.385,.18),(-.055,.395,.36),(-.085,.330,.500),(-.095,.215,.530),(-.090,.165,.515)],[.090,.088,.084,.066,.035],13,((0,.6,1),.38)),'body',0).groove(tube([(-.045,.425,.30),(-.075,.385,.48),(-.092,.24,.565)],[.001]*3,8),.010,.012)
# ---------- Sahnekrönchen ----------
sa=T('sahne','#ffd0ec',.0074,2400,False,.3,src='#fff6e0'); P=[];r=[]
for i in range(31): u=i/30; a=u*2*pi*2.6; k=.125*(1-u)+.004; P.append((.01+np.sin(a)*k,.815+.215*u,-.075+np.cos(a)*k)); r.append(.066*(1-u)**.8+.007)
sa.add(ell((.01,.805,-.075),(.165,.040,.160)),'body',0).add(tube(P,r,54),'body',.012)
go=T('gold','#ffc43a',.0062,1400,False,.2,1,src='#fff0a0')
for a,h,r_ in ((.5,.870,.026),(1.9,.875,.024),(3.3,.870,.026),(4.7,.880,.022),(5.7,.930,.018),(2.6,.945,.018)): go.add(ell((.01+np.sin(a)*(.165-.5*(h-.86)),h,-.075+np.cos(a)*(.165-.5*(h-.86))),(r_,)*3),'body',0)
go.add(ell((.010,1.045,-.075),(.038,.038,.038)),'body',0)
be=T('beere','#d8204a',.0070,900,False,.2,src='#ff4a9a'); bl=T('blatt','#4ac05a',.0062,400,False,.5,src='#5ae08a'); q=V(.215,.790,-.020)
be.add(tube([tuple(q+V(.045,.095,0)),tuple(q+V(.015,.050,.005)),tuple(q+V(-.015,-.005,.01))],[.030,.062,.036],7),'body',0)
for i in range(5): a=i*1.257; bl.add(zot(tuple(q+V(.040,.100,0)),tuple(V(.3,.35,0)+V(np.cos(a)*.6,-.1,np.sin(a)*.8)),(0,1,0),.070,.022,.4),'body',.006)
ge=T('kern','#ffe27a',.0050,200,False,.4,src='#fff0a0')
for a,b_ in ((.2,.3),(.8,-.2),(1.4,.35),(2.0,-.1),(-.4,-.15),(2.5,.3)): ge.add(ell(tuple(q+V(.018+.05*b_,.055+.07*b_,.0)+V(np.cos(a)*.030,0,np.sin(a)*.060)),(.0085,.011,.0085)),'body',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='schale': k=np.clip(np.sin(p[:,:1]*71)*np.sin(y*67+1)*np.sin(z_*73)-.35,0,1)*1.5; c=lay(c,(1-q)*.35,(.68,.60,.85)); c=lay(c,np.clip(k,0,1)*.4,(.72,.62,.85)); c=lay(c,q*.2,(1.15,1.2,1.05)); c=lay(c,blob(p,tuple(E),(.11,.10,.11))*.4,(.55,.45,.75))
    elif n=='fuesschen': c=lay(c,(1-q)*.3,(.7,.6,.85))
    elif n=='creme': c=lay(c,(1-q)*.25,(.92,.80,.78))
    elif n=='zunge': c=lay(c,(1-q)*.3,(.8,.5,.65))
    return c
auge=lambda p:augen(p,E,ER,'#ff3a9a',(-.12,-.06,1),.22,'#fff6ff')
OFFEN=set()
STOFF=dict(schale='haut',fuesschen='haut',creme='glatt',marmelade='glatt',zunge='haut',sahne='glatt',gold='gold',beere='glatt',blatt='stoff',kern='horn')
DICHTE=dict(auge=1.5)
wichtig=lambda p:(p[:,2]>.22)&(p[:,1]>.20)&(p[:,1]<.94)&(np.abs(p[:,0])<.30)
SCHATTEN=(.20,.08,.26)
