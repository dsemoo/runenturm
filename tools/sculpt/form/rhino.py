# Rhino (Gegner): Panzernashorn. Goldbeschlagenes Horn, genietete Panzerplatten, Kriegsbemalung, zwei Pfeile im Rücken und ein Putzervogel obendrauf
from mob import *
S,T=neu(); E=V(.195,.895,.960); ER=.046
s=T('haut','#7f88c0',.0098,10500,True,.65,src='#8a8f9c',tau=.05)
s.add(ell((0,.790,.240),(.370,.365,.400)),'body').add(ell((0,.760,-.280),(.385,.370,.440)),'body',.12).add(ell((0,.640,0),(.330,.260,.55)),'body',.10)
s.add(tube([(0,.860,.480),(0,.870,.680),(0,.835,.860)],[.300,.265,.225],8),'head',.08).add(tube([(0,.800,.880),(0,.735,1.040),(0,.720,1.160)],[.205,.168,.150],8,((1,0,0),1.12)),'head',.06)
s.add(tube([(.100,.985,.985),(.180,.975,.985),(.250,.935,.890)],[.030,.046,.016],8),'head',.025); auge(s,T,E,ER,.006,(-.60,1,0),.030,'#fff0c0',.016)
s.add(tube([(.150,1.060,.680),(.215,1.170,.640),(.245,1.270,.650)],[.062,.066,.008],8,((.35,0,1),.42)),'head',.03).cut(ell((.208,1.165,.672),(.026,.064,.030),rot(0,0,-.3)),.012)
s.cut(ell((.072,.775,1.298),(.026,.020,.022)),.010)
s.add(tube([(0,.640,.820),(0,.605,.980),(0,.615,1.120)],[.130,.118,.092],8,((0,1,0),.60)),'jaw',.02).groove(tube([(0,.660,1.310),(.100,.655,1.240),(.165,.690,1.100),(.190,.735,.950)],[.016,.016,.014,.008],12),.030,.014)
for zz,r_ in ((.560,.33),(-.66,.37)): s.groove(tube([(np.sin(a)*(r_+.02),.82+np.cos(a)*(r_),zz) for a in np.linspace(-.1,2.6,14)],[.018]*14,24),.028,.020)
for x,zz,bo in ((.285,.391,'f*'),(.285,-.414,'b*')):
    s.add(tube([(x,.700,zz),(x+.020,.480,zz+.015),(x+.025,.280,zz)],[.185,.155,.120],8),bo,.07).add(tube([(x+.025,.300,zz),(x+.030,.140,zz),(x+.030,.050,zz+.02)],[.122,.118,.145],7),bo,.03)
    s.groove(tube([(x+.025+np.sin(a)*.130,.310,zz+np.cos(a)*.130) for a in np.linspace(0,2*pi,17)],[.014]*17,22),.020,.014)
s.add(tube([(0,.840,-.680),(0,.790,-.800),(0,.740,-.930)],[.050,.036,.030],7),'tail',.03); qu=T('quaste','#3c3358',.0080,600,False,.8,src='#5a5e6a',tau=.03)
for i in range(6): a=i*1.05; qu.add(zot((np.sin(a)*.014,.745,-.935+np.cos(a)*.01),(np.sin(a)*.3,-1,-.35+np.cos(a)*.2),(np.sin(a),0,np.cos(a)),.20,.036),'tail2',.012)
na=T('zehen','#f2e6cc',.0070,1200,True,.35,src='#e4dac6')
for zz,bo in ((.391,'f*'),(-.414,'b*')):
    for a in (-.75,0,.75): na.add(ell((.315+np.sin(a)*.130,.040,zz+.02+np.cos(a)*.130),(.044,.044,.034),rot(0,a,0)),bo,0)
# ---------- Hörner ----------
ho=T('horn','#ffeecb',.0070,2200,False,.4,src='#f0e4c8'); ho.add(tube([(0,.850,1.130),(0,1.000,1.300),(0,1.180,1.370),(0,1.420,1.330)],[.110,.082,.056,.006],14,None,.10,5),'head',0).add(tube([(0,.985,.950),(0,1.120,1.010),(0,1.230,1.000)],[.075,.052,.006],9,None,.10,5),'head',0)
go=T('gold','#ffc23a',.0064,2200,False,.24,1,src='#ffc542'); go.add(reif((0,.985,1.285),nz((0,.72,.55)),.084,.024),'head',0).add(reif((0,1.130,1.362),nz((0,.95,.25)),.062,.020),'head',0).add(reif((-.205,1.125,.655),nz((.6,.2,.6)),.040,.012),'head',0)
# ---------- Panzer ----------
pa=T('panzer','#4a5590',.0084,6400,True,.35,1,src='#7a7f8c'); ni=T('niete','#ffc23a',.0068,1400,True,.25,1,src='#9aa0ac')
def schild(zc,zr,cy,rx,ry,a1,dz):
    def f(p):
        x=p[...,0]; y=p[...,1]-cy; z=p[...,2]-zc; l=np.hypot(x/rx,y/ry); a=np.arctan2(np.abs(x)/rx,y/ry); d=(l-1)*min(rx,ry); zz=np.abs(z-dz*(a/a1)**2)
        fl=.020+.014*np.exp(-((zz-zr+.030)/.020)**2); return smax(np.abs(d-.020)-fl,smax(zz-zr,(a-a1)*.38,.02),.012)*.8
    return custom(f,(0,cy,zc),max(rx,ry,zr)+.10)
