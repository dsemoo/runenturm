# Socks (Boss Pillow Fort): gestrickte Riesensocke als Schlange. Maschen als echtes Relief, Reißverschluss als Gebiss, ein Knopfauge hängt am Faden, Wollkamm, Flicken, Bündchen als Schwanz
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a)
CP=np.array([(0,2.000,.420),(0,1.700,.400),(0,1.365,.330),(0,1.000,.240),(0,.680,.080),(0,.500,-.250),(0,.455,-.595),(0,.455,-1.19),(0,.450,-1.785),(0,.445,-2.38),(0,.440,-2.975),(0,.430,-3.57),(0,.410,-4.165),(0,.390,-4.76),(0,.400,-5.20)],F)
CR=np.array([.500,.500,.500,.530,.590,.600,.585,.555,.520,.480,.435,.385,.335,.285,.255],F); CB=['n2','n2','n1','n1','b0','b0','b1','b2','b3','b4','b5','b6','b7','b8']; SL=np.r_[0,np.cumsum(ln(CP[1:]-CP[:-1]))]
MZ=24; RW=.105
def masche(a,s): # V-Maschen: a Winkel, s Länge am Strang
    x=((a*MZ/(2*pi))%1)-.5; v=s/RW+np.abs(x)*1.1; return .020*np.abs(np.sin(v*pi))**.7*np.clip(np.minimum(np.abs(x)*9,(.5-np.abs(x))*9),0,1)**.6
def lage(p): # Bogenlänge und Winkel des nächsten Punkts auf der Mittellinie
    best=np.full(p.shape[:-1],9.,F); s=np.zeros_like(best); a=np.zeros_like(best)
    for i in range(len(CP)-1):
        u=CP[i+1]-CP[i]; L=float(ln(u)); u=u/L; q=p-CP[i]; h=np.clip(q@u,0,L); w=q-h[...,None]*u; d=ln(w)/CR[i]; m=d<best; n_=np.cross(u,V(1,0,0)); best=np.where(m,d,best); s=np.where(m,SL[i]+h,s); a=np.where(m,np.arctan2(w[...,0],w@n_),a)
    return s,a
def glied(i):
    A,B=CP[i],CP[i+1]; u=B-A; L=float(ln(u)); u=u/L; n_=np.cross(u,V(1,0,0))
    def f(p):
        q=p-A; h=np.clip(q@u,0,L); w=q-h[...,None]*u; l=ln(w); r=CR[i]+(CR[i+1]-CR[i])*h/L; s=SL[i]+h; return l-r-masche(np.arctan2(w[...,0],w@n_),s)*np.clip(1-np.abs(l-r)*4,0,1)
    return custom(f,tuple((A+B)/2),L/2+max(CR[i],CR[i+1])+.03)
# ---------- Strickleib ----------
s=T('strick','#e4503f',.0165,13000,False,.88,src='#e8574a',tau=.07)
for i in range(len(CP)-1): s.add(glied(i),CB[i],.05)
def kopf(c,r,R): # Strickkuppel: Maschen laufen zur Spitze
    c=V(*c); r=V(*r); rm=float(r.min())
    def f(p): q=(p-c)@R; g=q/r; l=ln(g); a=np.arctan2(q[...,0],q[...,1]); return (l-1)*rm-masche(a,q[...,2]*.9+3)*np.clip(1-np.abs(l-1)*3,0,1)
    return custom(f,tuple(c),float(r.max())+.03)
