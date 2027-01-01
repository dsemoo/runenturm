# Mush (Gegner): Platzpilz. Riesenhut mit glühenden Blasen und Lunte aus Sporen, zorniges Gesicht mit aufgeblasenen Backen, Wurzelfüße, Pilzkinder auf dem Hut
from mob import *
S,T=neu(); E=V(.112,.455,.215); ER=.062
s=T('leib','#f0dcb4',.0068,4200,True,.6,src='#d8c9a8',tau=.035)
s.add(ell((0,.360,.010),(.245,.235,.235)),'body').add(cap((0,.45,0),(0,.68,0),.190,.150),'body',.06).add(ell((.150,.330,.140),(.115,.095,.105)),'body',.05)
auge(s,T,E,ER,.006,(-.75,1,0),.040,bone='body')
s.add(tube([(.018,.520,.215),(.100,.558,.212),(.180,.545,.135)],[.030,.042,.018],8),'body',.018)
s.cut(tube([(0,.300,.262),(.080,.290,.262),(.145,.315,.245)],[.030,.030,.010],8),.012)
s.add(tube([(.215,.440,.020),(.330,.425,.030),(.455,.415,.030)],[.068,.060,.062],8),'arm*',.03)
for i,a in enumerate((-.6,0,.6)): s.add(tube([(.455,.415,.030),(.515,.415+np.sin(a)*.045,.040+.035*np.cos(a*2)),(.545,.415+np.sin(a)*.085,.055)],[.040,.034,.022],6),'arm*',.012)
s.add(cap((.120,.220,0),(.155,.060,.020),.095,.075),'leg*',.05)
for a in (-.9,-.1,.7,1.7,2.9): s.add(tube([(.155,.050,.020),(.155+np.sin(a)*.090,.040,.020+np.cos(a)*.090),(.155+np.sin(a)*.150,.012,.020+np.cos(a)*.155)],[.055,.036,.008],7),'leg*',.014)
mu=T('mund','#4a1230',.0070,400,True,.5,src='#1a1016'); mu.add(ell((0,.302,.205),(.140,.040,.050)),'body')
z=T('zahn','#fff2cc',.0050,400,True,.35,src='#f0e6c8'); z.add(tube([(.085,.285,.262),(.088,.325,.272),(.086,.352,.268)],[.020,.016,.003],5),'body',0).add(box((.026,.318,.262),(.020,.017,.012),.007),'body',0)
# ---------- Hut ----------
hu=T('hut','#c23aa8',.0095,5600,True,.34,src='#8a2f7a',tau=.05); C=V(0,.620,0)
def kappe(p): # Glocke mit eingerolltem Rand
    y=p[...,1]-.625-.30*p[...,2]; a=np.arctan2(p[...,0],p[...,2]); l=np.hypot(p[...,0],p[...,2])*(1+.018*np.cos(a*5+.7)); d=np.sqrt((l/.560)**2+(np.maximum(y,0)/.430)**2)-1; oben=smax(d*.42,-y-.015,.03); return smin(oben,np.hypot(l-.515,(y+.005)*1.05)-.072,.05)
hu.add(custom(kappe,(0,.80,0),.68),'head',0).cut(custom(lambda p:(ln((p-V(0,1,0)*(.56+.30*p[...,2:3]))/V(.44,.105,.44))-1)*.09,(0,.56,0),.50),.03)
la=T('lamellen','#ffd9c4',.0080,1800,True,.6,src='#e6c9d8'); la.add(custom(lambda p:(lambda a,l:smax(np.abs(p[...,1]-.640-.30*p[...,2]-.03*np.cos(a*26)*np.clip(l/.3,0,1))-.030,l-.455,.01)*.7)(np.arctan2(p[...,0],p[...,2]),np.hypot(p[...,0],p[...,2])),(0,.62,0),.47),'head',0)
rg=T('kragen','#ffe9d2',.0062,1200,True,.6,src='#f0e6c8'); rg.add(custom(lambda p:(lambda a,l,y:smax(np.abs(y-.585+(l-.17)*.75+.010*np.cos(a*11))-.011,np.abs(l-.215)-.062-.010*np.cos(a*11),.008)*.75)(np.arctan2(p[...,0],p[...,2]),np.hypot(p[...,0],p[...,2]),p[...,1]),(0,.56,0),.30),'body',0)
gl=T('blase','#ffe14a',.0068,3000,False,.15,0,.95,src='#ffa8f0'); rw=T('warzenrand','#7a1f78',.0075,2600,False,.45,src='#6d2062')
for a,v,r in ((.35,.62,.088),(-.75,.50,.070),(1.55,.45,.078),(2.5,.66,.085),(-2.1,.55,.092),(-1.5,.82,.055),(.95,.86,.050),(-.15,.92,.062),(3.05,.36,.060)):
    k=np.sqrt(1-v*v); q,g=hu.auf((np.sin(a)*.56*k,.61+.43*v,np.cos(a)*.56*k)); gl.add(ell(tuple(q+g*.006),(r*.86,r*.86,r*.86)),'head',0); rw.add(reif(tuple(q+g*.010),g,r*.84,.021),'head',0)
