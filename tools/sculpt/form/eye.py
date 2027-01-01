# Eye (Gegner): Augentyrann an der Kette. Riesiges Schlitzauge, gepanzerte Lider mit Dornwimpern, Stirnkrone aus kleinen Stielaugen, gesprengte Eisenfessel
from mob import *
S,T=neu(); C=V(0,1.350,0); R=.425; EE=C
T('auge','#fff8ee',.0080,2600,False,.06,0,.35).add(ell(tuple(C),R),'body')
s=T('lid','#8a2fc8',.0092,7600,True,.5,src='#8a3ab0',tau=.03)
s.add(lid(C,R,1,.145,(0,1,-.28),.050),'body',0).add(lid(C,R,0,.235,(0,-1,-.25),.046),'body',.01).add(ell((0,1.350,-.150),(.455,.460,.370)),'body',.03); s.cut(ell((0,1.350,.235),(.50,.20,.30)),.02) if False else None
s.add(tube([(0,1.545,.430),(.17,1.575,.395),(.32,1.600,.290),(.43,1.560,.120)],[.046,.062,.058,.020],12),'body',.03).add(tube([(0,1.110,.370),(.17,1.130,.345),(.31,1.190,.265),(.42,1.290,.120)],[.036,.040,.036,.016],12),'body',.03)
for i in range(3): s.groove(tube([(0,1.640+.055*i,.345-.06*i),(.16,1.655+.05*i,.310-.06*i),(.30,1.650+.04*i,.215-.06*i)],[.014,.013,.006],9),.022,.014)
for q,r in (((.30,1.70,.05),.040),((.22,1.78,-.10),.050),((.40,1.48,-.08),.040),((.36,1.60,-.16),.055),((.38,1.20,-.10),.045),((.10,1.82,-.22),.045),((.25,1.00,-.05),.040)): s.add(ell(q,(r,r,r)),'body',.02)
# Dornwimpern
d=T('dorn','#ffe2b0',.0068,2200,True,.3,src='#f4ecff')
for a in (0,.30,.60,.90,1.18): p0=V(np.sin(a)*.440,1.580-.02*a,np.cos(a)*.440+.015); o=nz(V(np.sin(a)*1.0,.55,np.cos(a)*1.0)); d.add(tube([tuple(p0-o*.03),tuple(p0+o*.07+V(0,.012,0)),tuple(p0+o*.145+V(0,.060,0))],[.030,.022,.002],7),'body',0)
for a in (.22,.58,.94): p0=V(np.sin(a)*.395,1.105+.05*a,np.cos(a)*.395); o=nz(V(np.sin(a),-.45,np.cos(a))); d.add(tube([tuple(p0-o*.03),tuple(p0+o*.05),tuple(p0+o*.095+V(0,-.03,0))],[.022,.016,.002],6),'body',0)
# Stielaugen als Krone
st=T('stiel','#b44ae0',.0078,2400,False,.45,src='#8a3ab0',tau=.02); w=T('augapfel','#fff8ee',.0062,1500,False,.06,0,.3,src='#ffffff')
SA=[((-.17,1.755,-.02),(-.235,1.960,.03),.062),((.02,1.800,-.06),(.02,2.040,.00),.072),((.20,1.745,-.02),(.265,1.920,.05),.058)]
for a,b,r in SA: a,b=V(*a),V(*b); st.add(tube([tuple(a),tuple(a*.5+b*.5+V(.03,0,-.05)),tuple(b-V(0,r*.8,.01))],[.056,.036,.032],9),'body',.02).add(lid(b,r,1,r*.34,(-.25*np.sign(a[0]+.001),1,-.1),.013),'body',.01).add(lid(b,r,0,r*.72,(0,-1,-.1),.012),'body',.01); w.add(ell(tuple(b),r),'body',0)
# Fangarme
f=T('arm','#a83ad0',.0078,6400,False,.45,src='#8a3ab0',tau=.02); su=T('napf','#5af0ff',.0060,1100,False,.25,0,.5,src='#5af0ff')
X=(.13,.26,.13,-.13,-.26,-.13); Z_=(.225,0,-.225,-.225,0,.225)
for i in range(6):
    dd=V(X[i],0,Z_[i]); u=nz(dd); k=.90+.0*i; P0=V(0,1.330,0)+dd; P1=V(dd[0]*1.325,1.070,dd[2]*1.325); P2=V(dd[0]*1.654,.789,dd[2]*1.654); n_='t%d'%i; L=1.0-.18*(i%2)
    f.add(tube([tuple(P0-u*.06+V(0,-.08,0)),tuple(P0*.5+P1*.5+u*.02),tuple(P1)],[.100,.074,.062],8),n_,.03).add(tube([tuple(P1),tuple(P1*.5+P2*.5-u*.02),tuple(P2)],[.062,.052,.044],8),n_+'b',.02); E3=P2+V(0,-.20*L,0); f.add(tube([tuple(P2),tuple(P2+u*.03+V(0,-.11*L,0)),tuple(E3+u*.075),tuple(E3+u*.140+V(0,.040,0)),tuple(E3+u*.120+V(0,.095,0))],[.044,.036,.028,.020,.006],12),n_+'c',.015)
    for t,q,bo in ((0,P1+V(0,.06,0),n_),(1,P1*.65+P2*.35,n_+'b'),(2,P1*.25+P2*.75,n_+'b'),(3,P2+V(0,-.05,0),n_+'c')): r=.024-.003*t; su.add(ell(tuple(q+u*(.060-.007*t)),(r,r,r)),bo,0)
