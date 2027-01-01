# Goldi (Gegner): Schatzkobold. Lange Nase, Riesenohren mit Ringen, Schlafmütze, grinsend auf der Flucht mit platzendem Beutesack voller Edelsteine
from mob import *
S,T=neu(); EB=(.449,.532,0); H=(.615,.413,0); U,N=arm(EB,H); SH=(.262,.655,0); E=V(.108,1.020,.190); ER=.062
s=T('haut','#ffc42e',.0068,6200,True,.45,src='#e8b83a',tau=.025)
s.add(ell((0,1.005,-.005),(.245,.205,.205)),'head').add(ell((.120,.930,.095),(.120,.085,.105)),'head',.04).add(cap((0,.70,0),(0,.86,0),.085),'body',.03)
s.add(tube([(0,.985,.170),(0,.975,.300),(0,.930,.410),(0,.885,.470)],[.052,.046,.050,.036],9),'head',.025)
s.add(tube([(.020,1.110,.205),(.110,1.145,.205),(.200,1.105,.130)],[.024,.036,.012],8),'head',.016); auge(s,T,E,ER,.020,(-.30,1,0),.040,'#fff6e8',.016)
s.add(tube([(.200,1.020,-.03),(.360,1.085,-.06),(.560,1.170,-.10)],[.075,.090,.008],10,((.25,-.25,1),.34)),'head',.03).cut(tube([(.250,1.030,.005),(.370,1.080,-.020),(.500,1.140,-.06)],[.040,.052,.008],8,((.25,-.25,1),.40)),.010)
s.add(ell(SH,(.085,.082,.085)),'arm*',.04).add(cap(SH,EB,.066,.056),'arm*',.04).add(cap(EB,tuple(V(*H)-U*.05),.056,.050),'fore*',.02); faust(s,None,H,U,N,.52)
s.cut(tube([(0,.880,.225),(.080,.888,.205),(.160,.935,.140)],[.034,.032,.010],10),.010)
T('mund','#5a1428',.0060,500,True,.5,src='#2a1016').add(tube([(0,.882,.190),(.080,.890,.172),(.150,.933,.118)],[.036,.034,.012],9),'head')
z=T('zahn','#fffbe0',.0050,800,True,.2,src='#ffffff')
for x,y_,zz in ((.022,.900,.222),(.066,.902,.212),(.108,.916,.186)): z.add(box((x,y_,zz),(.019,.018,.010),.007,rot(0,x*3,x*1.5)),'head',0)
g=T('gold','#ffd24a',.0060,8600,False,.2,1,src='#ffd23a'); g.add(box((.066,.903,.214),(.020,.019,.011),.007,rot(0,.2,.1)),'head',0)
for sd in (-1,1): g.add(reif((sd*.430,1.040,-.045),nz((sd*.9,.1,.4)),.040,.011),'head',0).add(reif((sd*.490,1.085,-.065),nz((sd*.9,.1,.4)),.030,.009),'head',0)
# ---------- Wams, Mütze ----------
j=T('wams','#8a2ae0',.0076,4800,True,.7,src='#8a2ac8',tau=.03); j.add(ell((0,.545,0),(.225,.200,.190)),'body').add(ell((0,.420,.010),(.215,.130,.190)),'body',.06).add(reif(tuple(V(*EB)+U*.01),tuple(U),.062,.028),'fore*',.006)
j.add(ell((.10,.300,.0),(.118,.115,.125)),'leg*',.05)
m=T('muetze','#8a2ae0',.0080,3000,False,.7,src='#8a2ac8',tau=.02); m.add(custom(lambda p:smax((np.sqrt((p[...,0]/.250)**2+((p[...,1]-1.090)/.230)**2+((p[...,2]+.015)/.225)**2)-1)*.23,1.145-.22*(-p[...,2])*(p[...,2]<0)*-1-p[...,1]-.0,.02)*.85,(0,1.2,0),.32),'head',0).add(tube([(.01,1.250,-.03),(.06,1.400,-.09),(.11,1.460,-.22),(.10,1.370,-.33)],[.165,.110,.072,.040],11),'head',.05)
pe=T('pelz','#fff2dc',.0078,2600,False,.85,src='#ffffff',tau=.04); pe.add(tube([(np.sin(a)*.250,1.160+.022*np.cos(a),np.cos(a)*.224-.012) for a in np.linspace(0,2*pi,23)],[.046]*23,30),'head',.02).add(ell((.10,1.335,-.350),(.066,.066,.066)),'head',.01)
for i in range(3): g.add(ell((0,.650-.075*i,.172+.012*i),(.020,.020,.012)),'body',0)
g.add(tube([(-.150,.715,.085),(-.09,.700,.145),(0,.694,.160),(.09,.700,.145),(.150,.715,.085)],[.014]*5,12),'body',0)
# ---------- Gürtel, Schuhe ----------
le=T('leder','#4a2434',.0068,1700,False,.55,src='#4a2c1a'); le.add(band((0,.440,.008),.236,.214,.032,.016),'body',0); g.add(box((0,.440,.230),(.056,.046,.014),.010),'body',0).cut(box((0,.440,.246),(.030,.024,.014),.005),.004)
sc=T('schuh','#5a22a0',.0068,2400,True,.5,src='#4a1a78',tau=.02); sc.add(cap((.128,.20,0),(.130,.10,0),.066,.062),'shin*').add(tube([(.130,.056,-.050),(.134,.056,.060),(.140,.054,.165),(.142,.105,.235),(.142,.145,.215)],[.060,.068,.058,.034,.022],12,((0,1,0),.78)),'shin*',.02); gb=T('glocke','#ffd24a',.0052,500,True,.2,1,src='#ffd86a'); gb.add(ell((.142,.152,.204),(.028,.028,.028)),'shin*',0).add(reif((.129,.165,0),V(0,1,0),.068,.018),'shin*',0)
# ---------- Beutesack ----------
B=V(0,.760,-.440); k=T('sack','#d09a54',.0100,5200,False,.8,src='#b08a4a',tau=.03); k.add(ell(tuple(B),(.400,.400,.355)),'body').add(ell(tuple(B+V(0,-.12,0)),(.415,.320,.360)),'body',.06).add(tube([tuple(B+V(0,.33,0)),tuple(B+V(0,.440,0)),tuple(B+V(0,.540,.0))],[.245,.205,.275],8),'body',.05).cut(box(tuple(B+V(0,.86,0)),(.5,.30,.5),.02),.02).cut(ell(tuple(B+V(0,.580,0)),(.228,.130,.228)),.02)
for i in range(10): a=i*.628; k.groove(tube([tuple(B+V(np.sin(a)*.215,.440,np.cos(a)*.215)),tuple(B+V(np.sin(a)*.330,.270,np.cos(a)*.300))],[.018,.006],5),.018,.014)
le.add(tube([tuple(B+V(np.sin(a)*.215,.440,np.cos(a)*.215)) for a in np.linspace(0,2*pi,21)],[.024]*21,26,None,.14,3,(0,1,0),16),'body',0)
for sd in (-1,1): le.add(tube([(sd*.160,1.050,-.240),(sd*.205,.800,-.060),(sd*.190,.690,.110),(sd*.190,.560,.190),(sd*.205,.480,.140)],[.026]*5,18,((0,.3,1),.6)),'body',0)
# Goldflicken mit Nähten und platzende Münzen
fl=T('flicken','#e84a6a',.0070,900,False,.8,src='#6a4a24'); q_,n0=k.auf((-.30,.98,-.80)); uu=nz(np.cross(n0,V(0,1,0))); vv=np.cross(uu,n0); fl.add(ell(tuple(q_),(.12,.12,.12)),'body',0); fl.cut(custom(lambda p:.014-np.abs((p-q_)@n0),tuple(q_),.18),.006); fl.cut(custom(lambda p:.085-np.maximum(np.abs((p-q_)@uu),np.abs((p-q_)@vv)),tuple(q_),.18),.012)
fa=T('faden','#fff0c0',.0052,700,False,.7,src='#6a4a24')
for i in range(4):
    for a,b in ((uu,vv),(vv,uu)):
        for sd in (-1,1): c=q_+a*sd*.085+b*(i-1.5)*.042; fa.add(cap(tuple(c-a*.018+n0*.012),tuple(c+a*.018+n0*.004),.007),'body',0)
