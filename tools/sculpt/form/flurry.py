# Flurry, der Eis-Yeti: dicke Fellsträhnen, blaues Gesicht, Eishörner, Schal; Eisklingen über den Fäusten (4 m davor)
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); nz=lambda a:a/ln(a); H=V(.973,.474,0); HC=V(0,1.215,.050); E=V(.108,1.262,.262); ER=.092
def zott(q,o,b,L,w,d=.55,sw=0): # Fellsträhne: Ansatz, Richtung, Außenseite; mit Haarrillen und Schwung zur Spitze
    q=V(*q); o=nz(V(*o)); b=nz(V(*b)); t=nz(np.cross(o,b)); return tube([tuple(q-o*L*.12),tuple(q+o*L*.32+b*L*.07),tuple(q+o*L*.68+b*L*.05+t*sw*L*.5),tuple(q+o*L-b*L*.08+t*sw*L)],[w*.72,w,w*.70,.004],11,(tuple(b),d),.20,4,tuple(b))
# ---------- Fell ----------
f=T('fell','#eef5ff',.0070,8600,True,.72,src='#eaf4ff',tau=.030); f2=T('fell2','#bcd6fa',.0070,4200,True,.72,src='#c6defa',tau=.026)
f.add(ell((0,.745,-.02),(.365,.330,.300)),'body').add(ell((0,.500,0),(.355,.215,.300)),'hip',.10).add(ell((.235,.865,-.02),(.200,.165,.190)),'body',.08)
f.add(ell((.430,.850,0),(.160,.145,.155),rot(0,0,-.6)),'arm*',.05).add(cap((.43,.860,0),(.695,.672,0),.128,.112),'arm*',.05).add(cap((.695,.672,0),(.865,.550,0),.122,.108),'fore*',.05)
f.add(cap((.218,.380,0),(.246,.195,0),.150,.122),'leg*',.06).add(cap((.246,.195,0),(.262,.120,.0),.120,.112),'shin*',.04)
f.add(ell(tuple(HC+V(0,0,-.020)),(.285,.270,.245)),'head',.05)
for t,y,rx,rz,n,h,L,w in ((f2,.395,.300,.255,8,.5,.215,.082),(f,.455,.325,.275,8,0,.235,.088)): # Fellschurz
    for i in range(n+(h==0)): a=(i+h)*np.pi/n; o=V(np.sin(a),0,np.cos(a)); t.add(zott((o[0]*rx,y,o[2]*rz),(o[0]*.45,-1,o[2]*.45),tuple(o),L*(1-.14*(i%2)),w,sw=.12*(-1)**i),'hip',.014)
for t,y,rx,rz,n,h,L,w in ((f2,.865,.330,.270,7,.5,.235,.088),(f,.955,.290,.240,7,0,.250,.094)): # Brustmähne
    for i in range(n+(h==0)): a=(i+h)*np.pi/n; o=V(np.sin(a),0,np.cos(a)); t.add(zott((o[0]*rx,y,o[2]*rz),(o[0]*.62,-.9,o[2]*.62),tuple(o+V(0,.3,0)),L*(1-.12*(i%2)),w,sw=.12*(-1)**i),'body',.014)
def um(t,bn,c,r,n,h,L,w,sp=.55): # Strähnenkranz um den Arm
    for i in range(n): a=(i+h)*2*np.pi/n; o=N*np.cos(a)+V(0,0,np.sin(a)); t.add(zott(tuple(V(*c)+o*r),tuple(U+o*sp),tuple(o),L,w),bn,.012)
