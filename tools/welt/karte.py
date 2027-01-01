# karte.py <name> [Lichtproben] [Anteil] [0 Tag, 1 Abend, 2 Nacht] : backt eine begehbare Welt fürs Spiel. Läuft in Blender auf dem PC (pc.py … karte).
# Die Körper kommen in der leichten Fassung aus kit.py, Cycles rechnet Licht und Stoffe auf eine Textur. Der Boden wird aus Blickrichtung der Spielkamera fotografiert.
# Ausgabe out/<name>/: netz.bin (Körper), laub.bin, laub_<zeit>.bin (Farbe je Ecke), boden.bin, weit.bin, koerper_/boden_/weit_<zeit>.webp, plan.json (Laufwege, Höhen, Lampen)
import sys,os,math,json,time,base64,numpy as np,bpy; sys.path[:0]=['.']
from mathutils import Vector; from mathutils.bvhtree import BVHTree; from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,label
import kit as K; from kit import *; from orte import sm,boden
name=sys.argv[1]; SP=int(sys.argv[2]) if len(sys.argv)>2 else 128; AN=float(sys.argv[3]) if len(sys.argv)>3 else 1.; ZEIT=int(sys.argv[4]) if len(sys.argv)>4 else 0; T0=time.time(); sag=lambda *a:print(name,*a,round(time.time()-T0),'s',flush=True)
O=(os.environ.get('RT_MODELLE') or '/tmp/claude-0/s/192687091805/scratchpad/welt')+f'/out/{name}/'; os.makedirs(O,exist_ok=True)
PHI=math.atan2(.81*23-.6,.6*23+.3); BL=np.array([0,-math.cos(PHI),math.sin(PHI)]); AUF=np.array([0,math.sin(PHI),math.cos(PHI)]) # Richtung zur Kamera, oben im Bild
SKAL=1.6 # hellster speicherbarer Wert
# ---- Dörfer: geben Höhe, Wege, Treppen und Körper zurück
def lauf(a,b,x,y): e=np.array([b[0]-a[0],b[1]-a[1]]); L=math.hypot(*e); e=e/L; return (x-a[0])*e[0]+(y-a[1])*e[1],(y-a[1])*e[0]-(x-a[0])*e[1],L # Meter entlang, Meter quer, Länge
def form(hh,T): # Gelände mit Treppen: Höhe zum Laufen, Gelände unter den Stufen, Maske ohne Pflaster
    def stufen(x,y):
        for a,b,w in T: s,v,L=lauf(a,b,x,y); yield a,b,np.abs(v)-w/2,s,L
    def Hh(x,y): # Absätze vor und hinter jeder Treppe eben, auch wenn die Klippe schräg läuft
        h=hh(x,y)
        for a,b,m,s,L in stufen(x,y): m=m<.15; h=np.where(m&(s>=L)&(s<L+1.3),b[2],np.where(m&(s<=0)&(s>-1.2),a[2],h))
        return h
    def grund(x,y):
        h=Hh(x,y)
        for a,b,m,s,L in stufen(x,y): h=np.where((m<1.6)&(s>-.3)&(s<L),np.minimum(h,a[2]+(b[2]-a[2])*np.clip(s/L,0,1)+np.maximum(m,0)*1.5),h); h=np.where((m<-.02)&(s>.12)&(s<L+.2),a[2]+(b[2]-a[2])*np.minimum(s/L,1)-.3,h)
        return h
    return Hh,grund,lambda x,y:np.any([(m<.15)&(s>-.12)&(s<L+1.02) for _,_,m,s,L in stufen(x,y)],0)
def stiege(k,T,tint): # Treppe mit Geländerpfosten, oben eine Plattenreihe als Abschluss
    for a,b,w in T:
        treppe(k,a,b,w,tint,True); an=math.atan2(b[1]-a[1],b[0]-a[0]); M=rot(0,0,an)
        for i in range(4): k.box(np.array(b)+M@np.array([.48,(i-1.5)*w/4,-.09]),(1.0,w/4*.97,.42),'stein',M,.065,hexc(tint)*U(.85,1.15))
def dorf1():
    g,o=1.25,-3.5; X=lambda x:x/g; Y=lambda y:(y-o)/g; w_=lambda p:(p[0]*g,p[1]*g+o,*p[2:]) # Entwurf in kleinem Maß, hier auf Spielgröße
    hh=lambda x,y:1.5*sm(y-.35*x,4.6,5.1)+1.6*sm(y+.3*x,10.4,10.9)+.9*sm(x-.1*y,6.9,7.3)*(1-sm(y,4,5))
    we=lambda x,y:(np.hypot(x,(y+.6))<5.6+.3*np.sin(np.arctan2(y,x)*5))|((np.abs(x+.6-.1*y)<1.6)&(y>2)&(y<12))|((np.abs(y-7.4+.1*x)<1.9)&(np.abs(x)<7.5))|((np.abs(y+.5)<1.5)&(np.abs(x)<8.2))|(np.hypot(x-.6,(y-13.6)*1.2)<3.6); weg=lambda x,y:we(X(x),Y(y))
    T=[(w_(a),w_(b),3.4) for a,b in(((-.75,3.6,0),(-.45,5.6,1.5)),((.2,9.4,1.5),(.45,11.6,3.1)))]
    Hh,grund,ohne=form(lambda x,y:hh(X(x),Y(y)),T)
    z=lambda x,y:float(Hh(np.array([x]),np.array([y]))[0]); k=Kit(); klippen(k,Hh,-21,21,-18,31,34000,'#948a9e',.66)
    k.p={m:[q for q in l if not any(abs(q[0][:,0].mean()-(a[0]+b[0])/2)<w/2+.4 and a[1]-.9<q[0][:,1].mean()<b[1]+1.3 for a,b,w in T)] for m,l in k.p.items()} # keine Felsen auf den Treppen
    stiege(k,T,'#b8aca0')
    H=[];R=[] # Hindernisse (x,y,Radius), Schornsteine
    def welt(t,x,y,r,a=0,s=1,dz=0):
        k.nimm(t,rot(0,0,a),(x,y,z(x,y)+dz),s); H.append((x,y,r))
        if getattr(t,'rauch',None): q=rot(0,0,a)@np.array(t.rauch)*s; R.append((x+q[0],y+q[1],z(x,y)+q[2]))
    def setz(t,x,y,*r,**q): welt(t,x*g,y*g+o,*r,**q)
    F=['#c8452e','#3f7fb0','#7a4ab0','#3f8f6a','#d8862e']; L=['#2f7f8a','#8a3a5a','#4a6a2f']
    for x,y,c,l,a,w,s in((-7.3,3.1,'#c8452e',2,.75,3.1,1.25),(7.4,4.0,'#3f7fb0',1,-.55,3.,1.2),(-5.9,10.6,'#7a4ab0',1,.3,2.8,1.2),(6.1,10.9,'#c8452e',2,-.25,3.4,1.25),(-4.9,16.4,'#3f8f6a',2,.2,3,1.25),(5.4,16.8,'#d8862e',1,-.2,2.8,1.25),(-9.3,-3.4,'#d8862e',1,1.5,2.8,1.15)): setz(haus(w,2.6,l,c,laden=L[int(U(0,3))],schild=l>1,licht=5),x,y,w*.62*s,a,s,-.05)
    for i,(x,y,a,l) in enumerate(((-16.5,7.5,.8,1),(16.5,6.5,-.7,2),(-16,15.5,.5,2),(15.5,16.5,-.5,1),(.5,24.5,0,2),(-9.5,25,.3,1),(10,25.5,-.3,2),(-17,-4,1.3,1),(17.5,-3.5,-1.2,1))): welt(haus(3,2.6,l,F[i%5],laden=L[i%3],licht=4),x,y,2.2,a,1.2,-.05)
    setz(rundturm(1.5,4.6,'#4a4fb8',3),8.9,-4.2,2.,s=1.15); setz(brunnen(),3.6,.6,1.3,.4,1.15); setz(stand(),-4.9,-1.6,1.15,1.1); setz(stand('#2f7fb0','#fff0d0',2.2,('#ffd23a','#c86bff','#ff5a7a')),4.6,8.6,1.15,.1)
    for x,y in((5.1,2.2),(5.5,1.6),(-4.2,3.3),(-5.5,-3.3),(6.3,7.6)): setz(fass(),x,y,.45,0,1,.03)
    for x,y,s in((-4.9,2.5,.75),(6.1,-2.4,.8),(5.9,-1.6,.55),(-5.2,8.1,.7)): setz(kiste(s),x,y,s*.6,U(0,1),1,.03)
    for x,y in((-10.6,6),(10.6,6.5),(-9.8,12),(10.4,13.6),(-7.5,-7.4),(7.1,-7.8),(11.2,1),(-11.6,-.5),(0,19),(-9,18),(9.5,19)): setz(baum(U(3,4),U(1.4,1.8),dicht=800,c=('#4f9a34','#9cd04a') if U(0,1)>.35 else('#c8622a','#ffc04a')),x,y,.6)
    frei=lambda x,y,d:not any(weg(np.array([x+d*math.cos(a)]),np.array([y+d*math.sin(a)]))[0] for a in np.arange(0,6.3,.4)) and all(math.hypot(x-a,y-b)>r+d*.7 for a,b,r in H)
    K.GROB=1.6
    for _ in range(400): # Wald ringsum, vorne niedrig, damit er den Blick nicht verstellt
        x=U(-20,20);y=U(-10,30)
        if frei(x,y,2.3) and len(H)<95: welt(baum(U(3,4.2),U(1.4,1.9),dicht=420,c=('#4f9a34','#9cd04a') if U(0,1)>.25 else('#c8622a','#ffc04a')) if U(0,1)>.35 else tanne(U(4,5.5),1.5),x,y,.9)
    K.GROB=1
    k.nimm(zaun([(-9.5,-14,0),(-4,-14.6,0),(1.5,-14.4,0),(8,-14,0)]))
    for _ in range(150):
        x=U(-19,19);y=U(-17,29)
        if frei(x,y,.5): k.nimm(busch(U(.3,.6),bl=['#ff5a8a','#ffd23a','#b07aff',None][int(U(0,4))]),None,(x,y,z(x,y)))
    for x,y in((-2.6,3.1),(1.3,3.2),(-1.9,9.0),(2.5,9.1),(3.6,-5.2),(-4.2,-5.0)): x,y=x*g,y*g+o; k.box((x,y,z(x,y)+1.05),(.16,.16,2.2),'holz',None,.05,hexc('#6a4226')); laterne(k,(x,y,z(x,y)+2.32),8,g=1.5); H.append((x,y,.25))
    return dict(H=Hh,grund=grund,ohne=ohne,weg=weg,T=T,k=k,hind=H,rauch=R,start=(0,-7.5),mitte=(0,-4),feld=(-14,14,-13.5,22),weit=(-20,20,-17,30),boden=('#5a9a34','#8cc444','#a08a64','#7a7084'),stein='#c0ae90')
