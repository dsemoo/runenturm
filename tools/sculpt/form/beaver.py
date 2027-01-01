# Beaver (Gegner): Biber-Vorarbeiter. Riesige Nagezähne, zerbeulter Bauhelm mit Stirnlampe, Werkzeuggürtel, karierter Schwanz, Doppelaxt aus Sägeblatt
from mob import *
S,T=neu(); EB=(.509,.552,0); H=(.688,.424,0); U,N=arm(EB,H); SH=(.300,.665,0); E=V(.112,1.065,.205); ER=.060
s=T('fell','#9c5426',.0078,8200,True,.8,src='#9a5a2c',tau=.045)
s.add(ell((0,1.030,-.005),(.285,.260,.245)),'head').add(ell((.165,.940,.100),(.130,.110,.130)),'head',.05).add(ell((0,.560,.010),(.325,.290,.265)),'body').add(cap((0,.72,0),(0,.85,0),.200),'body',.07)
s.add(tube([(.016,1.150,.215),(.105,1.172,.220),(.195,1.150,.155)],[.028,.042,.018],8),'head',.02); auge(s,T,E,ER,.008,(-.60,1,0),.040)
s.add(ell((.255,1.170,-.03),(.066,.072,.040)),'head',.02).cut(ell((.262,1.172,.015),(.040,.044,.025)),.01)
s.add(ell(SH,(.125,.118,.122)),'arm*',.05).add(cap(SH,EB,.102,.088),'arm*',.05).add(cap(EB,tuple(V(*H)-U*.06),.090,.082),'fore*',.03); faust(s,None,H,U,N,.66)
for a,y_ in ((1.75,.93),(2.05,.88),(1.45,.88)): s.add(zot((np.sin(a)*.270,y_,np.cos(a)*.21),(.9,-.55,-.2),(0,0,1),.120,.036),'head',.012)
for a in (-.5,0,.5): s.add(zot((a*.16,1.265,.05),(a*.8,.6,.55),(0,.3,1),.11,.034),'head',.012)
s.add(ell((.135,.300,0),(.130,.120,.150)),'leg*',.05)
sn=T('schnauze','#e0aa68',.0074,3200,True,.75,src='#d8a868',tau=.045); sn.add(ell((.062,.955,.245),(.098,.076,.090)),'head',.02).add(ell((0,.895,.190),(.100,.055,.080)),'head',.02); sn.add(ell((0,.520,.105),(.235,.235,.195)),'body')
for sd in (-1,1):
    for j in range(3): sn.cut(ell((sd*(.085+.026*j),.962-.022*(j%2),.325-.020*j),(.008,.008,.012)),.004)
