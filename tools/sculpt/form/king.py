# King, der Knochenkönig (Endboss Turm 1): Menschenschädel mit hoher Krone, Pelzkragen, weinroter Mantel, grünes Seelenfeuer, Königsschwert 4 m davor
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); nz=lambda a:a/ln(a); H=V(1.151,1.105,0); hd=lambda u,n=0,z=0:tuple(H+U*u+N*n+V(0,0,z))
def zott(q,o,b,L,w,d=.55,sw=0):
    q=V(*q); o=nz(V(*o)); b=nz(V(*b)); t=nz(np.cross(o,b)); return tube([tuple(q-o*L*.12),tuple(q+o*L*.32+b*L*.07),tuple(q+o*L*.68+b*L*.05+t*sw*L*.5),tuple(q+o*L-b*L*.08+t*sw*L)],[w*.72,w,w*.70,.004],11,(tuple(b),d),.20,4,tuple(b))
# ---------- Knochen ----------
s=T('knochen','#ead9ac',.0080,9000,True,.48,src='#e2d2a4',tau=.030)
s.add(ell((0,2.110,.050),(.345,.300,.325)),'head').add(ell((0,1.930,.200),(.215,.130,.190)),'head',.08)
s.add(tube([(.030,2.095,.395),(.125,2.150,.410),(.235,2.190,.310),(.315,2.150,.180)],[.050,.074,.066,.040],12),'head',.030) # zorniger Brauenbogen
s.add(tube([(.110,1.930,.345),(.225,1.965,.290),(.305,2.030,.140)],[.052,.058,.044],10),'head',.035) # Jochbein
s.add(tube([(0,2.140,.370),(0,2.030,.405),(0,1.985,.415)],[.060,.046,.036],9),'head',.03).cut(ell((.168,2.045,.400),(.098,.094,.135),rot(.05,.22,.30)),.016).cut(ell((.036,1.958,.420),(.032,.062,.130),rot(0,0,.30)),.008)
s.cut(ell((.250,1.900,.190),(.080,.055,.12)),.03)
for P in ([(.050,2.330,.250),(.090,2.270,.320),(.060,2.225,.350)],[(.230,1.985,.335),(.200,1.935,.340),(.215,1.900,.320)]): s.groove(tube(P,[.001]*3,9),.009,.008)
s.add(cap((0,1.50,-.03),(0,1.90,.0),.080,.095),'head',.03)
for y in (1.62,1.72): s.add(ell((0,y,-.01),(.110,.036,.105)),'head',.012)
# Brustkorb: offen, damit das Seelenfeuer sichtbar bleibt
for y in (.80,.90,1.00,1.10,1.20,1.30,1.40): s.add(ell((0,y,-.085),(.074,.042,.072)),'body',.014)
s.add(tube([(0,1.560,.235),(0,1.340,.330),(0,1.130,.330)],[.050,.056,.034],12,((0,0,1),.6)),'body',.02)
s.add(tube([(.030,1.560,.215),(.240,1.590,.130),(.460,1.580,.02)],[.040,.042,.050],11),'body',.02)
for i,y in enumerate((1.500,1.375,1.250,1.125)):
    w=(1.,1.06,1.,.84)[i]; s.add(tube([(.02,y+.040,-.110),(.270*w,y+.045,-.140),(.420*w,y+.010,.020),(.300*w,y-.040,.225),(.050,y-.055,.315)],[.032,.042,.044,.043,.034],16,((0,1,0),1.18)),'body',.012)
