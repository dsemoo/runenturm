# Kraken (Endboss Coral Depths): König der Tiefe. Wuchtiger Mantel mit Leuchtflecken, Schiffsrad als Krone, zorniger Blick unter Wülsten, Schnabel, acht Fangarme mit Saugnäpfen, Ankerkette
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.440,2.215,.735); ER=.205; RX=rot(-.45,0,0); MC=V(0,3.060,-.330); ob=lambda a,y,h=1.:tuple(MC+RX@V(np.sin(a)*.83*h*np.sqrt(max(0,1-y*y)),y*1.13*h,np.cos(a)*.80*h*np.sqrt(max(0,1-y*y))))
# ---------- Mantel und Gesicht ----------
s=T('haut','#a8264e',.0180,9500,True,.38,src='#c83a6a',tau=.06)
s.add(ell(tuple(MC),(.830,1.130,.800),RX),'head').add(ell((0,2.060,.060),(.840,.560,.780)),'body',.16).add(ell((.420,2.120,.480),(.340,.300,.300)),'body',.12)
s.add(tube([(.030,2.420,.960),(.220,2.440,.980),(.460,2.530,.890),(.720,2.500,.620),(.800,2.340,.380)],[.070,.110,.125,.100,.040],16),'body',.05)
s.add(ell(tuple(E-V(.01,.02,.08)),(.275,.260,.200)),'body',.08).cut(ell(tuple(E+V(.01,0,.06)),(.214,.206,.200)),.03).add(lid(E,ER,1,.022,(-.50,1,-.02),.044),'body',.012).add(lid(E,ER,0,.105,None,.042),'body',.014)
s.add(ell((0,1.790,.760),(.300,.230,.210)),'body',.10).cut(ell((0,1.700,.960),(.170,.150,.130)),.05)
s.add(tube([(.760,2.080,.300),(.930,2.060,.220),(1.010,2.130,.180)],[.130,.095,.085],8),'body',.06).cut(ell((1.050,2.160,.175),(.055,.060,.060)),.02) # Atemrohr
for a in (.42,1.05,1.75,2.5): s.groove(tube([ob(a,y) for y in (-.35,0,.35,.70)],[.001]*4,14),.034,.034) # Längsfurchen im Mantel
s.add(tube([ob(0,.20,1.0),ob(0,.55,1.0),ob(0,.85,1.0)],[.040,.060,.030],9),'head',.06)
T('auge','#ffe98a',.0110,900,True,.05,0,.5,src='#ffe23a').add(ell(tuple(E),ER),'body')
be=T('schnabel','#3b2634',.0115,1600,True,.26,src='#3a2430')
be.add(tube([(0,1.830,.840),(0,1.790,1.010),(0,1.690,1.090),(0,1.580,1.070)],[.165,.135,.080,.006],12),'body',0).add(tube([(0,1.610,.820),(0,1.560,.960),(0,1.600,1.040)],[.130,.095,.006],9),'body',0); mu=T('mund','#2a0c1c',.0150,300,True,.5,src='#5a3a48'); mu.add(ell((0,1.700,.860),(.160,.130,.090)),'body',0)
# ---------- Leuchtflecken ----------
gl=T('glut','#ff9a3c',.0125,2600,True,.25,0,.9,src='#ffb46a'); rw=T('ringhaut','#7d1846',.0140,2600,True,.44,src='#8a1f4e')
for a,y,r in ((.35,.28,.110),(.85,.45,.085),(.62,-.02,.070),(1.35,.20,.120),(1.15,.66,.070),(1.95,.42,.095),(2.55,.16,.110),(1.80,-.10,.075),(2.85,.55,.080),(.28,.66,.060)):
    c_=V(*ob(a,y)); n_=nz(V(*ob(a,y,1.1))-c_); q=nz(np.cross(n_,V(0,1,.2))); R=np.stack([q,np.cross(n_,q),n_],1); gl.add(ell(tuple(c_+n_*.004),(r*.80,r*.95,.030),R),'head',0); rw.add(reif(tuple(c_),n_,r*1.05,.030,.9),'head',.01)