um(f2,'arm*',(.545,.775,0),.100,7,.5,.170,.062); um(f,'arm*',(.470,.830,0),.125,7,0,.190,.070,.7); um(f2,'fore*',(.770,.620,0),.088,7,.5,.185,.062,.75); um(f,'fore*',(.715,.660,0),.100,7,0,.185,.068,.80)
for a in (-.9,-.3,.3,.9): o=V(np.sin(a)*.6,.55,np.cos(a)*0+np.sin(a)*.0); f.add(zott((.395+.06*abs(a),.935,np.sin(a)*.12),(.75,.35,np.sin(a)*.8),(.1,1,np.sin(a)*.4),.200,.070),'arm*',.014)
for i in range(7): a=(i+.5)*2*np.pi/7; o=V(np.sin(a),0,np.cos(a)); f.add(zott((.250+o[0]*.085,.215,o[2]*.085),(o[0]*.55,-1,o[2]*.55),tuple(o),.145,.062),'shin*',.012)
# ---------- Haar um das Gesicht ----------
for t,r,n,h,L,w,z,bk in ((f2,.205,6,.5,.225,.078,-.02,-.55),(f,.215,7,0,.215,.080,.095,-.25)):
    for i in range(n): a=(i+h)*2.75/n+.12; o=V(np.sin(a),np.cos(a),0); t.add(zott((o[0]*r*1.10,HC[1]-.01+o[1]*r,z),(o[0],o[1]-.28*np.sin(a),bk),tuple(o*.4+V(0,0,1)),L*(1.12-.18*(i%2)),w,sw=.10),'head',.012)
