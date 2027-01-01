# Emberaxe (Boss Volcano Maw): Schmiedestier. Wuchtiger Kopf weit vorn, glühende Hornspitzen, Nasenring, Glutmähne, Ofenrost auf der Brust, Hufe, Doppelaxt mit glühender Schneide
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
U=V(.811,-.585,0); N=V(.585,.811,0); nz=lambda a:a/ln(a); H=V(1.253,1.061,0); E=V(.190,2.050,.330); ER=.078; hd=lambda u,n=0,z=0:tuple(H+U*u+N*n+V(0,0,z))
def zott(q,o,b,L,w,d=.55,sw=0):
    q=V(*q); o=nz(V(*o)); b=nz(V(*b)); t=nz(np.cross(o,b)); return tube([tuple(q-o*L*.12),tuple(q+o*L*.32+b*L*.07),tuple(q+o*L*.68+b*L*.05+t*sw*L*.5),tuple(q+o*L-b*L*.08+t*sw*L)],[w*.72,w,w*.70,.006],9,(tuple(b),d),.20,4,tuple(b))
# ---------- Haut ----------
s=T('haut','#a8452c',.0100,9000,True,.46,src='#8a4030',tau=.035)
s.add(ell((0,1.420,-.01),(.540,.360,.340)),'body').add(ell((.205,1.430,.205),(.255,.185,.160),rot(.1,.25,-.12)),'body',.05).add(ell((0,1.050,.010),(.390,.330,.300)),'body',.12).add(ell((0,.740,0),(.370,.190,.280)),'hip',.10)
for y,x in ((1.170,.105),(1.030,.100),(.900,.085)): s.add(ell((x,y,.270),(.100,.068,.060)),'body',.030)
s.add(cap((0,1.640,-.05),(0,1.900,.03),.250,.220),'body',.07).add(cap((0,1.620,-.06),(.480,1.560,-.03),.210,.190),'body',.08)
s.add(ell((.600,1.530,0),(.250,.240,.240),rot(0,0,-.6)),'arm*',.07).add(cap((.580,1.530,0),(.928,1.294,0),.190,.155),'arm*',.07).add(ell((.740,1.450,.070),(.165,.140,.140),rot(0,0,-.62)),'arm*',.04)
s.add(cap((.928,1.294,0),(1.140,1.140,0),.160,.140),'fore*',.06); faust(s,None,tuple(H),U,N,1.26)
s.add(ell((.275,.620,.020),(.215,.260,.225)),'leg*',.07).add(cap((.290,.600,.03),(.318,.390,.045),.180,.130),'leg*',.06)
s.add(cap((.318,.380,.045),(.322,.180,-.035),.122,.092),'shin*',.05)
# Kopf: breite Stirn, lange schwere Schnauze
s.add(ell((0,2.060,.110),(.300,.270,.290)),'head',.05).add(tube([(0,2.060,.260),(0,1.960,.440),(0,1.870,.590)],[.190,.170,.165],9,((0,1,.5),.90)),'head',.06).add(ell((.085,1.845,.610),(.125,.115,.110)),'head',.05).add(ell((.190,1.920,.270),(.105,.125,.150)),'head',.05)
s.add(tube([(.035,2.165,.395),(.130,2.185,.410),(.240,2.190,.330),(.310,2.170,.200)],[.045,.068,.058,.026],12),'head',.028)
s.cut(ell(tuple(E+V(.004,-.004,.046)),(.088,.072,.066)),.020).add(lid(E,ER,1,.018,(-.46,1,-.02)),'head',.008).add(lid(E,ER,0,.040),'head',.010)
s.cut(ell((.098,1.880,.705),(.040,.030,.040),rot(0,.3,.5)),.018).add(tube([(.050,1.925,.690),(.105,1.935,.690),(.155,1.895,.670)],[.018,.026,.014],8),'head',.016)
s.add(tube([(.270,2.110,.030),(.400,2.090,.000),(.510,2.030,-.02),(.580,1.965,.0)],[.060,.088,.066,.012],11,((0,.35,1),.45)),'head',.03)
s.add(ell((0,1.755,.440),(.140,.070,.190)),'head',.02)
T('auge','#fff0c8',.0044,800,True,.05,0,.2,src='#ff9a1c').add(ell(tuple(E),ER),'head')
T('mund','#2a0d12',.0070,300,True,.5,src='#2a1016').add(ell((0,1.785,.560),(.135,.040,.115)),'head')
z=T('zahn','#f6ecd2',.0056,500,True,.25,src='#f0e0c0')
for x in (.030,.082): z.add(box((x,1.800,.668-.5*x*x*4),(.022,.026,.014),.008,rot(0,x*2,0)),'head',.001)
z.add(tube([(.142,1.765,.590),(.156,1.815,.610),(.152,1.875,.612)],[.026,.020,.003],8),'head',0)
# ---------- Hörner ----------
ho=T('horn','#f2e4c4',.0094,2200,True,.34,src='#f0e0c0'); hg=T('hornglut','#ff8a2a',.0076,900,True,.25,0,.9,src='#ffa030')
HP=[(.215,2.215,.060),(.430,2.260,.030),(.640,2.300,.060),(.790,2.430,.150),(.800,2.620,.260)]; HR=[.108,.100,.082,.056,.005]; HK=curve(HP,30)
ho.add(tube(HP,HR,18),'head',0); hg.add(tube([tuple(HK[i]) for i in (22,24,26,28,29)],[.046,.040,.029,.014,.006],9),'head',0)
for i in range(4,20,3): ho.groove(reif(tuple(HK[i]),nz(HK[i+1]-HK[i-1]),float(np.interp(i/29,np.linspace(0,1,5),HR)),.001),.011,.014)
# ---------- Mähne: dunkel, zu den Spitzen glühend ----------
m1=T('maehne','#4a1a1c',.0104,7000,False,.66,src='#2a1210',tau=.04); m2=T('maehneglut','#c8401c',.0104,5200,False,.60,0,.10,src='#5a2a24',tau=.04)
for i in range(7): x=(i-3)*.085; (m2 if i%2 else m1).add(zott((x,2.300-abs(i-3)*.014,.230),(x*1.2,-.45 if abs(i-3)<2 else -.15,.85),(0,1,.4),.27-.02*abs(i-3),.085,.55,sw=.14*(-1)**i),'head',.014)
for t,z_,r,y0,L,w,hh in ((m1,.020,.265,2.090,.30,.105,0),(m2,-.100,.255,2.060,.36,.112,.5),(m1,-.200,.190,2.000,.40,.115,0)):
    for i in range(13):
        a=(i+hh-6)*.40; o=V(np.sin(a),np.cos(a),0); t.add(zott((o[0]*r,y0+o[1]*r*.90,z_),(o[0]*.9,o[1]*.9+.05,-.55),(0,0,1),L*(1.05-.22*((i*5)%3)/2),w,.55,sw=.14*(-1)**i),'head',.016)