s.add(ell((.155,.790,.00),(.165,.110,.150)),'hip',.03).add(ell((0,.770,-.02),(.14,.09,.14)),'hip',.03)
def roehre(a,b,r,bone,k=.022): a,b=V(*a),V(*b); m=(a+b)/2; s.add(tube([tuple(a),tuple(a*.75+b*.25),tuple(m),tuple(a*.25+b*.75),tuple(b)],[r*1.35,r*.92,r*.80,r*.92,r*1.30],12),bone,k)
roehre((.50,1.57,0),(.842,1.326,0),.082,'arm*'); s.add(ell((.50,1.57,0),(.12,.12,.12)),'arm*',.02)
for dz in (-.040,.040): s.add(ell((.842,1.326,dz),(.066,.066,.060)),'arm*',.016); s.add(tube([(.852,1.320,dz*.8),(.985,1.225,dz*1.3),(1.110,1.135,dz*.9)],[.056,.046,.058],9),'fore*',.014)
faust(s,None,tuple(H),U,N,1.02)
roehre((.26,.74,0),(.32,.43,0),.086,'leg*'); s.add(ell((.32,.42,.024),(.094,.080,.090)),'leg*',.02); roehre((.322,.40,0),(.345,.14,0),.074,'shin*')
# Unterkiefer und Zähne
k2=T('kiefer','#ead9ac',.0068,1100,True,.48,src='#e2d2a4'); k2.add(tube([(0,1.665,.375),(.100,1.680,.350),(.195,1.755,.225),(.275,1.920,.090)],[.070,.064,.054,.044],13),'head',0)
z=T('zahn','#fff2cf',.0052,1100,True,.3,src='#f2e6c4')
for x,zz,a in ((.032,.405,.05),(.092,.392,.25),(.146,.358,.55),(.190,.305,.9)): z.add(box((x,1.840,zz),(.026,.046,.018),.011,rot(0,a,0)),'head',0).add(box((x*.96,1.738,zz-.020),(.024,.038,.016),.011,rot(0,a,0)),'head',0)
T('dunkel','#140c12',.010,500,True,.9,src='#140c12').add(ell((0,2.060,.165),(.285,.165,.215)),'head').add(ell((0,1.800,.215),(.190,.100,.140)),'head',.03)
# ---------- Krone ----------
g=T('gold','#eda832',.0068,9000,True,.24,1,src='#e0a030',tau=.020); KC=V(0,2.290,.045); KN=nz(V(0,1,-.10))
def band(hh,t,dy=0): return custom(lambda p:(lambda q,y:smax(np.abs(ln(q-y[...,None]*KN)-.345-.16*y)-t,np.abs(y-dy)-hh,.012))(p-KC,(p-KC)@KN),tuple(KC),.50)
g.add(band(.058,.022),'head',0).add(reif(tuple(KC-KN*.055),KN,.340,.027),'head',.006).add(reif(tuple(KC+KN*.060),KN,.358,.023),'head',.006)
for k,(a,L) in enumerate(((0,.300),(pi*.25,.215),(pi*.5,.255),(pi*.75,.215),(pi,.270))):
    o=V(np.sin(a),0,np.cos(a)); b=KC+o*.352+V(0,.045-.10*o[2]*-.35,0); g.add(tube([tuple(b),tuple(b+o*.030+V(0,L*.45,0)),tuple(b+o*.055+V(0,L,0))],[.088,.050,.010],12,(tuple(o),.42)),'head',.014).add(ell(tuple(b+o*.055+V(0,L+.014,0)),(.030,.030,.030)),'head',.006)
