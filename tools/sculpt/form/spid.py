# Spid (Gegner): Gruftspinne. Totenkopf auf dem Hinterleib, sechs Augen, tropfende Giftklauen, knochige Beine mit Leuchtgelenken
from mob import *
S,T=neu(); E=V(.072,.415,.385); ER=.050
s=T('panzer','#7a46b4',.0062,7000,True,.40,src='#8a4aa8',tau=.022)
s.add(ell((0,.335,.010),(.195,.135,.215)),'body').add(ell((0,.345,.285),(.155,.130,.140)),'head',.03)
for a in (-.5,.5): s.groove(tube([(0,.470,.02),(.10*1,.440,.02+a*.14),(.17,.380,.02+a*.2)],[.001]*3,7),.008,.009)
auge(s,T,E,ER,.008,(-.65,1,0),.034,'#eaffc8',.013)
gl=T('glut','#8dffb0',.0052,2600,True,.2,0,.95,src='#8affc0'); gl.add(ell((.128,.440,.330),(.024,.024,.020)),'head',0).add(ell((.040,.472,.345),(.017,.017,.014)),'head',0).add(ell((.140,.395,.345),(.015,.015,.013)),'head',0)
ch=T('klauen','#2c1a40',.0056,1700,True,.25,src='#1a0f22'); ch.add(ell((.050,.285,.385),(.048,.062,.050)),'head',0).add(tube([(.052,.265,.415),(.060,.205,.430),(.030,.150,.418)],[.030,.022,.003],7),'head',.01)
gl.add(ell((.030,.138,.418),(.012,.016,.012)),'head',0).add(ell((.032,.108,.418),(.007,.011,.007)),'head',0)
s.add(tube([(.095,.285,.350),(.145,.235,.440),(.125,.150,.500)],[.026,.024,.016],7),'head',.014) # Taster
# ---------- Beine ----------
K=[((.150,.345,.130),(.365,.625,.405),(.480,.190,.600),(.515,.0,.620)),((.160,.345,.042),(.490,.645,.155),(.665,.200,.225),(.735,.0,.235)),((.160,.345,-.050),(.490,.645,-.145),(.670,.200,-.215),(.740,.0,-.220)),((.150,.345,-.143),(.375,.625,-.405),(.490,.190,-.590),(.535,.0,-.610))]
for i,(a,b,c_,d) in enumerate(K):
    bn=f'l{i}*'; a,b,c_,d=V(*a),V(*b),V(*c_),V(*d); m=(a+b)/2+V(0,.045,0); s.add(tube([tuple(a),tuple(m),tuple(b)],[.044,.052,.036],9),bn,.02).add(tube([tuple(b),tuple((b+c_)/2+V(.030,.03,0)),tuple(c_)],[.036,.041,.026],9),bn,.008)
    ch.add(tube([tuple(c_),tuple((c_+d)/2+V(.014,0,0)),tuple(d)],[.030,.022,.003],7),bn,0); gl.add(reif(tuple(b),nz(c_-a),.034,.0135),bn,0).add(reif(tuple(c_),nz(d-b),.026,.0105),bn,0)
    o=nz(b-a); 
    for t_ in (.45,.78): q=a+(b-a)*t_+V(0,.045,0); ch.add(tube([tuple(q),tuple(q+V(.018,.052,0)+o*.02)],[.013,.002],4),bn,0)
# ---------- Hinterleib mit Totenkopf ----------
ab=T('leib','#4a2a86',.0072,4200,True,.48,src='#5a3078',tau=.03); AC=V(0,.490,-.440); ab.add(ell(tuple(AC),(.285,.255,.345),rot(.16,0,0)),'abd').add(ell((0,.380,-.180),(.085,.075,.090)),'abd',.05).add(tube([(0,.450,-.740),(0,.430,-.830)],[.060,.012],4),'abd',.03)
for zz in (-.30,-.42,-.54,-.65): ab.groove(custom(lambda p,zz=zz:np.abs(p[...,2]-zz+.25*np.abs(p[...,0])),(0,.49,zz),.34),.009,.012)
kn=T('knochen','#efe4c4',.0062,2400,True,.5,src='#d9ceb0'); R_=rot(-.62,0,0); SC=V(0,.668,-.375) # Schädelmaske liegt schräg auf dem Rücken, Blick nach vorn oben
def sch(x,y,zz): return tuple(SC+R_@V(x,y,zz))
kn.add(ell(sch(0,.035,.010),(.155,.130,.085),R_),'abd').add(ell(sch(0,-.095,.022),(.092,.070,.066),R_),'abd',.04).add(ell(sch(.098,-.030,.030),(.048,.036,.050),R_),'abd',.03)
kn.cut(ell(sch(.064,.018,.090),(.046,.046,.060),R_),.010).cut(ell(sch(.0,-.052,.088),(.017,.026,.040),R_),.006)
for x in (0,.034): kn.cut(ell(sch(x,-.140,.075),(.0055,.034,.040),R_),.004)
gl.add(ell(sch(.064,.016,.062),(.027,.027,.014),R_),'abd',0)
ha=T('haar','#b88af0',.0062,2200,True,.8,src='#8a4aa8')
rn=np.random.default_rng(3)
for i in range(22): a=rn.uniform(.25,1.5); ph=rn.uniform(-1,1); q,g=ab.auf((.285*np.sin(a),.49+.25*np.cos(a),-.47+ph*.25)); ha.add(tube([tuple(q-g*.01),tuple(q+g*.030+V(0,0,-.018)),tuple(q+g*.045+V(0,0,-.060))],[.012,.010,.002],5),'abd',0)
for i in range(6): a=.3+i*.22; q,g=s.auf((.19*np.sin(a),.335+.13*np.cos(a),-.02+.03*(i%2))); ha.add(tube([tuple(q-g*.01),tuple(q+g*.026+V(0,0,-.012)),tuple(q+g*.036+V(0,0,-.046))],[.011,.009,.002],5),'body',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('panzer','leib'): c=lay(c,(1-q)*.45,(.55,.48,.70)); c=lay(c,q*.28,(1.3,1.2,1.2))
    if n=='leib': c=np.where((np.abs(np.sin(z_*13+x*6))>.965)&(x>.14),np.array([.48,.95,.66]),c)
    elif n=='knochen': c=lay(c,(1-np.clip(no@np.array([0,.8,.55]),0,1)[:,None])*.55,(.62,.48,.60))
    elif n=='panzer': c=lay(c,blob(p,tuple(E),(.08,.07,.08))*.4,(.6,.5,.7))
    return c
auge=lambda p:augen(p,E,ER,'#4ae86a',(-.08,-.02,1),.20,'#f2ffd0',3.2)
OFFEN=set()
STOFF=dict(panzer='horn',glut='glut',klauen='horn',leib='horn',knochen='horn',haar='haar')
DICHTE=dict(auge=1.5,glut=.6)
wichtig=lambda p:(p[:,2]>.24)&(p[:,1]>.22)&(np.abs(p[:,0])<.17)
SCHATTEN=(.14,.10,.24)