def wimpel(k,H,a,b): # Gebetsfahnen zwischen zwei Masten
    a,b=np.array(a),np.array(b)
    for p in(a,b): k.box((p[0],p[1],p[2]-1.45),(.15,.15,3.1),'holz',None,.05,hexc('#6a4226')); H.append((p[0],p[1],.25))
    P=[a+(b-a)*t-np.array([0,0,.75*4*t*(1-t)]) for t in np.linspace(0,1,15)]; k.rohr(P,.022,'holz',6,hexc('#4a3226')); M=rot(0,0,math.atan2(b[1]-a[1],b[0]-a[0]))
    for i in range(1,14): k.box(P[i]-[0,0,.21],(.27,.025,.38),'stoff',M@rot(U(-.25,.25),0,0),.01,hexc(['#e8483a','#ffc83a','#3fa8e0','#5ab84a','#fff0d8'][i%5]))
def berg1(): # Bergpfad: vier Felsinseln über einem See, zwei Wasserfälle, oben Schnee
    I=[(0,-8,7.7,5.7,0.),(6.3,2.7,6.7,4.5,1.9),(-5.4,9.,7.8,4.7,3.9),(4.6,15.9,6.3,4.2,5.8)]; T=[((2.6,-3.6,0),(4.2,-.1,1.9),3.3),((2.4,4.9,1.9),(-1.5,7.6,3.9),3.2),((-1.9,12.1,3.9),(1.0,14.7,5.8),3.2)]; SEE=-4.6
    ab=lambda x,y,a,b,rx,ry:np.hypot((x-a)/rx,(y-b)/ry)+.05*np.sin(np.arctan2(y-b,x-a)*5+a)
    bett=lambda x,y:(1-sm(np.abs(x+8.6-.25*np.sin(y*.9)),1.0,1.45))*(1-sm(y,15.,15.6)) # Bachbett auf der dritten Insel
    def hh(x,y):
        h=-6.+0*x
        for a,b,rx,ry,z in I: h=np.maximum(h,-6+(z+6)*(1-sm(ab(x,y,a,b,rx,ry),.97,1.12)))
        r=np.maximum(sm(np.abs(x),12.5,15.5),sm(y,15.2-.0*x,16.4)*(1-(1-sm(np.abs(x-4.4),6.2,7.6))*(1-sm(y,20.2,21.2)))); r=np.where((y<15.2)&(np.abs(x)<12.5),0,r)
        h=np.maximum(h,-6+(np.clip(1.5+.62*(y+9),0,18)+1.5*np.sin(x*.7)*np.cos(y*.5))*r)
        return np.where((y>3)&(y<14.9),h-bett(x,y)*np.clip(h-3.15,0,.75),h)
    Hh,grund,ohne=form(hh,T); z=lambda x,y:float(Hh(np.array([x]),np.array([y]))[0]); k=Kit(); nah=lambda x,y,z:np.any([(ab(x,y,a,b,rx,ry)<1.16)&(z>h-1.5) for a,b,rx,ry,h in I],0)&(z>-2); klippen(k,grund,-21,21,-18,31,40000,'#a897a8',.68,maske=nah); klippen(k,grund,-21,21,-18,31,40000,'#8a7ea6',1.5,.62,maske=lambda x,y,z:~nah(x,y,z),sub=3,form=(.9,1.05,1.7),cut=9)
    def stoert(q): # kein Fels darf auf Treppe, Weg oder im Bach stehen
        c=q.mean(0); top=q[:,2].max()
        for a,b,w in T:
            s,v,L=lauf(a,b,c[0],c[1])
            if abs(v)<w/2+.2 and -.6<s<L+1 and top>a[2]+(b[2]-a[2])*np.clip(s/L,0,1)+.12: return True
        return abs(c[0]+8.6)<1.3 and 3.2<c[1]<14.8 and top>3.3
    k.p={m:[q for q in l if not stoert(q[0])] for m,l in k.p.items()}
    for a,b,w in T: # Stützfelsen an den Flanken, wo es neben der Treppe tief hinuntergeht
        e=np.array([b[0]-a[0],b[1]-a[1]]); L=math.hypot(*e); e=e/L
        for s in np.arange(-.2,L+1.6,.75):
            for v in(-1,1):
                q=v*(w/2+.62); x,y=a[0]+e[0]*s-e[1]*q,a[1]+e[1]*s+e[0]*q; l=a[2]+(b[2]-a[2])*np.clip(s/L,0,1); t=grund(x+np.array([0,.5,-.5,0,0]),y+np.array([0,0,0,.5,-.5])).min()
                for i,d in enumerate((.62,1.7,2.9,4.2)):
                    if t<l-d-.1: k.kugel((x+U(-.1,.1),y+U(-.1,.1),l-d+U(-.12,.05)),(U(.6,.78),U(.6,.78),U(.66,.8) if i==0 else 1.),'fels',4 if i==0 else 3,rot(U(-.2,.2),U(-.2,.2),U(0,6)),hexc('#a897a8')*U(.75,1.2),.025,2.5,16)
    sch=lambda x,y:np.clip((y+.8*noise(np.c_[x,y,0*x],.8)-4.)/7,0,1)
    platz=lambda x,y:np.any([ab(x,y,a,b,rx,ry)<.78 for a,b,rx,ry,_ in I],0)&(np.abs(x+8.6)>1.7); weg=lambda x,y:(np.any([ab(x,y,a,b,rx,ry)<.94 for a,b,rx,ry,_ in I],0))&~((bett(x,y)>.02)&(y>3))
    for i,(v,f,c) in enumerate(k.p['fels']): n=v-v.mean(0); n=n[:,2]/np.linalg.norm(n,axis=1); t=(sch(v[:,0],v[:,1])*np.clip((n-.45)/.2,0,1)*(v[:,2]>0))[:,None]; k.p['fels'][i]=(v,f,np.broadcast_to(c,(len(v),3))*(1-t)+np.array([.86,.93,1.05])*t) # Schneehauben
    stiege(k,T[:2],'#c4b3a6'); stiege(k,T[2:],'#c8c4dc'); H=[];R=[]
    def welt(t,x,y,r,a=0,s=1,dz=0):
        k.nimm(t,rot(0,0,a),(x,y,z(x,y)+dz),s); H.append((x,y,r))
        if getattr(t,'rauch',None): q=rot(0,0,a)@np.array(t.rauch)*s; R.append((x+q[0],y+q[1],z(x,y)+q[2]))
    welt(haus(2.8,2.4,1,'#3f7fb0',laden='#8a3a5a',licht=5),9.9,4.5,2.0,-.7,1.2,-.05); welt(haus(3,2.5,2,'#7a4ab0',laden='#2f7f8a',schild=True,licht=5),-5.3,12.4,2.1,.15,1.15,-.05); welt(rundturm(1.5,4.6,'#4a4fb8',3),8.2,17.3,2.,0,1.1,-.05); welt(haus(2.7,2.3,1,'#c8452e',laden='#4a6a2f',licht=5),3.6,18.6,2.,.05,1.15,-.05)
    welt(stand('#3f8f6a','#fff0d0',2.2),-5.2,-6.6,1.2,1.2,1.05); 
    for x,y in((-5.6,-8.6),(8.6,.4),(-6.3,6.2),(-.1,17.2)): welt(fass(),x,y,.45,0,1,.03)
    for x,y,s in((5.3,-9.2,.8),(5.1,-10.1,.55),(4.9,5.6,.7),(-5.4,5.7,.55),(7.9,14.2,.7)): welt(kiste(s),x,y,s*.6,U(0,1),1,.03)
    wimpel(k,H,(.2,-3.7,2.9),(5.9,-4.6,2.9)); wimpel(k,H,(-2.9,5.6,6.7),(.9,9.,6.7)); wimpel(k,H,(-.3,15.9,8.6),(2.5,13.,8.6))
    for p in([(-6.3,-10.6,0),(-4.6,-12.1,0),(-2.2,-13.,0)],[(11.9,2.,1.9),(11.,.6,1.9),(9.2,-.5,1.9)]): k.nimm(zaun(p))
    for x,y in((-2.2,-3.3),(6.5,-6.6),(1.1,2.4),(10.8,1.4),(-4.,5.4),(-6.8,9.6),(1.2,13.2),(8.7,13.9)): k.box((x,y,z(x,y)+1.05),(.16,.16,2.2),'holz',None,.05,hexc('#6a4226')); laterne(k,(x,y,z(x,y)+2.32),8,g=1.5); H.append((x,y,.25))
    frei=lambda x,y,d:not any(weg(np.array([x+d*math.cos(a)]),np.array([y+d*math.sin(a)]))[0] for a in np.arange(0,6.3,.5)) and all(math.hypot(x-a,y-b)>r+d*.7 for a,b,r in H) and np.ptp([z(x+a,y+b) for a,b in((.4,0),(-.4,0),(0,.4),(0,-.4))])<1.2 and z(x,y)>SEE+1 and abs(x+8.6)>2.2
    def nadel(x,y): s=sch(np.array([x]),np.array([y]))[0]>.45; welt(tanne(U(3,4.8),U(1.2,1.6),('#1f6a4a','#6fb85a') if not s else('#1f5a6a','#5fa8a8'),s),x,y,.7,0,1,-.05)
    for x,y in((-6.5,-7.),(6.7,-8.2),(-5.,-11.4),(11.6,3.1),(-12.1,8.8),(-12.,11.),(-11.4,6.8),(9.6,15.6)): nadel(x,y)
    K.GROB=1.6
    for _ in range(900):
        x=U(-20,20);y=U(-8,30)
        if len(H)<90 and frei(x,y,1.): nadel(x,y)
    K.GROB=1
    for x,y,s in((-3.5,-12.3,.4),(4.4,-12.2,.45),(-6.6,-5.,.4),(6.3,-5.2,.35),(1.6,1.,.35),(8.4,-.7,.4),(3.2,6.4,.35)): k.nimm(busch(s,bl=['#ff5a8a','#ffd23a','#b07aff'][int(U(0,3))]),None,(x,y,z(x,y)))
    bach=lambda l:[(-8.6+.25*math.sin(y*.9),y,h) for y,h in l]
    W=[dict(P=bach([(16.6,10.2),(15.7,10.1),(15.2,9.5),(14.95,7.5),(14.75,5.5),(14.6,3.75)]),w=1.25),dict(P=bach([(y,3.68) for y in(14.9,14,13,12,11,10,9,8,7,6,5.2)]+[(4.7,3.6),(4.3,3.1),(4.05,1.9),(3.9,0),(3.8,-2.2),(3.75,SEE-.1)]),w=1.15)]
    return dict(H=Hh,grund=grund,ohne=ohne,weg=weg,platz=platz,T=T,k=k,hind=H,rauch=R,wasser=W,see=SEE,gischt=[(-8.6,14.4,3.9),(-8.6,3.4,SEE+.2)],schnee=sch,start=(0,-10.2),mitte=(0,-7.8),feld=(-14,14,-14.5,22),weit=(-20,20,-17,30),boden=('#5a9a44','#8cc44a','#a08a64','#7a7490'),stein='#cbb79c')
