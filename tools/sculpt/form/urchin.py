# Urchin (Gegner): Seemine aus Seeigel. Stacheln mit Glutspitzen, rostiger Minenkragen mit Nieten, knirschende Zähne, Glut in den Rissen
from mob import *
S,T=neu(); E=V(.128,.505,.285); ER=.072
s=T('leib','#5a2fb0',.0080,5200,True,.40,src='#4a2a7a',tau=.05)
s.add(ell((0,.425,0),(.345,.335,.345)),'body').add(ell((0,.360,.240),(.200,.140,.130)),'body',.05)
s.add(tube([(.016,.590,.300),(.125,.622,.305),(.225,.585,.235)],[.034,.050,.022],8),'body',.022); auge(s,T,E,ER,.004,(-.75,1,0),.044,'#fff0e0',bone='body')
s.cut(tube([(0,.345,.385),(.090,.345,.360),(.165,.385,.300)],[.046,.046,.014],9),.014)
mu=T('mund','#3a0a2a',.0075,400,True,.5,src='#1a0c2a'); mu.add(ell((0,.345,.290),(.160,.060,.070)),'body')
z=T('zahn','#fff2d4',.0056,900,True,.3,src='#ffffff')
for i,x in enumerate((.026,.076,.122)): a=x*2.6; zz=.372-1.9*x*x; z.add(box((x,.370+.1*x*x*9,zz),(.022,.022,.013),.009,rot(0,a,0)),'body',0).add(box((x*.96,.323+.1*x*x*9,zz-.004),(.021,.020,.013),.009,rot(0,a,0)),'body',0)
# ---------- Stacheln ----------
st=T('stachel','#7a46d8',.0078,7200,False,.38,src='#7a4ac8'); gl=T('glut','#ff5ac0',.0062,3600,False,.25,0,.95,src='#ff7ae0'); rn=np.random.default_rng(9); N_=64
for i in range(N_):
    v=1-2*(i+.5)/N_; a=i*2.39996; k_=np.sqrt(1-v*v); d=V(np.sin(a)*k_,v,np.cos(a)*k_)
    if (d[2]>.50 and -.55<d[1]<.68 and abs(d[0])<.72) or d[1]<-.86 or abs(d[1]+.12)<.13: continue
    L=.30+.10*rn.random()-.10*(d[1]<-.3); q=V(0,.425,0)+d*.320; o=nz(d+V(0,.10,-.06)); r_=.046 if i%3 else .058
    if d[1]<0: L=min(L,(q[1]-.0)/max(-o[1],.05))
    st.add(tube([tuple(q),tuple(q+o*L*.35),tuple(q+o*L*.80)],[r_*1.15,r_*.72,r_*.30],6),'body',.018); gl.add(tube([tuple(q+o*L*.74),tuple(q+o*L*.90),tuple(q+o*L*1.08)],[r_*.34,r_*.34,.003],5),'body',0)
# ---------- Minenkragen ----------
ei=T('eisen','#6a7088',.0080,3600,False,.42,1,src='#4a2a7a'); AX=nz((.06,1,.05)); C=V(0,.375,0)
ei.add(custom(lambda p:(lambda q:(lambda y,l,a:smax(smax(np.abs(l-.352)-.026,np.abs(y)-.052,.012),.30-np.abs(np.arctan2(p[...,0],p[...,2]))*.42,.01))(q@AX,ln(q-(q@AX)[...,None]*AX),0))(p-C),tuple(C),.42),'body',0)
ro=T('niete','#d08a44',.0066,1700,False,.36,1,src='#7a4ac8')
for i in range(8): a=.95+i*(2*pi-1.9)/7; d=V(np.sin(a),0,np.cos(a)); ro.add(ell(tuple(C+d*.382-V(0,(d@AX)*.38,0)),(.026,.026,.026)),'body',0)
for a in (1.57,-1.57,3.14): # Zünder
    d=V(np.sin(a),0,np.cos(a)); q=C+d*.370; ei.add(zyl(tuple(q+d*.045),tuple(d),.056,.046,.050,.010),'body',.006); gl.add(ell(tuple(q+d*.105),(.040,.040,.040)),'body',0); ro.add(reif(tuple(q+d*.090),d,.044,.012),'body',0)
for i in range(4): ei.add(reif(tuple(V(-.215-.012*i,.110-.0*i,-.215-.062*i)),nz((1,0,.2)) if i%2 else nz((.1,1,.1)),.038,.012),'body',0) # abgerissene Kette
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n=='leib': c=lay(c,(1-q)*.45,(.55,.45,.72)); c=lay(c,q*.2,(1.25,1.15,1.1)); c=lay(c,blob(p,tuple(E),(.11,.10,.10))*.45,(.5,.4,.65)); r_=np.abs(np.sin(p[:,:1]*17+np.sin(y*13)*1.3)+np.sin(y*19+np.sin(z_*15))+np.sin(z_*16)); c=np.where((r_<.10)&((z_<.18)|(y>.66)),np.array([1.,.42,.72]),c)
    elif n=='stachel': k=np.clip((np.linalg.norm(p-np.array([0,.425,0]),axis=1)[:,None]-.36)/.25,0,1); c=lay(c,k*.6,(1.35,.85,1.05)); c=lay(c,(1-q)*.2,(.7,.6,.8))
    elif n=='eisen': k=np.clip(np.sin(p[:,:1]*31+1)*np.sin(y*37)*np.sin(z_*29+2)*2-.2,0,1); c=c*(1-k*.6)+np.array([.66,.34,.20])*k*.6
    return c
auge=lambda p:augen(p,E,ER,'#ff3a8a',(-.12,-.10,1),.20,'#fff0e0')
OFFEN={'mund'}
STOFF=dict(leib='haut',mund='haut',zahn='horn',stachel='horn',glut='glut',eisen='eisen',niete='gold')
DICHTE=dict(auge=1.5,mund=.4)
wichtig=lambda p:(p[:,2]>.18)&(p[:,1]>.26)&(p[:,1]<.66)&(np.abs(p[:,0])<.25)
SCHATTEN=(.14,.08,.28)
