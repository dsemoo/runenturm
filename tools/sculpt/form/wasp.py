# Wasp (Gegner): Sägewespe. Riesige rote Facettenaugen, Zangenkiefer, pelziger Kragen, gestreifter Hinterleib mit gezacktem Sägestachel, Holzschutzbrille hochgeschoben
from mob import *
S,T=neu()
s=T('gelb','#ffbe1e',.0078,6200,True,.32,src='#ffc22a',tau=.04); d=T('schwarz','#2c2040',.0072,6800,True,.35,src='#2a1c14',tau=.03)
s.add(ell((0,1.240,.330),(.205,.190,.180)),'head').add(ell((0,1.130,.420),(.110,.090,.090)),'head',.04)
s.add(tube([(.020,1.345,.450),(.110,1.390,.440),(.205,1.390,.350)],[.026,.040,.014],8),'head',.016)
au=T('facetten','#d81e3a',.0062,2600,True,.12,0,.25,src='#b01a2a'); EA=V(.135,1.265,.420); au.add(ell(tuple(EA),(.098,.118,.092),rot(0,.35,-.30)),'head',0)
wg=T('glanz','#ffffff',.0052,300,True,.1,0,.6,src='#ffffff'); wg.add(ell((.150,1.315,.494),(.022,.017,.010),rot(0,.3,-.3)),'head',0)
for sd in (-1,1): d.add(tube([(sd*.060,1.400,.380),(sd*.110,1.530,.430),(sd*.190,1.600,.500),(sd*.250,1.570,.560)],[.022,.018,.017,.015],11),'head',0).add(ell((sd*.255,1.563,.566),(.028,.028,.028)),'head',0)
# Zangen
k=T('zange','#8a3a1e',.0066,1500,True,.25,src='#3a2a1c'); k.add(tube([(.050,1.085,.440),(.125,1.055,.520),(.110,1.040,.610),(.030,1.040,.645)],[.040,.040,.030,.005],11),'jaw',0).add(tube([(.108,1.045,.575),(.070,1.045,.580)],[.016,.003],4),'jaw',.004)
mu=T('mund','#4a1426',.0062,300,True,.5,src='#3a2a1c'); mu.add(ell((0,1.085,.455),(.050,.030,.050)),'jaw',0)
# ---------- Brust mit Pelzkragen ----------
d.add(ell((0,1.150,0),(.190,.185,.215)),'body',0)
pz=T('pelz','#ffe08a',.0084,4200,True,.9,src='#ffd86a',tau=.045)
for r_,(zz,R1,n_,L) in enumerate(((.150,.155,13,.17),(.080,.180,13,.16))):
    for i in range(n_): a=(i+.5*(r_%2))/n_*2*pi; o=V(np.sin(a),np.cos(a),0); pz.add(zot((o[0]*R1,1.155+o[1]*R1,zz),tuple(o*.8+V(0,0,.75 if r_==0 else -.35)),tuple(o),L,.036,.6),'body',.014) if o[0]>-.05 else None
# ---------- Hinterleib ----------
P=curve([(0,1.150,-.165),(0,1.150,-.330),(0,1.080,-.520),(0,.970,-.680)],60); R_=np.interp(np.linspace(0,1,60),[0,.10,.34,.62,.88,1],[.070,.130,.205,.180,.110,.045])
for i in range(6): a_,b_=int(i*10),min(59,int(i*10)+11); q=P[a_:b_+1:2]; r=R_[a_:b_+1:2]; (s if i%2 else d).add(tube([tuple(x) for x in q],[float(v)*(1.0+.05*np.sin(j/(len(r)-1)*pi)) for j,v in enumerate(r)],len(q)+1),'tail' if i<3 else 'tail2',0)
st=T('stachel','#a8b6e0',.0064,1100,False,.25,1,src='#d8e4f0')
def saege(p): z=p[...,2]; y=p[...,1]-(.965+.30*(z+.69)); t=np.clip((-z-.68)/.34,0,1); w=.055*(1-t)+.004+.018*(((-z*24)%1)*(t<.92)); return smax(smax(np.abs(y)-w,np.abs(p[...,0])-.016*(1-t*.6),.004),np.maximum(-z-1.02,z+.66),.004)*.6
st.add(custom(saege,(0,.915,-.84),.20),'tail2',0); go=T('gold','#ffd24a',.0060,900,False,.24,1,src='#ffc22a'); go.add(reif((0,.962,-.690),nz((0,.45,1)),.050,.014),'tail2',0)
# ---------- Flügel ----------
f=T('fluegel','#c8f4ff',.0072,3200,False,.08,0,.18,src='#dff4ff'); ad=T('adern','#5ab0e0',.0060,1600,False,.3,src='#dff4ff')
for sd in (1,-1):
    b='wing'+'LR'[sd<0]; B_=V(sd*.110,1.315,.02); n_=nz((-sd*.16,1,.05))
    for o,L,w in (((.95,.17,.10),.700,.135),((.72,.12,-.72),.520,.110)):
        o=nz((sd*o[0],o[1],o[2])); v=nz(np.cross(n_,o)); f.add(tube([tuple(B_),tuple(B_+o*L*.35),tuple(B_+o*L*.72),tuple(B_+o*L)],[w*.25,w*.80,w,w*.35],11,(tuple(n_),.085)),b,.0)
        ad.add(tube([tuple(B_),tuple(B_+o*L*.5+v*w*.55*(1 if o[2]>0 else -1)*sd),tuple(B_+o*L*.95)],[.018,.014,.008],9),b,0)
        for t in (.40,.65): ad.add(cap(tuple(B_+o*L*t-v*w*.72),tuple(B_+o*L*(t+.10)+v*w*.72),.0078),b,0)
