# Devourer (Zwischenboss Rune Heart): der Nichtswurm, der Türme frisst. Dreiteiliges Sternenmaul mit Zahnkränzen und glühendem Schlund, Haut wie ein Sternenhimmel, Kristallkamm, verschluckte Turmreste im Rücken
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a)
s=T('haut','#5b35a0',.0145,17000,False,.40,src='#4a2a7a',tau=.035); pl=T('platten','#33205f',.0135,11000,False,.42,src='#2c1850',tau=.03); b=T('bauch','#a869dc',.0140,5000,False,.48,src='#8a4ac8',tau=.03)
# ---------- Leib ----------
ZB=[-.646*i for i in range(11)]; RB=[.540,.520,.495,.465,.430,.392,.352,.312,.268,.220,.160]
for i in range(11):
    a=ZB[i]+.10; e=ZB[i]-.70 if i<10 else -7.30; r0=RB[i]; r1=RB[i+1] if i<10 else .012; bo='b%d'%i; c=lambda r,z_:(0,r+.010,z_)
    s.add(tube([c(r0*.94,a),c((r0+r1)*.5*1.02,(a+e)/2),c(r1*.94,e)],[r0*.94,(r0+r1)*.5*1.02,r1*.94],6),bo,.05 if i else 0)
    zm=ZB[i]-.26; r=r0*.6+r1*.4 # Rückenschild mit hochgezogenem Hinterrand
    for k in range(5): a_=(k-2)*.52; o=V(np.sin(a_),np.cos(a_),0); q=V(0,r+.01,zm)+o*r*.93; pl.add(tube([tuple(q+V(0,0,.24)),tuple(q+o*.045+V(0,0,.02)),tuple(q+o*(.105-.02*abs(k-2))+V(0,0,-.26))],[r*.20,r*.27,r*.10],7,(tuple(o),.34)),bo,.02)
    for k in range(2): zz=ZB[i]-.02-.30*k; rr=r0+(r1-r0)*(.1+.45*k); b.add(tube([(np.sin(a_)*(rr+.005),rr+.012-np.cos(a_)*(rr+.005),zz-.10*abs(np.sin(a_))) for a_ in np.linspace(-.85,.85,9)],[.016,.045,.062,.070,.072,.070,.062,.045,.016],16),bo,.02)
# Kristallkamm
kx=T('kristall','#58eaff',.0095,5200,False,.06,.1,.6,src='#5af0ff')
def kristall(q,o,L,w): # sechsseitiger Kristall mit Spitze
    q=V(*q); o=nz(V(*o)); a=nz(np.cross(o,V(1,0,.01))); b_=np.cross(o,a)
    def f(p):
        d=p-q; u=d@o; r=np.full(u.shape,-9.,F)
        for i in range(6): t=i*pi/3; r=np.maximum(r,d@(a*np.cos(t)+b_*np.sin(t)))
        return np.maximum(np.maximum(r-w,(r-(L-u)*w/(L*.38))*.8),-u-.05)
    return custom(f,tuple(q+o*L*.45),L*.62+w)
for i in range(11):
    r=RB[i]*.6+(RB[i+1] if i<10 else .03)*.4; z_=ZB[i]-.24; L=.56-.036*i; kx.add(kristall((0,2*r-.03,z_),(0,1,-.55),L,.085-.005*i),'b%d'%i,0)
    if i<8: kx.add(kristall((.11,2*r-.05,z_+.10),(.45,1,-.25),L*.55,.055-.004*i),'b%d'%i,0).add(kristall((-.10,2*r-.05,z_-.08),(-.50,1,-.55),L*.62,.056-.004*i),'b%d'%i,0)