for t,y,rx,rz,n_,hh,L,w in ((m2,1.700,.520,.320,15,.5,.34,.118),(m1,1.800,.440,.280,15,0,.32,.115)):
    for i in range(n_):
        a=(i+hh)*2*pi/n_; o=V(np.sin(a),0,np.cos(a)); t.add(zott((o[0]*rx,y,o[2]*rz-.02),(o[0]*.95,-.80,o[2]*.85),tuple(o+V(0,.5,0)),L*(1.06-.20*((i*7)%3)/2),w,sw=.15*(-1)**i),'body',.016)
for i,(y,zz,L) in enumerate(((1.740,.400,.30),(1.720,.470,.26))):
    for q in (-1,0,1): (m1 if i else m2).add(zott((q*.060,y,zz),(q*.2,-1,-.05),(0,0,1),L-.05*abs(q),.070,.6),'head',.014)
# ---------- Ofenrost auf der Brust ----------
st=T('stahl','#56586c',.0092,5200,True,.32,1,src='#5a5460'); g=T('gold','#e0a63a',.0080,4200,True,.26,1,src='#ffa030',tau=.02); gl=T('glut','#ff7a1c',.0078,2200,True,.25,0,1.1,src='#ff7a1c')
RO=V(0,1.395,.335); ax=nz(V(0,.05,1)); gl.add(ell((0,1.395,.325),(.165,.165,.050)),'body',0); g.add(reif(tuple(RO+V(0,0,.030)),ax,.188,.040,.9),'body',0)
for x in (0,.085): st.add(cap((x,1.395-.165*np.sqrt(1-(x/.19)**2),.405),(x,1.395+.165*np.sqrt(1-(x/.19)**2),.400),.017),'body',0)
st.add(cap((0,1.395,.408),(.170,1.395,.398),.017),'body',.006)
for a in (.39,1.18,1.96,2.75): g.add(ell((np.sin(a)*.188,1.395+np.cos(a)*.188,.400),(.024,.024,.020)),'body',0)
# ---------- Leder: Gurte, Gürtel, Schurz ----------
l=T('leder','#5c3524',.0094,5600,True,.55,src='#3a2418',tau=.03); BK=Ton('rumpf','#000000'); BK.o=list(s.o)[:9]
l.add(custom(lambda p:smax(smax(np.abs(BK.field(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1))-.010)-.022,np.minimum(np.abs(p[...,0]*.72-(p[...,1]-1.395)*.69),np.abs(-p[...,0]*.72-(p[...,1]-1.395)*.69))-.054,.014),np.maximum(.80-p[...,1],p[...,1]-1.72),.01),(0,1.25,0),.72),'body',0)
l.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0]/.415,p[...,2]/.335)-1)*.36-.034,np.abs(p[...,1]-.800)-.080,.016),(0,.80,0),.56),'hip',0)
l.add(tube([(0,.800,.350),(0,.620,.385),(0,.420,.375),(0,.300,.365)],[.150,.175,.190,.170],12,((0,0,1),.16)),'hip',.01).cut(custom(lambda p:np.maximum(.045*np.abs(np.sin(p[...,0]*22))+.315-p[...,1],0)*-1+np.maximum(p[...,1]-(.315+.045*np.abs(np.sin(p[...,0]*22))),0),(0,.28,.36),.24),.008)
l.add(tube([(0,.800,-.330),(0,.600,-.370),(0,.400,-.370)],[.140,.160,.150],10,((0,0,1),.16)),'hip',.01)
for x in (.0,.075): gl.add(box((x,.560-.10*x,.418-.25*x*x*4),(.012,.060-.25*x,.010),.005,rot(0,0,.5*(x>0))),'hip',.004)
st.add(custom(lambda p:smax(np.abs(np.hypot(p[...,0],p[...,1]-.800)-.0)-.120,np.abs(p[...,2]-.370)-.030,.016),(0,.80,.37),.14),'hip',0); g.add(reif((0,.800,.402),V(0,0,1),.108,.026),'hip',0); gl.add(ell((0,.800,.395),(.052,.052,.034)),'hip',0)
for x in (.220,.330): g.add(ell((x,.800,.335*np.sqrt(1-(x/.44)**2)+.024),(.030,.030,.024)),'hip',0)
# ---------- Schultern, Armschienen ----------
for sd in (1,-1):
    n='arm'+'LR'[sd<0]; kk=V(sd*.640,1.600,0); ax_=nz(V(sd*.62,.78,0))
    
    if sd>0: [st.add(schale(tuple(kk+V(0,-.055*i,0)+ax_*-.02*i),(.262+.022*i,.240+.016*i,.290+.016*i),.026,ax_,lo_,hi_),'arm*',0) for i,lo_,hi_ in ((0,.140,9),(1,.060,.200),(2,-.030,.125))]