for (x,zz,h) in ((-.255,-.100,1.),(-.330,-.020,.62)): q,g=hu.auf((x,.97,zz)); o=nz(g+V(-.1,.8,0)); rg.sym=False; rg.add(tube([tuple(q-o*.02),tuple(q+o*.110*h)],[.030*h,.022*h],5),'head',0); rw.add(schale(tuple(q+o*.085*h),(.082*h,.080*h,.082*h),.015*h,o,.004),'head',0)
# Lunte: Sporensäckchen mit Flamme
lu=T('lunte','#6a4428',.0060,500,False,.8,src='#4a3324'); lu.add(tube([(.02,1.030,-.01),(.035,1.105,-.02),(.085,1.150,-.01),(.110,1.205,.010)],[.026,.020,.017,.016],10,None,.18,4,(1,0,0),14),'head',0)
fl=T('funke','#ff9a2a',.0055,600,False,.4,0,1.,src='#ffe23a'); fl.add(tube([(.110,1.200,.010),(.118,1.245,.012),(.108,1.310,.008)],[.024,.036,.004],7),'head',0)
for d in ((.06,.05,.02),(-.055,.03,.01),(.02,.02,.06)): fl.add(tube([tuple(V(.113,1.225,.012)+V(*d)*.5),tuple(V(.113,1.225,.012)+V(*d)*1.35)],[.010,.002],4),'head',.004)
gr=T('moos','#7cbf3e',.0068,1200,False,.95,src='#6fdc5a'); rn=np.random.default_rng(5)
for i in range(12): a=rn.uniform(0,2*pi); q,g=s.auf((np.sin(a)*.2,.185+.05*rn.random(),np.cos(a)*.2)); gr.add(ell(tuple(q),(.036,.022,.036)),'body',.012)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='leib': c=lay(c,(1-q)*.4,(.72,.58,.58)); c=lay(c,blob(p,(.165,.345,.225),(.085,.07,.08))*.65,(1.12,.60,.66)); c=lay(c,blob(p,tuple(E),(.10,.08,.09))*.4,(.62,.42,.55)); c=lay(c,np.clip((.15-y)/.15,0,1)*.45,(.72,.66,.45)); c=lay(c,np.clip((x-.44)/.08,0,1)*.6,(.75,1.02,.50))
    elif n=='hut': c=lay(c,np.clip((.70-y)/.14,0,1)*.45,(.55,.42,.85)); c=lay(c,np.clip((y-.84)/.2,0,1)*.45,(1.22,1.12,.86))
    elif n=='blase': c=lay(c,(1-q)*.5,(1.05,.62,.55))
    elif n=='lamellen': a=np.arctan2(p[:,:1],z_); c=lay(c,np.clip(-np.cos(a*26),0,1)*.45,(.72,.45,.62))
    elif n=='moos': c=lay(c,(1-q)*.4,(.55,.66,.55))
    return c
auge=lambda p:augen(p,E,ER,'#ff7a1c',(-.10,-.06,1),.24,'#fff3cc')
OFFEN={'mund','lamellen'}
STOFF=dict(leib='haut',mund='haut',zahn='horn',hut='haut',lamellen='haut',kragen='haut',blase='glut',warzenrand='haut',lunte='stoff',funke='glut',moos='stoff')
DICHTE=dict(auge=1.5,funke=.5,mund=.4)
wichtig=lambda p:(p[:,1]>.24)&(p[:,1]<.56)&(np.abs(p[:,0])<.26)&(p[:,2]>.10)
SCHATTEN=(.20,.12,.24)
