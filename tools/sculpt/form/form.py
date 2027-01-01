# Ton-Stufe: Figuren als Abstandsfelder formen (weich verschmelzen, einschneiden, Platten mit Dicke), dann hochaufgelöstes Netz.
# Koordinaten wie im Spiel: x links, y oben, z vorn. Alle Längen in Metern.
import numpy as np
from skimage.measure import marching_cubes
F=np.float32
def V(*a): return np.array(a,F)
def rot(rx=0,ry=0,rz=0):
    c,s=np.cos,np.sin; X=np.array([[1,0,0],[0,c(rx),-s(rx)],[0,s(rx),c(rx)]]); Y=np.array([[c(ry),0,s(ry)],[0,1,0],[-s(ry),0,c(ry)]]); Z=np.array([[c(rz),-s(rz),0],[s(rz),c(rz),0],[0,0,1]]); return (Z@Y@X).astype(F)
ln=lambda q:np.sqrt((q*q).sum(-1))
smin=lambda a,b,k:np.minimum(a,b)-np.maximum(k-np.abs(a-b),0)**2/(4*k) if k>0 else np.minimum(a,b)
smax=lambda a,b,k:-smin(-a,-b,k)
# Grundformen: (Funktion, Mitte, Reichweite)
def ell(c,r,R=None):
    c=V(*c); r=V(*r) if np.ndim(r) else V(r,r,r)
    def f(p):
        q=p-c; q=q@R if R is not None else q; a=ln(q/r); b=ln(q/(r*r))+1e-9; return a*(a-1)/b
    return f,c,float(r.max())
def box(c,h,r=.01,R=None,ch=0):
    c=V(*c); h=V(*h)
    def f(p):
        q=p-c; u=np.abs(q@R if R is not None else q); q=u-h+r; d=ln(np.maximum(q,0))+np.minimum(q.max(-1),0)-r
        if ch: # schräg geschliffene Kanten
            for i,j in ((0,1),(1,2),(0,2)): d=smax(d,(u[...,i]-h[i]+u[...,j]-h[j]+ch)/1.4142,.004)
        return d
    return f,c,float(ln(h))
def cap(a,b,ra,rb=None):
    a,b=V(*a),V(*b); rb=ra if rb is None else rb; ba=b-a; L=float(ba@ba)+1e-9
    def f(p): q=p-a; h=np.clip(q@ba/L,0,1); return ln(q-h[...,None]*ba)-(ra+(rb-ra)*h)
    return f,(a+b)/2,float(np.sqrt(L))/2+max(ra,rb)
def curve(P,n=14):
    P=np.array(P,float); t=np.linspace(0,len(P)-1,n); out=[]
    for u in t: # Catmull-Rom
        i=min(int(u),len(P)-2); s=u-i; p=[P[max(0,min(len(P)-1,i+j))] for j in(-1,0,1,2)]; out.append(.5*(2*p[1]+(p[2]-p[0])*s+(2*p[0]-5*p[1]+4*p[2]-p[3])*s*s+(3*p[1]-p[0]-3*p[2]+p[3])*s**3))
    return np.array(out,F)
def tube(P,r,n=14,flat=None,groove=0,gn=5,up=(0,1,0),tw=0):
    """geschwungener Strang. r: Radien an den Stützpunkten; flat=(Richtung, Faktor) drückt ihn flach; groove: Rillen längs"""
    C=curve(P,n); rr=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(r)),r).astype(F); S=None; fd=None
    if flat: fd=V(*flat[0]); fd/=ln(fd); fk=flat[1]
    c=(C.min(0)+C.max(0))/2; R=float(ln(C-c).max()+rr.max()); u=C[-1]-C[0]; u=u/(float(u@u)+1e-9); ab=lambda q:ln(q-C[0]-np.clip((q-C[0])@u,0,1)[...,None]*(C[-1]-C[0])); dick=float(ab(C).max()+rr.max())
    def f(p):
        if p.ndim==4: # im Gitter nur nahe Punkte genau rechnen, weiter weg reicht die Schranke
            d0=ab(p)-dick; m=d0<.18; d0[m]=f(p[m]); return d0
        best=None
        for i in range(n-1):
            a,b=C[i],C[i+1]; ba=b-a; L=float(ba@ba)+1e-9; q=p-a; h=np.clip(q@ba/L,0,1); w=q-h[...,None]*ba
            if flat: w=w+((w@fd)*(1/fk-1))[...,None]*fd
            l=ln(w); rad=rr[i]+(rr[i+1]-rr[i])*h
            if groove:
                t=ba/np.sqrt(L); e=np.cross(t,V(*up)); e=e/(ln(e)+1e-6); g=np.cross(t,e); an=np.arctan2(w@g,w@e)+tw*(i+h)/n; rad=rad*(1-groove*(1-np.abs(np.sin(an*gn/2)))**2.2)
            d=l-rad; d=d*fk if flat and fk<1 else d; best=d if best is None else np.minimum(best,d)
        return best
    return f,c,R