def steg(k,a,b,w=2.1,bo=0.,tief=3.,hz='#a8753f'): # Holzsteg mit Pfählen und Seilen; bo = Bogenhöhe
    a,b=np.array(a,float),np.array(b,float); e=b-a; L=math.hypot(e[0],e[1]); n=int(L/.3); M=rot(0,0,math.atan2(e[1],e[0]))
    for i in range(n): t=(i+.5)/n; sl=(e[2]+bo*pi*math.cos(pi*t))/L; k.box(a+e*t+[0,0,bo*math.sin(pi*t)]+M@np.array([0,U(-.07,.07),-.03]),(.28,w+U(-.1,.16),.11),'holz',M@rot(0,-math.atan(sl),U(-.02,.02)),.03,hexc(hz)*U(.72,1.2))
    for s in(-1,1):
        Q=[a+e*t+[0,0,bo*math.sin(pi*t)]+M@np.array([0,s*(w/2+.05),0]) for t in np.linspace(0,1,max(3,int(L/1.5)))]
        for p in Q: k.rohr([p+[0,0,-tief],p+[0,0,.9]],.12,'holz',12,hexc('#7a5030')); k.dreh(p+[0,0,.45],[(.14,-.08),(.165,0),(.14,.08)],'stoff',12,tint=hexc('#e8d8b0'))
        for p,q in zip(Q[:-1],Q[1:]): m=(p+q)/2; k.rohr([p+[0,0,.78],m+[0,0,.54],q+[0,0,.78]],.035,'stoff',8,hexc('#d8c090'))
