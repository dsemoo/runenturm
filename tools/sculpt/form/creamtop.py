# Creamtop (Boss Zuckerturm): gefräßiges Törtchen. Teigmaul mit Kandiszähnen über eingerissenem Papierförmchen, Sahneturban aus einer Spirale, Zuckerstangen-Hörner, angebissene Kirsche, Karamellpranken
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.355,1.610,.905); ER=.165
win=lambda p:np.arctan2(p[...,0],p[...,2])
# ---------- Teig mit Maul ----------
t=T('teig','#c07a3e',.0145,6500,True,.60,src='#b8683a',tau=.05)
t.add(custom(lambda p:smax((np.hypot(p[...,0],p[...,2])-(.760+.190*np.clip((p[...,1]-.27)/1.0,0,1.2)))*.97,np.maximum(.300-p[...,1],p[...,1]-1.300),.12),(0,.80,0),1.20),'body',0)
t.add(ell((0,1.310,0),(1.050,.190,1.040)),'body',.08) # Pilzrand des Gebäcks
MX=lambda x:.930+.16*x*x # Mundlinie, an den Seiten hochgezogen
t.cut(custom(lambda p:(ln(np.stack([p[...,0]/.620,(p[...,1]-MX(p[...,0]))/.235,(p[...,2]-.98)/.420],-1))-1)*.235,(0,.98,.95),.70),.05)
LO=[(x,MX(x)+s_*.250*np.sqrt(max(0,1-(x/.64)**2))) for s_,xs in ((1,(0,.20,.42,.58,.645)),(-1,(.58,.42,.20,0))) for x in xs]
t.add(tube([(x,y,np.sqrt(max(.1,(.885+.10*(y-.7))**2-x*x))) for x,y in LO],[.085,.085,.080,.070,.062,.070,.080,.088,.090],26),'body',.05)
mu=T('mund','#4a1028',.0150,700,True,.45,src='#3a1420'); mu.add(ell((0,.950,.560),(.600,.300,.160)),'body',0)
zu=T('zunge','#ff5f86',.0120,700,True,.30,src='#ff5a7a'); zu.add(tube([(0,.760,.600),(0,.790,.830),(0,.735,1.010),(0,.600,1.085),(0,.500,1.070)],[.230,.240,.215,.170,.060],13,((0,.6,1),.34)),'body',0).groove(tube([(0,.86,.70),(0,.86,.92),(0,.77,1.10),(0,.60,1.15)],[.001]*4,10),.030,.024)
z=T('zahn','#fff3dc',.0095,2600,True,.14,src='#ffffff')
for i,(x,L) in enumerate(((.075,.150),(.215,.215),(.350,.150),(.470,.120))): y=MX(x)+.230*np.sqrt(1-(x/.66)**2)-.01; zz=np.sqrt(.915**2-x*x)-.03; z.add(tube([(x,y,zz),(x*1.02,y-L*.55,zz+.018),(x*1.03,y-L,zz+.004)],[.066,.050,.006],7,((.3,0,1),.72)),'body',0)
for i,(x,L) in enumerate(((.150,.130),(.290,.170),(.420,.110))): y=MX(x)-.225*np.sqrt(1-(x/.66)**2)+.01; zz=np.sqrt(.885**2-x*x)-.02; z.add(tube([(x,y,zz),(x*1.02,y+L*.55,zz+.02),(x*1.02,y+L,zz+.008)],[.056,.042,.005],7,((.3,0,1),.72)),'body',0)
# ---------- Papierförmchen, vorn vom Maul heruntergerissen ----------
pa=T('papier','#ff6aa6',.0130,7500,False,.55,src='#ff7ab0',tau=.05)
def rand(a): return 1.150-.620*np.exp(-(a/.62)**4)+.045*np.abs(((a*9/pi)%1)-.5)*2+.06*np.exp(-((np.abs(a)-.86)/.10)**2)
def falten(p): a=win(p); y=p[...,1]; r=np.hypot(p[...,0],p[...,2]); R=.800+.215*np.clip((y-.24)/1.0,0,1.1)+.032*np.abs(np.abs(((a*13/pi)%1)*2-1)*2-1)+.10*np.clip(1.0-np.abs(np.abs(a)-.80)/.16,0,1)*np.clip((y-.82)*3,0,1); return smax(np.abs(r-R)*.80-.017,np.maximum(.215-y,(y-rand(a))*.7),.012)
pa.add(custom(falten,(0,.70,0),1.25),'body',0).add(custom(lambda p:smax(np.hypot(p[...,0],p[...,2])-.800,np.abs(p[...,1]-.235)-.022,.01),(0,.235,0),.84),'body',.01)
# ---------- Sahne: eine einzige Spirale ----------
sa=T('sahne','#ffb3d4',.0165,9500,False,.28,src='#ff8ac4',tau=.06); n_=62; W_=np.linspace(0,1,n_); AW=-2.1+W_*3.55*2*pi
HX=[(np.sin(a)*(.800*(1-w)**.86+.02),1.500+1.230*w**.96,np.cos(a)*(.800*(1-w)**.86+.02)) for a,w in zip(AW,W_)]
sa.add(ell((0,1.560,0),(.960,.300,.950)),'head').add(saeule_:=ell((0,1.950,0),(.560,.700,.560)),'head',.06).add(tube(HX,list(.300-.215*W_),n_*2,None,.16,7,tw=.9),'head',.035)
sa.add(tube([HX[-1],(.02,2.820,.05),(.10,2.930,.02)],[.085,.060,.006],8),'head',.04)
for a,L,r in ((-.95,.34,.105),(.0,.10,.100),(1.00,.26,.110),(1.9,.38,.120),(2.9,.30,.110),(-2.1,.34,.115)): d_=V(np.sin(a),0,np.cos(a)); sa.add(tube([tuple(d_*.92+V(0,1.520,0)),tuple(d_*1.035+V(0,1.370,0)),tuple(d_*1.030+V(0,1.340-L*.7,0)),tuple(d_*1.010+V(0,1.330-L,0))],[r,r*.95,r*.86,r*1.02],10),'head',.06) # Kleckse laufen herunter
sa.add(ell((0,1.600,.600),(.640,.270,.400)),'head',.09)
for sd in (1,-1): e_=V(sd*E[0],E[1],E[2]); sa.cut(ell(tuple(e_+V(0,0,.07)),(.172,.166,.170)),.03).add(lid(e_,ER,1,.020,(-.48*sd,1,-.02),.040),'head',.010).add(lid(e_,ER,0,.090,(.12*sd,-1,.10),.038),'head',.010)
br=T('glasur','#5b2a1c',.0120,2200,True,.20,src='#c83a7a'); br.add(tube([(.085,1.700,1.080),(.240,1.770,1.090),(.420,1.850,1.000),(.590,1.870,.820)],[.046,.080,.082,.030],13),'head',.03)
T('auge','#f2ffe0',.0100,900,True,.05,0,.30,src='#5ae08a').add(ell(tuple(E),ER),'head')
# ---------- Zuckerstangen-Hörner, Kirsche, Streusel ----------
HO=[(.560,1.860,.020),(.800,2.040,-.02),(.960,2.290,.000),(.960,2.560,.080),(.800,2.690,.170),(.660,2.610,.230)]; HR=[.110,.108,.100,.090,.078,.060]
ho=T('stange','#fff6ee',.0125,2600,True,.16,src='#ffffff'); ho.add(tube(HO,HR,20),'head',0); _H=curve(HO,90)
ki=T('kirsche','#d5142f',.0120,1700,False,.10,src='#e01a3a'); KI=V(-.03,2.980,-.02); ki.add(ell(tuple(KI),(.265,.245,.265)),'head',0).groove(tube([tuple(KI+V(.0,.25,.02)),tuple(KI+V(.16,.18,.16)),tuple(KI+V(.18,0,.19))],[.001]*3,7),.020,.026)
for q in ((.25,.10,.10),(.235,-.02,.16),(.20,.18,.12)): ki.cut(ell(tuple(KI+V(*q)),(.085,.085,.085)),.008)
kf=T('fruchtfleisch','#ffb08a',.0110,300,False,.3,src='#ff5a7a'); kf.add(ell(tuple(KI+V(.03,.01,.03)),(.190,.185,.185)),'head',0)
bl=T('blatt','#4f9a33',.0100,900,False,.45,src='#4a8a2a'); bl.add(tube([tuple(KI+V(0,.20,0)),tuple(KI+V(-.05,.40,-.02)),tuple(KI+V(-.20,.56,-.04))],[.030,.024,.034],9),'head',0).add(tube([tuple(KI+V(-.04,.36,0)),tuple(KI+V(.12,.44,.06)),tuple(KI+V(.28,.40,.08))],[.020,.085,.004],9,((-.2,1,0),.22)),'head',.01)
ST=[T(f'streusel{i}',c,.0095,900,False,.25,0,.12,src=s_) for i,(c,s_) in enumerate((('#ffd23a','#ffd23a'),('#35c6f4','#4ad0ff'),('#7ae05a','#6ae08a'),('#ffffff','#ffffff')))]
for i in range(56):
    w=.06+.84*((i*.618)%1); a=i*2.4; r=.800*(1-w)**.86+.02; y=1.500+1.230*w**.96; d_=V(np.sin(a),.35,np.cos(a)); R=(.300-.215*w); j=np.argmin([abs(((x-a+pi)%(2*pi))-pi)+4*abs(k/61-w) for k,x in enumerate(AW)]); c_=V(*HX[j]); o=nz(V(c_[0],.10,c_[2])*V(1,1,1)+V(0,.12+.3*np.sin(i*3.),0)); c_=c_+o*(.300-.215*W_[j])*.99
    if c_[2]>.62 and c_[1]<1.95 and abs(c_[0])<.72: continue
    q=nz(np.cross(o,V(np.sin(i*5.),np.cos(i*5.),.3))); ST[i%4].add(cap(tuple(c_-q*.050),tuple(c_+q*.050),.026),'head',0)
