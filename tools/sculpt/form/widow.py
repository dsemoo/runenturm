# Widow, die Geisterbraut (Boss Ebene 10): schwebt ohne Beine, zerfetztes Kleid in zwei Lagen, Schleier, Kranz aus dunklen Rosen, Seelenlaterne 4 m davor
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); nz=lambda a:a/ln(a); H=V(1.004,1.196,0); hd=lambda u,n=0,z=0:tuple(H+U*u+N*n+V(0,0,z)); HC=V(0,2.030,.010); E=V(.083,2.030,.165)
# ---------- Haut ----------
s=T('haut','#c2e0ee',.0064,6200,True,.42,src='#bcd8e8',tau=.026)
s.add(ell((0,2.060,-.005),(.205,.215,.205)),'head').add(ell((0,1.915,.075),(.128,.120,.120)),'head',.07).add(ell((0,1.845,.120),(.062,.050,.055)),'head',.04)
s.add(tube([(.125,1.965,.140),(.165,1.995,.100),(.195,2.040,.030)],[.034,.034,.026],8),'head',.03) # Wangenknochen
s.cut(ell((.088,2.028,.215),(.066,.050,.066),rot(0,.25,.20)),.014).add(tube([(.022,2.082,.205),(.080,2.102,.205),(.150,2.088,.150)],[.018,.024,.016],9),'head',.018)
s.add(tube([(0,2.070,.200),(0,2.010,.222),(0,1.972,.240)],[.022,.022,.026],8),'head',.016)
s.cut(ell((0,1.892,.200),(.042,.034,.050)),.010).cut(ell((.098,1.940,.215),(.040,.036,.06)),.03)
s.add(cap((0,1.620,-.01),(0,1.900,.01),.072,.070),'head',.04).add(ell((0,1.620,.010),(.215,.105,.135)),'body',.06).add(cap((0,1.645,0),(.300,1.640,0),.070,.066),'body',.05)
s.add(cap((.370,1.640,0),(.695,1.417,0),.066,.056),'arm*',.03).add(cap((.695,1.417,0),(.940,1.242,0),.056,.044),'fore*',.03); faust(s,None,tuple(H),U,N,.86)
T('mund','#1c1430',.0060,200,True,.6,src='#2a1016').add(ell((0,1.892,.155),(.052,.044,.050)),'head')
a_=T('auge_','#7ff4ff',.0050,500,True,.2,0,1,src='#7ff0ff'); a_.add(ell((.086,2.024,.172),(.044,.024,.022),rot(0,.3,.26)),'head')
tr=T('traene','#5fe2ff',.0044,500,True,.1,0,.8,src='#7ff0ff'); tr.add(tube([(.088,2.000,.190),(.096,1.955,.188),(.092,1.905,.172)],[.011,.009,.004],9),'head')
# ---------- Kleid ----------
def rock(y0,y1,r0,r1,fn,fa,rag,t,rn,zc=-.02,ex=1.5,ph=0.,schlitz=0): # Rock mit Falten, unten in Zipfeln zerrissen
    def f(p):
        y=p[...,1]; x=p[...,0]; zz=p[...,2]-zc; a=np.arctan2(x,zz); u=np.clip((y0-y)/(y0-y1),0,1.1); R=r0+(r1-r0)*u**ex; R=R*(1+fa*u*np.cos(fn*a+ph+.6*np.sin(3*a))); e=np.abs(np.hypot(x,zz)-R)-t*(1-.35*u)
        sg_=np.abs(((a*rn/(2*pi)+.25*np.sin(2*a+1))%1)-.5)*2; lo=y1+rag*(1-sg_)**1.2+rag*.25*np.sin(a*5+2); d=smax(e,np.maximum(lo-y,y-y0),.012)
        if schlitz: d=smax(d,(schlitz*u+.03)-np.abs(a),.02)
        return d*.62
    return custom(f,(0,(y0+y1)/2,zc),float(np.hypot((y0-y1)/2,r1*1.15))+.05)
