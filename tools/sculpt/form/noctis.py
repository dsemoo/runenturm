# Noctis (Boss Storm Pinnacle): Sternguckerin unter den Eulen. Riesige Augenscheiben, krummer Zauberhut mit Mond, Umhang als Nachthimmel, Stab mit laufendem Planetenmodell
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); nz=lambda a:a/ln(a); H=V(1.378,.895,0); SH=V(.63,1.43,0); EL=V(1.037,1.139,0); E=V(.205,1.985,.452); ER=.128
# ---------- Gefieder ----------
f=T('feder','#6b4fa8',.0120,9500,True,.74,tau=.045)
f.add(ell((0,1.020,-.010),(.560,.620,.480)),'body').add(ell((0,1.420,-.020),(.470,.300,.390)),'body',.10).add(ell((0,1.960,.000),(.520,.430,.420)),'head').add(ell((0,2.120,-.03),(.420,.320,.380)),'head',.08)
f.add(ell(tuple(SH+V(-.06,-.02,0)),(.230,.235,.235)),'arm*',.05).add(cap(tuple(SH),tuple(EL),.165,.140),'arm*',.05).add(cap(tuple(EL),tuple(H-U*.13),.140,.105),'fore*',.04)
f.add(cap((.291,.560,.02),(.322,.330,.03),.215,.150),'leg*',.06).add(cap((.322,.330,.03),(.335,.200,.03),.145,.105),'shin*',.04)
def feder(t,p0,d,o,L,w,bn,k=.006): # eine Feder: Blatt mit runder Spitze und Kiel
    p0=V(*p0); d=nz(V(*d)); o=nz(V(*o)); s_=np.cross(d,o)
    def fn(p):
        q=p-p0; y=q@d; x=q@s_; n=q@o; u=np.clip(y/L,0,1); W=w*np.sqrt(np.clip(u*3.2+.18,0,1))*np.sqrt(np.clip(1.02-u**3.2,0,1)); nn=n-.10*L*u*u*0-.030*(1-np.clip(np.abs(x)/w,0,1)); e=np.hypot(np.maximum(np.abs(x)-W*.80,0),np.maximum(np.maximum(y-L,-y),0)); return (np.hypot(e,nn)-.022-W*.05)*.75
    t.add(custom(fn,tuple(p0+d*L*.5),L*.62+w),bn,k)
for sd in (1,-1): # Federohren
    for k,(a,L) in enumerate(((.15,.46),(.50,.40),(.85,.30))): feder(f,(.300,2.240-.03*k,-.02-.04*k),(.55+.5*a,1-.55*a,-.18),(.25,.15,1),L,.085,'head',.02) if sd>0 else None
d2=T('schwinge','#4d3a8c',.0115,6500,True,.72,tau=.03)
for i,(t_,L) in enumerate(((.05,.36),(.28,.46),(.52,.54),(.76,.58))): c=SH+(EL-SH)*t_; feder(d2,tuple(c-N*.03+V(0,0,-.03)),tuple(-N*.94+U*(.10+.10*i)),(0,0,1),L,.105,'arm*')
for i,(t_,L) in enumerate(((.00,.60),(.25,.58),(.50,.54),(.74,.46),(.95,.36))): c=EL+(H-U*.1-EL)*t_; feder(d2,tuple(c-N*.03+V(0,0,-.02)),tuple(-N*.94+U*(.24+.12*i)),(0,0,1),L,.100,'fore*')
d3=T('deck','#8a6fd0',.0110,4200,True,.72,tau=.03)
for i,(t_,L) in enumerate(((.10,.25),(.38,.28),(.66,.28),(.94,.27))): c=SH+(EL-SH)*t_; feder(d3,tuple(c-N*.02+V(0,0,.125)),tuple(-N*.95+U*(.10+.08*i)+V(0,0,.10)),(0,.10,1),L,.095,'arm*')
for i,(t_,L) in enumerate(((.20,.26),(.48,.24),(.76,.20))): c=EL+(H-U*.1-EL)*t_; feder(d3,tuple(c-N*.01+V(0,0,.110)),tuple(-N*.95+U*(.25+.10*i)+V(0,0,.10)),(0,.10,1),L,.085,'fore*')
b_=T('brust','#f4e3c2',.0105,7000,True,.74,tau=.04); b_.add(ell((0,1.020,.130),(.445,.520,.405)),'body').add(ell((0,1.420,.110),(.350,.200,.310)),'body',.06)
for r_ in range(6): # Brustfedern wie Dachziegel
    y=1.440-.155*r_; 
    for i in range(4):
        x=(i+.5*(r_%2))*.150
        if x>.44-.10*(r_==5): continue
        zz=.130+.405*np.sqrt(max(.02,1-(x/.475)**2-((y-.06-1.02)/.60)**2)); feder(b_,(x,y,zz-.012),(x*.25,-1,.10+.10*(y-1.)),(x*1.3,.10,1),.185,.082,'body',.004)