def custom(f,c,R): return f,V(*c),R
class Ton:
    def __init__(s,name,col,vox=.006,tris=1000,sym=False,rough=.6,metal=0,glow=0,tau=.03): s.n=name; s.col=col; s.vox=vox; s.tris=tris; s.sym=sym; s.rough=rough; s.metal=metal; s.glow=glow; s.o=[]; s.tau=tau; s.paints=[]; s.disp=None
    def add(s,pr,bone,k=.03): s.o.append(('+',pr,k,bone)); return s
    def cut(s,pr,k=.02): s.o.append(('-',pr,k,None)); return s
    def both(s,pr,k=.02): s.o.append(('&',pr,k,None)); return s
    def groove(s,pr,depth,k=.02): s.o.append(('g',pr,depth,k)); return s  # weiche Rille entlang einer Form
    def field(s,p,lo=None,vox=None):
        """p: (…,3). Mit Gitter (lo,vox) wird jede Form nur in ihrer Umgebung gerechnet"""
        d=np.full(p.shape[:-1],9.,F); q=p
        if s.sym: q=p.copy(); q[...,0]=np.abs(q[...,0])
        for t,(f,c,R),k,b in s.o:
            sl=...
            if lo is not None and t in '+g':
                m=R+(k if t=='+' else b*3)+.05; a=np.floor((c-m-lo)/vox).astype(int); e=np.ceil((c+m-lo)/vox).astype(int); 
                if s.sym and c[0]-m<0: a[0]=0
                a=np.maximum(a,0); e=np.minimum(e,p.shape[:3]); 
                if (e<=a).any(): continue
                sl=tuple(slice(i,j) for i,j in zip(a,e))
            x=f(q[sl])
            if t=='+': d[sl]=smin(d[sl],x,k)
            elif t=='-': d[sl]=smax(d[sl],-x,k)
            elif t=='&': d[sl]=smax(d[sl],x,k)
            else: d[sl]=d[sl]+k*np.exp(-(x/b)**2)
        if s.disp is not None: d=d+s.disp(q,d)
        return d
    def bones(s,p):
        """Gewichte je Knochen aus der Nähe zu den Formen; 'arm'/'leg'… bekommt L oder R nach der Seite"""
        q=p.copy(); 
        if s.sym: q[:,0]=np.abs(q[:,0])
        W={}; ds=[]
        for t,(f,c,R),k,b in s.o:
            if t=='+': ds.append((b,f(q)))
        m=np.min([d for _,d in ds],0)
        for b,d in ds: W[b]=W.get(b,0)+np.exp(-np.clip((d-m)/s.tau,0,40))
        out={}
        for b,w in W.items():
            if b[-1]=='*': l=p[:,0]>0; out[b[:-1]+'L']=out.get(b[:-1]+'L',0)+w*l; out[b[:-1]+'R']=out.get(b[:-1]+'R',0)+w*~l
            else: out[b]=out.get(b,0)+w
        for a,b in (('handL','off'),('handR','wep')): # Hände und Waffen hängen an eigenen Knochen
            if a in out: out[b]=out.get(b,0)+out.pop(a)
        return out
    def mesh(s,q=1.):
        vox=s.vox*q; lo=np.full(3,9.); hi=np.full(3,-9.)
        for t,(f,c,R),k,b in s.o:
            if t=='+': lo=np.minimum(lo,c-R-.02); hi=np.maximum(hi,c+R+.02)
        if s.sym: lo[0]=-vox*2.5
        if getattr(s,'zb',None): lo[2],hi[2]=s.zb
        n=np.ceil((hi-lo)/vox).astype(int)+1
        if not s.sym and not getattr(s,'zb',None) and n.prod()>2e7: return s.bloecke(lo,n,vox)
        g=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*vox for i in range(3)],indexing='ij'),-1).astype(F)
        d=s.field(g,lo,vox)
        if s.sym: # halbe Figur rechnen und spiegeln: Ebene liegt bei x=0 zwischen den Punkten
            r=d[3:][::-1]; d=np.concatenate([r,d[3:]],0); lo=lo.copy(); lo[0]=.5*vox-(len(r))*vox
        d=np.pad(d,1,constant_values=.05); v,f,_,_=marching_cubes(d,0.); v=(v-1)*vox+lo
        return v.astype(F),f
    def auf(s,q,hoch=0.):
        """Punkt auf die Oberfläche ziehen (für Fell, Moos, Stiche); gibt Punkt und Normale"""
        q=V(*q); D=lambda P:s.field(np.array(P,F)[:,None,None,:])[:,0,0]; e=np.eye(3,dtype=F)*.008
        for _ in range(7): a=D(np.r_[[q],q+e,q-e]); g=a[1:4]-a[4:7]; g=g/(ln(g)+1e-9); q=q-g*float(a[0])
        return q+g*hoch,g
    def bloecke(s,lo,n,vox,B=64):
        """Große Figuren (Flügel) in Würfeln rechnen: nur wo Formen sind. Randpunkte benachbarter Würfel sind gleich und werden verschweißt"""
        A=[(c-R-k-.05-lo,c+R+k+.05-lo) for t,(f,c,R),k,b in s.o if t=='+']; A0=np.array([a for a,_ in A])/vox; A1=np.array([b for _,b in A])/vox; VS=[]; FS=[]; m=0
        for i in np.ndindex(*[int(np.ceil(x/B)) for x in n]):
            o=np.array(i)*B
            if not ((A1>o)&(A0<o+B)).all(1).any(): continue
            l=lo+o*vox; d=s.field(np.stack(np.meshgrid(*[lo[j]+(o[j]+np.arange(B+1))*vox for j in range(3)],indexing='ij'),-1).astype(F),l,vox)
            if d.min()>=0 or d.max()<=0: continue
            v,f,_,_=marching_cubes(d,0.); VS.append(v.astype(float)+o); FS.append(f+m); m+=len(v)
        v=np.concatenate(VS); f=np.concatenate(FS); _,a,b=np.unique(np.round(v*1e3).astype(np.int64),axis=0,return_index=True,return_inverse=True); f=b.reshape(-1)[f]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,2]!=f[:,0])]
        return (v[a]*vox+lo).astype(F),f