rb=T('rubin','#e0304e',.0060,800,True,.10,.1,.35,src='#c8304a')
for a,r in ((0,.046),(pi*.25,.030),(pi*.5,.036),(pi*.75,.030)): o=V(np.sin(a),0,np.cos(a)); rb.add(ell(tuple(KC+o*.372+V(0,.006,0)),(r,r*1.1,r)),'head',0); g.add(reif(tuple(KC+o*.366+V(0,.006,0)),tuple(o),r+.010,.012),'head',.004)
# ---------- Dunkler Stahl ----------
st=T('stahl','#46526e',.0072,5600,True,.30,1,src='#3c4458'); An=V(np.sin(.50),np.cos(.50),0); PS=V(.530,1.590,0)
st.add(schale(PS,(.270,.255,.285),.019,An,.030),'arm*',0).add(schale(PS-An*.060,(.300,.280,.315),.017,An,-.060,.070),'arm*',0)
st.add(mansch(hd(-.185),U,N,.118,.160,.115,.018,8),'fore*',0)
SU=nz(V(.085,-.99,0)); SN=V(.99,.085,0); st.add(mansch((.335,.285,0),SU,SN,.130,.160,.115,.018,8),'shin*',0).add(ell((.365,.085,.110),(.130,.082,.200),rot(.05,.14)),'shin*',.01).add(tube([(.380,.070,.260),(.395,.060,.380),(.400,.100,.490)],[.070,.050,.006],9),'shin*',.02)
for a,w in ((1.02,.150),(1.75,.135)): st.add(bahn(a,w,.850,.470,.070,.0,.335,.265,.0,.019),'hip',0)
si=T('silber','#a4b0c8',.0064,1800,True,.26,1,src='#8a94a8'); si.add(ell((.322,.455,.070),(.090,.095,.070)),'leg*',0).add(tube([(.322,.470,.130),(.324,.520,.170),(.326,.600,.180)],[.034,.030,.004],8),'leg*',.014)
for d_ in (-.13,.0,.13): c=PS+An*.245+V(0,0,d_)*1.0; si.add(tube([tuple(c-An*.03),tuple(c+An*.085+V(0,0,d_*.3)),tuple(c+An*(.200-abs(d_)*.4)+V(-.03,.02,d_*.5))],[.050,.036,.004],9),'arm*',0)
# Goldränder, Brustsiegel, Schnalle
g.add(reif(PS+An*.030,An,.272,.024,.8),'arm*',0).add(reif(PS-An*.120,An,.308,.025,.8),'arm*',0)
for u,r in ((-.300,.158),(-.070,.120)): g.add(reif(hd(u),U,r,.024),'fore*',0)
g.add(reif(tuple(V(.335,.285,0)-SU*.112),SU,.160,.024),'shin*',0).add(box((.364,.020,.105),(.098,.020,.168),.020,rot(0,.14)),'shin*',0)
g.add(tube([(.300,1.690,.140),(.190,1.560,.290),(.070,1.440,.385),(0,1.415,.400)],[.030]*4,13),'body',0).add(ell((0,1.345,.395),(.104,.112,.040)),'body',0).add(reif((0,1.345,.410),V(0,0,1),.100,.020),'body',.004)
g.add(ring(.880,.335,.262,.018,.016,0),'hip',0).add(ring(.760,.350,.276,.018,.016,0),'hip',0)
gs=T('guertel','#452a1e',.0072,900,True,.6,src='#3a2218'); gs.add(ring(.820,.335,.262,.056,.020,0),'hip',0)
# Totenkopfschnalle
g.add(ell((0,.850,.300),(.094,.086,.060)),'hip',0).add(ell((0,.770,.305),(.056,.040,.046)),'hip',.02).cut(ell((.036,.848,.356),(.024,.026,.03)),.006).cut(ell((0,.806,.356),(.012,.016,.02)),.004)
# ---------- Seelenfeuer ----------
gl=T('glut','#52ffb8',.0068,2600,True,.2,0,1,src='#5affc0')
gl.add(ell((.160,2.035,.350),(.044,.044,.040)),'head',0).add(ell((0,1.345,.425),(.050,.062,.030)),'body',0)
gl.add(tube([(0,1.020,.02),(.03,1.180,.03),(-.03,1.380,.02),(.02,1.520,.0)],[.070,.175,.150,.020],14,None,.16,5,(0,0,1),.5),'body',0).add(tube([(.10,1.120,.05),(.19,1.270,.04),(.17,1.420,.0)],[.050,.066,.006],9),'body',.03)
# ---------- Pelzkragen ----------
p1=T('pelz','#57494f',.0084,4600,True,.8,src='#3a3238',tau=.030); p2=T('pelzhell','#8d7d80',.0084,3600,True,.8,src='#5a4e54',tau=.030)
p1.add(tube([(.215,1.700,.210),(.345,1.735,.060),(.300,1.740,-.170),(0,1.740,-.290)],[.080,.110,.115,.110],14),'body',0)
for t,y,rx,rz,n,hh,L,w in ((p1,1.690,.355,.285,9,.5,.250,.098),(p2,1.765,.315,.255,9,0,.225,.092)):
    for i in range(n+(hh==0)):
        a=(i+hh)*np.pi/n; o=V(np.sin(a),0,np.cos(a))
        if o[2]<.90: t.add(zott((o[0]*rx,y,o[2]*rz+.01),(o[0]*.95,-.62,o[2]*.95),tuple(o+V(0,.5,0)),L*1.22*(1.05-.18*(i%2)),w,sw=.16*(-1)**i),'body',.012)