def boot(k,p,a,c,s=1.,segel='#f4e4c0'):
    q=Kit(); n=13
    for v in(-1,1):
        for r in range(4): P=[(x:=(-1.7+3.4*i/(n-1)),v*(.35+.18*r)*(1-abs(x/1.75)**2.6)**.5*1.05,.05+r*.19+.16*abs(x/1.7)**3) for i in range(n)]; q.rohr(P,.11,'holz',10,hexc(c if r==3 else '#9a6634')*U(.85,1.15))
    for x in(-.8,0,.8): q.box((x,0,.42),(.28,1.1,.08),'holz',None,.03,hexc('#b8854a'))
    q.dreh((0,0,.12),[(0,0),(1,0)],'holz',24,np.diag([1.6,.6,1]),hexc('#6a4226')); q.rohr([(.1,0,.1),(.1,0,3.2)],.06,'holz',10,hexc('#7a5030')); V=[];m=8
    for i in range(m+1):
        for j in range(m+1): u,v=i/m,j/m; V.append((.1-.45*math.sin(pi*u)*math.sin(pi*v),(u-.5)*1.7*(1-.25*v),1.0+2.0*v))
    g=np.arange((m+1)**2).reshape(m+1,m+1); f=np.c_[g[:-1,:-1].ravel(),g[1:,:-1].ravel(),g[1:,1:].ravel(),g[:-1,1:].ravel()]; V=np.array(V); q.add(V,f,'stoff',hexc(segel)); q.add(V-[.02,0,0],f[:,::-1],'stoff',hexc(segel)); k.nimm(q,rot(0,0,a),p,s)