g.add(reif(tuple(V(.640,1.600,0)+nz(V(.62,.78,0))*.000+V(-.02,-.10,0)),nz(V(.62,.78,0)),.292,.030,.9),'arm*',0)
for a,b_,L in ((.0,.0,.24),(.55,.16,.20),(-.55,.16,.20)): st.add(tube([tuple(V(.640,1.600,0)+nz(V(.62-b_*.4,.78,a))*.25),tuple(V(.640,1.600,0)+nz(V(.50-b_*.4,.90,a))*(.25+L*.6)),tuple(V(.640,1.600,0)+nz(V(.36-b_*.4,1.0,a*.9))*(.25+L))],[.066,.040,.004],9),'arm*',.012)
st.add(mansch(hd(-.245),U,N,.178,.196,.125,.022,8),'fore*',0)
for u,r in ((-.365,.198),(-.125,.178)): g.add(reif(hd(u),U,r,.028),'fore*',0)
gl.add(box(hd(-.245,.196),(.060,.012,.020),.008,rot(0,0,float(np.arctan2(U[1],U[0])))),'fore*',0)
g.add(tube([(.062,1.868,.728),(.070,1.800,.770),(.040,1.735,.780),(0,1.718,.782)],[.022,.028,.030,.030],11),'head',.006).add(reif((.505,2.035,.030),nz(V(1,.2,.3)),.050,.014),'head',0)
# ---------- Beinfell, Hufe, Schwanz ----------
for sd in (1,-1):
    for t,y,r,hh,L,w in ((m1,.300,.120,0,.20,.082),(m2,.330,.116,.5,.15,.074)):
        for i in range(9): a=(i+hh)*2*pi/9; o=V(np.sin(a),0,np.cos(a)); t.add(zott((sd*.322+o[0]*r,y,.000+o[2]*r),(o[0]*.60,-1,o[2]*.60),tuple(o),L,w),'shin'+'LR'[sd<0],.012)
