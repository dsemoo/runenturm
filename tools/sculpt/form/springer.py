# Springer (Gegner): Schachtelteufel. Roter Blechkopf mit Narrenkappe auf dicker Feder, Federaugen-Grinsen, Boxhandschuhe, klobige Blechschuhe
from mob import *
S,T=neu(); E=V(.118,1.000,.262); ER=.068
s=T('blech','#e8402e',.0078,5600,True,.25,src='#d8483a',tau=.035); g=T('gold','#ffc63a',.0064,4200,False,.24,1,src='#ffd23a'); st=T('stahl','#b9c4e0',.0072,5600,False,.3,1,src='#b8c0cc')
# ---------- Kopf: gerundete Kiste ----------
s.add(box((0,.960,0),(.285,.240,.255),.115),'head').add(tube([(.020,1.085,.262),(.118,1.112,.266),(.215,1.085,.220)],[.026,.040,.020],8),'head',.02); auge(s,T,E,ER,.004,(-.62,1,0),.046,'#fff8e6')
s.cut(tube([(0,.850,.275),(.100,.868,.270),(.190,.925,.215)],[.046,.044,.012],9),.012); mu=T('mund','#3a0d2a',.0070,500,True,.5,src='#1a1820'); mu.add(ell((0,.865,.195),(.190,.070,.055)),'head')
z=T('zahn','#ffffff',.0055,900,True,.3,src='#dfe6f0')
for x,a in ((.030,.05),(.088,.18),(.142,.42)): z.add(box((x,.884+1.1*x*x,.252-1.2*x*x),(.026,.020,.012),.007,rot(0,a,0)),'head',0).add(box((x,.838+1.1*x*x,.250-1.2*x*x),(.026,.018,.012),.007,rot(0,a,0)),'head',0)
na=T('nase','#ffd23a',.0062,400,False,.2,src='#ffe23a'); na.add(ell((0,.955,.290),(.046,.044,.046)),'head')
for yy in (.745,1.175): g.add(custom(lambda p,yy=yy:smax(np.maximum(smax(np.abs(p[...,0])-.270,np.abs(p[...,2])-.240,.11),-smax(np.abs(p[...,0])-.232,np.abs(p[...,2])-.202,.11)),np.abs(p[...,1]-yy)-.024,.010),(0,yy,0),.36),'head',0)
for sd in (-1,1): g.add(zyl((sd*.292,.960,0),(1,0,0),.070,.062,.022,.008),'head',0)
# ---------- Narrenkappe ----------
v1=T('kappe','#7a3ae8',.0082,3600,False,.55,src='#ffd23a',tau=.04); v2=T('kappe2','#2ac8b8',.0082,2600,False,.55,src='#d8483a',tau=.04)
v1.add(ell((0,1.190,0),(.225,.110,.205)),'head'); 
for t_,P,R_ in ((v1,[(.10,1.220,0),(.270,1.400,.01),(.420,1.380,.03),(.480,1.230,.05)],[.125,.098,.066,.022]),(v2,[(-.10,1.220,0),(-.250,1.430,.0),(-.400,1.460,.03),(-.500,1.340,.05)],[.125,.098,.066,.022]),(v2,[(0,1.240,-.06),(.02,1.440,-.13),(.04,1.530,-.270),(.03,1.440,-.390)],[.120,.100,.068,.022])): t_.add(tube(P,R_,14,None,.05,4,(0,0,1)),'head',.03); g.add(ell(P[-1],(.046,.046,.046)),'head',0)
# ---------- Feder ----------
P=[];n_=46
for i in range(n_+1): t=i/n_; a=t*2*pi*4.2; r_=.190+.035*np.cos(t*2*pi); P.append((np.sin(a)*r_,.190+.500*t,np.cos(a)*r_))
st.add(tube(P,[.036]*len(P),92),'body',0); st.add(tube([(0,.17,0),(0,.45,0),(0,.74,0)],[.060,.050,.060],6,None,.10,0),'body',0)
g.add(zyl((0,.705,0),(0,1,0),.215,.235,.024,.008),'body',0).add(zyl((0,.170,0),(0,1,0),.240,.215,.030,.010),'body',0)
# ---------- Arme: Scherengelenke mit Boxhandschuhen ----------
ha=T('handschuh','#ffb52a',.0078,2600,True,.35,src='#d8483a',tau=.04)
def schere(sd):
    b='arm'+'LR'[sd<0]; X=np.linspace(.060,.250,4)
    for i in range(3):
        for o in (1,-1): st.add(cap((sd*X[i],.715+.028*o,.02+.05*i),(sd*X[i+1],.715-.028*o,.07+.05*i),.0135),b,0)
        g.add(ell((sd*(X[i]+X[i+1])/2,.715,.045+.05*i),(.020,.020,.020)),b,0)
