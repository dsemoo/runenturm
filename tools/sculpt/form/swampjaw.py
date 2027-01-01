# Swampjaw (Boss Beast Enclosure): uraltes Sumpfkrokodil. Panzerhöcker mit Moos, Seerosenblatt auf dem Kopf, rostiger Angelhaken im Kiefer, Goldzahn, abgebissener Anker am Schwanz, ein frecher Putzervogel reitet mit
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.205,1.245,1.520); ER=.088
# ---------- Leib ----------
s=T('haut','#5c8f3c',.0120,10000,True,.50,src='#5a8a3a',tau=.045)
s.add(ell((0,.720,.380),(.430,.360,.620)),'body').add(ell((0,.700,-.380),(.420,.350,.660)),'body',.14).add(ell((0,.800,.980),(.330,.290,.340)),'body',.10)
s.add(ell((0,.930,1.320),(.330,.240,.330)),'head',.06).add(tube([(0,.950,1.420),(0,.910,1.750),(0,.890,2.100),(0,.910,2.420)],[.285,.235,.205,.200],13,((0,1,0),.62)),'head',.06).add(ell((0,.920,2.440),(.225,.135,.170)),'head',.05).add(ell((.105,1.010,2.490),(.090,.080,.100)),'head',.035).cut(ell((.110,1.060,2.560),(.040,.045,.050)),.012)
s.add(ell((.205,1.190,1.440),(.140,.150,.170)),'head',.05).add(tube([(.085,1.300,1.620),(.200,1.375,1.560),(.330,1.345,1.400)],[.036,.056,.024],9),'head',.03).cut(ell(tuple(E+V(.008,0,.035)),(.102,.082,.086)),.016).add(lid(E,ER,1,.006,(-.55,1,-.02),.022),'head',.007).add(lid(E,ER,0,.046,(.1,-1,.1),.020),'head',.009)
for z_ in (1.78,1.93,2.08,2.23): s.add(ell((.120,1.000-.03*(z_-1.7),z_),(.050,.040,.055)),'head',.035) # Höckerreihe auf der Schnauze
s.add(tube([(.300,.840,1.450),(.285,.800,1.800),(.225,.790,2.150),(.215,.800,2.440)],[.060,.052,.046,.050],12),'head',.03) # wellige Lefze
s.add(tube([(0,.800,-1.000),(0,.800,-1.360)],[.300,.240],4,((0,1,0),1.05)),'tail',.10).add(tube([(0,.800,-1.340),(0,.740,-1.800),(0,.700,-2.200),(0,.760,-2.520)],[.240,.170,.105,.030],12,((1,0,0),.80)),'tail2',.03)
for bn,zo,zk,zf,x0 in (('f*',.640,.560,.680,.40),('b*',-.680,-.780,-.620,.40)):
    s.add(cap((x0-.02,.740,zo),(.470,.420,zk),.215,.140),bn,.07).add(cap((.470,.420,zk),(.450,.130,zf-.04),.130,.110),bn,.05).add(ell((.455,.085,zf+.05),(.150,.085,.190)),bn,.04)
    for x in (-.11,0,.11): s.add(ell((.455+x,.070,zf+.235-.05*abs(x)*6),(.058,.060,.090)),bn,.02)
kr=T('krallen','#f4e8cc',.0085,1100,True,.24,src='#f0e6cc')
for bn,zf in (('f*',.680),('b*',-.620)):
    for x in (-.11,0,.11): z_=zf+.300-.05*abs(x)*6; kr.add(tube([(.455+x,.090,z_-.03),(.455+x*1.08,.085,z_+.050),(.455+x*1.1,.022,z_+.110)],[.040,.030,.004],7),bn,0)