k1=T('kleid','#dcecff',.0115,3600,False,.62,src='#cfe4ff',tau=.10); k1.add(rock(1.090,.030,.215,.660,9,.085,.190,.022,13),'hip',0)
k2=T('ueberkleid','#3d4f8c',.0105,3600,False,.66,src='#3a4a78',tau=.08); k2.add(rock(1.120,.330,.235,.640,8,.095,.260,.022,9,ph=1.2,schlitz=.55),'hip',0)
k3=T('unterkleid','#86a6de',.0115,1500,False,.62,src='#8aa4d8',tau=.1); k3.add(rock(.900,.000,.200,.520,7,.10,.120,.020,11,ph=.6),'hip',0)
m=T('mieder','#3d4f8c',.0072,2800,True,.60,src='#3a4a78')
m.add(ell((0,1.450,.000),(.262,.200,.180)),'body').add(ell((.105,1.490,.085),(.118,.100,.100)),'body',.04).add(ell((0,1.220,0),(.195,.200,.155)),'body',.10).add(ell((0,1.090,-.005),(.240,.080,.200)),'hip',.05)
m.cut(ell((0,1.700,.08),(.300,.170,.30)),.014)
m.add(ell((.400,1.640,0),(.140,.125,.135),rot(0,0,-.6)),'arm*',0)
for k in range(5): a=k*2*pi/5; m.groove(tube([tuple(V(.330,1.720,0)+V(0,np.sin(a)*.09,np.cos(a)*.11)),tuple(V(.420,1.650,0)+V(0,np.sin(a)*.135,np.cos(a)*.140)),tuple(V(.505,1.560,0)+V(0,np.sin(a)*.07,np.cos(a)*.09))],[.001]*3,9),.014,.014)
for x in (.070,.145): m.groove(tube([(x*1.35,1.480,.20),(x,1.300,.165),(x*.85,1.110,.20)],[.001]*3,10),.008,.010)
# Silberne Schnürung, Borten, Ranken auf den Handschuhen
si=T('silber','#cdd9f2',.0060,3000,True,.24,1,src='#7186b1')
for i,y in enumerate((1.150,1.215,1.280,1.345,1.410)): zf=.150+.05*((y-1.15)/.26)+(.03 if i==0 else 0); si.add(tube([(.050,y+.018,zf+.006),(0,y-.008,zf+.020)],[.010,.010],5),'body',0).add(ell((.056,y+.020,zf+.004),(.015,.015,.012)),'body',.003)
si.add(ring(1.095,.252,.212,.018,.014,-.005),'hip',0)
si.add(reif(tuple(V(.500,1.565,0)),U,.082,.019),'arm*',0)
hn=T('handschuh','#4a5ea2',.0066,1000,True,.6,src='#5a6a9a'); hn.add(mansch(tuple(H-U*.235),U,N,.066,.086,.125,.012,14),'fore*',0); si.add(reif(tuple(H-U*.355),U,.088,.014),'fore*',0)
# Medaillon
si.add(tube([(.150,1.640,.100),(.080,1.560,.150),(0,1.520,.185)],[.010]*3,9),'body',0).add(reif((0,1.478,.205),nz(V(0,.15,1)),.044,.012),'body',.004)
gl=T('glut','#62eaff',.0060,500,True,.15,0,1,src='#7ff0ff'); gl.add(ell((0,1.478,.200),(.038,.042,.022)),'body')
# ---------- Haare ----------
h1=T('haar','#eaf3ff',.0084,4200,False,.50,src='#cfe4ff',tau=.05); h2=T('haar2','#a9c6f6',.0084,2400,False,.50,src='#9ac0ff',tau=.05)
def str_(P,r,t): t.add(tube(P,r,16,None,.18,5,(0,0,1),.35),'head',.014)
h1.add(ell((0,2.085,-.045),(.235,.215,.220)),'head').cut(ell((0,1.985,.190),(.165,.185,.170)),.03)
for sd in (1,-1):
    str_([(sd*.020,2.270,.110),(sd*.150,2.235,.130),(sd*.225,2.080,.100),(sd*.235,1.900,.090),(sd*.265,1.700,.140),(sd*.215,1.500,.215)],[.050,.066,.056,.052,.044,.004],h1)
    str_([(sd*.060,2.280,.040),(sd*.215,2.180,.020),(sd*.270,1.980,-.030),(sd*.290,1.740,-.060),(sd*.350,1.480,-.090),(sd*.300,1.280,-.060)],[.060,.076,.074,.070,.056,.004],h2)
for k,(x,L,w) in enumerate(((-.21,1.02,.080),(-.105,.86,.086),(0,.76,.090),(.105,.90,.086),(.21,.98,.080))): str_([(x*.5,2.270,-.080),(x,2.120,-.215),(x*1.15,1.800,-.215),(x*1.35+.03*(-1)**k,(1.800+L)/2,-.250),(x*1.5,L,-.265)],[.062,w,w*.95,w*.72,.004],h1 if k%2==0 else h2)
# ---------- Schleier ----------
sl=T('schleier','#5a6cb8',.0100,2800,False,.55,src='#5a6aa8',tau=.09)
def tuch(lo,hi):
    def f(p):
        y=p[...,1]; x=p[...,0]; u=np.clip((1.62-y)/1.45,0,1.05); z0=-.345-.16*u**1.2+(.022+.050*u)*np.cos(x*16+1.4*np.sin(y*2.6)); w=.250+.38*u; rag=.155+.150*(np.abs(((x*4.1+.2)%1)-.5)*2)**.8+.05*np.sin(x*8+1); d=smax(smax(np.abs(p[...,2]-z0)-.0165,np.abs(x)-w,.014),np.maximum(rag-y,y-1.700),.014); loch=np.minimum(ln((p-V(.30,.52,0))*V(1,.5,0))-.036,ln((p-V(-.26,.66,0))*V(1,.45,0))-.032); d=smax(d,-loch,.01); return np.maximum(d,np.maximum(lo-y,y-hi))*.66
    return custom(f,(0,.92,-.42),1.02)