# ---------- Gesicht ----------
m=T('maske','#fbeed2',.0095,5000,True,.70); m.add(ell((.208,1.975,.300),(.272,.280,.145),rot(0,.22,0)),'head').add(ell((0,1.800,.330),(.180,.130,.110)),'head',.05).cut(ell(tuple(E+V(.0,0,.02)),(.158,.158,.11)),.020)
for a in np.linspace(0,2*pi,19)[:-1]: c=V(.208,1.975,.420); d_=V(np.cos(a),np.sin(a),0); m.groove(tube([tuple(c+d_*.175+V(0,0,.01)),tuple(c+d_*.235+V(0,0,-.02)),tuple(c+d_*.290+V(0,0,-.08))],[.001]*3,6),.016,.011)
r_=T('augenring','#3a2a78',.0080,1600,True,.55); r_.add(reif(tuple(E+V(0,0,.030)),nz(V(.20,0,1)),.136,.024),'head')
f.add(tube([(.018,2.050,.520),(.120,2.155,.545),(.290,2.215,.470),(.440,2.290,.300),(.530,2.400,.130)],[.050,.066,.070,.055,.008],13,None,.14,4),'head',.02) # grimmige Brauenfedern
T('auge','#ffc23a',.0070,1100,True,.05,0,.35).add(ell(tuple(E),ER),'head')
sb=T('schnabel','#f2a52c',.0085,1400,False,.26); sb.add(tube([(0,1.950,.500),(0,1.900,.585),(0,1.820,.600),(0,1.745,.545)],[.062,.066,.046,.005],10,((0,0,1),1.15)),'head').add(tube([(0,1.820,.500),(0,1.775,.545),(0,1.750,.540)],[.056,.040,.010],6),'head',.01)
# ---------- Krallen ----------
kl=T('klaue','#f2a52c',.0095,3200,True,.45); kn=T('kralle','#3a2c50',.0080,1400,True,.22)
for a,L in ((-.55,.200),(.0,.230),(.55,.200),(pi,.130)): o=V(np.sin(a),0,np.cos(a)); c=V(.338,.090,.040); kl.add(tube([tuple(c),tuple(c+o*L*.5+V(0,.020,0)),tuple(c+o*L+V(0,-.030,0))],[.072,.062,.052],8),'shin*',.02); kn.add(tube([tuple(c+o*L*.95+V(0,-.02,0)),tuple(c+o*(L+.07)+V(0,-.015,0)),tuple(c+o*(L+.13)+V(0,-.070,0))],[.044,.034,.004],7),'shin*',0)
kl.add(cap((.335,.220,.03),(.338,.090,.040),.070,.075),'shin*',.02); faust(kl,kn,tuple(H),U,N,.98)
# ---------- Zauberhut ----------
hu=T('hut','#2f2f86',.0110,5200,False,.66); HA=nz(V(-.07,1,-.10)); HC=V(0,2.330,-.030)
hu.add(custom(lambda p:(lambda q,y:(lambda l,a:np.maximum(np.abs(y-.030*np.cos(a*3+.6)-.10*np.clip(l-.25,0,1)**2)-.026,l-.540-.020*np.cos(a*5))*.8)(ln(q-y[...,None]*HA),np.arctan2(q[...,0],q[...,2])))(p-HC,(p-HC)@HA),tuple(HC),.60),'head',0)
hu.add(tube([tuple(HC),(-.02,2.540,-.055),(-.035,2.760,-.080),(.025,2.950,-.100),(.165,3.060,-.120),(.310,3.030,-.120)],[.345,.285,.205,.135,.082,.012],18),'head',.05)
for y,x,z_,r in ((2.64,-.03,-.065,.262),(2.82,-.02,-.088,.190),(2.955,.03,-.10,.140)): hu.groove(reif((x,y,z_),nz(V(.12,1,-.1)),r,.001),.018,.020)
g=T('gold','#f4b53a',.0085,6000,False,.20,1); g.add(custom(lambda p:(lambda q,y:np.hypot(np.abs(ln(q-y[...,None]*HA)-.322)-.010,np.maximum(np.abs(y-.090)-.030,0))-.014)(p-HC,(p-HC)@HA),tuple(HC),.42),'head',0)
def mond(c,o,r,bn,dr=0.): # Mondsichel
    c=V(*c); o=nz(V(*o)); a=nz(np.cross(V(0,1,0),o)); b=np.cross(o,a); a,b=a*np.cos(dr)+b*np.sin(dr),b*np.cos(dr)-a*np.sin(dr)
    g.add(custom(lambda p:(lambda x,y,n:smax(smax(np.hypot(x,y)-r,r*.80-np.hypot(x-r*.46,y),.008),np.abs(n)-.020,.010))((p-c)@a,(p-c)@b,(p-c)@o),tuple(c),r*1.1),bn,0)
