# Quill, der Rabenschütze: kräftiger Schnabel, Kehlbart, Schwungfedern an den Armen, Recurvebogen (4 m davor)
from form import *
S={}
def T(n,*a,**k): S[n]=Ton(n,*a,**k); return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); AR=rot(0,0,-.625); nz=lambda a:a/ln(a)
E=V(.122,1.412,.205); ER=.086; KC=V(0,1.352,.045)
def feder(q,o,b,L,w,d=.30): # q Ansatz, o Richtung, b Flachseite und Biegung: breit ab der Mitte, spitz, mit Kiel
    q=V(*q); o=nz(V(*o)); b=nz(V(*b)); return tube([tuple(q-o*L*.06),tuple(q+o*L*.34+b*L*.03),tuple(q+o*L*.72+b*L*.02),tuple(q+o*L-b*L*.07)],[w*.66,w,w*.62,.003],9,(tuple(b),d))
# ---------- Gefieder ----------
s=T('feder','#4a2fae',.0062,7600,True,.56,tau=.028)
s.add(ell((0,.770,.0),(.222,.270,.205)),'body').add(ell((0,.500,-.01),(.205,.150,.190)),'hip',.09).add(cap((0,.93,-.01),(0,1.17,.030),.150,.140),'body',.08).add(cap((0,.90,-.02),(.20,.895,-.01),.110,.095),'body',.07)
s.add(ell((.285,.895,0),(.118,.108,.112),rot(0,0,-.6)),'arm*',.05).add(cap((.28,.89,0),(.505,.738,0),.084,.066),'arm*',.05).add(cap((.50,.742,0),(.655,.630,0),.068,.056),'fore*',.04)
s.add(ell((.145,.395,.005),(.120,.150,.138),rot(0,0,.1)),'leg*',.05).add(cap((.150,.34,.0),(.178,.215,.0),.100,.060),'leg*',.04)
s.add(ell(tuple(KC),(.222,.212,.222)),'head',.05).add(ell((.125,1.300,.110),(.110,.100,.120)),'head',.05).add(ell((0,1.450,.13),(.120,.080,.120)),'head',.05)
s.cut(ell(tuple(E+V(.008,-.004,.056)),(.098,.086,.070)),.022)
s.add(lid(E,ER,1,.020,(-.34,1,-.04)),'head',.010).add(lid(E,ER,0,.046),'head',.012)
# Brauenfeder: läuft vom Schnabel schräg nach hinten aus
s.add(tube([(.030,1.452,.275),(.105,1.492,.285),(.195,1.545,.205),(.300,1.610,.060)],[.030,.046,.044,.004],12,((.2,1,.3),.62)),'head',.016)
# ---------- helle Brust ----------
b=T('brust','#c6b0ff',.0056,3200,True,.6)
b.add(ell((0,.760,.060),(.165,.235,.170)),'body',0)
for y,n_,w,L in ((.620,2,.052,.150),(.705,3,.054,.160),(.795,2,.056,.165),(.880,3,.054,.160)):
    for i in range(n_):
        a=(i+(0 if n_==3 else .5))*.36; o=V(np.sin(a),0,np.cos(a)); rx=np.sqrt(max(1-((y-.76)/.26)**2,.1)); b.add(feder((np.sin(a)*.178*rx,y+.055,.060+np.cos(a)*.182*rx),(o[0]*.20,-1,o[2]*.16),o,L,w,.34),'body',.004)
# ---------- dunkle Lage: Kragen, Schwingen, Stoß, Kamm ----------
d=T('dunkel','#2a1a66',.0060,5200,True,.52)
v=T('hell','#8452ff',.0060,5600,True,.48)
for j,(y,rx,rz,n_,L,w,t) in enumerate(((1.085,.175,.160,7,.225,.052,d),(1.135,.158,.145,7,.190,.047,v))): # Halskrause
    for i in range(n_):
        a=(i+.5*(1-j))*np.pi/(n_-j); o=V(np.sin(a),0,np.cos(a)); t.add(feder((o[0]*rx,y,.020+o[2]*rz),(o[0]*.72,-1,o[2]*.72),(o[0],.72,o[2]),L,w),'body',.004)