def leuchtturm():
    q=Kit(); zz=0
    for i in range(20):
        r=1.35-.022*i; n=int(2*pi*r/.6)
        for j in range(n): a=(j+(i%2)*.5)/n*2*pi; q.box((r*math.cos(a),r*math.sin(a),zz+.19),(.3,2*pi*r/n*.98,.365),'stein',rot(0,0,a),.06,hexc('#f0e4d4' if (i//4)%2 else '#d84a38')*U(.85,1.1))
        zz+=.38
    q.dreh((0,0,zz),[(1.3,0),(1.3,.16),(.75,.16),(.75,1.2),(0,1.2)],'holz',28,tint=hexc('#6a4226')); q.kugel((0,0,zz+.75),(.72,.72,.5),'flamme',3); kegel(q,zz+1.2,1.15,1.1,'#d84a38'); tuer(q,np.array([0,-1.45,0.]),np.eye(3),.75,.9); q.licht.append((np.array([0,-1.2,zz+.7]),60,(1,.7,.35),.4)); return q
def hafen1(): # Hafenstadt: vier gemauerte Kais, Holzstege und Brücken über dem Meer
    I=[(0,-7.,7.,5.,0.),(-7.,5.4,5.,4.3,.8),(7.,6.3,5.,4.3,1.5),(0,16.6,9.4,4.4,2.4)]; SEE=-1.5; k=Kit(); T=[]
    B=[((-4.6,-2.5,0),(-5.8,1.6,.8),3.,.15),((4.4,-2.5,0),(5.6,2.5,1.5),3.,.15),((-2.5,5.2,.8),(2.5,5.9,1.5),2.9,.6),((-6.2,9.2,.8),(-5.,12.8,2.4),3.,.1),((5.8,10.1,1.5),(4.8,12.8,2.4),3.,.1)]
    d4=lambda x,y,a,b,rx,ry:(np.abs((x-a)/rx)**4+np.abs((y-b)/ry)**4)**.25
    def form_(rand):
        def h(x,y):
            h=-4.+0*x
            for a,b,rx,ry,z in I: h=np.where(d4(x,y,a,b,rx-rand,ry-rand)<1,z,h)
            return np.where(y>22.2+rand,np.maximum(h,2.4+.55*np.clip(y-22.2,0,9)),h) # Ufer im Hintergrund
        return h
    Hh,grund=form_(0),form_(.3); z=lambda x,y:float(Hh(np.array([x]),np.array([y]))[0]); weg=lambda x,y:np.any([d4(x,y,a,b,rx-.3,ry-.3)<1 for a,b,rx,ry,_ in I],0)
    for a,b,rx,ry,h in I: # Kaimauer: jeder Stein folgt der Rundung, oben helle Decksteine
        th=np.linspace(0,2*pi,3000); u=(np.abs(np.cos(th))**4+np.abs(np.sin(th))**4)**-.25; c,s_=np.cos(th)*u,np.sin(th)*u; N=np.c_[np.sign(c)*np.abs(c)**3/rx,np.sign(s_)*np.abs(s_)**3/ry]; N/=np.linalg.norm(N,axis=1)[:,None]; Q=np.c_[a+rx*c,b+ry*s_]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; n=int(l[-1]/.95)
        for r in range(int((h-SEE)/.42)+2):
            for j in range(n):
                g=(j+(r%2)*.5+np.array([.012,.5,.988]))/n*l[-1]%l[-1]; P,M=[np.c_[np.interp(g,l,A[:,0]),np.interp(g,l,A[:,1])] for A in(Q,N)]; d=U(-.02,.04)+(.1 if r==0 else 0); o,i_=P+M*d,P-M*.72; z1=h+(.1 if r==0 else -.02)-r*.42+U(-.015,.015); z0=z1-.4; f=[]
                for e in(0,1): A,B_,C,D_=o[e],o[e+1],i_[e+1],i_[e]; f+=[[(*A,z1),(*B_,z1),(*C,z1),(*D_,z1)],[(*A,z0),(*B_,z0),(*B_,z1),(*A,z1)]]
                f+=[[(*o[0],z0),(*o[0],z1),(*i_[0],z1),(*i_[0],z0)],[(*o[2],z1),(*o[2],z0),(*i_[2],z0),(*i_[2],z1)],[(*i_[0],z0),(*i_[0],z1),(*i_[2],z1),(*i_[2],z0)]]; k.add(np.array(f).reshape(-1,3),np.arange(len(f)*4).reshape(-1,4),'stein',hexc('#a8948a' if r else '#dcc8a8')*U(.8,1.16))
    for a,b,w,bo in B: steg(k,a,b,w,bo)
    for i in range(16): k.box((-20+2.7*i,22.4,1.9-.0*i),(2.66,.8,1.1),'stein',None,.1,hexc('#a8948a')*U(.8,1.15)); k.box((-20+2.7*i,22.5,.9),(2.66,.8,1.0),'stein',None,.1,hexc('#a8948a')*U(.7,1.05)); k.box((-20+2.7*i,22.5,-.2),(2.66,.8,1.3),'stein',None,.1,hexc('#a8948a')*U(.7,1.05))
    H=[];R=[]
    def welt(t,x,y,r,a=0,s=1,dz=0,h=None):
        h=z(x,y) if h is None else h; k.nimm(t,rot(0,0,a),(x,y,h+dz),s); H.append((x,y,r))
        if getattr(t,'rauch',None): q=rot(0,0,a)@np.array(t.rauch)*s; R.append((x+q[0],y+q[1],h+q[2]))
    L=['#2f7f8a','#8a3a5a','#e8d8b0']
    for i,(x,y,c,l,a,w) in enumerate(((-9.,7.5,'#c8452e',2,.45,2.8),(9.2,8.6,'#3f8f9a',2,-.45,2.9),(-6.2,18.9,'#d8862e',2,.12,3.),(-1.9,19.2,'#3f7fb0',1,0,3.))): welt(haus(w,2.3,l,c,laden=L[i%3],schild=l>1,licht=6),x,y,2.,a,1.12,.02)
    for i,(x,y,c,l,a) in enumerate(((-14.5,-6.2,'#7a4ab0',1,1.2),(14.6,-3.6,'#c8452e',1,-1.2),(-15.5,13.5,'#3f8f6a',1,.9),(15.8,15.,'#3f7fb0',1,-.9))): # Pfahlhäuser im Wasser
        welt(haus(2.7,2.3,l,c,laden=L[i%3],licht=6),x,y,2.,a,1.1,0,.1); M=rot(0,0,a)
        for u in(-1.5,0,1.5):
            for v in(-1.6,1.3): q=M@np.array([u,v,0]); k.rohr([(x+q[0],y+q[1],-4),(x+q[0],y+q[1],.05)],.15,'holz',12,hexc('#7a5030'))
        for j in range(-6,7): k.box(np.array([x,y,.02])+M@np.array([j*.31,-.25,0]),(.29,4.2,.13),'holz',M,.03,hexc('#a8753f')*U(.75,1.2))
    for i,x in enumerate((-17,-12.2,-7.,-1.6,3.6,8.6,13.4,18)): welt(haus(3,2.4,1+i%2,['#c8452e','#3f7fb0','#d8862e','#3f8f6a','#7a4ab0'][i%5],laden=L[i%3],licht=5),x,25.+.7*(i%2),2.2,U(-.15,.15),1.2)
    welt(leuchtturm(),6.6,18.1,1.75,0,1.,-.1); welt(stand('#d8432e','#fff0d0',2.2,('#ff9a7a','#9ab8d8','#ffd23a')),2.6,18.7,1.2,-.05,1.1); welt(stand('#2f7fb0','#fff0d0',2.1,('#ffd23a','#9ab8d8','#8cc63e')),-4.9,-9.8,1.15,1.15,1.05)
    for p,a,c,s,g in(((-10.8,-2.4,SEE),1.1,'#d8432e',1.15,'#ffd87a'),((11.4,-.2,SEE),2.1,'#3f7fb0',1.15,'#f4e4c0'),((-.3,9.3,SEE),1.25,'#ffc23a',1.,'#e8594a'),((-13.4,4.,SEE),1.4,'#3f8f6a',1.1,'#f4e4c0'),((13.9,7.4,SEE),1.7,'#d8862e',1.1,'#5ab0c8'),((9.8,-10.5,SEE),2.,'#7a4ab0',1.15,'#f4e4c0'),((-11.,-12.,SEE),1.2,'#3f7fb0',1.1,'#e8594a'),((.3,1.2,SEE),1.9,'#d8432e',1.,'#5ab0c8')): boot(k,p,a,c,s,g)
    for x,y,h,c in((-9.3,15.,2.7,('#4f9a34','#9cd04a')),(9.4,15.2,2.6,('#c8622a','#ffc04a')),(-6.9,-10.6,2.6,('#4f9a34','#9cd04a')),(11.3,3.4,2.5,('#4f9a34','#9cd04a'))): k.dreh((x,y,z(x,y)),[(0,0),(.72,.0),(.8,.5),(.66,.52),(.6,.4),(0,.4)],'stein',16,tint=hexc('#c88a6a')); k.nimm(baum(h,1.15,c,dicht=700),None,(x,y,z(x,y)+.3)); H.append((x,y,.85))
    for x,y,b in((-6.2,-9.,'#ff5a8a'),(-3.9,17.6,'#ffd23a'),(.1,17.8,'#ff5a8a'),(-11.4,6.4,'#b07aff'),(11.5,6.6,'#ff5a8a'),(4.4,17.9,'#b07aff')): k.dreh((x,y,z(x,y)),[(0,0),(.34,.0),(.42,.42),(.32,.42),(0,.36)],'stein',14,tint=hexc('#d8704a')); k.nimm(busch(.42,bl=b),None,(x,y,z(x,y)+.5)); H.append((x,y,.45))
    wimpel(k,H,(-3.3,13.1,5.3),(3.2,13.1,5.3)); wimpel(k,H,(-6.7,-3.2,2.9),(-2.1,-3.2,2.9))
    for x,y in((-5.7,-4.2),(5.8,-9.6),(5.4,-10.6),(3.4,3.4),(10.7,4.4),(-3.6,3.),(-8.2,15.),(8.1,14.6)): welt(fass(),x,y,.45,0,1,.03)
    for x,y,s in((6.,-4.3,.8),(-5.8,-5.3,.6),(-11.2,3.3,.7),(-3.1,7.7,.6),(10.9,5.6,.7),(-1.6,13.7,.75),(-.8,13.3,.5)): welt(kiste(s),x,y,s*.6,U(0,1),1,.03)
    for x,y in((2.1,-2.7),(-7.9,1.9),(7.7,2.8),(-3.9,8.8),(3.6,9.7),(6.,-6.6),(-6.1,-7.4)): k.box((x,y,z(x,y)+1.05),(.16,.16,2.2),'holz',None,.05,hexc('#6a4226')); laterne(k,(x,y,z(x,y)+2.32),8,g=1.5); H.append((x,y,.25))
    for _ in range(40): # Felsen im Wasser
        x,y=U(-20,20),U(-16,20)
        if all(d4(x,y,a,b,rx+1.6,ry+1.6)>1 for a,b,rx,ry,_ in I) and all(math.hypot(x-a,y-b)>r+2 for a,b,r in H) and abs(x)>8: k.fels((x,y,SEE-.15),(U(.5,1.2),U(.5,1.2),U(.4,1.)),hexc('#9a8698')*U(.8,1.2))
    return dict(H=Hh,grund=grund,ohne=lambda x,y:0*x>1,weg=weg,T=T,B=B,k=k,hind=H,rauch=R,wasser=[],see=SEE,kai=.1,gras=False,platz=lambda x,y:np.any([d4(x,y,a,b,rx-1.02,ry-1.02)<1 for a,b,rx,ry,_ in I],0),start=(0,-9.),mitte=(0,-6.8),blick=[(0,-9,0),(-5,-.5,.4),(0,5.5,1.5),(6,6,1.5),(2,15.4,2.4)],feld=(-14,14,-14.5,22),weit=(-20,20,-17,30),boden=('#8a7860','#9a8668','#8a7860','#8a7a78'),stein='#cfb594')
def dinge(): # zerbrechliche Dinge, je eins in der Mitte einer 7-m-Kachel von netz() in welt.js: Fass, Kiste, Krug
    k=Kit(); o=lambda x,y:0*(x+y); k.nimm(fass(1.05,'#c8402e','#ffc44a','gold'),rot(0,0,.3),(-3.5,-3.5,0)); k.nimm(kiste(.82,'#3f8fa8','#ffc44a'),rot(0,0,.35),(3.5,-3.5,.03))
    k.dreh((10.5,-3.5,0),[(0,0),(.2,0),(.34,.16),(.4,.38),(.36,.6),(.2,.78),(.17,.86),(.25,.95),(.25,1.),(.16,1.),(.1,.86),(0,.8)],'lack',28,tint=hexc('#d8703a'))
    for z_,r in((.3,.392),(.46,.398),(.86,.175)): k.dreh((10.5,-3.5,z_),[(r-.03,-.05),(r+.018,-.04),(r+.018,.04),(r-.03,.05)],'lack',28,tint=hexc('#2fb0b8'))
    for a in(.5,.5+pi): k.rohr([(10.5+math.cos(a)*q,-3.5+math.sin(a)*q,h) for q,h in((.2,.86),(.42,.84),(.46,.66),(.36,.58))],.045,'lack',8,hexc('#2fb0b8'))
    k.box((0,0,-5),(1,1,1),'fels'); k.blatt(np.array([[0,0,-5.]]),np.array([[0,0,1.]]),.1,'laub',np.array([[.1,.3,.1]])) # vergraben: die Backstrecke braucht von beidem etwas
    return dict(H=o,grund=o,ohne=lambda x,y:0*x>1,weg=lambda x,y:0*x<1,T=[],k=k,hind=[],gras=False,rund=True,dicht=330,bild=1024,start=(0,-7),mitte=(0,-5),blick=[(0,-3.5,0)],feld=(-14,14,-14.5,22),weit=(-20,20,-17,30),boden=('#8a7860','#9a8668','#8a7860','#8a7a78'),stein='#cfb594')
SONNE=(-.55,-.25,.62) # wie die Sonne im Spiel, damit die Schatten der Figuren passen
LICHT=[((1,.86,.64),5.,(.52,.62,.95),.8,.7),((1,.60,.38),4.0,(.46,.40,.72),.62,1.6),((.42,.55,1),1.25,(.16,.20,.46),.45,3.)] # Tag, Abend, Nacht: Sonne, Stärke, Himmel, Stärke, Lampen
# ---- Laufplan: Raster mit 25 cm, daraus Abstand zum Rand und Höhe im Halbmeterraster von maps.js
def plan(D):
    W,G,f=21,.5,2; n=int(W*2/G)*f+1; a=np.linspace(-W,W,n); X,Y=np.meshgrid(a,a,indexing='ij'); H=D['H'](X,Y); e=.15; S=np.hypot(D['H'](X+e,Y)-D['H'](X-e,Y),D['H'](X,Y+e)-D['H'](X,Y-e))/2/e; frei=D['weg'](X,Y)&(S<.5); frei&=edt(S<.9)*G/f>.15
    frei&=np.abs(D['grund'](X,Y)-H)<.12
    for p,q,w in D['T']: l,v,L=lauf(p,q,X,Y); m=(np.abs(v)<w/2-.05)&(l>-.5)&(l<L+.5); H=np.where(m,p[2]+(q[2]-p[2])*np.clip(l/L,0,1),H); frei|=m
    for p,q,w,bo in D.get('B',[]): l,v,L=lauf(p,q,X,Y); t=np.clip(l/L,0,1); m=(np.abs(v)<w/2-.2)&(l>-.7)&(l<L+.7); H=np.where(m&((l>0)&(l<L)),p[2]+(q[2]-p[2])*t+bo*np.sin(pi*t),H); frei|=m # Stege
    for x,y,r in D['hind']: frei&=np.hypot(X-x,Y-y)>r
    frei&=Y<19.9; en=edt(frei)*G/f>.9; l,_=label(en); i=lambda v:int(round((v+W)*f/G)); en=l==l[i(D['start'][0]),i(D['start'][1])]; frei&=edt(~en)*G/f<1.15; assert frei.sum()>1000,'Startplatz nicht frei'
    i=edt(~frei,return_distances=False,return_indices=True); H=H[i[0],i[1]] # neben dem Weg gilt die Höhe des nächsten Wegs, sonst kippt der Rand an den Klippen
    global FERN; fe=edt(~frei)*G/f; FERN=lambda x,y:fe[np.clip(np.round((x+W)*f/G).astype(int),0,n-1),np.clip(np.round((y+W)*f/G).astype(int),0,n-1)] # Meter bis zum Weg
    d=(edt(~frei)-edt(frei))*G/f; d=np.where(d>0,d-.125,d+.125); b=lambda A,s:base64.b64encode(np.clip(np.round(A[::f,::-1][:,::f].T*s),-127,127).astype('i1').tobytes()).decode() # Zeilen = z im Spiel (−y)
    Image.fromarray((np.dstack([frei*200,np.clip(H*60,0,255),0*H])[:,::-1].transpose(1,0,2)).astype('u1')).save(O+'plan.png'); sag('begehbar',round(float(frei.sum())*(G/f)**2),'m²'); P={q:[[round(float(v),2) for v in(p[0],p[2],-p[1])] for p in D.get(q,[])] for q in('rauch','gischt')}; return dict(**P,d=b(d,20),h=b(H,20),start=[D['start'][0],-D['start'][1]],mid=[D['mitte'][0],-D['mitte'][1]])
# ---- Körper: unsichtbare Flächen weg, Flächen packen
def sammeln(k,mats):
    V=[];F=[];C=[];M=[];S=[];o=0;st=0
    for m in mats:
        for v,f,c in k.p.get(m,[]): V.append(v);F.append(f+o);C.append(np.broadcast_to(c,(len(v),3)));M+=[m]*len(f);S.append(np.full(len(f),st));o+=len(v);st+=1
    return np.concatenate(V),np.concatenate(F),np.concatenate(C),np.array(M),np.concatenate(S)
def normalen(V,F): n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]); t=F[:,2]==F[:,3]; n[t]=np.cross(V[F[t,1]]-V[F[t,0]],V[F[t,2]]-V[F[t,0]]); return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
def sichtbar(V,F,N,alle,doppelt): # von irgendeiner Stelle der Spielkamera aus zu sehen?
    R=[]; X=np.array([1.,0,0])
    for a,b in((0,0),(-.33,0),(.33,0),(-.6,0),(.6,0),(0,.28),(0,-.28),(.4,.2),(-.4,.2),(.4,-.2),(-.4,-.2)): r=BL+X*a+AUF*b; R.append(r/np.linalg.norm(r))
    B=BVHTree.FromPolygons(alle[0].tolist(),[q for f in alle[1].tolist() if len(q:=list(dict.fromkeys(f)))>2]); ok=np.zeros(len(F),bool); m=V[F].mean(1); P=np.concatenate([m[:,None]]+[m[:,None]+(V[F]-m[:,None])*q for q in(.6,.97)],1)
    for r in R:
        w=N@r; v=Vector(r)
        for i in np.nonzero(~ok&((np.abs(w)>.02) if doppelt else (w>.02)))[0]:
            n=N[i]*(.006 if w[i]>0 else -.006)
            for p in P[i]:
                if B.ray_cast(Vector(p+n),v)[0] is None: ok[i]=True; break
    w=np.max([N@r for r in R],0)>.02
    gr=np.linalg.norm(V[F[:,2]]-V[F[:,0]],axis=1); w&=m[:,2]>D.get('see',-99)-.5
    for r in range(0 if doppelt else 3): e=np.zeros(len(V),bool); e[F[ok]]=True; ok|=e[F].any(1)&w&(gr<.5/(r+.3)) # Nachbarn sichtbarer Flächen bleiben, sonst reißen runde Körper an der Kante auf
    return ok&(m[:,2]>D.get('see',-99)-.5)
def packen(V,F,S,N,mats,B): # jede Kastenseite ein Rechteck, runde Teile aus Blickrichtung; liefert Ecken je Fläche
    inseln=[]
    o=np.argsort(S,kind='stable'); g=np.split(o,np.nonzero(np.diff(S[o]))[0]+1)
    for ids in g:
        f=F[ids]; kasten=len(np.unique(f))==4*len(ids) and len(ids)<=6
        ri=N[ids]; ax=np.abs(ri).argmax(1); ax=ax*2+(ri[np.arange(len(ids)),ax]>0) # runde Teile nach sechs Richtungen teilen, sonst liegen umgeklappte Flächen übereinander
        for q in ([[i] for i in ids] if kasten else [ids[ax==j] for j in np.unique(ax)]):
            q=np.asarray(q)
            if kasten: p=V[F[q[0]]]; u=p[1]-p[0]; u/=max(np.linalg.norm(u),1e-9); w=np.cross(N[q[0]],u)
            else: r=N[q].mean(0); r/=max(np.linalg.norm(r),1e-9); u=np.cross([0,0,1],r); u=u/np.linalg.norm(u) if np.linalg.norm(u)>.05 else np.array([1.,0,0]); w=np.cross(r,u)
            p=V[F[q]].reshape(-1,3); a=np.c_[p@u,p@w]; a=(a-a.min(0))*np.clip(1-(FERN(*p.mean(0)[:2])-2.5)/12,.38,1)*(.8 if mats[q[0]]=='fels' else 1); gr=a.max(0) # Fernes bekommt weniger Bildpunkte
            if gr[1]>gr[0]: a=a[:,::-1]; gr=gr[::-1]
            inseln.append((gr,q,a))
    G=np.array([i[0] for i in inseln]); R=np.argsort(-G[:,1]); rand=2
    def legen(d,setzen=False):
        x=y=h=0
        for i in R:
            b,hh=math.ceil(G[i,0]*d)+rand*2,math.ceil(G[i,1]*d)+rand*2
            if x+b>B: x=0;y+=h;h=0
            if setzen: gr,q,a=inseln[i]; UV[q]=((a*d+[x+rand,y+rand])/B).reshape(-1,4,2)
            x+=b;h=max(h,hh)
        return y+h
    am=np.array([mats[i[1][0]] for i in inseln]); fl=G.prod(1); sag('Platz',{m:round(float(fl[am==m].sum())) for m in np.unique(am)})
    lo,hi=10.,D.get('dicht',130.)
    for _ in range(14): m=(lo+hi)/2; lo,hi=(m,hi) if legen(m)<=B else (lo,m)
    UV=np.zeros((len(F),4,2)); legen(lo,True); sag('Punkte je Meter',round(lo),'Inseln',len(inseln)); return UV
def netz(nm,V,F,C,mats,UV=None):
    me=bpy.data.meshes.new(nm); tri=F[:,2]==F[:,3]; n=np.where(tri,3,4); behalten=~(np.repeat(tri,4)&np.tile([0,0,0,1],len(F)).astype(bool)); fl=F.ravel()[behalten]; me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype('f4').ravel()); me.loops.add(len(fl)); me.loops.foreach_set('vertex_index',fl.astype('i4')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.r_[0,np.cumsum(n)[:-1]].astype('i4')); u,i=np.unique(mats,return_inverse=True)
    for m in u: me.materials.append(bpy.data.materials[m])
    me.polygons.foreach_set('material_index',i.astype('i4')); me.update(calc_edges=True); me.shade_smooth(); me.color_attributes.new('C','FLOAT_COLOR','POINT').data.foreach_set('color',np.c_[C.clip(0,1.5),np.ones(len(C))].astype('f4').ravel())
    if UV is not None: me.uv_layers.new(name='U').data.foreach_set('uv',UV.reshape(-1,2)[behalten].astype('f4').ravel())
    o=bpy.data.objects.new(nm,me); bpy.context.scene.collection.objects.link(o); return o
