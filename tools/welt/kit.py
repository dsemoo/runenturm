# kit.py : Baukasten für Welten (Häuser, Türme, Felsen, Bäume, Wege). z = oben, Maße wie im Spiel (Held = 1,7 hoch). Alles numpy, ein Netz je Material.
import math,numpy as np,bpy
from mathutils import Vector
rng=np.random.default_rng(7); pi=math.pi; LEICHT=False; GROB=1 # True: einfache Körper fürs Handy, Rundungen macht dann nur noch das Licht (karte.py)
def seed(s):
    global rng; rng=np.random.default_rng(s)
U=lambda a,b:float(rng.uniform(a,b))
hexc=lambda h:np.array([int(h[i:i+2],16)/255 for i in (1,3,5)])**2.2
def noise(p,s=1.,o=0.): x,y,z=(p*s+o).T; return (np.sin(x*1.7+np.sin(y*2.1)*1.3)+np.sin(y*1.9+np.sin(z*1.7+1)*1.2+2)+np.sin(z*2.3+np.sin(x*1.5+3)*1.1+4))/3
def rot(a=0,b=0,c=0):
    X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]);Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]); return Z@Y@X
class Kit:
    def __init__(s): s.p={}; s.licht=[]
    def add(s,v,f,mat,tint=None):
        t=np.ones(3) if tint is None else np.asarray(tint,float); c=np.broadcast_to(t,(len(v),3)); s.p.setdefault(mat,[]).append((np.asarray(v,float),np.asarray(f,int),c))
    def nimm(s,k,M=None,pos=(0,0,0),sc=1.,fn=None):
        M=np.eye(3) if M is None else M
        for m,l in k.p.items():
            for v,f,c in l:
                v=fn(v) if fn else v; s.p.setdefault(m,[]).append(((v*sc)@M.T+pos,f,c))
        for (q,e,c,r) in k.licht:
            q=np.array([q],float); q=fn(q) if fn else q; s.licht.append((((q*sc)@M.T+pos)[0],e,c,r))
    # ---- Grundformen
    def box(s,pos,size,mat,M=None,r=None,tint=None,wob=.35,tap=0):
        h=np.array(size,float)/2
        if LEICHT:
            if wob: U(0,1);U(0,1);U(0,1)
            V=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)],float)*h; F=np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]])
            if tap: V[:,:2]*=(1-tap*(V[:,2:]/h[2]+1)/2)
            V=V[F.ravel()]; s.add((V@M.T if M is not None else V)+pos,np.arange(24).reshape(6,4),mat,tint); return
        r=min(h)*.45 if r is None else min(r,min(h)*.98); ax=[]
        for i in range(3):
            e=[0,.25*r,.6*r,r]; n=max(1,int((h[i]-r)*2/max(.5,r*3))); mid=np.linspace(-h[i]+r,h[i]-r,n+1); ax.append(np.unique(np.round(np.r_[[-h[i]+x for x in e],mid,[h[i]-x for x in e]],5)))
        V=[];F=[];o=0
        for i in range(3):
            j,k=(i+1)%3,(i+2)%3; A,B=np.meshgrid(ax[j],ax[k],indexing='ij'); n,m=A.shape; g=np.arange(n*m).reshape(n,m)
            for sg in(-1,1):
                P=np.zeros((n*m,3)); P[:,i]=sg*h[i]; P[:,j]=A.ravel(); P[:,k]=B.ravel(); V.append(P); a,b,c,d=g[:-1,:-1].ravel(),g[1:,:-1].ravel(),g[1:,1:].ravel(),g[:-1,1:].ravel(); q=np.c_[a,b,c,d] if sg>0 else np.c_[a,d,c,b]; F.append(q+o); o+=n*m
        V=np.concatenate(V);F=np.concatenate(F); u,inv=np.unique(np.round(V,5),axis=0,return_inverse=True); F=inv.ravel()[F]; V=u
        q=np.clip(V,-(h-r),h-r); d=V-q; V=q+d/np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-9)*r
        if tap: V[:,:2]*=(1-tap*(V[:,2:]/h[2]+1)/2)
        if wob: V+=np.c_[noise(V,2.2,U(0,99)),noise(V,2.2,U(0,99)),noise(V,2.2,U(0,99))]*r*wob
        s.add((V@M.T if M is not None else V)+pos,F,mat,tint)
    def dreh(s,pos,prof,mat,n=28,M=None,tint=None,wob=0): # Drehkörper: prof [(r,z)…]
        if LEICHT: n=max(6,n//2)
        P=np.array(prof,float); a=np.arange(n)*2*pi/n; V=np.stack([np.outer(P[:,0],np.cos(a)),np.outer(P[:,0],np.sin(a)),np.repeat(P[:,1:],n,1)],-1).reshape(-1,3); g=np.arange(len(P)*n).reshape(len(P),n); h=np.roll(g,-1,1); F=np.c_[g[:-1].ravel(),h[:-1].ravel(),h[1:].ravel(),g[1:].ravel()]
        if P[-1,1]<P[0,1] or(P[-1,1]==P[0,1] and P[-1,0]>P[0,0]): F=F[:,::-1] # Deckel und fallende Umrisse zeigen sonst nach innen
        if wob: V+=np.c_[noise(V,1.3,U(0,99)),noise(V,1.3,U(0,99)),0*V[:,0]]*wob
        s.add((V@M.T if M is not None else V)+pos,F,mat,tint)
    def kugel(s,pos,rad,mat,sub=3,M=None,tint=None,wob=0,fr=1.5,cut=0,platt=0):
        V,F=ico(max(1,sub-1) if LEICHT else sub); V=V.copy()
        if cut:
            N=rng.normal(size=(cut,3)); N/=np.linalg.norm(N,axis=1,keepdims=True); D=rng.uniform(.60,.84,cut); q=V@N.T; V*=np.minimum(1,(D/np.maximum(q,1e-6)).clip(0,1)).min(1)[:,None]
        if wob: V*=(1+wob*noise(V,fr,U(0,99)))[:,None]
        if platt: # flache, unregelmäßige Platte
            a=np.sort(rng.uniform(0,2*pi/6,6)*.7+np.arange(6)*2*pi/6); q=V[:,:2]@np.array([np.cos(a),np.sin(a)]); V[:,:2]*=np.minimum(1,(rng.uniform(.80,.95,6)/np.maximum(q,1e-6))).min(1)[:,None]; V[:,2]=np.where(V[:,2]>0,platt*np.tanh(V[:,2]/platt*1.2),V[:,2])
        V=V*np.array(rad if np.ndim(rad) else [rad]*3); s.add((V@M.T if M is not None else V)+pos,F,mat,tint)
    def rohr(s,P,r,mat,n=10,tint=None):
        if LEICHT: n=max(4,n//2)
        P=np.array(P,float); r=np.broadcast_to(r,len(P)); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; up=np.array([0,0,1.]) if abs(T[0,2])<.9 else np.array([1.,0,0]); V=[]
        for p,t,q in zip(P,T,r):
            x=np.cross(up,t); x/=np.linalg.norm(x)+1e-9; y=np.cross(t,x); up=y if abs(t@np.array([0,0,1]))>.9 else up; a=np.arange(n)*2*pi/n; V.append(p+q*(np.outer(np.cos(a),x)+np.outer(np.sin(a),y)))
        V.append([P[0]]);V.append([P[-1]]); V=np.concatenate(V); m=len(P); g=np.arange(m*n).reshape(m,n); h=np.roll(g,-1,1); F=np.c_[g[:-1].ravel(),h[:-1].ravel(),h[1:].ravel(),g[1:].ravel()]; e=np.c_[g[0],h[0],np.full(n,m*n),np.full(n,m*n)]; f=np.c_[h[-1],g[-1],np.full(n,m*n+1),np.full(n,m*n+1)]; s.add(V,np.r_[F,e[:,[1,0,2,3]],f],mat,tint)
    def fels(s,pos,rad,tint=None,mat='fels',c=None): s.kugel(pos,rad,mat,4,rot(U(0,.4),U(0,.4),U(0,6)),tint,.03,2.5,int(c or 18))
    def blatt(s,P,N,g,mat='laub',tints=None): # viele kleine gewölbte Blätter an Punkten P, Richtung N
        n=len(P); g=np.broadcast_to(g,n)*rng.uniform(.7,1.3,n); N=N+rng.normal(size=(n,3))*.45; N/=np.linalg.norm(N,axis=1,keepdims=True); a=rng.normal(size=(n,3)); X=np.cross(N,a); X/=np.linalg.norm(X,axis=1,keepdims=True); Y=np.cross(N,X)
        if LEICHT: # wenige, dafür größere Blätter, jedes nur eine Raute; GROB für Ferne
            e=GROB*(1.9 if g.mean()<.12 else 1); i=np.arange(0,n,max(1,round(3*e))); G=g[i,None]*1.55*math.sqrt(e); V=np.stack([P[i]+(X[i]*x+Y[i]*y+N[i]*z)*G for x,y,z in((0,-.9,-.1),(.52,.05,.06),(0,1,-.2),(-.52,.05,.06))],1).reshape(-1,3); t=tints if tints is not None else rng.uniform(.75,1.25,(n,1))*np.ones(3); s.p.setdefault(mat,[]).append((V,np.arange(len(V)).reshape(-1,4),np.repeat(t[i],4,0))); return
        L=[(0,-.9,-.1),(.5,-.1,.08),(0,0,.0),(-.5,-.1,.08),(.32,.55,-.02),(0,1,-.22),(-.32,.55,-.02)]; V=np.stack([P+(X*x+Y*y+N*z)*g[:,None] for x,y,z in L],1).reshape(-1,3); q=np.array([[0,1,2,2],[0,2,3,3],[1,4,5,2],[2,5,6,3]]); F=(np.arange(n)[:,None,None]*7+q).reshape(-1,4); t=tints if tints is not None else rng.uniform(.75,1.25,(n,1))*np.ones(3); s.p.setdefault(mat,[]).append((V,F,np.repeat(t,7,0)))
def ico(sub,_c={}):
    if sub not in _c:
        import bmesh; b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=sub,radius=1); b.verts.ensure_lookup_table(); V=np.array([v.co[:] for v in b.verts]); V/=np.linalg.norm(V,axis=1,keepdims=True); F=np.array([[v.index for v in f.verts] for f in b.faces]); _c[sub]=(V,np.c_[F,F[:,2]])
    return _c[sub]
def unterwegs(P,d): # Punkte entlang einer Linie im Abstand d, dazu Richtung
    P=np.array(P,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=np.arange(0,L[-1],d); return np.stack([np.interp(t,L,P[:,i]) for i in range(P.shape[1])],1)
# ---- Bauteile
def fenster(k,p,M,w=.55,h=.75,laden='#2f7f8a',blumen=True,an=True,rund=False):
    L=lambda x,y,z:np.array(p)+M@np.array([x,y,z],float); hz=hexc('#5a3820')
    k.box(L(0,-.02,0),(w,.06,h),'glut' if an else 'glas',M,.02,wob=0)
    for x in(-1,1): k.box(L(x*w/2,-.07,0),(.11,.16,h+.16),'holz',M,.03,hz)
    for z in(-1,1): k.box(L(0,-.08,z*h/2),(w+.26,.19,.12),'holz',M,.03,hz)
    k.box(L(0,-.07,0),(.055,.09,h),'holz',M,.02,hz); k.box(L(0,-.07,.04),(w,.09,.055),'holz',M,.02,hz)
    if laden:
        for x in(-1,1):
            Ml=M@rot(0,0,x*.28)
            for i in(-1,0,1): k.box(L(x*(w/2+.24)+i*.135,-.11+abs(0)*.0-x*i*.035,0),(.125,.07,h+.06+(.05 if i==0 else 0)),'lack',Ml,.025,hexc(laden)*U(.85,1.15))
            for z in(-.24,.24): k.box(L(x*(w/2+.24),-.16,z*h/.75),(.38,.04,.06),'holz',Ml,.015,hz)
    if blumen:
        k.box(L(0,-.26,-h/2-.14),(w+.22,.28,.2),'holz',M,.04,hexc('#7a4c28')); n=90; P=np.array([L(U(-w/2-.05,w/2+.05),-.26+U(-.14,.14),-h/2+U(-.04,.13)) for _ in range(n)]); k.blatt(P,np.tile([0,-.3,1.],(n,1)),.075)
        c=['#ff4f7a','#ffd23a','#ff8a2e','#c86bff'][int(U(0,4))]
        for _ in range(9): k.kugel(L(U(-w/2,w/2),-.32+U(-.1,.1),-h/2+U(.03,.18)),U(.05,.075),'bluete',2,None,hexc(c)*U(.8,1.2))
def laterne(k,p,an=5,c=(1,.62,.25),g=1.):
    p=np.array(p,float); e=hexc('#2c2a38'); k.kugel(p,.11*g,'flamme',2); k.dreh(p,[(.02,.30*g),(.06*g,.28*g),(.2*g,.17*g),(.17*g,.15*g),(.02,.15*g)],'eisen',6,tint=e); k.dreh(p,[(.01,-.2*g),(.15*g,-.19*g),(.17*g,-.15*g),(.02,-.14*g)],'eisen',6,tint=e)
    for i in range(6): a=i*pi/3; k.rohr([p+[.14*g*math.cos(a),.14*g*math.sin(a),-.16*g],p+[.15*g*math.cos(a),.15*g*math.sin(a),.17*g]],.016*g,'eisen',5,e)
    if an: k.licht.append((p,an,c,.1))
def bogen(k,p,M,w,h,t=.24,mat='stein',tint='#9a93a4',n=9): # Steinbogen um eine Tür
    L=lambda x,y,z:np.array(p)+M@np.array([x,y,z],float); c=hexc(tint)
    for x in(-1,1):
        z=0
        while z<h-.05: e=U(.24,.36); e=min(e,h-z); k.box(L(x*(w/2+t/2),0,z+e/2),(t+U(0,.08),.34,e*.96),mat,M,.06,c*U(.8,1.2)); z+=e
    for i in range(n): a=pi*(i+.5)/n; k.box(L(math.cos(a)*(w/2+t/2),0,h+math.sin(a)*(w/2+t/2)),(t+.06+(.08 if i==n//2 else 0),.36,pi*(w/2+t/2)/n*.97),mat,M@rot(0,-a,0),.06,c*U(.8,1.2))
def tuer(k,p,M,w=.9,h=1.0,c='#8a4a26'):
    L=lambda x,y,z:np.array(p)+M@np.array([x,y,z],float); n=5
    for i in range(n): x=(i+.5)/n*w-w/2; H=h+math.sqrt(max(0,(w/2)**2-x*x))*.96; k.box(L(x,-.04,H/2),(w/n*.95,.1,H),'holz',M,.025,hexc(c)*U(.8,1.2))
    for z in(.3,h*.95): k.box(L(0,-.11,z),(w*.94,.05,.1),'eisen',M,.02,hexc('#3a3848'))
    k.kugel(L(w*.3,-.15,h*.62),.055,'gold',2); bogen(k,p+M@np.array([0,0,0.]),M,w,h)
    for i in range(2): k.box(L(0,-.35-.3*i,.09-.12*i),(w+.55+.3*i,.45,.2),'stein',M,.06,hexc('#9a93a4')*U(.9,1.1))
def fach(k,x0,x1,z0,z1,y,M0,c,mitte=True): # Fachwerkfeld auf einer Wandseite (lokal: x entlang, y nach vorn negativ)
    B=lambda a,b,d=.15:k.box(M0@np.array([(a[0]+b[0])/2,y,(a[1]+b[1])/2]),(d,.13,math.hypot(b[0]-a[0],b[1]-a[1])+d*.5),'holz',M0@rot(0,math.atan2(b[0]-a[0],b[1]-a[1]),0),.035,hexc(c)*U(.8,1.2))
    B((x0,z0),(x1,z0),.18);B((x0,z1),(x1,z1),.18);B((x0,z0),(x0,z1),.2);B((x1,z0),(x1,z1),.2)
    if mitte: w=(x1-x0)*.24; B((x0+.08,z0+.1),(x0+w,z1-.1));B((x1-.08,z0+.1),(x1-w,z1-.1))
def dach(k,w,d,z,h,c,ue=.42,mat='ziegel'): # Satteldach, First längs x, geschwungen, jede Schindel einzeln
    hd=d/2+ue; prof=lambda t:(hd*(1-t),z+h*(t**1.28)-.12*(1-t)); nr=max(5,int(math.hypot(hd,h)/.27)); nx=max(4,int((w+2*ue)/.33)); L=w+2*ue
    for sg in(-1,1):
        for i in range(nr):
            t=(i+.15)/nr; a=prof(t); b=prof(min(1,t+1/nr)); an=math.atan2(b[1]-a[1],a[0]-b[0]); ln=math.hypot(a[0]-b[0],b[1]-a[1])*1.55
            for j in range(nx+(i%2)):
                x=-L/2+(j+.5-(i%2)*.5)*L/nx; 
                if abs(x)>L/2+.05: continue
                sw=.10*(abs(x)/(L/2))**2.2; f=hexc(c)*U(.72,1.22)*np.array([U(.93,1.07),1,U(.93,1.07)]); k.box((x,sg*(a[0]+b[0])/2,(a[1]+b[1])/2+.10+sw),(L/nx*.97,ln,.075),mat,rot(0,0,0 if sg<0 else pi)@rot(an+.06+U(-.03,.03),U(-.02,.02),U(-.035,.035)),.033,f,.5)
    for j in range(nx): x=-L/2+(j+.5)*L/nx; k.box((x,0,z+h+.10+.10*(abs(x)/(L/2))**2.2),(L/nx*1.02,.34,.17),mat,rot(U(-.05,.05),0,0),.07,hexc(c)*U(.6,.85))
    for sx in(-1,1): # Giebel: Wandstück und Ortgang
        n=10; P=[(sx*(w/2),-d/2+d*i/n) for i in range(n+1)]; V=[];F=[]
        for i,(x,y) in enumerate(P): t=1-abs(y)/hd; V+= [(x-sx*.03,y,z-.05),(x-sx*.03,y,max(z,prof(t)[1]-.02))]
        V=np.array(V); F=np.array([[2*i,2*i+2,2*i+3,2*i+1] if sx>0 else [2*i,2*i+1,2*i+3,2*i+2] for i in range(n)]); k.add(V,F,'putz',hexc(k.putz)*.98)
        for sg in(-1,1):
            Q=[(sx*(w/2+ue*.86),sg*prof(t)[0],prof(t)[1]+.02+.09) for t in np.linspace(0,1,7)]
            for a,b in zip(Q[:-1],Q[1:]): a,b=np.array(a),np.array(b); m=(a+b)/2; e=b-a; k.box(m,(.13,np.linalg.norm(e)*1.08,.24),'holz',rot(math.atan2(e[2],e[1]) if sg<0 else math.atan2(e[2],e[1]),0,0),.035,hexc('#5a3820')*U(.85,1.15))
def haus(w=3.,d=2.6,et=1,c='#c8452e',putz='#f2dfb8',laden='#2f7f8a',hoch=None,schief=.05,schild=None,kamin=True,balken='#6a4226',sd=None,licht=6):
    k=Kit(); k.putz=putz; z=.0; H=1.75; h=hoch or d*.72
    for sg,ax in((-1,0),(1,0),(-1,1),(1,1)): # Sockel aus Feldsteinen
        l=w if ax==0 else d; x=-l/2
        for r in range(2):
            x=-l/2-.05
            while x<l/2: e=U(.3,.55); q=[x+e/2,sg*(d/2+.02)] if ax==0 else [sg*(w/2+.02),x+e/2]; k.box((q[0],q[1],.12+r*.26),(e*.97 if ax==0 else .3,.3 if ax==0 else e*.97,.28),'stein',None,.085,hexc('#8f889c')*U(.75,1.2)); x+=e
    z=.45; ww,dd=w,d
    for e in range(et+1 if et else 1):
        if e>=max(1,et): break
        hh=H if e==0 else H*.88; k.box((0,0,z+hh/2),(ww,dd,hh),'putz',None,.05,hexc(putz)*U(.95,1.03),.25)
        for s_,(a,l,o) in enumerate(((0,ww,dd),(pi,ww,dd),(pi/2,dd,ww),(-pi/2,dd,ww))): fach(k,-l/2+.04,l/2-.04,z+.05,z+hh-.05,-o/2-.03,rot(0,0,a),balken,l>2)
        MX=lambda a:rot(0,0,a)
        if e==0:
            t=(-ww*.22 if ww>2.4 else 0); tuer(k,np.array([t,-dd/2-.04,.28]),np.eye(3),.86,.95)
            if ww>2.4: fenster(k,np.array([ww*.25,-dd/2-.05,z+hh*.52]),np.eye(3),.5,.62,laden)
            lp=np.array([t+.72,-dd/2-.34,1.72]); k.rohr([(t+.72,-dd/2,1.98),(t+.72,-dd/2-.2,2.08),(t+.72,-dd/2-.34,2.02)],.025,'eisen',6,hexc('#2c2a38')); laterne(k,lp,licht)
        else:
            for x in((-.24,.24) if ww>2.6 else(0,)): fenster(k,np.array([x*ww,-dd/2-.05,z+hh*.5]),np.eye(3),.5,.66,laden)
        for a,l,o in((pi/2,dd,ww),(-pi/2,dd,ww)): fenster(k,MX(a)@np.array([0,-o/2-.05,z+hh*.52]),MX(a),.48,.62,laden,e==0)
        z+=hh
        if e+1<max(1,et): # Überstand mit Balkenköpfen
            for x in np.linspace(-ww/2+.15,ww/2-.15,max(4,int(ww/.5))): k.box((x,0,z+.02),(.17,dd+.55,.17),'holz',None,.04,hexc(balken)*U(.8,1.1))
            ww+=.35;dd+=.35;z+=.1
    dach(k,ww,dd,z,h*(dd/d),c)
    for a in(pi/2,-pi/2): fenster(k,rot(0,0,a)@np.array([0,-ww/2-.03,z+h*.34]),rot(0,0,a),.4,.46,None,False)
    if kamin:
        x=ww*.28;y=dd*.2; zz=z+h*.25
        while zz<z+h*1.28: 
            for a in range(4): k.box((x+(.15 if a in(0,1) else -.15)*1,y+(.15 if a in(0,2) else -.15),zz),(.3,.3,.2),'stein',None,.06,hexc('#a0705c')*U(.75,1.2))
            zz+=.2
        k.box((x,y,zz+.02),(.78,.78,.15),'stein',None,.05,hexc('#8f889c')); k.dreh((x,y,zz+.08),[(.17,0),(.14,.3),(.19,.32),(.19,.38),(.1,.38),(.1,.1)],'ziegel',12,tint=hexc('#b0543a'))
    if schild: k.rohr([(ww*.05,-dd/2,2.25),(ww*.05,-dd/2-.8,2.3)],.035,'eisen',6,hexc('#2c2a38')); k.box((ww*.05,-dd/2-.5,1.95),(.07,.62,.46),'holz',None,.03,hexc('#8a5a30')); k.kugel((ww*.05,-dd/2-.5,1.95),(.07,.17,.17),'gold',3)
    sx,sy=U(-schief,schief),U(-schief,schief); b=U(0,9); o=Kit(); o.nimm(k,fn=lambda v:np.c_[v[:,0]*(1+.02*np.sin(v[:,2]*1.1+b))+sx*v[:,2]+.03*np.sin(v[:,2]*1.5+b),v[:,1]+sy*v[:,2],v[:,2]+.03*np.sin(v[:,0]*1.3+b)]); o.rauch=(x+sx*zz,y+sy*zz,zz+.5) if kamin else None; return o
def rundturm(R=1.6,H=5,c='#4a4fb8',dachh=3.2,tint='#a39cb0',fen=2,licht=5,ring=0): # kleiner Steinturm mit Kegeldach
    k=Kit(); z=0; i=0
    while z<H:
        e=.36; n=int(2*pi*R/.62); r=R*(1+.10*max(0,1-z/1.2)**2)
        for j in range(n): a=(j+(i%2)*.5)/n*2*pi; k.box((r*math.cos(a),r*math.sin(a),z+e/2),(.34,2*pi*r/n*.975,e*.965),'stein',rot(0,0,a),.07,hexc(tint)*U(.78,1.18))
        z+=e;i+=1
    k.dreh((0,0,0),[(R*.94,0),(R*.94,z)],'stein',24,tint=hexc(tint)*.4)
    for j in range(int(2*pi*R/.5)): a=j/int(2*pi*R/.5)*2*pi; k.box(((R+.22)*math.cos(a),(R+.22)*math.sin(a),z-.1),(.5,.24,.3),'stein',rot(0,0,a),.06,hexc(tint)*U(.8,1.1))
    kegel(k,z+.05,R+.6,dachh,c); tuer(k,np.array([0,-R-.12,0.]),np.eye(3),.8,.95)
    for j in range(fen): a=-pi/2+(j+.0)*1.15*(1 if j%2 else -1)+.25; zf=H*(.55+.25*(j%2)); M=rot(0,0,a+pi/2); fenster(k,np.array([(R+.14)*math.cos(a),(R+.14)*math.sin(a),zf]),M,.42,.66,None,True)
    k.licht.append((np.array([.5,-R-.7,1.7]),licht,(1,.62,.25),.1)); return k
def kegel(k,z,R,h,c,mat='ziegel'):
    nr=max(6,int(math.hypot(R,h)/.3)); pr=lambda t:(R*(1-t)**1.25+.03,z+h*t)
    for i in range(nr):
        t=i/nr; a=pr(t);b=pr((i+1)/nr); an=math.atan2(b[1]-a[1],a[0]-b[0]); n=max(6,int(2*pi*(a[0]+.02)/.36)); ln=math.hypot(a[0]-b[0],b[1]-a[1])*1.5
        for j in range(n): q=(j+(i%2)*.5)/n*2*pi; r=(a[0]+b[0])/2; k.box((r*math.cos(q),r*math.sin(q),(a[1]+b[1])/2+.06),(2*pi*max(a[0],.08)/n*1.0,ln,.08),mat,rot(0,0,q+pi/2)@rot(an,0,0),.035,hexc(c)*U(.72,1.22),.5)
    k.dreh((0,0,z+h-.1),[(.10,0),(.13,.12),(.05,.2),(.11,.34),(.02,.75)],'gold',14)
def portal(k,p,r,M=None,hoch=1.): # Strudel, Farbe je Punkt
    n,m=36,96; R,A=np.meshgrid(np.linspace(0,1,n),np.linspace(0,2*pi,m),indexing='ij'); t=(.5+.5*np.sin(A*4+R*11+1.1*np.sin(A*2)))[...,None]; t=t**1.6; c=hexc('#3a0aa8')*(1-t)+hexc('#c24aff')*t; q=np.clip((t-.72)/.28,0,1)*np.clip(R*1.4,0,1)[...,None]; c=c*(1-q)+hexc('#5affff')*q; h=np.exp(-(R/.16)**2)[...,None]; c=c*(1-h)+np.array([1.,.85,1.])*1.3*h; V=np.stack([R*r*np.cos(A),.25*r*(1-R)**1.5*0+0*R,R*r*hoch*np.sin(A)],-1).reshape(-1,3); g=np.arange(n*m).reshape(n,m); F=np.c_[g[:-1,:-1].ravel(),g[:-1,1:].ravel(),g[1:,1:].ravel(),g[1:,:-1].ravel()]; k.add((V@M.T if M is not None else V)+p,F,'portal'); k.p['portal'][-1]=(k.p['portal'][-1][0],F,c.reshape(-1,3))
def baum(h=3.2,r=1.5,c=('#4f9a34','#8cc63e'),n=5,stamm='#6a4630',dicht=900,blueten=None):
    k=Kit(); x=U(-.3,.3); y=U(-.3,.3); P=[(0,0,-.2),(x*.2,y*.2,h*.25),(x*.8,y*.6,h*.55),(x,y,h*.8)]; k.rohr(unterwegs(P,.15),np.linspace(.34,.15,len(unterwegs(P,.15)))*h/3.2,'rinde',12,hexc(stamm))
    for i in range(6): a=i*1.05+U(0,.4); k.rohr([(math.cos(a)*.16,math.sin(a)*.16,.28),(math.cos(a)*.42,math.sin(a)*.42,.07),(math.cos(a)*.8,math.sin(a)*.8,-.08)],[.15,.1,.03],'rinde',8,hexc(stamm)*.9)
    for i in range(n):
        a=i*2*pi/max(1,n-1); q=r*.55 if i else 0; p=np.array([x+math.cos(a)*q,y+math.sin(a)*q,h*.95+(r*.55 if not i else U(-.1,.25)*r)]); R=r*(.78 if not i else U(.5,.68)); k.kugel(p,(R*.93,R*.93,R*.78),'laubk',3,None,hexc(c[0])*.55,.12); k.rohr([(x*.8,y*.6,h*.5),p],[.11,.05],'rinde',7,hexc(stamm))
        m=int(dicht*(R/1.)**2); N=rng.normal(size=(m,3)); N/=np.linalg.norm(N,axis=1,keepdims=True); S=(1+.14*noise(N,2.6,i*7.))[:,None]; Q=p+N*S*[R,R,R*.84]; t=np.clip((N[:,2]*.6+.5+rng.uniform(-.2,.2,m)),0,1)[:,None]; T=hexc(c[0])*(1-t)+hexc(c[1])*t
        if blueten: w=rng.random(m)<.16; T[w]=hexc(blueten)
        k.blatt(Q,N+[0,0,.35],.16,'laub',T)
    return k
def tanne(h=4.5,r=1.5,c=('#1f6a5a','#4fb08a'),schnee=False):
    k=Kit(); k.rohr([(0,0,-.2),(0,0,h*.5)],[.24,.15],'rinde',10,hexc('#5a3c2c')); L=5
    for i in range(L):
        t=i/L; z=h*(.16+.78*t); R=r*(1-t)**.85; m=int(520*R+60); a=rng.uniform(0,2*pi,m); q=np.sqrt(rng.random(m)); P=np.c_[np.cos(a)*q*R,np.sin(a)*q*R,z+h*.24*(1-q)-.12*np.abs(np.sin(a*4.5))*q]; N=np.c_[np.cos(a)*.8,np.sin(a)*.8,.75+0*a]; u=np.clip(q+rng.uniform(-.3,.3,m),0,1)[:,None]; T=hexc(c[0])*(1-u)+hexc(c[1])*u
        if schnee: w=rng.random(m)<.55*(q>.3); T[w]=(.86,.93,1)
        k.blatt(P,N,.17,'laub',T); k.dreh((0,0,z),[(R*.86,-.02),(R*.5,h*.12),(.03,h*.25)],'laubk',18,tint=hexc(c[0])*.45)
    return k
def busch(r=.5,c=('#3f8a34','#86c244'),bl=None):
    k=Kit()
    for i in range(3): p=np.array([U(-.5,.5)*r,U(-.5,.5)*r,r*.45]); R=r*U(.6,.85); k.kugel(p,(R*.9,R*.9,R*.75),'laubk',3,None,hexc(c[0])*.5,.1); m=int(420*R/.4); N=rng.normal(size=(m,3)); N[:,2]=np.abs(N[:,2]); N/=np.linalg.norm(N,axis=1,keepdims=True); t=np.clip(N[:,2]+rng.uniform(-.3,.2,m),0,1)[:,None]; T=hexc(c[0])*(1-t)+hexc(c[1])*t; k.blatt(p+N*[R,R,R*.85],N,.09,'laub',T)
    if bl:
        for _ in range(12): a=U(0,6.3); k.kugel((math.cos(a)*r*U(.2,.9),math.sin(a)*r*U(.2,.9),r*U(.6,1.1)),.055,'bluete',2,None,hexc(bl)*U(.8,1.2))
    return k
def fass(g=1.,f='#96602f',e='#4a4858',em='eisen'):
    k=Kit(); n=12
    for i in range(n):
        a=i/n*2*pi; 
        for z0,z1,r0,r1 in((0,.3,.3,.36),(.3,.6,.36,.36),(.6,.9,.36,.3)): m=(r0+r1)/2; k.box((m*math.cos(a),m*math.sin(a),(z0+z1)/2),(.06,2*pi*m/n*.95,z1-z0+.02),'holz',rot(0,0,a)@rot(0,math.atan2(r1-r0,z1-z0),0),.02,hexc(f)*U(.95,1.05)*(.85+.3*((i*7)%5)/5),.2)
    for z in(.14,.45,.76): k.dreh((0,0,z),[(.33,-.04),(.395 if z==.45 else .365,-.04),(.395 if z==.45 else .365,.04),(.33,.04)],em,24,tint=hexc(e))
    k.dreh((0,0,.84),[(.0,0),(.29,0)],'holz',16,tint=hexc('#7a4c28')); o=Kit(); o.nimm(k,sc=g); return o
def kiste(g=.7,f='#a8703a',e='#6a4226'):
    k=Kit(); h=g/2
    for a in range(4):
        M=rot(0,0,a*pi/2)
        for i in range(4): k.box(M@np.array([0,-h,g*(i+.5)/4]),(g,.06,g/4*.94),'holz',M,.02,hexc(f)*U(.8,1.15))
        for x in(-1,1): k.box(M@np.array([x*(h-.04),-h-.03,h]),(.11,.07,g*1.02),'holz',M,.025,hexc(e))
        k.box(M@np.array([0,-h-.03,h]),(.1,.06,g*1.2),'holz',M@rot(0,.78,0),.02,hexc(e))
    for i in range(4): k.box((g*(i+.5)/4-h,0,g),(g/4*.94,g,.07),'holz',None,.02,hexc(f)*U(.8,1.15))
    return k
def stand(c1='#d8432e',c2='#fff0d0',w=2.4,ware=('#ff8a2e','#d8432e','#8cc63e')):
    k=Kit(); hz=hexc('#7a4c28')
    for x in(-1,1):
        for y,h in((-.6,2.0),(.6,2.5)): k.rohr([(x*w/2,y,0),(x*w/2,y,h)],.065,'holz',8,hz)
    for i in range(6): k.box((0,-.75,.16+i*.14),(w,.07,.13),'holz',None,.025,hz*U(.8,1.2))
    k.box((0,-.5,.98),(w+.2,.8,.09),'holz',None,.03,hz*1.2); n=9
    for i in range(n): # gestreifte Plane mit Wellenkante
        x=(i+.5)/n*(w+.4)-(w+.4)/2; c=hexc(c1 if i%2==0 else c2); k.box((x,-.15,2.33),((w+.4)/n*1.0,1.75,.05),'stoff',rot(.33,0,0),.024,c,.2); k.box((x,-.99,1.93),((w+.4)/n*1.0,.05,.3),'stoff',None,.024,c,.2); k.kugel((x,-.99,1.78),((w+.4)/n/2,.028,.1),'stoff',2,None,c)
    for j in range(3):
        x=(j-1)*w*.32; k.box((x,-.5,1.1),(w*.28,.55,.18),'holz',None,.03,hz*.9)
        for _ in range(16): k.kugel((x+U(-.1,.1)*w,-.5+U(-.2,.2),1.24+U(0,.08)),.085,'frucht',3,None,hexc(ware[j])*U(.85,1.15))
    return k
def zaun(P,c='#8a5a34'):
    k=Kit(); Q=unterwegs(P,.95)
    for a,b in zip(Q[:-1],Q[1:]):
        k.box(a+[0,0,.42],(.16,.16,.95),'holz',rot(U(-.06,.06),U(-.06,.06),U(0,1)),.04,hexc(c)*U(.8,1.2)); e=b-a; an=math.atan2(e[1],e[0]); el=-math.atan2(e[2],math.hypot(e[0],e[1]))
        for z in(.34,.66): k.box((a+b)/2+[0,0,z+U(-.03,.03)],(np.linalg.norm(e)*1.04,.07,.13),'holz',rot(0,0,an)@rot(0,el+U(-.04,.04),0),.03,hexc(c)*U(.8,1.2))
    return k
def brunnen():
    k=Kit()
    for r in range(3):
        for j in range(12): a=(j+(r%2)*.5)/12*2*pi; k.box((.85*math.cos(a),.85*math.sin(a),.14+r*.27),(.32,.43,.26),'stein',rot(0,0,a),.07,hexc('#a39cb0')*U(.8,1.2))
    k.dreh((0,0,.55),[(.0,0),(.75,0)],'wasser',24,tint=(.04,.34,.5)); hz=hexc('#7a4c28')
    for x in(-1,1): k.box((x*.85,0,1.25),(.17,.17,1.9),'holz',None,.04,hz)
    k.rohr([(-1.0,0,1.75),(1.0,0,1.75)],.08,'holz',10,hz); q=Kit(); q.putz='#7a4c28'; dach(q,1.7,1.0,2.1,.75,'#3f7fb0',.3); k.nimm(q); return k
# ---- Gelände: Höhenfunktion H(x,y), Farbfunktion, dazu Felsen an Steilstellen, Pflaster, Gras
def gelaende(k,H,F,x0,x1,y0,y1,st=.16,mat='boden'):
    X,Y=np.meshgrid(np.arange(x0,x1+st,st),np.arange(y0,y1+st,st),indexing='ij'); n,m=X.shape; x,y=X.ravel(),Y.ravel(); z=H(x,y)+.035*noise(np.c_[x,y,0*x],1.9); g=np.arange(n*m).reshape(n,m); q=np.c_[g[:-1,:-1].ravel(),g[1:,:-1].ravel(),g[1:,1:].ravel(),g[:-1,1:].ravel()]; k.p.setdefault(mat,[]).append((np.c_[x,y,z],q,F(x,y,z)))
def klippen(k,H,x0,x1,y0,y1,n=9000,tint='#8a7f94',gr=.55,s=1.,schwelle=1.4,maske=None,sub=4,form=(.75,1.05,1.1),cut=20):
    x=rng.uniform(x0,x1,n);y=rng.uniform(y0,y1,n); e=.15; gx=(H(x+e,y)-H(x-e,y))/2/e; gy=(H(x,y+e)-H(x,y-e))/2/e; S=np.hypot(gx,gy); z=H(x,y); i=np.nonzero((S>schwelle)&(True if maske is None else maske(x,y,z)))[0]; gt=[]
    for j in i: # Abstand halten
        p=np.array([x[j],y[j],z[j]])
        if gt and (np.linalg.norm(np.array(gt)-p,axis=1)<gr*s).any(): continue
        gt.append(p); a=math.atan2(gy[j],gx[j]); g=U(.75,1.5)*gr*s; k.kugel(p-np.array([math.cos(a),math.sin(a),0])*(-.18),tuple(g*q for q in form),'fels',sub,rot(U(-.2,.2),U(-.2,.2),a),hexc(tint)*U(.66,1.25)*np.array([U(.95,1.06),1,U(.95,1.08)]),.025,2.5,cut)
def pflaster(k,H,mask,x0,x1,y0,y1,d=.5,tint='#b3a894',h=.1):
    i=0; y=y0
    while y<y1:
        x=x0+(i%2)*d/2
        while x<x1:
            a=x+U(-.13,.13)*d;b=y+U(-.13,.13)*d
            if mask(np.array([a]),np.array([b]))[0]: z=H(np.array([a]),np.array([b]))[0]; k.kugel((a,b,z+h*.15),(d*U(.56,.64),d*U(.53,.60),h*1.25),'pflaster',4,rot(U(-.05,.05),U(-.05,.05),U(0,6)),hexc(tint)*U(.7,1.2)*np.array([U(.96,1.04),1,U(.94,1.06)]),.03,1.6,0,.55)
            x+=d
        y+=d*.87;i+=1
def gras(k,H,mask,x0,x1,y0,y1,n=30000,g=.17,c=('#4f8f2c','#a6d84a')):
    x=rng.uniform(x0,x1,n);y=rng.uniform(y0,y1,n); w=mask(x,y)&(noise(np.c_[x,y,0*x],.9,3.)>-.25); x,y=x[w],y[w]; n=len(x); z=H(x,y); a=rng.uniform(0,2*pi,n); l=rng.uniform(.6,1.4,n)*g; d=np.c_[np.cos(a),np.sin(a)]; s=np.c_[-d[:,1],d[:,0]]*.03; P=np.c_[x,y]; V=np.stack([np.c_[P-s,z-.02],np.c_[P+s,z-.02],np.c_[P+d*l[:,None]*.25+s*.7,z+l*.65],np.c_[P+d*l[:,None]*.25-s*.7,z+l*.65],np.c_[P+d*l[:,None]*.7,z+l]],1).reshape(-1,3); q=np.array([[0,1,2,3],[3,2,4,4]]); F=(np.arange(n)[:,None,None]*5+q).reshape(-1,4); t=np.tile([.0,.0,.6,.6,1],n)[:,None]*np.repeat(rng.uniform(.6,1,n),5)[:,None]; k.p.setdefault('gras',[]).append((V,F,hexc(c[0])*(1-t)+hexc(c[1])*t))
def treppe(k,a,b,w=2.4,tint='#a89f98',gel=False):
    a,b=np.array(a,float),np.array(b,float); e=b-a; n=max(2,int(round(abs(e[2])/.24))); an=math.atan2(e[1],e[0]); M=rot(0,0,an); l=math.hypot(e[0],e[1])/n
    for i in range(n):
        p=a+e*(i+.5)/n; y=-w/2; 
        while y<w/2-.05: g=min(U(.55,.95),w/2-y); k.box(p+M@np.array([0,y+g/2,-.16]),(l*1.25,g*.98,.42),'stein',M,.065,hexc(tint)*U(.8,1.18)); y+=g
    if gel:
        for s in(-1,1):
            for i in range(0,n+1,max(2,n//4)): p=a+e*i/n+M@np.array([0,s*(w/2+.18),.2]); k.box(p,(.42,.42,1.1),'stein',M,.09,hexc(tint)*U(.85,1.1)); k.box(p+[0,0,.6],(.54,.54,.14),'stein',M,.05,hexc(tint)*1.15)
# ---- Materialien
def stoffe():
    def mk(n,rough,var=.25,ns=3.,bump=.25,bs=14.,metal=0,emi=None,kante=.35,sss=0,spec=.35,trans=0,streif=None,coat=0):
        m=bpy.data.materials.new(n); N=m.node_tree.nodes; l=m.node_tree.links.new; B=N['Principled BSDF']; B.inputs['Roughness'].default_value=rough; B.inputs['Metallic'].default_value=metal; B.inputs['Specular IOR Level'].default_value=spec; B.inputs['Coat Weight'].default_value=coat; B.inputs['Coat Roughness'].default_value=.2
        c=N.new('ShaderNodeVertexColor'); c.layer_name='C'; out=c.outputs[0]; tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); l(tc.outputs['Object'],mp.inputs[0])
        if streif: mp.inputs['Scale'].default_value=streif
        no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=ns; no.inputs['Detail'].default_value=5; l(mp.outputs[0],no.inputs['Vector'])
        if var: r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.25; r.inputs[2].default_value=.75; r.inputs[3].default_value=1-var; r.inputs[4].default_value=1+var*.7; l(no.outputs[0],r.inputs[0]); mu=N.new('ShaderNodeVectorMath'); mu.operation='SCALE'; l(out,mu.inputs[0]); l(r.outputs[0],mu.inputs['Scale']); out=mu.outputs[0]
        if kante: # abgewetzte, hellere Kanten und dunkle Fugen wie handgemalt
            bv=N.new('ShaderNodeBevel'); bv.samples=3; bv.inputs[0].default_value=.045; ge=N.new('ShaderNodeNewGeometry'); d=N.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; l(bv.outputs[0],d.inputs[0]); l(ge.outputs['Normal'],d.inputs[1]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.97; r.inputs[2].default_value=.8; r.inputs[3].default_value=1; r.inputs[4].default_value=1+kante; l(d.outputs['Value'],r.inputs[0]); mu=N.new('ShaderNodeVectorMath'); mu.operation='SCALE'; l(out,mu.inputs[0]); l(r.outputs[0],mu.inputs['Scale']); out=mu.outputs[0]
            ao=N.new('ShaderNodeAmbientOcclusion'); ao.samples=4; ao.inputs['Distance'].default_value=.5; r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.15; r.inputs[2].default_value=.8; r.inputs[3].default_value=.45; r.inputs[4].default_value=1; l(ao.outputs['AO'],r.inputs[0]); mu=N.new('ShaderNodeVectorMath'); mu.operation='SCALE'; l(out,mu.inputs[0]); l(r.outputs[0],mu.inputs['Scale']); out=mu.outputs[0]
        l(out,B.inputs['Base Color'])
        if bump: n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=bs; n2.inputs['Detail'].default_value=4; l(mp.outputs[0],n2.inputs['Vector']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.05; l(n2.outputs[0],b.inputs['Height']); LEICHT and kante and l(bv.outputs[0],b.inputs['Normal']); l(b.outputs[0],B.inputs['Normal'])
        if emi: B.inputs['Emission Color'].default_value=(*emi[0],1); B.inputs['Emission Strength'].default_value=emi[1]; B.inputs['Base Color'].default_value=(*emi[0],1)
        if sss: B.inputs['Subsurface Weight'].default_value=sss; B.inputs['Subsurface Radius'].default_value=(.2,.12,.08)
        if trans: # durchscheinendes Laub
            t=N.new('ShaderNodeBsdfTranslucent'); mx=N.new('ShaderNodeMixShader'); mx.inputs[0].default_value=trans; l(out,t.inputs[0]); l(B.outputs[0],mx.inputs[1]); l(t.outputs[0],mx.inputs[2]); l(mx.outputs[0],N['Material Output'].inputs[0])
        return m
    mk('stein',.82,.28,2.6,.5,9); mk('fels',.86,.32,1.6,.7,5,kante=.5); mk('pflaster',.75,.25,3,.4,10); mk('holz',.7,.32,5,.5,16,streif=(1,1,1)); mk('rinde',.9,.35,5,.9,9,kante=.2); mk('putz',.9,.13,2.2,.25,12,kante=.06); mk('ziegel',.55,.22,4,.3,12,kante=.4,coat=.1); mk('lack',.55,.2,5,.3,14); mk('eisen',.45,.2,5,.3,14,.85); mk('gold',.28,.1,5,.1,14,1,kante=.2)
    mk('stoff',.85,.1,6,.25,40,kante=.1); mk('frucht',.35,.1,5,0,kante=0,coat=.4); mk('bluete',.6,.1,5,0,kante=0,sss=.3); mk('laub',.6,.1,3,0,kante=0,trans=.35); mk('laubk',.9,.2,3,0,kante=0); mk('gras',.7,.12,1,0,kante=0,trans=.35); mk('boden',.95,.2,1.1,.5,7,kante=0); mk('schnee',.6,.05,1.5,.3,6,kante=0,sss=.25); mk('wolke',1,.04,1,0,kante=0,sss=.6)
    mk('glut',.4,0,1,0,emi=((1,.55,.16),3.2),kante=0); mk('flamme',.4,0,1,0,emi=((1,.60,.2),16),kante=0); mk('glas',.15,0,1,0,emi=((.10,.16,.28),.5),kante=0,spec=.8); mk('rune',.3,0,1,0,emi=((.25,.95,1),6),kante=0); mk('runev',.3,0,1,0,emi=((.55,.18,1),4),kante=0); mk('kristall',.1,.1,2,0,kante=.5,spec=.8,coat=1); mk('lava',.5,0,1,0,emi=((1,.24,.03),7),kante=0)
    m=mk('wasser',.07,.15,.7,.22,2.2,kante=0,spec=.6); 
    for n,c in(('gold',(1,.62,.18)),('wasser',None)):
        if c: N=bpy.data.materials[n].node_tree; B=N.nodes['Principled BSDF']; N.links.remove(B.inputs['Base Color'].links[0]); B.inputs['Base Color'].default_value=(*c,1)
    K=mk('portal',.4,0,1,0,kante=0).node_tree; B=K.nodes['Principled BSDF']; v=[n for n in K.nodes if n.type=='VERTEX_COLOR'][0]; K.links.new(v.outputs[0],B.inputs['Emission Color']); B.inputs['Emission Strength'].default_value=2.1
    K=bpy.data.materials['kristall'].node_tree; B=K.nodes['Principled BSDF']; v=[n for n in K.nodes if n.type=='VERTEX_COLOR'][0]; K.links.new(v.outputs[0],B.inputs['Emission Color']); B.inputs['Emission Strength'].default_value=1.6
def bauen(k,sc):
    n=0
    for mat,l in k.p.items():
        o=np.cumsum([0]+[len(v) for v,_,_ in l]); V=np.concatenate([v for v,_,_ in l]); F=np.concatenate([f+q for (_,f,_),q in zip(l,o)]); C=np.concatenate([np.broadcast_to(c,(len(v),3)) for v,_,c in l]); tri=F[:,2]==F[:,3]
        ls=np.where(tri,3,4); flat=F.ravel()[~(np.repeat(tri,4)&(np.tile(np.arange(4),len(F))==3))]; me=bpy.data.meshes.new(mat); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype('f4').ravel()); me.loops.add(len(flat)); me.loops.foreach_set('vertex_index',flat.astype('i4')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.r_[0,np.cumsum(ls)[:-1]].astype('i4')); me.update(calc_edges=True); me.shade_smooth(); me.color_attributes.new('C','FLOAT_COLOR','POINT').data.foreach_set('color',np.c_[C.clip(0,1.5),np.ones(len(C))].astype('f4').ravel()); me.materials.append(bpy.data.materials[mat]); ob=bpy.data.objects.new(mat,me); sc.collection.objects.link(ob); n+=len(F)
    for p,e,c,r in k.licht: L=bpy.data.lights.new('p','POINT'); L.energy=e*6; L.color=c; L.shadow_soft_size=r; ob=bpy.data.objects.new('p',L); ob.location=Vector(p); sc.collection.objects.link(ob)
    print('Flächen',n,'Lichter',len(k.licht),flush=True)