for i,(x,y,z,L) in enumerate(((.0,1.205,.215,.175),(.055,1.215,.200,.150),(.105,1.235,.170,.125))): v.add(feder((x,y,z),(x*1.2,-1,.42),(x*2,.42,1),L,.040,.36),'head',.006) # Kehlbart
def schwinge(P0,P1,n_,L0,L1,bone,tt): # Schwungfedern hinter dem Arm, nach außen länger
    for i in range(n_):
        k=(i+.5)/n_; q=V(*P0)*(1-k)+V(*P1)*k; tt[i%2].add(feder(q+V(0,-.010,-.045),U*.62+V(0,-.10,-.95),(N[0],N[1],.15*(i%2)),L0+(L1-L0)*k,.050,.26),bone,.004)
schwinge((.315,.868,-.01),(.480,.752,-.01),4,.25,.33,'arm*',(v,d)); schwinge((.515,.728,-.01),(.650,.632,-.01),4,.34,.42,'fore*',(d,v))
for i in range(3): a=.9+i*.5; o=V(np.sin(a),0,np.cos(a)); v.add(feder((.300+.02*i,.965-.02*i,.055-.06*i),(.62,-.62,.25-.3*i),(.5,.8,0),.19,.050),'arm*',.004) # Schulterdecken
for j,(t,y,L,w) in enumerate(((d,.475,.52,.060),(v,.520,.40,.056))): # Stoß als Fächer
    for i in range(4):
        a=(i+(0 if j==0 else .5))*.25; t.add(feder((np.sin(a)*.14,y-.01*i,-.150),(np.sin(a)*1.0,-.30-.02*i,-1),(0,1,-.30),L-.035*i,w,.24),'hip',.004)