ba=T('bauch','#ecdc96',.0115,3600,True,.48,src='#e0d088',tau=.04)
def bauchf(p): q=p-V(0,.690,0); rx=np.interp(p[...,2],[-1.1,-.4,.4,1.15],[.28,.405,.415,.30]); ry=np.interp(p[...,2],[-1.1,-.4,.4,1.15],[.26,.370,.380,.26]); l=np.hypot(q[...,0]/rx,q[...,1]/ry); r_=np.abs(((p[...,2]/.155)%1)-.5); return smax(smax((l-1)*.34+.016*np.clip((r_-.40)*10,0,1),p[...,1]-.600,.03),np.abs(p[...,2]-.02)-1.10,.06)
ba.add(custom(bauchf,(0,.55,.02),1.2),'body',0)
ba.add(tube([(0,.690,1.340),(0,.660,1.750),(0,.670,2.120),(0,.700,2.420)],[.265,.225,.180,.150],12,((0,1,0),.50)),'jaw',0).add(ell((0,.690,2.420),(.170,.085,.130)),'jaw',.04)
# ---------- Maul ----------
mu=T('mund','#b03a4a',.0120,800,True,.40,src='#d85a6a'); mu.add(tube([(0,.805,1.420),(0,.800,1.800),(0,.800,2.380)],[.235,.190,.145],9,((0,1,0),.24)),'head',0); zu=T('zunge','#ff8596',.0110,500,True,.34,src='#d85a6a'); zu.add(tube([(0,.745,1.450),(0,.755,1.800),(0,.745,2.120)],[.150,.140,.050],9,((0,1,0),.30)),'jaw',0)
z=T('zahn','#fff4d8',.0078,3200,False,.18,src='#fff6e0'); go=T('gold','#f0a92c',.0078,1500,False,.18,1,src='#ffd86a')
for sd in (1,-1):
    for i,(z_,L) in enumerate(((1.520,.095),(1.640,.160),(1.760,.105),(1.890,.125),(2.010,.090),(2.130,.120),(2.260,.170),(2.390,.130))):
        x=np.interp(z_,[1.45,1.8,2.15,2.45],[.305,.285,.228,.212])*sd; (go if (sd==1 and i==6) else z).add(tube([(x,.800,z_),(x*1.05,.800-L*.55,z_+.006),(x*1.02,.800-L,z_-.004)],[.040,.030,.005],7),'head',0)
    for i,(z_,L) in enumerate(((1.580,.080),(1.700,.100),(1.830,.135),(1.960,.090),(2.080,.110),(2.200,.085),(2.325,.150))):
        x=np.interp(z_,[1.4,1.8,2.15,2.45],[.285,.272,.222,.190])*sd; z.add(tube([(x*1.06,.690,z_),(x*1.37,.725+L*.55,z_),(x*1.36,.735+L,z_)],[.038,.028,.005],7),'jaw',0)