for i in range(26): a=i*2.4; r=.20*np.sqrt((i+.5)/26); q=B+V(np.sin(a)*r,.520+.11*(1-(r/.2)**2)+.015*(i%3),np.cos(a)*r); d=nz((np.sin(a)*(.2+r*3)+.3*np.sin(i*3.),1,np.cos(a)*(.2+r*3)+.3*np.cos(i*5.))); g.add(zyl(tuple(q),tuple(d),.052,.052,.012,.005),'body',0)
for n,c,q,o,r,L in (('rubin','#ff3a7a',(.10,.600,.09),(.4,1,.3),.056,.110),('saphir','#3ad0ff',(-.11,.610,.02),(-.4,1,.1),.060,.120),('smaragd','#4aff8a',(.05,.610,-.12),(.2,1,-.5),.056,.110)): e=T(n,c,.0060,500,False,.06,0,.4,src='#4af0ff'); e.add(zacke(tuple(B+V(*q)),o,L,r),'body',0)
g.add(tube([tuple(B+V(.06,.60,.15)),tuple(B+V(.14,.63,.25)),tuple(B+V(.20,.54,.33)),tuple(B+V(.22,.40,.36))],[.016]*4,12,None,.5,0,(0,1,0),8),'body',0) # Kette hängt heraus
def kelch(Q,D): 
    Q=V(*Q); D=nz(V(*D)); g.add(tube([tuple(Q),tuple(Q+D*.07),tuple(Q+D*.10),tuple(Q+D*.16),tuple(Q+D*.21)],[.045,.014,.034,.066,.070],12),'body',0).cut(ell(tuple(Q+D*.215),(.055,.055,.055)),.005)