for i in range(5): a=.25+i*.62; o=V(np.sin(a),0,np.cos(a)); (d if i%2 else v).add(feder((.150+o[0]*.105,.375,.005+o[2]*.118),(o[0]*.22+.05,-1,o[2]*.22),o,.185,.046,.34),'leg*',.005) # Federhosen
tk=T('tuerkis','#22d8c0',.0052,1500,True,.42)
for t,y,z,o,L,w in ((v,1.545,.130,(0,1,-.10),.27,.050),(tk,1.560,.065,(0,1,-.42),.30,.046),(d,1.560,-.005,(0,1,-.80),.28,.050),(v,1.530,-.085,(0,.72,-1),.25,.050),(d,1.475,-.145,(0,.34,-1),.21,.048)): t.add(tube([(0,y-.05,z+.01),(0,y+o[1]*L*.40,z+o[2]*L*.30),(0,y+o[1]*L*.78,z+o[2]*L*.72-.02),(0,y+o[1]*L*.95,z+o[2]*L-.07)],[w*.6,w,w*.72,.004],11,((1,0,0),.42)),'head',.005)
v.add(feder((.165,1.475,-.020),(.34,.42,-1),(.8,0,.3),.26,.048),'head',.005); d.add(feder((.188,1.400,-.050),(.40,.08,-1),(.8,0,.3),.25,.050),'head',.005); v.add(feder((.185,1.315,-.045),(.38,-.32,-1),(.8,0,.3),.22,.050),'head',.005)
# ---------- Schnabel, Mund, Augen ----------
sn=T('schnabel','#ffb02e',.0048,2400,True,.30,tau=.022)
sn.add(tube([(0,1.362,.200),(0,1.378,.345),(0,1.362,.500),(0,1.312,.630),(0,1.238,.680)],[.104,.088,.064,.036,.004],15,((1,0,0),.76)),'head',0)
sn.add(tube([(.030,1.318,.290),(.044,1.312,.410),(.020,1.298,.540)],[.038,.030,.010],9),'head',.020).cut(tube([(.045,1.372,.345),(.056,1.366,.385),(.050,1.352,.420)],[.007,.011,.004],7),.006)
su=T('unterschnabel','#d9821a',.0050,1000,True,.34); su.add(tube([(0,1.268,.205),(0,1.250,.350),(0,1.245,.470),(0,1.262,.570)],[.070,.054,.036,.004],11),'head',0)
T('mund','#3a0a1c',.0060,400,True,.5).add(ell((0,1.290,.370),(.058,.024,.135)),'head')
T('auge','#ffffff',.0026,700,True,.08).add(ell(tuple(E),ER),'head')
# ---------- Vogelbeine und Hände ----------
f=T('fuss','#ffa626',.0052,3600,True,.38,tau=.022); kr=T('kralle','#33203c',.0042,1500,True,.26)
f.add(cap((.178,.235,0),(.196,.065,-.008),.040,.036),'shin*',0).add(ell((.198,.052,.005),(.058,.044,.060)),'shin*',.025)
for a,L,r in ((-.52,.160,.034),(.02,.195,.037),(.56,.165,.034),(3.05,.115,.034)):
    o=V(np.sin(a),0,np.cos(a)); q=V(.198,0,.005); f.add(tube([tuple(q+o*.03+V(0,.050,0)),tuple(q+o*L*.50+V(0,.056,0)),tuple(q+o*L+V(0,.032,0))],[r,r*.92,r*.88],9),'shin*',.016).add(ell(tuple(q+o*L*.52+V(0,.060,0)),(r*.95,r*.9,r*.95)),'shin*',.012)
    kr.add(tube([tuple(q+o*(L+.005)+V(0,.042,0)),tuple(q+o*(L+.055)+V(0,.046,0)),tuple(q+o*(L+.095)+V(0,.008,0))],[r*.74,r*.56,.003],8),'shin*',0)
for y in (.095,.125,.155,.185): f.groove(reif((.187,y,-.004),(.1,-1,0),.040,.001),.006,.009)
faust(f,kr,(.717,.590,0),U,N,.66)
# ---------- Lederzeug ----------
le=T('leder','#7a4222',.0058,2200,True,.60)
le.add(mansch((.612,.662,0),U,N,.082,.072,.062,.012,12),'fore*',0).add(ring(.470,.226,.212,.040,.018,-.008),'hip',0)
gu=T('gurt','#7a4222',.0056,1200,False,.60); gu.add(reif((0,.800,.012),(.60,.80,.0),.246,.018,.50),'body',0)
gd=T('gold','#ffc038',.0048,2600,True,.24,1)
for q,r in ((-.052,.084),(.054,.076)): gd.add(reif(tuple(V(.612,.662,0)+U*q),U,r,.013),'fore*',0)
gd.add(box((0,.470,.212),(.072,.060,.022),.010,None,.030),'hip',0).cut(box((0,.470,.230),(.042,.034,.03),.008,None,.018),.006)
gk=T('spange','#ffc038',.0046,600,False,.24,1); gk.add(ell((.020,.800,.262),(.050,.050,.022)),'body',0).cut(ell((.020,.800,.284),(.030,.030,.02)),.006)
st=T('stein','#35ffe0',.0046,700,False,.15,0,1); st.add(ell((.020,.800,.276),(.029,.029,.014)),'body',0).add(ell((0,.470,.226),(.032,.026,.014)),'hip',0)
# ---------- Köcher ----------
KA=nz(V(-.46,.86,-.12)); KP=V(-.110,.760,-.290); kq=lambda t,x=0,z=0: tuple(KP+KA*t+V(.86*x,.46*x,z))
ko=T('koecher','#6a3420',.0060,1700,False,.60); ko.add(cap(kq(-.235),kq(.235),.082,.102),'body',0).cut(cap(kq(.235),kq(.42),.080,.080),.010)
kg=T('koechergold','#ffc038',.0050,900,False,.24,1); kg.add(reif(kq(.285),KA,.100,.016,.8),'body',0).add(reif(kq(-.215),KA,.086,.014,.8),'body',0).add(reif(kq(.030),KA,.094,.010,.8),'body',0)
pf=T('pfeile','#e8d8b8',.0044,900,False,.5); fl=T('fiedern','#f4f0ff',.0044,1500,False,.5); ft=T('fiederntuerkis','#22d8c0',.0044,1200,False,.45)
for i,(x,z,L) in enumerate(((-.045,.022,.46),(.045,.030,.50),(.000,-.040,.53),(.005,.040,.43))):
    a,c=V(*kq(.10,x*.7,z*.7)),V(*kq(L,x,z)); pf.add(cap(tuple(a),tuple(c),.0095,.0095),'body',0)
    for k in range(3): w=k*2.094+i; o=nz(V(.86,.46,0)*np.cos(w)+np.cross(KA,V(.86,.46,0))*np.sin(w)); bb=np.cross(KA,o); (ft if i%2 else fl).add(tube([tuple(c-KA*.115+o*.008),tuple(c-KA*.070+o*.030),tuple(c-KA*.012+o*.034),tuple(c+KA*.012+o*.012)],[.010,.024,.024,.008],8,(tuple(bb),.28)),'body',0)