# ---------- Bausteine für alle Figuren ----------
pi=np.pi
def ring(y,rx,rz,h_,t,zc=.03,ty=0): # umlaufendes Band mit runden Kanten
    def f(p):
        q=p-V(0,y,zc); l=np.sqrt((q[...,0]/rx)**2+(q[...,2]/rz)**2); d=(l-1)*min(rx,rz); a=np.abs(d)-t+.008; b=np.abs(q[...,1]-ty*q[...,2])-h_+.008; return np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2)+np.minimum(np.maximum(a,b),0)-.008
    return custom(f,(0,y,zc),max(rx,rz)+.04)
def schale(c,r,t,ax,lo,hi=9): # Kugelschale mit Dicke, an der Achse abgeschnitten
    c=V(*c); r=V(*r)
    def f(p): q=p-c; a=ln(q/r); d=a*(a-1)/(ln(q/(r*r))+1e-9); y=q@ax; return smax(smax(np.abs(d)-t,lo-y,.010),y-hi,.010)
    return custom(f,tuple(c),float(r.max())+t)
def reif(c,ax,r,t,sq=1.): # Zierreif um eine Achse, abgeflacht
    c=V(*c)
    def f(p): q=p-c; y=q@ax; l=ln(q-y[...,None]*ax); return np.sqrt((l-r)**2+(y*sq)**2)-t
    return custom(f,tuple(c),r+t)
def lid(E,r,up,o=None,a=None,d=.0135): # Augenlid mit Dicke um einen Augapfel (E, Radius r); o: wie weit geöffnet, a: Neigung
    a=V(*a) if a is not None else V(-.20,1,-.05) if up else V(.12,-1,.10); a=a/ln(a); o=(.036 if up else .042) if o is None else o
    return custom(lambda p:smax(smax(ln(p-E)-r-d,-(ln(p-E)-r+d*.35),.006),o-(p-E)@a,.012),tuple(E),r+d)
hexc=lambda c:np.array([int(c[i:i+2],16)/255 for i in (1,3,5)])
def blob(p,c,r,sym=True):
    q=p.copy(); q[:,0]=np.abs(q[:,0]) if sym else q[:,0]; return np.exp(-((((q-np.array(c))/np.array(r))**2).sum(1)))[:,None]
