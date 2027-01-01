# Sock (Gegner): Sockenschlange. Geringelter Strick, verschiedene Knopfaugen, Reißverschluss-Maul, Flicken auf der Ferse, Wollschopf und loser Faden
from mob import *
S,T=neu()
s=T('strick','#fff0d6',.0082,9000,True,.85,src='#f4f0e6',tau=.03)
Z=[0,-.245,-.49,-.734,-.979]; R0=[.215,.200,.172,.140,.105]; Y=[.205,.200,.185,.170,.160]
for i in range(4): s.add(tube([(0,Y[i],Z[i]),(0,(Y[i]+Y[i+1])/2,(Z[i]+Z[i+1])/2),(0,Y[i+1],Z[i+1])],[R0[i],(R0[i]+R0[i+1])/2,R0[i+1]],7),'b%d'%i,.05)
s.add(tube([(0,.160,-.979),(0,.165,-1.14),(0,.190,-1.29)],[.105,.110,.075],7),'b4',.05)
s.add(tube([(0,.205,.0),(0,.270,.085),(0,.380,.110)],[.215,.215,.195],7),'hip',.06).add(tube([(0,.340,.100),(0,.450,.110),(0,.570,.115)],[.200,.188,.178],7),'n1',.05).add(tube([(0,.560,.115),(0,.700,.130),(0,.840,.150)],[.178,.168,.165],7),'n2',.05)
s.add(ell((0,.930,.170),(.225,.175,.205)),'head',.06).add(tube([(0,.930,.260),(0,.910,.420),(0,.905,.500)],[.195,.175,.130],8,((0,1,0),.66)),'head',.05)
s.add(tube([(0,.760,.200),(0,.725,.380),(0,.730,.500)],[.165,.155,.115],8,((0,1,0),.42)),'jaw',.02)
s.add(tube([(.025,1.105,.300),(.110,1.135,.310),(.205,1.105,.235)],[.030,.045,.020],8),'head',.02)
for i in range(26): # Strickrippen quer zum Schlauch
    t=i/25; 
    if t<.62: z=-1.20+t/.62*1.18; j=min(3,int(-z/.245)) if z<0 else 0; r=np.interp(-z,[0,.245,.49,.734,.979,1.2],[.215,.2,.172,.14,.105,.1]); y_=np.interp(-z,[0,.245,.49,.734,.979,1.2],[.205,.2,.185,.17,.16,.18]); s.groove(reif((0,y_,z),V(0,0,1),r+.006,.007),.012,.010)
    else: y_=.33+(t-.62)/.38*.47; s.groove(reif((0,y_,.11+.03*(y_>.7)),V(0,1,.1),np.interp(y_,[.33,.57,.8],[.200,.178,.166])+.006,.007),.012,.010)
rt=T('ferse','#ff5a4a',.0076,2600,True,.85,src='#3f8ad0',tau=.02); rt.add(ell((0,.890,.455),(.150,.090,.110)),'head').cut(box((0,.770,.50),(.3,.055,.3),.01),.01); rt.add(tube([(0,.715,.400),(0,.715,.530)],[.140,.100],6,((0,1,0),.44)),'jaw').add(ell((0,.190,-1.290),(.090,.090,.090)),'b4',.02)
m=T('maul','#c2203e',.0078,500,True,.6,src='#e8574a'); m.add(tube([(0,.835,.230),(0,.820,.420)],[.150,.110],6,((0,1,0),.35)),'head')
zu=T('zunge','#ff8ab0',.0066,600,False,.7,src='#ff8a9a'); zu.add(tube([(0,.785,.300),(.01,.790,.480),(.03,.740,.610),(.04,.650,.640)],[.075,.078,.070,.045],10,((0,1,.3),.32)),'jaw',0).groove(tube([(0,.815,.33),(.015,.815,.49),(.035,.755,.640)],[.008]*3,8),.010,.006)
re=T('reiss','#ffc63a',.0054,1600,True,.25,1,src='#ffffff')
for i in range(7):
    a=i/6*1.25; q=V(np.sin(a)*.172,.842,.330+np.cos(a)*.190); re.add(box(tuple(q),(.015,.026,.018),.005,rot(0,a,0)),'head',0); q=V(np.sin(a)*.150,.785,.345+np.cos(a)*.175); re.add(box(tuple(q),(.014,.024,.017),.005,rot(0,a,0)),'jaw',0)