# ---------- Fangarme ----------
ar=T('arm','#a8264e',.0170,13000,False,.38,src='#c83a6a',tau=.05); na=T('napf','#ffd3a8',.0110,6500,False,.34,src='#ffd0a0')
for i in range(8):
    a=(i+.5)/8*2*pi; o=V(np.sin(a),0,np.cos(a)); q=V(np.cos(a),0,-np.sin(a)); sw=(-1)**i; b=f't{i}'
    K=[o*.620+V(0,1.800,0),o*.800+V(0,1.420,0)+q*.05*sw,o*.950+V(0,.990,0)+q*.06*sw,o*1.020+V(0,.600,0),o*1.110+V(0,.250,0)-q*.05*sw,o*1.330+V(0,.085,0)-q*.06*sw,o*1.600+V(0,.110,0)+q*.06*sw,o*1.740+V(0,.270,0)+q*.18*sw,o*1.640+V(0,.390,0)+q*.27*sw]; R=[.285,.250,.215,.180,.150,.120,.088,.056,.018]
    C=curve(K,25); rr=np.interp(np.linspace(0,1,25),np.linspace(0,1,9),R); J=(0,9,15,24)
    for j,k in enumerate(('','b','c')): ar.add(tube([tuple(x) for x in C[J[j]:J[j+1]+1]],list(rr[J[j]:J[j+1]+1]),J[j+1]-J[j]+1),b+k,.03)
    for t in range(6,24,1): # Saugnäpfe innen und unten, paarweise
        ta=nz(C[min(t+1,24)]-C[t-1]); u_=nz(np.cross(q,ta)); u_=-u_ if u_@(o*-1+V(0,-.9,0))<0 else u_; r=rr[t]*.30
        if r<.018 or t%2: continue
        for v_ in (.42,-.42): d_=nz(u_+q*v_); c_=C[t]+d_*rr[t]*.97; e_=nz(np.cross(d_,ta)); na.add(ell(tuple(c_),(r*1.45,r*1.45,r*.62),np.stack([e_,np.cross(d_,e_),d_],1)),b+('' if t<9 else 'b' if t<15 else 'c'),.004)
    for t in (4,8,12): w_=nz(o+q*.5*sw); gl2=S.get('armglut') or T('armglut','#ff9a3c',.0125,1300,False,.25,0,.9,src='#ffb46a'); gl2.add(ell(tuple(C[t]+w_*rr[t]*.93),(rr[t]*.34,rr[t]*.42,rr[t]*.34)),b+('' if t<9 else 'b'),0)
# ---------- Schiffsrad als Krone ----------
KC=V(0,3.860,-.690); KA=nz(RX@V(0,1,0)+V(0,0,.22)); k1=V(1,0,0); k2=np.cross(KA,k1); hz=T('holz','#8a5a34',.0130,3600,False,.55,src='#8a5a3a'); g=T('gold','#e4ab40',.0115,3600,False,.27,1,src='#ffb46a')
hz.add(reif(tuple(KC),KA,.620,.062,.80),'head',0); g.add(reif(tuple(KC+KA*.052),KA,.620,.026,.8),'head',0).add(reif(tuple(KC-KA*.052),KA,.620,.026,.8),'head',0)
for i in range(8):
    d_=k1*np.cos(i*pi/4+.2)+k2*np.sin(i*pi/4+.2); hz.add(tube([tuple(KC+d_*.54),tuple(KC+d_*.70),tuple(KC+d_*.78+KA*.01),tuple(KC+d_*.90+KA*.03)],[.040,.034,.056,.034],9),'head',.01); g.add(reif(tuple(KC+d_*.705),d_,.040,.020),'head',0).add(ell(tuple(KC+d_*.915+KA*.03),.042),'head',0)
    if i%2==0: g.add(tube([tuple(KC+d_*.62+KA*.04),tuple(KC+d_*.64+KA*.20),tuple(KC+d_*.66+KA*.36)],[.056,.040,.005],8),'head',0)
# ---------- Bewuchs, Ankerkette ----------
po=T('pocke','#d8d0c2',.0125,1700,False,.66,src='#d8d0c2')
for a,y,r in ((-.95,.10,.095),(-.78,.00,.070),(-1.12,-.06,.064),(2.2,-.15,.090),(2.4,-.05,.066),(-2.4,.42,.085),(-2.25,.30,.060),(.10,.44,.060)):
    c_=V(*ob(a,y)); n_=nz(V(*ob(a,y,1.1))-c_); po.add(tube([tuple(c_-n_*.03),tuple(c_+n_*r)],[r,r*.62],4),'head',.01); po.cut(ell(tuple(c_+n_*r*1.08),r*.36),.008)
ei=T('eisen','#66718a',.0110,3600,False,.36,.9,src='#9aa0b0')
def glied(c_,t_,n_,b): # Kettenglied: gestreckter Ring
    c_=V(*c_); t_=nz(t_); n_=nz(n_-t_*(n_@t_)); w_=np.cross(t_,n_)
    def f(p): q=p-c_; x=np.maximum(np.abs(q@t_)-.055,0); y=q@w_; z_=q@n_; l=np.sqrt(x*x+y*y); return np.sqrt((l-.062)**2+z_*z_)-.025
    ei.add(custom(f,tuple(c_),.17),b,.004)