srgb=lambda x:np.where(x<.0031308,x*12.92,1.055*np.maximum(x,1e-9)**(1/2.4)-.055)
def bild(a,f): Image.fromarray((srgb((a/SKAL).clip(0,1))*255+.5).astype('u1')).save(O+f,quality=88,method=6)
ecken=lambda F:F[:,[0,1,2,0,2,3]].reshape(-1,6)
def schreib(f,teile,idx): # Kopf: Zahl der Ecken, Zahl der Indizes; dann Felder hintereinander
    open(O+f,'wb').write(np.array([len(teile[0]),idx.size],'u4').tobytes()+b''.join(t.tobytes() for t in teile)+idx.astype('u4').tobytes())
spiel=lambda V:np.c_[V[:,0],V[:,2],-V[:,1]].astype('f4')
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; K.LEICHT=True; stoffe(); seed(21); D={'dorf1':dorf1,'berg1':berg1,'hafen1':hafen1,'dinge':dinge}[name](); platz=D.get('platz',D['weg']); schnee=D.get('schnee'); P=plan(D); x0,x1,y0,y1=D['feld']; k=D['k']
WEICH=('laub','gras','bluete','frucht','flamme'); hart=[m for m in k.p if m not in WEICH]; V,F,C,M,S=sammeln(k,hart); A=sammeln(k,list(k.p)); N=normalen(V,F); sag('Flächen',len(F))
b=Kit(); FB=boden(D['boden'][0],D['boden'][1],D['boden'][2],platz,D['boden'][3],D['H']); K.LEICHT=False; FB1=FB; FB=lambda x,y,z:np.where(((D['ohne'](x,y)&(np.abs(z-D['H'](x,y))>.1))|(z<-1.2))[:,None],hexc(D['boden'][3])*.9,FB1(x,y,z)) # unter Treppen und tief unten Fels statt Wiese
if schnee:
    FB0=FB
    def FB(x,y,z): e=.15; t=(schnee(x,y)*(z>0)*np.clip(1.3-np.hypot(D['H'](x+e,y)-D['H'](x-e,y),D['H'](x,y+e)-D['H'](x,y-e))/.3,0,1))[:,None]; return FB0(x,y,z)*(1-t)+np.array([.84,.91,1.])*t