lay=lambda c,f,k:c*(1-f)+c*np.array(k)*f # Lasur: Farbe c mit Faktor k abtönen
def augen(p,E,R,iris,blick=(-.06,-.10,1),pup=.27,weiss='#fff8ee',schlitz=0): # Iris mit Verlauf, dunkler Ring, Pupille, Glanzpunkt
    sd=np.sign(p[:,:1]); g=(p-E*np.c_[sd,np.ones((len(p),2))])/R; b=np.array(blick,float); b/=np.linalg.norm(b); d=np.arccos(np.clip(g@b,-1,1))[:,None]; ir=hexc(iris); st=lambda a,e:np.clip((d-a)/e,0,1)
    c=np.tile(hexc(weiss),(len(p),1)); c=c*(1-.28*np.clip((g[:,1:2]-.15)*1.6,0,1)); i=ir*(.62+.75*np.clip(.42-(g-b)[:,1:2]*1.1,0,1)); i=i*(1-st(.50,.06))+ir*.22*st(.50,.06); c=i*(1-st(.60,.03))+c*st(.60,.03); d=np.sqrt(((g-b)[:,:1]*schlitz)**2+((g-b)[:,1:2]*.62)**2) if schlitz else d; c=.03*(1-st(pup,.03))+c*st(pup,.03)
    l=np.array([.30,.34,1.]); l/=np.linalg.norm(l); k=np.clip((.13-np.arccos(np.clip(g@l,-1,1))[:,None])/.03,0,1); return c*(1-k)+k
def mansch(c,U,N,r0,r1,h_,t,n=10): # Armschiene, kantig, um die Armrichtung U
    c=V(*c)
    def f(p):
        q=p-c; y=q@U; a=np.arctan2(q[...,2],q@N); l=np.sqrt((q@N)**2+q[...,2]**2); k=2*pi/n; a=(a+k/2)%k-k/2; l=l*np.cos(a); rr=r0+(r1-r0)*(y/h_+1)/2; return smax(np.abs(l-rr)-t,np.abs(y)-h_,.012)
    return custom(f,tuple(c),max(r0,r1)*1.1+h_)
def bahn(a,w,y0,y1,out,rag,rx,rz,zc,t=.013): # hängende Stoff- oder Lederbahn, unten ausgefranst
    c=V(np.sin(a)*rx,0,zc+np.cos(a)*rz); nx=V(np.sin(a)*.9,0,np.cos(a)); nx/=ln(nx); tx=V(nx[2],0,-nx[0])
    def f(p):
        q=p-c; x=q@tx; n=q@nx; y=p[...,1]; u=np.clip((y0-y)/(y0-y1),0,1.3); n=n-out*u**1.4+.012*np.cos(x*pi/w)*u-.012*u; e=y1+rag*(np.abs(((x/w*1.5+.2)%1)-.5)*2-.5)
        return smax(smax(np.abs(n)-t,np.abs(x)-w*(1+.12*u),.018),np.maximum(e-y,y-y0),.018)*.8
    return custom(f,(float(c[0]),(y0+y1)/2,float(c[2])),max(w,(y0-y1)/2)+out+.06)
def faust(s,kr,H,U,N,g=1.): # Faust um einen Griff längs z: Handrücken, drei dicke Finger, Daumen; kr: Ton für Krallen
    H=V(*H); h=lambda n,u,z:tuple(H+(N*n+U*u+V(0,0,z))*g); R=rot(0,0,float(np.arctan2(U[1],U[0])))
    s.add(box(h(.062,-.03,0),(.092*g,.070*g,.140*g),.055*g,R),'fore*',.05).add(ell(h(.02,-.075,0),(.10*g,.09*g,.125*g),R),'fore*',.05)
    for i,z in enumerate((-.100,0,.100)):
        a=.004*(i==1); s.add(tube([h(.075+a,.02,z),h(.075+a,.085+a,z),h(.0,.135+a,z*.98),h(-.085,.105,z*.95),h(-.108,.03,z*.9)],[.056*g,.063*g,.060*g,.057*g,.047*g],12),'fore*',.016*g).add(ell(h(.092,.052,z),(.045*g,.045*g,.04*g)),'fore*',.022*g)
        if kr is not None: kr.add(ell(h(-.146,.022,z*.9),(.026*g,.044*g,.034*g),R),'fore*',0)
    s.add(tube([h(.045,-.085,.085),h(.030,-.045,.165),h(-.030,.015,.182),h(-.080,.055,.160)],[.058*g,.060*g,.056*g,.044*g],10),'fore*',.014*g)