# ---------- Beine ----------
for zz,z1,z2 in ((.090,.200,.330),(.030,.040,.030),(-.040,-.130,-.240)):
    d.add(tube([(.100,1.040,zz),(.230,1.090,(zz+z1)/2),(.310,1.000,z1)],[.036,.034,.026],8),'f*',0).add(tube([(.325,.960,z1),(.350,.820,(z1+z2)/2),(.320,.700,z2)],[.024,.022,.006],8),'f*',0); s.add(ell((.315,.985,z1),(.034,.038,.034)),'f*',0)
# ---------- Schutzbrille auf der Stirn ----------
br=T('brille','#3ad0c0',.0062,900,True,.1,0,.2,src='#3ad0c0'); le=T('leder','#7a4428',.0066,1600,False,.6,src='#4a2c1a')
for sd in (-1,1): q=V(sd*.078,1.432,.320); n_=nz((sd*.10,.80,.60)); go.add(reif(tuple(q),n_,.064,.018),'head',0)
br.add(ell((.078,1.430,.318),(.060,.030,.052),rot(-.6,0,0)),'head',0); le.add(tube([(np.sin(a)*.212,1.420-.12*(1-np.cos(a))*.5,.325+np.cos(a)*.0-.185*np.sin(abs(a)/2)**2*2+.0) for a in np.linspace(.65,2*pi-.65,19)],[.021]*19,26),'head',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='gelb': c=lay(c,(1-q)*.4,(.95,.62,.45)); c=lay(c,blob(p,tuple(EA),(.13,.15,.13))*.45,(.6,.38,.4)); c=np.where((z_>.15)&(y>1.37)&(x<.035)&(y<1.5),np.array([.18,.12,.26]),c)
    elif n=='schwarz': c=lay(c,q*.35,(1.5,1.4,1.5))
    elif n=='facetten':
        g=(p-np.c_[np.sign(p[:,:1])*EA[0],np.full((len(p),1),EA[1]),np.full((len(p),1),EA[2])]); u=g[:,:1]*95; v=g[:,1:2]*95; h=np.maximum(np.abs(((u+.5*np.floor(v))%1)-.5),np.abs((v%1)-.5)); c=lay(c,np.clip((h-.36)/.1,0,1)*.6,(.45,.35,.55)); c=lay(c,np.clip((-g[:,1:2])/.1,0,1)*.6,(1.15,2.2,1.1)); c=lay(c,np.clip((g[:,1:2])/.1,0,1)*.4,(.55,.5,.8))
    elif n=='fluegel': c=lay(c,np.clip((x-.35)/.4,0,1)*.4,(1.1,.85,1.05))
    elif n=='pelz': c=lay(c,(1-q)*.4,(.92,.62,.45))
    return c
auge=lambda p:np.tile(hexc('#d81e3a'),(len(p),1))
OFFEN={'pelz','fluegel'}
STOFF=dict(gelb='schuppen',schwarz='schuppen',facetten='glatt',glanz='glut',zange='horn',mund='haut',pelz='haar',stachel='eisen',gold='gold',fluegel='glatt',adern='horn',brille='glatt',leder='leder')
DICHTE=dict(facetten=1.3,glanz=.5)
wichtig=lambda p:(p[:,2]>.30)&(p[:,1]>1.02)&(p[:,1]<1.42)&(np.abs(p[:,0])<.25)
SCHATTEN=(.18,.10,.26)
