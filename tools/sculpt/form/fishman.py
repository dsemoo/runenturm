# Fishman (Gegner): Anglerfisch-Krieger. Riesenmaul voller Nadelzähne, Laternen-Angel auf der Stirn, Flossenohren, Muschelschulter, Dreizack
from mob import *
S,T=neu(); EB=(.538,.697,0); H=(.749,.546,0); U,N=arm(EB,H); SH=(.300,.850,0)
E=V(.165,1.330,.170); ER=.070
s=T('schuppen','#1f9aa0',.0078,8200,True,.32,src='#3fa8a0',tau=.035)
s.add(ell((0,1.240,.020),(.275,.240,.265)),'head').add(ell((0,1.090,.120),(.265,.120,.245)),'head',.05).add(ell(tuple(E-V(.01,.0,.03)),(.088,.088,.085)),'head',.03)
s.cut(ell((0,1.130,.330),(.205,.088,.215)),.02) # offenes Maul
s.add(tube([(0,1.215,.315),(.120,1.205,.290),(.225,1.150,.170)],[.036,.040,.026],9),'head',.02).add(tube([(0,1.035,.370),(.125,1.045,.325),(.235,1.100,.175)],[.040,.044,.030],9),'head',.02)
auge(s,T,E,ER,.014,(-.50,1,0),.050,'#fff6c0')
s.add(ell((0,.700,.010),(.235,.260,.205)),'body',.06).add(ell(SH,(.110,.100,.105)),'arm*',.05).add(cap(SH,EB,.088,.066),'arm*',.05).add(cap(EB,tuple(V(*H)-U*.06),.066,.076),'fore*',.03)
faust(s,None,H,U,N,.62)
s.add(cap((.125,.430,0),(.157,.221,.01),.100,.072),'leg*',.05).add(cap((.157,.221,.01),(.165,.070,.0),.070,.058),'shin*',.03)
mu=T('rachen','#a81e4a',.0080,800,True,.4,src='#2a1016'); mu.add(ell((0,1.130,.190),(.190,.088,.150)),'head'); mu.add(tube([(0,1.075,.220),(0,1.095,.320),(0,1.085,.385)],[.080,.066,.040],7,((0,1,0),.5)),'head',.01)
z=T('zahn','#f4f6d8',.0055,2000,True,.22,src='#f0f4e0')
for a,L,o in ((.10,.110,-1),(.36,.080,-1),(.62,.100,-1),(.90,.070,-1),(1.15,.060,-1),(.0,.075,1),(.24,.125,1),(.50,.085,1),(.78,.110,1),(1.06,.065,1)):
    R1=.262 if o<0 else .292; q=V(np.sin(a)*R1*.92,(1.190 if o<0 else 1.062)+.0*a+(.045*np.sin(a)**2 if o>0 else -.030*np.sin(a)**2),.065+np.cos(a)*R1); z.add(tube([tuple(q+V(0,-o*.015,0)),tuple(q+V(np.sin(a)*.010,o*L*.55,np.cos(a)*.016)),tuple(q+V(0,o*L,0))],[.0165,.012,.002],6),'head',0)
# ---------- Laterne ----------
al=T('angel','#12606e',.0062,800,False,.4,src='#2a7a78'); al.add(tube([(0,1.440,.060),(.010,1.640,.110),(.020,1.740,.280),(.015,1.680,.430),(.010,1.610,.460)],[.036,.026,.021,.016,.014],18),'head',0)
gl=T('glut','#ffe65a',.0060,1100,False,.1,0,1.,src='#ffd84a'); gl.add(ell((.010,1.560,.465),(.062,.068,.062)),'head',0)
al.add(tube([(.010,1.625,.460),(.060,1.590,.455),(.070,1.535,.460)],[.013,.011,.003],6),'head',.006).add(tube([(.010,1.625,.460),(-.045,1.595,.480),(-.055,1.540,.485)],[.013,.011,.003],6),'head',.006).add(tube([(.010,1.625,.460),(.010,1.600,.520),(.010,1.550,.535)],[.013,.011,.003],6),'head',.006)
# ---------- Flossen ----------
fl=T('flosse','#ff8a3a',.0078,7200,True,.45,src='#ff8a4a',tau=.04); gr=T('graete','#c2402e',.0068,3600,True,.45,src='#c85a2a')
def faecher(B,A,L,bo,ax,t=.0095): # B: Wurzel, A: Strahlrichtungen, L: Längen; ax: Flächennormale
    B=V(*B); A=[nz(a) for a in A]; ax=nz(ax); u=nz(A[0]-ax*(A[0]@ax)); v=np.cross(ax,u); P=[(0,0)]
    for i,(a,l) in enumerate(zip(A,L)):
        P.append((float(a@u)*l,float(a@v)*l))
        if i<len(A)-1: m=(a*l+A[i+1]*L[i+1])*.5*.80; P.append((float(m@u),float(m@v)))
    fl.add(custom(lambda p:(lambda q:smax(poly2(q@u,q@v,P),np.abs(q@ax)-t,.006))(p-B),tuple(B+sum(a*l for a,l in zip(A,L))/len(A)*.5),max(L)*.75+.05),bo,0)
    for a,l in zip(A,L): gr.add(tube([tuple(B),tuple(B+a*l*.55),tuple(B+a*l*1.03)],[.019,.014,.003],6),bo,.006)
