# Spikebelly (Zwischenboss Coral Depths): aufgeblähter Tiefsee-Kugelfisch. Mürrisches Gesicht mit Papageienschnabel, Stacheln in Hautkragen, Korallen und Seepocken, abgebrochene Harpune im Rücken
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); E=V(.430,1.800,.865); ER=.205; M=V(0,1.480,0); RK=V(1.060,.985,1.030)
def auf(n_,h=0): n_=nz(V(*n_)); return M+n_*(1/float(ln(n_/RK))+h)
# ---------- Haut ----------
s=T('haut','#f2a52e',.0165,9000,True,.42,src='#ffc23a',tau=.05)
s.add(ell(tuple(M),tuple(RK)),'body').add(ell((.440,1.420,.760),(.330,.270,.290)),'body',.14)
s.add(ell((0,1.330,.930),(.400,.300,.250)),'head',.12)
s.add(tube([(.050,1.930,1.120),(.240,1.985,1.130),(.480,2.080,1.010),(.700,2.060,.770)],[.070,.112,.118,.050],14),'head',.05) # Stirnwulst, zornig nach innen gesenkt
s.add(ell(tuple(E-V(.02,.02,.10)),(.270,.255,.200)),'head',.08).cut(ell(tuple(E+V(.01,0,.07)),(.212,.205,.200)),.03)
s.add(lid(E,ER,1,.030,(-.50,1,-.02),.042),'head',.012).add(lid(E,ER,0,.110,None,.040),'head',.014)
for x,y in ((.085,1.590),): s.cut(ell((x,y,1.190),(.032,.040,.060)),.02)
for i in range(5): s.groove(tube([(.86-.03*i,1.17-.10*i,.60),(.45,1.06-.11*i,.95-.10*i),(0,1.02-.115*i,1.04-.11*i)],[.001]*3,12),.022,.022) # Bauchfalten
s.add(tube([(.900,1.450,.05),(1.060,1.480,-.03)],[.190,.130],5),'arm*',.10).add(tube([(0,1.50,-.85),(0,1.50,-1.10),(0,1.50,-1.24)],[.300,.190,.140],8),'tail',.14)
# Lippen: dicker Wulst, Mundwinkel gezogen
l=T('lippe','#b85a1e',.0120,1700,True,.36,src='#ff8a8a'); LP=[(0,1.440,1.215),(.150,1.425,1.185),(.285,1.330,1.095),(.335,1.205,1.000)]; LU=[(0,1.145,1.165),(.160,1.130,1.130),(.280,1.140,1.045),(.335,1.205,1.000)]
l.add(tube(LP,[.058,.062,.062,.056],12),'head',.02).add(tube(LU,[.064,.064,.060,.056],12),'head',.02); [l.groove(tube([(x,1.52,1.20),(x*1.02,1.40,1.27),(x,1.34,1.25)],[.001]*3,7),.012,.014) for x in (.07,.16)]
mu=T('mund','#3a1020',.0140,500,True,.5,src='#3a1420'); mu.add(ell((0,1.275,1.060),(.270,.115,.090)),'head',0)
z=T('zahn','#f4e6c4',.0095,1100,True,.24,src='#fff4d8')
z.add(box((.092,1.330,1.190),(.088,.120,.040),.020,rot(0,.14,.03),.02),'head',.004).add(box((.086,1.205,1.165),(.080,.080,.036),.018,rot(0,.14,-.04),.02),'head',.004).add(tube([(.225,1.380,1.110),(.235,1.300,1.130),(.230,1.235,1.120)],[.056,.044,.006],8),'head',0).add(tube([(.300,1.215,1.040),(.305,1.300,1.075),(.298,1.370,1.070)],[.042,.032,.005],7),'head',0)
T('auge','#fff3c8',.0110,900,True,.05,0,.30,src='#ffffff').add(ell(tuple(E),ER),'head')
# ---------- Stacheln mit Hautkragen ----------
st=T('stachel','#fbe3b4',.0135,4600,True,.34,src='#ff7a2a'); kr=T('kragen','#c9531f',.0150,3800,True,.44,src='#e85a3a')
for i in range(66):
    v=1-i/65*1.93; k=np.sqrt(max(0,1-v*v)); a=i*2.39996; d_=V(np.sin(a)*k,v,np.cos(a)*k)
    if d_[0]<.03 and not abs(d_[0])<.03: continue
    if (d_[2]>.52 and v>-.62) or (abs(d_[0])>.86 and abs(v)<.34) or (d_[2]<-.86 and abs(v)<.42): continue
    b_=auf(d_); L=(.44 if v>-.3 else .28)*(1+.16*np.sin(i*2.7)); o=nz(d_*V(1,1,1)+V(0,.10,-.18)*(1 if v>-.2 else 0)); R_=.080
    kr.add(tube([tuple(b_-d_*.05),tuple(b_+o*.045),tuple(b_+o*.115)],[R_*1.75,R_*1.22,R_*.86],7),'body',.03); st.add(tube([tuple(b_+o*.06),tuple(b_+o*L*.55),tuple(b_+o*L+V(0,.02,-.02))],[R_*.80,R_*.50,.005],8),'body',0)