sl.add(tuch(.800,2),'cape',0).add(tuch(-1,.805),'cape2',.004)
sl.add(tube([(0,1.960,-.345),(0,1.800,-.350),(0,1.620,-.350)],[.240,.235,.245],12,((0,0,1),.10)),'head',.02); sl.add(custom(lambda p:smax(smax(np.abs(ell((0,2.040,-.060),(.300,.300,.300))[0](p))-.014,p[...,2]-(.060-.30*np.clip(2.10-p[...,1],0,1)),.02),1.870-p[...,1],.02),(0,2.05,-.06),.36),'head',0)
# ---------- Kranz aus dunklen Rosen ----------
def rose(t,c,ax,r,bn): # Knospe, drei innere und fünf äußere Blütenblätter, nach außen aufgebogen
    c=V(*c); ax=nz(V(*ax)); t1=nz(np.cross(ax,V(.05,1,.1))); t2=np.cross(ax,t1); t.add(ell(tuple(c+ax*r*.42),(r*.26,)*3),bn,0)
    for n_,d0,h_,ne,br_ in ((3,.30,.40,1.9,.40),(5,.62,.14,.85,.50)):
        for j in range(n_):
            b=j*2*pi/n_+(.5 if n_==3 else 0); d_=t1*np.cos(b)+t2*np.sin(b); no=nz(d_*ne+ax*(.55 if n_==3 else 1.)); tt=nz(np.cross(no,d_ if n_==5 else ax)); uu=np.cross(no,tt); m_=c+d_*r*d0+ax*r*h_
            t.add(custom(lambda p,m_=m_,no=no,tt=tt,uu=uu,w=r*br_:(lambda q:(np.sqrt(((q@tt)/w)**2+((q@uu)/(w*.92))**2+((q@no-.9*((q@tt)**2+(q@uu)**2)/w*-.25)/(w*.24))**2)-1)*w*.24)(p-m_),tuple(m_),r*br_*1.25),bn,.002)