s.add(kopf((0,2.270,.560),(.560,.430,.740),rot(-.06,0,0)),'head',.09)
for z_ in (-5.18,-5.25,-5.32): s.add(reif((0,.400+.01*(z_<-5.3),z_),V(0,0,1),.245+.02*(z_<-5.3),.050),'b8',.02) # Bündchen
k=T('kiefer','#3c86d4',.0140,3200,False,.86,src='#3f8ad0'); k.add(kopf((0,1.815,.760),(.480,.165,.610),rot(.26,0,0)),'jaw',0)
fu=T('futter','#2f6cc0',.0135,1700,False,.9,src='#3f8ad0'); fu.add(ell((0,2.060,.800),(.480,.100,.490),rot(.04,0,0)),'head',0)
ga=T('gaumen','#ff8fa2',.0130,900,False,.5,src='#ff8a9a'); ga.add(ell((0,1.945,.700),(.410,.070,.480),rot(.24,0,0)),'jaw',0)
zu=T('zunge','#ff5f86',.0100,1100,False,.55,src='#ff5a7a'); zu.add(tube([(0,1.960,.900),(0,1.930,1.250),(0,1.860,1.520),(.02,1.720,1.620)],[.130,.120,.100,.080],13,((0,1,.25),.20)),'jaw',0).add(tube([(.02,1.730,1.615),(.100,1.600,1.640),(.130,1.500,1.600)],[.060,.048,.006],8,((0,.2,1),.35)),'jaw',.02).add(tube([(.01,1.730,1.615),(-.050,1.600,1.630),(-.100,1.510,1.640)],[.060,.048,.006],8,((0,.2,1),.35)),'jaw',.02)
# ---------- Reißverschlusszähne ----------
me=T('zipper','#e8ecf4',.0085,3600,False,.18,1,src='#ffffff'); ba=T('band','#26304f',.0105,1900,False,.8,src='#2a2438')
bog=lambda a,rx,rz,c:V(np.sin(a)*rx,c[1]-.10*np.cos(a)*0,c[2]+np.cos(a)*rz)
for bo_,c,rx,rz,y0,dy in (('head',(0,0,.640),.530,.700,2.105,-1),('jaw',(0,0,.700),.470,.690,2.000,1)):
    al=np.linspace(-1.75,1.75,17); P=[V(np.sin(a)*rx,y0+(.050*np.cos(a) if dy<0 else -.215*np.cos(a)+.005),c[2]+np.cos(a)*rz) for a in al]; ba.add(tube([tuple(q) for q in P],[.030]*17,30),bo_,0)
    for i in range(17): q=P[i]; o=V(np.sin(al[i]),0,np.cos(al[i])); R=rot(0,float(al[i]),0); L=(.060 if dy<0 else .050)+.030*(i in(5,11)); me.add(box(tuple(q+V(0,dy*L*.80,0)+o*.010),(.036,L,.030),.012,R),bo_,0).add(ell(tuple(q+V(0,dy*L*1.72,0)+o*.010),(.048,.034,.040)),bo_,.008)
go=T('gold','#f0a92c',.0085,1500,False,.20,1,src='#ffd86a'); q=V(-.560,2.090,.560); go.add(box(tuple(q),(.040,.075,.060),.02,rot(0,-1.5,0)),'head',0).add(reif(tuple(q+V(-.03,-.110,0)),V(1,0,0),.045,.014),'head',0).add(box(tuple(q+V(-.035,-.255,.01)),(.014,.110,.045),.012,rot(.15,0,-.08)),'head',0) # Zipper hängt am Mundwinkel
# ---------- Knopfaugen ----------
kn=[T('knopf','#31304a',.0080,1600,False,.22,src='#2a2438'),T('knopf2','#5f86f0',.0080,1300,False,.22,src='#5a7ae0')]; fa=T('faden','#ffd23a',.0070,1500,False,.6,src='#ffe23a'); gu=T('glut','#ff4a4a',.0080,500,False,.2,0,1.0,src='#ff4a5a')
def knopf(t,c,n,r,bo_): # Rand, vertiefte Mitte, vier Löcher, Fadenkreuz
    c=V(*c); n=nz(V(*n)); u=nz(np.cross(V(0,1,0),n)); v=np.cross(n,u); R=np.stack([u,v,n],1); t.add(zyl(tuple(c),tuple(n),r,r*.94,.042,.014),bo_,0).add(reif(tuple(c+n*.040),n,r*.86,.030),bo_,.008)
    for a in range(4): b=a*pi/2+pi/4; h=c+R@V(np.cos(b)*r*.34,np.sin(b)*r*.34,0); t.cut(cap(tuple(h-n*.2),tuple(h+n*.2),r*.135),.006)
    gu.add(zyl(tuple(c-n*.030),tuple(n),r*.66,r*.66,.016,.005),bo_,0)
    for a in (0,1): b=a*pi/2+pi/4; d=R@V(np.cos(b),np.sin(b),0)*r*.34; fa.add(tube([tuple(c-d-n*.01),tuple(c-d*.6+n*.060),tuple(c+d*.6+n*.060),tuple(c+d-n*.01)],[r*.075]*4,9),bo_,0)