# ---------- Mantel und Schurz ----------
um=T('umhang','#7a1c42',.0100,3000,False,.75,src='#6b1f3f',tau=.08)
def tuch(lo,hi,sa=0):
    def f(p):
        y=p[...,1]; x=p[...,0]; u=np.clip((1.62-y)/1.50,0,1.05); z0=-.330-.22*u**1.2+(.030+.045*u)*np.cos(x*13+1.2*np.sin(y*2.4))*(.25+u); w=.400+.40*u; rag=.115+.120*(np.abs(((x*3.7+.3)%1)-.5)*2)**.7+.05*np.sin(x*7+1); e=np.abs(p[...,2]-z0)-.0175-sa*.008
        if sa: return smax(smax(e,np.abs(np.abs(x)-w+.035)-.030,.008),np.maximum(rag-y,y-1.625),.01)*.7
        d=smax(smax(e,np.abs(x)-w,.014),np.maximum(rag-y,y-1.625),.014); loch=np.minimum(ln((p-V(.42,.46,0))*V(1,.55,0))-.040,ln((p-V(-.34,.33,0))*V(1,.5,0))-.034); return smax(smax(d,-loch,.01),np.maximum(lo-y,y-hi),.0)*.7
    return custom((lambda p:np.maximum(f(p),np.maximum(lo-p[...,1],p[...,1]-hi))),(0,.88,-.45),1.15)
um.add(tuch(.880,2),'cape',0).add(tuch(-1,.885),'cape2',.004)
ug=T('mantelgold','#eda832',.0092,1900,False,.3,1,src='#e0a030',tau=.05); ug.add(tuch(.880,2,1),'cape',0).add(tuch(-1,.885,1),'cape2',.004)
tc=T('tuch','#7a1c42',.0072,1200,True,.72,src='#6b1f3f'); tc.add(bahn(0,.150,.840,.190,.050,.085,.325,.255,.0,.016),'hip',0)
# ---------- Königsschwert ----------
W0=V(-1.151,1.105,4.02); UW=V(-.811,-.585,0); NW=V(-.585,.811,0); w3=lambda n,u,z_:tuple(W0+NW*n+UW*u+V(0,0,z_)); RW=rot(0,0,float(np.arctan2(UW[1],UW[0])))
wi=T('griff','#452a1e',.0060,1000,False,.62,src='#3a2218')
for k in range(11): wi.add(reif(w3(0,0,-.280+k*.050),nz(V(0,.18,1)),.044,.025,.85),'wep',.006)
sw=T('klinge','#b4c2dc',.0082,2800,False,.22,1,src='#8a94a8')
def klinge(p):
    q=p-W0; u=q@UW; n=q@NW; zz=q[...,2]; w=.165+.030*np.cos(np.clip((zz-.5)/1.5,0,1)*2*pi)+.025; d=np.maximum(np.abs(u)-w,.30-zz); d=smax(d,(zz-2.32)*.52+np.abs(u)*.85,.010)
    for uu,zk,r in ((.235,.95,.055),(-.215,1.42,.046),(.215,1.72,.040)): d=smax(d,-(np.sqrt((u-uu)**2+((zz-zk)*.8)**2)-r),.006)
    t=np.clip(.006+.42*np.clip(-d,0,1),.006,.046)-.014*np.exp(-(u/.055)**4)*(zz<1.85)*(zz>.42); return smax(d,np.abs(n)-t,.005)*.75