g_=Kit(); gelaende(g_,D['grund'],FB,D['weit'][0]-2,D['weit'][1]+2,D['weit'][2]-2,D['weit'][3]+2,.16); gv,gf,_=g_.p['boden'][0]; pf=lambda x,y:platz(x,y)&~D['ohne'](x,y)&(np.hypot(D['H'](x+.3,y)-D['H'](x-.3,y),D['H'](x,y+.3)-D['H'](x,y-.3))<.2); pflaster(g_,D['H'],pf,-13,13,-13,20,.58,D['stein'],.1); D.get('gras',True) and gras(g_,D['H'],lambda x,y:~platz(x,y)&(D['H'](x,y)>-3)&~D['ohne'](x,y)&((schnee(x,y)<.35) if schnee else True),*D['weit'],190000,.2)
alle=(np.concatenate([A[0],gv]),np.concatenate([A[1],gf+len(A[0])])); ok=M!='fels' if D.get('rund') else sichtbar(V,F,N,A,False); sag('sichtbar (ohne Boden: der ist im Spiel gröber)',int(ok.sum())); V2,F2,C2,M2,S2,N2=V,F[ok],C,M[ok],S[ok],N[ok]
B=int(D.get('bild',3584)*AN); UV=packen(V2,F2,S2,N2,M2,B); ob=netz('koerper',V2,F2,C2,M2,UV)
# der Rest bleibt für Schatten und Licht stehen, ist aber selbst nicht zu sehen
rest=netz('rest',V,F[~ok],C,M[~ok]); l=sammeln(k,[m for m in k.p if m in WEICH]); ln=normalen(l[0],l[1]); lo=sichtbar(l[0],l[1],ln,alle,True)|bool(D.get('rund')); u,inv=np.unique(l[1][lo],return_inverse=True); lv,lf,lm=l[0][u],inv.reshape(-1,4),l[3][lo]; laub=netz('laub',lv,lf,l[2][u],lm); sag('Laub',len(lf)); g_.licht=k.licht; vor=set(bpy.data.objects); bauen(g_,sc); bo=[o for o in set(bpy.data.objects)-vor if o.type=='MESH']
# Wasser bewegt sich im Spiel (welt.js); gebacken wird nur, wie viel Licht darauf fällt. farbe: Licht rgb, a = Schaum am Ufer; uv.x > 2 heißt See
def wasser():
    V=[];F=[];U_=[];S=[];o=0
    for w in D['wasser']:
        P=np.array(w['P']); P=np.concatenate([P[i]+(P[i+1]-P[i])*np.linspace(0,1,5)[:-1,None] for i in range(len(P)-1)]+[P[-1:]]); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(-1,1,9); n=len(q)
        t=np.gradient(P,axis=0); t=t/np.linalg.norm(t,axis=1,keepdims=True); fall=np.clip(-t[:,2],0,1); woelb=np.cross([1.,0,0],t); woelb*=np.where(woelb@BL<0,-1,1)[:,None]
        for i in range(len(P)): V.append(P[i]+np.c_[q*w['w']*(1+.15*fall[i]),0*q,0*q]+woelb[i]*((1-q*q)*.22*fall[i])[:,None]); U_.append(np.c_[q,np.full(n,l[i])]); S.append(np.full(n,fall[i]))
        g=o+np.arange(len(P)*n).reshape(-1,n); F.append(np.c_[g[1:,:-1].ravel(),g[1:,1:].ravel(),g[:-1,1:].ravel(),g[:-1,:-1].ravel()]); o+=len(P)*n
    x0,x1,y0,y1=D['weit']; st=1/3; X,Y=np.meshgrid(np.arange(x0,x1+st,st),np.arange(y0,y1+st,st),indexing='ij'); nass=D['grund'](X,Y)<D['see']; d,zu=edt(nass)*st,edt(~nass,return_distances=False,return_indices=True); n,m=X.shape; g=np.arange(n*m).reshape(n,m); k_=nass[:-1,:-1]|nass[1:,:-1]|nass[1:,1:]|nass[:-1,1:]; V.append(np.c_[X.ravel(),Y.ravel(),np.full(n*m,D['see'])]); U_.append(np.c_[X.ravel()+100,Y.ravel()]); S.append(np.exp(-np.maximum(d.ravel()-D.get('kai',0),0)/.8)); F.append(o+np.c_[g[:-1,:-1][k_],g[1:,:-1][k_],g[1:,1:][k_],g[:-1,1:][k_]]); V=np.concatenate(V); F=np.concatenate(F); u,iv=np.unique(F,return_inverse=True); neu=np.full(len(V),-1); neu[u]=np.arange(len(u)); q=np.arange(len(V)); q[o:]=o+np.ravel_multi_index(zu,X.shape).ravel(); q=neu[q[u]]; return V[u],iv.reshape(-1,4),np.concatenate(U_)[u],np.concatenate(S)[u],np.where(q<0,np.arange(len(u)),q) # zuletzt: nächste nasse Ecke, unter dem Ufer ist es sonst schwarz
