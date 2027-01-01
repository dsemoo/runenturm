# Bomber (Gegner): Sprengmeister-Zwerg. Riesenbombe mit Zähnen auf dem Rücken, angekokelter Bart, ein Brillenglas gesprungen, verrußte Backen
from mob import *
S,T=neu(); EB=(.545,.580,0); H=(.706,.464,0); U,N=arm(EB,H); SH=(.345,.715,0); E=V(.108,1.090,.212); ER=.058
s=T('haut','#ffb088',.0070,4200,True,.5,src='#e0a880',tau=.03)
s.add(ell((0,1.065,0),(.245,.225,.220)),'head').add(ell((0,1.010,.285),(.078,.066,.075)),'head',.025).add(ell((.065,1.005,.255),(.040,.034,.036)),'head',.015).add(ell((.150,1.010,.160),(.075,.062,.060)),'head',.03).add(ell((.250,1.050,-.01),(.040,.064,.034)),'head',.012)
auge(s,T,E,ER,.014,(-.30,1,0),.044); s.add(cap(tuple(V(*H)-U*.10),tuple(V(*H)-U*.04),.060),'fore*',0); faust(s,None,H,U,N,.64)
b=T('bart','#ff7a1e',.0076,6200,True,.75,src='#c85a1c',tau=.045)
for r_,(y_,R_,L,nn,zz) in enumerate(((.955,.205,.20,6,.02),(.905,.190,.24,6,.035),(.870,.140,.24,5,.05))):
    for i in range(nn): a=(i+.5*(r_%2))*.30; d=V(np.sin(a),0,np.cos(a)); b.add(zot((d[0]*R_*1.05,y_,d[2]*R_+zz),(d[0]*.55,-1,d[2]*.20),tuple(d),L*(1+.15*np.sin(i*2.3+r_))*(1-.18*(i>3)),.056,.55),'head',.014)