# Fessel
ei=T('eisen','#6a76a0',.0070,1700,False,.3,1,src='#120820'); q0=V(.13,1.175,.240); ei.add(reif((-.300,1.190,0),nz((.3,1,0)),.088,.026),'t4',0)
for j in range(3): ei.add(reif((-.385-.012*j,1.130-.072*j,.018*j),nz((1,0,.2)) if j%2 else nz((0,.1,1)),.032,.011),'t4',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='lid': c=lay(c,(1-q)*.4,(.60,.50,.78)); c=lay(c,q*.25,(1.3,1.15,1.15)); k=np.clip(np.sin(p[:,:1]*17+1)*np.sin(y*19)*np.sin(z_*16+2)*3-1.1,0,1); c=c*(1-k*.6)+np.array([1.,.38,.72])*k*.6; c=lay(c,np.clip(((np.abs(y-1.35))-.03)/-.25+1,0,1)*(z_>.15)*.3,(1.3,.6,.8))
    elif n in('arm','stiel'): c=lay(c,(1-q)*.35,(.6,.5,.8)); c=lay(c,np.clip((1.0-y)/.45,0,1)*.8*(n=='arm'),(1.55,.95,.85))
    elif n=='augapfel':
        for _,b,r in SA:
            b=V(*b); g=(p-b)/r; m_=(ln(p-b)<r*1.3); v=nz((-.1*np.sign(b[0]),-.10,1)); a=np.arccos(np.clip(g@v,-1,1)); c=np.where((m_&(a<.62))[:,None],np.array([1.,.72,.12]),c); c=np.where((m_&(a<.30))[:,None],np.array([.05,.03,.08]),c); c=np.where((m_&(np.arccos(np.clip(g@nz((.3,.4,1)),-1,1))<.16))[:,None],1.,c)
    elif n=='dorn': c=lay(c,(1-q)*.3,(.8,.55,.6))
    return c
def auge(p):
    c=augen(p,C,R,'#22c8ff',(0,-.02,1),.30,'#fff4ec',1.9); g=(p-C)/R; a=np.arccos(np.clip(g[:,2],-1,1))[:,None]; w_=np.arctan2(g[:,1:2],g[:,:1]); k=(np.abs(np.sin(w_*5.5+1.2*np.sin(a*9)+.5*np.sin(a*23)))<.055*np.clip((a-.66)*2.2,0,1.3))&(a>.68); c=np.where(k,np.array([.92,.16,.28]),c); i=(a<.56)&(a>.14); return np.where(i,c*(.80+.45*np.clip(np.sin(w_*34),0,1)),c)
STOFF=dict(lid='haut',dorn='horn',stiel='haut',augapfel='auge',arm='haut',napf='glut',eisen='eisen')
DICHTE=dict(auge=1.2)
wichtig=lambda p:(p[:,2]>.20)&(p[:,1]>1.05)&(p[:,1]<1.65)
SCHATTEN=(.16,.06,.32)