for x in (-.085,0,.085): z.add(tube([(x,.800,2.560-.3*abs(x)),(x*1.1,.690,2.575-.3*abs(x))],[.032,.005],5),'head',0)
T('auge','#ffe9a0',.0060,900,True,.05,0,.45,src='#ffd23a').add(ell(tuple(E),ER),'head')
# ---------- Rückenpanzer ----------
pa=T('panzer','#3f6e2c',.0110,7500,True,.55,src='#3f6a2a',tau=.04)
ZY=lambda z_:np.interp(z_,[-2.45,-1.9,-1.35,-.9,-.38,.38,.95,1.2],[.80,.900,1.040,1.085,1.050,1.075,1.090,1.120])
def hoecker(x,y,z_,w,h_,bo_,nx=0): a=V(x,y-.030,z_); pa.add(tube([tuple(a),tuple(a+V(nx*h_*.45,h_*.55,-h_*.20)),tuple(a+V(nx*h_*.8,h_,-h_*.62))],[w,w*.62,.010],7,((nx,0,1),1.5)),bo_,.01)
for i in range(13): z_=1.150-i*.185; hoecker(.115,ZY(z_)-.005,z_,.082,.150+.045*np.sin(i*.28+.3),'body' if z_>-1.0 else 'tail' if z_>-1.36 else 'tail2')
for i in range(10): z_=1.040-i*.195; hoecker(.285,ZY(z_)-.085-.02*(z_<-.9),z_,.064,.105,'body' if z_>-1.0 else 'tail',.55)
for i in range(6): z_=-1.440-i*.170; hoecker(0,ZY(z_)-.02,z_,.060,.190-.018*i,'tail2')
for x,z_ in ((.09,1.300),(.20,1.240),(.06,1.180)): hoecker(x,1.140,z_,.052,.075,'head')
# ---------- Seerose, Moos, Haken ----------
bl=T('blatt','#4fb255',.0095,2200,False,.35,src='#4ab05a'); c_=V(-.020,1.245,1.240)
def seerose(p): q=p-c_; l=np.hypot(q[...,0]/.300,q[...,2]/.270); a=np.arctan2(q[...,0],q[...,2]-.0); y=q[...,1]-.055*l**2-.016*np.sin(a*5)*l+.10*(np.abs(q[...,0])/.3)**2; return smax(smax((l-1)*.27,np.abs(y)-.014,.010),.055-np.abs(((a-2.3+pi)%(2*pi))-pi)*np.hypot(q[...,0],q[...,2]),.012)
bl.add(custom(seerose,tuple(c_),.34),'head',0)
bu=T('bluete','#ff9ad0',.0085,1900,False,.45,src='#ff8ac0'); b0=V(-.120,1.290,1.190)
for r,n_,h_,w in ((.105,8,.10,.046),(.062,6,.145,.040)):
    for i in range(n_): a=i*2*pi/n_+r*20; d=V(np.sin(a),0,np.cos(a)); bu.add(tube([tuple(b0+d*.020),tuple(b0+d*r*.85+V(0,h_*.45,0)),tuple(b0+d*r*1.15+V(0,h_,0))],[.022,w,.005],7,(tuple(d+V(0,.3,0)),.34)),'head',.006)
go.add(ell(tuple(b0+V(0,.060,0)),(.040,.050,.040)),'head',0)
mo=T('moos','#86b436',.0120,2600,False,.88,src='#8ab04a',tau=.04)
for i in range(34):
    a=i*2.39996; r=np.sqrt((i%17)/17); sd=1 if i<17 else -1; zz=(.20 if sd>0 else -.50)+.36*r*np.sin(a); x=sd*.215+.130*r*np.cos(a); mo.add(ell((x,ZY(zz)-.030-.35*x*x,zz),(.062,.038,.066)),'body',.022)
