# Gummy (Gegner): Gummibärchen auf Zuckerschock. Glänzender Fruchtgummi, abgebissenes Ohr, Zuckerkristalle, Zähne aus Mandelsplittern
from mob import *
S,T=neu(); E=V(.108,.790,.195); ER=.058
s=T('gummi','#ff2f5e',.0080,7000,True,.08,src='#ff4a6a',tau=.04)
s.add(ell((0,.355,.0),(.262,.285,.232)),'body').add(ell((0,.300,.080),(.205,.200,.190)),'body',.05)
s.add(ell((0,.760,.0),(.275,.235,.225)),'head',.05).add(ell((0,.680,.170),(.135,.090,.110)),'head',.05)
s.add(ell((.195,.955,-.010),(.100,.100,.070)),'head',.03).cut(ell((.198,.965,.060),(.055,.055,.040)),.02)
s.cut(tube([(.145,.872,.20),(.190,.850,.17)],[.004,.004],3),.006)
s.add(tube([(.012,.862,.198),(.100,.882,.200),(.180,.850,.145)],[.030,.044,.020],8),'head',.022); auge(s,T,E,ER,.004,(-.70,1,0),.036,'#fff6f0')
s.cut(tube([(0,.650,.285),(.060,.642,.272),(.105,.662,.235)],[.030,.030,.010],8),.010)
s.add(tube([(.230,.470,.020),(.360,.445,.060),(.455,.440,.150)],[.100,.092,.088],8),'arm*',.05).add(ell((.460,.442,.180),(.088,.080,.085)),'arm*',.02)
for x in (-.045,0,.045): s.groove(cap((.460+x,.500,.230),(.460+x,.440,.275),.001),.012,.009)
s.add(ell((.155,.110,.070),(.125,.105,.170)),'leg*',.05); s.cut(ell((.155,.120,.255),(.070,.065,.030)),.012)
for yy in (.20,.28,.36): s.groove(tube([(0,yy,.27),(.10,yy+.01,.245),(.16,yy+.03,.19)],[.001]*3,7),.009,.011)
mu=T('mund','#6a0a2a',.0070,400,True,.4,src='#5a1a3a'); mu.add(ell((0,.650,.215),(.105,.042,.050)),'head')
z=T('mandel','#fff0cf',.0052,600,True,.45,src='#ffffff'); z.add(tube([(.030,.682,.285),(.031,.640,.298)],[.020,.004],4,((0,0,1),.6)),'head',0).add(tube([(.078,.680,.266),(.080,.634,.278)],[.020,.004],4,((0,0,1),.6)),'head',0).add(tube([(.054,.616,.276),(.055,.652,.286)],[.018,.004],4,((0,0,1),.6)),'head',0)
he=T('bauchherz','#ff9ab4',.0075,900,True,.10,src='#ffa0b4'); he.add(custom(lambda p:(lambda q:smax(np.sqrt((q[...,0]*.95)**2+(q[...,1]-.55*np.sqrt(np.abs(q[...,0])+.001)*.32)**2)-.078,np.abs(q[...,2]-.0)-.05,.01))(p-V(0,.375,.245)),(0,.38,.245),.14),'body',0)
# Bissstelle am rechten Ohr, Zuckerguss als Haartolle
s2=S['gummi']; bi=T('zucker','#ffffff',.0056,3600,False,.35,src='#ffd0dc'); rn=np.random.default_rng(8)
for i in range(70):
    a=rn.uniform(0,2*pi); v=rn.uniform(-.2,1); d=V(np.sin(a)*np.sqrt(1-v*v),v,np.cos(a)*np.sqrt(1-v*v)); hd=i%3>0; c=(0,.76,0) if hd else (0,.36,0); q,g=s.auf(tuple(V(*c)+d*V(.27,.24,.22)),.004)
    if hd and q[2]>.10 and q[1]<.90: continue
    if not hd and q[2]>.13: continue
    r_=rn.uniform(.010,.017); bi.add(box(tuple(q),(r_,r_,r_),.003,rot(*rn.uniform(0,3,3))),'head' if hd else 'body',0)
sw=T('creme','#8affd0',.0068,1800,False,.3,src='#7ae0b0'); P=[];r=[]
for i in range(25): u=i/24; a=u*2*pi*2.3; k=.085*(1-u)+.004; P.append((-.01+np.sin(a)*k,.985+.150*u,-.010+np.cos(a)*k)); r.append(.050*(1-u)**.8+.006)
sw.add(ell((-.01,.975,-.01),(.120,.035,.110)),'head',0).add(tube(P,r,44),'head',.010)
ki=T('kirsche','#d81a3a',.0056,400,False,.1,src='#e02a4a'); ki.add(ell((-.012,1.165,-.010),(.042,.040,.042)),'head'); st=T('stiel','#5a8a2a',.0050,200,False,.6,src='#3a7a2a'); st.add(tube([(-.012,1.195,-.010),(.000,1.240,-.012),(.030,1.275,-.01)],[.009,.007,.009],6),'head',0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='gummi': c=lay(c,(1-q)*.45,(.80,.35,.72)); c=lay(c,np.clip(1-no[:,2:3]**2-up**2,0,1)*.35,(1.05,2.2,1.5)); c=lay(c,blob(p,tuple(E),(.09,.08,.09))*.4,(.62,.3,.5)); c=lay(c,(x>.43)*.25,(1.05,1.9,1.5)); c=lay(c,np.clip((.14-y)/.14,0,1)*.3,(1.05,1.8,1.2))
    elif n=='creme': c=lay(c,(1-q)*.35,(.6,.75,.95))
    return c
auge=lambda p:augen(p,E,ER,'#ffd01e',(-.12,-.08,1),.22,'#fff6f0')
OFFEN={'mund'}
STOFF=dict(gummi='glatt',mund='haut',mandel='horn',bauchherz='glatt',zucker='stein',creme='glatt',kirsche='glatt',stiel='holz')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,2]>.12)&(p[:,1]>.58)&(p[:,1]<.90)&(np.abs(p[:,0])<.21)
SCHATTEN=(.24,.08,.20)