# ---------- Bogen ----------
WO=V(-.717,.590,4.02); WY=V(.811,.585,0); WX=V(.585,-.811,0); w=lambda y,z,x=0: tuple(WO+WY*y+V(0,0,z)+WX*x)
bo=T('bogen','#5a3ad0',.0054,2600,False,.34); bg=T('bogengold','#ffc038',.0046,1700,False,.24,1); kt=T('kristall','#35ffe0',.0048,900,False,.14,0,1); gr=T('griff','#7a4222',.0050,700,False,.6)
gr.add(cap(w(-.115,.030),w(.115,.030),.036,.036),'wep',0)
for y in (-.08,-.04,0,.04,.08): gr.groove(reif(w(y,.030),WY,.036,.001),.006,.008)
for q in (1,-1):
    bo.add(tube([w(q*.115,.030),w(q*.27,.085),w(q*.46,.065),w(q*.64,-.030),w(q*.765,-.100)],[.042,.052,.047,.036,.022],15,(tuple(WX),.62)),'wep',0)
    bo.add(tube([w(q*.30,.100),w(q*.37,.155),w(q*.47,.175)],[.030,.026,.003],9,(tuple(WX),.55)),'wep',.018).add(tube([w(q*.48,.075),w(q*.56,.105),w(q*.65,.100)],[.026,.022,.003],9,(tuple(WX),.55)),'wep',.018) # Federzacken auf dem Rücken
    bg.add(reif(w(q*.125,.033),WY,.044,.014,.7),'wep',0).add(tube([w(q*.735,-.088),w(q*.800,-.105),w(q*.855,-.080),w(q*.890,-.025)],[.028,.026,.020,.005],11),'wep',0).add(ell(w(q*.36,.072),(.062,.062,.056)),'wep',0).cut(ell(w(q*.36,.072,.055),(.040,.040,.040)),.006).cut(ell(w(q*.36,.072,-.055),(.040,.040,.040)),.006)
    kt.add(ell(w(q*.36,.072),(.046,.046,.040)),'wep',0).add(tube([w(q*.855,-.085),w(q*.92,-.040),w(q*1.0,.060)],[.020,.030,.003],9,(tuple(WX),.55)),'wep',0)
