# Pincushion (Zwischenboss Pillow Fort): Igel aus Filz mit Samtnadelkissen als Panzer. Stecknadeln mit Glasköpfen als Stacheln, Fingerhut als Helm, Maßband als Schal, Scheren-Schwanz, Nähnadeln als Krallen
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.225,.985,1.205); ER=.105
# ---------- Filzkörper, Gesicht ----------
s=T('filz','#f0cf98',.0115,8000,True,.86,src='#f4dca8',tau=.04)
s.add(ell((0,.560,.060),(.820,.430,.920)),'body').add(ell((0,.800,.860),(.460,.400,.400)),'head',.10).add(tube([(0,.800,1.080),(0,.730,1.340),(0,.750,1.560)],[.290,.185,.105],9),'head',.07).add(ell((.240,.700,1.060),(.170,.150,.170)),'head',.06)
s.add(tube([(.030,1.100,1.330),(.190,1.165,1.290),(.380,1.120,1.130)],[.040,.058,.022],9),'head',.03).cut(ell(tuple(E+V(.01,0,.05)),(.122,.100,.110)),.018).add(lid(E,ER,1,.022,(-.52,1,-.02),.024),'head',.008).add(lid(E,ER,0,.060,None,.022),'head',.009)
s.add(ell((.455,1.095,1.000),(.175,.185,.070),rot(0,.45,-.35)),'head',.03).cut(ell((.478,1.100,1.062),(.115,.123,.055),rot(0,.45,-.35)),.02)
for i,zz in enumerate((.60,.18,-.24,-.66)):
    for L,sd in (('L',1),('R',-1)): pass
S['filz'].sym=True
pf=T('pfoten','#d9a468',.0105,5200,False,.84,src='#c89a68',tau=.03); nn=T('krallen','#dfe6f0',.0070,2200,False,.14,1,src='#dfe8f4')
for i,(zz,dz) in enumerate(((.60,.16),(.18,.05),(-.24,-.06),(-.66,-.17))):
    for sd,L in ((1,'L'),(-1,'R')):
        b=f'l{i}{L}'; pf.add(tube([(sd*.560,.560,zz),(sd*.800,.520,zz+dz*.5),(sd*.930,.300,zz+dz),(sd*.940,.120,zz+dz*1.15)],[.190,.175,.135,.120],12),b,0).add(ell((sd*.960,.080,zz+dz*1.2+.050),(.150,.090,.170)),b,.05)
        for q in (-1,0,1): pf.add(ell((sd*.965+q*.082,.072,zz+dz*1.2+.185-.03*abs(q)),(.056,.060,.066)),b,.02); nn.add(tube([(sd*.965+q*.085,.085,zz+dz*1.2+.225-.03*abs(q)),(sd*.965+q*.096,.075,zz+dz*1.2+.315-.03*abs(q)),(sd*.965+q*.100,.022,zz+dz*1.2+.380-.03*abs(q))],[.022,.016,.003],7),b,0)
na=T('nase','#3a1f2c',.0085,500,True,.18,src='#2a1c24'); na.add(ell((0,.800,1.640),(.105,.082,.078)),'head').add(ell((.050,.775,1.655),(.050,.045,.050)),'head',.02)
mu=T('mund','#5a1830',.0100,300,True,.5,src='#2a1c24'); mu.add(ell((0,.605,1.400),(.120,.040,.130),rot(-.15,0,0)),'head',0)
z=T('zahn','#fff6e0',.0075,700,False,.2,src='#fff6e0')
for x,zz,L in ((.055,1.515,.095),(-.055,1.515,.095),(.125,1.400,.110),(-.125,1.400,.110)): z.add(tube([(x,.655,zz),(x*1.05,.655-L*.6,zz+.012),(x*1.05,.655-L,zz)],[.034,.026,.005],6),'head',0)
uk=T('kiefer','#e2ba80',.0105,700,True,.86,src='#e0b888'); uk.add(tube([(0,.570,1.120),(0,.545,1.330),(0,.560,1.450)],[.140,.105,.045],9,((0,1,0),.55)),'head',0)
T('auge','#fff4ea',.0062,900,True,.05,0,.35,src='#ff3a5a').add(ell(tuple(E),ER),'head')
# ---------- Samtkissen ----------
KC=V(0,.960,-.120); KR=V(1.020,.800,1.080); SEG=8
ks=T('samt','#c92a55',.0150,8000,False,.62,src='#c83256',tau=.06)
def kissen(p): q=p-KC; g=q/KR; l=ln(g); a=np.arctan2(q[...,0],q[...,2]); w=np.abs(np.sin(a*SEG/2)); h=np.hypot(g[...,0],g[...,2]); return smax((l-1)*.80+.095*(1-w)**2.2*np.clip(h*1.5,0,1)+.13*np.exp(-(h/.17)**2)*(g[...,1]>0),.560-.10*np.clip(q[...,2],0,1)*0-p[...,1],.06)
ks.add(custom(kissen,tuple(KC),1.12),'abd',0)
ko=T('kordel','#f4bc3a',.0100,5200,False,.45,src='#ffd86a',tau=.04)
for i in range(SEG):
    a=i*2*pi/SEG; P=[]
    for t in np.linspace(.10,1.72,12): d=V(np.sin(t)*np.sin(a),np.cos(t),np.sin(t)*np.cos(a)); g=.905 if t>.3 else .885; P.append(tuple(KC+d*KR*g))
    ko.add(tube(P,[.030]*12,26,None,.35,3,tw=16),'abd',0)
