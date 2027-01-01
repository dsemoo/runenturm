# Baukasten für die normalen Gegner: Ton-Fabrik, Arm-/Waffenachsen und die Kleinteile, die fast jeder braucht
from form import *
nz=lambda a:np.array(a,F)/ln(np.array(a,F))
def neu():
    S={}
    def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
    return S,T
def arm(EB,H): # Richtung des Unterarms und die Seite, auf der die Finger liegen (linke Hand)
    U=nz(V(*H)-V(*EB)); return U,V(-U[1],U[0],0)
def waffe(H,U,N,links=False): # Punkt an der Waffe: n quer, u armabwärts, z nach vorn (4 m vorgelagert wie im Spiel)
    k=1 if links else -1; W=V(k*H[0],H[1],4.02); u_=V(k*U[0],U[1],0); n_=V(k*N[0],N[1],0); return (lambda n,u,z:tuple(W+n_*n+u_*u+V(0,0,z))),u_,n_
def zot(q,o,b,L,w,d=.5): # eine Strähne: an der Wurzel rund, zur Spitze dünn, nach b gewölbt
    q=V(*q); o=nz(o); b=V(*b); b=nz(b-o*(b@o)+V(1e-4,0,0)); return tube([tuple(q-o*L*.1),tuple(q+o*L*.35+b*L*.12),tuple(q+o*L*.72+b*L*.08),tuple(q+o*L-b*L*.04)],[w*.7,w,w*.62,.006],8,(tuple(b),d))
def auge(s,T,E,R,oben=.010,neig=(-.55,1,0),unten=.046,farbe='#fff0c8',d=.018,k=.008,bone='head'): # Augapfel mit Höhle und zwei Lidern
    E=V(*E); s.cut(ell(tuple(E+V(0,0,R*.4)),(R*1.18,R*.95,R)),.014).add(lid(E,R,1,oben,neig,d),bone,k).add(lid(E,R,0,unten,None,d),bone,k); T('auge',farbe,.0050,700,True,.05,0,.3).add(ell(tuple(E),R),bone)
def knochen(s,a,b,r,bone,k=.02): a,b=V(*a),V(*b); s.add(tube([tuple(a),tuple(a*.75+b*.25),tuple((a+b)/2),tuple(a*.25+b*.75),tuple(b)],[r*1.45,r*.92,r*.78,r*.92,r*1.40],12),bone,k)
def klinge(w,P,t,u_,n_,z0): # flache Klinge: Umriss P in (u,z), Dicke t, zur Schneide hin dünn
    C=V(*w(0,0,0)); Q=[(a,b) for a,b in P]
    def f(p): q=p-C; x=q@u_; z=q[...,2]; n=q@n_; e=poly2(x,z,Q); return smax(e,np.abs(n)-np.minimum(t,.004-e*.42),.004)*.9
    A=np.array(P); m=(A.min(0)+A.max(0))/2; return custom(f,w(0,float(m[0]),float(m[1])),float(ln(A-m).max())+.02)
def zacke(q,o,L,r,ecken=3): # Kristall: sechseckiger Schaft mit Spitze
    q=V(*q); o=nz(o); u=nz(np.cross(o,V(.13,.2,1))); v=np.cross(o,u)
    def f(p): w=(p-q)@o; a=(p-q)@u; b=(p-q)@v; h=np.maximum(np.maximum(np.abs(a),np.abs(a*.5+b*.866)),np.abs(a*.5-b*.866)); return smax(h-r,np.maximum(w*.60+h*.80-L*.60,-w-.08),.004)
    return custom(f,tuple(q+o*L*.4),L*.8)
def feder(q,o,b,L,w,d=.20,bog=.06): # Feder: Ansatz q, Richtung o, Flächennormale b, Kiel leicht gebogen
    q=V(*q); o=nz(V(*o)); b=V(*b); b=nz(b-o*(b@o)); return tube([tuple(q-o*L*.06),tuple(q+o*L*.30+b*L*bog),tuple(q+o*L*.68+b*L*bog*.8),tuple(q+o*L*.90),tuple(q+o*L-b*L*bog*.6)],[w*.55,w*.95,w,w*.62,.005],8,(tuple(b),d),.14,2,tuple(b))
def band(c,rx,rz,h,t=.016,kipp=(0,0),dy=0): # Binde oder Gürtel: elliptischer Streifen um die Hochachse, schräg gezogen
    c=V(*c); return custom(lambda p:smax(np.abs(np.sqrt(((p[...,0]-c[0])/rx)**2+((p[...,2]-c[2])/rz)**2)-1)*min(rx,rz)-t,np.abs(p[...,1]-c[1]-kipp[0]*(p[...,0]-c[0])-kipp[1]*(p[...,2]-c[2]))-h,.007)*.85,tuple(c),max(rx,rz)+h+max(map(abs,kipp))*max(rx,rz)+.04)
def wickel(s,a,b,r0,r1,n,bone,t=.014,ph=0.): # Binden um ein Glied von a nach b, abwechselnd gekippt
    a,b=V(*a),V(*b); u=nz(b-a); q=nz(np.cross(u,V(0,0,1)))
    for i in range(n): f=(i+.5)/n; k=nz(u+q*(.30 if i%2 else -.22)+V(0,0,.12*np.sin(i*2+ph))); c=a+(b-a)*f; r=r0+(r1-r0)*f; h=ln(b-a)/n*.56; s.add(custom(lambda p,c=c,k=k,r=r,h=h:(lambda w:smax(np.abs(ln(w-(w@k)[...,None]*k)-r)-t,np.abs(w@k)-h,.007)*.85)(p-c),tuple(c),r+h+t),bone,.003)