knopf(kn[0],(.300,2.625,.900),(.34,.62,.72),.205,'head'); knopf(kn[1],(-.395,2.470,1.060),(-.55,.25,.80),.160,'head')
fa.add(tube([(-.300,2.600,.920),(-.360,2.585,.990),(-.400,2.500,1.060)],[.014]*3,8),'head',0).add(tube([(-.260,2.630,.880),(-.220,2.690,.900),(-.250,2.710,.960)],[.012,.012,.008],7),'head',0)
br=T('braue','#8a2030',.0095,900,False,.85,src='#7a2030')
for sd,y0 in ((1,2.760),(-1,2.660)): br.add(tube([(sd*.080,y0-.055,1.010),(sd*.250,y0+.085,.930),(sd*.470,y0+.090,.760)],[.045,.062,.028],11),'head',.01)
# ---------- Wollkamm und Zöpfe ----------
wo=[T(f'wolle{i}',c,.0115,2600,False,.85,src=s_) for i,(c,s_) in enumerate((('#ffc63a','#ffc83a'),('#ff7fbe','#ff8ac0'),('#55c48a','#5ac08a')))]
for j in range(4):
    for i in range(5):
        x=(i-2)*.100; z0=.600-j*.170; y0=2.700-.35*x*x-.02*j*j; L=.40+.07*((i*3+j)%3)-.03*j; t=wo[(i+j)%3]; w=.035*(-1)**(i+j); t.add(tube([(x,y0-.05,z0),(x*1.5+w,y0+L*.42,z0-.02),(x*2.1-w,y0+L*.85,z0-.10),(x*2.9+w,y0+L*.98,z0-.26-.04*j),(x*3.1,y0+L*.72,z0-.36-.04*j)],[.052,.052,.050,.046,.030],15,None,.22,3,tw=2.5),'head',.004)