for i in range(5): mo.add(tube([(.345-.02*i,.860-.02*i,.34-.13*i),(.420,.700,.33-.13*i),(.425+.01*(i%2),.540-.05*(i%3),.34-.13*i)],[.036,.026,.005],8),'body',.01)
ei=T('eisen','#8c6250',.0080,1900,False,.5,1,src='#8a90a0'); q=V(-.255,.760,2.060); ei.add(tube([tuple(q+V(.06,.05,0)),tuple(q+V(-.06,.02,0)),tuple(q+V(-.105,-.10,.01)),tuple(q+V(-.060,-.190,.03)),tuple(q+V(.030,-.175,.05)),tuple(q+V(.050,-.090,.06))],[.024,.024,.025,.024,.020,.005],18),'jaw',0).add(reif(tuple(q+V(.065,.070,0)),V(0,0,1),.032,.012),'jaw',0)
sl=T('schnur','#f0e4c4',.0080,500,False,.7,src='#e0d8c0'); sl.add(tube([tuple(q+V(-.05,.02,0)),tuple(q+V(-.16,-.12,-.05)),tuple(q+V(-.13,-.28,-.10)),tuple(q+V(-.20,-.42,-.06))],[.012,.011,.011,.008],13),'jaw',0)
ei.add(reif((0,.720,-1.900),nz(V(0,.05,1)),.165,.030),'tail2',0).add(reif((.10,.560,-1.900),V(1,0,.2),.058,.018),'tail2',0).add(reif((.12,.455,-1.880),V(0,.1,1),.056,.018),'tail2',0)
# ---------- Putzervogel ----------
vo=T('vogel','#2fb7e0',.0075,1500,False,.6,src='#4ad0ff'); vb=T('vogelbauch','#fff0cf',.0075,500,False,.6,src='#fff4dc'); vs=T('vogelschnabel','#ff9a26',.0062,400,False,.3,src='#ff9a2a'); vp=T('vogelauge','#181018',.0052,200,False,.1,src='#120c14'); B=V(.060,1.345,.140)
vo.add(ell(tuple(B),(.095,.090,.135),rot(-.25,0,0)),'body').add(ell(tuple(B+V(.010,.120,.095)),(.080,.078,.080)),'body',.03).add(tube([tuple(B+V(0,.02,-.10)),tuple(B+V(0,.06,-.20)),tuple(B+V(0,.10,-.28))],[.050,.045,.012],7,((0,1,.4),.4)),'body',.02)
for i,x in enumerate((-.02,.015,.05)): vo.add(tube([tuple(B+V(x,.180,.080)),tuple(B+V(x*1.3,.240,.040)),tuple(B+V(x*1.8,.275,-.030))],[.020,.016,.004],6),'body',.006)
for sd in (1,-1): vo.add(ell(tuple(B+V(sd*.085,.010,-.020)),(.028,.065,.110),rot(-.3,0,0)),'body',.006); vp.add(ell(tuple(B+V(.010+sd*.050,.140,.155)),(.018,.022,.014)),'body',0); vs.add(tube([tuple(B+V(sd*.035,-.07,.01)),tuple(B+V(sd*.040,-.155,.015))],[.011,.010],3),'body',0)
vb.add(ell(tuple(B+V(0,-.010,.060)),(.072,.072,.085)),'body'); vs.add(tube([tuple(B+V(.010,.118,.160)),tuple(B+V(.010,.110,.215)),tuple(B+V(.010,.092,.262))],[.030,.022,.004],6),'body',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='haut': k_=np.clip(np.sin(z_*9+x*4)*np.sin(z_*5-y*9+x*13)*3-.7,0,1)*(z_<1.3); c=lay(c,k_*.45,(.58,.68,.60)); c=lay(c,(1-q)*.35,(.90,.90,.72)); c=lay(c,blob(p,(.2,1.25,1.5),(.15,.13,.15))*.45,(1.25,1.15,.75)); c=lay(c,np.clip((z_-2.25)/.3,0,1)*.35,(.72,.78,.72)); c=lay(c,np.clip(.72-y,0,1)*1.1*(z_<1.2),(1.4,1.2,1.1))
    elif n=='panzer': c=lay(c,np.clip((q-.55)*2,0,1)*.35,(1.5,1.45,1.3)); c=lay(c,(1-q)*.3,(.66,.70,.74))
    elif n=='bauch': c=lay(c,(1-q)*.3,(.84,.74,.60))
    elif n=='blatt': d=p-np.array(c_); a=np.arctan2(d[:,:1],d[:,2:3]); c=lay(c,np.clip(np.cos(a*9)*6-4.8,0,1)*.5,(1.5,1.3,1.2)); c=lay(c,(1-q)*.4,(1.2,.72,.95))
    elif n=='zahn': c=lay(c,np.clip((y-.775)/.03,0,1)*(y<.85)*.35,(.90,.74,.55))
    return c
auge=lambda p:augen(p,E,ER,'#ffb31a',(.26,-.06,1),.13,'#fff0a8',2.6)
OFFEN={'haut','bauch','panzer'}
STOFF=dict(haut='schuppen',krallen='horn',bauch='schuppen',mund='haut',zunge='haut',zahn='horn',gold='gold',panzer='schuppen',blatt='glatt',bluete='stoff',moos='stoff',eisen='eisen',schnur='stoff',vogel='haar',vogelbauch='haar',vogelschnabel='horn',vogelauge='glatt')
DICHTE=dict(auge=1.5,mund=.5)
wichtig=lambda p:(p[:,1]>.80)&(p[:,1]<1.42)&(np.abs(p[:,0])<.36)&(p[:,2]>1.30)
SCHATTEN=(.12,.14,.18)