ro=T('rose','#a82a58',.0062,4200,False,.5,src='#997627'); bl=T('blatt','#2f5a5c',.0062,900,False,.55,src='#4a2c1a')
for i in range(9):
    a=-1.50+i*.375; o=V(np.sin(a),0,np.cos(a)); c=V(0,2.205,-.030)+o*.250+V(0,.035*np.cos(a),0); ax=nz(o+V(0,.55,0)); t1=nz(np.cross(ax,V(0,1,.1))); t2=np.cross(ax,t1); r=.062 if i%2==0 else .048
    rose(ro,tuple(c),tuple(ax),r*1.15,'head')
    if i%2: bl.add(tube([tuple(c-ax*.02),tuple(c+t1*.070*(-1)**(i//2)+V(0,.030,0)),tuple(c+t1*.125*(-1)**(i//2)+V(0,.060,0))],[.014,.030,.003],8,(tuple(ax),.35)),'head',0)
br=T('brustrose','#a82a58',.0062,900,False,.5,src='#ffc542')
rose(br,(0,1.100,.222),(0,.25,1),.085,'hip')
# ---------- Seelenlaterne ----------
W=V(-1.004,1.196,0); w=lambda x,y,z_:(W[0]+x,W[1]+y,z_)
e=T('eisen','#4e6088',.0070,3600,False,.34,1,src='#4a5a7a'); e.add(tube([w(0,0,3.42),w(.008,-.006,3.90),w(-.008,.006,4.40),w(0,0,4.84)],[.026,.032,.030,.034],18),'wep').add(tube([w(0,0,3.50),w(0,0,3.38),w(0,0,3.28)],[.046,.038,.003],8),'wep',.01)
for zz in (3.52,4.24,4.66): e.add(reif(w(0,0,zz),V(0,0,1),.034,.016),'wep',.004)
ei=T('kappe','#3c4c76',.0074,2800,False,.34,1,src='#3a4a68')
def kegel(z0,z1,r0,r1): # sechseckig
    def f(p): x=p[...,0]-W[0]; y=p[...,1]-W[1]; h_=np.maximum.reduce([np.abs(x*np.cos(a)+y*np.sin(a)) for a in (0,pi/3,2*pi/3)]); u=np.clip((p[...,2]-z0)/(z1-z0),0,1); return smax(h_-(r0+(r1-r0)*u),np.maximum(z0-p[...,2],p[...,2]-z1),.010)*.8
    return custom(f,w(0,0,(z0+z1)/2),float(np.hypot((z1-z0)/2,max(r0,r1)*1.2)))
ei.add(kegel(4.840,4.920,.090,.185),'wep').add(kegel(4.920,4.965,.185,.170),'wep',.004).add(kegel(5.285,5.330,.200,.190),'wep',0).add(kegel(5.330,5.480,.190,.045),'wep',.006).add(tube([w(0,0,5.46),w(0,0,5.54),w(0,0,5.62)],[.034,.030,.003],8),'wep',.01)
for k in range(6): a=k*pi/3+pi/6; c,q=np.cos(a),np.sin(a); ei.add(cap(w(c*.176,q*.176,4.94),w(c*.176,q*.176,5.31),.0145),'wep',.008).add(tube([w(c*.205,q*.205,5.30),w(c*.255,q*.255,5.315),w(c*.285,q*.285,5.370)],[.024,.018,.003],8),'wep',.01)
fl=T('flamme','#62eaff',.0070,900,False,.2,0,1,src='#7ff0ff'); fl.add(tube([w(0,0,4.965),w(.012,0,5.060),w(-.018,.01,5.170),w(.010,0,5.280)],[.060,.104,.062,.004],13,None,.14,5,(1,0,0),.5),'wep')
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1)
    if n=='haut':
        c=lay(c,(1-q)*.40,(.66,.68,.90)); f=blob(p,(.088,2.028,.19),(.088,.070,.08))*.85; c=lay(c,f,(.30,.28,.48)); f=blob(p,(.088,2.02,.19),(.060,.045,.06))*.30; c=c*(1-f)+np.array([.35,.9,1.])*f
        c=lay(c,blob(p,(.105,1.945,.16),(.045,.045,.05))*.35,(.66,.62,.85)); c=lay(c,blob(p,(0,1.892,.18),(.062,.045,.05),0)*.75,(.50,.34,.62)); c=lay(c,blob(p,(1.02,1.18,0),(.14,.14,.2))*.5,(.66,.72,1.0))
    elif n in('kleid','unterkleid'): c=lay(c,np.clip((.55-y)/.55,0,1)*.75,(.55,.72,1.02)); f=np.clip((.20-y)/.22,0,1)*.45; c=c*(1-f)+np.array([.30,.85,1.])*f
    elif n in('ueberkleid','mieder','schleier','handschuh'): c=lay(c,q*.35,(1.35,1.3,1.2)); c=lay(c,(1-q)*.35,(.62,.55,.75)); c=lay(c,np.clip((.75-y)/.6,0,1)*.45,(.90,1.25,1.25))
    elif n in('haar','haar2'): c=lay(c,np.clip((1.55-y)/.7,0,1)*.60,(.62,.80,1.02)); c=lay(c,q*.25,(1.1,1.1,1.05))
    elif n in('rose','brustrose'): c=lay(c,q*.45,(1.4,1.25,1.25)); c=lay(c,(1-q)*.45,(.50,.40,.55))
    elif n in('eisen','kappe','silber'): c=lay(c,np.clip(up,0,1)*.4,(1.3,1.28,1.2)); c=lay(c,np.clip(-up,0,1)*.45,(.58,.54,.82))
    elif n=='flamme': f=np.clip(1.2-np.hypot(p[:,0:1]-W[0],p[:,1:2]-W[1])/.10,0,1)*.4; c=c*(1-f)+f
    return c
OFFEN={'kleid','ueberkleid','unterkleid','schleier','mieder'}
STOFF=dict(haut='haut',kleid='stoff',ueberkleid='stoff',unterkleid='stoff',mieder='stoff',handschuh='stoff',schleier='stoff',haar='haar',haar2='haar',silber='eisen',eisen='eisen',kappe='eisen',rose='stoff',brustrose='stoff',blatt='stoff')
DICHTE=dict(mund=.4,auge_=.9,unterkleid=.4,schleier=.6,flamme=.6)
wichtig=lambda p:(p[:,1]>1.80)&(p[:,1]<2.25)&(np.abs(p[:,0])<.20)&(p[:,2]>.05)&(p[:,2]<1)
SCHATTEN=(.14,.16,.32)