schere(1); schere(-1)
ha.add(ell((.330,.745,.215),(.108,.105,.125)),'arm*').add(ell((.262,.790,.255),(.050,.046,.066)),'arm*',.02).add(custom(lambda p:(lambda q,a:smax(ln(q-(q@a)[...,None]*a)-.076,np.abs(q@a)-.035,.016))(p-V(.285,.725,.110),nz(V(.35,.1,1))),(.285,.725,.110),.10),'arm*',.012); ha.groove(tube([(.250,.700,.335),(.330,.712,.345),(.410,.720,.300)],[.001]*3,7),.010,.012)
# ---------- Schuhe ----------
sc=T('schuh','#8a3ae0',.0078,1800,True,.25,src='#4a4450',tau=.03); sc.add(tube([(.150,.085,-.075),(.156,.085,.080),(.160,.095,.230),(.160,.130,.300)],[.090,.096,.094,.050],9),'leg*').add(cap((.140,.10,-.02),(.135,.200,-.01),.075,.066),'leg*',.03); sc.cut(box((.15,-.09,.1),(.3,.1,.6),.01),.004); g.add(ell((.160,.165,.335),(.036,.036,.036)),'legL',0).add(ell((-.160,.165,.335),(.036,.036,.036)),'legR',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='blech': c=lay(c,(1-q)*.35,(.75,.55,.75)); c=lay(c,blob(p,(.205,.905,.22),(.06,.055,.07))*.8,(1.05,1.9,1.5)); c=lay(c,blob(p,tuple(E),(.10,.09,.10))*.45,(.5,.4,.6)); m_=((np.abs(x-.118)<.022*(1-np.clip((.93-y)/.10,0,1)))&(y<.935)&(y>.83)&(z_>.15)); c=np.where(m_,np.array([.16,.08,.26]),c)
    elif n in('kappe','kappe2'): c=lay(c,(1-q)*.35,(.62,.55,.80)); c=lay(c,(np.sin((p[:,:1]+y)*48)>.72)*.55,(1.5,1.5,.9) if n=='kappe2' else (1.2,2.2,.9))
    elif n=='stahl': c=lay(c,(1-q)*.35,(.55,.55,.78))
    elif n=='schuh': c=lay(c,np.clip((.05-y)/.03,0,1)*.7,(.3,.3,.5)); c=lay(c,(1-q)*.3,(.7,.6,.8))
    return c
auge=lambda p:augen(p,E,ER,'#2ad86a',(.02,-.04,1),.18,'#fff8e6')
OFFEN={'mund'}
STOFF=dict(blech='glatt',gold='gold',stahl='eisen',mund='haut',zahn='horn',nase='glatt',kappe='stoff',kappe2='stoff',handschuh='leder',schuh='glatt')
DICHTE=dict(auge=1.5,mund=.4,stahl=1.)
wichtig=lambda p:(p[:,2]>.16)&(p[:,1]>.78)&(p[:,1]<1.14)&(np.abs(p[:,0])<.24)
SCHATTEN=(.20,.08,.24)
