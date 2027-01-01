# Cherub (Gegner, heilt): lebendig gewordene Marmorputte. Mit Gold geflickte Risse, Locken aus Stein, schiefer Lorbeerkranz, goldene Harfe, selbstzufriedener Blick
from mob import *
S,T=neu(); EB=(.433,.524,0); H=(.587,.413,0); U,N=arm(EB,H); SH=(.240,.630,0)
E=V(.118,1.030,.225); ER=.066
s=T('marmor','#f2e9e4',.0078,7600,True,.34,src='#ffd0b0',tau=.04)
s.add(ell((0,1.040,.0),(.280,.260,.255)),'head').add(ell((.135,.945,.120),(.115,.090,.115)),'head',.05).add(ell((0,.890,.150),(.085,.055,.080)),'head',.05)
s.add(tube([(0,1.010,.245),(0,.985,.290)],[.030,.038],4),'head',.016).add(tube([(.030,1.125,.235),(.115,1.142,.240),(.200,1.105,.190)],[.018,.028,.012],8),'head',.022)
auge(s,T,E,ER,.018,(-.28,1,0),.042,'#fffdf6'); s.cut(tube([(-.080,.920,.262),(0,.908,.268),(.085,.935,.255)],[.006,.013,.004],7),.008)
s.add(ell((0,.560,.020),(.225,.225,.205)),'body').add(ell((0,.500,.080),(.185,.170,.160)),'body',.05).add(cap((0,.70,0),(0,.82,0),.095),'body',.04)
s.add(ell(SH,(.095,.088,.092)),'arm*',.04).add(cap(SH,EB,.078,.068),'arm*',.04).add(cap(EB,tuple(V(*H)-U*.05),.070,.062),'fore*',.03); faust(s,None,H,U,N,.52)
s.add(cap((.104,.330,.01),(.127,.170,.02),.105,.082),'leg*',.05).add(cap((.127,.170,.02),(.130,.060,.02),.076,.056),'shin*',.03).add(ell((.136,.040,.075),(.066,.044,.110)),'shin*',.03)
# Goldflicken in den Rissen
go=T('gold','#ffc43a',.0060,4200,False,.2,1,src='#ffd86a'); rn=np.random.default_rng(5)
def riss(P,bo,r=.0078): go.add(tube([tuple(s.auf(q,.001)[0]) for q in P],[r*.6]+[r]*(len(P)-2)+[r*.4],10),bo,0)
riss([(-.060,1.290,.16),(-.100,1.215,.22),(-.060,1.170,.25),(-.135,1.120,.25)],'head'); riss([(-.100,1.215,.22),(-.180,1.200,.18)],'head'); riss([(.250,1.000,.12),(.205,.960,.19),(.215,.900,.15),(.150,.870,.17)],'head')
riss([(.05,.72,.2),(.10,.64,.22),(.055,.58,.24),(.12,.50,.22)],'body'); riss([(.34,.62,.07),(.37,.56,.07),(.41,.57,.07)],'armL')
# ---------- Locken ----------
lo=T('locken','#e6d6cc',.0078,5200,False,.42,src='#f4c85a',tau=.035)
def locke(q,g,r,w,bo='head'): # Steinlocke: Schnecke auf der Fläche
    g=nz(g); u=nz(np.cross(g,V(.1,1,.05))); v=np.cross(g,u); q=V(*q); P=[];R_=[]
    for i in range(15): t=i/14; a=t*2*pi*1.45*w; k=r*(1-.80*t); P.append(tuple(q+(u*np.sin(a)+v*np.cos(a))*k+g*(.010+.035*t*r/.07))); R_.append(r*(.40-.10*t))
    return tube(P,R_,24)
k_=0
for v,n_,ph in ((.97,1,0),(.72,6,.2),(.38,9,0.35),(.02,8,.0),(-.32,6,.35)):
    for i in range(n_):
        a=ph+i*2*pi/n_; d=V(np.sin(a)*np.sqrt(1-v*v),v,np.cos(a)*np.sqrt(1-v*v))
        if d[2]>.42 and v<.5 or (v<.2 and d[2]>.18): continue
        q,g=s.auf(tuple(V(0,1.045,0)+d*V(.285,.27,.26)),.004); k_+=1; lo.add(locke(q,g,.082-.012*(v<0),1 if k_%2 else -1),'head',.006)