# Schwanzklinge
pl.add(tube([(0,.24,-7.02),(0,.30,-7.20),(0,.46,-7.42)],[.110,.16,.008],9,((1,0,0),.28)),'b10',.03)
# ---------- Hals ----------
s.add(tube([(0,.540,-.04),(0,.700,.260),(0,1.120,.420)],[.545,.530,.470],12),'hip',.08).add(tube([(0,.980,.390),(0,1.330,.430),(0,1.640,.400)],[.480,.435,.400],9),'n1',.08).add(tube([(0,1.560,.410),(0,1.900,.380),(0,2.260,.400)],[.405,.400,.430],9),'n2',.08)
YN=[.34,.55,.76,.97,1.18,1.39,1.60,1.81]
for i,y in enumerate(YN):
    zc=np.interp(y,[.34,.70,1.12,1.64,2.0],[.02,.26,.42,.40,.38]); r=np.interp(y,[.34,.70,1.12,1.64,2.0],[.545,.530,.468,.402,.405]); bo='hip' if y<.90 else 'n1' if y<1.50 else 'n2'; k_=np.interp(y,[.34,.8,1.2],[.55,.25,0])
    b.add(tube([(np.sin(a_)*(r+.004),y-k_*.28*np.cos(a_)+.05*abs(np.sin(a_)),zc+np.cos(a_)*(r+.004)) for a_ in np.linspace(-.85,.85,9)],[.020,.055,.076,.086,.088,.086,.076,.055,.020],16),bo,.02)
    for k in range(5): a_=pi+(k-2)*.50; o=V(np.sin(a_),.0,np.cos(a_)); q=V(0,y,zc)+o*r*.96; pl.add(tube([tuple(q+V(0,.14,0)),tuple(q+o*.055),tuple(q+o*.115-V(0,.17,0))],[r*.20,r*.25,r*.08],7,(tuple(o),.34)),bo,.02)
    if i%2: kx.add(kristall((0,y,zc-r+.02),(0,.35,-1),.42,.075),bo,0).add(kristall((.14,y-.05,zc-r+.06),(.5,.35,-1),.26,.050),bo,0)
# ---------- Kopf: Maul zeigt nach vorn-unten offen, drei Kiefer ----------
HP=V(0,2.370,.520); AX=nz(V(0,-.10,1)); e1=V(1,0,0); e2=np.cross(AX,e1); e2=e2 if e2[1]>0 else -e2; hp=lambda a,r,t:HP+AX*t+(e1*np.sin(a)+e2*np.cos(a))*r
s.add(ell(tuple(HP-AX*.10),(.530,.500,.420)),'head').add(ell(tuple(HP+AX*.12),(.500,.475,.330)),'head',.05); s.cut(ell(tuple(HP+AX*.52),(.400,.380,.460)),.05)
mu=T('schlund','#4c0f5c',.0120,2600,False,.35,0,.10,src='#140820'); mu.add(ell(tuple(HP+AX*.02),(.390,.370,.200)),'head',0)
gl=T('glut','#ff4fd0',.0100,3600,False,.15,0,1,src='#ff5ad8'); gl.add(ell(tuple(HP+AX*.190),(.190,.185,.080)),'head',0)
for r,t,n in ((.250,.250,1),(.330,.330,1)): mu.add(tube([tuple(hp(a,r,t)) for a in np.linspace(0,2*pi,33)],[.060]*33,50),'head',.02)
for i in range(3): # Kieferblätter: oben zwei, unten eines (am Kieferknochen)
    a=(1.05,-1.05,pi)[i]; bo='jaw' if i==2 else 'head'; g=1.0
    s.add(tube([tuple(hp(a,.380,.020)),tuple(hp(a,.540,.300)),tuple(hp(a,.560,.560)),tuple(hp(a,.400,.800))],[.215,.190,.140,.050],14),bo,.07 if i<2 else .0)
    mu.add(tube([tuple(hp(a,.300,.120)),tuple(hp(a,.435,.320)),tuple(hp(a,.460,.540)),tuple(hp(a,.360,.740))],[.150,.140,.100,.030],11),bo,0)
    for t_,L in ((.10,.20),(.32,.22),(.54,.16)): q=hp(a,np.interp(t_,[.02,.3,.56],[.570,.710,.685]),t_); o=e1*np.sin(a)+e2*np.cos(a); pl.add(tube([tuple(q-o*.06+AX*.07),tuple(q+o*.03),tuple(q+o*L*.6-AX*L*.9)],[.095,.080,.006],8),bo,.03)