for x,y,zz in ((.60,2.19,.72),(.86,1.93,.60)): b_=V(x,y,zz); o=nz(b_-M); kr.add(tube([tuple(b_-o*.06),tuple(b_+o*.06)],[.105,.060],5),'body',.02); st.add(tube([tuple(b_),tuple(b_+o*.12),tuple(b_+o*.22)],[.058,.036,.004],7),'body',0)
# ---------- Flossen: Haut zwischen Strahlen ----------
fl=T('flosse','#e8622c',.0130,4200,False,.46,src='#ff8a3a'); fs=T('strahl','#a63d1c',.0110,3000,False,.46,src='#ff7a2a')
def faecher(O,ri,quer,n_,bo,w=.030): # ri: Strahlen (Winkel, Länge); O Ursprung; quer/hoch spannen die Ebene auf
    a_,b_=nz(V(*quer)),nz(V(*n_)); N_=nz(np.cross(a_,b_)); P=[(0.,0.)]
    for i,(w_,L) in enumerate(ri):
        P.append((np.cos(w_)*L,np.sin(w_)*L))
        if i<len(ri)-1: wm=(w_+ri[i+1][0])/2; Lm=min(L,ri[i+1][1])*.83; P.append((np.cos(wm)*Lm,np.sin(wm)*Lm))
    O=V(*O); m=max(L for _,L in ri)
    def f(p): q=p-O; u=q@a_; v=q@b_; n=q@N_-.06*np.sin(u*5); return smax(poly2(u,v,P)-.012,np.abs(n)-.018,.012)*.9
    fl.add(custom(f,tuple(O+a_*m*.4),m*1.1),bo,.02)
    for w_,L in ri: d_=lambda t:tuple(O+a_*np.cos(w_)*L*t+b_*np.sin(w_)*L*t+N_*.06*np.sin(np.cos(w_)*L*t*5)); fs.add(tube([d_(0),d_(.35),d_(.7),d_(1.04)],[w*1.25,w,w*.75,.006],10),bo,.015)
for sd in (1,-1): faecher((sd*.980,1.500,-.02),[(-.38,.50),(.02,.72),(.40,.80),(.78,.76),(1.16,.56)],(sd,0,-.22),(0,1,-.10),'arm'+'LR'[sd<0])
faecher((0,1.50,-1.14),[(-1.12,.50),(-.66,.66),(-.22,.62),(.22,.62),(.66,.68),(1.12,.52)],(0,0,-1),(0,1,0),'tail',.032)
faecher((0,2.330,-.30),[(.10,.62),(.48,.74),(.86,.80),(1.24,.74),(1.62,.50)],(0,0,-1),(0,1,0),'body',.034)
# ---------- Bewuchs: Korallen, Seepocken, Seestern ----------
ko=T('koralle','#ff5f8f',.0115,2600,False,.5,src='#ff9ab0')
def ast(q,o,L,r,t,bo): # verzweigt sich zweimal
    q=V(*q); o=nz(V(*o)); e=q+o*L; ko.add(tube([tuple(q),tuple(q+o*L*.5+V(.02,0,.01)),tuple(e)],[r,r*.82,r*.72],6),bo,.02)
    if t: s1=nz(np.cross(o,V(.3,.1,1))); [ast(tuple(e-o*.02),tuple(o+s1*k*.75+V(0,.25,0)),L*.72,r*.74,t-1,bo) for k in (1,-1)]
    else: ko.add(ell(tuple(e),r*1.12),bo,.01)
ast(tuple(auf((-.42,.90,.22),-.05)),(-.30,1,.18),.250,.062,2,'body'); ast(tuple(auf((-.66,.78,.02),-.05)),(-.75,.8,0),.170,.050,1,'body')
po=T('pocke','#d9d2c4',.0110,2000,False,.66,src='#d87a1c')
for d_,r in (((.34,.92,.30),.085),((.20,.96,.14),.064),((.50,.86,.18),.058),((-.90,.20,.40),.078),((-.84,.34,.46),.056),((.92,-.18,.36),.070),((.86,-.34,.42),.050),((-.55,-.55,.66),.060)):
    b_=auf(d_); n_=nz(V(*d_)); po.add(tube([tuple(b_-n_*.03),tuple(b_+n_*r*.95)],[r,r*.62],4),'body',.01); S['pocke'].cut(ell(tuple(b_+n_*r*1.05),(r*.36,r*.36,r*.36)),.008)