# ---------- Ferse, Flicken, Stopfnaht ----------
fe=T('flicken','#ffc83a',.0110,2600,False,.82,src='#ffc83a',tau=.05); nh=T('naht','#fff2dc',.0080,2200,False,.7,src='#fff0d8')
def flicken(i,a,sz,dr,t): # Stoffstück auf dem Strang, mit Stichen ringsum
    s0=i; j=int(np.searchsorted(SL,s0)-1); u=nz(CP[j+1]-CP[j]); h=s0-SL[j]; c=CP[j]+u*h; r=CR[j]+(CR[j+1]-CR[j])*h/(SL[j+1]-SL[j]); n_=np.cross(u,V(1,0,0)); o=V(1,0,0)*np.sin(a)+n_*np.cos(a); w=np.cross(u,o); bo_=CB[j]
    def f(p): q=p-c; x=q@u; aa=np.arctan2(q@w,q@o); y=aa*r; X=x*np.cos(dr)-y*np.sin(dr); Y=x*np.sin(dr)+y*np.cos(dr); l=ln(q-x[...,None]*u); return smax(np.abs(l-r-.020)-.016,np.maximum(np.abs(X),np.abs(Y))-sz,.014)
    t.add(custom(f,tuple(c),r*1.05+sz),bo_,0)
    for k_ in range(16):
        g=(k_%4-1.5)*sz*.50; X,Y=((sz,g),(g,sz),(-sz,g),(g,-sz))[k_//4]; dX,dY=((1,0),(0,1),(1,0),(0,1))[k_//4]
        def P(X,Y,e=.045): x=X*np.cos(dr)+Y*np.sin(dr); y=-X*np.sin(dr)+Y*np.cos(dr); aa=y/r; return tuple(c+u*x+(o*np.cos(aa)+w*np.sin(aa))*(r+e))
        nh.add(tube([P(X-dX*.055,Y-dY*.055,.030),P(X,Y,.060),P(X+dX*.055,Y+dY*.055,.018)],[.015]*3,6),bo_,0)
bl=T('flicken2','#55b0e8',.0110,1400,False,.82,src='#3f8ad0',tau=.05)
flicken(float(SL[7])+.20,.75,.190,.25,fe); flicken(float(SL[9])+.10,-.65,.170,-.3,bl); flicken(float(SL[2])+.10,-1.05,.150,.2,bl); flicken(float(SL[11])+.1,.5,.130,.5,fe)
for i in range(7): z0=-1.05-.060*i; x=-.22+.03*np.sin(i*2.); nh.add(tube([(x-.075,.455+.565,z0),(x,.455+.600,z0),(x+.075,.455+.585,z0)],[.016]*3,6),'b1',0)
for i,(x,zz,bo_) in enumerate(((.25,-2.75,'b4'),(-.15,-3.95,'b6'),(.05,-4.75,'b7'))): # Wollknötchen
    for k_ in range(4): br.add(ell((x+.05*np.cos(k_*2.),.455+CR[9]*(.93-.12*i)+.02*(k_%2),zz+.05*np.sin(k_*2.)),.034),bo_,.01)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1)
    if n=='strick':
        s_,a=lage(p.astype(F)); s_=s_[:,None]; a=a[:,None]; kopf_=(y>1.98)|((p[:,2:3]>.95)); x=((a*MZ/(2*pi))%1)-.5; st=(np.floor(s_/RW/4+.0)%2)*(1-kopf_); c=c*(1-st)+np.array([1.,.93,.82])*st; duenn=(np.floor(s_/RW)%8==5)*(1-kopf_); c=c*(1-duenn)+np.array([.25,.53,.83])*duenn
        sp=np.clip((p[:,2:3]-1.020)/.03,0,1); c=c*(1-sp)+np.array([.24,.53,.83])*sp; fs=np.exp(-((p[:,1:2]-.72)/.30)**4-((p[:,2:3]+.50)/.30)**4)*(p[:,2:3]<-.15)*0; c=c*(1-fs)+np.array([1.,.78,.22])*fs; bu=np.clip((-5.12-p[:,2:3])/.03,0,1); c=c*(1-bu)+np.array([.24,.53,.83])*bu
        c=lay(c,(1-q)*.35,(.66,.58,.72))
    elif n in('kiefer','futter'): c=lay(c,(1-q)*.3,(.62,.62,.78))
    elif n in('flicken','flicken2'): k_=np.clip(np.sin(p[:,:1]*42)*np.sin(p[:,2:3]*42)*3+.1,0,1); c=lay(c,k_*.35,(.80,.62,.62)); c=lay(c,(1-q)*.3,(.72,.62,.72))
    elif n=='zunge': c=lay(c,np.exp(-(p[:,:1]/.018)**2)*.5,(.68,.42,.55))
    elif n.startswith('wolle'): c=lay(c,(1-q)*.35,(.70,.60,.72))
    return c
OFFEN={'strick','kiefer','futter'}
STOFF=dict(strick='stoff',kiefer='stoff',futter='stoff',gaumen='stoff',zunge='stoff',zipper='eisen',band='stoff',gold='gold',knopf='glatt',knopf2='glatt',faden='stoff',glut='glut',braue='stoff',wolle0='stoff',wolle1='stoff',wolle2='stoff',flicken='stoff',flicken2='stoff',naht='stoff')
DICHTE=dict(futter=.6,gaumen=.6)
wichtig=lambda p:(p[:,1]>1.85)&(np.abs(p[:,0])<.66)&(p[:,2]>.55)
SCHATTEN=(.24,.10,.20)