z=T('zahn','#fff0e0',.0085,9500,False,.18,src='#fff0ff')
for i in range(3):
    a0=(1.05,-1.05,pi)[i]; bo='jaw' if i==2 else 'head'
    for sd in (1,-1):
        for t,da,L in ((.340,.40,.16),(.470,.32,.20),(.610,.22,.18)): q=hp(a0+sd*da,.500-.10*(t>.55),t); c=HP+AX*(t+.02); o=nz(c-q); z.add(tube([tuple(q-o*.03),tuple(q+o*L*.55+AX*.03),tuple(q+o*L+AX*.01)],[.048,.036,.004],7),bo,0)
    q=hp(a0,.400,.780); o=nz(HP+AX*.90-q); z.add(tube([tuple(q-AX*.04),tuple(q+AX*.06+o*.04),tuple(q+AX*.10+o*.20)],[.062,.046,.005],7),bo,0)
for r,t,n,L,w in ((.335,.335,15,.125,.034),(.250,.255,11,.095,.027)):
    for i in range(n): a=i*2*pi/n; q=hp(a,r-.02,t); o=nz(HP+AX*(t+.10)-q); z.add(tube([tuple(q-o*.02),tuple(q+o*L*.6),tuple(q+o*L)],[w,w*.7,.004],6),'head',0)
# Augen: vier, zornig
E1=[V(.300,2.800,.700),V(.545,2.560,.640)]; au=T('augen','#a8fbff',.0070,2200,False,.06,0,.8,src='#5af0ff'); pu=T('pupille','#160a2c',.0060,700,False,.1,src='#140820')
for j,e in enumerate(E1):
    r=(.115,.085)[j]
    for sd in (1,-1):
        c=e*V(sd,1,1); o=nz(V(sd*(.22,.60)[j],(.35,.20)[j],1)); s.add(ell(tuple(c-o*.05),(r*1.45,)*3),'head',.04).cut(ell(tuple(c+o*.05),(r*1.10,r*.95,r*1.10)),.014).add(lid(c,r,1,.004,tuple(V(-.55*sd,1,.0)),.022),'head',.007).add(lid(c,r,0,r*.50,None,.020),'head',.009); au.add(ell(tuple(c),r),'head'); pu.add(ell(tuple(c+V(0,-.012,0)+o*(r-.008)),(r*.17,r*.58,r*.20)),'head',0)
# Hörnerkranz
ho=T('horn','#ead2f4',.0110,4200,False,.35,src='#8a4ac8')
for a,L,r0 in ((.42,.62,.095),(-.42,.62,.095),(1.55,.56,.085),(-1.55,.56,.085),(2.35,.40,.070),(-2.35,.40,.070)): d=e1*np.sin(a)+e2*np.cos(a); q=hp(a,.440,-.10); ho.add(tube([tuple(q),tuple(q+d*L*.40-AX*L*.25),tuple(q+d*L*.70-AX*L*.62),tuple(q+d*L*.72-AX*L*1.05)],[r0,r0*.85,r0*.55,.006],14,None,.12,7),'head',0)
ho.add(tube([tuple(hp(0,.480,.10)),tuple(hp(0,.620,.16)),tuple(hp(0,.720,.32))],[.070,.055,.006],8),'head',0)
# ---------- verschluckter Turm im Rücken ----------
st=T('stein','#8e93b8',.0110,3000,False,.75,src='#8a90b0',tau=.02); da=T('dach','#e0564a',.0110,900,False,.6,src='#d85040'); ge=T('fenster','#ffd76a',.0085,400,False,.2,0,.9,src='#ffd76a')
RT=rot(-.42,0,.38); TP=V(.20,.900,-1.560); tw=lambda x,y,z_:tuple(TP+RT@V(x,y,z_)); st.add(cap(tw(0,-.15,0),tw(0,.36,0),.170,.160),'b2').add(zyl(tw(0,.400,0),tuple(RT@V(0,1,0)),.205,.205,.050),'b2',.01)
for k in range(3):
    for i in range(6): a=i*pi/3+k*.5; st.groove(ell(tw(np.sin(a)*.172,.02+.13*k,np.cos(a)*.172),(.012,.050,.012),RT),.014,.010)
    st.groove(reif(tw(0,.085+.13*k,0),tuple(RT@V(0,1,0)),.170,.001),.014,.010)