def platten(S,basis,h,fuge=.010,k=.030): # Schildkrötenplatten: Felder um die Saatpunkte S, gewölbt auf der Fläche basis(p)
    S=np.array(S,F)
    def f(p):
        d=np.stack([ln((p-c)) for c in S],-1); d=np.partition(d,1,axis=-1); return smax(basis(p)-h,fuge-(d[...,1]-d[...,0])/2,k)
    return f
def poly2(x,y,P): # vorzeichenrichtiger Abstand zu einem Vieleck in der Ebene
    P=np.array(P,F); d=np.full(x.shape,9.,F); s=np.ones(x.shape,F); j=len(P)-1
    for i in range(len(P)):
        ex,ey=P[j]-P[i]; wx,wy=x-P[i][0],y-P[i][1]; h=np.clip((wx*ex+wy*ey)/(ex*ex+ey*ey+1e-12),0,1); d=np.minimum(d,(wx-ex*h)**2+(wy-ey*h)**2); a=y>=P[i][1]; b=y<P[j][1]; c=ex*wy>ey*wx; s=np.where((a&b&c)|(~a&~b&~c),-s,s); j=i
    return s*np.sqrt(d)
def klaue(s,kr,H,U,N,g=1.,n=3,kl=1.): # offene Hand: Ballen, gespreizte Finger mit zwei Gliedern, Daumen; kr: Ton für Krallen
    H=V(*H); h=lambda n_,u,z:tuple(H+(N*n_+U*u+V(0,0,z))*g); R=rot(0,0,float(np.arctan2(U[1],U[0]))); s.add(ell(h(0,.035,.005),(.100*g,.066*g,.112*g),R),'fore*',.05)
    for z in np.linspace(-1,1,n):
        zz=z*.078; q=[h(.022,.075,zz),h(.048,.150,zz*1.35),h(.016,.222,zz*1.55),h(-.030,.262,zz*1.6)]; s.add(tube(q,[.046*g,.044*g,.040*g,.034*g],10),'fore*',.018*g).add(ell(h(.052,.150,zz*1.35),(.040*g,.040*g,.036*g)),'fore*',.014*g)
        if kr is not None: kr.add(tube([h(-.022,.255,zz*1.6),h(-.056,.296,zz*1.65),h(-.110,.312,zz*1.65)],[.029*g,.023*g,.003],8),'fore*',0)
    q=[h(-.02,.020,.085),h(-.045,.070,.150),h(-.065,.135,.165)]; s.add(tube(q,[.045*g,.042*g,.034*g],9),'fore*',.018*g)
    if kr is not None: kr.add(tube([h(-.062,.130,.165),h(-.085,.170,.168),h(-.125,.192,.160)],[.028*g,.021*g,.003],8),'fore*',0)
def zyl(c,ax,r0,r1,h,rd=.012): # Kegelstumpf um eine Achse, Kanten gerundet; h: halbe Höhe
    c=V(*c); ax=V(*ax); ax=ax/ln(ax)
    def f(p): q=p-c; y=q@ax; l=ln(q-y[...,None]*ax); return smax(l-(r0+(r1-r0)*np.clip(y/h*.5+.5,0,1)),np.abs(y)-h,rd)
    return custom(f,tuple(c),float(np.hypot(max(r0,r1),h)))
def zahnrad(c,ax,r,h,n,t=.10,loch=0,sp=0): # Zahnrad: n Zähne der Tiefe t·r, Loch in der Mitte, sp Speichen
    c=V(*c); ax=V(*ax); ax=ax/ln(ax); u=np.cross(ax,V(.13,1,.07) if abs(ax[1])<.9 else V(1,0,.1)); u=u/ln(u); v=np.cross(ax,u)
    def f(p):
        q=p-c; y=q@ax; x=q@u; z=q@v; l=np.hypot(x,z); a=np.arctan2(z,x); d=(l-r*(1-t*.5+t*.5*np.clip(np.cos(a*n)*3,-1,1)))*.8
        if loch: d=smax(d,loch-l,.008)
        if sp: w=np.abs(((a*sp/(2*pi))%1)-.5)*2*pi/sp*l; d=smax(d,-np.maximum(np.maximum(.075*r+.01-(pi/sp*l-w),l-r*(1-t)*.80),max(loch*1.6,r*.26)-l),.012)
        return smax(d,np.abs(y)-h,.010)
    return custom(f,tuple(c),float(np.hypot(r,h)))