lo.add(tube([(.01,1.285,.190),(-.015,1.245,.262),(.035,1.205,.285),(.050,1.240,.300)],[.034,.030,.022,.008],11),'head',.008)
# ---------- Lorbeerkranz (sitzt schief), Heiligenschein mit Sprung ----------
la=T('lorbeer','#5ac878',.0062,2200,False,.4,src='#d8a040'); AX=nz((.16,1,-.22)); C=V(0,1.175,-.010); u0=nz(np.cross(AX,V(0,0,1))); v0=np.cross(AX,u0)
for i in range(20):
    a=.28+i*(2*pi-.56)/19+pi; d=u0*np.sin(a)+v0*np.cos(a); t_=np.cross(AX,d)*(1 if i<10 else -1); q=C+d*.286; la.add(feder(tuple(q),tuple(-t_*.8+AX*(.45 if i%2 else -.25)+d*.35),tuple(d),.115,.030,.34,.1),'head',0)
go.add(reif(tuple(C+AX*.0),AX,.288,.0125),'head',0)
hs=T('schein','#fff0a0',.0066,1200,False,.2,0,.9,src='#ffd86a'); HC=V(0,1.515,-.040); HA=nz((-.14,1,.16)); uh=nz(np.cross(HA,V(0,0,1))); vh=np.cross(HA,uh)
hs.add(tube([tuple(HC+(uh*np.sin(a)+vh*np.cos(a))*.235) for a in np.linspace(.35,2*pi-.10,34)],[.006]+[.024]*32+[.008],54),'head',0)
hs.add(tube([tuple(HC+(uh*np.sin(a)+vh*np.cos(a))*.250+HA*.03) for a in (.06,.16,.26)],[.004,.020,.006],6),'head',0)
# ---------- Tuch ----------
tu=T('tuch','#3f8cf0',.0085,3400,False,.55,src='#ffffff',tau=.045)
tu.add(custom(lambda p:(lambda y,a,u:(lambda r:smax((np.hypot(p[...,0]/((.205+.100*u)*r),(p[...,2]-.01)/((.190+.095*u)*r))-1)*.19*.85,np.maximum(.165+.055*np.sin(a+.6)+.014*np.cos(a*8)-y,y-.445),.012))(1+.075*u*np.cos(a*8+.5)))(p[...,1],np.arctan2(p[...,0],p[...,2]),np.clip((.45-p[...,1])/.28,0,1.1)),(0,.30,0),.36),'hip',0)
tu.add(tube([(.215,.420,.07),(.105,.560,.215),(-.060,.690,.195),(-.185,.735,.060),(-.160,.690,-.110),(.02,.560,-.200),(.190,.430,-.110)],[.050,.062,.056,.056,.056,.060,.050],22,None,.16,5,(0,0,1),4),'body',.01)
go.add(tube([(np.sin(a)*.232,.432+.008*np.sin(a*9),.012+np.cos(a)*.215) for a in np.linspace(0,2*pi,37)],[.0165]*37,54),'hip',0).add(ell((-.165,.752,.085),(.042,.042,.026)),'body',0)
# ---------- Flügelchen ----------
f1=T('schwinge','#ffffff',.0085,2600,False,.5,src='#ffffff',tau=.04); f2=T('schwinge2','#ffe3a8',.0080,1900,False,.5,src='#e4eeff',tau=.04)
for sd in (1,-1):
    b_='wing'+'LR'[sd<0]; m=lambda q:(sd*q[0],q[1],q[2]); A_=curve([(.090,.690,-.190),(.240,.860,-.255),(.420,.960,-.270),(.560,.985,-.260)],20); f1.add(tube([m(q) for q in A_[::5]]+[m(A_[-1])],[.050,.050,.044,.036,.016],9),b_,.0)
    for i in range(7): t=i/6; q=A_[int(3+16*t)]; f1.add(feder(m(q),m((.15+1.1*t,-1+.75*t,-.05)),m((0,.1,-1)),.30+.05*np.sin(t*3),.058-.010*t,.20),b_,0)
    for i in range(6): t=i/5; q=V(*A_[int(3+15*t)])+V(0,.01,-.030); f2.add(feder(m(q),m((.20+1.0*t,-1+.75*t,-.05)),m((0,.1,-1)),.165,.046-.008*t,.26),b_,0); f2.add(feder(m(V(*q)+V(0,0,.062)),m((.20+1.0*t,-1+.75*t,.05)),m((0,.1,1)),.165,.046-.008*t,.26),b_,0)