se=T('sehne','#f2ecff',.0040,500,False,.4,0,.6); se.add(cap(w(-.80,-.105),w(.80,-.105),.0085,.0085),'wep',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]
    if n=='feder':
        c=lay(c,np.clip((.50-y)/.4,0,1)*.4,(.62,.52,.80)); c=lay(c,np.clip(up,0,1)*.4,(1.35,1.45,1.25)); c=lay(c,blob(p,(.130,1.395,.235),(.13,.115,.09))*.75,(1.9,2.3,1.35)); c=lay(c,np.clip((y-1.49)/.05,0,1)*.5,(.60,.55,.72))
    elif n=='brust': c=lay(c,np.clip((.80-y)/.3,0,1)*.5,(.72,.60,.98)); c=lay(c,np.clip(-up,0,1)*.45,(.62,.52,.90))
    elif n in('hell','dunkel'): k=np.clip(up*.5+.5,0,1); c=lay(c,k*.45,(1.25,1.45,1.15) if n=='hell' else (1.45,1.50,1.40)); c=lay(c,(1-k)*.35,(.66,.55,.90))
    elif n in('schnabel',): c=lay(c,np.clip((p[:,2:3]-.47)/.16,0,1)*.85,(.26,.14,.26)); c=lay(c,np.clip(up,0,1)*.4,(1.05,1.20,1.8)); c=lay(c,np.clip((.30-p[:,2:3])/.08,0,1)*.4,(1.,.68,.5))
    elif n=='fuss': c=lay(c,np.clip(-up,0,1)*.45,(.95,.58,.5)); c=lay(c,np.clip(up,0,1)*.3,(1.02,1.18,1.7))
    elif n in('gold','spange','koechergold','bogengold'): c=lay(c,np.clip(up,0,1)*.4,(1.05,1.18,1.6)); c=lay(c,np.clip(-up,0,1)*.5,(.80,.50,.45))
    elif n in('leder','gurt','koecher','griff'): c=lay(c,np.clip(up,0,1)*.4,(1.35,1.3,1.2)); c=lay(c,np.clip(-up,0,1)*.4,(.65,.55,.70))
    elif n=='bogen': a=np.abs((p-WO.astype(p.dtype))@WY)[:,None]; c=lay(c,np.clip((a-.35)/.4,0,1)*.7,(1.5,1.35,1.2)); c=lay(c,np.clip(-no[:,2:3],0,1)*.4,(.55,.50,.75))
    elif n=='fiedern': c=lay(c,np.clip(-up,0,1)*.3,(.7,.65,.95))
    return c
for k,q in dict(feder='#4a2f9a',brust='#c9b4ff',dunkel='#2a1c58',hell='#8a55ff',tuerkis='#2ee6c8',schnabel='#ffb52e',unterschnabel='#d98a1a',fuss='#ffb52e',kralle='#2a1c30',leder='#6a3a24',gurt='#6a3a24',koecher='#6a3a24',griff='#5a3424',gold='#ffb52e',spange='#ffb52e',koechergold='#ffb52e',bogengold='#ffb52e',stein='#2ee6c8',kristall='#2ee6c8',fiederntuerkis='#2ee6c8',bogen='#8a55ff',sehne='#e6d8ff').items(): S[k].src=q # Farbe der alten Figur, daran hängen die Skins
auge=lambda p:augen(p,E,ER,'#ffb01a',(-.05,-.05,1),.33,'#ffe27a')
OFFEN={'gurt','leder'}
STOFF=dict(feder='haar',brust='haar',hell='haar',dunkel='haar',tuerkis='haar',schnabel='horn',unterschnabel='horn',fuss='horn',kralle='horn',leder='leder',gurt='leder',koecher='leder',griff='leder',gold='gold',spange='gold',koechergold='gold',bogengold='gold',pfeile='holz')
DICHTE=dict(auge=1.7,mund=.4,sehne=.4,pfeile=.5,stein=.7)
wichtig=lambda p:(p[:,1]>1.13)&(np.abs(p[:,0])<.25)&(p[:,2]>.05)&(p[:,2]<1)
SCHATTEN=(.16,.10,.34)