RP=[(np.sin(a)*1.000,.585+.012*np.sin(a*8),-.120+np.cos(a)*1.055) for a in np.linspace(0,2*pi,41)]; [ko.add(tube(RP[i:i+6],[.052]*6,11,None,.35,3,tw=5.5),'abd',.004) for i in range(0,40,5)]
bt=T('blatt','#4fa04a',.0105,2200,False,.85,src='#6ae08a') # Filzblätter wie bei einer Erdbeere
for i in range(7): a=i*2*pi/7+.2; d=V(np.sin(a),0,np.cos(a)); q=KC+V(0,KR[1]*.895,0); bt.add(tube([tuple(q+V(0,.030,0)),tuple(q+d*.180+V(0,.055,0)),tuple(q+d*.340-V(0,.000,0)),tuple(q+d*.470-V(0,.060,0))],[.060,.110,.085,.008],9,((0,1,0),.26)),'abd',.012)
# ---------- Stecknadeln ----------
me=T('nadel','#dfe6f0',.0095,6500,False,.14,1,src='#e0e8f4'); PK=[T(f'perle{i}',c,.0115,2100,False,.06,0,.10,src=s_) for i,(c,s_) in enumerate((('#ffd21f','#ffe23a'),('#25b8f5','#4ad0ff'),('#fff4f6','#ffffff'),('#4fd86e','#6ae08a')))]
n_=46
for i in range(n_):
    v=.965-i/(n_-1)*.93; k_=np.sqrt(1-v*v); a=i*2.39996; d=V(np.sin(a)*k_,v,np.cos(a)*k_)
    if d[2]>.70 and v<.62: continue
    if v>.93: continue
    b=a*SEG/2/pi; q=KC+d*KR*.96; o=nz(V(d[0]/KR[0],d[1]/KR[1],d[2]/KR[2])+V(0,.16,-.22)); L=.56+.12*np.sin(i*4.); e_=q+o*L; me.add(cap(tuple(q-o*.10),tuple(e_),.022),'abd',0); PK[i%4].add(ell(tuple(e_),.088+.012*(i%3)),'abd',0)
# ---------- Fingerhut-Helm ----------
fh=T('fingerhut','#cfd4e2',.0100,3600,False,.22,1,src='#d0d8e4'); HC=V(0,1.210,.860); hx=nz(V(.10,1,-.16)); u_=nz(np.cross(V(0,0,1),hx)); w_=np.cross(u_,hx); HR=np.stack([u_,hx,w_],1)
def hut(p):
    q=(p-HC)@HR; y=q[...,1]; l=np.hypot(q[...,0],q[...,2]); r=.345-.20*np.clip(y,0,.5); d=smax(np.maximum(l-r,y-.400),-y-.06,.03); d=smax(smax(l-r,y-.400,.10),-y-.06,.02); a=np.arctan2(q[...,2],q[...,0]); gy=y/.072; gx=a*9/pi+.5*np.floor(gy); return d+.012*np.clip(1-((((gx%1)-.5)/.30)**2+(((gy%1)-.5)/.30)**2),0,1)*(y>.05)
