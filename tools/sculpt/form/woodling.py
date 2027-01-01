# Woodling (Gegner): wütendes Stumpfkind. Aus dem gefällten Stumpf wächst ein neuer Trieb, Axtkerbe im Kopf, glühende Harzaugen, Astarme mit Blättern, Wurzelfüße
from mob import *
S,T=neu(); E=V(.098,.500,.200); ER=.058
s=T('rinde','#8a5a34',.0078,7600,True,.9,src='#8a5e34',tau=.03)
def stumpf(p): a=np.arctan2(p[...,0],p[...,2]); y=p[...,1]; l=np.hypot(p[...,0],p[...,2]); r=.205+.030*np.cos(a*5+.4)*.35+.090*np.clip((.26-y)/.16,0,1)**2*(.6+.4*np.cos(a*5))+.030*np.clip((y-.55)/.17,0,1)+.0075*np.sin(a*26+3*np.sin(y*9)); return smax((l-r)*.72,np.abs(y-.415)-.295,.022)
s.add(custom(stumpf,(0,.415,0),.45),'body',0).add(tube([(.016,.580,.200),(.098,.604,.208),(.178,.580,.165)],[.030,.040,.016],8),'body',.016)
auge(s,T,E,ER,.004,(-.72,1,0),.036,'#ffe9a0',bone='body')
s.cut(tube([(0,.340,.235),(.060,.325,.232),(.120,.365,.205)],[.034,.036,.010],8),.008); mu=T('mund','#2a1020',.0066,350,True,.5,src='#24160c'); mu.add(ell((0,.335,.165),(.125,.050,.045)),'body')
s.add(tube([(0,.465,.225),(0,.440,.290),(.0,.455,.345)],[.034,.026,.015],6),'body',.012) # Astnase
z=T('splitter','#f6d49a',.0052,500,True,.6,src='#e4bc82')
for x,o in ((.030,-1),(.080,-1),(.055,1)): z.add(tube([(x,.332-o*.036,.222-.6*x*x),(x,.332+o*.016,.230-.6*x*x)],[.018,.003],4),'body',0)
# ---------- Schnittfläche mit Ringen und Axtkerbe ----------
k=T('kern','#f0c484',.0074,1700,False,.7,src='#e4bc82',tau=.03); k.add(custom(lambda p:(lambda a,l:smax(l-.192-.008*np.cos(a*5+.4),np.abs(p[...,1]-.712)-.018,.008)*.9)(np.arctan2(p[...,0],p[...,2]),np.hypot(p[...,0],p[...,2])),(0,.712,0),.23),'body',0)
st=T('stahl','#7a88b8',.0068,1100,False,.35,1,src='#9aa4b4'); ho=T('stiel','#b06a34',.0064,500,False,.6,src='#7a4a24')
Q=V(-.110,.745,.035); D=nz((-.55,.75,.10)); Bx=nz(np.cross(D,V(0,0,1))); st.add(custom(lambda p:(lambda a,b,c_:smax(smax(np.abs(c_)-.034+.20*np.clip(-a,0,.2)*.9,np.abs(b)-(.085-.35*(a+.02)*(a>0)+.12*np.clip(-a,0,.1)),.006),np.abs(a+.005)-.085,.006)*.85)((p-Q)@D,(p-Q)[...,2],(p-Q)@Bx),tuple(Q),.15),'body',0)
ho.add(tube([tuple(Q+D*.050),tuple(Q+D*.050+V(.02,.02,-.14)),tuple(Q+D*.060+V(.01,.05,-.27))],[.024,.019,.024],7),'body',0)
# ---------- neuer Trieb ----------
g1=T('trieb','#5c9a34',.0062,700,False,.5,src='#5a8a34'); g1.add(tube([(.045,.715,-.02),(.060,.850,-.015),(.045,.970,-.02),(.060,1.060,-.02)],[.030,.022,.018,.014],11),'head',0)
bl=T('blatt','#7ade3a',.0064,4200,False,.5,src='#8ad04a',tau=.04)
def blatt(q,o,b,L,w,bo): q=V(*q); o=nz(o); b=nz(V(*b)-o*(V(*b)@o)); bl.add(tube([tuple(q),tuple(q+o*L*.30+b*L*.10),tuple(q+o*L*.65+b*L*.10),tuple(q+o*L-b*L*.06)],[w*.30,w,w*.80,.004],9,(tuple(b),.30)),bo,.0)
blatt((.060,1.055,-.02),(.75,.50,.15),(-.3,1,0),.330,.085,'head'); blatt((.055,1.050,-.02),(-.85,.40,-.05),(.3,1,0),.290,.080,'head'); blatt((.058,1.060,-.02),(.10,.60,.80),(0,1,-.5),.260,.072,'head'); blatt((.058,1.050,-.02),(-.05,.55,-.85),(0,1,.5),.270,.074,'head'); blatt((.050,.900,-.02),(.8,.35,.35),(-.2,1,0),.150,.044,'head')
bl_=T('bluete','#ff6ab0',.0060,800,False,.4,src='#ff7ae0')
for i in range(5): a=i*1.257; d=V(np.sin(a),.25,np.cos(a)); bl_.add(ell(tuple(V(.060,1.100,-.02)+d*.042),(.030,.020,.030)),'head',.004)
ge=T('glut','#ffc22a',.0056,500,False,.2,0,.8,src='#ffb03a'); ge.add(ell((.060,1.118,-.02),(.026,.022,.026)),'head',0)
# ---------- Arme, Beine ----------
s.add(tube([(.200,.500,.010),(.320,.520,.040),(.420,.470,.070),(.500,.520,.060)],[.052,.040,.038,.028],11,None,.12,3),'arm*',.02).add(tube([(.420,.470,.070),(.480,.445,.120),(.515,.465,.155)],[.030,.024,.008],6),'arm*',.01).add(tube([(.490,.512,.062),(.550,.500,.085),(.575,.515,.115)],[.024,.020,.007],6),'arm*',.008).add(tube([(.490,.512,.060),(.540,.560,.045),(.545,.605,.045)],[.024,.019,.007],6),'arm*',.008)
blatt((.340,.535,.030),(.3,1,-.2),(0,.2,1),.125,.040,'armL'); blatt((-.340,.535,.030),(-.3,1,-.2),(0,.2,1),.125,.040,'armR'); blatt((-.520,.560,.045),(-.6,.8,0),(0,.3,1),.130,.042,'armR')
s.add(cap((.140,.240,0),(.145,.090,.010),.072,.062),'leg*',.03)
for a in (-.9,.1,.9,2.2,3.7): s.add(tube([(.145,.075,.010),(.145+np.sin(a)*.085,.045,.010+np.cos(a)*.095),(.145+np.sin(a)*.140,.010,.010+np.cos(a)*.155)],[.044,.032,.007],7),'leg*',.014)
pi_=T('pilz','#ff5a3a',.0060,700,False,.4,src='#ff7a3a'); ps=T('pilzfuss','#fff0d8',.0056,300,False,.6,src='#e4bc82')
for a,y_,r in ((2.0,.430,.046),(2.35,.350,.036),(1.75,.335,.030)): d=V(np.sin(a),0,np.cos(a)); q=V(d[0]*.205,y_,d[2]*.205); pi_.add(custom(lambda p,q=q,r=r,d=d:(lambda e:smax((ln(e/V(1,.62,1))-r)*.7,-e[...,1]-.004,.006))(p-q-d*r*.4),tuple(q+d*r*.4),r*1.1),'body',0); ps.add(cap(tuple(q-d*.02-V(0,.012,0)),tuple(q+d*r*.35),r*.34),'body',0)
mo=T('moos','#6cc23a',.0080,1100,False,.95,src='#5fae3a')
for i in range(12): a=2.2+i*.16; mo.add(ell((np.sin(a)*.222,.690-.045*abs(np.sin(i*1.9)),np.cos(a)*.222),(.034,.034+.02*(i%3),.030)),'body',.016)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]; a=np.arctan2(p[:,:1],z_)
    if n=='rinde': c=lay(c,np.clip(np.sin(a*26+3*np.sin(y*9))*-.6,0,1)*.7,(.52,.44,.52)); c=lay(c,(1-q)*.3,(.68,.55,.62)); c=lay(c,blob(p,tuple(E),(.09,.08,.09))*.45,(.45,.35,.42)); c=lay(c,np.clip((.10-y)/.1,0,1)*.4,(.7,.85,.6))
    elif n=='kern': r_=np.hypot(p[:,:1]-.02,z_+.01); c=lay(c,(np.sin(r_*210+np.sin(a*3)*.8)>.15)*.5,(.78,.60,.48))
    elif n=='blatt': c=lay(c,(1-q)*.35,(.55,.72,.62)); c=lay(c,q*.15,(1.2,1.05,.9))
    elif n=='pilz': c=np.where((np.sin(p[:,:1]*190)*np.sin(z_*190+1)*np.sin(y*150)>.45),np.array([1.,.95,.85]),c)
    return c
auge=lambda p:augen(p,E,ER,'#ff8a14',(-.10,-.08,1),.18,'#ffe9a0')
OFFEN={'blatt','mund'}
STOFF=dict(rinde='holz',mund='haut',splitter='holz',kern='holz',stahl='eisen',stiel='holz',trieb='haut',blatt='haut',bluete='haut',glut='glut',pilz='haut',pilzfuss='haut',moos='haar')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,2]>.12)&(p[:,1]>.28)&(p[:,1]<.64)&(np.abs(p[:,0])<.21)
SCHATTEN=(.20,.10,.18)
