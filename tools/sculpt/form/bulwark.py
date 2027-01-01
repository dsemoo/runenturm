# Bulwark, die Schildkröte mit Axt und Schild. Schild und Axt liegen 4 m davor
from form import *
S={}
def T(n,*a,**k): S[n]=Ton(n,*a,**k); return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); AR=rot(0,0,-.625); HG=(.822,.539,0)
E=V(.116,1.338,.272); ER=.078
# ---------- Haut ----------
s=T('haut','#4fbf7c',.0066,7600,True,.5,tau=.028); s.src='#5cc48a'
s.add(ell((0,.70,-.02),(.355,.36,.27)),'body').add(ell((0,.40,.0),(.300,.150,.245)),'hip',.08).add(cap((0,.93,-.03),(.30,.90,-.02),.140,.125),'body',.08)
s.add(ell((.375,.880,0),(.170,.155,.160),rot(0,0,-.6)),'arm*',.05).add(cap((.36,.87,0),(.588,.707,0),.125,.108),'arm*',.05).add(ell((.480,.810,.045),(.105,.090,.090),AR),'arm*',.03)
s.add(cap((.588,.707,0),(.765,.580,0),.115,.098),'fore*',.05).add(ell((.655,.672,.012),(.120,.112,.118),AR),'fore*',.04)
kr=T('kralle','#fff0d0',.0045,900,True,.35); faust(s,kr,HG,U,N,.80)
s.add(cap((.187,.38,0),(.212,.20,0),.150,.128),'leg*',.05).add(cap((.215,.189,0),(.232,.08,.0),.128,.118),'shin*',.05).add(ell((.232,.055,.075),(.125,.068,.165),rot(.08,.12,0)),'shin*',.04) # Säulenbeine
for x,z,r in ((.160,.232,.052),(.243,.246,.054),(.322,.210,.046)): s.add(ell((x,r*.9,z),(r,r*.92,r*1.2)),'shin*',.018); kr.add(tube([(x,r*1.05,z+r*.85),(x*1.01,r*1.0,z+r*1.75),(x*1.015,r*.45,z+r*2.25)],[r*.52,r*.42,.004],7),'shin*',0)
s.add(tube([(0,.34,-.20),(0,.27,-.34),(0,.27,-.45)],[.085,.055,.008],8),'hip',.04)
s.add(cap((0,.96,.0),(0,1.17,.085),.165,.150),'body',.06) # faltiger Hals
# Kopf: flacher Schädel, breite Schnauze, schwere Lider
s.add(ell((0,1.330,.105),(.250,.215,.245)),'head',.05).add(ell((0,1.262,.275),(.205,.108,.185)),'head',.06).add(ell((.160,1.225,.190),(.110,.085,.130)),'head',.04)
s.add(tube([(.020,1.398,.345),(.090,1.405,.352),(.165,1.440,.300),(.225,1.452,.200)],[.034,.046,.046,.026],10),'head',.026) # Brauenwulst
s.cut(ell(tuple(E+V(.004,-.004,.052)),(.090,.078,.066)),.026).add(lid(E,ER,1,.020,(-.26,1,-.02)),'head',.010).add(lid(E,ER,0,.040),'head',.014)
s.add(tube([(.050,1.268,.400),(.115,1.262,.385),(.180,1.285,.310)],[.012,.021,.012],8),'head',.028)
s.cut(ell((.040,1.292,.448),(.015,.012,.020)),.012).groove(tube([(.10,1.245,.445),(.150,1.215,.400),(.212,1.205,.300)],[.001]*3,8),.007,.012)
for y,z in ((1.055,.225),(1.100,.255)): s.groove(tube([(0,y-.02,z),(.10,y,z-.05),(.165,y+.03,z-.17)],[.001]*3,8),.009,.012)
for c,r in (((.245,1.300,.055),.036),((.255,1.235,.075),.030),((.228,1.180,.110),.026),((.505,.905,.07),.026),((.460,.965,.02),.030)): s.add(ell(c,(r,r,r)),'head' if c[1]>1.1 else 'arm*',.012) # Schuppenhöcker
# ---------- Schnabel, Kiefer, Bauchpanzer ----------
def M(y,z,r,fl=None): return tube([(0,1.186+y,.466+z),(.080,1.194+y,.448+z),(.155,1.206+y,.385+z),(.212,1.236+y,.280+z)],r,16,fl)
b=T('schnabel','#f0b04a',.0050,1500,True,.30)
# Oberschnabel als geschlossene Kappe über der Schnauze, vorn zum Haken gezogen; Unterschnabel greift darunter
def kappe(p): q=p.copy(); q[...,0]=np.abs(q[...,0]); d=ell((0,1.262,.275),(.217,.120,.212))[0](p); ob=p[...,1]-(1.268-.36*q[...,0]**1.5+.10*np.exp(-(q[...,0]/.060)**2)*0+.030*np.exp(-(q[...,0]/.05)**2)); un=(1.187+.95*q[...,0]**2)-p[...,1]; return smax(smax(d,ob,.016),smax(un,.235-p[...,2],.01),.012)
b.add(custom(kappe,(0,1.235,.36),.27),'head',.0).add(tube([(0,1.285,.448),(0,1.240,.478),(0,1.195,.488),(0,1.160,.478)],[.018,.036,.032,.008],10),'head',.050)
def unten(p): q=np.abs(p[...,0]); d=ell((0,1.170,.262),(.186,.085,.198))[0](p); return smax(smax(d,p[...,1]-(1.166+.95*q**2),.014),.235-p[...,2],.01)
b.add(custom(unten,(0,1.15,.34),.25),'head',0)
T('mund','#2a5a40',.007,300,True,.5).add(M(-.008,-.050,[.036,.036,.030,.010]),'head')
c=T('bauch','#ffe2a0',.0060,3000,True,.42)
c.add(ell((0,1.150,.215),(.175,.070,.190)),'head',.02)
c.add(ell((0,.705,.115),(.268,.315,.248)),'body',0)
for y in (.905,.790,.665,.540): c.groove(tube([(0,y-.022,.36),(.13,y-.012,.32),(.27,y+.02,.17)],[.001]*3,9),.020,.0135)
c.groove(tube([(0,.98,.30),(0,.70,.37),(0,.46,.29)],[.001]*3,9),.016,.0125)
T('auge','#ffffff',.0026,700,True,.08).add(ell(tuple(E),ER),'head')
# ---------- Panzer ----------
PC=(0,.725,-.215); PR=(.475,.520,.400); PX=rot(-.12); pb=ell(PC,PR,PX)[0]
saat=[(0,.725,-.62),(0,1.030,-.545),(0,.420,-.500),(.265,.895,-.525),(.265,.560,-.505),(.215,1.150,-.375),(.215,.300,-.350),(.430,.735,-.355),(.375,1.010,-.300),(.375,.440,-.280)]; saat+=[(-x,y,z) for x,y,z in saat if x]
halb=lambda p,z0:(p[...,2]+(p[...,1]-.725)*.12)-z0
pz=T('panzer','#2f6fc8',.0072,1200,True,.45); pz.add(custom(lambda p:smax(pb(p),halb(p,-.13),.03),PC,.56),'body',0)
pl=T('platte','#4f9af0',.0066,3400,True,.34); g_=platten(saat,pb,.030); pl.add(custom(lambda p:smax(g_(p),halb(p,-.165),.02),PC,.60),'body',0)
rd=T('rand','#ffe2a0',.0066,1700,True,.42) # Panzerrand mit Kerben
def rand(p): q=(p-V(*PC))@PX; l=np.sqrt((q[...,0]/PR[0])**2+(q[...,1]/PR[1])**2); a=np.arctan2(q[...,0]*1.1,q[...,1]); d=(l-1.0)*.49; z=q[...,2]-.075; return np.sqrt((np.abs(d)/1.25)**2+z*z)-.050+.010*np.abs(np.cos(a*9))**8
rd.add(custom(rand,(0,.725,-.14),.62),'body',0)
st=T('stachel','#ffc23a',.0052,1100,True,.26,1)
for x,y,z in saat[:5]: o=V(x,y,z)-V(0,.725,-.12); o=o/ln(o); q=V(x,y,z)+o*.012; st.add(tube([tuple(q-o*.02),tuple(q+o*.055),tuple(q+o*.125+V(0,.02,0))],[.050,.034,.004],7),'body',0).add(reif(tuple(q+o*.004),o,.050,.012),'body',.004)
# ---------- Helm ----------
hm=T('helm','#a9b9d2',.0056,2400,True,.32,1); hm.src='#c4d2e4'
HC=(0,1.352,.085); HX=V(0,.975,-.225); HX/=ln(HX)
hm.add(schale(HC,(.288,.272,.292),.016,HX,.082),'head',0).add(tube([(0,1.442,.385),(0,1.390,.418),(0,1.325,.432)],[.038,.032,.024],8,((0,.2,1),.5)),'head',.012)
for a in (.62,1.25,1.95,2.6): hm.groove(tube([(np.sin(a)*.29,1.44,.085+np.cos(a)*.29),(np.sin(a)*.20,1.565,.07+np.cos(a)*.20),(0,1.632,.03)],[.001]*3,9),.006,.012)
gd=T('gold','#ffc23a',.0052,4600,True,.26,1)
HR=V(*HC)+HX*.082; gd.add(custom(lambda p:(lambda q:np.sqrt(((np.sqrt(q[...,0]**2+(q@V(0,.225,.975))**2)-.288)/1.0)**2+(q@HX*.72)**2)-.030)(p-HR),tuple(HR),.34),'head',0)
gd.add(tube([(0,1.462,.392),(0,1.590,.270),(0,1.642,.075),(0,1.600,-.110),(0,1.470,-.205)],[.030,.036,.038,.036,.026],14,((1,0,0),1.)),'head',.01)
for a in (.55,1.10,1.75,2.35): gd.add(ell((np.sin(a)*.316,float(HR[1])+.225*np.cos(a)*.316,float(HR[2])+.975*np.cos(a)*.316),.017),'head',.002)
gd.add(reif((.300,1.470,.075),V(.93,.36,0)/ln(V(.93,.36,0)),.070,.020),'head',0)
ho=T('horn','#fff0d0',.0058,1100,True,.34); ho.add(tube([(.270,1.458,.075),(.400,1.490,.078),(.505,1.585,.085),(.540,1.710,.100)],[.070,.062,.042,.005],12),'head',0)
for t in (.36,.42,.48): ho.groove(tube([(t,1.40+(t-.36)*.9,.0),(t+.02,1.47+(t-.36)*.9,.15),(t-.03,1.58+(t-.36)*.6,.09)],[.001]*3,8),.006,.009)
# ---------- Schal, Gürtel, Schurz ----------
sc=T('schal','#e0342c',.0060,3000,False,.70)
for y,r,t,k in ((.985,.205,.056,.10),(1.045,.185,.050,-.12)): ax=V(k,1,.22); ax/=ln(ax); sc.add(reif((0,y,.045),ax,r,t,.85),'body',.010)
sc.add(ell((.120,.965,.255),(.062,.052,.045)),'body',.015)
for x1,x2,y2,w in ((.135,.215,.665,.052),(.105,.115,.735,.046)): sc.add(tube([(x1,.955,.275),(x1*.6+x2*.4,.84,.375),(x2,y2,.375)],[.030,w,w*1.1],10,((.25,.1,1),.34),.06,4,(1,0,0)),'body',.008)
sc.disp=lambda p,d:.0045*np.sin(np.arctan2(p[...,0],p[...,2]-.04)*3+p[...,1]*95)*np.clip((p[...,1]-.93)*20,0,1)
gu=T('guertel','#7a3c1c',.0062,1500,True,.6); gu.add(ring(.425,.335,.318,.050,.022,.035),'hip',0)
le=T('schurz','#7a3c1c',.0062,1700,True,.66)
for a,w,y1,o in ((.78,.095,.175,.050),(1.42,.090,.165,.050)): le.add(bahn(a,w,.415,y1,o,.0,.335,.320,.035,.015),'hip',0)
tu=T('tuch','#e0342c',.0060,900,True,.7); tu.add(bahn(0,.120,.415,.075,.030,.035,.335,.330,.035,.013),'hip',0)
gd.add(box((0,.425,.372),(.095,.078,.024),.010,None,.040),'hip',0).cut(box((0,.425,.392),(.058,.044,.03),.008,None,.022),.006)
for a in (.62,.94,1.28,1.56): gd.add(ell((np.sin(a)*.385,.255,.035+np.cos(a)*.385),(.018,.018,.018)),'hip',0)
gl=T('glut','#3fd8ff',.0048,500,False,.2,0,1); gl.add(ell((0,.425,.392),(.044,.034,.018)),'hip',0).add(ell((0,1.470,.418),(.026,.036,.018)),'head',0)
# ---------- Schultern und Armschienen ----------
An=V(np.sin(.62),np.cos(.62),0); PS=V(.395,.905,0)
sp=T('schulter','#2f6fc8',.0060,1900,True,.38); sp.add(schale(PS,(.222,.212,.226),.016,An,.040),'arm*',0)
for a in (-.95,0,.95): sp.groove(tube([tuple(PS+An*.225),tuple(PS+(An*.7+(V(An[1],-An[0],0)*np.cos(a)+V(0,0,1)*np.sin(a))*.7)*.222),tuple(PS+(An*.2+(V(An[1],-An[0],0)*np.cos(a)+V(0,0,1)*np.sin(a)))*.222)],[.001]*3,9),.012,.012)
gd.add(reif(PS+An*.042,An,.226,.024,.85),'arm*',0).add(ell(tuple(PS+An*.222),(.045,.045,.045)),'arm*',.006)
for u,r,t in ((-.052,.150,.020),(.052,.134,.018)): gd.add(reif(tuple(V(.688,.636,0)+U*u),U,r,t),'fore*',0)
sp.add(mansch((.688,.636,0),U,N,.148,.134,.055,.015),'fore*',0)
# ---------- Schild ----------
C=V(.807,.55,4.07)+N*.125; lok=lambda p:((p-C)@U,(p-C)@N,p[...,2]-C[2])
def wo(u,z,n=0.): r2=(u*u+z*z)/.2116; return tuple(C+U*u+V(0,0,z)+N*(.105*(1-r2)+n))
def schild(p): u,n,z=lok(p); r=np.sqrt(u*u+z*z); return smax(np.abs(n-.105*(1-r*r/.2116))-.020,r-.445,.012)*.92
s1=T('schild','#2f6fc8',.0068,1100,False,.42); s1.add(custom(schild,tuple(C),.52),'off',0)
s2=T('schildplatte','#4f9af0',.0062,2300,False,.34); ring6=[(.285*np.cos(a),.285*np.sin(a)) for a in np.arange(6)*pi/3+.26]; q6=platten([wo(0,0)]+[wo(*q) for q in ring6],schild,.020,.011,.022)
def s2f(p): u,n,z=lok(p); r=np.sqrt(u*u+z*z); return smax(smax(q6(p),r-.405,.02),.0-n+.105*(1-r*r/.2116)-.005,.01)
s2.add(custom(s2f,tuple(C),.52),'off',0)
s3=T('schildrand','#a9b9d2',.0062,1300,False,.32,1); s3.src='#c4d2e4'; s3.add(reif(tuple(C+N*.004),N,.445,.036,.85),'off',0)
s4=T('schildgold','#ffc23a',.0055,1500,False,.26,1); s4.add(ell(wo(0,0,.015),(.090,.125,.125),rot(0,0,float(np.arctan2(N[1],N[0])))),'off',0).add(reif(wo(0,0,.016),N,.128,.020),'off',0).add(tube([wo(0,0,.08),wo(0,0,.15),wo(0,0,.20)],[.052,.030,.004],7),'off',.02)
s4.both(custom(lambda p:-(lok(p)[1]-.088),tuple(C),.5),.004) # innen glatt
for a in np.arange(6)*pi/3+.26+pi/6: s4.add(ell(wo(.442*np.cos(a),.442*np.sin(a),.030),(.030,.030,.030)),'off',0)
gr=T('griff','#7a3c1c',.0055,500,False,.65); gr.add(tube([tuple(C-N*.02+V(0,0,-.20)),tuple(C-N*.115+V(0,0,-.10)),tuple(C-N*.125+V(0,0,-.03)),tuple(C-N*.115+V(0,0,.06)),tuple(C-N*.02+V(0,0,.17))],[.026,.030,.032,.030,.026],14),'off',0) # Haltegriff in der Hand
# ---------- Axt ----------
W0=V(-.822,.539,4.02); UW=V(-.811,-.585,0); NW=V(-.585,.811,0); w3=lambda n,u,z:tuple(W0+NW*n+UW*u+V(0,0,z))
hz=T('holz','#7a4a26',.0060,800,False,.7); hz.add(tube([w3(0,0,-.34),w3(.004,.006,0),w3(0,-.004,.45),w3(0,0,1.02)],[.042,.043,.047,.052],12),'wep',0)
wi=T('wickel','#7a3c1c',.0052,900,False,.65)
for k in range(8): wi.add(reif(w3(0,0,-.20+k*.050),V(.0,.16,1)/ln(V(.0,.16,1)),.044,.021,.85),'wep',.006)
ax=T('axt','#a9b9d2',.0062,1900,False,.28,1); ax.src='#c4d2e4'
kr2=lambda a,b,ca,cb,r:np.sqrt((a-ca)**2+(b-cb)**2)-r
def blatt(p): # Bartaxt: Schneide nach vorn, unten langgezogen, zur Kante hin dünn
    q=p-W0; u=q@UW; n=q@NW; z=q[...,2]-.80; d=smax(kr2(u,z,.045,-.02,.415),-kr2(u,z,.225,.505,.300),.02); d=smax(d,-kr2(u,z,.175,-.480,.270),.02); d=smax(d,.02-u,.01); t=np.clip(.050-.105*np.clip(u,0,.5),.006,.05)-.012*np.exp(-((u-.375+.6*z*z)/.012)**2); return smax(d,np.abs(n)-t,.006)*.85