fh.add(custom(hut,tuple(HC+hx*.17),.46),'head',0); go=T('gold','#f0a92c',.0090,2600,False,.20,1,src='#ffd86a'); go.add(reif(tuple(HC-hx*.045),hx,.352,.036),'head',0).add(reif(tuple(HC+hx*.050),hx,.340,.014),'head',0)
# ---------- Maßband-Schal ----------
mb=T('massband','#ffe08a',.0100,3200,False,.5,src='#ffd86a',tau=.04)
P=[(np.sin(a)*(.520),.700-.200*np.cos(a)*1.0+.13*(1-np.cos(a)),.640+np.cos(a)*.420) for a in np.linspace(-2.0,2.0,15)]; mb.add(tube(P,[.100]*15,30,((0,.55,1),.22)),'head',0)
mb.add(tube([(.280,.560,1.020),(.360,.400,1.060),(.330,.240,1.110),(.390,.120,1.180)],[.090,.092,.092,.085],12,((.2,.1,1),.20)),'head',.01).add(tube([(.240,.560,1.030),(.200,.420,1.090),(.230,.300,1.130)],[.085,.088,.080],9,((-.2,.1,1),.20)),'head',.01); mb.add(ell((.270,.575,1.050),(.085,.075,.065)),'head',.02)
# ---------- Scherenschwanz, Garnrolle, Flicken ----------
q=V(0,.780,-1.130)
for sd in (1,-1): me.add(tube([(sd*.020,.790,-1.080),(sd*.060,.840,-1.330),(sd*.150,.930,-1.620),(sd*.200,.970,-1.790)],[.055,.070,.050,.005],11,((0,1,.3),.24)),'body',0); go.add(reif((sd*.140,.700,-1.000),nz(V(sd*.2,1,.3)),.095,.030),'body',0)
go.add(zyl((0,.845,-1.250),(0,1,.25),.050,.050,.040),'body',0)
ho=T('holz','#b9783f',.0100,900,False,.55,src='#b9783f'); ga=T('garn','#25b8f5',.0095,1500,False,.7,src='#4ad0ff'); RC=V(-.800,.840,.420); ax=nz(V(.35,.15,1))
[ho.add(zyl(tuple(RC+ax*g),tuple(ax),.150,.150,.030,.012),'abd',0) for g in (-.145,.145)]
for i in range(8): ga.add(reif(tuple(RC+ax*(-.105+.030*i)),nz(ax+V(.05*(-1)**i,0,0)),.102,.022),'abd',.006)
ga.add(zyl(tuple(RC),tuple(ax),.100,.100,.120),'abd',0).add(tube([tuple(RC+V(-.10,.05,.02)),(-.960,.700,.460),(-.930,.520,.520),(-.990,.380,.560),(-.950,.250,.540)],[.016]*5,16),'abd',0)
nh=T('naht','#a8325a',.0080,1200,False,.7,src='#8a5a3a')
for i in range(7): y=1.120-.012*i*i; zz=1.27-.0*i; x=-.330+.022*i; nh.add(tube([(x-.05,.760-.045*i,1.185+.022*i),(x,.768-.045*i,1.225+.022*i),(x+.05,.745-.045*i,1.245+.022*i)],[.014]*3,6),'head',0)
for sd in (1,-1):
    for i in range(3): nh.add(cap((sd*(.16+.07*i),.720-.035*i,1.44-.05*i),(sd*(.34+.12*i),.735-.07*i+.04,1.48-.06*i),.009,.004),'head',0) # Schnurrhaare aus Garn
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=p[:,:1]; z_=p[:,2:3]
    if n=='filz': c=lay(c,(1-q)*.35,(.76,.64,.66)); c=lay(c,blob(p,(.27,.76,1.20),(.12,.09,.12))*.65,(1.08,.72,.72)); c=lay(c,blob(p,(0,.76,1.56),(.13,.12,.14))*.45,(.85,.62,.55)); c=lay(c,blob(p,tuple(E),(.17,.14,.15))*.45,(.68,.52,.56)); c=lay(c,blob(p,(.48,1.10,1.05),(.09,.10,.06))*.7,(1.05,.70,.72))
    elif n=='samt': c=lay(c,(1-q)*.45,(.50,.45,.72)); c=lay(c,np.clip((ln(no*np.array([1,.3,1]))-.5)*1.2,0,1)[:,None]*.30,(1.25,1.6,1.3)); a=np.arctan2(x,z_+.12); c=lay(c,((np.floor(a*SEG/(2*pi))%2)==0)*.40,(1.15,1.75,1.55))
    elif n=='massband': # Zentimeterstriche am Rand
        k_=np.arctan2(x,z_-.64)*.5; s_=np.where(y<.55,y,k_); t_=(np.abs(((s_/.050)%1)-.5)<.13)*1.; c=c*(1-t_*.85)+np.array([.20,.12,.16])*t_*.85; c=lay(c,(1-q)*.2,(.8,.7,.7))
    elif n=='pfoten': c=lay(c,(1-q)*.35,(.70,.58,.60)); r_=(np.abs(((y/.085)%1)-.5)<.10)*(y>.18); c=lay(c,r_*.35,(.72,.55,.55))
    return c
auge=lambda p:augen(p,E,ER,'#ff2f58',(-.10,-.10,1),.24,'#fff6ee')
OFFEN={'filz','samt','fingerhut','pfoten'}
STOFF=dict(filz='stoff',pfoten='stoff',krallen='eisen',nase='glatt',mund='haut',zahn='horn',kiefer='stoff',samt='stoff',kordel='stoff',blatt='stoff',nadel='eisen',perle0='glatt',perle1='glatt',perle2='glatt',perle3='glatt',fingerhut='eisen',gold='gold',massband='stoff',holz='holz',garn='stoff',naht='stoff')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,1]>.55)&(p[:,1]<1.18)&(np.abs(p[:,0])<.48)&(p[:,2]>1.02)
SCHATTEN=(.24,.10,.20)