for x,z,ox,oz,L in ((0,.155,0,.35,.190),(.065,.120,.35,.10,.205),(0,.060,0,-.25,.235),(.080,.020,.50,-.35,.210),(0,-.060,0,-.80,.220),(.090,-.090,.55,-.95,.200)): f.add(zott((x,1.440,z),(ox,1,oz),(0,.2,1),L,.072,.70),'head',.014)
for x,z,ox,oy,L in ((.022,.285,.16,-.42,.125),(.090,.270,.75,-.10,.135),(.165,.215,1.2,.10,.130)): f.add(zott((x,1.395,z),(ox,oy,.28),(0,.5,1),L,.046,.62),'head',.010) # Brauen
for a in (.0,.55,1.1,1.65,2.2,2.75): o=V(np.sin(a),0,-np.cos(a)); f.add(zott((o[0]*.215,1.090,o[2]*.190-.01),(o[0]*.5,-1,o[2]*.5),tuple(o),.200,.076),'head',.014) # Nacken
# ---------- Gesicht ----------
g=T('gesicht','#3f8be0',.0052,3200,True,.46,src='#4a8fd8',tau=.022)
g.add(ell((0,1.205,.120),(.232,.225,.190)),'head').add(ell((0,1.108,.245),(.172,.100,.120)),'head',.05).add(ell((.135,1.145,.215),(.085,.070,.080)),'head',.04)
g.cut(ell(tuple(E+V(.006,-.002,.055)),(.100,.090,.070)),.020).add(lid(E,ER,1,.050,(-.14,1,-.05)),'head',.010).add(lid(E,ER,0,.066),'head',.012)
M=lambda y,z,r:tube([(0,1.072+y,.362+z),(.070,1.080+y,.350+z),(.130,1.108+y,.308+z),(.172,1.152+y,.245+z)],r,14)
g.add(M(.040,-.012,[.026,.026,.024,.014]),'head',.025).add(M(-.040,-.006,[.032,.034,.030,.018]),'head',.025).cut(M(0,.006,[.036,.035,.028,.008]),.010).cut(M(0,-.035,[.036,.034,.027,.008]),.010)
g.add(tube([(.195,1.245,.070),(.300,1.275,.045),(.395,1.325,.010),(.470,1.390,-.035)],[.050,.072,.050,.006],11,((-.15,-.1,1),.40)),'head',.03).cut(tube([(.255,1.262,.085),(.330,1.292,.070),(.415,1.345,.030)],[.022,.038,.006],9,((-.15,-.1,1),.5)),.014) # Ohren
ns=T('nase','#1c3f7e',.0044,500,True,.22,src='#24508a'); ns.add(ell((0,1.172,.372),(.052,.036,.038)),'head').add(ell((.028,1.162,.366),(.030,.026,.030)),'head',.016)
T('auge','#ffffff',.0028,800,True,.05).add(ell(tuple(E),ER),'head')
T('mund','#1a1c40',.0070,300,True,.5,src='#1a1c40').add(ell((0,1.095,.240),(.160,.062,.085)),'head')
T('zunge','#ff7a9a',.0055,300,True,.30,src='#ff7a9a').add(ell((0,1.056,.300),(.070,.026,.062),rot(.15)),'head')
z=T('zahn','#fff4dc',.0040,1100,True,.25,src='#fff4dc')
for x,y,zz,L,w,s_ in ((.118,1.070,.322,.085,.024,1),(.062,1.122,.358,.046,.017,-1),(.020,1.116,.366,.032,.014,-1)): z.add(tube([(x,y-.012*s_,zz),(x*1.03,y+L*.5*s_,zz+.014),(x*1.05,y+L*s_,zz+.004)],[w,w*.85,.003],9),'head',.002)
# ---------- Hände und Füße ----------
h=T('haut','#3f8be0',.0058,3400,True,.48,src='#4a8fd8',tau=.022); faust(h,None,tuple(H),U,N,.92)
h.add(ell((.272,.072,.050),(.128,.075,.165),rot(.08,.12)),'shin*',.04).add(cap((.256,.150,0),(.266,.080,.01),.100,.105),'shin*',.04)
fk=T('kralle','#e8fbff',.0044,900,True,.15,0,.2,src='#e8fbff')
for x,zz in ((.175,.205),(.272,.232),(.362,.198)): h.add(ell((x,.055,zz),(.056,.053,.070)),'shin*',.020); fk.add(tube([(x,.070,zz+.045),(x*1.02,.058,zz+.100),(x*1.03,.012,zz+.140)],[.034,.028,.003],8),'shin*',0)
# ---------- Bauch ----------
b=T('bauch','#a9cdf6',.0066,900,True,.55,src='#b4d8f8'); b.add(ell((0,.650,.110),(.255,.230,.235)),'body')
# ---------- Hörner und Eiskristalle ----------
e=T('eis','#7fe2ff',.0054,2600,True,.10,0,.45,src='#8fe8ff')
e.add(tube([(.150,1.420,.030),(.245,1.520,.020),(.350,1.600,-.005),(.425,1.710,-.010),(.420,1.845,.030)],[.072,.068,.054,.038,.003],16),'head',0)
for i,t in enumerate((.20,.36,.52,.68)): c=curve([(.150,1.420,.030),(.245,1.520,.020),(.350,1.600,-.005),(.425,1.710,-.010),(.420,1.845,.030)],26); k=int(t*25); e.add(reif(tuple(c[k]),nz(c[k+1]-c[k-1]),.066-.040*t,.014),'head',.006)
def kri(t,q,o,L,w,bn): # kantiger Eiskristall (sechseckig, angespitzt)
    q=V(*q); o=nz(V(*o)); s1=nz(np.cross(o,V(.3,.2,1))); s2=np.cross(o,s1); n6=[s1*np.cos(k*np.pi/3)+s2*np.sin(k*np.pi/3) for k in range(6)]
    t.add(custom(lambda p:np.maximum(np.maximum.reduce([(p-q)@m for m in n6])+np.maximum(0,(p-q)@o-L*.55)*(w/(L*.45))-w,-((p-q)@o)-L*.2)*.80,tuple(q+o*L*.4),L*.75+w),bn,0)
