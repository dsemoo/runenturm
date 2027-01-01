# Priest (Gegner): Ibis-Hohepriester. Langer Sichelschnabel, blaue Krone mit Sonne, Leopardenfell über der Robe, Schriftrolle, Anch-Stab
from mob import *
S,T=neu(); EB=(.534,.885,0); H=(.738,.740,0); U,N=arm(EB,H); SH=(.290,1.055,0); E=V(.108,1.445,.150); ER=.050
s=T('kopf','#2b2748',.0074,3600,True,.6,src='#b87a4a',tau=.03)
s.add(ell((0,1.420,-.010),(.180,.180,.185)),'head').add(tube([(0,1.370,-.030),(0,1.260,-.045),(0,1.120,-.010)],[.120,.100,.120],8),'head',.05)
s.add(tube([(.016,1.505,.170),(.100,1.525,.165),(.165,1.495,.090)],[.020,.032,.010],8),'head',.015); auge(s,T,E,ER,.004,(-.60,1,0),.032,'#fff2b8',.015)
k=T('schnabel','#3c3552',.0062,2000,True,.25,src='#1a1210'); k.add(tube([(0,1.410,.120),(0,1.395,.260),(0,1.330,.400),(0,1.215,.505),(0,1.080,.550)],[.085,.056,.042,.030,.007],14),'head',.0); k.groove(tube([(.055,1.385,.170),(.046,1.370,.280),(.034,1.305,.400),(.022,1.200,.495)],[.007]*4,10),.009,.005)
# ---------- Robe ----------
r=T('robe','#fff6e2',.0084,7600,True,.7,src='#ffffff',tau=.045); r.add(ell((0,.930,0),(.250,.250,.190)),'body').add(ell((0,.710,.005),(.225,.190,.185)),'body',.09).add(cap((0,1.0,0),(0,1.15,0),.130),'body',.05)
def rf(p): a=np.arctan2(p[...,0],p[...,2]); u=np.clip((.66-p[...,1])/.62,0,1.1); return smax(np.abs(np.sqrt((p[...,0]/(.235+.090*u))**2+((p[...,2]-.002)/(.195+.085*u))**2)-1)*.22-.018-.012*np.cos(a*15)*u,smax(p[...,1]-.680,.045-p[...,1],.010),.010)*.75
r.add(custom(rf,(0,.36,0),.48),'hip',0)
r.add(ell(SH,(.115,.110,.112)),'arm*',.05).add(tube([SH,tuple(V(*SH)*.5+V(*EB)*.5),EB,tuple(V(*EB)+U*.05)],[.088,.098,.120,.140],8),'arm*',.05).cut(cap(tuple(V(*EB)+U*.10),tuple(V(*EB)+U*.02),.112,.060),.01)
h=T('hand','#a8683e',.0066,3600,True,.5,src='#b87a4a'); h.add(cap(tuple(V(*EB)-U*.02),tuple(V(*H)-U*.06),.066,.058),'fore*',0); faust(h,None,H,U,N,.56); h.add(tube([(.160,.050,-.05),(.166,.046,.08),(.172,.040,.19)],[.056,.066,.070],8,((0,1,0),.6)),'shin*',0)
for x in (-.042,0,.042): h.add(ell((.172+x,.034,.240-abs(x)*.4),(.022,.022,.042)),'shin*',.008)
# ---------- Leopardenfell ----------
f=T('leopard','#ffb648',.0078,3600,False,.8,src='#c83a3a',tau=.02); BC=V(0,.945,0)
def lf(p): q=p-BC; l=np.sqrt((q[...,0]/.275)**2+(q[...,1]/.285)**2+(q[...,2]/.215)**2); x=p[...,0]; y=p[...,1]; e=np.abs(y-.925-.78*(x))-.115-.012*np.sin(x*40); return smax(np.abs((l-1)*.22-.004)-.017,e*.72,.012)*.8
f.add(custom(lf,tuple(BC),.42),'body',0); f.add(tube([(-.135,.760,.190),(-.155,.640,.232),(-.150,.520,.262)],[.085,.070,.026],9,((-.2,.1,1),.30)),'hip',.01)
f.add(tube([(.215,1.110,-.09),(.19,.90,-.215),(.13,.66,-.270),(.10,.40,-.330)],[.050,.052,.042,.030],12),'hip',.01)
kl=T('kralle','#2c2038',.0054,300,False,.3,src='#1a1210')
for x in (-.026,0,.026): kl.add(tube([(-.150+x,.505,.268),(-.150+x*1.3,.470,.285)],[.011,.002],4),'hip',0)
# ---------- Gold ----------
g=T('gold','#ffc63a',.0064,7000,True,.22,1,src='#ffc84a')
def kr(p): l=np.sqrt((p[...,0]/.320)**2+((p[...,2])/.255)**2); y_=1.185-.20*np.clip(l-.46,0,1); return smax(np.abs(p[...,1]-y_)-.014-.006*np.cos(l*44),smax(l-1.05,.42-l,.02)*.25,.008)*.8
g.add(custom(kr,(0,1.12,0),.40),'body',0); bl=T('lapis','#2a78ff',.0058,1100,True,.15,0,.15,src='#2a8ac0')
for i in range(7): a=i/6.5*pi; bl.add(ell((np.sin(a)*.292,1.100,np.cos(a)*.232),(.022,.017,.020)),'body',0)
g.add(band((0,.690,.004),.240,.202,.032,.018),'body',0); g.add(reif(tuple(V(*H)-U*.085),tuple(U),.072,.020),'fore*',0)
b_=T('bahn','#2a78e8',.0070,900,True,.6,src='#2a8ac0'); b_.add(tube([(0,.665,.222),(0,.400,.258),(0,.120,.300)],[.070,.076,.080],9,((0,.1,1),.20)),'hip',0)
for y_ in (.56,.44,.32,.20): g.add(box((0,y_,.240+.14*(.60-y_)),(.050,.012,.014),.005,rot(-.13,0,0)),'hip',0)
# ---------- Krone ----------
c_=T('krone','#2358d8',.0076,2600,True,.3,src='#2a8ac0'); c_.add(tube([(0,1.535,-.015),(0,1.680,-.050),(0,1.840,-.095),(0,2.000,-.130)],[.172,.200,.170,.058],12),'head',0); c_.cut(ell((0,1.44,.01),(.20,.125,.20)),.01)
g.add(custom(lambda p:smax(np.abs(np.sqrt((p[...,0]/.188)**2+((p[...,2]+.018)/.186)**2)-1)*.18-.016,np.abs(p[...,1]-1.548-.06*p[...,2])-.028,.007)*.85,(0,1.55,0),.27),'head',0); g.add(ell((0,2.015,-.133),(.050,.046,.050)),'head',0)
so=T('sonne','#ff6a2a',.0058,500,False,.1,0,.55,src='#ffc84a'); so.add(ell((0,1.720,.158),(.062,.062,.024)),'head',0); g.add(reif((0,1.720,.156),nz((0,.10,1)),.066,.013),'head',0)
for o in ((.9,.35),(.8,.05),(.62,-.22)): g.add(feder((.060,1.712,.140),(o[0],o[1],-.62),(.5,.1,1),.165,.026,.4,.10),'head',.004)
# ---------- Schriftrolle ----------
ro=T('rolle','#f0d49a',.0062,700,False,.8,src='#c83a3a'); Q=V(.265,.640,.090); D=nz((.15,.35,1)); ro.add(cap(tuple(Q-D*.10),tuple(Q+D*.10),.036),'hip',0); gr=T('goldrolle','#ffc63a',.0060,2600,False,.22,1,src='#ffc84a')
for o in (-.11,.11): gr.add(ell(tuple(Q+D*o),(.042,.042,.030)),'hip',0)
gr.add(reif(tuple(Q),tuple(D),.038,.010),'hip',0)
# ---------- Anch-Stab ----------
w,u_,n_=waffe(H,U,N); gr.add(tube([w(0,0,-.48),w(.003,0,.3),w(0,0,.80)],[.026,.024,.028],14,None,.10,4),'wep',0).add(ell(w(0,0,-.49),(.040,.040,.046)),'wep',0)
gr.add(tube([w(0,-.170,.86),w(0,-.07,.85),w(0,.07,.85),w(0,.170,.86)],[.040,.028,.028,.040],8),'wep',.01).add(tube([w(0,0,.80),w(0,0,.92)],[.032,.030],5),'wep',.01)
gr.add(tube([w(0,.125*np.sin(a)*(1+.18*np.cos(a)),1.085-.165*np.cos(a)) for a in np.linspace(0,2*pi,25)],[.030]*25,30),'wep',.01); ku=T('kugel','#3af2e0',.0058,500,False,.08,0,.9,src='#4af0e0'); ku.add(ell(w(0,0,1.100),(.072,.072,.080)),'wep',0)
bl.add(ell((.0,.0,0),(.001,.001,.001)),'wep',0) if False else None
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='kopf': c=lay(c,(1-q)*.3,(.6,.55,.75)); c=lay(c,q*.2,(1.4,1.35,1.4)); c=np.where(y<1.30,np.array([.96,.93,.90])*(.75+.25*q),c); c=np.where((np.abs(y-1.395+.4*(x-.12))<.010)&(x>.07)&(x<.20),np.array([1.,.78,.26]),c)
    elif n=='robe': c=lay(c,(1-q)*.35,(.74,.68,.82)); c=np.where((y<.115)&(y>.075),np.array([1.,.76,.26]),c)
    elif n=='leopard':
        g_=np.c_[p[:,:1]*1.0+.03*np.sin(y*30),y+.03*np.sin(p[:,:1]*28),z_*.9]/.062; i_=np.floor(g_); best=np.full(len(p),9.)
        for a in (-1,0,1):
            for b in (-1,0,1):
                for d in (-1,0,1): n0=i_+np.array([a,b,d]); h_=np.modf(np.sin(n0@np.array([[12.9,78.2],[37.7,11.1],[61.3,45.5]]))*43758.5)[0]; best=np.minimum(best,ln(g_-n0-.5-.55*np.c_[h_,h_[:,:1]]))
        best=best[:,None]; c=c*(1-(best<.44)*.0); c=np.where(best<.44,np.array([.22,.12,.14]),c); c=np.where(best<.22,np.array([.80,.42,.14]),c); c=lay(c,(1-q)*.25,(.75,.6,.65))
    elif n=='krone': k=((np.abs(((y*16)%1)-.5)>.40)); c=np.where(k,c*.72+np.array([.28,.22,.06]),c); c=lay(c,(1-q)*.25,(.6,.55,.8))
    elif n=='hand': c=lay(c,(1-q)*.35,(.65,.5,.55))
    return c
auge=lambda p:augen(p,E,ER,'#ff8a1e',(.20,-.06,1),.22,'#fff2b8')
OFFEN={'robe','leopard','gold','krone'}
STOFF=dict(kopf='haar',schnabel='horn',robe='stoff',hand='haut',leopard='haar',kralle='horn',gold='gold',goldrolle='gold',lapis='glatt',bahn='stoff',krone='glatt',sonne='glut',rolle='stoff',kugel='glut')
DICHTE=dict(auge=1.5)
wichtig=lambda p:(p[:,1]>1.30)&(p[:,1]<1.56)&(np.abs(p[:,0])<.18)&(p[:,2]>.04)&(p[:,2]<1)
SCHATTEN=(.14,.10,.26)