# ---------- Harfe ----------
w,u_,n_=waffe(H,U,N,True); g2=go; Y=V(0,1,0); G=V(*w(0,0,.0))
h_=lambda y,z:tuple(G+V(.010,y,z)) # Harfe steht senkrecht in der Ebene y/z
go.add(tube([h_(-.20,-.06),h_(.0,-.02),h_(.24,.02),h_(.36,.05)],[.030,.027,.026,.030],11),'off',0).add(tube([h_(-.20,-.06),h_(-.16,.16),h_(-.02,.33),h_(.14,.42)],[.040,.046,.040,.028],11),'off',.01).add(tube([h_(.36,.05),h_(.30,.16),h_(.21,.26),h_(.20,.36),h_(.14,.42)],[.030,.032,.030,.028,.024],13),'off',.01)
go.add(tube([h_(.36,.05),h_(.44,.02),h_(.43,-.06),h_(.37,-.05),h_(.385,-.01)],[.028,.026,.022,.018,.008],12),'off',.006)
sa=T('saiten','#bff4ff',.0050,1000,False,.1,0,.9,src='#ffffff')
for t_ in np.linspace(.14,.86,6):
    a_=V(*h_(0,0)); k=t_; top=np.array([(.36,.05),(.30,.16),(.21,.26),(.20,.36)]); bot=np.array([(-.19,-.02),(-.15,.16),(-.02,.33),(.10,.40)]); I=lambda T_,k:T_[int(k*3)]*(1-(k*3)%1)+T_[min(3,int(k*3)+1)]*((k*3)%1); p1,p2=I(top,k),I(bot,k); sa.add(cap(h_(*p1),h_(*p2),.0072),'off',0)
E_=T('edelstein','#4af0c0',.0060,300,False,.1,0,.6,src='#3a8ae0'); E_.add(ell(h_(.405,-.02),(.036,.022,.022)),'off',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('marmor','locken'):
        v=np.abs(np.sin(p[:,:1]*13+y*9+2.2*np.sin(y*11+z_*7)+1.4*np.sin(p[:,:1]*23-z_*17))); c=lay(c,np.clip(1-v*7,0,1)*.55,(.62,.62,.74)); c=lay(c,(1-q)*.35,(.70,.66,.84)); 
        if n=='marmor': c=lay(c,blob(p,(.165,.950,.20),(.065,.050,.07))*.75,(1.05,.66,.64)); c=lay(c,blob(p,(0,.985,.29),(.045,.045,.04))*.5,(1.04,.72,.70)); c=lay(c,blob(p,tuple(E),(.095,.085,.09))*.4,(.62,.52,.62)); c=lay(c,blob(p,(0,.90,.26),(.09,.022,.04))*.5,(.85,.45,.5))
    elif n=='tuch': c=lay(c,(1-q)*.4,(.55,.60,.85))
    elif n in('schwinge','schwinge2'): c=lay(c,(1-q)*.3,(.74,.78,.95))
    elif n=='lorbeer': c=lay(c,(1-q)*.3,(.55,.65,.7)); c=lay(c,q*.25,(1.35,1.2,.8))
    return c
auge=lambda p:augen(p,E,ER,'#3a9aff',(-.10,-.14,1),.24,'#fffdf6')
OFFEN={'tuch','schwinge','schwinge2'}
STOFF=dict(marmor='glatt',gold='gold',locken='glatt',lorbeer='haut',schein='glut',tuch='stoff',schwinge='haar',schwinge2='haar',saiten='glut',edelstein='glut')
DICHTE=dict(auge=1.5,saiten=.5)
wichtig=lambda p:(p[:,1]>.84)&(p[:,1]<1.18)&(np.abs(p[:,0])<.23)&(p[:,2]>.12)&(p[:,2]<1)
SCHATTEN=(.20,.16,.32)