pa.add(schild(.330,.165,.760,.392,.420,1.30,-.06),'body',0).add(schild(-.010,.155,.760,.392,.400,1.22,-.03),'body',0).add(schild(-.360,.170,.745,.408,.412,1.28,.04),'body',0)
for zc,rx,ry,cy in ((.330,.392,.420,.760),(-.010,.392,.400,.760),(-.360,.408,.412,.745)):
    for a in (.28,.72,1.10): ni.add(ell((np.sin(a)*(rx+.038),cy+np.cos(a)*(ry+.038),zc+.10),(.024,.024,.024)),'body',0)
    pa.add(tube([(0,cy+ry,zc-.03),(0,cy+ry+.10,zc-.06),(0,cy+ry+.185,zc-.13)],[.070,.042,.005],6),'body',.02)
# ---------- Pfeile und Putzervogel ----------
hz=T('holz','#a8683a',.0060,700,False,.6,src='#f0e4c8'); fe=T('fieder','#ff4a3a',.0062,700,False,.6,src='#ff5a1c')
for q,o in (((-.270,1.030,-.180),(-.55,.75,-.35)),((-.330,.900,.120),(-.8,.5,-.15))):
    q=V(*q); o=nz(V(*o)); hz.add(cap(tuple(q),tuple(q+o*.30),.011),'body',0); b0=nz(np.cross(o,V(0,0,1)))
    for k_ in range(3): a=k_*2.094; d=b0*np.cos(a)+np.cross(o,b0)*np.sin(a); fe.add(feder(tuple(q+o*.20+d*.010),tuple(o+d*.35),tuple(np.cross(o,d)),.13,.030,.25,0),'body',0)
v=T('vogel','#8a5a34',.0062,1500,False,.6,src='#ff5a1c',tau=.02); vb=T('vbauch','#ffd88a',.0062,500,False,.6,src='#ff5a1c'); sb=T('vschnabel','#ff3a2a',.0055,400,False,.3,src='#ff5a1c'); va=T('vauge','#1a1020',.0050,200,False,.1,src='#120c14')
B=V(.150,1.290,-.150); v.add(ell(tuple(B),(.062,.064,.084),rot(-.35,0,0)),'body').add(ell(tuple(B+V(0,.080,.062)),(.048,.046,.048)),'body',.025).add(feder(tuple(B+V(0,.0,-.06)),(0,-.15,-1),(0,1,0),.15,.034,.4,0),'body',.01)
vb.add(ell(tuple(B+V(0,-.008,.030)),(.052,.050,.066),rot(-.35,0,0)),'body',0)
for sd in (-1,1): v.add(feder(tuple(B+V(sd*.052,.030,.020)),(sd*.15,-.25,-1),(sd,.3,0),.14,.040,.35,0),'body',.006); va.add(ell(tuple(B+V(sd*.038,.092,.090)),(.011,.013,.011)),'body',0); sb.add(cap(tuple(B+V(sd*.022,-.05,.0)),tuple(B+V(sd*.026,-.115,.0)),.008),'body',0)
sb.add(tube([tuple(B+V(0,.080,.100)),tuple(B+V(0,.074,.135)),tuple(B+V(0,.060,.162))],[.022,.016,.003],5),'body',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='haut':
        c=lay(c,(1-q)*.45,(.62,.60,.80)); c=lay(c,q*.2,(1.15,1.15,1.1)); c=lay(c,blob(p,tuple(E),(.09,.075,.09))*.55,(.45,.42,.55)); c=lay(c,np.clip((z_-1.0)/.25,0,1)*.35,(1.15,.95,1.0))
        for k_ in range(3): c=np.where((np.abs((y-.90)+.55*(z_-.80)+.075*k_)<.020)&(z_>.62)&(z_<.90)&(x>.15),np.array([.95,.16,.14]),c)
    elif n=='panzer': c=lay(c,(1-q)*.3,(.65,.62,.8)); k=np.clip(np.sin(p[:,:1]*37+1)*np.sin(z_*43)*np.sin(y*35+2)*2-.6,0,1); c=lay(c,k*.4,(1.5,1.45,1.35))
    elif n=='horn': c=lay(c,np.clip((y-1.2)/.2,0,1)*.6,(.62,.45,.42)); c=lay(c,(1-q)*.2,(.85,.72,.65))
    return c
auge=lambda p:augen(p,E,ER,'#ff8a1a',(.10,-.05,1),.22,'#fff0c0')
OFFEN={'panzer','fieder','quaste'}
STOFF=dict(haut='leder',quaste='haar',zehen='horn',horn='horn',gold='gold',panzer='eisen',niete='gold',holz='holz',fieder='stoff',vogel='haar',vbauch='haar',vschnabel='horn',vauge='glatt')
DICHTE=dict(auge=1.5)
wichtig=lambda p:(p[:,2]>.76)&(p[:,1]>.60)&(np.abs(p[:,0])<.28)
SCHATTEN=(.12,.11,.28)