a=.5/8*2*pi; o=V(np.sin(a),0,np.cos(a)); q=V(np.cos(a),0,-np.sin(a)); B=o*.870+V(0,1.190,0); ax=nz(V(o[0]*.35,-1,o[2]*.35))
e1=nz(np.cross(ax,V(1,0,0))); e2=np.cross(ax,e1)
for i in range(20): w_=i/10*2*pi; d_=e1*np.cos(w_)+e2*np.sin(w_); t_=-e1*np.sin(w_)+e2*np.cos(w_)+ax*.06; glied(B+d_*.285+ax*(i*.0125-.12),t_,d_ if i%2 else ax,'t0')
AK=B+o*.300+V(0,-.120,0)
for i in range(3): glied(AK+V(0,-.115*i-.02,.02),V(0,-1,0),o if i%2 else q,'t0')
A0=AK+V(0,-.36,.03); ei.add(reif(tuple(A0),o,.050,.022),'t0',0).add(cap(tuple(A0-V(0,.05,0)),tuple(A0-V(0,.46,0)),.036,.046),'t0',0).add(cap(tuple(A0-V(0,.12,0)-q*.13),tuple(A0-V(0,.12,0)+q*.13),.028),'t0',.01).add(tube([tuple(A0-V(0,.28,0)-q*.24),tuple(A0-V(0,.43,0)-q*.16),tuple(A0-V(0,.48,0)),tuple(A0-V(0,.43,0)+q*.16),tuple(A0-V(0,.28,0)+q*.24)],[.008,.046,.056,.046,.008],14),'t0',.01)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); r=np.sqrt(p[:,:1]**2+p[:,2:3]**2)
    if n in('haut','arm'):
        fl=np.clip(np.sin(p[:,:1]*9+2*np.sin(p[:,1:2]*4))*np.sin(p[:,1:2]*10+1.7*np.sin(p[:,2:3]*6))*3-1.5,0,1)
        c=lay(c,np.clip((y-2.7)/1.3,0,1)*.62,(.66,.42,1.10)); c=lay(c,(1-q)*.30,(1.15,1.35,1.05)); c=lay(c,fl*.75*(.3+.7*q),(.52,.30,.72))
        if n=='haut': c=lay(c,blob(p,tuple(E),(.28,.26,.3))*.50,(.45,.28,.55)); c=lay(c,blob(p,(0,1.72,.90),(.26,.22,.25),0)*.4,(.6,.4,.6))
        else: inn=np.clip(-(no[:,:1]*p[:,:1]+no[:,2:3]*p[:,2:3])/(r+.01)*1.0-.35*up-.10,0,1); c=c*(1-inn*.75)+np.array([1.,.66,.62])*inn*.75; c=lay(c,np.clip((.55-y)/.5,0,1)*.5*(1-inn),(.62,.45,1.05))
    elif n=='napf': c=lay(c,(1-q)*.3,(.95,.62,.68))
    elif n=='gold': c=lay(c,np.clip(up,0,1)*.30,(1.08,1.2,1.5)); c=lay(c,np.clip(-up,0,1)*.5,(.76,.50,.45)); c=lay(c,np.clip(np.sin(p[:,:1]*17)*np.sin(p[:,2:3]*21)*2-1.1,0,1)*.45,(.45,1.0,1.9))
    elif n=='eisen': c=lay(c,np.clip(np.sin(p[:,:1]*31)*np.sin(p[:,1:2]*23)*2-.9,0,1)*.6,(1.5,.85,.55))
    elif n=='schnabel': c=lay(c,q*.4,(1.7,1.5,1.5))
    return c
auge=lambda p:augen(p,E,ER,'#ff8a14',(-.08,-.14,1),.28,'#fff0a8')
OFFEN={'haut','arm'}
STOFF=dict(haut='haut',arm='haut',ringhaut='haut',napf='haut',glut='glut',armglut='glut',schnabel='horn',holz='holz',gold='gold',pocke='stein',eisen='eisen')
DICHTE=dict(auge=1.5,mund=.4,napf=.75,armglut=.6,eisen=.8)
wichtig=lambda p:(p[:,2]>.55)&(p[:,1]>1.5)&(p[:,1]<2.65)&(np.abs(p[:,0])<.78)
SCHATTEN=(.30,.06,.24)