kelch(B+V(-.14,.550,-.10),(-.55,1,-.35))
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='haut': c=lay(c,(1-q)*.35,(.85,.55,.42)); c=lay(c,blob(p,(0,.900,.455),(.07,.06,.06))*.8,(1.05,.50,.42)); c=lay(c,blob(p,(.165,.960,.14),(.06,.045,.06))*.6,(1.05,.62,.48)); c=lay(c,blob(p,tuple(E),(.095,.085,.09))*.4,(.72,.45,.45)); c=lay(c,np.clip((x-.28)/.1,0,1)*(no[:,2:3]>.1)*.5,(1.05,.60,.55))
    elif n in('wams','muetze'): c=lay(c,(1-q)*.35,(.62,.55,.8)); S_=np.hypot(((p[:,:1]*9+.5)%1)-.5,((y*9)%1)-.5); c=np.where((S_<.16),np.array([1.,.80,.30]),c) if n=='muetze' else lay(c,(np.abs(((p[:,:1]*13+y*13)%1)-.5)<.10)*.6,(.55,.45,.72)); c=lay(c,(np.abs(((p[:,:1]*13-y*13)%1)-.5)<.10)*.6*(n=='wams'),(.55,.45,.72))
    elif n=='sack': c=lay(c,(1-q)*.4,(.68,.54,.56)); k=(np.abs(np.sin(y*120))<.2)|(np.abs(np.sin(p[:,:1]*120))<.2); c=lay(c,k*.18,(.7,.6,.55))
    return c
auge=lambda p:augen(p,E,ER,'#ff3ad0',(.14,.02,1),.22,'#fff6e8')
OFFEN={'sack','muetze'}
STOFF=dict(haut='haut',mund='haut',zahn='horn',gold='gold',wams='stoff',muetze='stoff',pelz='haar',leder='leder',schuh='leder',glocke='gold',sack='stoff',flicken='stoff',faden='stoff',rubin='glatt',saphir='glatt',smaragd='glatt')
DICHTE=dict(auge=1.5,mund=.5)
wichtig=lambda p:(p[:,1]>.84)&(p[:,1]<1.14)&(np.abs(p[:,0])<.22)&(p[:,2]>.08)&(p[:,2]<1)
SCHATTEN=(.20,.10,.18)