k1=T('knopf1','#ffc62e',.0056,900,False,.25,src='#2a2438'); k2=T('knopf2','#39c6ff',.0056,900,False,.25,src='#2a2438'); fa=T('faden','#2a1c48',.0052,900,False,.7,src='#2a2438')
for k_,x,r in ((k1,.115,.088),(k2,-.115,.070)):
    n_=nz((np.sign(x)*.42,.18,1)); q=V(x,1.030,.335 if x>0 else .340); k_.add(zyl(tuple(q),tuple(n_),r,r,.016,.010),'head',0).add(reif(tuple(q+n_*.014),tuple(n_),r*.80,.013),'head',.004); u=nz(np.cross(n_,V(0,1,0))); v=np.cross(u,n_)
    for a in (.785,2.356): d=u*np.cos(a)+v*np.sin(a); fa.add(cap(tuple(q-d*r*.34+n_*.026),tuple(q+d*r*.34+n_*.026),.012),'head',0)
    for a in (.785,2.356,3.927,5.498): fa.add(ell(tuple(q+(u*np.cos(a)+v*np.sin(a))*r*.36+n_*.018),(.014,.014,.014)),'head',0)
bl=T('ringel','#2f8cf0',.0078,2600,False,.85,src='#3f8ad0')
# Flicken
fl=T('flicken','#a04ae0',.0066,1000,False,.8,src='#3f8ad0'); q_,g_=s.auf((.30,.30,-.42)); u=nz(np.cross(g_,V(0,0,1))); v=np.cross(g_,u); fl.add(ell(tuple(q_),(.10,.10,.10)),'b2',0); S.pop('ringel')
fl.cut(custom(lambda p:.016-np.abs((p-q_)@g_),tuple(q_),.16),.006); fl.cut(custom(lambda p:.072-np.maximum(np.abs((p-q_)@u),np.abs((p-q_)@v)),tuple(q_),.16),.012)
for i in range(4):
    for a,b in ((u,v),(v,u)):
        for sd in (-1,1): c=q_+a*sd*.072+b*(i-1.5)*.034; fa.add(cap(tuple(c-a*.016+g_*.012),tuple(c+a*.016+g_*.006),.006),'b2',0)
# Wollschopf
w=T('wolle','#ffb02e',.0078,2400,False,.85,src='#ffc83a',tau=.04)
for i,(x,z,tx,tz,L) in enumerate(((0,.13,.05,.1,.22),(.06,.11,.55,.1,.20),(-.06,.11,-.5,.05,.21),(.03,.06,.3,-.5,.22),(-.04,.05,-.35,-.6,.20),(.10,.07,1.0,-.2,.17),(-.10,.07,-1.0,-.15,.17),(0,.16,.1,.8,.15))): w.add(tube([(x,1.080,z),(x+tx*L*.35,1.090+L*.55,z+tz*L*.35),(x+tx*L*.8,1.085+L*.85,z+tz*L*.8),(x+tx*L*1.15,1.085+L*.62,z+tz*L*1.15)],[.030,.030,.028,.016],10,None,.16,2,(0,0,1),6),'head',.006)
fa2=T('strang','#2f8cf0',.0060,600,False,.8,src='#3f8ad0'); fa2.add(tube([(0,.260,-1.34),(.03,.330,-1.38),(.09,.330,-1.36),(.08,.270,-1.34),(.03,.290,-1.40),(.06,.380,-1.44)],[.012]*6,18),'b4',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); z_=p[:,2:3]
    if n=='strick':
        t=np.where((y>.40)|(z_>.05),y-.20,z_); k=((t*6.2)%1<.46)&(y<.84)&~((z_>.33)&(y>.60)); c=np.where(k,np.array([.13,.47,.92]),c); c=lay(c,(1-q)*.35,(.70,.66,.80)); m_=np.abs(np.sin(np.arctan2(p[:,:1],np.where(z_<.02,y-.19,z_-.12))*17)); c=lay(c,(m_<.30)*.35,(.66,.62,.72))
    elif n=='ferse': m_=np.abs(np.sin(p[:,:1]*95)); c=lay(c,(m_<.3)*.35,(.68,.6,.7)); c=lay(c,(1-q)*.3,(.75,.55,.6))
    elif n=='flicken': k=(np.abs(((y*21)%1)-.5)<.14)|(np.abs(((z_*21)%1)-.5)<.14); c=np.where(k,np.array([1.,.86,.42]),c)
    elif n=='wolle': c=lay(c,(1-q)*.35,(.8,.5,.45))
    return c
auge=lambda p:np.tile(hexc('#ffc62e'),(len(p),1))
STOFF=dict(strick='stoff',ferse='stoff',maul='stoff',zunge='stoff',reiss='gold',knopf1='glatt',knopf2='glatt',faden='stoff',flicken='stoff',wolle='stoff',strang='stoff')
wichtig=lambda p:(p[:,1]>.70)&(p[:,1]<1.14)&(p[:,2]>.24)
SCHATTEN=(.18,.12,.26)
DICHTE=dict(maul=.5)