hu=T('huf','#3a2a34',.0086,1700,True,.30,src='#241412')
hu.add(custom(lambda p:smax(np.hypot((p[...,0]-.328)/(1.10-.9*(p[...,1]-.02)),(p[...,2]-.030)/(1.30-1.2*(p[...,1]-.02)))-.150,np.abs(p[...,1]-.085)-.088,.030)*.8,(.328,.085,.03),.30),'shin*',0).cut(box((.328,.060,.200),(.013,.120,.080),.006),.012)
g.add(reif((.326,.172,.010),nz(V(0,1,.05)),.132,.022),'shin*',0)
s.add(tube([(0,.800,-.260),(.060,.780,-.430),(.130,.620,-.520),(.130,.450,-.560)],[.062,.044,.036,.030],12),'hip',.03)
for i in range(7): a=i*2*pi/7; o=V(np.sin(a),0,np.cos(a)); (m2 if i%2 else m1).add(zott((.130+o[0]*.030,.450,-.560+o[2]*.030),(o[0]*.30,-1,o[2]*.30),tuple(o),.26,.060),'hip',.012)
# ---------- Doppelaxt ----------
W=V(-1.253,1.061,0); DX=V(.811,.585,0); DN=V(-.585,.811,0); w=lambda a,b_,z_:tuple(W+DX*a+DN*b_+V(0,0,z_)); HZ=5.080
wo=T('stiel','#5a3626',.0080,1300,False,.6,src='#3a2418'); wo.add(tube([w(0,0,3.36),w(.01,0,4.0),w(-.01,0,4.6),w(0,0,5.34)],[.062,.056,.058,.062],16),'wep')
for i in range(9): wo.add(reif(w(0,0,3.74+i*.062),nz(V(.14,.1,1)),.060,.018),'wep',.01)
def blatt(lo,hi,dick):
    def f(p):
        q=p-W; a=np.abs(q@DX); b_=np.abs(q@DN); zz=np.abs(p[...,2]-HZ); hz=.115+.330*np.clip((a-.08)/.52,0,1.4)**1.7; rand=.680-.62*zz**2-a
        return smax(smax(np.maximum(np.maximum(zz-hz,hi-rand)*.72,lo*1.-a if lo>0 else -9.),b_-(dick+.050*np.clip(1-a/.62,0,1)),.008),-9.,0)*.75
    return custom(f,w(0,0,HZ),.95)