c,e,hc,he,lf_=LICHT[ZEIT]; L=bpy.data.lights.new('s','SUN'); L.energy=e; L.color=c; L.angle=.05; q=bpy.data.objects.new('s',L); q.rotation_euler=(-Vector(SONNE)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q); w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes['Background']; n.inputs[0].default_value=(*hc,1); n.inputs[1].default_value=he
for q in bpy.data.lights:
    if q.type=='POINT': q.energy*=lf_
sc.render.engine='CYCLES'
if os.environ.get('RT_GPU'):
    import addon_utils; addon_utils.enable('cycles'); p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type=os.environ['RT_GPU']; p.get_devices()
    for d in p.devices: d.use=d.type==os.environ['RT_GPU']
    sc.cycles.device='GPU'
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=SP; cy.max_bounces=5; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transparent_max_bounces=8; cy.sample_clamp_indirect=4; cy.use_denoising=False
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; cam.rotation_euler=Vector(-BL).to_track_quat('-Z','Y').to_euler(); cam.data.type='ORTHO'; cam.data.clip_end=200; cam.data.sensor_fit='HORIZONTAL'
if 'wasser' in D: wv,wf,wu,ws,wl=wasser(); wo=netz('wasser',wv,wf,np.ones((len(wv),3))*.8,np.full(len(wf),'putz')); wo.visible_shadow=False
if 'schau' in sys.argv: # Vorschau aus der Spielkamera: je Stelle ein Bild
    cam.data.type='PERSP'; cam.data.sensor_fit='VERTICAL'; cam.data.angle=math.radians(40); sc.render.resolution_x=390; sc.render.resolution_y=844; cy.samples=SP; cy.use_denoising=True
    for i,(x,y,h) in enumerate(D.get('blick') or [(*D['start'],D['H'](*np.array([D['start']]).T)[0]),*[((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2) for a,b,_ in D['T']],(D['T'][-1][1][0]+2,D['T'][-1][1][1]+2,D['T'][-1][1][2])]): cam.location=Vector((x,y-.6*23,h+.81*23)); sc.render.filepath=O+f'schau_{i}.png'; bpy.ops.render.render(write_still=True)
    sag('Vorschau'); os._exit(0)
# ---- Boden fotografieren: Körper werfen Schatten, verdecken aber nichts
for o in(ob,rest,laub,*([wo] if 'wasser' in D else [])): o.visible_camera=False
cy.samples=min(SP,128); cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; im=sc.render.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGBA'; im.color_depth='16'
def foto(nm,f,RX,st,loch=None):
    x0,x1,y0,y1=f; m=np.array([(x0+x1)/2,(y0+y1)/2,1.]); BX=x1-x0; BY=(y1-y0)*math.sin(PHI)+3.5*math.cos(PHI); RX=int(RX*AN); RY=int(RX*BY/BX); cam.data.ortho_scale=BX; cam.location=Vector(m+BL*60); sc.render.resolution_x=RX; sc.render.resolution_y=RY; sc.render.filepath=O+'b.exr'; bpy.ops.render.render(write_still=True); i=bpy.data.images.load(O+'b.exr'); i.colorspace_settings.name='Non-Color'; a=np.empty(RX*RY*4,'f4'); i.pixels.foreach_get(a); bpy.data.images.remove(i); os.remove(O+'b.exr'); bild(a.reshape(RY,RX,4)[::-1,:,:3],f'{nm}_{ZEIT}.webp')
    X,Y=np.meshgrid(np.linspace(x0,x1,int((x1-x0)/st)+1),np.linspace(y0,y1,int((y1-y0)/st)+1),indexing='ij'); x,y=X.ravel(),Y.ravel(); G=np.c_[x,y,D['grund'](x,y)+.05]; uv=np.c_[(x-x0)/BX,((G-m)@AUF)/BY+.5]; n,mm=X.shape; g=np.arange(n*mm).reshape(n,mm); q=np.c_[g[:-1,:-1].ravel(),g[1:,:-1].ravel(),g[1:,1:].ravel(),g[:-1,1:].ravel()]
    if loch: c=G[q][:,:,:2]; q=q[~((c[:,:,0]>=loch[0])&(c[:,:,0]<=loch[1])&(c[:,:,1]>=loch[2])&(c[:,:,1]<=loch[3])).all(1)]; G[:,2]-=.03
    schreib(nm+'.bin',[spiel(G),uv.astype('f4')],ecken(q)); sag(nm,RX,RY)
foto('boden',D['feld'],2660,.33); foto('weit',D['weit'],1400,.5,D['feld'])
# ---- Körper backen
for o in(ob,rest,laub): o.visible_camera=True
cam.location=Vector(np.array([0,3,1.])+BL*40); cam.data.type='PERSP'; cy.samples=SP; cy.use_denoising=False; im_=bpy.data.images.new('T',B,B,float_buffer=True); im_.colorspace_settings.name='Non-Color'
for mt in ob.data.materials: t=mt.node_tree.nodes.new('ShaderNodeTexImage'); t.image=im_; mt.node_tree.nodes.active=t
def waehl(o): [q.select_set(False) for q in bpy.data.objects]; o.select_set(True); bpy.context.view_layer.objects.active=o
waehl(ob); bk=sc.render.bake; bk.margin=2; bk.use_clear=True; bk.view_from='ACTIVE_CAMERA'; bpy.ops.object.bake(type='COMBINED'); a=np.empty(B*B*4,'f4'); im_.pixels.foreach_get(a); bild(a.reshape(B,B,4)[::-1,:,:3],f'koerper_{ZEIT}.webp'); sag('Körper',B)
waehl(laub); at=laub.data.color_attributes.new('B','FLOAT_COLOR','POINT'); laub.data.color_attributes.active_color=at; bpy.ops.object.bake(type='COMBINED',target='VERTEX_COLORS'); a=np.empty(len(lv)*4,'f4'); at.data.foreach_get('color',a); a=(srgb((a.reshape(-1,4)[:,:3]/SKAL).clip(0,1))*255).astype('u1'); schwank=np.isin(lm,('laub','gras')); w=np.zeros(len(lv),'u1'); w[np.unique(lf[schwank])]=255; schreib('laub.bin',[spiel(lv)],ecken(lf)); open(O+f'laub_{ZEIT}.bin','wb').write(np.c_[a,w].tobytes()); sag('Laub gebacken')
if 'wasser' in D: wo.visible_camera=True; waehl(wo); at=wo.data.color_attributes.new('B','FLOAT_COLOR','POINT'); wo.data.color_attributes.active_color=at; bpy.ops.object.bake(type='COMBINED',target='VERTEX_COLORS'); a=np.empty(len(wv)*4,'f4'); at.data.foreach_get('color',a); schreib('wasser.bin',[spiel(wv),wu.astype('f4')],wf[:,[0,1,2,0,2,3]]); open(O+f'wasser_{ZEIT}.bin','wb').write((np.c_[srgb((a.reshape(-1,4)[wl,:3]/SKAL).clip(0,1)),ws]*255).astype('u1').tobytes()); sag('Wasser',len(wv))
t=F2[:,2]==F2[:,3]; E=F2.reshape(-1); pos=V2[E]; uv=UV.reshape(-1,2); idx=np.arange(len(E)).reshape(-1,4); tr=np.r_[idx[:,[0,1,2]],idx[~t][:,[0,2,3]]]; R=np.c_[np.round(pos,3),np.round(uv,5)]; u,iv=np.unique(R,axis=0,return_inverse=True); schreib('netz.bin',[spiel(u[:,:3]),u[:,3:].astype('f4')],iv.ravel()[tr]); P['gl']=[[round(float(v),2) for v in(p[0],p[2],-p[1])] for p,*_ in k.licht]; json.dump(P,open(O+'plan.json','w')); sag('fertig, Ecken',len(u),'Dreiecke',len(tr))