faecher((.235,1.230,-.020),[(1,.85,-.45),(1,.38,-.40),(1,-.05,-.40),(.9,-.50,-.35)],[.300,.330,.280,.200],'head',(.35,0,1))
fl.sym=gr.sym=True
faecher((0,1.430,-.010),[(0,1,.45),(0,1,-.10),(0,.75,-.70),(0,.28,-1)],[.180,.270,.290,.230],'head',(1,0,0),.0105)
faecher((0,.800,-.180),[(0,.75,-1),(0,.1,-1),(0,-.55,-1)],[.240,.270,.210],'body',(1,0,0),.0105)
faecher((.590,.665,.010),[(.35,1,-.5),(.65,.8,-1),(.8,.3,-1.2)],[.170,.200,.150],'fore*',(.8,-.5,0))
faecher((.165,.060,-.010),[(.55,-.22,1),(.15,-.20,1),(-.25,-.20,.95)],[.240,.275,.230],'shin*',(0,1,.2),.0140)
s.add(ell((.170,.060,.040),(.070,.050,.085)),'shin*',.03)
s.add(tube([(0,.460,-.130),(0,.360,-.330),(0,.300,-.470)],[.125,.080,.045],8),'hip',.05); faecher((0,.315,-.430),[(0,.95,-.7),(0,.25,-1),(0,-.55,-.8)],[.230,.190,.170],'hip',(1,0,0),.0105)
ba=T('bauch','#d8f4c8',.0080,2200,True,.38,src='#bff0d8',tau=.035); ba.add(ell((0,.690,.075),(.178,.225,.165)),'body')
for y_ in (.56,.63,.70,.77): ba.groove(custom(lambda p,y_=y_:np.abs(p[...,1]-y_-.1*np.abs(p[...,0])),(0,y_,.1),.22),.007,.009)
# ---------- Muschelschulter, Gurt, Schurz ----------
mu2=T('muschel','#ffd0c0',.0072,1700,False,.35,src='#ffe0d0'); sp=nz((-.72,.68,.05)); C=V(-.330,.905,0)
mu2.add(custom(lambda p:(lambda q:(lambda y,a,l:smax(np.abs(np.sqrt((l/(1+.05*np.cos(a*11)))**2+(y*1.15)**2)-.150)-.0135,.012-y,.008)*.85)(q@sp,np.arctan2(q@nz(np.cross(sp,V(0,0,1))),q[...,2]),ln(q-(q@sp)[...,None]*sp)))(p-C),tuple(C),.19),'armR',0)
le=T('tau','#c89a5a',.0070,2000,False,.8,src='#4a2c1a'); le.add(tube([(-.230,.930,.110),(-.050,.780,.225),(.140,.600,.205),(.215,.500,.100)],[.024]*4,20,None,.18,4,(1,0,0),26),'body',0)
for yy in (.465,.505): le.add(tube([(np.sin(a)*.235,yy,.010+np.cos(a)*.205) for a in np.linspace(0,2*pi,29)],[.0225]*29,40,None,.16,4,(0,1,0),60),'hip',0)
st=T('seestern','#ff5a6a',.0064,700,False,.5,src='#ff4a6a'); Q=V(0,.485,.235)
for i in range(5): a=i*2*pi/5; d=V(np.sin(a),np.cos(a),0); st.add(tube([tuple(Q),tuple(Q+d*.050),tuple(Q+d*.090)],[.032,.022,.007],5,((0,0,1),.6)),'hip',.014)
ag=T('alge','#3fa04a',.0078,1700,True,.55,src='#2f7a86')
for i in range(6): a=i*.60+.12; d=V(np.sin(a),0,np.cos(a)); ag.add(tube([(d[0]*.232,.480,.010+d[2]*.205),(d[0]*.262,.390,.010+d[2]*.235),(d[0]*.258,.290,.010+d[2]*.230),(d[0]*.285,.225+.03*(i%2),.010+d[2]*.255)],[.040,.052,.046,.006],10,(tuple(d),.28)),'hip',0)
# ---------- Dreizack ----------
w,u_,n_=waffe(H,U,N); hz=T('stab','#e0c890',.0068,1500,False,.5,src='#c8a86a'); hz.add(tube([w(0,0,-.44),w(.008,.008,0),w(-.006,-.006,.4),w(0,0,.74)],[.026,.024,.024,.027],14,None,.12,4,(1,0,0),14),'wep',0)
go=T('gold','#f0b23a',.0066,3000,False,.24,1,src='#e8d8a0'); go.add(ell(w(0,0,-.45),(.040,.040,.046)),'wep',0).add(reif(w(0,0,.72),V(0,0,1),.030,.016),'wep',0).add(tube([w(0,-.130,.900),w(0,-.120,.810),w(0,0,.765),w(0,.120,.810),w(0,.130,.900)],[.024,.027,.032,.027,.024],15),'wep',0)
for x,z1 in ((-.130,1.090),(0,1.190),(.130,1.090)): go.add(tube([w(0,x,.78 if x==0 else .88),w(0,x,z1-.10)],[.024,.022],4),'wep',.008).add(klinge(w,[(x-.050,z1-.110),(x,z1-.075),(x+.050,z1-.110),(x,z1+.030)],.016,u_,n_,1.),'wep',.004)
go.add(custom(lambda p:(lambda q:np.sqrt((np.hypot(q@u_,q[...,2])-.030)**2+(q@n_)**2)-.011)(p-V(*w(.03,0,.79))),w(.03,0,.79),.05),'wep',0); gl.add(ell(w(.030,0,.790),(.022,.022,.022)),'wep',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='schuppen':
        c=lay(c,(1-q)*.35,(.62,.68,.95)); c=lay(c,q*.25,(.78,.82,1.0)); c=lay(c,blob(p,(0,1.05,.24),(.28,.07,.2))*.6,(2.2,1.35,1.15)); c=lay(c,blob(p,tuple(E),(.11,.10,.11))*.4,(.55,.5,.72))
        r_=np.floor(y/.050); k=np.abs(((np.arctan2(p[:,:1],z_)*6+r_*.5)%1)-.5)*2; c=lay(c,np.clip(1-((y/.050)%1)*1.5-.35*k,0,1)*.35*(y<1.02),(.55,.62,.85)); c=lay(c,((x-.19)**2+(y-1.38)**2+(z_+.10)**2<.006)*.6,(.5,.75,.9))
    elif n=='flosse': c=lay(c,np.clip(np.sin(ln(p)[:,None]*60)*.5+.1,0,1)*.25,(1.05,.62,.45)); c=lay(c,(1-q)*.15,(.8,.5,.5))
    elif n=='bauch': c=lay(c,(1-q)*.3,(.75,.85,.85))
    elif n=='muschel': a=np.arctan2((p-C)@nz(np.cross(sp,V(0,0,1))),p[:,2]-C[2])[:,None]; c=lay(c,np.clip(-np.cos(a*11),0,1)*.6,(.95,.55,.62))
    elif n=='alge': c=lay(c,np.clip((.34-y)/.12,0,1)*.4,(1.3,1.35,.8))
    return c
auge=lambda p:augen(p,E,ER,'#ffb81e',(-.06,-.10,1),.24,'#fff6c0')
OFFEN={'flosse','rachen'}
STOFF=dict(schuppen='schuppen',rachen='haut',zahn='horn',angel='haut',glut='glut',flosse='haut',graete='horn',bauch='haut',muschel='horn',tau='stoff',seestern='haut',alge='haut',stab='holz',gold='gold')
DICHTE=dict(auge=1.5,glut=.6)
wichtig=lambda p:(p[:,1]>1.00)&(p[:,1]<1.45)&(np.abs(p[:,0])<.28)&(p[:,2]>.08)&(p[:,2]<1)
SCHATTEN=(.10,.14,.30)