# ---------- Karamellarme, Schokofüße ----------
ar=T('karamell','#a65a24',.0125,5200,True,.22,src='#8a4a28',tau=.04)
ar.add(ell((.960,1.140,.100),(.200,.190,.190)),'arm*').add(tube([(.980,1.130,.100),(1.190,1.030,.170),(1.370,1.000,.280)],[.155,.130,.150],8),'arm*',.06).add(ell((1.500,1.010,.350),(.190,.170,.180)),'arm*',.06)
for i,(dy,dz) in enumerate(((.115,.02),(.0,.07),(-.115,.03))): ar.add(tube([(1.580,1.015+dy*.8,.400+dz*.4),(1.700,1.025+dy*1.25,.440+dz),(1.730,1.010+dy*1.3,.570+dz),(1.650,.995+dy*1.1,.640+dz)],[.085,.088,.080,.060],10),'arm*',.022)
ar.add(tube([(1.430,1.130,.440),(1.460,1.190,.570),(1.540,1.150,.680)],[.080,.082,.060],8),'arm*',.022)
ar.add(ell((.420,.230,.000),(.190,.200,.200)),'leg*',.05).add(tube([(.430,.110,-.140),(.440,.130,.080),(.450,.105,.330)],[.130,.170,.140],9),'leg*',.06); [ar.add(ell((.450+q*.110,.085,.440-.03*abs(q)),(.075,.082,.090)),'leg*',.030) for q in (-1,0,1)]
zg=T('zuckerguss','#fff2f6',.0110,2600,True,.24,src='#ffb8dc')
zg.add(reif((1.330,1.005,.255),nz(V(.8,-.14,.55)),.150,.060,.7),'arm*',0)
for i in range(7): a=i*2*pi/7; u1=nz(np.cross(V(.8,-.14,.55),V(0,1,0))); u2=nz(np.cross(u1,V(.8,-.14,.55))); d_=u1*np.cos(a)+u2*np.sin(a); q=V(1.330,1.005,.255)+d_*.160; zg.add(tube([tuple(q),tuple(q+nz(V(.8,-.14,.55))*(.07+.035*(i%3)))],[.050,.040],4,),'arm*',.02)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); a=np.arctan2(p[:,0],p[:,2])[:,None]
    if n=='teig': c=lay(c,np.clip((y-1.12)/.2,0,1)*.45,(.72,.60,.52)); c=lay(c,blob(p,(0,.95,.95),(.66,.34,.3),0)*.35,(1.25,1.3,1.35)); k_=np.clip(np.sin(p[:,:1]*19+p[:,1:2]*7)*np.sin(p[:,1:2]*23)*np.sin(p[:,2:3]*21+1)*6-3.2,0,1); c=c*(1-k_*.8)+np.array([.26,.11,.07])*k_*.8
    elif n=='papier': s_=np.clip(np.sin(a*13)*5+.5,0,1); c=c*s_+np.array([1.,.95,.93])*(1-s_); c=lay(c,np.clip((.55-y)/.4,0,1)*.35,(.72,.55,.72))
    elif n=='sahne': c=lay(c,np.clip((y-1.6)/1.2,0,1)*.65,(1.0,1.28,1.14)); c=lay(c,(1-q)*.40,(.98,.66,.84)); c=lay(c,blob(p,tuple(E),(.25,.24,.3))*.35,(.85,.45,.65))
    elif n=='stange':
        pp=p.copy(); pp[:,0]=np.abs(pp[:,0]); j=np.argmin(((pp[:,None]-_H[None])**2).sum(-1),1); ta=np.gradient(_H,axis=0)[j]; ta/=np.linalg.norm(ta,axis=1,keepdims=True); d_=pp-_H[j]; u1=np.cross(ta,[0,0,1.]); u1/=np.linalg.norm(u1,axis=1,keepdims=True)+1e-6; an=np.arctan2((d_*np.cross(ta,u1)).sum(1),(d_*u1).sum(1)); s_=np.clip(np.sin(an*2+j*.42)*4,0,1)[:,None]; c=c*(1-s_)+np.array([.91,.10,.26])*s_
    elif n=='karamell': c=lay(c,q*.35,(1.35,1.4,1.35)); c=lay(c,np.clip((.45-y)/.25,0,1)*.60,(.50,.42,.55))
    elif n=='zunge': c=lay(c,(1-q)*.3,(.8,.5,.7))
    return c
auge=lambda p:augen(p,E,ER,'#35c94e',(-.12,-.08,1),.24,'#fffbe8')
OFFEN={'papier','sahne'}
STOFF=dict(teig='stein',papier='stoff',sahne='haut',zunge='haut',zahn='glatt',glasur='glatt',stange='glatt',kirsche='glatt',fruchtfleisch='haut',blatt='leder',karamell='haut',zuckerguss='haut')
DICHTE=dict(auge=1.5,mund=.5,fruchtfleisch=.6,blatt=.7)
wichtig=lambda p:(p[:,2]>.62)&(p[:,1]>.62)&(p[:,1]<1.95)&(np.abs(p[:,0])<.72)
SCHATTEN=(.34,.10,.22)