for q,o,L,w in (((.10,.985,-.255),(.35,.9,-.75),.230,.045),((.0,.900,-.290),(0,.75,-1),.270,.055),((.20,.870,-.245),(.75,.55,-.8),.190,.040),((.09,.760,-.290),(.3,.35,-1),.170,.036)): kri(e,q,o,L,w,'body') # Rücken
# ---------- Eisklingen ----------
ek=T('klinge','#c6f6ff',.0052,2800,False,.08,0,.35,src='#d8fbff'); es=T('schelle','#4fc4f0',.0056,2200,False,.16,0,.25,src='#8fe8ff')
for sd,bn in ((1,'off'),(-1,'wep')):
    m=V(sd,1,1); u,n=U*m,N*m; O_=H*m+V(0,0,4)
    for zz in (-.095,0,.095): ek.add(tube([tuple(O_+n*.100+u*-.02+V(0,0,zz)),tuple(O_+n*.118+u*.130+V(0,0,zz*1.15)),tuple(O_+n*.085+u*.270+V(0,0,zz*1.3)),tuple(O_+n*.005+u*.385+V(0,0,zz*1.38))],[.036,.046,.034,.003],13,((0,0,1),.48)),bn,0)
    es.add(box(tuple(O_+n*.105-u*.045),(.070,.030,.135),.016,rot(0,0,float(np.arctan2(u[1],u[0]))*1.0)),bn,.01).add(reif(tuple(O_-u*.120),u,.112,.026,.8),bn,.012)
    for k in range(5): a=-1.1+k*.55; o=n*np.cos(a)+V(0,0,np.sin(a)); kri(es,tuple(O_-u*.120+o*.105),tuple(o-u*.55),.125-.02*abs(k-2),.026,bn)
# ---------- Schal ----------
sc=T('schal','#2057c4',.0062,2600,False,.70,src='#2460c8',tau=.024); sc.add(reif((0,1.005,.050),nz(V(0,1,.22)),.255,.060,.80),'body',0).add(reif((0,.955,.055),nz(V(.10,1,.26)),.272,.044,.80),'body',.012)
sc.add(ell((.120,.945,.305),(.066,.060,.050)),'body',.014).add(tube([(.125,.930,.320),(.165,.800,.405),(.160,.680,.405),(.185,.560,.420)],[.040,.062,.070,.066],13,((.1,.1,1),.30),.10,3,(0,0,1)),'body',.01).add(tube([(.110,.930,.315),(.065,.830,.405),(.050,.730,.408)],[.036,.054,.056],10,((-.1,.1,1),.30),.10,3,(0,0,1)),'body',.01)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; k=np.clip(up*.5+.5,0,1)
    if n in('fell','fell2'): c=lay(c,(1-k)*.60,(.56,.68,.94)); c=lay(c,np.clip((.55-y)/.5,0,1)*.28,(.72,.82,1.0))
    elif n in('gesicht','haut'): c=lay(c,k*.40,(1.45,1.28,1.08)); c=lay(c,(1-k)*.40,(.50,.55,.82)); c=lay(c,blob(p,(.150,1.165,.285),(.055,.040,.06))*.5,(1.75,1.05,1.12)) if n=='gesicht' else c
    elif n in('eis','klinge'): c=lay(c,np.clip(-no[:,2:3]*.4+.25,0,1)*.6,(.45,.66,.98)); c=lay(c,k*.3,(1.2,1.06,1.0))
    elif n=='schal': c=lay(c,k*.45,(1.7,1.5,1.25)); c=lay(c,(1-k)*.35,(.55,.55,.8)); b_=sum(np.clip(1.6-np.abs(y-h_-.10*(p[:,0:1]-.16))/.009,0,1) for h_ in (.720,.655,.590)); c=lay(c,np.clip(b_,0,1)*(p[:,2:3]>.29)*(y<.78),(4.0,2.5,1.30))
    elif n=='bauch': c=lay(c,(1-k)*.45,(.66,.76,.95))
    return c
auge=lambda p:augen(p,E,ER,'#17b6ff',(-.08,-.02,1),.36)
OFFEN={'fell','fell2','haut'}
STOFF=dict(fell='haar',fell2='haar',gesicht='haut',haut='haut',bauch='haut',nase='glatt',kralle='glatt',eis='glatt',klinge='glatt',schelle='glatt',schal='stoff',zahn='horn')
DICHTE=dict(auge=1.6,mund=.4,zunge=.6,fell=.85,fell2=.75,klinge=.7,schelle=.7)
wichtig=lambda p:(p[:,1]>1.02)&(p[:,1]<1.42)&(np.abs(p[:,0])<.25)&(p[:,2]>.12)&(p[:,2]<1)
SCHATTEN=(.12,.18,.42)