bl=T('axtstahl','#5a5c72',.0100,3400,False,.26,1,src='#8a90a0'); bl.add(blatt(0,.060,.014),'wep')
sch=T('schneide','#ff8a24',.0092,2000,False,.25,0,1.15,src='#ff7a1c')
def sf(p):
    q=p-W; a=np.abs(q@DX); b_=np.abs(q@DN); zz=np.abs(p[...,2]-HZ); hz=.115+.330*np.clip((a-.08)/.52,0,1.4)**1.7; rand=.680-.62*zz**2-a
    return smax(np.maximum(np.maximum(zz-hz-.004,-rand),rand-.075)*.72,b_-.004-.24*np.clip(rand,0,.08),.006)*.75
sch.add(custom(sf,w(0,0,HZ),.95),'wep')
for q in (1,-1): bl.cut(ell(w(q*.300,0,HZ),(.060,.060,.060)),.014)
sg=T('axtgold','#e0a63a',.0080,1600,False,.26,1,src='#ffa030')
for zz,r,t_ in ((3.42,.072,.030),(4.36,.068,.024),(4.84,.080,.034),(5.32,.080,.034)): sg.add(reif(w(0,0,zz),V(0,0,1),r,t_),'wep',0)
sg.add(tube([w(0,0,5.33),w(0,0,5.46),w(0,0,5.60)],[.066,.044,.004],8),'wep',0)
for q in (1,-1): sg.add(reif(w(0,q*.085,HZ),tuple(DN),.094,.024),'wep',0); sch.add(ell(w(0,q*.075,HZ),(.072,.072,.072)),'wep',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1)
    if n=='haut': c=lay(c,(1-q)*.42,(.60,.48,.62)); c=lay(c,q*.28,(1.18,1.22,1.16)); c=lay(c,blob(p,(0,1.86,.64),(.20,.14,.13),0)*.70,(1.45,1.90,2.00)); c=lay(c,blob(p,(.19,2.05,.36),(.13,.10,.09))*.55,(.50,.42,.55)); c=lay(c,blob(p,(1.26,1.06,0),(.2,.2,.22))*.35,(.60,.52,.62)); c=lay(c,np.clip((.55-y)/.4,0,1)*.45,(.55,.48,.58)); c=lay(c,blob(p,(0,1.05,.30),(.24,.28,.10),0)*.30,(1.25,1.45,1.45))
    elif n in('maehne','maehneglut'): c=lay(c,(1-q)*.35,(.62,.52,.66)); c=lay(c,q*.35,(1.5,1.35,1.2)) if n=='maehne' else lay(c,q*.45,(1.25,1.9,1.4))
    elif n in('stahl','axtstahl'): c=lay(c,np.clip(up,0,1)*.45,(1.5,1.5,1.5)); c=lay(c,np.clip(-up,0,1)*.45,(.56,.56,.82))
    elif n in('gold','axtgold'): c=lay(c,np.clip(up,0,1)*.35,(1.08,1.2,1.6)); c=lay(c,np.clip(-up,0,1)*.5,(.76,.50,.45))
    elif n in('leder','stiel'): c=lay(c,q*.45,(1.42,1.38,1.40)); c=lay(c,(1-q)*.35,(.60,.54,.60))
    elif n=='horn': c=lay(c,np.clip((.50-np.abs(p[:,0:1]))/.25,0,1)*.60,(.55,.38,.34)); c=lay(c,np.clip((y-2.38)/.10,0,1)*.7,(1.05,.55,.25))
    elif n=='huf': c=lay(c,np.clip((.09-y)/.09,0,1)*.4,(.6,.55,.7))
    return c
auge=lambda p:augen(p,E,ER,'#ff8a1c',(-.14,-.06,1),.20,'#fff2cc')
OFFEN={'haut','leder','maehne','maehneglut'}
STOFF=dict(haut='haut',maehne='haar',maehneglut='haar',stahl='eisen',axtstahl='eisen',gold='gold',axtgold='gold',horn='horn',hornglut='glut',glut='glut',schneide='glut',huf='horn',leder='leder',stiel='holz',zahn='horn')
DICHTE=dict(auge=1.6,mund=.4,stiel=.6,axtstahl=.8,schneide=.6)
wichtig=lambda p:(p[:,1]>1.72)&(p[:,1]<2.28)&(np.abs(p[:,0])<.34)&(p[:,2]>.14)&(p[:,2]<1)
SCHATTEN=(.26,.10,.16)