da.add(custom(lambda p:(lambda q:smax(np.hypot(q[...,0],q[...,2])-.255*(1-(q[...,1]-.43)/.44),.43-q[...,1],.02)*.8)((p-TP)@RT),tw(0,.62,0),.40),'b2')
for a in (.3,-.9,2.2): ge.add(ell(tw(np.sin(a)*.158,.210,np.cos(a)*.158),(.040,.062,.040),RT),'b2',0)
# Sternsprenkel (echte kleine Lichter)
for i in range(70):
    k=i%11; r=RB[k]*.97; a=.95+.5*np.sin(i*2.7); sd=(-1)**i; zz=ZB[k]-.05-.60*((i*.37)%1); rr=np.interp(-zz,[-z for z in ZB]+[7.3],RB+[.02]); q,_=s.auf((sd*np.sin(a+.35)*rr*1.05,rr+np.cos(a+.35)*rr*1.05,zz),.0); g=.010+.012*((i*.61)%1); kx.add(ell(tuple(q),(g,g,g)),'b%d'%min(10,int(max(0,-zz+.05)//.646)),0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('haut','platten'):
        c=lay(c,(1-q)*.3,(.62,.55,.90)); nb=np.clip(np.sin(x*5+z_*3.1+y*2)*np.sin(z_*2.3-y*4+1)*1.6-.2,0,1)*(.55 if n=='haut' else .30); c=c*(1-nb)+np.array([.76,.28,.72])*nb; nb=np.clip(np.sin(x*4-z_*2.7+2)*np.sin(z_*3.7+y*3)*1.6-.3,0,1)*(.45 if n=='haut' else .25); c=c*(1-nb)+np.array([.16,.38,.84])*nb
        h_=np.sin(p[:,0:1]*71+z_*13)*np.sin(z_*67+y*11)*np.sin(y*61+p[:,0:1]*17); c=c+np.clip((h_-.80)*6,0,1)*np.array([.7,.8,.9])
        if n=='platten': c=lay(c,np.clip((q-.6)*2,0,1)*.3,(1.4,1.35,1.5))
    elif n=='schlund': c=lay(c,np.clip(1-ln(p-np.array(HP,float))[:,None]/.55,0,1)*.9,(2.2,1.6,2.0))
    elif n=='horn': c=lay(c,np.clip(1-ln(p-np.array(HP,float))[:,None]/.72,0,1)*1.2,(.36,.24,.60))
    elif n=='kristall': f=(np.sin((p@np.array([7.,11.,5.]))[:,None])*.5+.5)*.3; c=lay(c,f,(1.6,1.1,1.0)); c=lay(c,(1-q)*.35,(.75,.60,1.05))
    elif n=='bauch': c=lay(c,(1-q)*.3,(.72,.62,.85))
    return c
OFFEN={'haut','platten','bauch'}
STOFF=dict(haut='schuppen',platten='schuppen',bauch='haut',kristall='glut',schlund='haut',glut='glut',zahn='horn',augen='glut',pupille='glatt',horn='horn',stein='stein',dach='stein',fenster='glut')
DICHTE=dict(schlund=.7)
wichtig=lambda p:(p[:,1]>1.85)&(p[:,1]<2.95)&(p[:,2]>.55)
SCHATTEN=(.12,.06,.28)