na=T('nase','#2c1a2a',.0062,600,True,.2,src='#2a1a14'); na.add(ell((0,1.015,.312),(.060,.042,.042)),'head')
z=T('zahn','#fff2c6',.0060,700,True,.25,src='#fff6e0'); z.add(box((.041,.838,.285),(.039,.078,.020),.014,rot(.10,0,.02)),'head',0)
mu=T('mund','#4a1426',.0066,300,True,.5,src='#2a1016'); mu.add(ell((0,.892,.232),(.082,.030,.045)),'head')
# ---------- Helm ----------
h=T('helm','#ffb41e',.0074,3800,False,.26,src='#ffb43a'); C=V(0,1.165,-.030); AX=nz((.10,1,-.16)); u0=nz(np.cross(AX,V(0,0,1))); v0=np.cross(AX,u0)
def hf(p): q=p-C; y=q@AX; a_=q@u0; b_=q@v0; fr=b_ if v0[2]>0 else -b_; l=np.hypot(a_,b_); d=np.sqrt((l/.300)**2+(np.maximum(y,0)/.230)**2)-1; di=d-.0; w=.016*np.exp(-(a_/.045)**2)+.010*np.exp(-((np.abs(a_)-.115)/.028)**2); sch=smax(np.abs(di*.24-w*.8)-.016,-y-.01,.008); kr=smax(smax(l-.318-.105*np.clip(fr/.3,0,1)**1.3,.255-l,.008),np.abs(y-.005+.12*np.clip(l-.29,0,.2))-.014,.008); return smin(sch,kr,.012)*.85
h.add(custom(hf,tuple(C),.44),'head',0); q_,g_=h.auf((.13,1.36,.10)); h.cut(ell(tuple(q_+g_*.030),(.055,.055,.055)),.020)
st=T('stahl','#7480a8',.0070,3600,False,.35,1,src='#9aa4b4'); gl=T('licht','#fff6b0',.0060,500,False,.1,0,1.,src='#fff0a0'); L=V(0,1.262,.268); D=nz((0,.10,1)); st.add(zyl(tuple(L),tuple(D),.060,.074,.036,.010),'head',0); gl.add(ell(tuple(L+D*.030),(.058,.058,.022)),'head',0)
rm=T('riemen','#4a2a1c',.0068,2400,False,.6,src='#4a2c1a'); rm.add(custom(lambda p:smax(np.abs(np.sqrt((p[...,0]/.318)**2+((p[...,2]+.02)/.316)**2)-1)*.3-.011,np.abs(p[...,1]-1.222+.14*p[...,2])-.024,.006),(0,1.22,0),.36),'head',0)
# ---------- Werkzeuggürtel, Latz ----------
rm.add(custom(lambda p:smax(np.abs(np.sqrt((p[...,0]/.338)**2+((p[...,2]-.012)/.290)**2)-1)*.3-.018,np.abs(p[...,1]-.425)-.046,.010),(0,.425,0),.38),'body',0)
go=T('gold','#ffc23a',.0062,1200,False,.24,1,src='#ffc542'); go.add(box((0,.425,.305),(.062,.052,.018),.012),'body',0).cut(box((0,.425,.325),(.034,.026,.02),.006),.004)
for a,w in ((.85,.060),(-.75,.066)): d=V(np.sin(a),0,np.cos(a)); rm.add(box(tuple(V(d[0]*.345,.370,.012+d[2]*.300)),(w,.072,.040),.018,rot(0,a,0)),'body',0)
d=V(np.sin(.85),0,np.cos(.85)); q=V(d[0]*.350,.44,.012+d[2]*.305); hz=T('holz','#c88a4a',.0068,1500,False,.6,src='#7a4a24'); hz.add(cap(tuple(q-V(0,.04,0)),tuple(q+V(.01,.10,0)),.018),'body',0); st.add(box(tuple(q+V(.01,.118,0)),(.058,.024,.026),.008,rot(0,.85,.1)),'body',0)
d=V(np.sin(-.75),0,np.cos(-.75)); q=V(d[0]*.352,.44,.012+d[2]*.305)
for o,c in ((-.028,'#ff3a3a'),(.022,'#3a8aff')): n_='griff'+str(int(o>0)); t_=T(n_,c,.0060,250,False,.3,src='#c83a34'); t_.add(cap(tuple(q+V(o,0,-o*.8)),tuple(q+V(o*1.3,.085,-o)),.021),'body',0)
# ---------- Schwanz, Füße ----------
sw=T('schwanz','#6a3c34',.0090,2200,False,.6,src='#5a3a28'); sw.add(tube([(0,.330,-.170),(0,.290,-.330),(0,.270,-.520),(0,.300,-.720)],[.070,.140,.200,.120],14,((0,1,.08),.26)),'hip',0)
def gitter(p): a=np.abs((((p[...,0]+p[...,2])*11)%1)-.5)/11; b=np.abs((((p[...,0]-p[...,2])*11)%1)-.5)/11; return .045-np.maximum(a,b)
sw.groove(custom(lambda p:np.minimum(.5/11-np.abs((((p[...,0]+p[...,2])*11)%1)-.5)/11,.5/11-np.abs((((p[...,0]-p[...,2])*11)%1)-.5)/11)*.7,(0,.29,-.48),.42),.012,.012)
fu=T('fuss','#5a3020',.0074,2200,True,.6,src='#5a3418',tau=.03); fu.add(tube([(.155,.060,-.060),(.160,.055,.100),(.165,.045,.230)],[.085,.095,.100],8,((0,1,0),.62)),'shin*',0).add(cap((.145,.22,0),(.155,.09,-.01),.095,.080),'shin*',.03)
for x in (-.062,0,.062): fu.add(ell((.165+x,.045,.300-.03*abs(x)/.06),(.036,.034,.055)),'shin*',.014)
kr=T('kralle','#ffe9b8',.0052,400,True,.3,src='#5a3418')
for x in (-.062,0,.062): kr.add(tube([(.165+x,.050,.335-.03*abs(x)/.06),(.165+x,.040,.370-.03*abs(x)/.06),(.165+x,.016,.385-.03*abs(x)/.06)],[.017,.013,.002],5),'shin*',0)
# ---------- Sägeblattaxt ----------
w,u_,n_=waffe(H,U,N); hz.add(tube([w(0,0,-.28),w(.006,.006,0),w(-.004,-.004,.30),w(0,0,.58)],[.032,.028,.028,.032],12,None,.10,3),'wep',0); rm.add(tube([w(0,0,z_) for z_ in (-.10,-.05,0,.05,.10)],[.034]*5,14,None,.14,3,(1,0,0),22),'wep',0)
def saege(p): q=p-V(*w(0,0,.40)); a_=q@u_; b_=q[...,2]; n=q@n_; l=np.hypot(a_,b_); a=np.arctan2(a_,b_); zz=((a*16/(2*pi))%1); r=.205+.042*zz; return smax(smax(l-r,np.abs(n)-.012,.004),.050-l,.006)*.75
st.add(custom(saege,w(0,0,.40),.26),'wep',0); go.add(zyl(w(0,0,.40),tuple(n_),.062,.062,.030,.008),'wep',0); rm.add(reif(w(0,0,.52),V(0,0,1),.036,.016),'wep',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='fell': c=lay(c,(1-q)*.4,(.66,.52,.58)); c=lay(c,q*.2,(1.2,1.15,1.0)); c=lay(c,blob(p,tuple(E),(.10,.085,.09))*.45,(.5,.4,.45)); c=lay(c,np.clip(np.sin(y*60+np.sin(x*34)*1.6)*np.sin(z_*41+x*20)-.45,0,1)*.6,(.66,.60,.62))
    elif n=='schnauze': c=lay(c,(1-q)*.35,(.82,.66,.62)); c=lay(c,blob(p,(.105,.955,.30),(.05,.045,.06))*.3,(1.05,.75,.7))
    elif n=='helm': k=np.clip(np.sin(p[:,:1]*33+1)*np.sin(y*41)*np.sin(z_*31+2)*2-.5,0,1); c=lay(c,(1-q)*.3,(.85,.6,.5)); c=c*(1-k*.45)+np.array([.55,.36,.22])*k*.45; c=np.where((np.abs(y-1.235+.16*z_)<.0)&(x<.9),np.array([.9,.2,.2]),c)
    elif n=='schwanz': c=lay(c,(1-q)*.3,(.7,.6,.7))
    return c
auge=lambda p:augen(p,E,ER,'#5aa82a',(-.08,-.10,1),.25)
OFFEN={'helm'}
STOFF=dict(fell='haar',schnauze='haar',nase='glatt',zahn='horn',mund='haut',helm='glatt',stahl='eisen',licht='glut',riemen='leder',gold='gold',holz='holz',griff0='glatt',griff1='glatt',schwanz='leder',fuss='haut',kralle='horn')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,1]>.76)&(p[:,1]<1.20)&(np.abs(p[:,0])<.25)&(p[:,2]>.10)&(p[:,2]<1)
SCHATTEN=(.20,.10,.16)