ax.add(custom(blatt,w3(0,.22,.80),.48),'wep',0).add(box(w3(0,0,.80),(.080,.072,.135),.012,rot(0,0,float(np.arctan2(UW[1],UW[0]))),.030),'wep',.012).add(tube([w3(0,-.05,.80),w3(0,-.17,.815),w3(0,-.30,.77)],[.062,.042,.004],9),'wep',.012)
ag=T('axtgold','#ffc23a',.0055,1100,False,.26,1)
for z,r in ((.655,.066),(.945,.066)): ag.add(reif(w3(0,0,z),V(0,0,1),r,.024),'wep',0)
ag.add(ell(w3(0,0,-.37),(.066,.066,.062)),'wep',0).add(reif(w3(0,0,-.315),V(0,0,1),.048,.016),'wep',0).add(tube([w3(0,0,1.0),w3(0,0,1.08),w3(0,0,1.15)],[.050,.036,.004],7),'wep',0)
ru=T('rune','#3fd8ff',.0050,700,False,.3,0,1)
for sn in (1,-1): # Schildrune: Raute mit Strich
    P=lambda a,b_:w3(sn*(.050-.105*(.17+a))*.98,.17+a,.79+b_)
    for A_,B_ in (((-.055,0),(.0,.085)),((0,.085),(.055,0)),((.055,0),(0,-.085)),((0,-.085),(-.055,0)),((0,-.13),(0,.13))): ru.add(cap(P(*A_),P(*B_),.0125),'wep',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]
    if n=='haut':
        f=np.clip(blob(p,(.80,.545,0),(.16,.16,.22))*.7+blob(p,(.24,.03,.16),(.16,.11,.2))*.7+blob(p,(0,1.47,.0),(.2,.10,.25))*.4,0,1); c=lay(c,f*.55,(.55,.72,.95)); c=lay(c,np.clip((.55-y)/.5,0,1)*.35,(.66,.74,.98)); c=lay(c,np.clip(up,0,1)*.40,(1.28,1.10,.95)); c=lay(c,np.clip(-no[:,2:3],0,1)*.25,(.70,.74,1.0))
        f=blob(p,(.185,1.235,.33),(.055,.040,.06))*.6; c=c*(1-f)+(c*.4+np.array([1.,.50,.36])*.6)*f; f=blob(p,(0,1.265,.42),(.15,.05,.09))*.5; c=lay(c,f,(1.35,1.12,.92)); c=lay(c,blob(p,(.116,1.345,.33),(.10,.075,.08))*.5,(.60,.62,.86))
        for q,r in (((.245,1.40,.03),.03),((.215,1.335,-.05),.035),((.58,.80,.09),.03),((.50,.90,.10),.022),((.28,.30,.12),.03)): c=lay(c,np.clip(blob(p,q,(r,r,r*1.6))*1.8,0,1)*.38,(.55,.70,.80)) # Tupfen
    elif n in('bauch','rand'): c=lay(c,np.clip((.72-y)/.3,0,1)*.45*(n=='bauch'),(.98,.78,.56)); c=lay(c,np.clip(-up,0,1)*.40,(.86,.66,.58)); c=lay(c,np.clip(up,0,1)*.3,(1.02,1.06,1.15))
    elif n in('platte','schildplatte','panzer','schild','schulter'): c=lay(c,np.clip(up,0,1)*.45,(1.30,1.16,1.03)); c=lay(c,np.clip(-up,0,1)*.45,(.62,.58,.92))
    elif n in('schal','tuch'): c=lay(c,np.clip(-up,0,1)*.45,(.72,.50,.75)); c=lay(c,np.clip(up,0,1)*.35,(1.08,1.7,1.3))
    elif n=='schnabel': c=lay(c,np.clip(up,0,1)*.4,(1.05,1.14,1.4)); c=lay(c,np.clip((1.18-y)/.05,0,1)*.45,(.82,.62,.50))
    elif n=='horn': c=lay(c,np.clip((1.56-y)/.12,0,1)*.5,(.80,.60,.45))
    elif n=='kralle': c=lay(c,np.full_like(y,.3),(.86,.70,.58))
    elif n in('helm','schildrand','axt'): c=lay(c,np.clip(up,0,1)*.3,(1.18,1.18,1.12)); c=lay(c,np.clip(-up,0,1)*.45,(.62,.60,.88))
    elif n in('gold','axtgold','schildgold','stachel'): c=lay(c,np.clip(up,0,1)*.4,(1.05,1.18,1.6)); c=lay(c,np.clip(-up,0,1)*.5,(.80,.50,.45))
    if n=='axt': u=((p-W0.astype(float))@UW.astype(float))[:,None]; z=p[:,2:3]-4.82; f=np.clip((u-.375+.6*z*z)/.02,0,1); c=c*(1-f*.6)+np.array([.93,.96,1.])*f*.6 # geschliffene Schneide
    return c
auge=lambda p:augen(p,E,ER,'#2f7fe0',(-.06,-.05,1))
OFFEN={'guertel','schal'}
STOFF=dict(haut='haut',schnabel='horn',kralle='horn',horn='horn',bauch='haut',panzer='haut',platte='haut',rand='horn',schal='stoff',tuch='stoff',guertel='leder',schurz='leder',wickel='leder',griff='leder',schulter='glatt',schild='haut',schildplatte='haut',helm='eisen',schildrand='eisen',axt='eisen',gold='gold',axtgold='gold',schildgold='gold',stachel='gold',holz='holz')
DICHTE=dict(auge=1.7,mund=.5,panzer=.6,schild=.6,rune=.7,holz=.7,schurz=.8)
wichtig=lambda p:(p[:,1]>1.13)&(np.abs(p[:,0])<.26)&(p[:,2]>.1)&(p[:,2]<1)
SCHATTEN=(.24,.18,.32)