for x,L,ox,oy in ((.030,.15,.7,-.7),(.060,.19,1.0,-.35),(.080,.17,1.0,.05)): b.add(zot((x,.965,.290-.5*x),(ox,oy,-.25*ox),(0,.5,1),L,.046,.6),'head',.012)
b.add(tube([(.040,1.172,.225),(.110,1.195,.222),(.185,1.165,.160)],[.022,.034,.012],8),'head',0)
T('mund','#3a1020',.0066,300,True,.5,src='#2a1016').add(ell((0,.925,.262),(.070,.032,.036)),'head'); z=T('zahn','#fff6dc',.0050,300,True,.25,src='#ffffff'); z.add(box((.022,.938,.288),(.019,.017,.010),.005),'head',0)
# ---------- Leib ----------
h=T('hemd','#fff0d0',.0080,4200,True,.75,src='#e8dcc0',tau=.04); h.add(ell((0,.680,0),(.285,.200,.220)),'body').add(ell(SH,(.120,.115,.118)),'arm*',.05).add(cap(SH,EB,.102,.092),'arm*',.04).add(ell(EB,(.100,.100,.100)),'arm*',.03)
le=T('leder','#8e4f26',.0080,5200,True,.55,src='#8a5a2a',tau=.02); le.add(ell((0,.520,.010),(.320,.225,.255)),'body').add(ell((0,.370,0),(.265,.140,.205)),'body',.08).add(box((0,.690,.215),(.130,.090,.022),.018,rot(-.12,0,0)),'body',.02)
le.add(tube([(.115,.760,.215),(.170,.865,.080),(.165,.855,-.090),(.130,.700,-.210)],[.026]*4,14,((0,1,.2),.9)),'body',0).add(tube([(.146,.340,0),(.172,.240,.015),(.175,.170,0)],[.132,.120,.100],7),'leg*',.05)
for x in (.062,): le.groove(tube([(x-.05,.60,.300),(x-.05,.53,.300),(x+.04,.52,.300),(x+.04,.60,.290)],[.008]*4,12),.010,.008)
ha=T('handschuh','#4a3040',.0070,3400,True,.5,src='#4a3a30'); ha.add(cap(EB,tuple(V(*H)-U*.07),.086,.084),'fore*',0).add(reif(tuple(V(*EB)+U*.055),tuple(U),.092,.026),'fore*',.01)
ha.add(cap((.172,.18,0),(.175,.08,0),.098,.092),'shin*',0).add(tube([(.175,.078,-.055),(.182,.074,.090),(.190,.068,.215)],[.096,.104,.104],8,((0,1,0),.68)),'shin*',.02)
g=T('gold','#ffc23a',.0062,3200,False,.24,1,src='#997627')
for sd in (-1,1): g.add(ell((sd*.118,.752,.242),(.028,.028,.014)),'body',0); g.add(tube([(sd*.105,.070,.262),(sd*.190,.078,.292),(sd*.275,.070,.262)],[.050,.058,.050],8,((0,.5,1),.55)),'shinL' if sd>0 else 'shinR',0)
gu=T('riemen','#3e2434',.0070,1700,False,.5,src='#4a2c1a'); gu.add(custom(lambda p:smax(np.abs(np.sqrt((p[...,0]/.335)**2+((p[...,2]-.010)/.270)**2)-1)*.3-.016,np.abs(p[...,1]-.430)-.036,.008),(0,.43,0),.38),'body',0); g.add(box((0,.430,.292),(.058,.048,.016),.010),'body',0).cut(box((0,.430,.31),(.032,.025,.016),.005),.004)
dy=T('dynamit','#ff3a30',.0064,1100,False,.45,src='#8a5a2a'); zs=T('lunte','#ffe2a0',.0058,1500,False,.7,src='#d8b87a')
for i in range(3): a=.85+.20*i; q=V(np.sin(a)*.350,.430,.010+np.cos(a)*.285); dy.add(zyl(tuple(q+V(0,.015,0)),(0,1,0),.030,.030,.062,.008),'body',0); zs.add(tube([tuple(q+V(0,.075,0)),tuple(q+V(.01,.105,.01)),tuple(q+V(.03,.120,.01))],[.008,.007,.006],5),'body',0)
# ---------- Fliegerkappe und Schutzbrille ----------
ka=T('kappe','#6a3a2a',.0074,3200,True,.55,src='#4a3a30')
ka.add(custom(lambda p:(lambda l:smax(np.abs((l-1)*.24)-.016,-(p[...,1]-1.150+.35*np.clip(-p[...,2],0,1)+.0*p[...,0])-.10*np.clip(np.abs(p[...,0])-.20,0,1)*4,.010))(np.sqrt((p[...,0]/.268)**2+((p[...,1]-1.075)/.262)**2+((p[...,2]+.012)/.250)**2)),(0,1.2,0),.34),'head',0).add(ell((.262,1.060,-.02),(.030,.095,.060)),'head',.02)
ka.add(tube([(0,1.345,.06),(0,1.350,-.04),(0,1.300,-.16)],[.018]*3,8),'head',.012)
g.add(reif((.100,1.255,.215),nz((.18,.50,1)),.066,.018),'head',0).add(reif((-.100,1.255,.215),nz((-.18,.50,1)),.066,.018),'head',0).add(cap((-.03,1.262,.248),(.03,1.262,.248),.014),'head',0)
gl=T('glas','#6af0e0',.0056,600,False,.05,0,.25,src='#ffa03a')
for sd in (-1,1): gl.add(ell((sd*.100,1.255,.212),(.060,.056,.034),rot(-.45,sd*.18,0)),'head',0)
gu.add(tube([(np.sin(a)*.278,1.235+.03*np.cos(a),np.cos(a)*.250-.012) for a in np.linspace(.62,2*pi-.62,19)],[.020]*19,26,((0,1,0),1.0)),'head',0)
# ---------- Riesenbombe ----------
bo=T('bombe','#34305a',.0100,3600,False,.25,.6,src='#24202c'); B=V(0,.700,-.455); bo.add(ell(tuple(B),(.330,.330,.320)),'body',0); AX=nz((.10,1,-.18)); bo.add(zyl(tuple(B+AX*.325),tuple(AX),.088,.080,.034,.010),'body',.01)
g.add(reif(tuple(B+AX*.350),tuple(AX),.086,.015),'body',0); L0=B+AX*.355; zs.add(tube([tuple(L0),tuple(L0+V(.02,.10,-.01)),tuple(L0+V(-.05,.18,.0)),tuple(L0+V(-.02,.26,.02))],[.022,.020,.019,.018],12,None,.16,3,(1,0,0),14),'body',0)
fl=T('flamme','#ffb01e',.0064,700,False,.3,0,1.,src='#ffc83a')
for a,L,w_ in ((0,.17,.040),(2.1,.11,.028),(4.2,.12,.028)): fl.add(zot(tuple(L0+V(-.02,.25,.02)),(np.sin(a)*.5*(L<.15),1,np.cos(a)*.5*(L<.15)),(np.sin(a+1),0,np.cos(a)),L,w_,.9),'body',.01)
for x,sd in ((-.20,-1),(.20,1)): gu.add(tube([(x,.700,-.135),(x*1.45,.720,-.28),(x*1.72,.700,-.46),(x*1.3,.690,-.66)],[.022]*4,12),'body',0)
fa=T('farbe','#fff0dc',.0070,1400,False,.5,src='#24202c'); bk=lambda x,y_:tuple(B+V(x,y_,-.318*np.sqrt(max(.05,1-(x/.33)**2-(y_/.33)**2))))
for sd in (-1,1): fa.add(ell(bk(sd*.105,.065),(.066,.052,.030),rot(0,0,sd*.35)),'body',0)
fa.add(tube([bk(-.170,-.055),bk(-.09,-.105),bk(0,-.120),bk(.09,-.105),bk(.170,-.055)],[.018,.034,.040,.034,.018],14),'body',0)
# ---------- Wurfbombe ----------
w,u_,n_=waffe(H,U,N); bo.add(ell(w(0,0,.140),(.128,.128,.128)),'wep',0).add(zyl(w(-.0,-.118,.190),tuple(-u_*.9+V(0,0,.4)),.038,.036,.022,.006),'wep',.006); q=V(*w(0,-.145,.200)); zs.add(tube([tuple(q),tuple(q-u_*.05+V(0,0,.03)),tuple(q-u_*.075+V(0,0,.085))],[.013,.012,.011],7),'wep',0); fl.add(zot(tuple(q-u_*.072+V(0,0,.080)),tuple(-u_*.6+V(0,0,1)),tuple(n_),.090,.024,.9),'wep',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='haut':
        c=lay(c,(1-q)*.3,(.85,.58,.55)); c=lay(c,blob(p,(0,1.010,.345),(.07,.06,.05))*.8,(1.05,.50,.48)); k=np.clip(blob(p,(.165,1.005,.20),(.085,.045,.07))*1.3+.35*np.sin(p[:,:1]*50)*np.sin(y*57),0,1)*.6*(y>.9); c=c*(1-k)+np.array([.10,.08,.12])*k; c=lay(c,blob(p,tuple(E),(.085,.075,.08))*.4,(.65,.42,.50))
    elif n=='bart': c=lay(c,(1-q)*.4,(.72,.42,.38)); k=np.clip((.79+.03*np.sin(p[:,:1]*40)-y)/.06,0,1); c=c*(1-k*.85)+np.array([.07,.05,.09])*k*.85
    elif n=='leder': c=lay(c,(1-q)*.35,(.66,.52,.58)); k=np.clip(np.sin(p[:,:1]*23+1)*np.sin(y*27)*2.2-1.0,0,1); c=lay(c,k*.45,(.55,.48,.5))
    elif n=='hemd': c=lay(c,(1-q)*.35,(.75,.66,.72))
    elif n=='bombe': c=lay(c,q*.3,(1.3,1.25,1.3))
    elif n=='farbe': 
        k=(np.abs(((p[:,:1]/.046)%1)-.5)>.42)&(y<.64); c=np.where(k,np.array([.16,.14,.28]),c)
    elif n=='flamme': c=lay(c,np.clip((q-.3)*1.2,0,1)*.5,(1.0,1.5,2.0))
    elif n=='glas': s_=np.abs(p[:,:1]+.10+.45*(y-1.255)+.010*np.sin(y*150)); c=np.where((s_<.0045)&(p[:,:1]<0),np.array([.95,1.,1.]),c)
    return c
auge=lambda p:augen(p,E,ER,'#ff8a1c',(-.06,-.02,1),.16)
OFFEN={'kappe','bart'}
STOFF=dict(haut='haut',bart='haar',mund='haut',zahn='horn',hemd='stoff',leder='leder',handschuh='leder',gold='gold',riemen='leder',dynamit='glatt',lunte='stoff',kappe='leder',glas='glatt',bombe='eisen',flamme='glut',farbe='glatt')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,1]>.90)&(p[:,1]<1.34)&(np.abs(p[:,0])<.24)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.20,.10,.16)