se=T('seestern','#ffcf3f',.0100,900,False,.5,src='#ffb46a'); sb=auf((.62,.10,.80),.015); sn=nz(V(.62,.10,.80)); u_=nz(np.cross(sn,V(0,1,0))); w_=np.cross(sn,u_)
for i in range(5): a=i*2*pi/5+.3; d_=u_*np.cos(a)+w_*np.sin(a); se.add(tube([tuple(sb),tuple(sb+d_*.085+sn*.012),tuple(sb+d_*.165-sn*.012)],[.056,.044,.016],6,(tuple(sn),.6)),'body',.02)
# ---------- abgebrochene Harpune ----------
hb=auf((.55,.72,-.42),-.16); ho=nz(V(.62,1.0,-.45)); h_=T('holz','#7d5230',.0110,900,False,.62,src='#8a5a3a'); h_.add(cap(tuple(hb),tuple(hb+ho*.66),.048,.044),'body',0)
for a in (0,1.6,3.3,4.7): u1=nz(np.cross(ho,V(1,0,0))); u2=np.cross(ho,u1); d_=u1*np.cos(a)+u2*np.sin(a); h_.add(tube([tuple(hb+ho*.60+d_*.024),tuple(hb+ho*(.72+.05*np.sin(a*3))+d_*.030)],[.026,.004],4),'body',.01)
ei=T('eisen','#77839a',.0100,1000,False,.34,.9,src='#9aa0b0'); ei.add(reif(tuple(hb+ho*.23),ho,.056,.022,.6),'body',0).add(reif(tuple(hb+ho*.30),ho,.100,.020),'body',0)
se2=T('seil','#d8b98a',.0100,1100,False,.8,src='#d8b98a'); [se2.add(reif(tuple(hb+ho*(.36+.042*i)),nz(ho+V(.06*(-1)**i,0,.05)),.054,.023),'body',.005) for i in range(4)]
q0=hb+ho*.50; se2.add(tube([tuple(q0+V(.05,0,0)),tuple(q0+V(.16,-.10,-.06)),tuple(q0+V(.20,-.30,-.05)),tuple(q0+V(.27,-.44,-.10))],[.022,.022,.021,.026],12,None,.25,4,tw=5),'body',0)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1)
    if n=='haut':
        r_=(p-M)/RK; b_=np.clip((-.10-r_[:,1:2]+.16*np.clip(r_[:,2:3],0,1)+.03*np.sin(p[:,:1]*13)*np.sin(p[:,2:3]*11))/.16,0,1); fl_=np.clip(np.sin(p[:,:1]*8.5+1.2*np.sin(p[:,2:3]*6))*np.sin(p[:,2:3]*8+1.4*np.sin(p[:,1:2]*7))*3.2-1.1,0,1)*np.clip((r_[:,1:2]-.12)*4,0,1)*np.clip((.62-r_[:,2:3])*5,0,1)
        c=lay(c,np.clip(r_[:,1:2],0,1)*.60,(1.02,.66,.55)); c=lay(c,fl_*.62,(.62,.34,.34)); c=c*(1-b_*.90)+np.array([1.,.93,.78])*b_*.90; c=lay(c,blob(p,(.50,1.44,1.0),(.17,.12,.2))*.45,(1.08,.66,.62)); c=lay(c,blob(p,tuple(E),(.27,.25,.3))*.35,(.72,.42,.45))
    elif n=='lippe': c=lay(c,q*.35,(1.15,1.2,1.2)); c=lay(c,(1-q)*.35,(.72,.55,.66))
    elif n=='stachel': h_=np.clip((ln((p-M)/RK)-1.06)/.22,0,1)[:,None]; c=c*h_+np.array([.90,.36,.14])*(1-h_)
    elif n=='flosse': h_=np.clip((ln((p-M)/RK)-1.05)/.55,0,1)[:,None]; c=lay(c,h_*.75,(1.15,1.75,1.5))
    elif n in('koralle','pocke'): c=lay(c,q*.35,(1.15,1.3,1.2)); c=lay(c,(1-q)*.35,(.66,.52,.72))
    return c
auge=lambda p:augen(p,E,ER,'#ffc21a',(-.10,-.12,1),.20,'#fff6dc')
OFFEN={'haut','flosse'}
STOFF=dict(haut='haut',lippe='haut',zahn='horn',stachel='horn',kragen='haut',flosse='leder',strahl='horn',koralle='horn',pocke='stein',seestern='leder',holz='holz',eisen='eisen',seil='stoff')
DICHTE=dict(auge=1.5,mund=.5,stachel=.9,holz=.8,seil=.7)
wichtig=lambda p:(p[:,2]>.70)&(p[:,1]>1.02)&(p[:,1]<2.2)&(np.abs(p[:,0])<.75)
SCHATTEN=(.34,.12,.20)