mond((0,2.480,.318),(0,-.10,1),.098,'head',.3); g.add(cap((.310,3.030,-.120),(.345,2.960,-.120),.010),'head',0); mond((.350,2.890,-.120),(0,0,1),.072,'head',-.4)
# ---------- Umhang als Nachthimmel ----------
um=T('umhang','#2a2a7c',.0125,4200,False,.62,tau=.09)
def tuch(lo,hi):
    def fn(p):
        y=p[...,1]; x=p[...,0]; u=np.clip((1.50-y)/1.30,0,1.05); z0=-.445-.23*u+(.016+.045*u)*np.cos(x*13+1.3*np.sin(y*2.5))+.26*(np.abs(x)/(.46+.34*u))**2.6; w=.44+.36*u; lo_=.165+.060*np.cos(x*13); return np.maximum(smax(smax(np.abs(p[...,2]-z0)*.8-.0190,np.abs(x)-w,.016),np.maximum(lo_-y,y-1.580),.016),np.maximum(lo-y,y-hi))*.66
    return custom(fn,(0,.88,-.45),1.12)
um.add(tuch(.700,2),'cape',0).add(tuch(-1,.705),'cape2',.004)
um.add(ring(1.560,.440,.400,.062,.040,-.02,-.10),'body',.03)
for sd in (1,-1): g.add(ell((sd*.215,1.575,.365),(.062,.062,.030)),'body',0)
g.add(tube([(-.215,1.575,.385),(-.11,1.515,.465),(0,1.485,.500),(.11,1.515,.465),(.215,1.575,.385)],[.014]*5,12),'body',.004); mond((0,1.400,.545),(0,.1,1),.082,'body',1.57)
# ---------- Sternenstab ----------
W=V(-1.378,.895,0); w=lambda x,y,z_:(W[0]+x,W[1]+y,z_)
ho=T('holz','#7a4c34',.0080,2400,False,.60); ho.add(tube([w(0,0,3.10),w(.014,-.010,3.60),w(-.012,.010,4.10),w(.010,0,4.60),w(0,0,4.86)],[.034,.044,.040,.046,.052],20,None,.16,4,(0,1,0),2.),'wep')
OC=V(W[0],W[1],5.235)
for zz,r,t_ in ((3.12,.044,.022),(3.74,.050,.016),(4.28,.050,.016),(4.84,.062,.028)): g.add(reif(w(0,0,zz),V(0,0,1),r,t_),'wep',.004)
for sd in (1,-1): g.add(tube([w(0,0,4.84),w(sd*.170,0,4.900),w(sd*.300,0,5.060),w(sd*.335,0,5.235)],[.034,.032,.026,.020],12),'wep',.01)
for ax,r,t_ in ((V(0,1,.0),.335,.021),(nz(V(.55,.35,.75)),.270,.016),(nz(V(-.60,.45,.66)),.212,.014)): g.add(reif(tuple(OC),ax,r,t_,1.),'wep',.004)
st=T('stern','#8feaff',.0080,2400,False,.12,0,1.0); st.add(ell(tuple(OC),.108),'wep')
pl=T('planet','#ff7ab8',.0075,900,False,.35,0,.25)
for ax,r,a,s_ in ((nz(V(.55,.35,.75)),.270,.6,.048),(nz(V(.55,.35,.75)),.270,3.5,.036),(nz(V(-.60,.45,.66)),.212,2.0,.036),(V(0,1,0),.335,5.1,.050)): t1=nz(np.cross(ax,V(.1,.2,1))); t2=np.cross(ax,t1); pl.add(ell(tuple(OC+(t1*np.cos(a)+t2*np.sin(a))*r),s_),'wep',0)
# Sterne auf Hut und Umhang: kleine vierzackige Plättchen
def sternchen(t,q,r,bn): c,n=t.auf(q,.002); a=nz(np.cross(n,V(.2,1,.1))); b=np.cross(n,a); g2.add(custom(lambda p:(lambda x,y,z_:np.maximum(np.sqrt(np.abs(x)/r)+np.sqrt(np.abs(y)/r)-1,0)*r*.35+np.abs(z_)*.6-.0065)((p-c)@a,(p-c)@b,(p-c)@n),tuple(c),r*1.1),bn,0)
g2=T('sternchen','#ffe28a',.0055,3600,False,.3,0,.8)
for q,r in (((.16,2.66,.16),.050),((-.20,2.62,.10),.042),((.05,2.80,.12),.040),((-.14,2.80,-.02),.036),((.16,2.56,-.20),.046),((-.06,2.62,-.33),.050),((.10,2.97,.0),.034)): sternchen(hu,q,r,'head')
for x,y,r in ((.10,1.30,.060),(-.24,1.22,.048),(.30,1.05,.046),(-.06,.98,.066),(-.34,.86,.050),(.16,.78,.052)): sternchen(um,(x,y,-.70),r,'cape')
for x,y,r in ((.38,.58,.056),(-.14,.56,.064),(.10,.38,.050),(-.42,.40,.052)): sternchen(um,(x,y,-.82),r,'cape2')
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=p[:,:1]; z_=p[:,2:3]
    if n=='feder': c=lay(c,(1-q)*.35,(.58,.50,.74)); k=np.clip(np.sin(x*26)*np.sin(y*24+z_*9)*3-1.4,0,1)*(z_<.3); c=lay(c,k*.55,(1.45,1.45,1.35)); c=lay(c,np.clip((y-2.28)/.3,0,1)*(np.abs(x)>.28)*.5,(.60,.50,.72)); c=lay(c,blob(p,tuple(E),(.26,.26,.2))*.3,(.6,.5,.8))
    elif n in('schwinge','deck'): t=np.clip(((SH[None]-np.c_[np.abs(x),y,z_])@N)[:,None]/.62,0,1); c=lay(c,t*.55,(.62,.55,.72) if n=='schwinge' else (1.25,1.2,1.15)); b=np.clip(np.sin(t*30)*2.5-1.2,0,1)*(t>.3); c=lay(c,b*.6,(1.9,1.8,1.5))
    elif n=='brust': c=lay(c,(1-q)*.35,(.80,.64,.62)); c=lay(c,np.clip(np.sin(y*40.5+.9)*2-1.1,0,1)*.45,(.72,.50,.46))
    elif n=='maske': d=np.hypot(np.abs(x)-.208,y-1.975); c=lay(c,np.clip((d-.17)/.11,0,1)*.60,(.92,.62,.50)); c=lay(c,np.clip((.17-d)/.05,0,1)*.4,(.8,.55,.6)); k=np.clip((y-2.105-.36*np.clip(np.abs(x)-.10,0,1))/.015,0,1); c=c*(1-k)+np.array([.36,.25,.60])*k
    elif n in('klaue','schnabel'): c=lay(c,(1-q)*.45,(.80,.52,.40)); 
    elif n=='hut': c=lay(c,np.clip((y-2.5)/.5,0,1)*.5,(1.5,1.15,1.45)); c=lay(c,(1-q)*.4,(.55,.5,.75))
    elif n=='umhang': c=lay(c,np.clip((.9-y)/.8,0,1)*.75,(2.0,1.15,1.55)); f=np.clip((.255+.060*np.cos(x*13)-y)/.01,0,1)*(z_<-.2); c=c*(1-f)+np.array([.95,.70,.26])*f; c=lay(c,(1-q)*.2,(.6,.6,.8))
    elif n=='gold': c=lay(c,(1-q)*.35,(.72,.52,.56))
    elif n=='planet': k=(np.round(p[:,:1]*9+p[:,2:3]*7).astype(int)%3); c=np.where(k==0,np.array([1.,.52,.28]),np.where(k==1,c,np.array([.55,.95,.55])))
    return c
auge=lambda p:augen(p,E,ER,'#ffa51e',(-.16,-.06,1),.36,'#ffd34a')
OFFEN={'feder','brust'}
STOFF=dict(feder='stoff',schwinge='stoff',deck='stoff',brust='stoff',maske='stoff',augenring='horn',schnabel='horn',klaue='haut',kralle='horn',hut='stoff',gold='gold',umhang='stoff',holz='holz',stern='glut',planet='glatt',sternchen='glut')
DICHTE=dict(auge=1.3,sternchen=.6)
wichtig=lambda p:(p[:,1]>1.65)&(p[:,1]<2.30)&(np.abs(p[:,0])<.50)&(p[:,2]>.25)&(p[:,2]<1)
SCHATTEN=(.13,.10,.32)