sw.add(custom(klinge,w3(0,0,1.32),1.06),'wep',0)
sg=T('schwertgold','#eda832',.0068,2200,False,.26,1,src='#e0a030')
sg.add(tube([w3(0,-.420,.500),w3(0,-.330,.300),w3(0,0,.260),w3(0,.330,.300),w3(0,.420,.500)],[.008,.060,.074,.060,.008],20),'wep',0).add(ell(w3(0,0,.300),(.120,.120,.100)),'wep',.02).add(reif(w3(0,0,-.290),V(0,0,1),.052,.022),'wep',0)
for k in range(4): a=k*pi/2; sg.add(tube([w3(np.cos(a)*.05,np.sin(a)*.05,-.300),w3(np.cos(a)*.105,np.sin(a)*.105,-.380),w3(np.cos(a)*.05,np.sin(a)*.05,-.480)],[.024,.022,.008],8),'wep',.006)
ru=T('rune','#52ffb8',.0062,1700,False,.25,0,1,src='#5affc0'); ru.add(ell(w3(0,0,-.385),(.082,.082,.082)),'wep',0)
for sn in (1,-1):
    ru.add(ell(w3(sn*.095,0,.300),(.050,.050,.056)),'wep',0); P=lambda a,b_:w3(sn*.033,a,b_)
    for k,zz in enumerate((.60,.88,1.16,1.44,1.70)):
        for A_,B_ in ([((0,-.090),(0,.090)),((0,.090),(.050,.035)),((0,.0),(.050,-.055))],[((-.044,-.08),(0,.08)),((0,.08),(.044,-.08))],[((0,-.090),(0,.090)),((-.048,.05),(.048,-.01))])[k%3]: ru.add(cap(P(A_[0],zz+A_[1]),P(B_[0],zz+B_[1]),.0155),'wep',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1)
    if n in('knochen','kiefer','zahn'):
        c=lay(c,np.clip(-up,0,1)*.50,(.80,.64,.58)); c=lay(c,np.clip(up,0,1)*.30,(1.04,1.05,1.14)); c=lay(c,np.clip((1.0-y)/.9,0,1)*.40,(.86,.78,.78))
        if n=='knochen':
            c=lay(c,blob(p,(.036,1.958,.40),(.040,.070,.09))*.85,(.16,.12,.16))
            f=blob(p,(.150,2.05,.40),(.125,.115,.11))*.8; c=lay(c,f,(.45,.36,.40)); f=blob(p,(.150,2.04,.42),(.110,.090,.08))*.40; c=c*(1-f)+np.array([.32,1.,.72])*f
            f=np.clip(1.35-np.sqrt(((p-np.array([0,1.28,.03]))**2).sum(1))[:,None]/.32,0,1)*.50*((y<1.58)&(y>.98)); c=c*(1-f)+c*np.array([.50,1.12,.84])*f
    elif n in('stahl','klinge','silber'): c=lay(c,np.clip(up,0,1)*.35,(1.3,1.28,1.2)); c=lay(c,np.clip(-up,0,1)*.45,(.56,.54,.84))
    elif n in('gold','schwertgold','mantelgold'): c=lay(c,np.clip(up,0,1)*.35,(1.05,1.2,1.5)); c=lay(c,np.clip(-up,0,1)*.5,(.78,.50,.45))
    elif n in('umhang','tuch'): c=lay(c,np.clip((.80-y)/.7,0,1)*.6,(.62,.55,.85)); c=lay(c,np.clip((y-1.2)/.4,0,1)*.4,(1.3,1.2,1.15))
    elif n in('pelz','pelzhell'): c=lay(c,(1-q)*.50,(.55,.50,.58)); c=lay(c,q*.35,(1.3,1.26,1.25))
    elif n=='glut': f=np.clip(blob(p,(.160,2.035,.385),(.026,.026,.03))+blob(p,(0,1.26,.15),(.10,.16,.10),0)*.7,0,1)*.40; c=c*(1-f)+f
    if n=='klinge': w=p-W0.astype(float); u=np.abs(w@UW.astype(float))[:,None]; f=np.clip((u-.095)/.03,0,1); c=c*(1-f*.5)+np.array([.93,.97,1.])*f*.5
    return c
OFFEN={'umhang','guertel'}
STOFF=dict(knochen='horn',kiefer='horn',zahn='glatt',stahl='eisen',silber='eisen',klinge='eisen',gold='gold',schwertgold='gold',mantelgold='gold',pelz='haar',pelzhell='haar',umhang='stoff',tuch='stoff',guertel='leder',griff='leder')
DICHTE=dict(dunkel=.4,klinge=.75,rune=.7,umhang=.6,mantelgold=.5,griff=.6,glut=.8)
wichtig=lambda p:(p[:,1]>1.70)&(p[:,1]<2.36)&(np.abs(p[:,0])<.36)&(p[:,2]>.1)&(p[:,2]<1)
SCHATTEN=(.18,.20,.28)
